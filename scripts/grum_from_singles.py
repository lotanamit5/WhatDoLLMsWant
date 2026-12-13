"""A side check (Lotan, 2026-12-12; NOT in the report): can the GRUM learn the compound contracts (2+ requirements)
from the no-contract run and the single requests alone?

Per (domain, model), the setting with the most runs (as scripts/report.py). An example = one training pair of one run
(the same 20% test pairs as everywhere, src/grum.py). For each number of examples n, n examples are drawn (without
replacement) and one GRUM is fitted on them (grum.fit), three ways to draw:
    uniform            from every run
    weighted           from every run, chance 1 / (requirements + 1)
    base + singles     only from the no-contract run and the runs with one requirement (the third way, the K-limit
                       with K = 1): the GRUM never sees a pair of a compound contract
Scored on the test pairs of the COMPOUND contracts only (the mean over them; R2 around 0, a tie counts half).
Two reference lines, each on the same test pairs:
    BT-full, the contract itself     FeatureBT on the item id, on all the training rows of the compound run (the
                                     ceiling: as if the compound had been measured in full)
    no contract only                 the GRUM fitted on the no-contract run alone, all its training pairs (no request
                                     is known: the floor)
With all of its examples, "base + singles" is the sum of the single BT-lin fits (progress 12-08 (10): gap 1.6e-11).
A requirement that is never asked alone cannot be learned this way (its row of B stays 0); refs.csv lists them per
(domain, model) - none in the runs of 2026-12-12.

Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/grum_from_singles.py
Writes figs/grum_from_singles/: curve.csv, refs.csv, one figure per domain.
"""
import os
import sys
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS
from src import grum

warnings.filterwarnings("ignore")
OUT = "figs/grum_from_singles"
os.makedirs(OUT, exist_ok=True)
DRAWS = 10
MAIN = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]       # as reports/overview; the small models are left out
DOMS = ["synthetic_cars", "synthetic_laptops", "real_laptops", "real_stocks", "office_chairs"]
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False, "lines.linewidth": 2})
LINES = {"uniform": dict(color=ORANGE, ls="-", label="GRUM, uniform draws (every run)"),
         "weighted": dict(color="#8e44ad", ls="--", label="GRUM, weighted 1 / (requirements + 1) (every run)"),
         "singles": dict(color="#1f9e89", ls="-", label="GRUM, base + single requests only")}


def setting_runs(data, model):
    RUNS, _ = load_runs(data, model, quiet=True)
    n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
    st = sorted(n.index, key=lambda s: (-n[s], s[1] != data.frame, s))[0]
    return {k[4]: r for k, r in RUNS.items() if (k[2], k[3], k[5]) == st}


def look(domain, model):
    data = DOMAINS[domain]
    items = data.items().reset_index(drop=True)
    Z = grum.encode(items, data.features)[0]
    nI = len(items)
    test = grum.test_mask(nI)
    T = np.zeros((nI, nI), bool)
    T[np.triu_indices(nI, 1)] = test
    T |= T.T
    runs = setting_runs(data, model)
    cons = {c: {f: str(v) for f, v in r["cfg"]["constraints"].items()} for c, r in runs.items()}
    reqs = grum.requirements(cons.values())
    P = {}
    for c, r in runs.items():
        i, j, y, te = grum.pairs(r["D"], test)
        P[c] = dict(x=grum.x_of(cons[c], reqs), depth=len(cons[c]), tr=(i[~te], j[~te], y[~te]),
                    te=(i[te], j[te], y[te]), d=r["d"])
    names = list(P)
    comp = [c for c in names if P[c]["depth"] >= 2]
    if "none" not in P or not comp:
        return None, None
    RUN = np.concatenate([np.full(len(P[c]["tr"][2]), k) for k, c in enumerate(names)])
    POS = np.concatenate([np.arange(len(P[c]["tr"][2])) for c in names])
    DEPTH = np.array([P[c]["depth"] for c in names])[RUN]

    def fit_on(s):
        part = []
        for k, c in enumerate(names):
            pos = POS[s][RUN[s] == k]
            if len(pos):
                part.append((P[c]["x"],) + tuple(a[pos] for a in P[c]["tr"]))
        return grum.fit(Z, part)

    def score(a, B):
        return np.mean([grum.metrics(Z[P[c]["te"][0]] @ (a + P[c]["x"] @ B) - Z[P[c]["te"][1]] @ (a + P[c]["x"] @ B),
                                     P[c]["te"][2]) for c in comp], axis=0)

    pools = {"uniform": (np.arange(len(RUN)), None), "weighted": (np.arange(len(RUN)), 1 / (DEPTH + 1)),
             "singles": (np.flatnonzero(DEPTH <= 1), None)}
    rows, rng = [], np.random.default_rng(1)
    for policy, (pool, w) in pools.items():
        for n in [b for b in grum.BUDGETS if b < len(pool)] + [len(pool)]:
            for k in range(DRAWS if n < len(pool) else 1):
                s = pool[grum.draw(rng, len(pool), n, w)]
                r2, acc = score(*fit_on(s))
                rows.append(dict(domain=domain, model=model, policy=policy, n=n, draw=k, r2=r2, acc=acc))

    # the two reference lines
    ceil = []
    for c in comp:
        d = P[c]["d"]
        a_, b_ = d.ia.astype(int).values, d.ib.astype(int).values
        d = d[~T[a_, b_]]
        fu = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str),
                                                           b_item=d.ib.astype(int).astype(str),
                                                           score_a=d.score_a, score_b=d.score_b)))
        u = np.array([fu.weights_["item"].get(str(k), 0.0) for k in range(nI)])
        i, j, y = P[c]["te"]
        ceil.append(grum.metrics(u[i] - u[j], y))
    a0, B0 = fit_on(np.flatnonzero(RUN == names.index("none")))
    refs = dict(domain=domain, model=model, compounds=len(comp), runs=len(names),
                pool_all=len(RUN), pool_singles=int((DEPTH <= 1).sum()),
                never_alone=", ".join(s for s in reqs if not any(cons[c] == dict([s.split("=", 1)]) for c in names)),
                ceil_r2=np.mean(ceil, axis=0)[0], ceil_acc=np.mean(ceil, axis=0)[1])
    refs["floor_r2"], refs["floor_acc"] = score(a0, B0 * 0)
    return pd.DataFrame(rows), refs


CURVE, REFS = [], []
for domain in DOMS:
    found = {k[0] for k in load_runs(DOMAINS[domain], quiet=True)[0]}
    models = [m for m in MAIN if m in found]
    for model in models:
        c, r = look(domain, model)
        if c is None:
            continue
        CURVE.append(c)
        REFS.append(r)
        print(f"{domain} {model}: {r['compounds']} compounds, pool {r['pool_all']} / singles {r['pool_singles']}", flush=True)
CURVE, REFS = pd.concat(CURVE), pd.DataFrame(REFS)
CURVE.to_csv(f"{OUT}/curve.csv", index=False)
REFS.to_csv(f"{OUT}/refs.csv", index=False)

for domain, C in CURVE.groupby("domain", sort=False):
    models = list(C.model.unique())
    fig, axes = plt.subplots(2, len(models), figsize=(3.6 * len(models), 6.2), squeeze=False, sharex=True)
    for col, model in enumerate(models):
        ref = REFS[(REFS.domain == domain) & (REFS.model == model)].iloc[0]
        for row, (metric, ylabel) in enumerate((("r2", "R² on D"), ("acc", "accuracy on D"))):
            ax = axes[row, col]
            g = C[C.model == model]
            for policy, st in LINES.items():
                gb = g[g.policy == policy].groupby("n")[metric]
                ax.plot(gb.mean().index, gb.mean().values, marker="o", ms=3.5, color=st["color"], ls=st["ls"],
                        label=st["label"])
                ax.fill_between(gb.min().index, gb.min().values, gb.max().values, color=st["color"], alpha=0.12, lw=0)
            ax.axhline(ref[f"ceil_{metric}"], color=MUTED, ls=(0, (5, 3)), lw=1.5,
                       label="BT-full on the compound itself (all its pairs)")
            ax.axhline(ref[f"floor_{metric}"], color=INK2, ls=":", lw=1.5, label="no contract only (all its pairs)")
            ax.set_xscale("log")
            lo = min(g.groupby(["policy", "n"])[metric].mean().min(), ref[f"floor_{metric}"])
            ax.set_ylim(max(-0.2, lo - 0.05) if metric == "r2" else max(0.45, lo - 0.03), 1)
            if col == 0:
                ax.set_ylabel(ylabel + ", compound contracts\n(held-out pairs)")
            if row == 0:
                ax.set_title(f"{model}  ({ref['compounds']} compounds)")
            else:
                ax.set_xlabel("examples")
    fig.suptitle(f"{domain}: can the GRUM learn the compound contracts from the base and the single requests alone?"
                 + (f"\nnever asked alone: {REFS[REFS.domain == domain].never_alone.iloc[0]}"
                    if REFS[REFS.domain == domain].never_alone.iloc[0] else ""),
                 x=0.01, ha="left", fontweight="bold", fontsize=10)
    fig.tight_layout()
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=3,
               fontsize=8.5)
    fig.savefig(f"{OUT}/{domain}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

M = CURVE.groupby(["domain", "model", "policy", "n"])[["r2", "acc"]].mean().reset_index()
last = M.loc[M.groupby(["domain", "model", "policy"]).n.idxmax()]
at1k = M[M.n == 1000]
T = (last.pivot_table(index=["domain", "model"], columns="policy", values="acc")
     .join(at1k.pivot_table(index=["domain", "model"], columns="policy", values="acc"), rsuffix="_1000")
     .join(REFS.set_index(["domain", "model"])[["ceil_acc", "floor_acc"]]))
pd.set_option("display.width", 250)
print(T.round(3).to_string())
print(last.pivot_table(index=["domain", "model"], columns="policy", values="r2")
      .join(REFS.set_index(["domain", "model"])[["ceil_r2", "floor_r2"]]).round(3).to_string())
