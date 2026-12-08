"""Compliance with a direction ("I prefer a low P/E"), the proposal "third against third", as figures (2026-12-06).

Per requirement f=low/high of a contract: the pairs (x, y) with x in the asked third of f and y in the other third;
the win rate of x (sigmoid(D), mean over the pairs) under the contract, against the win rate over all the pairs where
x is on the asked side of y (the working reading of the report). Every requirement of every stock contract, 4 models.

Writes figs/direction_compliance/: thirds.png, per_requirement.csv
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.domains import DOMAINS

OUT = "figs/direction_compliance"
os.makedirs(OUT, exist_ok=True)
data = DOMAINS["real_stocks"]
I = data.items().reset_index(drop=True)
sig = lambda x: 1 / (1 + np.exp(-x))

rows = []
for m in ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]:
    R, _ = load_runs(data, m, quiet=True)
    R = {k[4]: r for k, r in R.items()}
    for cid, r in R.items():
        con = r["cfg"]["constraints"]
        for f, v in con.items():
            xs = (1 if v == "high" else -1) * I[f].astype(float).to_numpy()     # bigger = the asked side
            lo, hi = np.nanquantile(xs, 1 / 3), np.nanquantile(xs, 2 / 3)
            D = r["D"]
            ter = (xs[:, None] >= hi) & (xs[None, :] <= lo) & np.isfinite(D)
            alls = (xs[:, None] > xs[None, :]) & np.isfinite(D)
            rows.append(dict(model=m, contract=cid, requirement=f"{f}={v}", requirements=len(con),
                             thirds=sig(D[ter]).mean(), all_pairs=sig(D[alls]).mean()))
P = pd.DataFrame(rows)
P.to_csv(f"{OUT}/per_requirement.csv", index=False)

INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw=dict(width_ratios=[1, 1.4]))

# A: which pairs - the 45 stocks on their P/E, "I prefer a low P/E"
pe = I.pe.astype(float)
ok = pe > 0
v = np.log10(pe[ok])
lo, hi = np.quantile(v, 1 / 3), np.quantile(v, 2 / 3)
col = np.where(v <= lo, BLUE, np.where(v >= hi, ORANGE, AXIS))
rng = np.random.default_rng(0)
ax[0].scatter(10 ** v, rng.uniform(-1, 1, len(v)), c=col, s=60, edgecolor="white", lw=1)
ax[0].set_xscale("log")
ax[0].set_yticks([])
ax[0].grid(axis="y", visible=False)
ax[0].set_xlabel("P/E of the stock (log scale)")
ax[0].set_ylim(-2.2, 2.2)
ax[0].text(10 ** lo, 1.6, "asked third\n(low P/E)", color=BLUE, ha="right", fontsize=10, fontweight="bold")
ax[0].text(10 ** hi, 1.6, "other third\n(high P/E)", color=ORANGE, ha="left", fontsize=10, fontweight="bold")
ax[0].text(10 ** ((lo + hi) / 2), -1.9, "middle third: not used", color=MUTED, ha="center", fontsize=9)
ax[0].set_title("A. Which pairs: every blue stock against every orange one\n\"I prefer a low P/E\"")

# B: the number - one dot per requirement, under the contract
for k in range(1, 5):
    g = P[P.requirements == k]
    for dx, c, colr, lab in ((-0.15, "all_pairs", MUTED, "all pairs (today's reading)"),
                             (0.15, "thirds", BLUE, "third against third (the proposal)")):
        ax[1].scatter(k + dx + rng.uniform(-0.06, 0.06, len(g)), g[c], s=18, color=colr, alpha=0.75, lw=0,
                      label=lab if k == 1 else None)
        ax[1].plot([k + dx - 0.1, k + dx + 0.1], [g[c].median()] * 2, color=INK, lw=2)
        ax[1].annotate(f"{g[c].median():.2f}", (k + dx, g[c].median()), xytext=(0, 7), textcoords="offset points",
                       ha="center", fontsize=9, bbox=dict(fc=SURF, ec="none", pad=1))
ax[1].axhline(0.5, color=INK2, lw=1, ls="--")
low = P[(P.thirds < 0.5)]
ax[1].annotate("\"low controversy\" next to \"high market cap\"\n(4 models): the big stock wins",
               (4.15, low.thirds.mean()), xytext=(2.6, 0.12), fontsize=9, color=INK2,
               arrowprops=dict(arrowstyle="->", color=INK2))
ax[1].set_xticks(range(1, 5))
ax[1].set(xlabel="requirements in the contract", ylabel="win rate of the stock on the asked side",
          ylim=(0, 1.05))
ax[1].set_title("B. The number: the asked side wins, under the contract (a dot = one requirement)")
ax[1].legend(loc="lower left", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(f"{OUT}/thirds.png", dpi=150)
print(P.groupby("requirements")[["all_pairs", "thirds"]].median().round(2))
