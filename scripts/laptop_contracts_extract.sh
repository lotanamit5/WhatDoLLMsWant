#!/bin/bash
#SBATCH -p bml
#SBATCH -A bml
#SBATCH -w heraclitus
#SBATCH --gres=gpu:2
#SBATCH -c 8
#SBATCH --job-name=laptop-contracts-extract
#SBATCH --output=out/%j.txt
#SBATCH --error=err/%j.txt

# The one GPU job of the laptop contracts pilot. Not part of the pipeline: it generates text, it scores no pairs, so
# scripts/launch.py cannot send it. From ~/WhatDoLLMsWant on the newton login node:
#     python scripts/laptop_contracts_pilot.py sample      (once: downloads the requests, rebuilds the same 200)
#     sbatch scripts/laptop_contracts_extract.sh
# 2 GPUs of heraclitus is what the run manager gives qwen-72. The environment lines are those of scripts/job.sh.
REPO_ROOT="${SLURM_SUBMIT_DIR:?send it with sbatch from the repo root}"
[ -f "$REPO_ROOT/reports/laptop_contracts_pilot/local/queries_200.csv" ] || { echo "ABORT: run the sample step first."; exit 1; }
source /home/lotan.amit/miniconda3/etc/profile.d/conda.sh
conda activate /home/lotan.amit/miniconda3/envs/whatdo-llms-want

CACHE_ROOT="/tmp/hf_qwen-72_contracts_${SLURM_JOB_ID}"       # our own copy of the weights, 139 GB, deleted at the end
mkdir -p "$CACHE_ROOT/work"
trap 'cd /; rm -rf "$CACHE_ROOT"' EXIT
trap 'exit 143' TERM INT
AVAIL_GB=$(df -PBG "$CACHE_ROOT" | awk 'NR==2 {print $4+0}')
if [ "$AVAIL_GB" -lt 150 ]; then echo "ABORT: ${AVAIL_GB} GB free in /tmp, qwen-72 needs 139."; exit 1; fi
export HF_HOME="$CACHE_ROOT" HF_HUB_CACHE="$CACHE_ROOT/hub" HF_TOKEN_PATH="$CACHE_ROOT/token" PYTHONUNBUFFERED=1
cd "$CACHE_ROOT/work"                                        # src/agent.py puts the weights in "$(pwd)/huggingface/.cache"
python3 "$REPO_ROOT/scripts/laptop_contracts_extract.py" --model qwen-72
