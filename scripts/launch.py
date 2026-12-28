"""Launch what is missing: the plan of a domain, minus the runs that are already in data/.

    python scripts/launch.py <domain> dry        show what is wanted, what exists, and the jobs that would be sent
    python scripts/launch.py <domain>            SEND them. The whole server is ours (SLURM removes `public` jobs)
    python scripts/launch.py <domain> free       send, using only the GPUs that are free now

The plan is the `plan` of the domain in src/domains.py: models, reps, frames, prompters, contracts. Nothing is
written by hand and nothing that is done is sent again: run the same line twice and the second time it sends nothing.

    <domain>           may be several, a,b,c: every model is then loaded once for all of them
    --retry            also send the runs that started and did not finish, and the broken ones (complete, but they
                       fail the run check). NEVER by default: a stopped run may still be running.
    --models a,b       only these models of the plan
    --contracts a,b    only these contracts of the plan, by their id ("none", "pe=low"). Also the way to put one
                       model on two servers: half of its contracts in each call
    --out <name>       a pilot: write to data/<name>/ and count only what is there (the domain's own runs are not touched)
    --sample <n>       measure n pairs per run, not the design's pairs (a pilot)
    --pairs <folder>   measure the pairs of <folder>/<contract id>.csv (two columns of item ids), not the design's; a
                       contract with no file is not sent. Always with --out: next to the domain's own run it would be
                       a second run with the same key, and the gate refuses both
    --server <name>    default heraclitus. `diogenes` = the lab workstation (managers/diogenes.py): run it there
    --min-minutes <n>  a model's runs are split into parallel jobs only while each keeps n minutes of scoring (30)

This file is the border: above it the pipeline knows domains and runs, below it (scripts/managers/) only servers.
Run it on the newton login node (--server diogenes: on diogenes). Then:  python scripts/check_runs.py <domain>
"""
import argparse
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.append(os.path.dirname(__file__))
from managers import diogenes, newton
from run import n_prompts
from src.auxiliary import run_status
from src.domains import DOMAINS

ap = argparse.ArgumentParser()
ap.add_argument("domain", help="one, or several with commas: one launch, so every model is loaded once for all of them")
ap.add_argument("mode", nargs="?", default="all", choices=["all", "free", "dry"])
ap.add_argument("--retry", action="store_true")
ap.add_argument("--models", default="")
ap.add_argument("--contracts", default="")
ap.add_argument("--out", default="")
ap.add_argument("--sample", type=int, default=0)
ap.add_argument("--pairs", default="")
ap.add_argument("--server", default="heraclitus")
ap.add_argument("--min-minutes", type=float, default=30)
args = ap.parse_args()
names = args.domain.split(",")
assert not args.pairs or args.out, "--pairs needs --out"
assert set(names) <= set(DOMAINS), f"unknown domain in {names}. There are: {sorted(DOMAINS)}"

runs = []
for data in [DOMAINS[x] for x in names]:
    wanted, extra = run_status(data, f"data/{args.out}" if args.out else None)
    if args.models:
        wanted = wanted[[k[0] in args.models.split(",") for k in wanted.key]]
    if args.contracts:
        wanted = wanted[[k[4] in args.contracts.split(",") for k in wanted.key]]
    if args.pairs:
        wanted = wanted[[os.path.isfile(f"{newton.ROOT}/{args.pairs}/{k[4]}.csv") for k in wanted.key]]
    n = wanted.state.value_counts()
    print(f"{data.name}{' in data/' + args.out if args.out else ''}: wanted {len(wanted)} | "
          + " | ".join(f"{s} {n.get(s, 0)}" for s in ("done", "running", "stopped", "broken", "missing")))
    for _, r in wanted[wanted.state.isin(["running", "stopped", "broken"])].iterrows():
        print(f"   {r.state:8} {' | '.join(r.key)}   {' '.join(r.folders)}")
    if (n.get("stopped", 0) or n.get("broken", 0)) and not args.retry:
        print("   the stopped and broken runs are NOT sent again by themselves. To send them: --retry")
    send = wanted[wanted.state.isin(["missing", "stopped", "broken"] if args.retry else ["missing"])]
    for key, r in zip(send.key, send.run):
        if args.sample:
            r = dict(r, sampler={"name": "uniform", "n": args.sample})
        if args.pairs:
            r = dict(r, sampler={"name": "file", "path": f"{args.pairs}/{key[4]}.csv"})
        model = r["model"]
        runs.append(dict(model=model, prompts=n_prompts(r), folder=args.out or data.folder.split("/", 1)[1],
                         run={k: v for k, v in r.items() if k != "model"}))
if not runs:
    print("nothing to send.")
    sys.exit()
print(f"to send: {len(runs)} runs, {sum(r['prompts'] for r in runs):,} prompts, "
      f"{len({r['model'] for r in runs})} models: {', '.join(sorted({r['model'] for r in runs}))}\n")
manager = diogenes if args.server == diogenes.HOST else newton
manager.launch(runs, args.mode, server=args.server, min_minutes=args.min_minutes, out=args.out)
