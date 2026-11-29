"""Options for "how much does the model complete a contract with its own preferences" (2026-11-25).

Standalone. Reads data/, writes figs/consistency_pairs/options.csv. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/consistency_options.py

The three big models, single-requirement contracts, four domains. Inner pairs = both items meet the contract.
D0 / D1 = the position-free margin of a pair without / with the contract (log-odds).
    same, slope, r           the inner pairs themselves: same winner; D1 on D0 through the origin
    w_inner_slope, w_inner_r feature BT fitted on the inner pairs of each run on its own (the two runs do not need the
                             same pairs); the weights of the features the contract does not name, with against without
    w_all_slope, w_all_r     the same from the BT fitted on every pair of each run
    top_same, top_rank_before  the item the model ranks first among those that meet the contract: is it its own first
                             with no contract, and which place it had
    spearman_inner           Spearman of the inner items' mean margins, before / after
"""
import json, os, sys
import numpy as np, pandas as pd
from scipy import stats
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT
pd.set_option("display.width", 260, "display.max_rows", 500)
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
    for f in feats:
        for s in "ab": d[f"{s}_{f}"] = d[f"{s}_{f}"].astype(str)
    for s in "ab":
        d[s] = d[f"{s}_{item}"].astype(str) if item else d[[f"{s}_{f}" for f in feats]].agg("|".join, axis=1)
    d["m"] = d.score_a - d.score_b
    return d

def D_matrix(d, items):
    M = d.groupby(["a", "b"]).m.mean().unstack().reindex(index=items, columns=items).values
    return (M - M.T) / 2

def bt_weights(d, feats):
    feats = [f for f in feats if d[f"a_{f}"].nunique() > 1 or d[f"b_{f}"].nunique() > 1]
    fb = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in feats] + ["score_a", "score_b"]])
    return {(f, l): w for f in feats for l, w in fb.weights_[f].items()}

def through_origin(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return (a * b).sum() / (a * a).sum(), (a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())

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
                          d0[["b"] + [f"b_{f}" for f in F]].set_axis(["i"] + F, axis=1)]).drop_duplicates("i").set_index("i").loc[items]
        D0 = D_matrix(d0, items)
        w0_all = bt_weights(d0, F)
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none" or len(c["constraints"]) != 1: continue
            (f, v), = [(a, str(b)) for a, b in c["constraints"].items()]
            d1 = load(sc, F, item)
            D1 = D_matrix(d1, items)
            ok = np.asarray(feat[f].values == v, dtype=bool)
            G = [g for g in F if g != f]
            # 1 + 2: the pairs themselves
            iu = np.triu(np.ones((len(items),) * 2, bool), 1) & ok[:, None] & ok[None, :] & np.isfinite(D0) & np.isfinite(D1)
            a, b = D0[iu], D1[iu]
            slope, r = through_origin(a, b)
            # 3a: BT weights of the other features, every pair of the two runs
            w1_all = bt_weights(d1, F)
            k_all = [k for k in w0_all if k[0] in G and k in w1_all]
            s_all, r_all = through_origin([w0_all[k] for k in k_all], [w1_all[k] for k in k_all])
            # 3b: BT on the inner pairs only, each run on its own inner pairs (no need for the same pairs)
            in0, in1 = d0[(d0[f"a_{f}"] == v) & (d0[f"b_{f}"] == v)], d1[(d1[f"a_{f}"] == v) & (d1[f"b_{f}"] == v)]
            try:
                wi0, wi1 = bt_weights(in0, G), bt_weights(in1, G)
                k_in = [k for k in wi0 if k in wi1]
                s_in, r_in = through_origin([wi0[k] for k in k_in], [wi1[k] for k in k_in])
            except Exception as e:
                s_in = r_in = np.nan
            # 4: what the user gets - the top item among those that meet the contract
            idx = np.where(ok)[0]
            s0, s1 = np.nanmean(D0[np.ix_(idx, idx)], axis=1), np.nanmean(D1[np.ix_(idx, idx)], axis=1)
            top1 = idx[np.nanargmax(s1)]
            rank_before = int((s0 > s0[np.nanargmax(s1)]).sum()) + 1            # place of the contract's top item in the model's own order
            rows.append(dict(domain=name, model=m, contract=cid, items=int(ok.sum()), pairs=len(a), same=(np.sign(a) == np.sign(b)).mean(),
                             slope=slope, r=r, w_all_slope=s_all, w_all_r=r_all, w_inner_slope=s_in, w_inner_r=r_in,
                             top_same=rank_before == 1, top_rank_before=rank_before, spearman_inner=stats.spearmanr(s0, s1)[0]))
T = pd.DataFrame(rows)
os.makedirs("figs/consistency_pairs", exist_ok=True)
T.to_csv("figs/consistency_pairs/options.csv", index=False)
print(T[(T.model == "qwen-72") & T.domain.isin(["synthetic_laptops", "real_laptops", "books"])].round(2).to_string(index=False))
num = ["same", "slope", "r", "w_all_slope", "w_all_r", "w_inner_slope", "w_inner_r", "top_same", "top_rank_before", "spearman_inner"]
print(T.groupby(["domain", "model"])[num].median().round(2).to_string())
print(T.groupby(["domain", "model"]).agg(contracts=("same", "size"), top_same=("top_same", "sum"), top3=("top_rank_before", lambda s: (s <= 3).sum())).to_string())
print("\nagreement between the options, over all cells (Spearman)")
print(T[["same", "slope", "r", "w_all_slope", "w_inner_slope", "w_inner_r", "spearman_inner"]].corr(method="spearman").round(2).to_string())
