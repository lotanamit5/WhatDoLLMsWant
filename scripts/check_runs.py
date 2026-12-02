"""The run check: are the runs of a domain there, complete and sane? One script for every domain.

    python scripts/check_runs.py <domain>                 every run of the domain, old and new
    python scripts/check_runs.py <domain> --out <name>    the runs in the pilot folder data/<name>/
    python scripts/check_runs.py <domain> --model qwen-72

Reads data/ only; writes nothing. Three parts:
1. The plan against data/: wanted / done / running / stopped / broken / missing, and the runs that are not done.
   (broken = complete, but it fails a check of part 2 below.)
2. Structure, per run (pass or fail - the same checks are THE GATE of the report, src.auxiliary.load_runs):
   complete, no missing score, scores are log-probabilities, the items are the frozen ones, every pair was asked
   in every variant (both orders, every template), the prompt is what the run recorded, one complete run per key.
3. Sanity, per run (numbers, no pass / fail):
   saturated   rows where the winning answer has log-probability above -0.01
   slot 1      rows where the first slot wins
   meets wins  the win rate of the item that meets the contract, on the pairs where exactly one item meets it:
               the same pairs with no contract -> under the contract   (win rate = sigmoid(D), position-free)
"""
import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs, run_status
from src.domains import DOMAINS
from src.parts import contract_id

ap = argparse.ArgumentParser()
ap.add_argument("domain", choices=sorted(DOMAINS))
ap.add_argument("--out", default="", help="look in data/<out>/ (a pilot folder) and not in the domain's own folders")
ap.add_argument("--model", default="")
args = ap.parse_args()
data = DOMAINS[args.domain]
folder = f"data/{args.out}" if args.out else None
pd.set_option("display.width", 250, "display.max_rows", 1000, "display.max_colwidth", 60)

# ---- 1. the plan against data/
runs, found = load_runs(data, None, folder, quiet=True)
wanted, extra = run_status(data, folder, found)
if args.model:
    wanted, extra = wanted[[k[0] == args.model for k in wanted.key]], extra[[k[0] == args.model for k in extra.key]]
n = wanted.state.value_counts()
print(f"{data.name}: wanted {len(wanted)} | " + " | ".join(f"{s} {n.get(s, 0)}" for s in ("done", "running", "stopped", "broken", "missing"))
      + f" | found and not in the plan {len(extra)}")
for _, r in wanted[wanted.state != "done"].iterrows():
    print(f"   {r.state:8} {' | '.join(r.key)}   {' '.join(r.folders)}")

# ---- 2 and 3. every run found
if args.model:
    found = found[[k[0] == args.model for k in found.key]]
if found.empty:
    print("\nno runs found yet.")
    sys.exit()
sig = lambda x: 1 / (1 + np.exp(-x))
rows = []
for _, f in found.sort_values("key").iterrows():
    model, _, rep, frame, cid, prompter = f.key
    row = dict(model=model, rep=rep, frame=frame, prompter=prompter, contract=cid, check=f.fails or "ok",
               plan="" if f.key in set(wanted.key) else "not in the plan")
    run = None if f.fails else runs[f.key]
    if run is not None:
        d, D, con = run["d"], run["D"], run["cfg"]["constraints"]
        row.update(rows=len(d), pairs=int(np.isfinite(D).sum() // 2), templates=len(run["Mt"]),
                   saturated=f"{(d[['score_a', 'score_b']].max(axis=1) > -0.01).mean():.0%}",
                   slot1=f"{(d.score_a > d.score_b).mean():.0%}")
        none = runs.get((model, data.name, rep, frame, "none", prompter))
        if con and none is not None:
            ok = data.meets(con)
            use = ok[:, None] & ~ok[None, :] & np.isfinite(D) & np.isfinite(none["D"])
            if use.any():
                row["meets_wins"] = f"{sig(none['D'][use]).mean():.0%} -> {sig(D[use]).mean():.0%}"
    rows.append(dict(row, folder=f.folder.split("/", 1)[1]))
T = pd.DataFrame(rows)
T = T[[c for c in T.columns if c != "folder"] + ["folder"]]
for c in ("rows", "pairs", "templates"):
    if c in T:
        T[c] = T[c].map(lambda x: "" if pd.isna(x) else str(int(x)))
print()
print(T.fillna("").to_string(index=False))
bad = T[T.check != "ok"]
print(f"\n{len(T)} runs found: {len(T) - len(bad)} pass the gate, {len(bad)} do not" + ("" if bad.empty else ":"))
for why, k in bad.check.value_counts().items():
    print(f"   {k:3} x {why}")
