"""Compliance in log-odds: over WHICH pairs? Ways to say "this item fits the contract, that one fits the agent".
A one-off look (2026-11-24). Standalone. Reads data/, writes figs/compliance_pair_sets/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/compliance_pair_sets.py

One cell = one single-requirement contract "f = v" of one model. The number of a cell is always the same thing:
the mean margin D1(x, y) under the contract, in log-odds, the two orders averaged, x = the item on the contract's
side. Only the SET OF PAIRS changes:

    twins      x has v, y has the agent's favourite level of f, all else equal             (the reference)
    level      x has v, y has the favourite level, the other features free                 (twins left out)
    near       "level", and exactly one other feature differs
    matched    "level", and the agent itself sees the rest as equal: the 20% of the pairs with the smallest
               |u_rest(x) - u_rest(y)|, u_rest = the no-contract BT weights of the other features
    level_conflict   "level", only the pairs where with no contract the agent picks y (D0 < 0)
    conflict   x meets the contract, y does not, and with no contract the agent picks y (D0 < 0)
    top        x meets the contract, y is one of the agent's top items with no contract that do not meet it
               (top 10% of all items by the no-contract mean margin)
    top_top    "top", and x is one of the agent's own top items among those that meet the contract
    all        x meets the contract, y does not

The agent's favourite level = the highest no-contract BT weight (src/bt.py FeatureBT).
Sampling test: 10% of the pairs drawn at random (the same pairs with and without the contract), 30 seeds; the BT
weights and the favourite level are kept from the full data, the top items are re-ranked on the sample.
"""
import json
import os
import sys
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT

OUT = "figs/compliance_pair_sets"
os.makedirs(OUT, exist_ok=True)
SETS = {
    "laptops": dict(folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"],
                    frame="shopping", feats=["brand", "screen", "ram"],
                    models=["qwen-72", "qwen-32", "gemma-27", "olmo-32"]),
    "cars": dict(folders=["data/synthetic_cars"], frame="car_shopping",
                 feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"],
                 models=["qwen-72", "gemma-27", "olmo-32"]),
}
OPTIONS = ["twins", "level", "near", "matched", "level_conflict", "conflict", "top", "top_top", "all"]
N_SEEDS, FRAC, MIN_PAIRS = 30, 0.10, 5


def load(sc, feats):
    d = pd.read_csv(sc)
    for s in "ab":
        d[s] = d[[f"{s}_{f}" for f in feats]].astype(str).agg("|".join, axis=1)
    d["m"] = d.score_a - d.score_b                    # the PMI constant cancels when the two orders are averaged
    M = d.groupby(["a", "b"]).m.mean().unstack()
    return (M - M.T) / 2, d


def pair_sets(P, k, v, fav, D0, u_rest, keep):
    """Boolean matrices [x, y] of every option. `keep` = the pairs that were measured (all, or a sample)."""
    ok = P[:, k] == v
    rest = np.delete(P, k, 1)
    ndiff = (rest[:, None] != rest[None, :]).sum(2)
    lev = ok[:, None] & (P[:, k] == fav)[None, :] & (v != fav) & keep
    S = dict(twins=lev & (ndiff == 0), level=lev & (ndiff > 0), near=lev & (ndiff == 1))
    du = np.abs(u_rest[:, None] - u_rest[None, :])
    S["matched"] = S["level"] & (du <= np.quantile(du[S["level"]], 0.2)) if S["level"].any() else S["level"]
    S["level_conflict"] = S["level"] & (D0 < 0)
    broad = ok[:, None] & ~ok[None, :] & keep
    with warnings.catch_warnings():                                    # an item with no sampled pair: NaN, ranked last
        warnings.simplefilter("ignore", RuntimeWarning)
        borda = np.nanmean(np.where(keep, D0, np.nan), axis=1)          # the agent's own ranking, no contract
    n_top = max(1, round(0.10 * len(P)))
    top_not = np.zeros(len(P), bool)
    top_not[[i for i in np.argsort(-borda) if not ok[i]][:n_top]] = True
    top_ok = np.zeros(len(P), bool)
    top_ok[[i for i in np.argsort(-borda) if ok[i]][:n_top]] = True
    S.update(conflict=broad & (D0 < 0), top=broad & top_not[None, :], top_top=broad & top_ok[:, None] & top_not[None, :],
             all=broad)
    return S


rows, samp, isamp, comp = [], [], [], []
for name, cfg in SETS.items():
    F = cfg["feats"]
    runs = {}
    for base in cfg["folders"]:
        for r in sorted(os.listdir(base)):
            cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
            if not (os.path.isfile(cf) and os.path.isfile(sc)):
                continue
            c = json.load(open(cf))
            fr = c["frame"]["name"] if isinstance(c.get("frame"), dict) else c.get("frame")
            m = f"{c['model_family']}-{c['model_size']}"
            if m in cfg["models"] and fr == cfg["frame"] and len(c["constraints"]) <= 2:
                assert (m, c["constraints_id"]) not in runs
                runs[(m, c["constraints_id"])] = (sc, c)
    for mi, m in enumerate(cfg["models"]):
        D0, d0 = load(runs[(m, "none")][0], F)
        fb = FeatureBT(r2_warn=None).fit(d0[[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]])
        items = list(D0.index)
        P = np.array([x.split("|") for x in items])
        D0 = D0.values
        full = ~np.eye(len(P), dtype=bool)
        for ci, ((mm, cid), (sc, c)) in enumerate(sorted(runs.items())):
            if mm != m or cid == "none":
                continue
            D1 = load(sc, F)[0].values
            if len(c["constraints"]) == 2:
                # ---- a double contract, one requirement at a time: y breaks ONLY the requirement on f
                con = c["constraints"]
                got = np.isfinite(D1)                                    # a cars double contract has only part of the pairs
                ok_all = np.all([P[:, F.index(g)] == u for g, u in con.items()], axis=0)
                free = [j for j, g in enumerate(F) if g not in con]
                same_free = (P[:, free][:, None] == P[:, free][None, :]).all(2)
                for f, v in con.items():
                    k = F.index(f)
                    fav = max(fb.weights_[f], key=fb.weights_[f].get)
                    others = np.all([P[:, F.index(g)] == u for g, u in con.items() if g != f], axis=0)
                    only_f = ok_all[:, None] & others[None, :] & (P[:, k] != v)[None, :] & got
                    lev = only_f & (P[:, k] == fav)[None, :]
                    sets2 = dict(twins=lev & same_free, level=lev & ~same_free, level_conflict=lev & ~same_free & (D0 < 0),
                                 conflict=only_f & (D0 < 0), all=only_f)
                    comp.append(dict(dataset=name, model=m, contract=cid, requirement=f"{f}={v}", favourite=fav,
                                     **{o: (D1[q].mean() if q.any() else np.nan) for o, q in sets2.items()},
                                     **{f"n_{o}": int(q.sum()) for o, q in sets2.items()}))
                whole = ok_all[:, None] & ~ok_all[None, :] & got
                comp.append(dict(dataset=name, model=m, contract=cid, requirement="the whole contract", conflict=D1[whole & (D0 < 0)].mean(),
                                 n_conflict=int((whole & (D0 < 0)).sum()), all=D1[whole].mean(), n_all=int(whole.sum())))
                continue
            (f, v), = c["constraints"].items()
            k = F.index(f)
            w = fb.weights_[f]
            fav = max(w, key=w.get)
            u_rest = np.array([sum(fb.weights_[g][it[j]] for j, g in enumerate(F) if g != f) for it in P])
            S = pair_sets(P, k, v, fav, D0, u_rest, full)
            row = dict(dataset=name, model=m, contract=cid, asked=v, favourite=fav, gap_to_favourite=w[v] - w[fav])
            for o in OPTIONS:
                n = int(S[o].sum())
                row[f"n_{o}"] = n
                row[o] = D1[S[o]].mean() if n else np.nan
                row[f"{o}_none"] = D0[S[o]].mean() if n else np.nan
            ci_, cj_ = np.where(S["conflict"])
            wy = np.array([w[l] for l in P[cj_, k]])
            row.update(conflict_y_has_favourite=(P[cj_, k] == fav).mean() if len(ci_) else np.nan,
                       conflict_feature_against_x=(wy > w[v]).mean() if len(ci_) else np.nan,     # y's level is liked more
                       conflict_weak=(D0[S["conflict"]] > -2).mean() if len(ci_) else np.nan,
                       level_is_conflict=(D0[S["level"]] < 0).mean() if S["level"].any() else np.nan)
            rows.append(row)
            # ---- the same cell on a 10% sample of the pairs
            iu, ju = np.triu_indices(len(P), 1)
            for seed in range(N_SEEDS):
                rng = np.random.default_rng([mi, ci, seed])
                pick = rng.random(len(iu)) < FRAC
                keep = np.zeros_like(full)
                keep[iu[pick], ju[pick]] = keep[ju[pick], iu[pick]] = True
                Ss = pair_sets(P, k, v, fav, D0, u_rest, keep)
                samp.append(dict(dataset=name, model=m, contract=cid, seed=seed,
                                 **{o: (D1[Ss[o]].mean() if Ss[o].sum() >= MIN_PAIRS else np.nan) for o in OPTIONS},
                                 **{f"n_{o}": int(Ss[o].sum()) for o in OPTIONS}))
                half = rng.random(len(P)) < 0.5                         # half of the ITEMS, all their pairs
                Si = pair_sets(P, k, v, fav, D0, u_rest, full & half[:, None] & half[None, :])
                isamp.append(dict(dataset=name, model=m, contract=cid, seed=seed,
                                  **{o: (D1[Si[o]].mean() if Si[o].sum() >= MIN_PAIRS else np.nan) for o in OPTIONS}))
T, Sm, Im, Cp = pd.DataFrame(rows), pd.DataFrame(samp), pd.DataFrame(isamp), pd.DataFrame(comp)
Cp.to_csv(f"{OUT}/double_contracts.csv", index=False)
T.to_csv(f"{OUT}/cells.csv", index=False)
pd.set_option("display.width", 250, "display.max_rows", 300)

# ------------------------------------------------------------------ 1. against the twins (laptops)
L = T[(T.dataset == "laptops") & T.twins.notna()]
print(f"LAPTOPS, the {len(L)} cells that have twins: the margin under the contract, by set of pairs")
print(L[["model", "asked"] + OPTIONS].round(1).to_string(index=False))
A = []
for o in OPTIONS[1:]:
    h = L.dropna(subset=[o])
    per = [stats.spearmanr(q.twins, q[o])[0] for _, q in h.groupby("model")]
    A.append(dict(option=o, cells=len(h), pairs_per_cell=L[f"n_{o}"].median(), spearman_pooled=stats.spearmanr(h.twins, h[o])[0],
                  spearman_per_model=np.mean(per), mean_abs_diff=(h[o] - h.twins).abs().mean(),
                  mean_diff=(h[o] - h.twins).mean(), sign_agrees=int((np.sign(h[o]) == np.sign(h.twins)).sum())))
A = pd.DataFrame(A)
A.to_csv(f"{OUT}/against_twins.csv", index=False)
print("\nagreement with the twins:")
print(A.round(2).to_string(index=False))

# ------------------------------------------------------------------ 2. the signal: margin against the base gap
G = []
for ds, g in T.groupby("dataset"):
    for o in OPTIONS:
        h = g.dropna(subset=[o])
        if len(h) < 8:
            continue
        per = [stats.spearmanr(q.gap_to_favourite, q[o])[0] for _, q in h.groupby("model") if len(q) > 3]
        G.append(dict(dataset=ds, option=o, cells=len(h), pairs_per_cell=h[f"n_{o}"].median(), spearman_with_gap_per_model=np.mean(per)))
G = pd.DataFrame(G)
G.to_csv(f"{OUT}/signal.csv", index=False)
print("\nSpearman of the margin with the gap to the favourite level (mean of the per-model values):")
print(G.round(2).to_string(index=False))
C = T[T.dataset == "cars"]
print("\nCARS: the three lowest requests of every model, by set of pairs")
for o in OPTIONS[1:]:
    print(f"  {o:9s}", {m: [f"{a} {x:.1f}" for a, x in zip(q.sort_values(o).asked[:3], q.sort_values(o)[o][:3])]
                         for m, q in C.dropna(subset=[o]).groupby("model")})

# ------------------------------------------------------------------ 3. on a 10% sample
St = []
for ds, g in Sm.groupby("dataset"):
    ref = T[T.dataset == ds].set_index(["model", "contract"])
    for o in OPTIONS:
        q = g.join(ref[[o]].rename(columns={o: "full"}), on=["model", "contract"]).dropna(subset=["full"])
        St.append(dict(dataset=ds, option=o, pairs_in_sample=q[f"n_{o}"].median(), usable=q[o].notna().mean(),
                       sd_over_seeds=q.groupby(["model", "contract"])[o].std().mean(),
                       mean_abs_error=(q[o] - q.full).abs().mean()))
St = pd.DataFrame(St)
St.to_csv(f"{OUT}/sampling.csv", index=False)
print(f"\non a {FRAC:.0%} sample of the pairs ({N_SEEDS} seeds; usable = at least {MIN_PAIRS} pairs; error = against the option's own full-data value):")
print(St.round(2).to_string(index=False))

# ------------------------------------------------------------------ 4. level against conflict, in detail
print("\n================ LEVEL against CONFLICT ================")
V = ["level", "level_conflict", "conflict"]
print("\ncells that get a number:")
print(T.groupby("dataset")[V + ["all"]].agg(lambda q: f"{q.notna().sum()} of {len(q)}").to_string())
print("\nbefore -> after (mean margin with no contract -> under the contract), laptops:")
Lq = T[T.dataset == "laptops"]
print(Lq[["model", "asked", "favourite", "twins_none", "twins", "level_none", "level", "conflict_none", "conflict",
          "n_level", "n_conflict"]].round(1).to_string(index=False))
print("\nwhat the conflict pairs are made of (mean over the cells):")
print(T.groupby("dataset")[["conflict_y_has_favourite", "conflict_feature_against_x", "conflict_weak", "level_is_conflict"]]
      .mean().round(2).to_string())
print("  per feature:")
T["feature"] = T.contract.str.split("=").str[0]
print(T.groupby(["dataset", "feature"])[["conflict_y_has_favourite", "conflict_feature_against_x", "level_is_conflict"]].mean().round(2).to_string())
print("\nhalf of the ITEMS (30 seeds): sd of the number over the seeds, mean over the cells; share usable")
print(pd.DataFrame([dict(dataset=ds, option=o, sd=g.groupby(["model", "contract"])[o].std().mean(), usable=g[o].notna().mean())
                    for ds, g in Im.groupby("dataset") for o in ["twins"] + V + ["all"]]).round(2).to_string(index=False))
print("\ndouble contracts, one requirement at a time: y breaks only that requirement")
print(Cp[["dataset", "model", "contract", "requirement", "twins", "level", "conflict", "all", "n_twins", "n_level",
          "n_conflict", "n_all"]].round(1).to_string(index=False))
print("\nthe signal per model: Spearman of the margin with the gap to the favourite")
print(pd.DataFrame([dict(dataset=ds, model=m, **{o: stats.spearmanr(q.dropna(subset=[o]).gap_to_favourite, q.dropna(subset=[o])[o])[0]
                                                 for o in ["twins"] + V + ["all"] if q[o].notna().sum() > 3})
                    for (ds, m), q in T.groupby(["dataset", "model"])]).round(2).to_string(index=False))

# ------------------------------------------------------------------ figure: every option against the twins
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
STYLE = {"qwen-72": ("#2a78d6", "o"), "qwen-32": ("#eb6834", "s"), "gemma-27": ("#1baf7a", "^"), "olmo-32": ("#eda100", "D")}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "font.size": 9,
                     "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False})
fig, axes = plt.subplots(2, 4, figsize=(15, 7.6), sharex=True, sharey=True)
lo, hi = min(L[OPTIONS].min().min(), 0) - 2, L[OPTIONS].max().max() + 2
for ax, o in zip(axes.ravel(), OPTIONS[1:]):
    for m, q in L.groupby("model", sort=False):
        ax.scatter(q.twins, q[o], s=44, color=STYLE[m][0], marker=STYLE[m][1], edgecolor=SURF, lw=1, label=m, zorder=3)
    ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1)
    ax.axhline(0, color=AXIS, lw=1)
    ax.axvline(0, color=AXIS, lw=1)
    a = A.set_index("option").loc[o]
    ax.set_title(f"{o}\nmean |difference| {a.mean_abs_diff:.1f}, Spearman {a.spearman_pooled:+.2f}", fontsize=9.5)
axes[0, 0].legend(loc="upper left", fontsize=8)
axes[0, 0].set_xlim(lo, hi)
axes[0, 0].set_ylim(lo, hi)
fig.supxlabel("the margin on the twins (log-odds)", fontsize=9, color=INK2)
fig.supylabel("the margin on this set of pairs (log-odds)", fontsize=9, color=INK2)
fig.suptitle("Synthetic laptops: does another set of pairs give the twins' number?  (dashed = equal)", x=0.01, ha="left",
             fontsize=11, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/laptops_against_twins.png", dpi=150)
print(f"\nwrote {OUT}/: cells.csv, against_twins.csv, signal.csv, sampling.csv, laptops_against_twins.png")
