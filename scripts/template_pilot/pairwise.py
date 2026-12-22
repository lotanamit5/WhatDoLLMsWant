"""For each of the 8 pilot runs (no contract): two 25 x 25 matrices between the wordings.
1. direction: the share of the measured item pairs where D has the same sign in both wordings. A pair is left out of a
   wording pair when abs(D) < NEAR in either of the two wordings; how many were left out is written too.
2. BT models: BT-lin fitted on every wording alone (as in weights_summary.csv), Pearson and Spearman between the weight vectors.
-> reports/template_pilot/pairwise/<domain>_<model>_{direction,left_out,pearson,spearman}.csv, _heatmap.png, _summary.csv,
   and summary.csv (all 8 runs together)"""
import os
import sys
from itertools import combinations
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
import weights as W  # noqa: E402

NEAR = 0.5                      # log-odds: "close to 0"; below the sigma of every run (0.52 to 2.36)
DIR = os.path.join(A.OUT, "pairwise")
NAMES = {"direction": "same direction, %", "pearson": "Pearson of the weights", "spearman": "Spearman of the weights"}


def one(args):
    dom, model = args
    data = A.DOMAINS[dom]
    runs, _ = A.load_runs(data, model=model, quiet=True)
    run = runs[next(k for k in runs if k[4] == "none" and k[5] == "paraphrase_25")]
    i, j, Dt, _ = A.halves(run["Mt"].astype(np.float64))
    Wt = W.per_wording(data, run)
    assert len(Wt) == A.NT and Wt.notna().all().all()
    n = A.NT
    out = {q: np.eye(n) * (100 if q == "direction" else 1) for q in NAMES}
    out["left_out"] = np.zeros((n, n))
    for a, b in combinations(range(n), 2):
        keep = (abs(Dt[a]) >= NEAR) & (abs(Dt[b]) >= NEAR)
        same = 100 * (np.sign(Dt[a][keep]) == np.sign(Dt[b][keep])).mean()
        p = np.corrcoef(Wt.iloc[a], Wt.iloc[b])[0, 1]
        s = spearmanr(Wt.iloc[a], Wt.iloc[b]).statistic
        for q, v in (("direction", same), ("pearson", p), ("spearman", s), ("left_out", (~keep).sum())):
            out[q][a, b] = out[q][b, a] = v
    tag = f"{dom}_{model}"
    for q, m in out.items():
        pd.DataFrame(m, index=range(n), columns=range(n)).to_csv(f"{DIR}/{tag}_{q}.csv")
    iu = np.triu_indices(n, 1)
    rows = []
    for q in NAMES:
        v = out[q][iu]
        k = v.argmin()
        rows.append(dict(domain=dom, model=model, measure=NAMES[q], mean=v.mean(), min=v.min(),
                         farthest_pair=f"{iu[0][k]} and {iu[1][k]}", pairs=len(i), weights=Wt.shape[1],
                         left_out_mean=out["left_out"][iu].mean() if q == "direction" else np.nan,
                         left_out_max=out["left_out"][iu].max() if q == "direction" else np.nan))
    S = pd.DataFrame(rows)
    S.to_csv(f"{DIR}/{tag}_summary.csv", index=False)

    plt = A.fig_style()
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    for ax, q in zip(axes, NAMES):
        m = out[q].copy()
        np.fill_diagonal(m, np.nan)
        im = ax.imshow(m, cmap="Blues", vmin=np.nanmin(m), vmax=np.nanmax(m))
        ax.set_title(f"{NAMES[q]}\nmean {np.nanmean(m):.{1 if q == 'direction' else 3}f}, min {np.nanmin(m):.{1 if q == 'direction' else 3}f}", fontsize=10)
        ax.set_xticks(range(0, n, 2))
        ax.set_yticks(range(0, n, 2))
        ax.grid(False)
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    axes[0].set_ylabel("wording")
    axes[1].set_xlabel("wording")
    fig.suptitle(f"{A.DNAME[dom]}, {model}: agreement between the 25 wordings (pairs with abs(D) < {NEAR} left out of the first)",
                 x=0.01, ha="left", fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{DIR}/{tag}_heatmap.png", dpi=140)
    plt.close(fig)
    return S


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True)
    with Pool(8) as p:
        S = pd.concat(p.map(one, [(d, m) for d in A.DOMS for m in A.MODELS]))
    S.to_csv(f"{DIR}/summary.csv", index=False)
    print(S.round(3).to_string(index=False))
