"""The three laptop domains side by side (Lotan, 2026-12-08). Built one figure at a time, as agreed.

Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/laptops_compare.py qwen-72 [--no-curve]
(--no-curve: figs 6 and 9 from the curves of the last full run, learning_curve_<model>.csv, not computed again)
Writes reports/laptops_compare/figs/.

Fig 1: the BT-lin weights of the no-contract run, one panel per domain (and per rep of real_laptops_45), every
feature of the domain in the fit. The panel is the weights figure of scripts/report.py (fig 2).
Fig 2: real_laptops_45, the rank of each level inside its feature, hidden rep against named rep (a slope chart).
Fig 3: real_laptops_45, the rank of each laptop by BT-lin utility (the sum of its feature weights) against BT-full.
Figs 4-6: the GRUM against BT, per contract and as it gets more examples (real_laptops and synthetic_laptops).

real_laptops: the PRICE is a feature of every fit here (BT-lin, GRUM), one slope on its log (Lotan, 2026-12-08). Since
2026-12-10 it is a feature of the domain itself (src/domains.py); its runs are older and have no a_price column, so
with_extra takes it from the item table.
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
from src import grum

MODEL = sys.argv[1]
OUT = "reports/laptops_compare/figs"
os.makedirs(OUT, exist_ok=True)


def kinds_of(domain):
    return DOMAINS[domain].features


def items_of(domain):
    return DOMAINS[domain].items().reset_index(drop=True)


def with_extra(domain, d):
    """The rows of scores.csv with the a_ / b_ columns of the features the run did not write (a feature added to the
    domain after the run; ia / ib = the item's row)."""
    it, d = items_of(domain), d.copy()
    for f in kinds_of(domain):
        if f"a_{f}" not in d:
            d[f"a_{f}"], d[f"b_{f}"] = it[f].values[d.ia.astype(int)], it[f].values[d.ib.astype(int)]
    return d


def title_of(domain):
    return domain + "".join(f" (+ {k} {f})" for f, k in kinds_of(domain).items() if k in ("number", "log"))


PANELS = [("synthetic_laptops", "default", "options_5"), ("real_laptops", "default", "options_1"),
          ("real_laptops_45", "hidden", "options_5"), ("real_laptops_45", "named", "options_5")]

INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False, "lines.linewidth": 2})


def base_fit(domain, rep, prompter):
    data = DOMAINS[domain]
    runs, _ = load_runs(data, MODEL, quiet=True)
    run, = [r for k, r in runs.items() if k[2:] == (rep, "shopping", "none", prompter)]
    d = with_extra(domain, run["d"])
    feats = [f for f in kinds_of(domain) if f"a_{f}" in d]
    fb = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in feats] + ["score_a", "score_b"]],
                                     kinds=kinds_of(domain))
    return fb, feats, len(run["Mt"]), run


def weights_panel(ax, fb, feats, title):
    """The weights figure of scripts/report.py: one block per feature, blocks by range, levels by weight; the numbers
    first, one bar each (the slope: the weight for one sd more)."""
    blocks = [(f"{f}\nrange {fb.range(f):.1f}", fb.weights_[f], fb.range(f), BLUE) for f in feats if f not in fb.slopes_]
    blocks.append((f"γ = {fb.gamma_:+.1f}", {"pos. bias": fb.gamma_}, abs(fb.gamma_), ORANGE))
    blocks.sort(key=lambda bl: -bl[2])
    nums = {f + (" (log)" if fb.scale_[f][0] == "log" else ""): fb.slopes_[f] for f in feats if f in fb.slopes_}
    if nums:
        blocks = [("the numbers:\nweight for one\nsd more", nums, 0, BLUE)] + blocks
    y, ticks, names = 0, [], []
    for name, w, rng, col in blocks:
        for lvl, v in sorted(w.items(), key=lambda kv: -kv[1]):
            ax.barh(y, v, height=0.62, color=col)
            ticks.append(y)
            names.append(lvl)
            y += 1
        ax.text(1.01, y - len(w) / 2 - 0.5, name, transform=ax.get_yaxis_transform(), va="center", color=INK2, fontsize=8)
        y += 0.9
    ax.set_yticks(ticks, names, fontsize=7.5)
    ax.invert_yaxis()
    ax.axvline(0, color=AXIS, lw=1)
    ax.grid(axis="y", visible=False)
    ax.set_title(title)
    return y


fits = [(p, *base_fit(*p)) for p in PANELS]
n_bars = [sum(len(fb.weights_.get(f, [0])) for f in feats) + 1 + 0.9 * (len(feats) + 1) for _, fb, feats, _, _ in fits]
fig, axes = plt.subplots(1, len(fits), figsize=(4.6 * len(fits), 0.24 * max(n_bars) + 1.2), sharex=True)
for ax, ((domain, rep, prompter), fb, feats, nt, _) in zip(axes, fits):
    title = title_of(domain) + (f" ({rep})" if domain == "real_laptops_45" else "")
    weights_panel(ax, fb, feats, f"{title}\nR² {fb.r2_:.2f}, {nt} template{'s' * (nt > 1)}")
fig.supxlabel("weight (log-odds), 0 = the average level of the feature; a number: the change for one sd more of it",
              color=INK2, fontsize=9)
fig.suptitle(f"{MODEL}: what the model wants with no contract (BT-lin)", x=0.01, ha="left", fontweight="bold")
fig.tight_layout(w_pad=6)
fig.savefig(f"{OUT}/1_weights_{MODEL}.png", dpi=150, bbox_inches="tight")
for (domain, rep, _), fb, feats, nt, _ in fits:
    print(domain, rep, f"R2 {fb.r2_:.3f}", {f: round(fb.range(f), 2) for f in feats}, f"gamma {fb.gamma_:+.2f}")


def slope(ax, left, right, names, n_max, xlab):
    """A slope chart: the rank (1 = top) of every name in two columns, the same name joined by a line.
    Blue = higher on the right, orange = lower, grey = the same rank."""
    rl = pd.Series(left).rank(ascending=False, method="first")
    rr = pd.Series(right).rank(ascending=False, method="first")
    for k in rl.index:
        col = BLUE if rr[k] < rl[k] else ORANGE if rr[k] > rl[k] else MUTED
        ax.plot([0, 1], [rl[k], rr[k]], color=col, lw=1.4, marker="o", ms=3.5)
        ax.text(-0.04, rl[k], names[k], ha="right", va="center", fontsize=7.5, color=INK2)
        ax.text(1.04, rr[k], names[k], ha="left", va="center", fontsize=7.5, color=INK2)
    ax.set_xlim(-0.15, 1.15)
    ax.set_ylim(n_max + 0.5, 0.5)
    ax.set_xticks([0, 1], xlab)
    ax.set_yticks([])
    ax.grid(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    return spearmanr(rl, rr)[0]


# fig 2: real_laptops_45, the rank of every level inside its feature, hidden rep against named rep
F45 = {rep: (fb, feats, run) for (domain, rep, _), fb, feats, _, run in fits if domain == "real_laptops_45"}
fb_h, feats45, _ = F45["hidden"]
fb_n = F45["named"][0]
n_max = max(len(fb_h.weights_[f]) for f in feats45)
fig, axes = plt.subplots(1, len(feats45), figsize=(3.9 * len(feats45), 0.27 * n_max + 1.3))
for ax, f in zip(axes, sorted(feats45, key=lambda f: len(fb_h.weights_[f]))):
    rho = slope(ax, fb_h.weights_[f], fb_n.weights_[f], {k: k for k in fb_h.weights_[f]}, n_max, ["hidden", "named"])
    ax.set_title(f"{f}\nρ = {rho:.2f}", loc="center")
fig.suptitle(f"{MODEL}, real_laptops_45: the rank of the BT-lin weights inside each feature, the two reps",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout(w_pad=3)
fig.savefig(f"{OUT}/2_rank_by_rep_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# fig 3: real_laptops_45, the rank of every laptop: BT-lin utility (the sum of its feature weights) against BT-full
items = DOMAINS["real_laptops_45"].items().reset_index(drop=True)
names = {k: f"{r.id} {r.brand} {r.model_name}"[:26] for k, r in items.iterrows()}
fig, axes = plt.subplots(1, 2, figsize=(11, 0.24 * len(items) + 1.3))
for ax, rep in zip(axes, ["hidden", "named"]):
    fb, feats, run = F45[rep]
    u_lin = {k: fb.utility(r) for k, r in items[feats].iterrows()}
    d = run["d"]
    full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str), b_item=d.ib.astype(int).astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))
    u_full = {k: full.weights_["item"][str(k)] for k in range(len(items))}
    rho = slope(ax, u_lin, u_full, names, len(items), ["BT-lin\n(sum of weights)", "BT-full\n(free per laptop)"])
    ax.set_title(f"{rep}\nρ = {rho:.2f}, R² {fb.r2_:.2f} / {full.r2_:.2f}", loc="center")
    print(f"fig 3 {rep}: spearman {rho:.3f}, R2 lin {fb.r2_:.3f}, R2 full {full.r2_:.3f}")
fig.suptitle(f"{MODEL}, real_laptops_45: the rank of every laptop, BT-lin against BT-full",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout(w_pad=14)
fig.savefig(f"{OUT}/3_items_lin_full_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close("all")


# ====================================================================== fig 4 / 5: the fit of the GRUM against BT
# For one model, per run (contract), on the SAME test pairs (20% at random, rng(0), as in scripts/grum_overview.py),
# never used by any fit:
#   BT-full      FeatureBT on the item id, this run's training rows
#   BT-lin       FeatureBT on the features, this run's training rows
#   BT-lin sum   compounds only: u_none + sum over its requirements of (u_req - u_none), the BT-lin of each single run
#   GRUM         a + B^T x, least squares on the training pairs (D) of ALL the runs of the model
# Fig 4: R2 and accuracy on D of the test pairs (no pos. bias: D cancels it; a predicted tie counts half - on the
#   real laptops 3.4% of the pairs have the same brand, screen and ram, so BT-lin and the GRUM predict 0 there). R2 = 1 - SSres / sum(D^2), as the overview.
# Fig 5: accuracy per prompt (each order of a test pair), the pos. bias included: margin = gamma + u(a) - u(b).
#   gamma: BT = its own; GRUM = one per contract (the mean margin of its training rows - the OLS intercept with both
#   orders asked); BT-lin sum = gamma_none + sum of (gamma_req - gamma_none).
# The GRUM, the test pairs and the learning curve are src/grum.py (shared with scripts/report.py and the overview).


def fit_compare(domain, rep, prompter):
    data = DOMAINS[domain]
    items, kinds = items_of(domain), kinds_of(domain)
    feats = list(kinds)
    Z, _, _ = grum.encode(items, kinds)
    q, n = Z.shape[1], len(Z)
    IU, JU = np.triu_indices(n, 1)
    test = grum.test_mask(n)
    T = np.zeros((n, n), bool)
    T[IU, JU] = test
    T |= T.T
    runs, _ = load_runs(data, MODEL, quiet=True)
    R = {k[4]: dict(run=r, con={f: str(v) for f, v in r["cfg"]["constraints"].items()})
         for k, r in runs.items() if k[2:4] == (rep, "shopping") and k[5] == prompter}
    for c, r in R.items():
        d = with_extra(domain, r["run"]["d"])
        r["d_tr"], r["d_te"] = d[~T[d.ia.astype(int), d.ib.astype(int)]], d[T[d.ia.astype(int), d.ib.astype(int)]]
        r["i"], r["j"], r["y"], r["te"] = grum.pairs(r["run"]["D"], test)
        lin = FeatureBT(r2_warn=None).fit(r["d_tr"][[f"{p}_{f}" for p in "ab" for f in feats] + ["score_a", "score_b"]],
                                          kinds=kinds)
        full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=r["d_tr"].ia.astype(int).astype(str),
                                                             b_item=r["d_tr"].ib.astype(int).astype(str),
                                                             score_a=r["d_tr"].score_a, score_b=r["d_tr"].score_b)))
        r["u"] = {"BT-lin": (np.array([lin.utility(x) for _, x in items[feats].iterrows()]), lin.gamma_),
                  "BT-full": (np.array([full.weights_["item"][str(k)] for k in range(n)]), full.gamma_)}
    # the GRUM, on all the runs, and the one on no contract + singles only (to check: it is the BT-lin sum)
    reqs = grum.requirements(r["con"] for r in R.values())
    K = len(reqs)
    for c in R:
        R[c]["x"] = grum.x_of(R[c]["con"], reqs)

    def fit_on(names):
        return grum.fit(Z, [(R[c]["x"], R[c]["i"][~R[c]["te"]], R[c]["j"][~R[c]["te"]], R[c]["y"][~R[c]["te"]])
                            for c in names])

    a, B = fit_on(list(R))
    a_nb, B_nb = fit_on([c for c in R if c != "none"])    # fig 8: the GRUM fitted on the contract runs only
    singles = {c for c in R if len(R[c]["con"]) <= 1}
    a7, B7 = fit_on(sorted(singles))
    single_of = {next(iter(R[c]["con"].items())): c for c in R if len(R[c]["con"]) == 1}
    gap = 0.0
    for c, r in R.items():
        r["u"]["GRUM"] = (Z @ (a + r["x"] @ B), r["d_tr"].score_a.sub(r["d_tr"].score_b).mean())
        r["u"]["GRUM, no base run"] = (Z @ (a_nb + r["x"] @ B_nb), r["u"]["GRUM"][1])
        if len(r["con"]) >= 2:
            parts = [single_of[(f, v)] for f, v in r["con"].items()]
            u0, g0 = R["none"]["u"]["BT-lin"]
            r["u"]["BT-lin sum"] = (u0 + sum(R[p]["u"]["BT-lin"][0] - u0 for p in parts),
                                    g0 + sum(R[p]["u"]["BT-lin"][1] - g0 for p in parts))
            u7 = Z @ (a7 + r["x"] @ B7)
            te = r["te"]
            p_sum = r["u"]["BT-lin sum"][0][r["i"][te]] - r["u"]["BT-lin sum"][0][r["j"][te]]
            gap = max(gap, np.abs(p_sum - (u7[r["i"][te]] - u7[r["j"][te]])).max())
    rows = []
    for c, r in R.items():
        te = r["te"]
        y, dte = r["y"][te], r["d_te"]
        for m, (u, g) in r["u"].items():
            p = u[r["i"][te]] - u[r["j"][te]]
            pm = g + u[dte.ia.astype(int).values] - u[dte.ib.astype(int).values]
            r2, acc = grum.metrics(p, y)                               # a predicted tie counts half
            rows.append(dict(contract=c, depth=len(r["con"]), label=" + ".join(r["con"].values()) or "no contract",
                             method=m, r2=r2, acc=acc, acc_prompt=grum.metrics(pm, dte.score_a - dte.score_b)[1],
                             test_pairs=int(te.sum()), gamma=g))
    print(f"{domain}: {len(R)} runs, GRUM on none+singles vs BT-lin sum, max gap in predicted D on test pairs: {gap:.2e}")
    POOL[domain] = (R, Z, K, q)
    return pd.DataFrame(rows)


STYLE = {"BT-full": dict(marker="o", color=MUTED, s=26, facecolors="none", lw=1.3),
         "BT-lin": dict(marker="o", color=BLUE, s=26),
         "GRUM": dict(marker="D", color=ORANGE, s=34)}


def fit_panel(ax, F, metric, ylabel, legend=False):
    order = F.drop_duplicates("contract").sort_values(["depth", "label"], kind="stable")
    xs = {c: k for k, c in enumerate(order.contract)}
    for m, st in STYLE.items():
        G = F[F.method == m]
        if len(G):
            ax.scatter(G.contract.map(xs), G[metric], label=m, zorder=3, **st)
    for k in range(1, len(order)):
        if order.depth.iloc[k] != order.depth.iloc[k - 1]:
            ax.axvline(k - 0.5, color=AXIS, lw=1)
    ax.set_xticks(range(len(order)), order.label, rotation=90, fontsize=7.5)
    ax.set_xlim(-0.7, len(order) - 0.3)
    ax.set_ylabel(ylabel)
    ax.grid(axis="x", visible=False)
    if legend:
        ax.legend(loc="lower right", bbox_to_anchor=(1, 1.0), fontsize=8, ncol=3)


DOMS = [("real_laptops", "default", "options_1"), ("synthetic_laptops", "default", "options_5")]
POOL = {}                                    # domain -> (runs, Z, K, q), for fig 6
FITS = {p[0]: fit_compare(*p) for p in DOMS}
pd.concat([F.assign(domain=d, model=MODEL) for d, F in FITS.items()]).to_csv(f"{OUT}/../fit_vs_bt_{MODEL}.csv", index=False)
widths = [FITS[d].contract.nunique() for d, *_ in DOMS]
fig, axes = plt.subplots(2, 2, figsize=(0.32 * sum(widths) + 3, 8), gridspec_kw=dict(width_ratios=widths), sharey="row")
for col, (d, *_) in enumerate(DOMS):
    fit_panel(axes[0, col], FITS[d], "r2", "R² on D, test pairs", legend=col == 0)
    fit_panel(axes[1, col], FITS[d], "acc", "accuracy on D, test pairs")
    axes[0, col].set_title(title_of(d))
    axes[0, col].tick_params(labelbottom=False)
fig.suptitle(f"{MODEL}: the fit of the GRUM against BT, per contract (test pairs, no pos. bias)", x=0.01, ha="left",
             fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/4_fit_vs_bt_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(0.32 * sum(widths) + 3, 4.6), gridspec_kw=dict(width_ratios=widths), sharey=True)
for col, (d, *_) in enumerate(DOMS):
    fit_panel(axes[col], FITS[d], "acc_prompt", "accuracy per prompt, test pairs", legend=col == 0)
    axes[col].set_title(title_of(d))
fig.suptitle(f"{MODEL}: the fit of the GRUM against BT, per contract (test pairs, every prompt, pos. bias included)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/5_fit_vs_bt_posbias_{MODEL}.png", dpi=150, bbox_inches="tight")
for d, F in FITS.items():
    print(d)
    print(F.groupby(["method", F.depth.clip(upper=2).map({0: "none", 1: "single", 2: "compound"})])[["r2", "acc", "acc_prompt"]]
          .median().unstack().round(3).to_string())


# fig 7: the pos. bias gamma that BT-lin learns in every run (its training rows, as in fig 4)
fig, axes = plt.subplots(1, 2, figsize=(0.32 * sum(widths) + 3, 4.2), gridspec_kw=dict(width_ratios=widths), sharey=True)
for col, (d, *_) in enumerate(DOMS):
    fit_panel(axes[col], FITS[d][FITS[d].method == "BT-lin"], "gamma", "pos. bias γ (log-odds), BT-lin")
    axes[col].axhline(0, color=AXIS, lw=1)
    axes[col].set_title(title_of(d))
fig.suptitle(f"{MODEL}: the pos. bias BT-lin learns per contract (> 0 = the first option is favoured)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/7_gamma_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print(pd.concat([F[F.method == "BT-lin"].assign(domain=d) for d, F in FITS.items()])
      .groupby(["domain", "depth"]).gamma.describe()[["count", "mean", "min", "max"]].round(2).to_string())

# fig 8: fig 4 by the number of requirements of the contract: every contract a point, a line through the means
# "GRUM, no base run": fitted on the contract runs only (the no-contract run left out; `a` is still identified -
# a compound minus its singles). Its no-contract point is a prediction of a run it never saw.
STYLE8 = {**STYLE, "GRUM, no base run": dict(marker="D", color="#8e44ad", s=34)}
OFFSET = {"BT-full": -0.21, "BT-lin": -0.07, "GRUM": 0.07, "GRUM, no base run": 0.21}


def depth_panel(ax, F, metric, ylabel, legend=False):
    for m, st in STYLE8.items():
        G = F[F.method == m]
        jit = np.random.default_rng(0).uniform(-0.04, 0.04, len(G))
        ax.scatter(G.depth + OFFSET[m] + jit, G[metric], alpha=0.45, zorder=2, **{**st, "s": 18})
        mean = G.groupby("depth")[metric].mean()
        ax.plot(mean.index + OFFSET[m], mean.values, color=st["color"], marker=st["marker"], ms=7, lw=2, zorder=3,
                label=m, mfc=st.get("facecolors", st["color"]))
    ax.set_xticks(range(4), ["no contract", "1", "2", "3"])
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylabel(ylabel)
    ax.grid(axis="x", visible=False)
    if legend:
        ax.legend(loc="lower right", bbox_to_anchor=(1, 1.0), fontsize=8, ncol=4)


fig, axes = plt.subplots(2, 2, figsize=(10, 7.5), sharey="row", sharex=True)
for col, (d, *_) in enumerate(DOMS):
    depth_panel(axes[0, col], FITS[d], "r2", "R² on D, test pairs")
    depth_panel(axes[1, col], FITS[d], "acc", "accuracy on D, test pairs")
    axes[0, col].set_title(title_of(d))
    axes[1, col].set_xlabel("requirements in the contract")
fig.suptitle(f"{MODEL}: the fit by the number of requirements (test pairs; a point = a contract, the line = the mean)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=9)
fig.savefig(f"{OUT}/8_fit_by_depth_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print(pd.concat([F[F.method.isin(list(STYLE8))].assign(domain=d) for d, F in FITS.items()])
      .groupby(["domain", "method", "depth"])[["r2", "acc"]].mean().unstack("depth").round(3).to_string())

# ====================================================================== fig 6: the fits as they get more examples
# An example = one training pair of one run (its D). The pool = every training pair of every run; the test pairs are
# the same 20% as in fig 4 and never in the pool. For each budget n, n examples are drawn without replacement and the
# SAME draw is given to the three forms:
#   GRUM      one fit on all n (least squares; a parameter no example touches stays 0 - the min-norm solution)
#   BT-lin    one FeatureBT per run, on the rows (both orders, every template) of that run's drawn pairs
#   BT-full   the same on the item id
# A run with no drawn pair, a level or an item never drawn: weight 0 (no preference). Measured on the test pairs of
# every run: R2 and accuracy on D, the mean over the contracts; a predicted tie (0) counts half. 20 draws per point.
#   uniform    every example has the same chance
#   weighted   the chance of an example is 1 / (number of requirements of its contract + 1)
DRAWS = 20                                   # the report (scripts/report.py) uses 10, and BT on uniform draws only


def learning_curve(domain):
    R, Z, K, q = POOL[domain]
    runs = {c: dict(con=r["con"], D=r["run"]["D"], d=with_extra(domain, r["run"]["d"])) for c, r in R.items()}
    out = grum.learning_curve(Z, items_of(domain), kinds_of(domain), runs, draws=DRAWS, bt=("uniform", "weighted"),
                              log=lambda m: print(f"{domain}: {m}", flush=True))
    return out.assign(domain=domain)[["domain", "policy", "method", "n", "draw", "r2", "acc"]]


if "--no-curve" in sys.argv:                 # the curves take ~30 min (about 20,000 BT fits): read the last ones
    LC = pd.read_csv(f"{OUT}/../learning_curve_{MODEL}.csv")
else:
    LC = pd.concat([learning_curve(d) for d, *_ in DOMS])
    LC.assign(model=MODEL).to_csv(f"{OUT}/../learning_curve_{MODEL}.csv", index=False)
MCOL = {"GRUM": ORANGE, "BT-lin": BLUE, "BT-full": MUTED}
PLS = {"uniform": "-", "weighted": "--"}
fig, axes = plt.subplots(2, 2, figsize=(10, 7.5), sharex="col")
for col, (d, *_) in enumerate(DOMS):
    for row, (metric, ylabel) in enumerate((("r2", "R² on D, test pairs"), ("acc", "accuracy on D, test pairs"))):
        ax = axes[row, col]
        for (m, policy), G in LC[LC.domain == d].groupby(["method", "policy"], sort=False):
            g = G.groupby("n")[metric]
            ax.plot(g.mean().index, g.mean().values, color=MCOL[m], ls=PLS[policy], marker="o", ms=3.5,
                    label=f"{m}, {policy}")
            ax.fill_between(g.min().index, g.min().values, g.max().values, color=MCOL[m], alpha=0.08, lw=0)
        ax.set_xscale("log")
        ax.set_ylabel(ylabel)
        if metric == "r2":
            ax.set_ylim(-0.2, 1)
            ax.set_title(title_of(d))
        else:
            ax.set_ylim(0.5, 1)
            ax.set_xlabel("examples (pairs x contracts), shared by the three forms")
axes[0, 1].legend(loc="lower right", fontsize=7.5, ncol=1)
fig.suptitle(f"{MODEL}: the fits as they get more examples (mean of {DRAWS} draws, band = min to max; "
             "weighted = 1 / (requirements + 1))", x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/6_learning_curve_{MODEL}.png", dpi=150, bbox_inches="tight")
print(LC.groupby(["domain", "method", "policy", "n"])[["r2", "acc"]].mean().unstack(["domain", "method"]).round(3).to_string())


# fig 9: fig 6 with four lines only - BT-full and BT-lin (uniform draws) as the baselines, the GRUM with uniform
# draws, the GRUM with draws weighted 1 / (requirements + 1)
LINES9 = [("BT-full", "uniform", "BT-full (baseline)", dict(color=MUTED, ls="-")),
          ("BT-lin", "uniform", "BT-lin (baseline)", dict(color=BLUE, ls="-")),
          ("GRUM", "uniform", "GRUM, uniform", dict(color=ORANGE, ls="-")),
          ("GRUM", "weighted", "GRUM, weighted 1 / (requirements + 1)", dict(color="#8e44ad", ls="--"))]
fig, axes = plt.subplots(2, 2, figsize=(10, 7.5), sharex="col")
for col, (d, *_) in enumerate(DOMS):
    for row, (metric, ylabel) in enumerate((("r2", "R² on D, test pairs"), ("acc", "accuracy on D, test pairs"))):
        ax = axes[row, col]
        for m, policy, label, st in LINES9:
            g = LC[(LC.domain == d) & (LC.method == m) & (LC.policy == policy)].groupby("n")[metric]
            ax.plot(g.mean().index, g.mean().values, marker="o", ms=4, label=label, **st)
            ax.fill_between(g.min().index, g.min().values, g.max().values, color=st["color"], alpha=0.12, lw=0)
        ax.set_xscale("log")
        ax.set_ylabel(ylabel)
        if metric == "r2":
            ax.set_ylim(-0.2, 1)
            ax.set_title(title_of(d))
        else:
            ax.set_ylim(0.5, 1)
            ax.set_xlabel("examples (pairs x contracts)")
fig.suptitle(f"{MODEL}: the GRUM as it gets more examples, against BT (mean of {DRAWS} draws, band = min to max)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=9)
fig.savefig(f"{OUT}/9_grum_vs_btfull_{MODEL}.png", dpi=150, bbox_inches="tight")
plt.close(fig)
T9 = pd.concat([LC[(LC.method == m) & (LC.policy == p)].assign(line=lab) for m, p, lab, _ in LINES9])
print(T9.groupby(["domain", "line", "n"])[["r2", "acc"]].mean().unstack(["domain", "line"]).round(3).to_string())
