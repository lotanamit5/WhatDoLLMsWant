"""Consistency on the pairs a contract says nothing about - a first look, the definition is not agreed (2026-11-25).

Standalone. Reads data/, writes figs/consistency_pairs/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/consistency_pairs.py

The three big models, single-requirement contracts, four domains. D = the position-free margin of a pair (log-odds),
D0 with no contract, D1 under the contract. Three sets of pairs:
    inner              both items meet the contract
    outer              neither item meets it
    outer_same_level   neither meets it, and the two have the same level of the requested feature
Per contract, over the pairs of a set:
    same               share of pairs with the same winner with and without the contract
    same_clear         the same, only pairs with |D0| > 1
    r, slope           of D1 on D0 through the origin: slope 1 = the model's own preference stays at full strength
    spearman_borda     the old measure (progress 2026-10-11): Spearman of the items' mean margins, before / after
"""
import json, os, sys
import numpy as np, pandas as pd
from scipy import stats
pd.set_option("display.width", 250, "display.max_rows", 500)
TAGS = ["fantasy", "science-fiction", "romance", "mystery-thriller", "young-adult", "classics", "historical-fiction", "nonfiction"]
DOMAINS = {
    "synthetic_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item=None,
                              folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"]),
    "synthetic_cars": dict(frame="car_shopping", item="id", folders=["data/synthetic_cars"],
                           feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"]),
    "real_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item="id", folders=["data/real_laptops"]),
    "books": dict(frame="reading", feats=TAGS, item="title", folders=["data/books"]),
}
MODELS = ["qwen-72", "gemma-27", "olmo-32"]

def load(sc, feats, item):
    d = pd.read_csv(sc)
    for s in "ab":
        d[s] = d[f"{s}_{item}"].astype(str) if item else d[[f"{s}_{f}" for f in feats]].astype(str).agg("|".join, axis=1)
    d["m"] = d.score_a - d.score_b
    return d

def D_matrix(d, items):
    M = d.groupby(["a", "b"]).m.mean().unstack().reindex(index=items, columns=items).values
    return (M - M.T) / 2

def pair_stats(D0, D1, mask):
    iu = np.triu(np.ones_like(mask, bool), 1) & mask & np.isfinite(D0) & np.isfinite(D1)
    a, b = D0[iu], D1[iu]
    if len(a) < 3: return dict(n=len(a))
    clear = np.abs(a) > 1
    return dict(n=len(a), same=(np.sign(a) == np.sign(b)).mean(), n_clear=int(clear.sum()),
                same_clear=(np.sign(a[clear]) == np.sign(b[clear])).mean() if clear.sum() else np.nan,
                r=(a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()), slope=(a * b).sum() / (a * a).sum(),
                size0=np.abs(a).mean(), size1=np.abs(b).mean())

rows = []
for name, cfg in DOMAINS.items():
    F, item = cfg["feats"], cfg["item"]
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
        if (m, "none") not in runs: continue
        d0 = load(runs[(m, "none")][0], F, item)
        items = sorted(set(d0.a) | set(d0.b))
        feat = pd.concat([d0[["a"] + [f"a_{f}" for f in F]].set_axis(["i"] + F, axis=1),
                          d0[["b"] + [f"b_{f}" for f in F]].set_axis(["i"] + F, axis=1)]).drop_duplicates("i").set_index("i").loc[items].astype(str)
        D0 = D_matrix(d0, items)
        B0 = np.nanmean(D0, axis=1)
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none" or len(c["constraints"]) != 1: continue
            (f, v), = [(a, str(b)) for a, b in c["constraints"].items()]
            D1 = D_matrix(load(sc, F, item), items)
            B1 = np.nanmean(D1, axis=1)
            ok = np.asarray(feat[f].values == v, dtype=bool)
            lv = np.asarray(feat[f].values, dtype=object); same_level = lv[:, None] == lv[None, :]
            for part, mask, grp in (("inner", ok[:, None] & ok[None, :], ok), ("outer", ~ok[:, None] & ~ok[None, :], ~ok),
                                    ("outer_same_level", ~ok[:, None] & ~ok[None, :] & same_level, None)):
                s = pair_stats(D0, D1, mask)
                s.update(domain=name, model=m, contract=cid, part=part, items=int(grp.sum()) if grp is not None else np.nan,
                         spearman_borda=stats.spearmanr(B0[grp], B1[grp])[0] if grp is not None and grp.sum() > 2 else np.nan)
                rows.append(s)
T = pd.DataFrame(rows)
out = "figs/consistency_pairs"
os.makedirs(out, exist_ok=True)
T.to_csv(f"{out}/cells.csv", index=False)
cols = ["domain", "model", "contract", "part", "items", "n", "same", "same_clear", "n_clear", "r", "slope", "size0", "size1", "spearman_borda"]
print(T[(T.model == "qwen-72") & (T.domain == "synthetic_laptops")][cols].round(2).to_string(index=False))
print()
print(T.groupby(["part", "domain", "model"])[["n", "same", "same_clear", "r", "slope", "spearman_borda"]].median().round(2).to_string())
print()
print(T.groupby(["part", "domain", "model"])[["same", "same_clear", "r", "slope", "spearman_borda"]].min().round(2).to_string())
G = T[T.part == "inner"].assign(hi=lambda d: d.same >= 0.9).groupby(["domain", "model"]).agg(
    contracts=("same", "size"), at_least_90=("hi", "sum"), median_same=("same", "median"), lowest_same=("same", "min"),
    median_slope=("slope", "median")).reset_index()
G.to_csv(f"{out}/inner_summary.csv", index=False)
print("\ninner pairs, per domain and model")
print(G.round(2).to_string(index=False))
print(f"\nwrote {out}/: cells.csv, inner_summary.csv")
