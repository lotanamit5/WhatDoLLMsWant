"""The run manager of the newton cluster (SLURM, partition `bml`). Run it from the newton login node.

THE ONLY CODE THAT KNOWS ABOUT SERVERS, GPUS, DISKS AND SLURM. It knows nothing about domains, prompts or
analysis: it gets a list of runs and decides where and how they run. Another infrastructure (a cloud) is another
file next to this one with the same function, and nothing else changes.

    launch(runs, mode)
        runs   a list of dict(model, prompts, folder, run):
                   model    "qwen-72"            folder   the folder under data/ the run is written to
                   prompts  how many prompts     run      what scripts/run.py gets - not looked at here
        mode   "all"   the whole server is ours: SLURM removes `public` jobs if it must   (THE DEFAULT)
               "free"  only the GPUs that are free now; stops if a job would remove somebody's job
               "dry"   print the plan and what runs on the server now; send nothing

What it decides (docs/pipeline_part1_collection.md, stage 3):
- One job = one model load = `scripts/job.sh` -> `scripts/run.py --model M --runs <file>`.
- All the jobs of a model sit on ONE server and share ONE copy of the weights on its disk
  (/tmp/hf_<model>_<launch>), deleted by a last small job when they have all ended.
- A model's runs are split into parallel jobs as far as the GPUs allow, but a job keeps at least `min_minutes`
  of scoring, so that loading the model does not eat the gain.
- Models that do not fit together (GPUs, or the disk for their weights) wait for the ones before them.
What was sent is added to data/<folder>/launch_log.tsv (time, job id, job name, the sbatch line).
"""
import json
import math
import os
import re
import subprocess
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SBATCH = "sbatch -p bml -A bml"
CPUS = 8                                   # per job. CPUs count too: a job that does not fit in them removes others
# GPUs, GB per GPU, and how many GB of model weights may sit in /tmp at once.
SERVERS = {
    "heraclitus": dict(gpus=8, gpu_gb=96, cache_gb=330),      # /tmp is the root disk, 444 GB, and the free part of it
                                                              # changes: 355 GB on 12-24, 65-70 GB from 12-02 to
                                                              # 12-22, 0 on 12-23. `df -h /tmp` there before a launch,
                                                              # and lower this number if needed. The fast server.
    "plato1": dict(gpus=16, gpu_gb=16, cache_gb=400),         # the cache limits of plato / plotinus are a guess:
    "plato2": dict(gpus=16, gpu_gb=16, cache_gb=400),         # check `df /tmp` there before a big launch
    "plotinus1": dict(gpus=16, gpu_gb=24, cache_gb=400),
    "plotinus2": dict(gpus=16, gpu_gb=24, cache_gb=400),
}
CACHE_GB = {"qwen-72": 139, "olmo-32": 65, "gemma-27": 55,    # measured 2026-11-13; the rest: 2.1 GB per billion parameters
            "qwen4-35": 114, "muse-30": 60, "gemma4-31": 63, "olmo3-32": 65}    # the size of the files on Hugging Face
MIN_GPU_GB = {"qwen4-35": 48}              # one of its layers is 43 GB, and a layer has to be on one GPU
NOT_IN_ENV = {"qwen4-35", "muse-30"}       # the env that scripts/job.sh activates has a transformers without them. Take a
                                           # model out of here when its jobs get an env that can load it
SPEED = {"qwen-72": 7.0, "gemma-27": 14.8, "olmo-32": 13.3,   # prompts per second on heraclitus; the rest: a guess
         "qwen4-35": 8.0, "muse-30": 16.0}                    # these two: on one B200, another cluster
SPEED_GUESS = 15.0


def cache_gb(model):
    family, size = model.replace("-pt", "").rsplit("-", 1)
    return CACHE_GB.get(f"{family}-{size}", round(2.1 * float(size) + 1))


def gpus_for(model, server):
    """Weights + a quarter for the activations, in whole GPUs. heraclitus: qwen-72 -> 2, gemma-27 and olmo-32 -> 1."""
    return math.ceil(cache_gb(model) * 1.25 / SERVERS[server]["gpu_gb"])


def minutes(model, prompts):
    return prompts / SPEED.get(model.replace("-pt", ""), SPEED_GUESS) / 60


def make_plan(runs, server, gpus, min_minutes):
    """-> waves; a wave is a list of jobs that start together; a job is dict(model, gpus, runs). The jobs of wave
    k + 1 start when every job of wave k has ended."""
    S = SERVERS[server]
    by_model = {}
    for r in runs:
        by_model.setdefault(r["model"], []).append(r)
    left = sorted(by_model, key=lambda m: -sum(r["prompts"] for r in by_model[m]))      # the longest model first
    waves = []
    while left:
        wave, used, disk = {}, 0, 0
        for m in list(left):                                   # the models that fit together: GPUs and disk
            g = gpus_for(m, server)
            assert g <= gpus, f"{m} needs {g} GPUs of {server}; {gpus} can be used"
            if used + g <= gpus and disk + cache_gb(m) <= S["cache_gb"]:
                wave[m], used, disk = 1, used + g, disk + cache_gb(m)
                left.remove(m)
        assert wave, f"the weights of {left[0]} ({cache_gb(left[0])} GB) do not fit on the disk of {server}"
        while True:                                            # the spare GPUs: one more job for the slowest model
            more = [m for m in wave if used + gpus_for(m, server) <= gpus and wave[m] < len(by_model[m])
                    and minutes(m, sum(r["prompts"] for r in by_model[m])) / (wave[m] + 1) >= min_minutes]
            if not more:
                break
            m = max(more, key=lambda m: minutes(m, sum(r["prompts"] for r in by_model[m])) / wave[m])
            wave[m], used = wave[m] + 1, used + gpus_for(m, server)
        jobs = []
        for m, k in wave.items():                              # the runs of a model over its k jobs, balanced
            parts = [[] for _ in range(k)]
            for r in sorted(by_model[m], key=lambda r: -r["prompts"]):
                min(parts, key=lambda p: sum(x["prompts"] for x in p)).append(r)
            jobs += [dict(model=m, gpus=gpus_for(m, server), runs=p) for p in parts]
        waves.append(jobs)
    return waves


def _sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=ROOT)


def server_state(server):
    """(GPUs in use, the running jobs on the server as text) - or (None, why) when SLURM here does not see it."""
    node = _sh(f"scontrol show node {server}")
    if node.returncode != 0 or "NodeName" not in node.stdout:
        return None, f"{server} is not visible from this machine - run this on the newton login node"
    used = re.search(r"AllocTRES=\S*gres/gpu=(\d+)", node.stdout)
    jobs = _sh(f'squeue -w {server} -h -t R -o "job %i | partition %P | %b | %C CPUs | running %M | ours: %u"').stdout
    me = os.environ.get("USER", "")
    lines = [re.sub(r"ours: (\S+)", lambda u: "ours" if u.group(1) == me else "another user", ln) for ln in jobs.splitlines()]
    return int(used.group(1)) if used else 0, "\n".join("      " + ln for ln in lines) or "      (no running jobs)"


def launch(runs, mode="all", server="heraclitus", min_minutes=30, out=""):
    assert mode in ("all", "free", "dry"), mode
    S = SERVERS[server]
    models = {r["model"] for r in runs}
    if models & NOT_IN_ENV:
        raise SystemExit(f"nothing sent: the env of scripts/job.sh cannot load {', '.join(sorted(models & NOT_IN_ENV))} "
                         "(NOT_IN_ENV in scripts/managers/newton.py). Name the other models with --models.")
    small = sorted(m for m in models if MIN_GPU_GB.get(m, 0) > S["gpu_gb"])
    if small:
        raise SystemExit(f"nothing sent: a layer of {', '.join(small)} does not fit on one GPU of {server}.")
    used, state = server_state(server)
    print(f"{server}: {S['gpus']} GPUs" + ("" if used is None else f", {used} in use now") + f". mode = {mode}.")
    print(state)
    if used is None and mode != "dry":
        raise SystemExit("nothing sent.")
    gpus = S["gpus"] - used if mode == "free" else S["gpus"]
    if mode == "free" and gpus < max(gpus_for(r["model"], server) for r in runs):
        raise SystemExit(f"only {gpus} GPUs are free: not enough for one job. Nothing sent.")
    waves = make_plan(runs, server, gpus, min_minutes)

    stamp = datetime.now().strftime("%m%d%H%M%S")
    os.makedirs(f"{ROOT}/out/jobs", exist_ok=True)
    sent, prev, n = [], [], 0
    for w, jobs in enumerate(waves):
        print(f"\nwave {w + 1}: {len(jobs)} jobs, {sum(j['gpus'] for j in jobs)} GPUs, "
              f"{sum(cache_gb(m) for m in {j['model'] for j in jobs})} GB of weights on the disk"
              + (f" - starts when wave {w} has ended" if w else ""))
        ids = []
        for j in jobs:
            n += 1
            model, prompts = j["model"], sum(r["prompts"] for r in j["runs"])
            name, cache = f"{model}-{stamp}-{n}", f"/tmp/hf_{model}_{stamp}"
            folder = j["runs"][0]["folder"]
            runs_file = f"out/jobs/{name}.json"
            cmd = (f"{SBATCH} -w {server} --gres=gpu:{j['gpus']} -c {CPUS} -J {name}"
                   + (f" --dependency=afterany:{':'.join(prev)}" if prev else "")
                   + f" scripts/job.sh -m {model} -r {ROOT}/{runs_file} -l {folder} -c {cache}" + (f" -o {out}" if out else ""))
            print(f"   {name}: {j['gpus']} GPU, {len(j['runs'])} runs, {prompts:,} prompts, about {minutes(model, prompts):.0f} min")
            if mode == "dry":
                test = _sh(cmd.replace("sbatch ", "sbatch --test-only ", 1)) if used is not None and not prev else None
                if test is not None and "Preempts" in test.stdout + test.stderr:
                    print("      this job would REMOVE jobs: " + " ".join(re.findall(r"Preempts:.*", test.stdout + test.stderr)))
                continue
            if mode == "free" and not prev:                    # a job that starts now must not remove anybody's job
                test = _sh(cmd.replace("sbatch ", "sbatch --test-only ", 1))
                if "Preempts" in test.stdout + test.stderr:
                    raise SystemExit(f"STOP at {name}: it would remove another user's job. {len(sent)} jobs were sent before it.")
            with open(f"{ROOT}/{runs_file}", "w") as f:
                json.dump([r["run"] for r in j["runs"]], f, indent=1)
            res = _sh(cmd)
            assert res.returncode == 0, f"sbatch failed: {res.stderr}\n{cmd}"
            job_id = res.stdout.split()[-1]                    # "Submitted batch job <id>"
            ids.append(job_id)
            sent.append(job_id)
            os.makedirs(f"{ROOT}/data/{folder}", exist_ok=True)
            with open(f"{ROOT}/data/{folder}/launch_log.tsv", "a") as f:
                f.write(f"{datetime.now():%F %T}\t{job_id}\t{name}\t{cmd}\n")
            print(f"      sent: job {job_id}   log: data/{folder}/{job_id}/output.log")
        if mode != "dry":                                      # the last small job of each model: delete its weights
            for model in {j["model"] for j in jobs}:
                mine = [i for i, j in zip(ids, jobs) if j["model"] == model]
                res = _sh(f"{SBATCH} -w {server} -c 1 -J clean-{model}-{stamp} --dependency=afterany:{':'.join(mine)} "
                          f"--output=out/%j.txt --wrap 'rm -rf /tmp/hf_{model}_{stamp}'")
                print(f"      the weights of {model} are deleted by job {res.stdout.split()[-1] if res.returncode == 0 else '?? ' + res.stderr}")
        prev = ids or prev or ["wave"]
    if mode == "dry":
        print("\nDRY: nothing was sent.")
    else:
        print(f"\nsent {len(sent)} jobs: {' '.join(sent)}\nto stop them all:  scancel {' '.join(sent)}")
    return sent
