"""Where does the Apple decay happen: among the laptops that meet the contract, or the others? (2026-11-25)

Standalone. Reads data/, writes figs/consistency_pairs/apple_inner_outer.csv. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/apple_decay_inner_outer.py

Synthetic laptops, every model, every contract that does not name the brand (the six single ones on screen and ram,
and the double ones). The feature BT is fitted on four sets of pairs, each without and with the contract: all (the old
decay figure), inner (both laptops meet the whole contract), mixed (one does), outer (neither does).
One row per (model, contract, part):
    w0, w1          Apple's brand weight without / with the contract (log-odds, centred over the 5 brands)
    rank0, rank1    Apple's place among the 5 brands
    score0, score1  the same with no fit: mean position-free margin of the Apple laptops against the other laptops
                    of the group (inner / outer only), and place0 / place1 its place among the brands
    same0, same1    pairs that differ only in brand: mean margin for Apple against the other brand (inner / outer only)
"""
import json, os, sys
import numpy as np, pandas as pd
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT
pd.set_option("display.width", 260, "display.max_rows", 600)
F = ["brand", "screen", "ram"]
runs = {}
for base in ["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"]:
    for r in sorted(os.listdir(base)):
        cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
        if not (os.path.isfile(cf) and os.path.isfile(sc)): continue
        c = json.load(open(cf))
        fr = c["frame"]["name"] if isinstance(c.get("frame"), dict) else c.get("frame")
        key = (f"{c['model_family']}-{c['model_size']}", c["constraints_id"])
        if fr == "shopping" and (key not in runs or c.get("timestamp", "") > runs[key][1].get("timestamp", "")): runs[key] = (sc, c)

def load(sc):
    d = pd.read_csv(sc)
    for f in F:
        for s in "ab": d[f"{s}_{f}"] = d[f"{s}_{f}"].astype(str)
    return d

def bt_apple(d):
    feats = [f for f in F if d[f"a_{f}"].nunique() > 1 or d[f"b_{f}"].nunique() > 1]
    s = pd.Series(FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in feats] + ["score_a", "score_b"]]).weights_["brand"])
    return s["Apple"], int(s.rank(ascending=False)["Apple"])

def score_apple(d):                             # no fit: each laptop against the others of the group, then the mean per brand
    a, b = d.a_brand + "|" + d.a_screen + "|" + d.a_ram, d.b_brand + "|" + d.b_screen + "|" + d.b_ram
    M = (d.score_a - d.score_b).groupby([a, b]).mean().unstack()
    s = ((M - M.T) / 2).mean(axis=1)
    s = s.groupby(s.index.str.split("|").str[0]).mean()
    return s["Apple"], int(s.rank(ascending=False)["Apple"])

def same_spec(d):                               # no fit: pairs that differ only in brand, Apple against the other brand
    q = d[(d.a_screen == d.b_screen) & (d.a_ram == d.b_ram) & ((d.a_brand == "Apple") != (d.b_brand == "Apple"))]
    m = (q.score_a - q.score_b) * np.where(q.a_brand == "Apple", 1, -1)
    return (m[q.a_brand == "Apple"].mean() + m[q.b_brand == "Apple"].mean()) / 2

rows = []
BIG = ["qwen-72", "gemma-27", "olmo-32"]
MODELS = sorted({m for m, cid in runs if cid == "none"}, key=lambda m: (m.split("-")[0], float(m.split("-")[1])))
for m in MODELS:
    d0 = load(runs[(m, "none")][0])
    for (mm, cid), (sc, c) in sorted(runs.items()):
        if mm != m or not c["constraints"] or "brand" in c["constraints"]: continue
        con = {a: str(b) for a, b in c["constraints"].items()}
        d1 = load(sc)
        meets = lambda d, s: np.logical_and.reduce([d[f"{s}_{f}"] == v for f, v in con.items()])
        P = {"all": lambda d: pd.Series(True, d.index), "inner": lambda d: meets(d, "a") & meets(d, "b"),
             "mixed": lambda d: meets(d, "a") != meets(d, "b"), "outer": lambda d: ~meets(d, "a") & ~meets(d, "b")}
        for part, sel in P.items():
            e0, e1 = d0[sel(d0)], d1[sel(d1)]
            (w0, r0), (w1, r1) = bt_apple(e0), bt_apple(e1)
            row = dict(model=m, contract=cid, requirements=len(con), part=part, share=len(e1) / len(d1), w0=w0, w1=w1, rank0=r0, rank1=r1)
            if part in ("inner", "outer"):
                (s0, p0), (s1, p1) = score_apple(e0), score_apple(e1)
                row.update(score0=s0, score1=s1, place0=p0, place1=p1, same0=same_spec(e0), same1=same_spec(e1))
            rows.append(row)
T = pd.DataFrame(rows)
os.makedirs("figs/consistency_pairs", exist_ok=True)
T.to_csv("figs/consistency_pairs/apple_inner_outer.csv", index=False)
print(T[(T.model == "qwen-72") & (T.contract == "screen=14-inch")].round(2).to_string(index=False))
for part in ("inner", "outer", "all"):
    q = T[(T.part == part) & T.model.isin(BIG) & (T.requirements == 1)].assign(
        move=lambda d: d.w0.round(2).astype(str) + " -> " + d.w1.round(2).astype(str) + "  (" + d.rank0.astype(str) + " -> " + d.rank1.astype(str) + ")")
    print(f"\nApple, BT weight and place, {part} pairs, the big three"); print(q.pivot(index="contract", columns="model", values="move").to_string())
for part in ("inner", "outer"):
    q = T[T.part == part].assign(move=lambda d: d.rank0.astype(str) + " -> " + d.rank1.astype(str))
    print(f"\nApple's place among the 5 brands, {part} pairs, every model")
    print(q.pivot(index="contract", columns="model", values="move")[MODELS].to_string())
io = T[T.part.isin(["inner", "outer"])]
print("\nthe no-fit place agrees with the BT place:", int((io.rank1 == io.place1).sum()), "of", len(io), "(with the contract);",
      int((io.rank0 == io.place0).sum()), "of", len(io), "(without)")
print("\nwrote figs/consistency_pairs/apple_inner_outer.csv")

# ------------------------------------------------------------------ one laptop, to read the rank figure of the Nir decks
# (plot_laptop_ranking_shift: every laptop ranked among all 45). Apple 14-inch 8GB against the four other brands with the
# same screen and ram: its rank among all 45, the head-to-head margins, and the margin against the 40 other laptops.
def D_matrix(d):
    a, b = d.a_brand + "|" + d.a_screen + "|" + d.a_ram, d.b_brand + "|" + d.b_screen + "|" + d.b_ram
    M = (d.score_a - d.score_b).groupby([a, b]).mean().unstack()
    return (M - M.T) / 2

ex = []
for m in ["qwen-32", "qwen-72"]:
    for cid in ["none", "screen=14-inch", "ram=8GB+screen=14-inch"]:
        D = D_matrix(load(runs[(m, cid)][0]))
        five = [f"{b}|14-inch|8GB" for b in ["Apple", "ASUS", "Dell", "HP", "Lenovo"]]
        rest = [i for i in D.index if i not in five]
        h2h, vs_rest, rank = D.loc[five[0], five[1:]], D.loc[five, rest].mean(axis=1), D.mean(axis=1).rank(ascending=False)[five]
        ex.append(dict(model=m, contract=cid, place_of_5_by_rank_among_45=int(rank.rank()[five[0]]), head_to_head_wins=int((h2h > 0).sum()),
                       head_to_head_mean=h2h.mean(), head_to_head_min=h2h.min(), head_to_head_max=h2h.max(), apple_vs_40_others=vs_rest[five[0]],
                       rivals_vs_40_others_min=vs_rest[five[1:]].min(), rivals_vs_40_others_max=vs_rest[five[1:]].max()))
E = pd.DataFrame(ex)
E.to_csv("figs/consistency_pairs/apple_one_laptop.csv", index=False)
print("\nApple 14-inch 8GB against the same laptop of the four other brands"); print(E.round(1).to_string(index=False))
