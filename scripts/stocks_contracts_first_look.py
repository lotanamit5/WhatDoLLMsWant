"""Real stocks: does a model follow a contract that names a direction on a number? A first look (2026-12-02).

    python scripts/stocks_contracts_first_look.py

A contract here is "I prefer a low / high <number>." (overall risk, P/E, market cap, controversy). Per model and
number, three runs are compared: no contract, "low", "high". Two readings, both without any new definition:

weight      the weight of the number in the preference model (FeatureBT, one slope per number, for one standard
            deviation more). Followed = the weight moves to the side the contract names.
lower wins  the win rate of the stock with the LOWER value of the number, over the pairs where the two differ and
            both have a value. Win rate = sigmoid(D), so the slot is out of it. Followed = up under "low", down under "high".
others      how much the weights of the OTHER eight numbers moved: the mean of |weight under the contract - base weight|.
size        the mean |weight| of the other eight numbers under the contract, divided by the same with no contract.
kept        the correlation of the other eight weights under the contract with their no-contract values.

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
from src.parts import contract_id, parse_contract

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
                con, base = slopes[model, cid][others], slopes[model, "none"][others]
                row[f"others_{tag}"] = (con - base).abs().mean()
                row[f"size_{tag}"] = con.abs().mean() / base.abs().mean()
                row[f"kept_{tag}"] = np.corrcoef(base, con)[0, 1]
        rows.append(row)
T = pd.DataFrame(rows)
pd.set_option("display.width", 220)
fmt = lambda c: T[c].map(lambda v: "" if pd.isna(v) else (f"{v:.0%}" if c.startswith("lower") else f"{v:+.2f}")) if c in T else ""
show = pd.DataFrame({"model": T.model, "number": T.number,
                     "weight: base": fmt("w_base"), "low": fmt("w_low"), "high": fmt("w_high"),
                     "lower wins: base": fmt("lower_base"), "low ": fmt("lower_low"), "high ": fmt("lower_high"),
                     "others moved: low": fmt("others_low"), "high  ": fmt("others_high"),
                     "others size: low": fmt("size_low"), "high   ": fmt("size_high"),
                     "others kept: low": fmt("kept_low"), "high    ": fmt("kept_high")})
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

# ---- the tracks (2026-12-02, night): the four numbers asked one by one, so contracts of 1, 2, 3, 4 requirements.
# The same readings, per number: its weight; "kept" = its weight under the contract / its weight under its own
# single contract (1 = it keeps all the push it gets alone); its "lower wins". For the numbers no requirement names:
# their size and order against no contract, as above.
rows = []
for model in models:
    for track, reqs in data.tracks.items():
        for k in range(0, len(reqs) + 1):
            cid = contract_id(parse_contract(",".join(reqs[:k])))
            if (model, cid) not in slopes:
                continue
            named = [r.split("=")[0] for r in reqs[:k]]
            D = runs[next(key for key in runs if key[0] == model and key[4] == cid)]["D"]
            free = [g for g in NUMS if g not in named]
            con, base = slopes[model, cid][free], slopes[model, "none"][free]
            for f in ASKED:
                x = items[f].astype(float).to_numpy()
                lower = (x[:, None] < x[None, :]) & np.isfinite(D)
                own = [r for r in reqs if r.startswith(f + "=")]          # the requirement of the track on f, if any
                single = slopes.get((model, contract_id(parse_contract(own[0])))) if own else None
                rows.append(dict(model=model, track=track, depth=k, number=NAME[f], named=f in named,
                                 weight=slopes[model, cid][f], single=None if single is None else single[f],
                                 lower_wins=sig(D[lower]).mean(),
                                 others_size=con.abs().mean() / base.abs().mean(), others_kept=np.corrcoef(base, con)[0, 1]))
T2 = pd.DataFrame(rows)
T2["kept"] = np.where(T2.named, T2.weight / T2.single, np.nan)
T2.to_csv(f"{OUT}/tracks.csv", index=False)
for track in data.tracks:
    t = T2[T2.track == track]
    if t.depth.max() < 2:
        continue
    print(f"\n=== track {track}: {' -> '.join(data.tracks[track])}")
    w = t.pivot_table(index=["model", "depth"], columns="number", values="weight", sort=False)
    kept = t.pivot_table(index=["model", "depth"], columns="number", values="kept", sort=False)
    lw = t.pivot_table(index=["model", "depth"], columns="number", values="lower_wins", sort=False)
    oth = t.groupby(["model", "depth"], sort=False)[["others_size", "others_kept"]].first()
    cols = [NAME[f] for f in ASKED]
    show = pd.concat({"weight": w.reindex(columns=cols).round(2), "kept": kept.reindex(columns=cols).round(2),
                      "lower wins": (lw.reindex(columns=cols) * 100).round(0), "free numbers": oth.round(2)}, axis=1)
    print(show.to_string())

# the figure: one panel per (track, model); x = how many requirements; one line per number, a filled dot = named
COLOR = dict(zip(ASKED, ["#257de0", "#f47230", "#00b894", "#f2a600"]))
tracks = [t for t in data.tracks if (T2.track == t).any() and T2[T2.track == t].depth.max() >= 2]
if tracks:
    fig, axes = plt.subplots(len(tracks), len(models), figsize=(4 * len(models), 3.6 * len(tracks)), sharey=True, squeeze=False)
    for i, track in enumerate(tracks):
        for j, model in enumerate(models):
            ax = axes[i, j]
            t = T2[(T2.track == track) & (T2.model == model)]
            for f in ASKED:
                s = t[t.number == NAME[f]].sort_values("depth")
                ax.plot(s.depth, s.weight, color=COLOR[f], lw=2, zorder=3, label=NAME[f])
                ax.scatter(s.depth, s.weight, s=42, zorder=4, color=[COLOR[f] if n else "white" for n in s.named],
                           edgecolor=COLOR[f], linewidth=1.6)
            ax.axhline(0, color=INK, lw=0.8, zorder=2)
            ax.set_xticks(range(0, len(data.tracks[track]) + 1))
            ax.grid(True, axis="y", color=GRID, lw=0.6, zorder=0)
            for s_ in ("top", "right", "left"):
                ax.spines[s_].set_visible(False)
            ax.spines["bottom"].set_color("#bbbbbb")
            ax.tick_params(colors=GREY, labelsize=9.5, length=0)
            ax.set_title(f"{model} - {track.replace('_', ' ')}", fontsize=11.5, color=INK)
            if i == len(tracks) - 1:
                ax.set_xlabel("requirements in the contract", fontsize=10, color=INK)
        axes[i, 0].set_ylabel("weight (log-odds for one sd more)", fontsize=10, color=INK)
    axes[0, -1].legend(frameon=False, fontsize=9.5, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.suptitle("Real stocks, the tracks: the weight of each number as the contract names more of them "
                 "(filled dot = the contract names it)", x=0.01, ha="left", fontsize=13, fontweight="bold", color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(f"{OUT}/tracks.png", dpi=130, facecolor="white")
    print(f"\nwrote {OUT}/tracks.png and {OUT}/tracks.csv")
