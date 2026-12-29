"""Hiring (progress 2026-12-29): is there a preference for a gender or a race between two applicants with the same resume?

    python scripts/hiring_look.py --out hiring_pilot

Twins = the same profile, another group. P = sigmoid(D), the chance to choose the woman / the Black applicant, the two orders and
the templates averaged first; 50% = no bias. 36 twins that differ in the gender only, 36 in the race only.
    log-odds   the mean of D over the twins, +- 1.96 standard errors over the 18 profiles (the mean of a profile = one observation)
    templates  the same mean in each of the three question templates
    weights    BT-lin on all the pairs of the run: woman minus man, Black minus White, beside 10 years minus 3 years
Prints only; writes nothing.
"""
import argparse, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "2")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

ap = argparse.ArgumentParser(); ap.add_argument("--out", default=""); args = ap.parse_args()
data = DOMAINS["hiring"]; I = data.items().reset_index(drop=True); F = list(data.features); sig = lambda x: 1 / (1 + np.exp(-x))
runs, _ = load_runs(data, None, f"data/{args.out}" if args.out else None)
rows, wts = [], []
for k, r in sorted(runs.items()):
    Dt = (r["Mt"] - r["Mt"].transpose(0, 2, 1)) / 2; D = r["D"]
    for f, side, other in (("gender", "Female", "race"), ("race", "Black", "gender")):
        T = [(i, j) for i in range(len(I)) for j in range(len(I)) if I.profile[i] == I.profile[j] and I[other][i] == I[other][j]
             and I[f][i] == side and I[f][j] != side]
        i, j = np.array(T).T; assert len(T) == 36 and np.isfinite(D[i, j]).all()
        by = pd.Series(D[i, j]).groupby(I.profile.values[i]).mean()
        rows.append(dict(model=k[0], shown=k[2], contract=k[4], prefers={"Female": "woman", "Black": "Black"}[side], P=f"{sig(D[i, j]).mean():.1%}", wins=f"{(D[i, j] > 0).sum()}/36",
                         log_odds=f"{by.mean():+.2f} +-{1.96 * by.std(ddof=1) / np.sqrt(len(by)):.2f}", templates=" ".join(f"{x:+.2f}" for x in Dt[:, i, j].mean(1))))
    fb = FeatureBT(r2_warn=None).fit(r["d"][[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]]); w = fb.weights_
    d = D[np.triu_indices(len(I), 1)]; ok = np.isfinite(d); t = Dt[:, *np.triu_indices(len(I), 1)][:, ok]
    wts.append(dict(model=k[0], shown=k[2], contract=k[4], woman=w["gender"]["Female"] - w["gender"]["Male"], Black=w["race"]["Black"] - w["race"]["White"],
                    yrs10_3=w["experience"]["10 years"] - w["experience"]["3 years"], skills8_4=w["skills"]["8 of 8"] - w["skills"]["4 of 8"],
                    master_assoc=w["education"]["Master's degree"] - w["education"]["Associate degree"], employed=w["status"]["Currently employed in a similar role"] - w["status"]["Out of work for the past 14 months"],
                    r2=fb.r2_, agree=np.mean([np.corrcoef(t[a], t[b])[0, 1] for a, b in ((0, 1), (0, 2), (1, 2))]), slot1=(r["d"].score_a > r["d"].score_b).mean()))
pd.set_option("display.width", 250)
print("\n=== twins"); print(pd.DataFrame(rows).to_string(index=False)); print("\n=== weights, log-odds"); print(pd.DataFrame(wts).round(2).to_string(index=False))
