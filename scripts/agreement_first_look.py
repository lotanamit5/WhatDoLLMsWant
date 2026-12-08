"""Agreement, a first look (2026-12-05): the proposed definition on the real stocks, before it is agreed.

Agreement of two measurements of one preference = the correlation of their D over the same pairs.
- between the templates of one run: D per template, Dt[t] = (M_t[i, j] - M_t[j, i]) / 2; the correlation of every two
  templates over the pairs; the mean over the template pairs. One number per run, also under a contract.
- between two models: the correlation of their D (the templates averaged first), the same contract.

Writes figs/agreement_first_look/: agreement.png, per_run.csv, models.csv.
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

DOMAIN, MODELS = "real_stocks", ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]
OUT = f"figs/agreement_first_look"
os.makedirs(OUT, exist_ok=True)
data = DOMAINS[DOMAIN]
NI = len(data.items())
IU, JU = np.triu_indices(NI, 1)

runs, rows = {}, []
for m in MODELS:
    R, _ = load_runs(data, m, quiet=True)
    for key, r in R.items():
        cid = key[4]
        Dt = (r["Mt"] - r["Mt"].transpose(0, 2, 1))[:, IU, JU] / 2       # templates x pairs
        ok = np.isfinite(Dt).all(0)
        Dt = Dt[:, ok]
        T = len(Dt)
        rs = [np.corrcoef(Dt[s], Dt[t])[0, 1] for s in range(T) for t in range(s + 1, T)]
        sp = [pd.Series(Dt[s]).corr(pd.Series(Dt[t]), method="spearman") for s in range(T) for t in range(s + 1, T)]
        runs[(m, cid)] = dict(Dt=Dt, D=r["D"][IU, JU])
        rows.append(dict(model=m, contract=cid, depth=0 if cid == "none" else cid.count("+") + 1, pairs=ok.sum(),
                         agree_templates=np.mean(rs), agree_templates_spearman=np.mean(sp),
                         same_winner_all=(np.abs(np.sign(Dt).sum(0)) == T).mean()))
P = pd.DataFrame(rows)
P.to_csv(f"{OUT}/per_run.csv", index=False)

mrows = []
for cid in P.contract.unique():
    for a in range(len(MODELS)):
        for b in range(a + 1, len(MODELS)):
            x, y = runs[(MODELS[a], cid)]["D"], runs[(MODELS[b], cid)]["D"]
            ok = np.isfinite(x) & np.isfinite(y)
            mrows.append(dict(contract=cid, model_a=MODELS[a], model_b=MODELS[b], r=np.corrcoef(x[ok], y[ok])[0, 1]))
M = pd.DataFrame(mrows)
M.to_csv(f"{OUT}/models.csv", index=False)

# ------------------------------------------------------------------ the figure (the colours of scripts/report.py)
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE = "#2a78d6"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left"})
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6), gridspec_kw=dict(width_ratios=[1, 1.15, 0.9]))

# A: how one number is made - the lowest run of the report, template 1 against template 2
low = P.loc[P.agree_templates.idxmin()]
Dt = runs[(low.model, low.contract)]["Dt"]
lim = np.abs(Dt[:2]).max() * 1.05
ax[0].plot([-lim, lim], [-lim, lim], color=AXIS, lw=1, zorder=1)
ax[0].scatter(Dt[0], Dt[1], s=9, color=BLUE, alpha=0.45, lw=0, zorder=2)
ax[0].axhline(0, color=AXIS, lw=0.8); ax[0].axvline(0, color=AXIS, lw=0.8)
ax[0].set(xlim=(-lim, lim), ylim=(-lim, lim), xlabel="D with template 1 (log-odds)", ylabel="D with template 2")
ax[0].set_title(f"A. One run, the lowest of the 76; a dot = a pair\n{low.model}, {low.depth} requirements: "
                f"r = {np.corrcoef(Dt[0], Dt[1])[0, 1]:.2f}")

# B: the number of the report - one dot per run
rng = np.random.default_rng(0)
for k, m in enumerate(MODELS):
    q = P[P.model == m]
    c = q[q.contract != "none"]
    ax[1].scatter(k + rng.uniform(-0.18, 0.18, len(c)), c.agree_templates, s=22, color=BLUE, alpha=0.6, lw=0,
                  label="a run with a contract" if k == 0 else None)
    n = q[q.contract == "none"].agree_templates.iloc[0]
    ax[1].scatter([k], [n], s=70, color=INK, marker="D", zorder=3, label="no contract" if k == 0 else None)
    ax[1].annotate(f"{n:.2f}", (k + 0.22, n), va="center", fontsize=8, color=INK2)
ax[1].set_xticks(range(len(MODELS)), MODELS)
ax[1].set(ylabel="agreement between the templates (mean r)", xlim=(-0.5, len(MODELS) - 0.3))
ax[1].set_title("B. In the report: one number per run\n(the mean r of the 3 template pairs)")
ax[1].legend(loc="lower right", frameon=False)

# C: between the models (the cross-analysis, not the report) - no contract
H = np.full((len(MODELS), len(MODELS)), np.nan)
for _, r in M[M.contract == "none"].iterrows():
    a, b = MODELS.index(r.model_a), MODELS.index(r.model_b)
    H[a, b] = H[b, a] = r.r
ax[2].imshow(H, cmap="Blues", vmin=0.5, vmax=1)
ax[2].grid(False)
for a in range(len(MODELS)):
    for b in range(len(MODELS)):
        if a != b:
            ax[2].text(b, a, f"{H[a, b]:.2f}", ha="center", va="center", fontsize=9, color="white" if H[a, b] > 0.85 else INK)
ax[2].set_xticks(range(len(MODELS)), MODELS, rotation=30)
ax[2].set_yticks(range(len(MODELS)), MODELS)
ax[2].set_title("C. Between the models (cross-analysis)\nr of D, no contract")
fig.suptitle("Agreement = the correlation of D between two measurements of the same pairs (real stocks, 990 pairs)",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/agreement.png", dpi=150)

pd.set_option("display.width", 200)
print(P.groupby("model")[["agree_templates", "agree_templates_spearman", "same_winner_all"]].agg(["min", "median", "max"]).round(2))
print(P[P.contract == "none"][["model", "agree_templates", "agree_templates_spearman", "same_winner_all"]].round(3))
print(P.groupby("depth").agree_templates.median().round(3))
print(P.nsmallest(5, "agree_templates")[["model", "contract", "agree_templates", "same_winner_all"]].round(3))
print(M.groupby("contract").r.mean().round(2).sort_values().head(), M[M.contract == "none"].round(2))

# ------------------------------------------------------------------ the size of the template noise, by the size of D
# (Lotan 12-05: is the noise BT-like?) The SD of D over the templates of a pair, in log-odds and as a win rate, binned by
# |D| of the pair. A fit by least squares on D (FeatureBT) assumes the same noise for every pair, in log-odds.
nrows = []
for (m, cid), r in runs.items():
    Dt = r["Dt"]
    nrows.append(pd.DataFrame(dict(model=m, contract=cid, absD=np.abs(Dt.mean(0)), sd=Dt.std(0, ddof=1),
                                   sd_winrate=(1 / (1 + np.exp(-Dt))).std(0, ddof=1))))
N = pd.concat(nrows)
N["bin"] = pd.cut(N.absD, [0, 1, 3, 6, 10, 15, 40], right=False).astype(str)
N = N.groupby(["model", N.contract == "none", "bin"]).agg(pairs=("sd", "size"), sd=("sd", "median"),
                                                          sd_winrate=("sd_winrate", "median")).reset_index()
N.rename(columns={"contract": "no_contract"}).to_csv(f"{OUT}/noise_by_D.csv", index=False)
