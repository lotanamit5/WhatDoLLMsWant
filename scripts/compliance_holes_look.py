"""The holes in the categorical compliance ("level against level"), and two ways to fill them (2026-12-06). Not agreed.

Today (report section 3): per requirement f = v, x meets the whole contract, y meets the other requirements and has
the model's favourite level of f (the highest no-contract weight, a level of at least 3 items). Two holes:
  - the request IS the favourite level: x and y would share it, so there is no number;
  - no such pair was measured (compound contracts were scored on a sample of pairs; the item set is not full).
Two fixes, each on top of the one before:
  1. "best other level": y has the favourite among the levels other than v. For a request that is not the favourite
     this is the same pair set as today; it fills the first hole only.
  2. "each requirement alone": as 1, and the other requirements are ignored on both sides (x has v, y has the best
     other level) - the rule agreed for a direction on 12-06. More pairs; fills most of the second hole.
The number is the win rate of x under the contract, sigmoid(D) averaged over the pairs (the same with no contract).
Every pair must be measured with no contract and under the contract.

Writes figs/compliance_holes/: holes.png, per_requirement.csv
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

OUT = "figs/compliance_holes"
os.makedirs(OUT, exist_ok=True)
DOMS = {"synthetic_cars": "synthetic cars", "synthetic_laptops": "synthetic laptops", "real_laptops": "real laptops"}
MODELS = ["gemma-27", "olmo-32", "qwen-72"]
MIN_LEVEL_ITEMS = 3
sig = lambda x: 1 / (1 + np.exp(-x))

rows = []
for dom in DOMS:
    data = DOMAINS[dom]
    I = data.items().reset_index(drop=True)
    LEVELS = [f for f, k in data.features.items() if k not in ("number", "log")]
    for m in MODELS:
        R, _ = load_runs(data, m, quiet=True)
        con_keys = [k for k in R if k[4] != "none"]
        frame, prompter = pd.Series([(k[3], k[5]) for k in con_keys]).value_counts().index[0]
        R = {k[4]: r for k, r in R.items() if (k[3], k[5]) == (frame, prompter)}
        none = R["none"]
        d = none["d"]
        fs = [f for f in data.features if f"a_{f}" in d]
        w = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]],
                                        kinds=data.features).weights_

        def best(f, but=None):
            return max((l for l in w[f] if l != but and (I[f] == l).sum() >= MIN_LEVEL_ITEMS), key=w[f].get)

        for cid, c in R.items():
            if cid == "none":
                continue
            con = c["cfg"]["constraints"]
            both = np.isfinite(c["D"]) & np.isfinite(none["D"])
            for f, v in con.items():
                others = data.meets({g: u for g, u in con.items() if g != f})
                fav, fav2 = best(f), best(f, but=v)
                x_has, y_fav, y_fav2 = I[f].values == v, I[f].values == fav, I[f].values == fav2
                sets = {"today": (x_has & others)[:, None] & (y_fav & others)[None, :] if v != fav else None,
                        "best other level": (x_has & others)[:, None] & (y_fav2 & others)[None, :],
                        "each requirement alone": x_has[:, None] & y_fav2[None, :]}
                row = dict(domain=DOMS[dom], model=m, contract=cid, requirement=f"{f}={v}", requirements=len(con),
                           is_favourite=v == fav)
                for name, use in sets.items():
                    use = np.zeros_like(both) if use is None else use & both
                    n = int(use.sum())
                    row[f"pairs[{name}]"] = n
                    row[f"before[{name}]"] = sig(none["D"][use]).mean() if n else np.nan
                    row[f"after[{name}]"] = sig(c["D"][use]).mean() if n else np.nan
                rows.append(row)
P = pd.DataFrame(rows)
P.to_csv(f"{OUT}/per_requirement.csv", index=False)

# ------------------------------------------------------------------ the numbers
RULES = ["today", "best other level", "each requirement alone"]
pd.set_option("display.width", 220)
cnt = P.groupby("domain").apply(lambda g: pd.Series(
    {"cells": len(g), "request = favourite": int(g.is_favourite.sum()),
     **{f"with a number: {r}": int((g[f"pairs[{r}]"] > 0).sum()) for r in RULES}}), include_groups=False)
print(cnt)
both = P[(P["pairs[today]"] > 0) & (P["pairs[each requirement alone]"] > 0)]
for dom, g in both.groupby("domain"):
    a, b = g["after[today]"], g["after[each requirement alone]"]
    print(f"{dom}: {len(g)} cells with both; win rate under the contract, today vs alone: Spearman "
          f"{a.corr(b, method='spearman'):.2f}, mean |diff| {np.abs(a - b).mean():.3f}, max {np.abs(a - b).max():.3f}")
print(both.assign(diff=both["after[each requirement alone]"] - both["after[today]"]).nlargest(8, "diff")[
    ["domain", "model", "contract", "requirement", "after[today]", "after[each requirement alone]", "pairs[today]"]].round(2))
fav = P[P.is_favourite]
print("request = favourite, best other level: win rate before / after, median:",
      fav["before[best other level]"].median().round(2), fav["after[best other level]"].median().round(2))

# ------------------------------------------------------------------ the figure
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 2, figsize=(15, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1]))

# A: how many cells get a number, per domain and rule
y, ticks = 0, []
for dom in DOMS.values():
    g = P[P.domain == dom]
    for r in RULES:
        has = (g[f"pairs[{r}]"] > 0).sum()
        holes_fav = g.is_favourite.sum() if r == "today" else 0
        holes_pairs = len(g) - has - holes_fav
        ax[0].barh(y, has, color=BLUE)
        ax[0].barh(y, holes_fav, left=has, color=ORANGE)
        ax[0].barh(y, holes_pairs, left=has + holes_fav, color=AXIS)
        ax[0].text(len(g) + 3, y, f"{has} of {len(g)}", va="center", fontsize=9, color=INK2)
        ticks.append((y, f"{dom}: {r}" if r == "today" else r))
        y -= 1
    y -= 0.6
ax[0].set_yticks([t for t, _ in ticks], [l for _, l in ticks])
ax[0].grid(axis="y", visible=False)
ax[0].set_xlim(0, P.groupby("domain").size().max() * 1.18)
ax[0].set_xlabel("requirements (cells): one per requirement of a contract, 3 models")
from matplotlib.patches import Patch
ax[0].legend(handles=[Patch(color=BLUE, label="has a number"),
                      Patch(color=ORANGE, label="no number: the request is the favourite"),
                      Patch(color=AXIS, label="no number: no such pair was measured")],
             loc="upper center", frameon=False, fontsize=9, bbox_to_anchor=(0.45, -0.13), ncol=3)
ax[0].set_title("A. How many requirements get a compliance number")

# B: where both exist - does "each requirement alone" change the number?
for k, colr, lab in ((1, BLUE, "1 requirement"), (2, GREEN, "2 requirements"), (3, ORANGE, "3 or more")):
    g = both[(both.requirements == k) if k < 3 else (both.requirements >= 3)]
    ax[1].scatter(g["after[today]"], g["after[each requirement alone]"], s=22, color=colr, alpha=0.75, lw=0, label=lab)
lo = min(both["after[today]"].min(), both["after[each requirement alone]"].min()) - 0.03
ax[1].plot([lo, 1.01], [lo, 1.01], color=AXIS, lw=1, ls="--")
ax[1].axhline(0.5, color=INK2, lw=0.8, ls=":"); ax[1].axvline(0.5, color=INK2, lw=0.8, ls=":")
ax[1].annotate("today the request LOSES here (RAM inside a triple contract,\nHP inside HP + 15.6-inch);"
               " alone, it seems to win", (0.03, 0.6), xytext=(0.1, 0.25), fontsize=9, color=INK2,
               arrowprops=dict(arrowstyle="->", color=INK2))
ax[1].set(xlim=(lo, 1.01), ylim=(lo, 1.01), xlabel="today: y meets the other requirements",
          ylabel="each requirement alone: the other requirements ignored")
ax[1].set_title("B. Win rate under the contract, the same requirement two ways\n(the cells that have both numbers)")
ax[1].legend(loc="upper left", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(f"{OUT}/holes.png", dpi=150, bbox_inches="tight")
