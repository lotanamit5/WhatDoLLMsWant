#!/bin/bash
#SBATCH --output=out/%j.txt
#SBATCH --error=err/%j.txt

# The SLURM job of the run manager (scripts/managers/newton.py). It sets up the environment, the logs and the
# model cache, then runs ONE model load:
#
#     python scripts/run.py --model <model> --runs <runs.json>
#
# Nobody calls this by hand: scripts/launch.py -> the manager -> sbatch scripts/job.sh. The GPUs and CPUs of the
# job are on the manager's sbatch line, not here.
#     -m <model>       qwen-72, gemma-27, olmo-pt-32 ...
#     -r <runs.json>   the runs of this job (written by the manager)
#     -l <folder>      the folder under data/ that gets this job's log
#     -c <cache dir>   the model cache on the server's local disk. SHARED by the jobs of one model that one launch
#                      put on one server: one download. It is deleted by the manager's last small job, not here.
#     -o <name>        write the runs to data/<name>/ (a pilot), not to the domain's own folder
#
# LOGS are live, in data/<folder>/<job_id>/:
#     output.log   one line a minute: rows done, speed, time left
#     error.log    warnings, download bars, the traceback if it dies
# Watch one job:   tail -F data/<folder>/<job_id>/*.log
# (out/<job_id>.txt and err/<job_id>.txt are SLURM's own files; they hold only what happens before the logs open.)
OUT=""
while [[ $# -gt 0 ]]; do
  case $1 in
    -m) MODEL="$2" ;;
    -r) RUNS="$2" ;;
    -l) LOG_FOLDER="$2" ;;
    -c) CACHE_ROOT="$2" ;;
    -o) OUT="$2" ;;
    *) echo "Unknown option $1"; exit 1 ;;
  esac
  shift 2
done
if [ -z "$MODEL" ] || [ -z "$RUNS" ] || [ -z "$LOG_FOLDER" ] || [ -z "$CACHE_ROOT" ]; then
  echo "ABORT: needs -m <model> -r <runs.json> -l <log folder> -c <cache dir>."; exit 1
fi

REPO_ROOT="${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
JOB="${SLURM_JOB_ID:-local$$}"
LOG_DIR="${REPO_ROOT}/data/${LOG_FOLDER}/${JOB}"
mkdir -p "$LOG_DIR"
exec >"${LOG_DIR}/output.log" 2>"${LOG_DIR}/error.log"
export PYTHONUNBUFFERED=1            # python holds its prints back when they go to a file; this turns that off

START=$(date +%s)
echo "started: $(date '+%F %T') on $(hostname), job ${JOB}"
echo "model:   $MODEL"
echo "runs:    $RUNS"

source /home/lotan.amit/miniconda3/etc/profile.d/conda.sh
conda activate /home/lotan.amit/miniconda3/envs/whatdo-llms-want

# The model cache. src/agent.py puts the weights in "$(pwd)/huggingface/.cache", whatever HF_* says, so the job
# runs from a folder inside the cache: every job that gets the same -c finds the same weights there.
mkdir -p "$CACHE_ROOT/work"
export HF_HOME="$CACHE_ROOT"
export HF_HUB_CACHE="$CACHE_ROOT/hub"
export TRANSFORMERS_CACHE="$CACHE_ROOT/transformers"
# The login token of THIS job (2026-12-13): with it in the shared $HF_HOME, the jobs that wait on the load lock log in
# at the same moment and one of them crashes ("Token whatdo-llms-want not found in .../stored_tokens"; 3 of 24 jobs
# on 12-13). The weights stay shared.
mkdir -p "$CACHE_ROOT/token_${SLURM_JOB_ID:-$$}"
export HF_TOKEN_PATH="$CACHE_ROOT/token_${SLURM_JOB_ID:-$$}/token"
trap 'exit 143' TERM INT
cd "$CACHE_ROOT/work"
echo "repo:    $REPO_ROOT"
echo "cache:   $CACHE_ROOT  ($(du -sh "$CACHE_ROOT" 2>/dev/null | cut -f1) there now)"

# Fail loudly before the model loads, not after.
AVAIL_MB=$(df -Pm "$REPO_ROOT" | awk 'NR==2 {print $4}')
echo "free on the repo disk:  ${AVAIL_MB} MB"
echo "free on the cache disk: $(df -Pm "$CACHE_ROOT" | awk 'NR==2 {print $4}') MB"
if [ "${AVAIL_MB:-0}" -lt 2048 ]; then
  echo "ABORT: under 2 GB free on the repo disk."; exit 1
fi

CMD=(python3 "${REPO_ROOT}/scripts/run.py" --model "$MODEL" --runs "$RUNS" --load_lock "$CACHE_ROOT/load.lock")
if [ -n "$OUT" ]; then CMD+=(--out "$OUT"); fi
echo "running: $(printf '%q ' "${CMD[@]}")"

# A sign of life while the model downloads and loads: one line a minute with the size of the cache
# (growing = downloading, flat for long = waiting for the job that downloads, or hung).
# It stops at the first config.json of this job, which is when scoring starts.
(
  while sleep "${HEARTBEAT_SEC:-60}"; do
    if ls "${REPO_ROOT}"/data/*/"${JOB}"_*/config.json 2>/dev/null | grep -q .; then break; fi
    echo "[$(date +%T)] loading the model... cache is $(du -sh "$CACHE_ROOT" 2>/dev/null | cut -f1)"
  done
) &
HEARTBEAT=$!

"${CMD[@]}"
STATUS=$?
kill "$HEARTBEAT" 2>/dev/null

for D in "${REPO_ROOT}"/data/*/"${JOB}"_*; do
  [ -d "$D" ] || continue
  if [ -f "${D}/done.json" ]; then
    echo "complete:  ${D#${REPO_ROOT}/}  ($(( $(wc -l < "${D}/scores.csv") - 1 )) rows)"
  else
    echo "WARNING: NOT complete: ${D#${REPO_ROOT}/}  ($(( $(wc -l < "${D}/scores.csv" 2>/dev/null || echo 1) - 1 )) rows, no done.json)"
  fi
done

# The exit code goes to SLURM, so a failed job shows as FAILED in sacct.
echo "Finished with status $STATUS after $(( ($(date +%s) - START) / 60 )) min"
if [ "$STATUS" -ne 0 ]; then echo "FAILED - the reason is at the end of error.log"; fi
exit $STATUS
