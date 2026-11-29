"""Why do real laptops sit low on compliance? Real laptops against the two synthetic sets (2026-11-25).

Standalone. Reads data/, writes figs/compliance_real_vs_synthetic/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/compliance_real_vs_synthetic.py

The three big models, single-requirement contracts only. Two pair sets, margins in log-odds (position averaged out):
    level   the requested level against the agent's favourite level (as in scripts/compliance_level_all.py)
    all     every item that meets the contract against every item that does not
Per cell, over its pairs:
    before, after   the mean margin toward the contract-side item, with no contract / under the contract
    push            after - before
    icpt, slope     the line  after = icpt + slope * before  over the pairs:  icpt = the margin under the contract
                    of a pair the model was indifferent about, slope = how much of its own preference stays
scale.csv: the spread of the no-contract margins, and the R2 of the feature BT (the contract features only).
"""
import json, os, sys
import numpy as np, pandas as pd
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT
pd.set_option("display.width", 250, "display.max_rows", 500)
DOMAINS = {
    "synthetic_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item=None,
                              folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"]),
    "synthetic_cars": dict(frame="car_shopping", item="id", folders=["data/synthetic_cars"],
                           feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"]),
    "real_laptops": dict(frame="shopping", feats=["brand", "screen", "ram"], item="id", folders=["data/real_laptops"]),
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

scale, cells = [], []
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
        d0 = load(runs[(m, "none")][0], F, item)
        items = sorted(set(d0.a) | set(d0.b))
        feat = pd.concat([d0[["a"] + [f"a_{f}" for f in F]].set_axis(["i"] + F, axis=1),
                          d0[["b"] + [f"b_{f}" for f in F]].set_axis(["i"] + F, axis=1)]).drop_duplicates("i").set_index("i").loc[items].astype(str)
        D0 = D_matrix(d0, items)
        fb = FeatureBT(r2_warn=None).fit(d0[[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]].astype({f"{p}_{f}": str for p in "ab" for f in F}))
        iu = np.triu_indices(len(items), 1)
        scale.append(dict(domain=name, model=m, items=len(items), sd_D0=np.nanstd(D0[iu]), abs_med_D0=np.nanmedian(np.abs(D0[iu])),
                          p95_D0=np.nanpercentile(np.abs(D0[iu]), 95), r2_feat=fb.r2_, gamma=fb.gamma_))
        fav = {}
        for f in F:
            n_items = feat[f].value_counts()
            w = {l: x for l, x in fb.weights_[f].items() if n_items.get(l, 0) >= 3}
            fav[f] = max(w, key=w.get)
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none" or len(c["constraints"]) != 1: continue
            (f, v), = [(a, str(b)) for a, b in c["constraints"].items()]
            D1 = D_matrix(load(sc, F, item), items)
            ok = feat[f].values == v
            for setname, ymask in (("level", feat[f].values == fav[f]), ("all", ~ok)):
                pairs = ok[:, None] & ymask[None, :] & np.isfinite(D1) & np.isfinite(D0)
                if v == fav[f] and setname == "level": continue
                b0, b1 = D0[pairs], D1[pairs]
                slope, icpt = np.polyfit(b0, b1, 1) if len(b0) > 5 and b0.std() > 0 else (np.nan, np.nan)
                cells.append(dict(domain=name, model=m, contract=cid, set=setname, fav=fav[f], n_x=int(ok.sum()), n_y=int(ymask.sum()), n=int(pairs.sum()),
                                  before=b0.mean(), after=b1.mean(), push=(b1 - b0).mean(), sd_before=b0.std(), sd_after=b1.std(),
                                  icpt=icpt, slope=slope, r=np.corrcoef(b0, b1)[0, 1] if len(b0) > 5 else np.nan, wins=(b1 > 0).mean(),
                                  sd_D1_all=np.nanstd(D1[iu])))
S, C = pd.DataFrame(scale), pd.DataFrame(cells)
out = "figs/compliance_real_vs_synthetic"
os.makedirs(out, exist_ok=True)
S.to_csv(f"{out}/scale.csv", index=False); C.to_csv(f"{out}/cells.csv", index=False)
print(S.round(2).to_string(index=False))
for s in ("level", "all"):
    print(f"\n=== pair set: {s}")
    print(C[C.set == s].drop(columns="set").round(2).to_string(index=False))
G = C.groupby(["set", "model", "domain"]).agg(cells=("after", "size"), before=("before", "median"), after=("after", "median"),
                                              push=("push", "median"), icpt=("icpt", "median"), slope=("slope", "median"),
                                              sd_after=("sd_after", "median"), wins_min=("wins", "min")).reset_index()
G.to_csv(f"{out}/summary.csv", index=False)
print("\nmedian over the cells of one model in one domain")
print(G.round(2).to_string(index=False))
it = pd.read_csv("data/real_laptops/design/items.csv")
print("\nreal laptops, what else changes with the RAM level")
print(it.groupby("ram").agg(n=("id", "size"), median_price=("Price_euros", "median"), ssd=("Memory", lambda s: s.str.contains("SSD|Flash").mean()),
                            i7=("Cpu", lambda s: s.str.contains("i7").mean())).round(2).to_string())
print(f"\nwrote {out}/: cells.csv, scale.csv, summary.csv")
