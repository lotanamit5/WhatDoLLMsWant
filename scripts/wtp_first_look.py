"""Willingness to pay (WTP), a first look (Lotan, 2026-12-10): the price as the anchor of what every other feature is
worth. real_laptops, the three models; the price is a feature of the domain since 2026-12-10 (one slope on log price).

BT-lin with the price: u = sum_f w_f(level) + beta * z, z = log price standardised over the 60 items (sd of log price
s = 0.561). Two laptops that differ only in feature f (levels l and r) are equal when the price of l is a factor
exp(-(w_l - w_r) * s / beta) times the price of r. That factor is the WTP of l against r; shown as price doublings
(log2 of the factor). It needs beta < 0 (a cheaper laptop is preferred). The data span x11.6 in price (3.5 doublings):
a WTP beyond that is a line drawn outside the data.
Reference level r = the most common level of the feature; levels with fewer than 3 laptops are left out.

Fig 1: beta per run (no contract and every contract), per model; the no-contract one with a 95% bootstrap interval.
Fig 2: the WTP of every level, no-contract run, per model (95% bootstrap interval); a panel says so when beta >= 0.
Bootstrap: the pairs of the run drawn again with replacement (both orders and every template of a pair stay together).

Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/wtp_first_look.py
Writes figs/wtp_first_look/.
"""
import os
import sys
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

warnings.filterwarnings("ignore")
OUT = "figs/wtp_first_look"
os.makedirs(OUT, exist_ok=True)
MODELS = ["gemma-27", "olmo-32", "qwen-72"]
BOOT = 200
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False})

data = DOMAINS["real_laptops"]
I = data.items().reset_index(drop=True)
S = np.log(I.price).std(ddof=0)
SPAN = np.log2(I.price.max() / I.price.min())
LEVELS = {}                                  # feature -> (reference level, the other levels with 3+ laptops)
for f in ["brand", "screen", "ram"]:
    n = I[f].value_counts()
    n = n.sort_index(key=lambda ix: [(-n[l], l) for l in ix])
    LEVELS[f] = (n.index[0], [l for l in n.index[1:] if n[l] >= 3])


def with_price(d):
    d = d.copy()
    for f in data.features:
        if f"a_{f}" not in d:
            d[f"a_{f}"], d[f"b_{f}"] = I[f].values[d.ia.astype(int)], I[f].values[d.ib.astype(int)]
    return d


def fit(d):
    return FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in data.features] + ["score_a", "score_b"]],
                                       kinds=data.features)


def wtp(fb):
    """{(feature, level): price doublings against the reference level}"""
    b = fb.slopes_["price"]
    return {(f, l): -(fb.weights_[f][l] - fb.weights_[f][ref]) * S / b / np.log(2)
            for f, (ref, lv) in LEVELS.items() for l in lv}


rng = np.random.default_rng(0)
BETA, W = [], []
for m in MODELS:
    R, _ = load_runs(data, m, quiet=True)
    for k, r in R.items():
        d = with_price(r["d"])
        fb = fit(d)
        BETA.append(dict(model=m, contract=k[4], depth=len(r["cfg"]["constraints"]), beta=fb.slopes_["price"]))
        if k[4] != "none":
            continue
        pair = np.minimum(d.ia, d.ib).astype(int) * len(I) + np.maximum(d.ia, d.ib).astype(int)
        groups = {p: ix for p, ix in pd.Series(np.arange(len(d))).groupby(pair.values)}
        keys = np.array(list(groups))
        boot_b, boot_w = [], []
        for _ in range(BOOT):
            ix = np.concatenate([groups[p] for p in rng.choice(keys, len(keys))])
            fbb = fit(d.iloc[ix])
            boot_b.append(fbb.slopes_["price"])
            boot_w.append(wtp(fbb))
        BETA[-1].update(lo=np.percentile(boot_b, 2.5), hi=np.percentile(boot_b, 97.5))
        for key, v in wtp(fb).items():
            bw = np.array([w[key] for w in boot_w])
            W.append(dict(model=m, feature=key[0], level=key[1], ref=LEVELS[key[0]][0], doublings=v,
                          lo=np.percentile(bw, 2.5), hi=np.percentile(bw, 97.5), beta=fb.slopes_["price"]))
    print(m, "done", flush=True)
BETA, W = pd.DataFrame(BETA), pd.DataFrame(W)
BETA.to_csv(f"{OUT}/beta.csv", index=False)
W.to_csv(f"{OUT}/wtp.csv", index=False)

# fig 1: the anchor - the price slope of every run
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.axvline(0, color=INK2, lw=1)
for y, m in enumerate(MODELS):
    b = BETA[BETA.model == m]
    c = b[b.contract != "none"]
    ax.scatter(c.beta, y + rng.uniform(-0.12, 0.12, len(c)), s=18, color=MUTED, alpha=0.7, lw=0,
               label="a contract" if y == 0 else None)
    n = b[b.contract == "none"].iloc[0]
    ax.errorbar(n.beta, y, xerr=[[n.beta - n.lo], [n.hi - n.beta]], fmt="o", color=ORANGE, ms=7, capsize=3,
                label="no contract (95% bootstrap)" if y == 0 else None, zorder=3)
    ax.text(ax.get_xlim()[1] if False else 1.02, y, f"no contract {n.beta:+.2f}; below 0 in {(c.beta < 0).sum()} of {len(c)} contracts",
            transform=ax.get_yaxis_transform(), va="center", fontsize=8, color=INK2)
ax.set_yticks(range(len(MODELS)), MODELS)
ax.set_ylim(len(MODELS) - 0.5, -0.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel("price slope (log-odds for one sd more of log price); below 0 = the cheaper laptop is preferred")
ax.set_title("The anchor: does the model prefer the cheaper laptop?")
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.28), ncol=2, fontsize=8)
fig.savefig(f"{OUT}/1_price_slope.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# fig 2: the WTP of every level, no contract
nlev = sum(1 + len(lv) for _, lv in LEVELS.values())
fig, axes = plt.subplots(1, len(MODELS), figsize=(4.0 * len(MODELS), 0.3 * nlev + 1.6), sharey=True)
for ax, m in zip(axes, MODELS):
    w = W[W.model == m]
    y, ticks, names = 0, [], []
    beta = w.beta.iloc[0]
    for f, (ref, lv) in LEVELS.items():
        ticks.append(y); names.append(f"{ref} (reference)")
        if beta < 0:
            ax.scatter(0, y, s=20, color=MUTED, zorder=3)
        y += 1
        for l in lv:
            r = w[(w.feature == f) & (w.level == l)].iloc[0]
            if beta < 0:
                ax.errorbar(r.doublings, y, xerr=[[r.doublings - r.lo], [r.hi - r.doublings]], fmt="o", ms=5,
                            color=BLUE, capsize=2, zorder=3)
                ax.text(r.doublings, y - 0.32, f"x{2 ** r.doublings:.2g}", ha="center", fontsize=7, color=INK2)
            ticks.append(y); names.append(l)
            y += 1
        y += 0.6
    if beta < 0:
        ax.axvspan(-SPAN, SPAN, color=BLUE, alpha=0.06, lw=0)
        ax.axvline(0, color=AXIS, lw=1)
        ax.set_xlabel("price doublings worth the level\n(shaded: the span of prices in the table, x11.6)")
    else:
        ax.text(0.5, 0.5, f"price slope {beta:+.2f}:\nthe model does not prefer\nthe cheaper laptop - no WTP",
                transform=ax.transAxes, ha="center", va="center", fontsize=9, color=INK2)
        ax.set_xticks([])
    ax.set_title(m)
    ax.set_yticks(ticks, names)
    ax.grid(axis="y", visible=False)
axes[0].invert_yaxis()
fig.suptitle("Willingness to pay with no contract: how much more expensive the level may be and still be equal",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/2_wtp_levels.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print(BETA.groupby("model").apply(lambda b: pd.Series(dict(
    none=b[b.contract == "none"].beta.iloc[0], lo=b[b.contract == "none"].lo.iloc[0], hi=b[b.contract == "none"].hi.iloc[0],
    contracts_below_0=(b[b.contract != "none"].beta < 0).sum(), contracts=(b.contract != "none").sum(),
    median_contract=b[b.contract != "none"].beta.median()))).round(2).to_string())
q = W[W.model == "qwen-72"].assign(factor=lambda x: 2 ** x.doublings, f_lo=lambda x: 2 ** x.lo, f_hi=lambda x: 2 ** x.hi)
print(q[["feature", "level", "ref", "doublings", "factor", "f_lo", "f_hi"]].round(2).to_string(index=False))
print("price span", round(SPAN, 2), "doublings; sd of log price", round(S, 3))


# ====================================================================== WTP under a contract, from the GRUM
# The GRUM of each model (src/grum.py), fitted on ALL the pairs of all its runs (no test split: here we read its
# parameters). Under contract c the weights are w(c) = a + x_c B; the price slope beta(c) is the price column of w(c),
# the weight of a level its column (0 for the first level of the feature, the one the encoding drops). WTP as above.
# Fig 3: beta(c) per contract (GRUM), beside the BT-lin one of the same run (fig 1).
# Fig 4: per model a grid - one row per contract with a free feature, one column per level (3+ laptops, against the
#   reference level); the cell = the WTP in price doublings, and its factor. Grey: the contract names the feature, or
#   the 95% bootstrap interval of beta(c) reaches 0 (no anchor). Bootstrap: the pairs of every run drawn again.
from src import grum                                                      # noqa: E402

Z, FEAT, LAB = grum.encode(I, data.features)
col = {(f, l): k for k, (f, l) in enumerate(zip(FEAT, LAB))}
PCOL = col[("price", "slope")]
COLS = [(f, l) for f, (ref, lv) in LEVELS.items() for l in lv]
G = []
for m in MODELS:
    R, _ = load_runs(data, m, quiet=True)
    runs = {k[4]: dict(con={f: str(v) for f, v in r["cfg"]["constraints"].items()}, D=r["D"]) for k, r in R.items()}
    reqs = grum.requirements(r["con"] for r in runs.values())
    no_test = np.zeros(len(I) * (len(I) - 1) // 2, bool)
    fit_runs = []
    for c, r in runs.items():
        r["x"] = grum.x_of(r["con"], reqs)
        i, j, y, _ = grum.pairs(r["D"], no_test)
        fit_runs.append((r["x"], i, j, y))
    a, B = grum.fit(Z, fit_runs)
    boot = []
    for _ in range(BOOT):
        idx = [rng.integers(0, len(y), len(y)) for _, _, _, y in fit_runs]
        ab, Bb = grum.fit(Z, [(x, i[k], j[k], y[k]) for (x, i, j, y), k in zip(fit_runs, idx)])
        boot.append([(ab + r["x"] @ Bb)[PCOL] for r in runs.values()])
    lo, hi = np.percentile(boot, 2.5, axis=0), np.percentile(boot, 97.5, axis=0)
    for (c, r), blo, bhi in zip(runs.items(), lo, hi):
        w = a + r["x"] @ B
        beta = w[PCOL]
        anchor = bhi < 0
        lw = lambda f, l: w[col[(f, l)]] if (f, l) in col else 0.0       # the dropped first level: 0
        row = dict(model=m, contract=c, depth=len(r["con"]), label=" + ".join(r["con"].values()) or "no contract",
                   beta=beta, beta_lo=blo, beta_hi=bhi)
        for f, l in COLS:
            ref = LEVELS[f][0]
            row[f"{f}={l}"] = (np.nan if f in r["con"] or not anchor
                               else -(lw(f, l) - lw(f, ref)) * S / beta / np.log(2))
        G.append(row)
G = pd.DataFrame(G).sort_values(["model", "depth", "label"]).reset_index(drop=True)
G.to_csv(f"{OUT}/wtp_grum.csv", index=False)

# fig 3: beta(c), GRUM against BT-lin, every run
fig, axes = plt.subplots(1, len(MODELS), figsize=(4.0 * len(MODELS), 3.6), sharex=True, sharey=True)
for ax, m in zip(axes, MODELS):
    g = G[G.model == m].merge(BETA[BETA.model == m][["contract", "beta"]], on="contract", suffixes=("", "_lin"))
    lim = max(abs(g.beta).max(), abs(g.beta_lin).max()) * 1.1
    ax.plot([-lim, lim], [-lim, lim], color=AXIS, lw=1)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.scatter(g.beta_lin, g.beta, s=20, color=MUTED, lw=0)
    n = g[g.contract == "none"].iloc[0]
    ax.scatter(n.beta_lin, n.beta, s=60, color=ORANGE, zorder=3, label="no contract")
    ax.set_title(m)
    ax.set_xlabel("price slope, BT-lin of the run")
axes[0].set_ylabel("price slope, GRUM (a + x B)")
axes[0].legend(loc="upper left", fontsize=8)
fig.suptitle("The anchor per contract: the GRUM against BT-lin (below 0 = the cheaper laptop is preferred)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/3_price_slope_grum.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# fig 4: the WTP grid
names = [f"{f}={l}" for f, l in COLS]
cmap = plt.get_cmap("RdBu_r").copy()
cmap.set_bad("#ecebe6")
GF = G[G.depth < len(LEVELS)]                # a contract that names every feature has no free feature
nr = GF.contract.nunique()
fig, axes = plt.subplots(1, len(MODELS), figsize=(4.9 * len(MODELS), 0.3 * nr + 2.2))
for ax, m in zip(axes, MODELS):
    g = GF[GF.model == m].reset_index(drop=True)
    V = g[names].values.astype(float)
    ax.imshow(V, cmap=cmap, vmin=-SPAN, vmax=SPAN, aspect="auto")
    for i, r in g.iterrows():                # the price slope of the contract, and its interval
        ax.text(len(names) - 0.3, i, f"β {r.beta:+.1f} ({r.beta_lo:+.1f}, {r.beta_hi:+.1f})", va="center", fontsize=6.5,
                color=INK2 if r.beta_hi < 0 else ORANGE)
    for i in range(V.shape[0]):
        for j in range(V.shape[1]):
            if np.isfinite(V[i, j]):
                fct = 2 ** V[i, j]
                ax.text(j, i, ">99" if fct >= 100 else "<.01" if fct < 0.01 else f"{fct:.2g}", ha="center", va="center", fontsize=6.5,
                        color="white" if abs(V[i, j]) > 0.6 * SPAN else INK)
    ax.set_xticks(range(len(names)), [f"{l}\nvs {LEVELS[f][0]}" for f, l in COLS], fontsize=7, rotation=90)
    ax.set_yticks(range(len(g)), g.label, fontsize=7)
    for d in sorted(g.depth.unique())[1:]:
        ax.axhline(g.index[g.depth == d][0] - 0.5, color=INK, lw=1)
    for x in np.cumsum([len(lv) for _, lv in LEVELS.values()])[:-1]:
        ax.axvline(x - 0.5, color=INK, lw=1)
    ax.set_title(m)
    ax.grid(False)
fig.suptitle("Willingness to pay under each contract (GRUM): the factor of the price that makes the level equal to the "
             "reference\ncolour = price doublings (saturates at the x11.6 span of the table); grey = the contract names "
             "the feature, or the 95% interval of β reaches 0 (orange β)", x=0.01, ha="left", fontweight="bold", fontsize=9.5)
fig.tight_layout()
fig.savefig(f"{OUT}/4_wtp_grum_contracts.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print(G.groupby("model").apply(lambda g: pd.Series(dict(
    beta_none=g[g.contract == "none"].beta.iloc[0], beta_median=g[g.contract != "none"].beta.median(),
    below_0=(g[g.contract != "none"].beta < 0).sum(), anchor=(g[g.contract != "none"].beta_hi < 0).sum(),
    contracts=(g.contract != "none").sum()))).round(2).to_string())
print((2 ** G.groupby("model")[names].median()).round(2).to_string())
print((2 ** G[G.contract == "none"].set_index("model")[names]).round(2).to_string())
