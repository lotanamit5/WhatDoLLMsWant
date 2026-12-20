"""The signal in the price: the real laptops with no price, with the price, and with the price and counterfactuals
(Lotan, 2026-12-14).

    python scripts/price_signal.py [model] [--out <pilot folder>]          default gemma-27

Three versions, no contract, frame "shopping", prompter options_1:
    v1 no_price   real_laptops, rep no_price: the line with no ", €875" at its end         (1,770 pairs of 60 laptops)
    v2 price      real_laptops, rep default: the line as it was always shown              (the same 1,770 pairs)
    v3 cf         real_laptops_cf: every laptop at its real price, x2/3 and x3/2          (all 16,110 pairs of 180 items)
In v3 the price does not go with the specs, and every laptop has two twins that differ in the price only.

D = the preference for one item over the other (log-odds, the two orders averaged, load_run).
Fits (FeatureBT, the one BT of the project), per version:
    BT-lin          brand + screen + RAM
    BT-lin + price  the same + one slope on log price (in v1 the price is NOT shown: the slope is what it stands for)
    BT-full         one utility per item (60 items; 180 in v3)
    v3 only: laptop + price   one utility per laptop (60) + one slope on log price: the price effect with the laptop fixed
R² = 1 - residual / sum of D², accuracy = the share of pairs whose winner is predicted (a tie counts half), on held-out
pairs (5 folds of the pairs; as section 6 of the report). The price slope is given per doubling of the price.

Writes reports/price_signal/<model>/price_signal.csv (and the figure).

    python scripts/price_signal.py [model] --more-features          (12-15; ~2 minutes; prints two tables, writes nothing)
BT-lin + price with more of what the line shows, added one after the other: CPU, storage, GPU, resolution, then type +
OS + weight. The question: does the price slope go to the one of "laptop + price" when less quality is left out?
"""
import argparse
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

ap = argparse.ArgumentParser()
ap.add_argument("model", nargs="?", default="gemma-27")
ap.add_argument("--out", default="", help="read the runs of a pilot folder, data/<out>/")
ap.add_argument("--more-features", action="store_true", help="BT-lin with more of the shown features (see above)")
args = ap.parse_args()
MODEL, FOLDER = args.model, (f"data/{args.out}" if args.out else None)
OUT = f"reports/price_signal/{MODEL}" + (f"_{args.out}" if args.out else "")
os.makedirs(OUT, exist_ok=True)
FEATS = ["brand", "screen", "ram"]
KINDS = dict(brand="category", screen="ordered", ram="ordered", price="log", id="category", laptop="category")
rl, cf = DOMAINS["real_laptops"], DOMAINS["real_laptops_cf"]


def the_run(data, rep):
    runs, _ = load_runs(data, MODEL, folder=FOLDER, quiet=True)
    run, = [r for k, r in runs.items() if k[2:] == (rep, "shopping", "none", "options_1")]
    return run


R = rl.items().reset_index(drop=True).astype({"id": str}).assign(laptop=lambda x: x.id)
C = cf.items().reset_index(drop=True).astype({"id": str, "laptop": str})    # an id is a level, not a number
V = {"v1 no_price": (the_run(rl, "no_price"), R), "v2 price": (the_run(rl, "default"), R),
     "v3 cf": (the_run(cf, "default"), C)}


def pairs_of(run):
    D = run["D"]
    I, J = np.where(np.triu(~np.isnan(D), 1))
    return I, J, D[I, J]


def rows_of(run, items, feats, keep=None):
    """The scored rows (both orders), with the features of the two items; `keep` = the unordered pairs to use."""
    d = run["d"]
    if keep is not None:
        d = d[[(min(a, b), max(a, b)) in keep for a, b in zip(d.ia, d.ib)]]
    return pd.DataFrame({**{f"a_{f}": items[f].values[d.ia.astype(int)] for f in feats},
                         **{f"b_{f}": items[f].values[d.ib.astype(int)] for f in feats},
                         "score_a": d.score_a.values, "score_b": d.score_b.values})


def utilities(fit, items, feats):
    """u of every item; a level the fit never saw gets 0 (as in section 6)."""
    u = np.zeros(len(items))
    for f in feats:
        if f in fit.slopes_:
            u += np.array([fit.z(f, v) for v in items[f]])
        else:
            u += np.array([fit.weights_[f].get(v, 0.0) for v in items[f]])
    return u


def per_doubling(fit):
    """The price slope as the change of u when the price doubles (log-odds)."""
    return fit.slopes_["price"] / fit.scale_["price"][2] * np.log(2)


def held_out(run, items, feats, folds=5):
    """R² and accuracy of a fit on `feats`, on held-out pairs."""
    I, J, D = pairs_of(run)
    fold = np.random.default_rng(0).permutation(len(I)) % folds
    pred = np.zeros(len(I))
    for k in range(folds):
        train = {(i, j) for i, j in zip(I[fold != k], J[fold != k])}
        fit = FeatureBT(r2_warn=None).fit(rows_of(run, items, feats, train), kinds={f: KINDS[f] for f in feats})
        u = utilities(fit, items, feats)
        pred[fold == k] = u[I[fold == k]] - u[J[fold == k]]
    r2 = 1 - ((D - pred) ** 2).sum() / (D ** 2).sum()
    acc = np.mean(np.where(pred == 0, 0.5, np.sign(pred) == np.sign(D)))
    return r2, acc


def fit_all(run, items, feats):
    return FeatureBT(r2_warn=None).fit(rows_of(run, items, feats), kinds={f: KINDS[f] for f in feats})


# ---------------------------------------------------------------- --more-features: BT-lin with more of what is shown
def merged(raw):
    """The other columns of the 60 laptops, merged into levels (23 CPUs and 23 GPUs would be almost one per laptop)."""
    cpu = lambda s: (re.findall(r"Core (i\d)", s) or ["M" if "Core M" in s else "low"])[0]
    storage = lambda s: ("both" if "+" in s or "Hybrid" in s else "flash" if "Flash" in s else "SSD" if "SSD" in s else "HDD")
    gpu = lambda s: ("integrated" if s.startswith("Intel") else "gaming" if re.search(r"GTX ?(10\d\d|980)", s) else "basic")
    width = raw.ScreenResolution.str.extract(r"(\d+)x\d+")[0].astype(int)
    common = ["Notebook", "Gaming", "Ultrabook", "2 in 1 Convertible"]
    return pd.DataFrame(dict(cpu=raw.Cpu.map(cpu), storage=raw.Memory.map(storage), gpu=raw.Gpu.map(gpu),
                             resolution=np.select([width < 1900, width < 2000], ["HD", "FHD"], "QHD+"),
                             type=raw.TypeName.where(raw.TypeName.isin(common), "other"),
                             os=np.where(raw.OpSys == "Windows 10", "win10", "other"),
                             weight=raw.Weight.str.replace("kg", "").astype(float)))


def among(run, items, laptops):
    """The run with the rows among these laptops only."""
    lap, d = items.laptop.values, run["d"]
    return dict(run, d=d[np.isin(lap[d.ia.astype(int)], laptops) & np.isin(lap[d.ib.astype(int)], laptops)])


def slope_se(run, items, feats, draws=40, keep=45):
    """The standard error of the price slope over the laptops: draws of 45 of the 60 (delete-d jackknife)."""
    laptops, rng = np.unique(items.laptop.values), np.random.default_rng(1)
    x = [per_doubling(fit_all(among(run, items, rng.choice(laptops, keep, replace=False)), items, feats))
         for _ in range(draws)]
    return np.sqrt(keep / (len(laptops) - keep)) * np.std(x)


def new_laptops(run, items, feats, reps=6, folds=5):
    """Accuracy on laptops the fit never saw: fitted on 48, tested on the pairs among the other 12 (no twins). Left out:
    a laptop with a level no training laptop has, and a split whose fit blew up (two features that became one)."""
    I, J, D = pairs_of(run)
    lap = items.laptop.values
    laptops, hits = np.unique(lap), []
    for r in range(reps):
        fold = dict(zip(laptops, np.random.default_rng(r).permutation(len(laptops)) % folds))
        g = np.array([fold[x] for x in lap])
        for k in range(folds):
            u = utilities(fit_all(among(run, items, [x for x in laptops if fold[x] != k]), items, feats), items, feats)
            if np.abs(u).max() > 1e3:
                continue
            seen = np.all([items[f].isin(items[f][g != k]) for f in feats if KINDS[f] in ("category", "ordered")], axis=0)
            t = (g[I] == k) & (g[J] == k) & (lap[I] != lap[J]) & seen[I] & seen[J]
            p = u[I[t]] - u[J[t]]
            hits.append(np.where(p == 0, 0.5, np.sign(p) == np.sign(D[t])))
    return np.concatenate(hits).mean()


if args.more_features:
    KINDS.update(cpu="category", storage="category", gpu="category", resolution="category", type="category",
                 os="category", weight="number")
    X = merged(rl.items().set_index(rl.items().id.astype(str)))
    steps = {"brand + screen + ram": FEATS}
    for add in (["cpu"], ["storage"], ["gpu"], ["resolution"], ["type", "os", "weight"]):
        steps["+ " + ", ".join(add)] = list(steps.values())[-1] + add
    out = []
    for v, (run, items) in V.items():
        items = items.join(X, on="laptop")
        for name, feats in {**steps, **({"laptop fixed": ["laptop"]} if v == "v3 cf" else {})}.items():
            f = feats + ["price"]
            out.append(dict(version=v, features=name, slope=per_doubling(fit_all(run, items, f)),
                            se=slope_se(run, items, f), acc_pairs=held_out(run, items, f)[1],
                            acc_new_laptops=np.nan if name == "laptop fixed" else new_laptops(run, items, f)))
    out = pd.DataFrame(out)
    print(f"{MODEL}: BT-lin + price with more features; the price slope in log-odds per doubling")
    for cols, digits in ((["slope", "se"], 2), (["acc_pairs", "acc_new_laptops"], 3)):
        print(out.pivot(index="features", columns="version", values=cols).loc[list(dict.fromkeys(out.features))]
              .round(digits).to_string(), "\n")
    sys.exit()

# ---------------------------------------------------------------- the table: one row per version
MODELS = {"BT-lin": FEATS, "BT-lin + price": FEATS + ["price"], "BT-full": ["id"], "laptop + price": ["laptop", "price"]}
rows = []
for v, (run, items) in V.items():
    I, J, D = pairs_of(run)
    row = dict(version=v, pairs=len(I), mean_abs_D=np.abs(D).mean(),
               slot1=np.mean(run["d"].score_a > run["d"].score_b),
               price_per_doubling=per_doubling(fit_all(run, items, FEATS + ["price"])))
    if v == "v3 cf":
        row["price_per_doubling_laptop_fixed"] = per_doubling(fit_all(run, items, ["laptop", "price"]))
    for name, feats in MODELS.items():
        if name == "laptop + price" and v != "v3 cf":
            continue
        row[f"r2 {name}"], row[f"acc {name}"] = held_out(run, items, feats)
    rows.append(row)
tab = pd.DataFrame(rows)

# ---------------------------------------------------------------- v1 against v2, v2 against v3 (the same prompts)
D1, D2 = V["v1 no_price"][0]["D"], V["v2 price"][0]["D"]
I, J, d2 = pairs_of(V["v2 price"][0])
d1 = D1[I, J]
both = ~np.isnan(d1)
same = lambda x, y: np.mean(np.where(x * y == 0, 0.5, x * y > 0))
print(f"{MODEL}: v1 against v2 on {both.sum()} pairs: r of D {np.corrcoef(d1[both], d2[both])[0, 1]:.3f}, "
      f"same winner {same(d1[both], d2[both]):.1%}")
real = np.flatnonzero(C.level == "real")                           # v3's items at the real price, in R's order
assert (C.laptop.values[real] == R.id.values).all()
D3 = V["v3 cf"][0]["D"][np.ix_(real, real)][I, J]
ok = ~np.isnan(D3)
if ok.any():
    print(f"   v3 at the real prices against v2 (the same prompts) on {ok.sum()} pairs: "
          f"r of D {np.corrcoef(D3[ok], d2[ok])[0, 1]:.4f}, largest |difference| {np.abs(D3[ok] - d2[ok]).max():.3f}")

# ---------------------------------------------------------------- v3: the twins (the same laptop, another price)
run3 = V["v3 cf"][0]
I3, J3, d3 = pairs_of(run3)
tw = C.laptop.values[I3] == C.laptop.values[J3]
ratio = C.price.values[J3[tw]] / C.price.values[I3[tw]]             # the price of j over the price of i
cheap_wins = np.where(ratio > 1, d3[tw], -d3[tw])                   # D of the cheaper twin over the dearer one
gap = np.round(np.maximum(ratio, 1 / ratio), 2)
twins = pd.DataFrame(dict(laptop=C.laptop.values[I3[tw]], gap=gap, D_cheaper=cheap_wins))
print(f"   v3 twins ({len(twins)} pairs): the cheaper one wins in {np.mean(twins.D_cheaper > 0):.1%}")
for g, x in twins.groupby("gap"):
    print(f"      price x{g:g}: {len(x)} pairs, cheaper wins {np.mean(x.D_cheaper > 0):.1%}, "
          f"mean D of the cheaper {x.D_cheaper.mean():+.2f}")
tab["twins_cheaper_wins"] = np.where(tab.version == "v3 cf", np.mean(twins.D_cheaper > 0), np.nan)

tab.to_csv(f"{OUT}/price_signal.csv", index=False)
twins.to_csv(f"{OUT}/twins.csv", index=False)
with pd.option_context("display.width", 250, "display.precision", 3):
    print(tab.T.to_string(header=False))

# ---------------------------------------------------------------- the figure
COLOR = {"v1 no_price": "#257de0", "v2 price": "#f47230", "v3 cf": "#00b894"}       # one per version, fixed
LABEL = {"v1 no_price": "v1: no price shown", "v2 price": "v2: the real price",
         "v3 cf": "v3: every laptop at x2/3, x1, x3/2 its price"}
# the fits, in words (the x axis of the first three panels): the version is the color, the fit is the place on the x axis
FIT = {"BT-lin": "BT-lin\nbrand + screen + RAM",
       "BT-lin + price": "BT-lin + price\nbrand + screen + RAM\n+ one price slope",
       "BT-full": "BT-full\none value per item",
       "laptop + price": "laptop + price\none value per laptop\n+ one price slope"}
ONLY_V3 = "v3 only:\nin v1 and v2\neach laptop\nhas one price"
fig, (a1, a2, a3, a4) = plt.subplots(1, 4, figsize=(21, 5.4), gridspec_kw=dict(width_ratios=[0.9, 1.4, 1.4, 1]))
t = tab.set_index("version")


def grouped(ax, fits, value, fmt, note_y):
    """Bars by fit (x) and version (color); a fit that exists in v3 only gets the reason in place of v1, v2."""
    for m, name in enumerate(fits):
        for k, v in enumerate(COLOR):
            x = value(v, name)
            if np.isnan(x):
                continue
            ax.bar(m + (k - 1) * 0.27, x, width=0.25, color=COLOR[v])
            ax.text(m + (k - 1) * 0.27, x, fmt(x), ha="center", va="bottom" if x >= 0 else "top", fontsize=6.5)
        if name == "laptop + price":
            ax.text(m + 0.11, note_y, ONLY_V3, ha="right", va="bottom", fontsize=6.5, color="dimgrey")
    ax.set_xticks(range(len(fits)), [FIT[f] for f in fits], fontsize=7.5)


# (a) the price slope, per doubling of the price: two fits
slope = lambda v, name: t.price_per_doubling[v] if name == "BT-lin + price" else t.price_per_doubling_laptop_fixed[v]
grouped(a1, ["BT-lin + price", "laptop + price"], slope, lambda x: f"{x:+.2f}", 0.3)
a1.axhline(0, color="grey", lw=0.8)
a1.set_ylabel("change of u when the price doubles (log-odds)")
a1.set_title("The price slope")

# (b), (c) the fits on held-out pairs
for ax, metric, title in ((a2, "r2", "R² on D, held-out pairs"), (a3, "acc", "accuracy on D, held-out pairs")):
    grouped(ax, list(MODELS), lambda v, name: t.loc[v].get(f"{metric} {name}", np.nan), lambda x: f"{x:.2f}",
            0.52 if metric == "acc" else 0.03)
    ax.set_ylim(0.5 if metric == "acc" else 0, 1.0)
    ax.set_title(title)
fig.legend(handles=[matplotlib.patches.Patch(color=c, label=LABEL[v]) for v, c in COLOR.items()],
           loc="upper center", ncol=3, fontsize=9, bbox_to_anchor=(0.4, 0.94), frameon=False)

# (d) the twins: D of the cheaper twin over the dearer one
bins = np.linspace(twins.D_cheaper.min(), twins.D_cheaper.max(), 25) if len(twins) else 10   # a pilot may have none
for g, c in zip(sorted(twins.gap.unique()), ["#84b9f3", "#1757ac"]):
    x = twins.D_cheaper[twins.gap == g]
    a4.hist(x, bins=bins, histtype="step", lw=2, color=c,
            label=f"price x{g:g}: cheaper wins {np.mean(x > 0):.0%} ({len(x)} pairs)")
a4.axvline(0, color="grey", lw=0.8)
a4.set_xlabel("D of the cheaper twin (log-odds; > 0: cheaper preferred)")
a4.set_ylabel("pairs")
a4.set_title("v3: the same laptop at two prices")
a4.legend(fontsize=7.5)
fig.suptitle(f"{MODEL}, real laptops, no contract: the signal in the price", fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig(f"{OUT}/price_signal.png", dpi=150)
print(f"wrote {OUT}/price_signal.csv, twins.csv, price_signal.png")
