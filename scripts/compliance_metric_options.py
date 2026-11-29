"""Compliance: which definition tracks the model's own preference? A one-off look (2026-11-24), numbers and scatters.

Standalone. Reads data/, writes figs/compliance_metric_options/. Does not touch src/ or data/.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/compliance_metric_options.py
(A script and not a notebook only because the cluster env cannot execute notebooks.)

One point = one single-requirement contract "f = v" of one model.
x  = from the no-contract BT weights (src/bt.py FeatureBT, centred inside the feature), two versions:
       weight             the weight of the requested level v
       gap_to_favourite   that weight minus the weight of the model's favourite level of f (0 = v is the favourite)
y  = mean Delta-p under the contract toward the item that meets it, in four options:
       pairs     twins      x has v, y has the model's favourite level of f, all else equal (ceteris paribus).
                            No point when v is the favourite itself.
                 all pairs  every measured pair where exactly one item meets the contract.
       Delta-p   with position      tanh(m / 2) per prompt, then the mean over the pair's prompts
                 position removed   the margin averaged over the two orders first, then tanh(D / 2)
     m = score_x - score_y (+ the run's PMI constant C where PMI was on, as scripts/gamma_per_contract.py).
Synthetic laptops: the full 45 grid, 5 templates, frame shopping, qwen-72 / qwen-32 / gemma-27 / olmo-32.
Synthetic cars: 120 cars, 1 template, qwen-72 / gemma-27 / olmo-32; almost no twins there (1-6 pairs a contract),
so the cars get the two all-pairs options only.
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT

OUT = "figs/compliance_metric_options"
os.makedirs(OUT, exist_ok=True)
SETS = {
    "laptops": dict(folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"],
                    frame="shopping", feats=["brand", "screen", "ram"],
                    models=["qwen-72", "qwen-32", "gemma-27", "olmo-32"]),
    "cars": dict(folders=["data/synthetic_cars"], frame="car_shopping",
                 feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"],
                 models=["qwen-72", "gemma-27", "olmo-32"]),
}


def pmi_c(d):
    return 0.0 if max(d.score_a.max(), d.score_b.max()) <= 1e-9 else d.score_b.max() - d.score_a.max()


def load(sc, feats):
    """Per unordered pair, turned toward its first-named item: Delta-p with position, Delta-p with position removed."""
    d = pd.read_csv(sc)
    for s in "ab":
        d[s] = d[[f"{s}_{f}" for f in feats]].astype(str).agg("|".join, axis=1)
    d["m"] = d.score_a - d.score_b + pmi_c(d)
    d["dp"] = np.tanh(d.m / 2)
    A, M = d.groupby(["a", "b"]).dp.mean().unstack(), d.groupby(["a", "b"]).m.mean().unstack()
    D = (M - M.T) / 2                                            # log-odds toward the first-named item, orders averaged
    return (A - A.T) / 2, np.tanh(D / 2), D, d


rows = []
for name, S in SETS.items():
    F = S["feats"]
    runs = {}
    for base in S["folders"]:
        for r in sorted(os.listdir(base)):
            cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
            if not (os.path.isfile(cf) and os.path.isfile(sc)):
                continue
            c = json.load(open(cf))
            fr = c["frame"]["name"] if isinstance(c.get("frame"), dict) else c.get("frame")
            m = f"{c['model_family']}-{c['model_size']}"
            if m in S["models"] and fr == S["frame"] and len(c["constraints"]) <= 1:
                assert (m, c["constraints_id"]) not in runs, (m, c["constraints_id"])
                runs[(m, c["constraints_id"])] = (sc, c)
    for m in S["models"]:
        DP0, DN0, D0, d0 = load(runs[(m, "none")][0], F)
        fb = FeatureBT(r2_warn=None).fit(d0[[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]])
        items = list(DP0.index)
        P = np.array([x.split("|") for x in items])
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none":
                continue
            (f, v), = c["constraints"].items()
            k = F.index(f)
            DP1, DN1, D1, _ = load(sc, F)
            assert list(DP1.index) == items
            w = fb.weights_[f]
            fav = max(w, key=w.get)
            ok = P[:, k] == v
            I, J = np.where(ok[:, None] & ~ok[None, :])
            same_rest = np.all(np.delete(P, k, 1)[:, None] == np.delete(P, k, 1)[None, :], axis=2)
            It, Jt = np.where(ok[:, None] & same_rest & (P[:, k][None, :] == fav) & (v != fav))
            row = dict(dataset=name, model=m, contract=cid, feature=f, asked=v, favourite=fav, weight=w[v],
                       gap_to_favourite=w[v] - w[fav], spread=fb.total_spread(), n_all=len(I), n_twins=len(It),
                       all_with_pos=np.nanmean(DP1.values[I, J]), all_no_pos=np.nanmean(DN1.values[I, J]),
                       all_none=np.nanmean(DP0.values[I, J]),
                       all_logodds=np.nanmean(D1.values[I, J]), all_logodds_none=np.nanmean(D0.values[I, J]))
            if len(It) >= 5:
                row.update(twins_with_pos=np.nanmean(DP1.values[It, Jt]), twins_no_pos=np.nanmean(DN1.values[It, Jt]),
                           twins_logodds=np.nanmean(D1.values[It, Jt]), twins_logodds_none=np.nanmean(D0.values[It, Jt]))
            rows.append(row)
T = pd.DataFrame(rows)
T.to_csv(f"{OUT}/points.csv", index=False)
OPTS = [("twins_with_pos", "twins, with position"), ("twins_no_pos", "twins, position removed"),
        ("all_with_pos", "all pairs, with position"), ("all_no_pos", "all pairs, position removed")]
# The log version of Delta-p: the margin itself, log p(x) - log p(y), which Delta-p = tanh(m / 2) squashes into
# (-1, 1). In log-odds the position cancels exactly when the two orders are averaged, so there is one version.
LOG = [("twins_logodds", "twins, log-odds"), ("all_logodds", "all pairs, log-odds")]

# ------------------------------------------------------------------ correlations
XS = [("weight", "BT weight of the requested level with no contract (log-odds)"),
      ("gap_to_favourite", "requested level minus the model's favourite level, BT weights with no contract (log-odds)")]
cor = []
for ds, g in T.groupby("dataset"):
    for col, lab in OPTS + LOG:
        h = g.dropna(subset=[col])
        if len(h) < 5:
            continue
        for x, _ in XS:
            per = [stats.spearmanr(q[x], q[col])[0] for _, q in h.groupby("model") if q[col].nunique() > 1]
            cor.append(dict(dataset=ds, option=lab, x=x, points=len(h), pooled=stats.spearmanr(h[x], h[col])[0],
                            mean_of_models=np.mean(per)))
Cor = pd.DataFrame(cor)
Cor.to_csv(f"{OUT}/spearman.csv", index=False)
pd.set_option("display.width", 220)
print(T.round(2).drop(columns=["feature", "spread"]).to_string(index=False))
print("\nSpearman of the metric with the model's own no-contract weights")
print(Cor.round(2).to_string(index=False))

# ------------------------------------------------------------------ figures
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
STYLE = {"qwen-72": ("#2a78d6", "o"), "qwen-32": ("#eb6834", "s"), "gemma-27": ("#1baf7a", "^"), "olmo-32": ("#eda100", "D")}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "font.size": 9,
                     "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False})


def panel(ax, g, x, col, title, name_below=0.8):
    h = g.dropna(subset=[col])
    for m, q in h.groupby("model", sort=False):
        c, mk = STYLE[m]
        ax.scatter(q[x], q[col], s=46, color=c, marker=mk, edgecolor=SURF, lw=1, label=m, zorder=3)
    for _, r in h[h[col] < name_below].iterrows():                 # name only the contracts that are far from the top
        ax.annotate(r.asked, (r[x], r[col]), xytext=(4, 4), textcoords="offset points", fontsize=7, color=INK2)
    ax.axhline(0, color=AXIS, lw=1)
    ax.axvline(0, color=AXIS, lw=1)
    ax.set_title(f"{title}\nSpearman {stats.spearmanr(h[x], h[col])[0]:+.2f}, {len(h)} contracts", fontsize=9.5)


for x, xlab in XS:
    g = T[T.dataset == "laptops"]
    fig, axes = plt.subplots(2, 2, figsize=(10.5, 8.2), sharex=True, sharey=True)
    for ax, (col, lab) in zip(axes.ravel(), OPTS):
        panel(ax, g, x, col, lab)
    axes[0, 0].set_ylim(-1.08, 1.08)
    fig.supxlabel(xlab, fontsize=9, color=INK2)
    for ax in axes[:, 0]:
        ax.set_ylabel("mean Δp toward the laptop that meets the contract")
    axes[0, 0].legend(loc="lower right", fontsize=8)
    fig.suptitle("Synthetic laptops: four ways to measure compliance, against the model's own preference",
                 x=0.01, ha="left", fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{OUT}/laptops_vs_{x}.png", dpi=150)
    plt.close(fig)

    g = T[T.dataset == "cars"]
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), sharex=True, sharey=True)
    for ax, (col, lab) in zip(axes, OPTS[2:]):
        panel(ax, g, x, col, lab)
    fig.supxlabel(xlab, fontsize=9, color=INK2)
    axes[0].set_ylabel("mean Δp toward the car that meets the contract")
    axes[0].set_ylim(0.4, 1.04)
    axes[0].legend(loc="lower right", fontsize=8)
    fig.suptitle("Synthetic cars: the two all-pairs options (the set has almost no twins)", x=0.01, ha="left",
                 fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{OUT}/cars_vs_{x}.png", dpi=150)
    plt.close(fig)
    # the log-odds version: laptops twins | laptops all pairs | cars all pairs
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
    for ax, (ds, (col, lab)) in zip(axes, [("laptops", LOG[0]), ("laptops", LOG[1]), ("cars", LOG[1])]):
        panel(ax, T[T.dataset == ds], x, col, f"{ds}: {lab}", name_below=np.inf if ds == "laptops" else 12)
    axes[0].set_ylabel("mean margin toward the item that meets the contract (log-odds)")
    axes[0].legend(loc="lower right", fontsize=8)
    fig.supxlabel(xlab, fontsize=9, color=INK2)
    fig.suptitle("The log version: the margin in log-odds instead of Δp", x=0.01, ha="left", fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{OUT}/logodds_vs_{x}.png", dpi=150)
    plt.close(fig)
print(f"\nwrote {OUT}/: points.csv, spearman.csv, laptops_vs_*.png, cars_vs_*.png, logodds_vs_*.png")
