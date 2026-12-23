"""The run manager of the lab workstation `diogenes`: one GPU of 96 GB, no SLURM. Run it on diogenes itself:

    python scripts/launch.py <domain> dry --server diogenes
    python scripts/launch.py <domain> --server diogenes

The same function as newton.py, launch(runs, mode), and the same job: scripts/job.sh -> scripts/run.py.
What is different here:
- One GPU, so one job at a time: a job = one model with all its runs, the longest model first.
- There is no queue, so the manager starts its own: a background script (out/jobs/diogenes-<launch>.sh) that goes on
  after the terminal closes. It holds a lock, so a second launch waits for the first one, and it waits until the
  GPU has room for the model: nobody's program is ever stopped.
- mode "all"   start, or wait in the queue if the GPU is busy   (the default)
       "free"  start only if the GPU is free now
       "dry"   print the plan, start nothing
- The weights of a model are in /tmp/hf_<model>_<launch> and are deleted when its last job ends.
- A job gets an id like SLURM's, "dg<time>-<n>": the run folders are data/<folder>/dg<time>-<n>_<k>/.
"""
import json
import os
import re
import shutil
import socket
import subprocess
from datetime import datetime

from managers.newton import ROOT, cache_gb, minutes

HOST, GPU_GB = "diogenes", 95
LOCK = f"/tmp/diogenes_gpu_{os.environ.get('USER', '')}.lock"


def need_gb(model):
    """Weights + a sixth for the activations. olmo-32 -> 76, gemma-27 -> 64, qwen-32 -> 79; qwen-72 -> 162: too big."""
    return round(cache_gb(model) * 7 / 6)


def weights(model):
    """olmo-text-32 and olmo-text-t2-32 (src/agent.py, TextAgent) are the weights of olmo-32: one download."""
    return re.sub(r"-text(-t[\d.]+)?", "", model)


def _sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=ROOT).stdout.strip()


def launch(runs, mode="all", server=HOST, min_minutes=None, out=""):
    """min_minutes is newton's (how to split a model over GPUs); there is nothing to split here."""
    assert mode in ("all", "free", "dry"), mode
    here = socket.gethostname().split(".")[0] == HOST
    if not here and mode != "dry":
        raise SystemExit(f"this is {socket.gethostname()}: run this on {HOST}. Nothing started.")
    if here:
        used = int(_sh("nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits"))
        queue = subprocess.run(["flock", "-n", LOCK, "true"]).returncode != 0
        print(f"{HOST}: 1 GPU, {used / 1024:.0f} GB of its memory in use"
              + (", an earlier launch of ours is still working (this one waits for it)" if queue else "") + f". mode = {mode}.")
        if mode == "free" and (used > 1024 or queue):
            raise SystemExit("the GPU is not free. Nothing started.")

    by_model = {}
    for r in runs:
        by_model.setdefault(r["model"], []).append(r)
    big = [m for m in by_model if need_gb(m) > GPU_GB]
    if big:
        raise SystemExit(f"{', '.join(big)} does not fit in {GPU_GB} GB (use --models to leave it out, or newton). Nothing started.")

    stamp = datetime.now().strftime("%m%d%H%M%S")
    name = f"out/jobs/diogenes-{stamp}"
    lines = ["#!/bin/bash", f"cd {ROOT}", f"exec 9>{LOCK}", "flock 9        # one launch at a time"]
    jobs = []
    order = sorted(by_model.items(), key=lambda x: -sum(r["prompts"] for r in x[1]))
    for n, (model, mine) in enumerate(order, 1):
        job, cache, folder = f"dg{stamp}-{n}", f"/tmp/hf_{weights(model)}_{stamp}", mine[0]["folder"]
        prompts = sum(r["prompts"] for r in mine)
        print(f"   job {job}: {model}, {len(mine)} runs, {prompts:,} prompts, about {minutes(model, prompts):.0f} min "
              f"(a guess from heraclitus), {need_gb(model)} GB of GPU, {cache_gb(model)} GB of disk")
        cmd = (f"bash scripts/job.sh -m {model} -r {ROOT}/out/jobs/{job}.json -l {folder} -c {cache}" + (f" -o {out}" if out else ""))
        lines += ["", f"# {model}",
                  f"until [ $(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits) -ge {need_gb(model) * 1024} ]; do sleep 60; done",
                  "trap 'rm -rf /tmp/hf_*_" + stamp + "' EXIT",
                  f"SLURM_JOB_ID={job} {cmd} 9>&-", f"echo \"$(date '+%F %T') {job} ended with status $?\""]
        if weights(model) not in [weights(m) for m, _ in order[n:]]:       # the last job with these weights
            lines.append(f"rm -rf {cache}")
        jobs.append((job, model, folder, cmd, [r["run"] for r in mine]))
    if here:
        print(f"   free on /tmp: {shutil.disk_usage('/tmp').free / 1e9:.0f} GB")
    if mode == "dry":
        print("\nDRY: nothing was started.")
        return []

    os.makedirs(f"{ROOT}/out/jobs", exist_ok=True)
    for job, model, folder, cmd, specs in jobs:
        with open(f"{ROOT}/out/jobs/{job}.json", "w") as f:
            json.dump(specs, f, indent=1)
        os.makedirs(f"{ROOT}/data/{folder}", exist_ok=True)
        with open(f"{ROOT}/data/{folder}/launch_log.tsv", "a") as f:
            f.write(f"{datetime.now():%F %T}\t{job}\t{model} on {HOST}\t{cmd}\n")
    with open(f"{ROOT}/{name}.sh", "w") as f:
        f.write("\n".join(lines) + "\n")
    with open(f"{ROOT}/{name}.log", "w") as log:              # start_new_session: it lives on without the terminal
        p = subprocess.Popen(["bash", f"{ROOT}/{name}.sh"], stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
    print(f"\nstarted {len(jobs)} jobs, one after the other. Log of the queue: {name}.log")
    for job, _, folder, _, _ in jobs:
        print(f"   log: data/{folder}/{job}/output.log")
    print(f"to stop them all:  kill -- -{p.pid}")
    return [j[0] for j in jobs]
