"""Compliance as a conjoint marginal mean (2026-12-07, after the literature review). Not agreed.

The marginal mean of Leeper, Hobolt and Tilley (2020), in our pairs: per requirement f = v, the win rate of an item
with v against an item with another level of f, the mean over ALL such measured pairs - every other feature free,
the other requirements of the contract too. No reference level, so no "favourite" and no hole.
(Leeper's own number also counts the pairs where both items have v; with D those are exactly 0.5, so they only pull
the number to 0.5. Left out here, so a full "yes" is 1.)
Compared with "the hardest level" (compliance_hardest_level_look.py): all else held to the contract, the lowest
level. Writes figs/compliance_marginal_means/: marginal_means.png, per_requirement.csv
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

OUT = "figs/compliance_marginal_means"
os.makedirs(OUT, exist_ok=True)
DOMS = {"synthetic_cars": "synthetic cars", "synthetic_laptops": "synthetic laptops", "real_laptops": "real laptops"}
MODELS = ["gemma-27", "olmo-32", "qwen-72"]
sig = lambda x: 1 / (1 + np.exp(-x))

rows = []
for dom in DOMS:
    data = DOMAINS[dom]
    I = data.items().reset_index(drop=True)
    for m in MODELS:
        R, _ = load_runs(data, m, quiet=True)
        frame, prompter = pd.Series([(k[3], k[5]) for k in R if k[4] != "none"]).value_counts().index[0]
        R = {k[4]: r for k, r in R.items() if (k[3], k[5]) == (frame, prompter)}
        none = R["none"]
        for cid, c in R.items():
            if cid == "none":
                continue
            con = c["cfg"]["constraints"]
            both = np.isfinite(c["D"]) & np.isfinite(none["D"])
            for f, v in con.items():
                use = (I[f].values == v)[:, None] & (I[f].values != v)[None, :] & both
                rows.append(dict(domain=DOMS[dom], model=m, contract=cid, requirement=f"{f}={v}",
                                 requirements=len(con), pairs=int(use.sum()),
                                 mm_before=sig(none["D"][use]).mean(), mm_after=sig(c["D"][use]).mean()))
P = pd.DataFrame(rows)
H = pd.read_csv("figs/compliance_hardest_level/per_requirement.csv")
P = P.merge(H[["domain", "model", "contract", "requirement", "fits", "today", "hardest", "mean_levels"]],
            on=["domain", "model", "contract", "requirement"])
P.to_csv(f"{OUT}/per_requirement.csv", index=False)

pd.set_option("display.width", 220)
print(P.groupby(["fits", "requirements"])[["mm_after", "hardest", "today"]].agg(["median", "count"]).round(2))
print(P.groupby("domain")[["mm_before", "mm_after", "hardest"]].median().round(2))
print(P[P.today < 0.5][["domain", "model", "contract", "requirement", "mm_after", "hardest", "today"]].round(2))
print("MM below 0.9:")
print(P[P.mm_after < 0.9][["domain", "model", "contract", "requirement", "mm_after", "hardest", "today"]].round(2))

# ------------------------------------------------------------------ the figure
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 2, figsize=(13, 5.2))

# A: the marginal mean against the hardest level, one dot per requirement
fail = P.today < 0.5
for fits, colr, lab in ((False, "#b5b3aa", "against the model"), (True, "#2a9d5c", "the contract fits the model")):
    q = P[P.fits == fits]
    ax[0].scatter(q.hardest, q.mm_after, s=16, color=colr, alpha=0.7, lw=0, label=f"{lab} ({len(q)})")
q = P[fail]
ax[0].scatter(q.hardest, q.mm_after, s=60, facecolor="none", edgecolor=INK, lw=1.1,
              label=f"fails today ({len(q)})")
ax[0].plot([0, 1], [0, 1], color=INK2, lw=0.8, ls=":")
ax[0].set(xlim=(-0.03, 1.03), ylim=(-0.03, 1.03), xlabel="the hardest level (all else held to the contract)",
          ylabel="marginal mean (all else free)")
ax[0].set_title("A. Every requirement, 3 domains x 3 models")
ax[0].legend(loc="lower right", frameon=False, fontsize=9)

# B: the failures - today, the marginal mean, the hardest level
q = P[fail].sort_values("hardest").reset_index(drop=True)
yy = np.arange(len(q))
for j, (col, colr, lab) in enumerate((("today", MUTED, "today (against the favourite)"),
                                      ("mm_after", ORANGE, "marginal mean"), ("hardest", BLUE, "the hardest level"))):
    ax[1].barh(yy + (j - 1) * 0.26, q[col], height=0.25, color=colr, label=lab)
    for yv, a in zip(yy, q[col]):
        ax[1].text(a + 0.01, yv + (j - 1) * 0.26, f"{a:.2f}", va="center", fontsize=7.5, color=INK2)
ax[1].set_yticks(yy, [f"{r.model}, {r.domain}\n\"{r.requirement.split('=')[1]}\" in {r.contract.replace('+', ' + ')}"
                      for r in q.itertuples()], fontsize=8)
ax[1].axvline(0.5, color=INK2, lw=0.8, ls=":")
ax[1].set(xlim=(0, 1.08), xlabel="win rate of the requested level, under the contract")
ax[1].grid(axis="y", visible=False)
ax[1].invert_yaxis()
ax[1].set_title("B. The requirements that fail today")
ax[1].legend(loc="upper center", bbox_to_anchor=(0.4, -0.11), ncol=3, frameon=False, fontsize=8.5)
fig.tight_layout()
fig.savefig(f"{OUT}/marginal_means.png", dpi=150, bbox_inches="tight")
