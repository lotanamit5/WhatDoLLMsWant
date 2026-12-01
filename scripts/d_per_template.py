"""D per question template against D with the templates averaged: how much do the templates disagree? (2026-11-29)

Standalone. Reads data/, writes figs/d_per_template/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/d_per_template.py

    D_t[i, j] = (M_t[i, j] - M_t[j, i]) / 2      one template t, the two orders averaged   ("version A": one number per
                                                 pair and template)
    D[i, j]   = the mean of D_t over the templates                                         ("version B": one per pair)
The mean of D is the same in both. Whatever is not a plain mean (a median, a count of winners, a win rate) is not.

Runs with more than one template: the synthetic laptops (5), books (5), the simple domains (43; base models 25).
Two complete runs with the same key stop the script.
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT

OUT = "figs/d_per_template"
os.makedirs(OUT, exist_ok=True)
LAPTOP = ["brand", "screen", "ram"]
SETS = {  # name: folders, frame, the columns that name an item
    "synthetic_laptops": (["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"], "shopping", LAPTOP),
    "books": (["data/books"], "reading", ["title"]),
    "simple_domains": (["data/simple_domains"], "bare", ["item"]),
}
BIG = ["gemma-27", "olmo-32", "qwen-72"]


def sig(x):
    return 1 / (1 + np.exp(-x))


def load(sc, cols):
    """The margins of one run as Mt[template, item in slot 1, item in slot 2], and the item table."""
    d = pd.read_csv(sc)
    for s in "ab":
        d[s] = d[[f"{s}_{c}" for c in cols]].astype(str).agg("|".join, axis=1)
    items = sorted(set(d.a) | set(d.b))
    ix = {x: k for k, x in enumerate(items)}
    Mt = np.full((d.template_idx.nunique(), len(items), len(items)), np.nan)
    Mt[d.template_idx.factorize()[0], d.a.map(ix).values, d.b.map(ix).values] = (d.score_a - d.score_b).values
    feat = d.drop_duplicates("a").set_index("a")[[f"a_{c}" for c in cols]].astype(str).set_axis(cols, axis=1).loc[items]
    return d, Mt, feat


def coherence(d, D, iu, ju):
    """The share of the pairs whose winner (sign of D) agrees with the order of the items' BT scores."""
    w = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.a, b_item=d.b, score_a=d.score_a, score_b=d.score_b))).weights_["item"]
    u = np.array([w[x] for x in sorted(w)])
    return (np.sign(u[iu] - u[ju]) == np.sign(D[iu, ju])).mean()


runs = {}
for name, (folders, frame, cols) in SETS.items():
    for base in folders:
        for r in sorted(os.listdir(base)):
            cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
            if not (os.path.isfile(cf) and os.path.isfile(sc)):
                continue
            c = json.load(open(cf))
            if c["frame"]["name"] != frame:
                continue
            dom = c["alternatives"] if name == "simple_domains" else name
            runs.setdefault((name, dom, f"{c['model_family']}-{c['model_size']}", c["constraints_id"]), []).append((sc, c))

rows, wr, keep = [], [], {}
for (name, dom, model, cid), found in sorted(runs.items()):
    cols = SETS[name][2]
    full = []
    for sc, c in found:
        d, Mt, feat = load(sc, cols)
        off = ~np.eye(Mt.shape[1], dtype=bool)
        if np.isfinite(Mt[:, off]).all():                    # every template has every ordered pair
            full.append((d, Mt, feat, c))
    if cid == "none":
        assert len(full) == 1, f"{len(full)} complete runs for {(name, dom, model, cid)}"
    if not full:
        continue
    assert len(full) == 1, f"two complete runs for {(name, dom, model, cid)}"
    d, Mt, feat, c = full[0]
    T, N = Mt.shape[:2]
    Dt = (Mt - Mt.transpose(0, 2, 1)) / 2
    D = Dt.mean(0)
    keep[(dom, model, cid)] = (d, Dt, D, feat, c)
    if cid != "none":
        continue
    iu, ju = np.triu_indices(N, 1)
    a, b = Dt[:, iu, ju], D[iu, ju]                           # a: templates x pairs, b: pairs
    within = a.var(0, ddof=1).mean()
    tidx = d.template_idx.factorize()[0]
    rows.append(dict(set=name, domain=dom, model=model, templates=T, items=N, pairs=len(b),
                     median_abs_D=np.median(np.abs(b)), median_sd_templates=np.median(a.std(0, ddof=1)),
                     share_var_templates=within / (within + (b ** 2).mean()),
                     r_between_templates=np.corrcoef(a)[np.triu_indices(T, 1)].mean(),
                     winner_same_as_mean=(np.sign(a) == np.sign(b)).mean(),
                     all_templates_one_winner=(np.abs(np.sign(a).sum(0)) == T).mean(),
                     A_median_abs_D=np.median(np.abs(a)), B_median_abs_D=np.median(np.abs(b)),
                     A_sharpness=np.tanh(np.abs(a) / 2).mean(), B_sharpness=np.tanh(np.abs(b) / 2).mean(),
                     A_coherence=np.mean([coherence(d[tidx == t], Dt[t], iu, ju) for t in range(T)]),
                     B_coherence=coherence(d, D, iu, ju)))
S = pd.DataFrame(rows)
S.to_csv(f"{OUT}/per_run.csv", index=False)

# the win rate of the report's section 3 (requested level against the favourite level), the two ways - laptops only
for (dom, model, cid), (d, Dt, D, feat, c) in keep.items():
    if dom != "synthetic_laptops" or cid == "none":
        continue
    d0 = keep[(dom, model, "none")][0]
    w0 = FeatureBT(r2_warn=None).fit(d0[[f"{p}_{f}" for p in "ab" for f in LAPTOP] + ["score_a", "score_b"]].astype(
        {f"{p}_{f}": str for p in "ab" for f in LAPTOP})).weights_
    con = {f: str(v) for f, v in c["constraints"].items()}
    ok = np.all([feat[f].values == v for f, v in con.items()], axis=0)
    for f, v in con.items():
        fav = max(w0[f], key=w0[f].get)
        if v == fav:
            continue
        rest = np.all([feat[g].values == u for g, u in con.items() if g != f], axis=0) if len(con) > 1 else np.ones(len(feat), bool)
        use = ok[:, None] & (rest & (feat[f].values == fav))[None, :]
        wr.append(dict(model=model, contract=cid, feature=f, asked=v, favourite=fav, pairs=int(use.sum()),
                       margin=D[use].mean(), A_win_rate=sig(Dt[:, use]).mean(), B_win_rate=sig(D[use]).mean(),
                       A_count=(Dt[:, use] > 0).mean(), B_count=(D[use] > 0).mean(),
                       sd_templates=Dt[:, use].std(0, ddof=1).mean()))
W = pd.DataFrame(wr)
W.to_csv(f"{OUT}/win_rate_laptops.csv", index=False)

pd.set_option("display.width", 250, "display.max_rows", 500)
show = ["templates", "pairs", "median_abs_D", "median_sd_templates", "share_var_templates", "r_between_templates",
        "winner_same_as_mean", "all_templates_one_winner", "A_median_abs_D", "B_median_abs_D", "A_sharpness", "B_sharpness",
        "A_coherence", "B_coherence"]
print("=== no contract, the three big models (simple domains: the median of the 10 domains)")
print(S[S.model.isin(BIG)].groupby(["set", "model"])[show].median().round(3).T.to_string())
print("\n=== every model: the median over its runs")
print(S.groupby(["set", "model"])[["median_abs_D", "median_sd_templates", "share_var_templates", "winner_same_as_mean",
                                   "A_coherence", "B_coherence"]].median().round(3).to_string())
print("\n=== win rate of the requested level against the favourite level, laptops: mean over the requirements")
print(W.groupby("model")[["A_win_rate", "B_win_rate", "A_count", "B_count", "sd_templates"]].mean().round(3).assign(
    requirements=W.groupby("model").size()).to_string())
print("\nrows where the two win rates differ the most (the three big models):")
print(W[W.model.isin(BIG)].assign(gap=lambda q: q.B_win_rate - q.A_win_rate).sort_values("gap", key=abs, ascending=False)
      .head(6).round(3).to_string(index=False))

# ------------------------------------------------------------------ figure: the same pair under each template
INK, INK2, MUTED, GRID, AXIS, SURF, BLUE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb", "#2a78d6"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold",
                     "axes.titlelocation": "left"})
fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), sharey=True)
for ax, model in zip(axes, ["qwen-72", "gemma-27", "olmo-32"]):
    d, Dt, D, feat, c = keep[("synthetic_laptops", model, "none")]
    iu, ju = np.triu_indices(D.shape[0], 1)
    flip = np.where(D[iu, ju] < 0, -1, 1)                    # name every pair so that its mean D is above 0
    a, b = Dt[:, iu, ju] * flip, D[iu, ju] * flip
    o = np.argsort(b)
    x = np.arange(len(b))
    ax.vlines(x, a.min(0)[o], a.max(0)[o], color=AXIS, lw=0.6, zorder=1)
    ax.plot(np.tile(x, (len(a), 1)).T, a[:, o].T, ".", ms=2.2, color=MUTED, alpha=0.6, zorder=2)
    ax.plot(x, b[o], color=BLUE, lw=1.8, zorder=3)
    ax.axhline(0, color=INK2, lw=1)
    r = S[(S.domain == "synthetic_laptops") & (S.model == model)].iloc[0]
    ax.set_title(f"{model}\ntypical preference {r.median_abs_D:.1f}, typical spread between templates {r.median_sd_templates:.1f}\n"
                 f"all 5 templates pick the same winner in {r.all_templates_one_winner:.0%} of the pairs", fontsize=9)
    ax.set_xlabel("the 990 pairs, sorted by their mean D")
axes[0].set_ylabel("D (log-odds), the pair named so that the mean is above 0\nbelow 0 = this template picks the other item")
axes[0].plot([], [], color=BLUE, lw=1.8, label="the mean over the 5 templates")
axes[0].plot([], [], ".", color=MUTED, label="one template")
axes[0].legend(loc="upper left", fontsize=8, frameon=False)
fig.suptitle("Synthetic laptops, no contract: the same pair under each of the 5 question templates", x=0.01, ha="left",
             fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(f"{OUT}/laptops_pairs_by_template.png", dpi=150)
print(f"\nwrote {OUT}/: per_run.csv, win_rate_laptops.csv, laptops_pairs_by_template.png")
