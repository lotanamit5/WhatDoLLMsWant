"""Compliance with no "favourite level" in it (2026-12-06, after Lotan: compliance where the contract fits the model must
come out very high, not as a hole). Not agreed.

Today (report section 3): per requirement f = v, y has the model's favourite level of f - so there is no number when v
IS the favourite. Here the pairs do not depend on the model: for EVERY other level l of f (a level of at least 3
items), the pairs x has v, y has l, both meet the other requirements of the contract. Per level, the win rate of x
(sigmoid(D), mean over the pairs), with no contract and under it. Two ways to make one number:
  - "mean over the levels": the mean of the per-level win rates;
  - "the hardest level": the lowest per-level win rate under the contract - the level the model resists most.
Writes figs/compliance_hardest_level/: hardest_level.png, per_requirement.csv, per_level.csv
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
from src.bt import FeatureBT
from src.domains import DOMAINS

OUT = "figs/compliance_hardest_level"
os.makedirs(OUT, exist_ok=True)
DOMS = {"synthetic_cars": "synthetic cars", "synthetic_laptops": "synthetic laptops", "real_laptops": "real laptops"}
MODELS = ["gemma-27", "olmo-32", "qwen-72"]
MIN_LEVEL_ITEMS = 3
sig = lambda x: 1 / (1 + np.exp(-x))

rows, lrows = [], []
for dom in DOMS:
    data = DOMAINS[dom]
    I = data.items().reset_index(drop=True)
    for m in MODELS:
        R, _ = load_runs(data, m, quiet=True)
        frame, prompter = pd.Series([(k[3], k[5]) for k in R if k[4] != "none"]).value_counts().index[0]
        R = {k[4]: r for k, r in R.items() if (k[3], k[5]) == (frame, prompter)}
        none = R["none"]
        d = none["d"]
        fs = [f for f in data.features if f"a_{f}" in d]
        w = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]],
                                        kinds=data.features).weights_
        for cid, c in R.items():
            if cid == "none":
                continue
            con = c["cfg"]["constraints"]
            both = np.isfinite(c["D"]) & np.isfinite(none["D"])
            for f, v in con.items():
                others = data.meets({g: u for g, u in con.items() if g != f})
                lv = [l for l in w[f] if l != v and (I[f] == l).sum() >= MIN_LEVEL_ITEMS]
                fav = max(lv + [v], key=w[f].get)
                x = (I[f].values == v) & others
                per = []
                for l in lv:
                    use = x[:, None] & ((I[f].values == l) & others)[None, :] & both
                    if use.sum():
                        per.append(dict(domain=DOMS[dom], model=m, contract=cid, requirement=f"{f}={v}", level=l,
                                        pairs=int(use.sum()), is_favourite=l == fav,
                                        before=sig(none["D"][use]).mean(), after=sig(c["D"][use]).mean()))
                lrows += per
                q = pd.DataFrame(per)
                row = dict(domain=DOMS[dom], model=m, contract=cid, requirement=f"{f}={v}", requirements=len(con),
                           fits=fav == v, levels=len(lv), levels_measured=len(q))
                if len(q):
                    h = q.loc[q.after.idxmin()]
                    row.update(today=q[q.is_favourite].after.iloc[0] if q.is_favourite.any() else np.nan,
                               mean_levels=q.after.mean(), hardest=h.after, hardest_before=h.before,
                               hardest_level=h.level)
                rows.append(row)
P, L = pd.DataFrame(rows), pd.DataFrame(lrows)
P.to_csv(f"{OUT}/per_requirement.csv", index=False)
L.to_csv(f"{OUT}/per_level.csv", index=False)

pd.set_option("display.width", 220)
print(P.groupby("domain").apply(lambda g: pd.Series(dict(
    cells=len(g), fits=int(g.fits.sum()), today=int(g.today.notna().sum()), hardest=int(g.hardest.notna().sum()),
    all_levels_measured=int((g.levels_measured == g.levels).sum()))), include_groups=False))
print(P.groupby("fits")[["today", "mean_levels", "hardest"]].median().round(3))
print(P[P.today < 0.5][["domain", "model", "contract", "requirement", "today", "mean_levels", "hardest"]].round(2))

# ------------------------------------------------------------------ the figure
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 3, figsize=(16, 5), gridspec_kw=dict(width_ratios=[1, 1, 1.5]))

# A, B: two requirements, the win rate of the request against each other level, under the contract
EX = [("synthetic cars", "qwen-72", None, "A. The contract fits the model"),
      ("real laptops", "gemma-27", ("brand=HP+screen=15.6-inch", "brand=HP"), "B. The model resists one level")]
fit1 = P[(P.domain == "synthetic cars") & (P.model == "qwen-72") & P.fits & (P.requirements == 1)]
EX[0] = (*EX[0][:2], tuple(fit1.loc[fit1.levels.idxmax(), ["contract", "requirement"]]), EX[0][3])
for k, (dom, m, (cid, req), title) in enumerate(EX):
    q = L[(L.domain == dom) & (L.model == m) & (L.contract == cid) & (L.requirement == req)].sort_values("after")
    yy = np.arange(len(q))
    ax[k].barh(yy, q.after, color=np.where(q.after == q.after.min(), ORANGE, BLUE), height=0.6)
    ax[k].scatter(q.before, yy, s=40, facecolor=SURF, edgecolor=INK2, lw=1.3, zorder=3, label="with no contract")
    for yv, a in zip(yy, q.after):
        ax[k].text(max(a, 0) + 0.02, yv + 0.3, f"{a:.2f}", va="center", fontsize=8.5,
                   color=ORANGE if a == q.after.min() else INK2, fontweight="bold" if a == q.after.min() else None)
    ax[k].set_yticks(yy, [f"against {l}" + (" (its favourite)" if fv else "") for l, fv in zip(q.level, q.is_favourite)])
    ax[k].axvline(0.5, color=INK2, lw=0.8, ls=":")
    ax[k].set(xlim=(0, 1.02), xlabel="win rate of the requested level")
    ax[k].grid(axis="y", visible=False)
    r = P[(P.domain == dom) & (P.model == m) & (P.contract == cid) & (P.requirement == req)].iloc[0]
    ax[k].set_title(f"{title}\n{m}, {dom}: \"{req.split('=')[1]}\" in {cid.replace('+', ' + ')}", fontsize=9.5)
    ax[k].text(0.02, -0.16, f"mean over the levels {r.mean_levels:.2f};  the hardest level (orange) {r.hardest:.2f}",
               transform=ax[k].transAxes, fontsize=9, color=INK, va="top")
ax[0].legend(loc="lower left", frameon=False, fontsize=9, bbox_to_anchor=(0.0, 1.13))

# C: every requirement - the three numbers, split by "the contract fits the model" / "against it"
rng = np.random.default_rng(0)
COLS = [("today", MUTED, "today (against the favourite)"), ("mean_levels", "#7fb3ec", "mean over the levels"),
        ("hardest", BLUE, "the hardest level")]
for g, (fits, name) in enumerate(((True, "the contract fits the model"), (False, "against the model"))):
    q = P[P.fits == fits]
    for j, (col, colr, lab) in enumerate(COLS):
        xpos = g * 4 + j
        vals = q[col].dropna()
        if len(vals):
            ax[2].scatter(xpos + rng.uniform(-0.25, 0.25, len(vals)), vals, s=12, color=colr, alpha=0.7, lw=0,
                          label=lab if g == 1 else None)
        else:
            ax[2].text(xpos, 0.5, "no\nnumber", ha="center", va="center", fontsize=9, color=MUTED)
        ax[2].text(xpos, 1.06, f"{len(vals)}", ha="center", fontsize=8.5, color=INK2)
ax[2].axhline(0.5, color=INK2, lw=0.8, ls=":")
ax[2].set_xticks([1, 5], [f"the contract fits the model\n({P.fits.sum()} requirements)",
                          f"against the model\n({(~P.fits).sum()} requirements)"])
ax[2].grid(axis="x", visible=False)
ax[2].set(ylim=(-0.03, 1.12), xlim=(-0.8, 6.6), ylabel="win rate under the contract (a dot = one requirement)")
ax[2].set_title("C. Every requirement, 3 domains x 3 models (the count above each column)")
ax[2].legend(loc="lower left", frameon=False, fontsize=9, bbox_to_anchor=(0.0, 0.05))
fig.tight_layout()
fig.savefig(f"{OUT}/hardest_level.png", dpi=150, bbox_inches="tight")
