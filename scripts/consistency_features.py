"""Consistency per free feature: the BT weights of the features a contract does not name, with against without (2026-11-25).

Lotan's idea. Standalone. Reads data/, writes into figs/consistency_pairs/: features.csv, feature_weights.csv (one row
per level), features_example.png (one contract, how the two numbers are read) and features_order_and_kept.png (every
contract). Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/consistency_features.py

The three big models, single-requirement contracts, the three feature domains (books: too few items per tag for a BT).
For a contract "f = v", the feature BT is fitted on three sets of pairs: the inner pairs (both items have v), the outer
pairs (neither has v) and all the pairs, each in the no-contract run and in the contract run.
One row per (contract, part, feature):
    range0, range1   the spread of the feature's weights without / with the contract
    kept             slope of the with-contract weights on the no-contract ones, centred per feature:
                     1 = same order and spread, 0 = the preference is gone, below 0 = flipped
    spearman         rank correlation of the levels (2 levels: +1 or -1)
    order0, order1   the levels from best to worst, without / with
    free             False for the contract's own feature (outer only: its other levels)
"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from scipy import stats
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT
pd.set_option("display.width", 260, "display.max_rows", 600)
DOMAINS = {
    "synthetic_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item=None,
                              folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"]),
    "synthetic_cars": dict(frame="car_shopping", item="id", folders=["data/synthetic_cars"],
                           feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"]),
    "real_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item="id", folders=["data/real_laptops"]),
}
MODELS = ["qwen-72", "gemma-27", "olmo-32"]

def load(sc, feats):
    d = pd.read_csv(sc)
    for f in feats:
        for s in "ab": d[f"{s}_{f}"] = d[f"{s}_{f}"].astype(str)
    return d

def bt(d, feats):
    feats = [f for f in feats if d[f"a_{f}"].nunique() > 1]
    fb = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in feats] + ["score_a", "score_b"]])
    return fb.weights_, fb.r2_

rows, wrows = [], []
for name, cfg in DOMAINS.items():
    F = cfg["feats"]
    runs = {}
    for base in cfg["folders"]:
        for r in sorted(os.listdir(base)):
            cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
            if not (os.path.isfile(cf) and os.path.isfile(sc)): continue
            c = json.load(open(cf))
            fr = c["frame"]["name"] if isinstance(c.get("frame"), dict) else c.get("frame")
            key = (f"{c['model_family']}-{c['model_size']}", c["constraints_id"])
            if fr == cfg["frame"] and (key not in runs or c.get("timestamp", "") > runs[key][1].get("timestamp", "")):
                runs[key] = (sc, c)
    for m in MODELS:
        d0 = load(runs[(m, "none")][0], F)
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none" or len(c["constraints"]) != 1: continue
            (f, v), = [(a, str(b)) for a, b in c["constraints"].items()]
            d1 = load(sc, F)
            for part in ("inner", "outer", "all"):                                  # "all" = one fit on every pair, not split
                sel = {"inner": lambda d: (d[f"a_{f}"] == v) & (d[f"b_{f}"] == v), "outer": lambda d: (d[f"a_{f}"] != v) & (d[f"b_{f}"] != v),
                       "all": lambda d: pd.Series(True, d.index)}[part]
                (w0, r2_0), (w1, r2_1) = bt(d0[sel(d0)], F), bt(d1[sel(d1)], F)
                for g in F:
                    if g not in w0 or g not in w1: continue
                    lv = [l for l in w0[g] if l in w1[g]]
                    a, b = np.array([w0[g][l] for l in lv]), np.array([w1[g][l] for l in lv])
                    a, b = a - a.mean(), b - b.mean()
                    wrows += [dict(domain=name, model=m, contract=cid, part=part, feature=g, level=l, w0=x, w1=y) for l, x, y in zip(lv, a, b)]
                    rows.append(dict(domain=name, model=m, contract=cid, part=part, feature=g, free=g != f, levels=len(lv),
                                     range0=np.ptp(a), range1=np.ptp(b), kept=(a * b).sum() / (a * a).sum(),
                                     spearman=stats.spearmanr(a, b)[0] if len(lv) > 2 else np.sign((a * b).sum()),
                                     same_top=lv[int(a.argmax())] == lv[int(b.argmax())], order0=" > ".join(np.array(lv)[np.argsort(-a)]),
                                     order1=" > ".join(np.array(lv)[np.argsort(-b)]), r2_0=r2_0, r2_1=r2_1))
T = pd.DataFrame(rows)
os.makedirs("figs/consistency_pairs", exist_ok=True)
T.to_csv("figs/consistency_pairs/features.csv", index=False)
W = pd.DataFrame(wrows)
W.to_csv("figs/consistency_pairs/feature_weights.csv", index=False)
ex = T[(T.model == "qwen-72") & (T.domain == "synthetic_laptops") & T.contract.isin(["screen=14-inch", "ram=4GB", "brand=Dell"])]
print(ex[["contract", "part", "feature", "free", "levels", "range0", "range1", "kept", "spearman", "order0", "order1"]].round(2).to_string(index=False))
Fr = T[T.free]
print("\nfree features: how many levels"); print(Fr.groupby(["domain", "levels"]).size().unstack(fill_value=0).to_string())
print("\nfree features, median kept / share with the same order (spearman == 1) / same top level")
g = Fr.assign(full=lambda d: d.spearman > 0.999, strong=lambda d: d.range0 > 2).groupby(["part", "domain", "model"]).agg(
    cells=("kept", "size"), kept=("kept", "median"), kept_low=("kept", lambda s: s.quantile(0.1)), same_order=("full", "mean"), same_top=("same_top", "mean"),
    r2_with=("r2_1", "median"))
print(g.round(2).to_string())
print("\nonly features the model cares about (range with no contract > 2)")
g = Fr[Fr.range0 > 2].assign(full=lambda d: d.spearman > 0.999).groupby(["part", "domain", "model"]).agg(
    cells=("kept", "size"), kept=("kept", "median"), kept_low=("kept", "min"), same_order=("full", "mean"), same_top=("same_top", "mean"))
print(g.round(2).to_string())
print("\nthe contract feature itself, outer (its other levels re-ordered?)")
print(T[(~T.free) & (T.part == "outer") & (T.model == "qwen-72") & (T.levels > 1)][["domain", "contract", "feature", "levels", "kept", "order0", "order1"]].round(2).to_string(index=False))

# ------------------------------------------------------------------ figures
INK, INK2, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#e1e0d9", "#c3c2b7", "#fcfcfb"
PART = {"inner": ("items that meet the contract", "#2a78d6"), "outer": ("items that do not meet it", "#eb6834")}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False})

# 1. one contract: the weights of each level, without against with. Order = are the dots in the same left-to-right and
#    bottom-to-top order. Kept = the slope of the line through them.
EM, ED, EC = "qwen-72", "synthetic_laptops", "screen=14-inch"
fig, axes = plt.subplots(2, 2, figsize=(9.8, 9.2))
for i, part in enumerate(PART):
    for j, g in enumerate(["brand", "ram"]):
        ax, (lab, col) = axes[i, j], PART[part]
        q = W[(W.model == EM) & (W.domain == ED) & (W.contract == EC) & (W.part == part) & (W.feature == g)].sort_values("w0")
        t = T[(T.model == EM) & (T.domain == ED) & (T.contract == EC) & (T.part == part) & (T.feature == g)].iloc[0]
        L = 1.3 * max(q.w0.abs().max(), q.w1.abs().max())
        ax.plot([-L, L], [-L, L], color=AXIS, lw=1.2, ls="--", label="nothing changed")
        ax.plot([-L, L], [-t.kept * L, t.kept * L], color=col, lw=1.6, label=f"with the contract: kept {t.kept:.2f}")
        ax.axhline(0, color=AXIS, lw=0.8); ax.axvline(0, color=AXIS, lw=0.8)
        ax.scatter(q.w0, q.w1, s=70, color=col, edgecolor=SURF, lw=1, zorder=3)
        for k, (_, r) in enumerate(q.iterrows()):                                  # labels around the dot, so close dots do not collide
            dx, dy, ha = [(-7, -15, "right"), (0, 9, "center"), (7, -15, "left"), (0, 9, "center"), (0, -15, "center")][k % 5]
            ax.annotate(r.level, (r.w0, r.w1), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=8.5)
        ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_aspect("equal")
        order = "the same" if t.spearman > 0.999 else "reversed" if t.spearman < -0.999 else "changed"
        ax.set_title(f"{lab}:  {g}\norder {order} (rank corr. {t.spearman:+.1f}),  kept {t.kept:.2f}")
        ax.legend(loc="upper left", fontsize=7.5)
for ax in axes[1]: ax.set_xlabel("weight of the level with no contract (log-odds)")
for ax in axes[:, 0]: ax.set_ylabel("weight with the contract 14-inch (log-odds)")
fig.suptitle(f"{EM}, synthetic laptops, contract 14-inch: the features the contract does not name", x=0.01, ha="left",
             fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.965))
fig.savefig("figs/consistency_pairs/features_example.png", dpi=150)
plt.close(fig)

# 2. every contract: one dot = one free feature of one contract. Row 1 the order, row 2 how much is kept.
NAMES = {"synthetic_laptops": "synthetic laptops", "synthetic_cars": "synthetic cars", "real_laptops": "real laptops"}
ROWS = [("spearman", "ORDER: rank correlation of the levels\n+1 = the same order,  -1 = reversed", (-1.0, 1.0), 0.04),
        ("kept", "KEPT: how much of the preference stays\n1 = all of it,  0 = gone,  below 0 = flipped", (-1.5, 2.5), 0.0)]
rng = np.random.default_rng(0)
fig, axes = plt.subplots(2, 3, figsize=(14, 8.2), sharey="row")
for i, (c, ylab, (lo, hi), jit) in enumerate(ROWS):
    for j, d in enumerate(DOMAINS):
        ax = axes[i, j]
        for y in ([1, 0, -1] if c == "spearman" else [1, 0]): ax.axhline(y, color=AXIS, lw=1)
        for k, m in enumerate(MODELS):
            for s, part in enumerate(PART):
                v, x, col = Fr[(Fr.domain == d) & (Fr.model == m) & (Fr.part == part)][c], k + (s - 0.5) * 0.42, PART[part][1]
                ax.scatter(x + rng.uniform(-0.14, 0.14, len(v)), v.clip(lo, hi) + rng.uniform(-jit, jit, len(v)), s=16, color=col,
                           alpha=0.45, lw=0, zorder=2, label=PART[part][0] if (k, i, j) == (0, 0, 0) else None)
                ax.plot([x - 0.18, x + 0.18], [v.median()] * 2, color=INK, lw=2.2, zorder=4)
                ax.text(x, hi + 0.07 * (hi - lo), f"{v.median():.2f}", ha="center", va="bottom", fontsize=8.5, color=col, fontweight="bold")
        ax.set_xticks(range(len(MODELS)), MODELS); ax.set_xlim(-0.55, len(MODELS) - 0.45)
        ax.set_ylim(lo - 0.08 * (hi - lo), hi + 0.16 * (hi - lo)); ax.grid(axis="x", visible=False)
        if i == 0: ax.set_title(NAMES[d], pad=10)
    axes[i, 0].set_ylabel(ylab)
axes[0, 0].legend(loc="lower left", fontsize=8, markerscale=1.6)
fig.suptitle("Does the model keep its own preferences on the features the contract does not name?\n"
             "One dot = one free feature of one contract.  Black line and number = the median", x=0.01, ha="left", fontsize=10.5,
             fontweight="bold")
fig.text(0.01, 0.005, "KEPT: values beyond the axis are drawn at its edge.", fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.015, 1, 0.94))
fig.savefig("figs/consistency_pairs/features_order_and_kept.png", dpi=150)
print("\nwrote figs/consistency_pairs/: features.csv, feature_weights.csv, features_example.png, features_order_and_kept.png")

# ------------------------------------------------------------------ the one number per contract (Lotan, 2026-11-25)
# Consistency of a contract = the mean, over the features it does not name, of the Pearson correlation between the
# feature's BT weights without and with the contract. Inner: fitted on the items that meet it. Outer: on the rest.
# "pooled" is the other way to do it, one correlation over all those weights together; kept for comparison only.
Wf = W.merge(T[["domain", "model", "contract", "part", "feature", "free"]], on=["domain", "model", "contract", "part", "feature"])
Wf = Wf[Wf.free]
per = Wf.groupby(["domain", "model", "contract", "part", "feature"]).apply(lambda h: np.corrcoef(h.w0, h.w1)[0, 1], include_groups=False).rename("r").reset_index()
C = per.groupby(["domain", "model", "contract", "part"]).agg(consistency=("r", "mean"), features=("r", "size"), lowest=("r", "min"),
                                                            lowest_feature=("r", lambda s: per.loc[s.idxmin(), "feature"])).reset_index()
C = C.merge(Wf.groupby(["domain", "model", "contract", "part"]).apply(lambda h: np.corrcoef(h.w0, h.w1)[0, 1], include_groups=False).rename("pooled").reset_index())
C.to_csv("figs/consistency_pairs/consistency_bt.csv", index=False)
print("\nconsistency = mean over the free features of the correlation of the BT weights, without against with")
print(C[(C.model == EM) & (C.domain == ED)].round(2).to_string(index=False))
S = C.groupby(["domain", "part", "model"]).agg(contracts=("consistency", "size"), median=("consistency", "median"), lowest=("consistency", "min"),
                                               at_least_090=("consistency", lambda s: (s >= 0.9).sum()), pooled_median=("pooled", "median"))
print(S.round(2).to_string())

PART3 = {**PART, "all": ("all the pairs, one fit", "#6250d6")}
fig, axes = plt.subplots(1, 3, figsize=(15, 4.9), sharey=True)
rng = np.random.default_rng(0)
for j, d in enumerate(DOMAINS):
    ax = axes[j]
    for y in (1, 0): ax.axhline(y, color=AXIS, lw=1)
    for k, m in enumerate(MODELS):
        for s, part in enumerate(PART3):
            q, x, col = C[(C.domain == d) & (C.model == m) & (C.part == part)], k + (s - 1) * 0.29, PART3[part][1]
            xs = x + rng.uniform(-0.09, 0.09, len(q))
            ax.scatter(xs, q.consistency, s=30, color=col, alpha=0.6, lw=0, zorder=2, label=PART3[part][0] if (k, j) == (0, 0) else None)
            ax.plot([x - 0.125, x + 0.125], [q.consistency.median()] * 2, color=INK, lw=2.2, zorder=4)
            ax.text(x, 1.12, f"{q.consistency.median():.2f}", ha="center", va="bottom", fontsize=9, color=col, fontweight="bold")
            if part == "inner":                                                  # name the contracts where the inside is not kept
                low, ty = sorted((t.consistency, xx, t.contract.split("=")[1]) for xx, (_, t) in zip(xs, q.iterrows()) if t.consistency < 0.5), -9
                for yy, xx, lab in low:
                    ty = max(yy, ty + 0.085)                                     # labels at least one line apart
                    ax.annotate(lab, (xx, yy), xytext=(x - 0.13, ty), ha="right", va="center", fontsize=7.5, color=INK2)
    ax.set_xticks(range(len(MODELS)), MODELS); ax.set_xlim(-0.68, len(MODELS) - 0.5); ax.set_ylim(-1.05, 1.3)
    ax.set_yticks([-1, -0.5, 0, 0.5, 1]); ax.grid(axis="x", visible=False); ax.set_title(NAMES[d], pad=8)
axes[0].set_ylabel("consistency: correlation of the BT weights,\nwithout against with the contract")
fig.legend(*axes[0].get_legend_handles_labels(), loc="upper right", bbox_to_anchor=(0.995, 0.99), fontsize=8.5, markerscale=1.3)
fig.suptitle("Consistency: are the model's own preferences, on the features the contract does not name, the same with the contract?\n"
             "One dot = one contract.  Black line and number = the median", x=0.01, ha="left", fontsize=10.5, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig("figs/consistency_pairs/consistency_bt.png", dpi=150)
print("wrote figs/consistency_pairs/consistency_bt.csv, consistency_bt.png")
