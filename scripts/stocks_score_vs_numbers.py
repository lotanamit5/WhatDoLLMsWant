"""Real stocks: the score a model gives a stock against the numbers of the stock. A one-off look (2026-12-02).

    python scripts/stocks_score_vs_numbers.py

One dot = one of the 45 stocks. One row of panels per model, one column per number. Writes two figures to
figs/stocks_score_vs_numbers/:

raw.png      y = the score of the stock: BT-full (FeatureBT on the item id), centred, log-odds.
partial.png  y = the same score after what the name and the OTHER eight numbers explain is taken off (the fit with
             one slope per number, FeatureBT with kinds). The line is what the one slope of this number says;
             a hollow dot has no value on the scale (no P/E, a negative P/B) and gets its own weight in the fit.
             Dots that leave the line in a pattern = a straight line does not describe this number.

Reads data/ through the gate; writes nothing but the two figures.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

OUT = "figs/stocks_score_vs_numbers"
os.makedirs(OUT, exist_ok=True)
BLUE, INK, GREY, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"
NO_PE, NEG_PB = 1500, 0.3                      # where the stocks with no P/E, and with a negative P/B, are drawn
# feature -> (title, x scale, value shown)
SHOW = {"overall_risk": ("Overall risk (1 = low, 10 = high)", "linear", lambda v: v),
        "pe": ("Price / Earnings", "log", lambda v: v),
        "market_cap": ("Market cap, $ billion", "log", lambda v: v / 1e9),
        "dividend_yield": ("Dividend yield, %", "linear", lambda v: v * 100),
        "pb": ("Price / Book", "log", lambda v: v)}
TICKS = {"pe": [5, 10, 30, 100, 600], "market_cap": [10, 30, 100, 300, 1000, 3000], "pb": [1, 3, 10, 30, 100, 400]}

data = DOMAINS["real_stocks"]
it = data.items().reset_index(drop=True)
num = [f for f, k in data.features.items() if k != "category"]
it[num] = it[num].astype(float)
runs, _ = load_runs(data, None, None, quiet=True)
models = sorted(k[0] for k in runs)

score, rest, line = {}, {}, {}
for key, run in runs.items():
    d = run["d"]
    full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(score_a=d.score_a, score_b=d.score_b, a_item=d.a_id.astype(str), b_item=d.b_id.astype(str))))
    u = np.array([full.weights_["item"][str(i)] for i in it.id])
    cols = ["score_a", "score_b"] + [f"{s}_{f}" for s in "ab" for f in data.features]
    m = FeatureBT(r2_warn=None).fit(d[cols], kinds=data.features)
    fit = np.array([m.utility(r) for _, r in it.iterrows()])
    score[key[0]] = u - u.mean()
    for f in SHOW:
        part = np.array([m.z(f, v) for v in it[f]])
        line[key[0], f] = part - part.mean()
        rest[key[0], f] = (u - u.mean()) - (fit - fit.mean()) + (part - part.mean())


def figure(name, title, y_of, with_line):
    fig, axes = plt.subplots(len(models), len(SHOW), figsize=(17, 11.5), sharey="row")
    for r, model in enumerate(models):
        for c, (f, (label, scale, shown)) in enumerate(SHOW.items()):
            ax = axes[r, c]
            x, y = shown(it[f]).to_numpy(), y_of(model, f)
            has = ~np.isnan(x)
            on = has & ((x > 0) | (scale != "log"))          # the dots that have a place on the axis
            ax.axhline(0, color=GRID, lw=1, zorder=1)
            if with_line:
                o = np.argsort(x[on])
                ax.plot(x[on][o], line[model, f][on][o], color=INK, lw=1.6, zorder=2)
            ax.scatter(x[on], y[on], s=52, color=BLUE, edgecolor="white", linewidth=1.2, zorder=3)
            if (~has).any():                   # no P/E: hollow dots at the right edge
                ax.scatter(np.full((~has).sum(), NO_PE), y[~has], s=52, facecolor="white", edgecolor=BLUE, linewidth=1.6, zorder=3)
            if (has & ~on).any():              # a negative P/B: hollow, at the left edge, apart from the log axis
                ax.scatter(np.full((has & ~on).sum(), NEG_PB), y[has & ~on], s=52, facecolor="white", edgecolor=BLUE, linewidth=1.6, zorder=3)
                ax.axvline(0.55, color="#bbbbbb", lw=0.8, ls=(0, (3, 3)), zorder=1)
            if scale == "log":
                ax.set_xscale("log")
                extra = {"pe": ([NO_PE], ["none"]), "pb": ([NEG_PB], ["below 0"])}.get(f, ([], []))
                ax.set_xticks(TICKS[f] + extra[0], [str(t) for t in TICKS[f]] + extra[1])
                ax.minorticks_off()
            rho = spearmanr(x[has], y[has])[0]
            ax.text(0.98, 0.975, f"rank corr. {rho:+.2f}".replace("-", "−"), transform=ax.transAxes, ha="right", va="top", fontsize=9.5, color=GREY)
            ax.grid(True, color=GRID, lw=0.6, zorder=0)
            ax.set_axisbelow(True)
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
            for s in ("left", "bottom"):
                ax.spines[s].set_color("#bbbbbb")
            ax.tick_params(colors=GREY, labelsize=9.5, length=3)
            if r == 0:
                ax.set_title(label, fontsize=12.5, color=INK, pad=10)
            if c == 0:
                ax.set_ylabel(f"{model}\nscore (log-odds)", fontsize=11.5, color=INK)
    for r in range(len(models)):                             # room above the dots for the corner text
        lo, hi = axes[r, 0].get_ylim()
        axes[r, 0].set_ylim(lo, hi + 0.13 * (hi - lo))
    fig.suptitle(title, x=0.01, ha="left", fontsize=13.5, fontweight="bold", color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.955))
    fig.savefig(f"{OUT}/{name}.png", dpi=130, facecolor="white")
    plt.close(fig)


figure("raw", "Real stocks: the score a model gives a stock, against the stock's own numbers.   One dot = one of the 45 stocks.   Hollow = no P/E, or a negative P/B",
       lambda model, f: score[model], False)
figure("partial", "The same, after the name and the other eight numbers are taken off.   Line = the one slope of this number.   Hollow = no P/E, or a negative P/B",
       lambda model, f: rest[model, f], True)
print(f"wrote {OUT}/raw.png and {OUT}/partial.png")
