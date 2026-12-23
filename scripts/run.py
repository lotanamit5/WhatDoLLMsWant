"""The run script: ONE model load, a list of runs. The same file for every domain and every model.

    python scripts/run.py --model qwen-72 --runs <runs.json> --out <folder>          a job (the run manager calls this)
    python scripts/run.py --model qwen-72 --runs <runs.json> --dry                   print the prompts, load nothing
    python scripts/run.py --model qwen-72 --plan <domain> --dry                      the same, for the plan of a domain

<runs.json> is a list of runs, each {domain, rep, frame, prompter, contract, sampler} - what src/domains.expand()
makes from a plan. Nobody writes it by hand: scripts/launch.py does. Run k of the job is written to

    <folder of the domain>/<job id>_<k>/
        config.json     what was run (written first)
        scores.csv      one row per prompt, appended as the run goes
        done.json       the END MARKER: written last. A folder without it is not a complete run.

What differs between runs is in the four parts (src/parts.py, src/domains.py, src/agent.py), never in this file.
The decisions behind it: docs/pipeline_part1_collection.md.
"""
import argparse
import contextlib
import csv
import fcntl
import json
import os
import subprocess
import sys
import time
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)
from src.domains import DOMAINS, expand, key_of
from src.parts import FRAME_VOICE, PROMPTERS, contract_id, frame_text, make_sampler, prompts_hash

_DEVNULL = open(os.devnull, "w")
FLUSH_SEC = 30          # scores.csv is pushed to the disk this often: the file is also the run's sign of life


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return None


@contextlib.contextmanager
def load_lock(path):
    """Several jobs that share one model cache: the first holds this lock while it downloads and loads, the
    others wait for it and then load side by side. No path = no lock."""
    if not path or os.path.exists(path + ".ready"):
        yield
        return
    with open(path, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        first = not os.path.exists(path + ".ready")       # False: another job finished loading while this one waited
        if not first:
            fcntl.flock(f, fcntl.LOCK_UN)
        try:
            yield
            open(path + ".ready", "w").close()
        finally:
            if first:
                fcntl.flock(f, fcntl.LOCK_UN)


class Progress:
    """One log line a minute: rows done, speed, time left. The clock starts at the first row, not at the model load."""

    def __init__(self, total, every=60):
        self.total, self.every, self.done, self.t0, self.last = total, every, 0, None, None

    def start(self):
        if self.t0 is None:
            self.t0 = self.last = time.time()

    def tick(self):
        self.done += 1
        self.start()
        now = time.time()
        if now - self.last >= self.every or self.done == self.total:
            rate = self.done / max(now - self.t0, 1e-9)
            left = f"{(self.total - self.done) / rate / 60:.0f} min left" if self.total else "no end known"
            print(f"[{datetime.now():%H:%M:%S}] {self.done}/{self.total or '?'} rows | {rate:.1f} rows/s | {left}", flush=True)
            self.last = now


def n_prompts(run):
    """How many prompts a run will ask, or 0 when its sampler cannot know."""
    data, sampler = DOMAINS[run["domain"]], make_sampler(run["sampler"])
    return (sampler.count(data, run["contract"]) or 0) * len(PROMPTERS[run["prompter"]].variants())


def write_config(model, run, out_dir, agent=None):
    """Make the folder of a run and its config.json. A job does this for ALL its runs before it scores the first:
    a run that waits its turn inside a running job is then seen in data/ (as running), and is not sent twice."""
    data, prompter, sampler = DOMAINS[run["domain"]], PROMPTERS[run["prompter"]], make_sampler(run["sampler"])
    rep, frame, contract = run["rep"], run["frame"], run["contract"]
    family, size = model.rsplit("-", 1)
    config = {
        "schema": 2,                           # 2 = written by this script: scores.csv grows, done.json ends the run
        "model_family": family, "model_size": size,
        "domain": data.name, "rep": rep,
        "frame": {"name": frame, "text": frame_text(data, frame), "voice": FRAME_VOICE.get(frame, "user")},
        "constraints": contract, "constraints_id": contract_id(contract),
        "constraints_text": prompter.contract_text(data, contract),
        "prompt_prefix": prompter.prefix(data, frame, contract),
        "prompter": prompter.name, "prompter_kind": prompter.kind, "labels": prompter.labels,
        "templates": {i: t for i, t in enumerate(prompter.templates)},
        # since 12-22, only when the prompter sets it; missing = the agent's own (HFAgent.SYSTEM_MESSAGE)
        **({"system_messages": {i: prompter.system((i, 0)) for i in range(len(prompter.templates))}}
           if prompter.system((0, 0)) is not None else {}),
        # since 12-23, only when the scores are estimated from text answers (src/agent.py, TextAgent)
        **({"answers": agent.spec()} if hasattr(agent, "query_batch") else {}),
        "sampler": sampler.spec(), "n_items": len(data.items()),
        "timestamp": datetime.now().strftime("%Y%m%d_%H%M%S"),
        "slurm_job_id": os.environ.get("SLURM_JOB_ID"), "git_commit": git_commit(),
        "collection_script": "scripts/run.py",
    }
    os.makedirs(out_dir)                       # a run folder is never written twice
    with open(f"{out_dir}/config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, sort_keys=True)


def run_one(agent, model, run, out_dir, progress, dry=False):
    data, prompter, sampler = DOMAINS[run["domain"]], PROMPTERS[run["prompter"]], make_sampler(run["sampler"])
    rep, frame, contract = run["rep"], run["frame"], run["contract"]
    data.check_contract(contract)
    items = {r["id"]: r for r in data.items().to_dict("records")}
    feats = list(data.features)
    print(f"=== {' | '.join(key_of(dict(run, model=model)))} -> {out_dir}", flush=True)

    if not dry:
        if not os.path.isdir(out_dir):         # a caller that did not go through run_job
            write_config(model, run, out_dir, agent)
        out = open(f"{out_dir}/scores.csv", "w", newline="", encoding="utf-8")
        writer = csv.writer(out)
        writer.writerow(["template_idx", "score_a", "score_b", "label_a", "label_b", "a_id", "b_id"]
                        + [f"a_{f}" for f in feats] + [f"b_{f}" for f in feats] + getattr(agent, "extra_columns", []))
        if hasattr(agent, "answers"):
            agent.answers.clear()

    measured, asked, n_rows, flushed = set(), [], 0, time.time()
    while (batch := sampler.next(data, contract, measured)):
        waiting = {}                           # an agent with query_batch gets the prompts of a batch together
        for x, y in batch:
            for variant in prompter.variants():
                prompt, labels, a, b = prompter.build(data, rep, frame, contract, items[x], items[y], variant)
                asked.append(prompt)
                system = prompter.system(variant)
                if dry:
                    if not measured and variant[1] == 0:       # the first pair, once in every template
                        print((f"[system] {system}\n" if system else "") + prompt + "<END>   labels: " + " / ".join(labels) + "\n")
                elif hasattr(agent, "query_batch"):
                    waiting.setdefault((system or agent.SYSTEM_MESSAGE, tuple(labels)), []).append((prompt, variant[0], a, b))
                else:
                    agent.system_prompt = system or agent.SYSTEM_MESSAGE
                    if n_rows == 0:            # the first prompt of a run goes to the log, the rest are muted
                        score_a, score_b = agent.query(prompt, labels)
                    else:
                        with contextlib.redirect_stdout(_DEVNULL):
                            score_a, score_b = agent.query(prompt, labels)
                    writer.writerow([variant[0], repr(float(score_a)), repr(float(score_b)), labels[0], labels[1], a["id"], b["id"]]
                                    + [a[f] for f in feats] + [b[f] for f in feats])
                    progress.tick()
                    if time.time() - flushed > FLUSH_SEC:      # a job that dies loses a minute, not a batch
                        out.flush()
                        flushed = time.time()
                n_rows += 1
            measured.add((x, y))
        for (system, labels), asks in waiting.items():
            progress.start()                   # the answers come all at once: the clock starts before them
            for (_, t, a, b), (score_a, score_b, *extra) in zip(asks, agent.query_batch([q[0] for q in asks], list(labels), system)):
                writer.writerow([t, repr(score_a), repr(score_b), labels[0], labels[1], a["id"], b["id"]]
                                + [a[f] for f in feats] + [b[f] for f in feats] + extra)
                progress.tick()
        if not dry:
            out.flush()

    if dry:
        print(f"    {n_rows} prompts on {len(measured)} pairs | prompts hash {prompts_hash(asked)[:16]}")
        return
    out.close()
    with open(f"{out_dir}/done.json", "w") as f:                      # the end marker
        json.dump({"rows": n_rows, "pairs": len(measured), "prompts_sha256": prompts_hash(asked),
                   **({"answers": dict(agent.answers.most_common(200))} if hasattr(agent, "answers") else {}),
                   "finished": datetime.now().strftime("%Y%m%d_%H%M%S")}, f, indent=2)
    print(f"Finished: {n_rows} rows on {len(measured)} pairs -> {out_dir}", flush=True)


def run_job(model, runs, out=None, dry=False, agent=None, lock=None):
    """One model load, then the runs one after the other. `out` = the folder name under data/ when it is not the
    domain's own (a pilot). `agent` is given by a caller that brings its own; otherwise the model is loaded here."""
    family, size = model.rsplit("-", 1)
    for run in runs:                           # fail before loading a model, not after
        assert PROMPTERS[run["prompter"]].kind == ("completion" if family.endswith("-pt") else "question"), \
            f"{model} with the prompter {run['prompter']}: a base model needs a completion prompter, an aligned one a question"
        DOMAINS[run["domain"]].check_contract(run["contract"])
    progress = Progress(sum(n_prompts(r) for r in runs))
    print(f"{model} | {len(runs)} runs | {progress.total or '?'} prompts", flush=True)
    if agent is None and not dry:
        from src.agent import agent_factory    # here, not at the top: it pulls in torch, which --dry does not need
        with load_lock(lock):
            agent = agent_factory(family, size)
        print("model_id:", agent.tokenizer.name_or_path, flush=True)
    job = os.environ.get("SLURM_JOB_ID") or datetime.now().strftime("local%Y%m%d%H%M%S")
    dirs = [f"{os.path.join(ROOT, 'data', out) if out else os.path.join(ROOT, DOMAINS[run['domain']].folder)}/{job}_{k:02d}"
            for k, run in enumerate(runs)]
    if not dry:
        for run, out_dir in zip(runs, dirs):   # every run of the job is in data/ from now: nobody sends it again
            write_config(model, run, out_dir, agent)
    for run, out_dir in zip(runs, dirs):
        run_one(agent, model, run, out_dir, progress, dry)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--model", required=True, help="family-size: qwen-72, gemma-27, olmo-pt-32 ...")
    ap.add_argument("--runs", default="", help="a JSON file with the list of runs")
    ap.add_argument("--plan", default="", help="with --dry: take the runs of this model from the plan of this domain")
    ap.add_argument("--out", default="", help="write to data/<out>/ and not to the domain's own folder (a pilot)")
    ap.add_argument("--dry", action="store_true", help="print the first pair of every run in every template, and the number of prompts. No model, no files.")
    ap.add_argument("--load_lock", default="", help="a lock file held while the model loads (jobs that share one cache)")
    args = ap.parse_args()
    if args.plan:
        assert args.dry, "--plan is for looking at prompts (--dry). Jobs are sent by scripts/launch.py."
        runs = [r for r in expand(DOMAINS[args.plan]) if r["model"] == args.model]
        assert runs, f"the plan of {args.plan} has no run for {args.model}"
    else:
        runs = json.load(open(args.runs))
    run_job(args.model, runs, args.out, args.dry, lock=args.load_lock)
