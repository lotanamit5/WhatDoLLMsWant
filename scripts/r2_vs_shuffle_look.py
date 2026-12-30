"""Do BT-lin and the GRUM catch something real? Their R2 on the held-out pairs, against the same models fitted on shuffled features
(Lotan, 2026-12-29). A look beside the report: it reads data/ through the gate and writes figs/r2_vs_shuffle/ only.

R2 = the one of the report (4_learned_models): fitted on 80% of the pairs, on D of the other 20% (grum.TEST), 1 = predicts exactly,
0 = as good as "no preference" on every pair; the mean over the runs (contracts) of a model.
Three models: BT-lin per contract; the GRUM; "BT, no contract" = one BT-lin for all the runs, which ignores the contract.
Shuffle = every item gets the whole feature row of another item (the same shuffle in every run), then every model is fitted again on the
same answers. So the rows stay real items and the number of parameters does not change; only the link between an item and its features goes.
100 shuffles. The shuffled R2 is not 0: the held-out pairs have the same items as the training pairs, so a model with many columns
and few items can still learn some of the items themselves.

    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/r2_vs_shuffle_look.py          (about 20 seconds; --draw: only the figure, from the csv)
"""
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src import grum
from src.auxiliary import load_runs
from src.domains import DOMAINS

OUT, N = "figs/r2_vs_shuffle", 100
MODELS = ["BT, no contract", "GRUM", "BT-lin"]
REPORTS = [(d, m) for d in sorted(DOMAINS) if os.path.isdir(f"reports/{d}") for m in sorted(os.listdir(f"reports/{d}"))
           if os.path.isfile(f"reports/{d}/{m}/numbers.csv") and "__" not in m]


def runs_of(domain, model):
    """The runs of the report: the setting with the most runs (reports/helpers/load.py). {contract: (x, i, j, y, held out)}."""
    data = DOMAINS[domain]
    RUNS, _ = load_runs(data, model, quiet=True)
    n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
    setting = sorted(n.index, key=lambda s: (-n[s], s[1] != data.frame, s))[0]
    items = data.items().reset_index(drop=True)
    test = grum.test_mask(len(items))
    R = {k[4]: r for k, r in RUNS.items() if (k[2], k[3], k[5]) == setting}
    cons = {c: {f: str(v) for f, v in r["cfg"]["constraints"].items()} for c, r in R.items()}
    reqs = grum.requirements(cons.values())
    return grum.encode(items, data.features)[0], {c: (grum.x_of(cons[c], reqs), *grum.pairs(r["D"], test)) for c, r in R.items()}


def scores(Z, runs):
    """R2 on the held-out pairs, runs x models, and the same with the pairs of all the runs together (one row, "pooled")."""
    tr = {c: (x, i[~t], j[~t], y[~t]) for c, (x, i, j, y, t) in runs.items()}
    a, B = grum.fit(Z, list(tr.values()))
    one = grum.fit(Z, [(np.zeros(1), *v[1:]) for v in tr.values()])[0]
    out, res, tot = {}, np.zeros(3), 0.0
    for c, (x, i, j, y, t) in runs.items():
        dz, y = Z[i[t]] - Z[j[t]], y[t]
        w = [one, a + x @ B, grum.fit(Z, [(np.zeros(1), *tr[c][1:])])[0]]
        out[c] = [grum.metrics(dz @ v, y)[0] for v in w]
        res += [((y - dz @ v) ** 2).sum() for v in w]
        tot += (y ** 2).sum()
    out["pooled"] = 1 - res / tot
    return pd.DataFrame(out, index=MODELS).T


def one(dm):
    warnings.simplefilter("ignore")
    Z, runs = runs_of(*dm)
    rng = np.random.default_rng(0)
    T = [scores(Z, runs).assign(shuffle=-1)] + [scores(Z[rng.permutation(len(Z))], runs).assign(shuffle=k) for k in range(N)]
    print(*dm, f"{len(runs)} runs, {len(Z)} items, {Z.shape[1]} columns", flush=True)
    return pd.concat(T).rename_axis("contract").reset_index().assign(domain=dm[0], model=dm[1], items=len(Z), columns=Z.shape[1])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if "--draw" not in sys.argv:
        with Pool(4) as p:
            T = pd.concat(p.map(one, REPORTS, chunksize=1))
        # r2_runs.csv: per run, the real R2 and the mean and the largest of the shuffles; r2_shuffles.csv: the mean of the runs, per
        # shuffle (-1 = the real features)
        key, sh = ["domain", "model", "contract"], T[T.shuffle >= 0]
        runs = T[T.shuffle == -1].set_index(key)[MODELS]
        for name, S in (("shuffled mean", sh.groupby(key)[MODELS].mean()), ("shuffled max", sh.groupby(key)[MODELS].max())):
            runs = runs.join(S.add_suffix(f", {name}"))
        runs.round(4).to_csv(f"{OUT}/r2_runs.csv")
        T[T.contract != "pooled"].groupby(["domain", "model", "shuffle"])[MODELS].mean().round(4).to_csv(f"{OUT}/r2_shuffles.csv")

    # the figure: a row per (domain, model), blue = the real features, gray = the 100 shuffles, the mean of the runs
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    INK, INK2, GRAY, GRID, SURF, BLUE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#fcfcfb", "#2a78d6"
    plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "font.size": 9,
                         "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK})
    M = pd.read_csv(f"{OUT}/r2_shuffles.csv", index_col=["domain", "model", "shuffle"])
    rows, y, last = [], 0.0, None
    for d, m in REPORTS:
        y += 0.0 if last is None else 1.0 if d == last else 1.9
        rows.append((d, m, y))
        last = d
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 7.4), sharey=True, gridspec_kw=dict(wspace=0.08))
    for ax, line, title in zip(axes, ("BT-lin", "GRUM"), ("BT-lin, one fit per contract", "GRUM, one fit for all the contracts")):
        for d, m, y in rows:
            g = M.loc[(d, m), line]
            ax.scatter(g.drop(-1), y + rng.uniform(-0.22, 0.22, N), s=9, color=GRAY, alpha=0.35, lw=0, zorder=2)
            ax.scatter(g[-1], y, s=62, color=BLUE, edgecolor=SURF, lw=1.2, zorder=3)
            ax.text(g[-1] - 0.035, y, f"{g[-1]:.2f}", ha="right", va="center", fontsize=8.5, color=INK2)
        ax.set_title(title, fontsize=10, fontweight="bold", loc="left")
        ax.set(xlim=(-0.05, 1.02), xticks=[0, 0.2, 0.4, 0.6, 0.8, 1])
        ax.grid(axis="x", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
        ax.tick_params(length=0)
    axes[0].set_yticks([y for *_, y in rows], [m for _, m, _ in rows])
    for d in dict.fromkeys(d for d, *_ in rows):
        axes[0].text(-0.05, min(y for a, _, y in rows if a == d) - 0.85, d.replace("_", " "), fontsize=9, fontweight="bold", va="center",
                     bbox=dict(facecolor=SURF, edgecolor="none", pad=1), zorder=4)
    axes[0].set_ylim(rows[-1][2] + 0.7, -1.4)
    fig.text(0.5, 0.062, "R² on the held-out pairs (1 = predicts exactly, 0 = as good as \"no preference\")", ha="center", color=INK2)
    fig.legend(handles=[plt.Line2D([], [], ls="", marker="o", ms=8, color=BLUE, label="the real features"),
                        plt.Line2D([], [], ls="", marker="o", ms=4, color=GRAY, label=f"the features shuffled between the items ({N} times)")],
               loc="upper center", bbox_to_anchor=(0.5, 0.05), ncol=2, frameon=False, fontsize=9)
    fig.savefig(f"{OUT}/r2_vs_shuffle.png", dpi=160, bbox_inches="tight")
