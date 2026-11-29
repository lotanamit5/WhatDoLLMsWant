"""One-off, 2026-11-28 (Lotan's request): take the PMI constant out of the stored scores of the old runs.

Runs collected up to 2026-08-12 stored   score = log p(label) - log prior(label),   the prior being one constant
per label and per run. So the stored margin was the real margin minus one constant C, and every analysis had to
recover C and add it back. This script rewrites scores.csv of those runs so that the stored scores are the
log-probabilities themselves, like every run collected since:

    score_a  <-  score_a - max(score_a)          score_b  <-  score_b - max(score_b)

(when a label saturates, log p = 0, so the largest stored score of a label is exactly minus its log prior).
Only these two columns change; every other character of the file stays. After it, C = max_b - max_a = 0.

A run is rewritten only if both labels saturate - the rule of pmi_c in scripts/gamma_per_contract.py: at least 1%
of the rows within 0.01 of the largest score, on each side - and every template reaches that largest score (within 0.01).
qwen-0.5 never saturates, so its constant is unknown: its runs are left as they were.
Not in scope: data/pmi_qwen (the May experiment that is about PMI) and data/gemma (old format, no config.json).

The originals are in git: the last commit before the one that adds this file.
What was done to each run is written to data/pmi_removed.csv.

Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/remove_pmi.py            lists what it would do
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/remove_pmi.py --write    rewrites the files
Running it again does nothing: a rewritten run has no score above 0.
"""
import hashlib
import io
import json
import os
import shutil
import sys

import pandas as pd

FOLDERS = ["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_num_vs_txt",
           "data/laptops_robustness_50prompts", "data/num_vs_txt"]
WRITE = "--write" in sys.argv
TOL, MIN_SAT = 0.01, 0.01
LOG = "data/pmi_removed.csv"
pd.set_option("display.width", 250, "display.max_rows", 500)

rows = []
for base in FOLDERS:
    for r in sorted(os.listdir(base)):
        cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
        if not (os.path.isfile(cf) and os.path.isfile(sc)):
            continue
        cfg = json.load(open(cf))
        text = open(sc).read()
        assert '"' not in text and "\r" not in text
        lines = text.split("\n")
        head = lines[0].split(",")
        ia, ib = head.index("score_a"), head.index("score_b")
        # the two maxima are read from the text with python's own float(), the same parser that rewrites the
        # numbers below - so the largest score of each label becomes exactly 0
        mA = max(float(ln.split(",")[ia]) for ln in lines[1:] if ln)
        mB = max(float(ln.split(",")[ib]) for ln in lines[1:] if ln)
        if max(mA, mB) <= 1e-9:                                      # log-probabilities already
            continue
        d = pd.read_csv(sc)
        satA, satB = (d.score_a > mA - TOL).mean(), (d.score_b > mB - TOL).mean()
        per_t = d.groupby("template_idx")[["score_a", "score_b"]].max()
        one_constant = (per_t.score_a > mA - TOL).all() and (per_t.score_b > mB - TOL).all()
        row = dict(folder=base, run=r, model=f"{cfg['model_family']}-{cfg['model_size']}", frame=cfg["frame"]["name"],
                   constraints_id=cfg["constraints_id"], timestamp=cfg["timestamp"], rows=len(d), max_a=mA, max_b=mB,
                   C=mB - mA, sat_a=round(satA, 4), sat_b=round(satB, 4),
                   sha256_before=hashlib.sha256(text.encode()).hexdigest())
        if min(satA, satB) < MIN_SAT or not one_constant:
            rows.append(dict(row, action="left: never saturates, the constant is unknown", sha256_after=""))
            continue
        out = [lines[0]]
        for ln in lines[1:]:
            if ln:
                p = ln.split(",")
                p[ia], p[ib] = repr(float(p[ia]) - mA), repr(float(p[ib]) - mB)
                ln = ",".join(p)
            out.append(ln)
        new = "\n".join(out)
        row = dict(row, action="rewritten", sha256_after=hashlib.sha256(new.encode()).hexdigest())
        n = pd.read_csv(io.StringIO(new), float_precision="round_trip")      # check the new text, also in the dry run
        other = [c for c in d.columns if c not in ("score_a", "score_b")]
        assert list(n.columns) == list(d.columns) and len(n) == len(d) and n[other].equals(d[other])
        assert (n.score_a - (d.score_a - mA)).abs().max() < 1e-9 and (n.score_b - (d.score_b - mB)).abs().max() < 1e-9
        assert n.score_a.max() == 0 and n.score_b.max() == 0, (base, r, n.score_a.max(), n.score_b.max())
        assert "np." not in new and "nan" not in new
        if WRITE:
            with open(sc + ".tmp", "w") as f:
                f.write(new)
            shutil.copymode(sc, sc + ".tmp")
            os.replace(sc + ".tmp", sc)
        rows.append(row)

T = pd.DataFrame(rows)
if len(T) == 0:
    print("no run with a stored score above 0 in", FOLDERS)
    sys.exit()
print(T.drop(columns=["sha256_before", "sha256_after", "timestamp"]).to_string(index=False))
print("\n", T.groupby(["action", "model"]).size().to_string(), sep="")
if WRITE:
    assert not os.path.exists(LOG), f"{LOG} exists - it is written once"
    T.to_csv(LOG, index=False)
    print(f"\nrewrote {(T.action == 'rewritten').sum()} runs, left {(T.action != 'rewritten').sum()}; wrote {LOG}")
else:
    print(f"\nDRY RUN: would rewrite {(T.action == 'rewritten').sum()} runs and leave {(T.action != 'rewritten').sum()}. Add --write to do it.")
