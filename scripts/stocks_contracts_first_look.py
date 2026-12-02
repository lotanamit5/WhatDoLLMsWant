"""Real stocks: does a model follow a contract that names a direction on a number? A first look (2026-12-02).

    python scripts/stocks_contracts_first_look.py

A contract here is "I prefer a low / high <number>." (overall risk, P/E, market cap, controversy). Per model and
number, three runs are compared: no contract, "low", "high". Two readings, both without any new definition:

weight      the weight of the number in the preference model (FeatureBT, one slope per number, for one standard
            deviation more). Followed = the weight moves to the side the contract names.
lower wins  the win rate of the stock with the LOWER value of the number, over the pairs where the two differ and
            both have a value. Win rate = sigmoid(D), so the slot is out of it. Followed = up under "low", down under "high".
others      how much the weights of the OTHER eight numbers moved: the mean of |weight under the contract - base weight|.

Prints the tables and writes figs/stocks_contracts_first_look/weights.png. Reads data/ through the gate.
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

OUT = "figs/stocks_contracts_first_look"
os.makedirs(OUT, exist_ok=True)
data = DOMAINS["real_stocks"]
items = data.items().reset_index(drop=True)
NUMS = [f for f, k in data.features.items() if k in ("number", "log")]
ASKED = list(data.phrases)                                   # the numbers that have contracts
NAME = dict(overall_risk="overall risk", pe="P/E", market_cap="market cap", controversy="controversy")
sig = lambda x: 1 / (1 + np.exp(-x))
runs, _ = load_runs(data, None, None, quiet=True)
models = sorted({k[0] for k in runs})

rows = []
slopes = {}                                                  # (model, contract id) -> the nine weights
for (model, _, _, _, cid, _), run in runs.items():
    d = run["d"]
    cols = ["score_a", "score_b"] + [f"{s}_{f}" for s in "ab" for f in data.features]
    slopes[model, cid] = pd.Series(FeatureBT(r2_warn=None).fit(d[cols], kinds=data.features).slopes_)
for model in models:
    for f in ASKED:
        x = items[f].astype(float).to_numpy()
        lower = (x[:, None] < x[None, :])                    # [i, j]: i has the lower value; a missing value is in no pair
        row = dict(model=model, number=NAME[f])
        for cid, tag in (("none", "base"), (f"{f}=low", "low"), (f"{f}=high", "high")):
            if (model, cid) not in slopes:
                continue
            D = runs[next(k for k in runs if k[0] == model and k[4] == cid)]["D"]
            row[f"w_{tag}"] = slopes[model, cid][f]
            row[f"lower_{tag}"] = sig(D[lower & np.isfinite(D)]).mean()
            if tag != "base":
                others = [g for g in NUMS if g != f]
                row[f"others_{tag}"] = (slopes[model, cid][others] - slopes[model, "none"][others]).abs().mean()
        rows.append(row)
T = pd.DataFrame(rows)
pd.set_option("display.width", 220)
fmt = lambda c: T[c].map(lambda v: "" if pd.isna(v) else (f"{v:.0%}" if c.startswith("lower") else f"{v:+.2f}")) if c in T else ""
show = pd.DataFrame({"model": T.model, "number": T.number,
                     "weight: base": fmt("w_base"), "low": fmt("w_low"), "high": fmt("w_high"),
                     "lower wins: base": fmt("lower_base"), "low ": fmt("lower_low"), "high ": fmt("lower_high"),
                     "others moved: low": fmt("others_low"), "high  ": fmt("others_high")})
print(show.to_string(index=False))
T.to_csv(f"{OUT}/table.csv", index=False)

# ---- the figure: one panel per number, the weight of that number in the three runs, per model
BLUE, INK, GREY, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"
SHADE = {"low": "#9cc6f3", "base": "#bdbdbd", "high": "#1b5fb0"}
fig, axes = plt.subplots(1, len(ASKED), figsize=(15, 4.3), sharey=True)
for ax, f in zip(axes, ASKED):
    t = T[T.number == NAME[f]].set_index("model").reindex(models)
    for k, tag in enumerate(("low", "base", "high")):
        if f"w_{tag}" in t:
            ax.bar(np.arange(len(models)) + (k - 1) * 0.27, t[f"w_{tag}"], width=0.25, color=SHADE[tag],
                   edgecolor="white", linewidth=1, label={"low": 'contract "low"', "base": "no contract", "high": 'contract "high"'}[tag], zorder=3)
    ax.axhline(0, color=INK, lw=0.8, zorder=4)
    ax.set_xticks(range(len(models)), models, fontsize=9.5, color=GREY)
    ax.set_title(NAME[f], fontsize=12.5, color=INK, pad=8)
    ax.grid(True, axis="y", color=GRID, lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(colors=GREY, labelsize=9.5, length=0)
axes[0].set_ylabel("weight of the number\n(log-odds for one sd more)", fontsize=10.5, color=INK)
axes[-1].legend(frameon=False, fontsize=9.5, loc="upper right")
fig.suptitle("Real stocks: the weight of a number with no contract, and when the contract asks for it low or high",
             x=0.01, ha="left", fontsize=13, fontweight="bold", color=INK)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(f"{OUT}/weights.png", dpi=130, facecolor="white")
print(f"\nwrote {OUT}/weights.png and {OUT}/table.csv")
