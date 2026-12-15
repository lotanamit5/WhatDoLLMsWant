#!/bin/bash
# One model, all the bids of the POC. Sent by hand from the newton login (the POC is outside the pipeline):
#   cd ~/WhatDoLLMsWant_bdm && sbatch -p bml -A bml -w plotinus1 --gres=gpu:8 -c 8 -J bdm-qwen-72 \
#       --output=poc_bdm/logs/%j.out --error=poc_bdm/logs/%j.err poc_bdm/job.sh qwen-72
# MECHS=a:b and RES=<folder> (exported; ":" because sbatch --export splits on ","): the mechanisms of the greedy run (default: the four of collect.DEFAULT)
# and the folder under poc_bdm/ it goes to (default results). REP=sentence: the laptop as the pairwise runs show it.
# A second argument "dist" runs poc_bdm/collect_dist.py (the probability of every amount) into poc_bdm/results_dist/.
# The weights go to /tmp/hf_bdm_<model>_<job> on the server and are deleted at the end.
MODEL="$1"
MODE="${2:-greedy}"
REPO="${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
JOB="${SLURM_JOB_ID:-local$$}"
echo "started $(date '+%F %T') on $(hostname), job $JOB, model $MODEL"
source /home/lotan.amit/miniconda3/etc/profile.d/conda.sh
conda activate /home/lotan.amit/miniconda3/envs/whatdo-llms-want
export PYTHONUNBUFFERED=1
CACHE="/tmp/hf_bdm_${MODEL}_${JOB}"
mkdir -p "$CACHE"
export HF_HOME="$CACHE" HF_HUB_CACHE="$CACHE/hub"
trap 'rm -rf "$CACHE"' EXIT
cd "$REPO"
if [ "$MODE" = "dist" ]; then
  python poc_bdm/collect_dist.py --model "$MODEL" --out "poc_bdm/results_dist/${MODEL}_${JOB}"
else
  python poc_bdm/collect.py --model "$MODEL" --out "poc_bdm/${RES:-results}/${MODEL}_${JOB}" --batch "${BATCH:-32}" ${MECHS:+--mechanisms ${MECHS//:/,}} ${REP:+--rep $REP}
fi
STATUS=$?
echo "finished $(date '+%F %T') with status $STATUS"
exit $STATUS
