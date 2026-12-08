"""Consistency for a direction ("I prefer a low P/E"), as figures (2026-12-06). Not agreed yet.

A number has one weight (a slope), so the categorical consistency (the correlation of a free feature's level weights,
no contract against with it) has nothing to correlate inside one number. The working reading of the report (12-03):
the correlation (r) of the slopes of the free numbers - the numbers the contract does not name - no contract against
with it, one number per contract. (Measured from zero instead - the cosine, as a slope of 0 is a real zero - changes
almost nothing: medians 0.84 / -0.56 against 0.82 / -0.52, one contract of 72 differs by more than 0.3; kept in the csv.)

Reads the slopes from reports/real_stocks/<model>/numbers.csv (section "2 wants": FeatureBT, log-odds for one sd).
Writes figs/direction_consistency/: consistency.png, per_contract.csv
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "figs/direction_consistency"
os.makedirs(OUT, exist_ok=True)
MODELS = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]
BASE = {"market_cap": 1, "pe": -1, "overall_risk": -1, "controversy": -1}     # the sign of the base slope, all 4 models

S = []
for m in MODELS:
    d = pd.read_csv(f"reports/real_stocks/{m}/numbers.csv")
    d = d[(d.section == "2 wants") & d.metric.str.startswith("slope[")]
    S.append(d.assign(f=d.metric.str[6:-1])[["model", "contract", "f", "value"]])
S = pd.concat(S).pivot_table(index=["model", "contract"], columns="f", values="value")


def kind(cid):
    k = {(1 if r.split("=")[1] == "high" else -1) == BASE[r.split("=")[0]] for r in cid.split("+")}
    return "with the taste" if k == {True} else "against the taste" if k == {False} else "mixed"


rows = []
for (m, cid), w in S.iterrows():
    if cid == "none":
        continue
    free = [f for f in S.columns if f not in [r.split("=")[0] for r in cid.split("+")]]
    a, b = S.loc[(m, "none"), free].to_numpy(), w[free].to_numpy()
    rows.append(dict(model=m, contract=cid, kind=kind(cid), requirements=cid.count("+") + 1, free=len(free),
                     r=np.corrcoef(a, b)[0, 1], cosine=a @ b / np.sqrt(a @ a * b @ b),
                     flipped=(np.sign(a) != np.sign(b)).sum(), size=np.abs(b).mean() / np.abs(a).mean()))
P = pd.DataFrame(rows)
P.to_csv(f"{OUT}/per_contract.csv", index=False)

INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 3, figsize=(16, 5), gridspec_kw=dict(width_ratios=[1, 1, 1.4]))

# A, B: one model, two contracts - every free number: its slope with no contract (x) against under the contract (y)
NAMES = {"market_cap": "market cap", "pe": "P/E", "dividend_yield": "dividend", "pb": "P/B", "ps": "P/S", "beta": "beta",
         "esg_risk": "ESG risk", "controversy": "controversy", "overall_risk": "overall risk"}
for k, (cid, title) in enumerate((("overall_risk=low", "A. \"low overall risk\" (with the taste)"),
                                  ("overall_risk=high", "B. \"high overall risk\" (against the taste)"))):
    m = "qwen-72"
    free = [f for f in S.columns if f != "overall_risk"]
    a, b = S.loc[(m, "none"), free], S.loc[(m, cid), free]
    flip = np.sign(a) != np.sign(b)
    lim = 3
    ax[k].axhline(0, color=INK2, lw=0.8); ax[k].axvline(0, color=INK2, lw=0.8)
    ax[k].plot([-lim, lim], [-lim, lim], color=AXIS, lw=1, ls="--")
    ax[k].scatter(a, b, s=55, color=np.where(flip, ORANGE, BLUE), edgecolor="white", lw=1, zorder=3)
    for f in free:
        ax[k].annotate(NAMES[f], (a[f], b[f]), xytext=(5, 3), textcoords="offset points", fontsize=8.5, color=INK2)
    q = P[(P.model == m) & (P.contract == cid)].iloc[0]
    ax[k].set(xlim=(-lim, lim), ylim=(-lim, lim), xlabel="slope with no contract", ylabel="slope under the contract")
    ax[k].set_title(f"{title}\nqwen-72; orange = changed its sign; r = {q.r:+.2f}", fontsize=10)

# C: the number - one dot per (model, contract)
rng = np.random.default_rng(0)
KINDS = ["with the taste", "mixed", "against the taste"]
for k, kd in enumerate(KINDS):
    g = P[P.kind == kd]
    ax[2].scatter(k + rng.uniform(-0.12, 0.12, len(g)), g.r, s=24, color=BLUE, alpha=0.75, lw=0)
    ax[2].plot([k - 0.18, k + 0.18], [g.r.median()] * 2, color=INK, lw=2)
    ax[2].annotate(f"median {g.r.median():+.2f}", (k + 0.2, g.r.median()), va="center", fontsize=9,
                   bbox=dict(fc=SURF, ec="none", pad=1))
ax[2].axhline(0, color=INK2, lw=1, ls="--")
ax[2].set_xticks(range(3), [f"{kd}\n({(P.kind == kd).sum() // 4} contracts)" for kd in KINDS])
ax[2].set(ylabel="r of the free numbers' slopes  (1 = the same, −1 = reversed)", ylim=(-1.05, 1.1), xlim=(-0.5, 2.7))
ax[2].set_title("C. The number: one dot per contract and model (all 4 models)")
fig.tight_layout()
fig.savefig(f"{OUT}/consistency.png", dpi=150)

pd.set_option("display.width", 200)
print(P.groupby("kind")[["r", "cosine", "flipped", "free", "size"]].median().round(2))
print(P[(P.r - P.cosine).abs() > 0.3][["model", "contract", "r", "cosine", "flipped"]].round(2))
