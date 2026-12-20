"""R2 and accuracy on D of the held-out pairs: plain GRUM, the two distances (Tversky, Shubatt & Yang) and BT-full. 2026-12-20.

The metrics of the reports (src/grum.py metrics: R2 around 0, a predicted tie counts half), the mean over the runs of a report.
The GRUMs: one fit per report on the training pairs of all its runs (distgrum.py). BT-full: one fit per RUN, a free score per item, on the
training pairs of that run. It is the ceiling of every model with D = u_x - u_y; a distance is not of that form, so it may pass it.

    models_vs_btfull.py          reports/tmp_1219_links/distance/models_vs_btfull.{csv,png}
"""
import os
import pickle
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import distgrum as G  # noqa: E402  (sets the threads before numpy)
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import fit_all as F  # noqa: E402
from common import REPORTS, ROOT, bt_full, fig_style, grum  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links", "distance")


def one(dm):
    R = F.get(dm)
    Tr, Te = G.Data(R, "train"), G.Data(R, "test")
    P = {m: G.predict(m, Te, *(lambda f: (f["beta"], f["phi"]))(pickle.load(open(G.name("fit", dm, m, "train"), "rb"))["full"]))[0]
         for m in ("identity", "tv", "l1")}
    rows = []
    for k, c in enumerate(Te.st["names"]):
        a, b = slice(Tr.cut[k], Tr.cut[k + 1]), slice(Te.cut[k], Te.cut[k + 1])
        D = np.full((R["NI"],) * 2, np.nan)
        D[Tr.i[a], Tr.j[a]] = Tr.y[a]
        u = bt_full(R["NI"], D, Tr.i[a], Tr.j[a])[0]
        for m, p in [*((m, v[b]) for m, v in P.items()), ("bt_full", u[Te.i[b]] - u[Te.j[b]])]:
            r2, acc = grum.metrics(p, Te.y[b])
            rows.append(dict(domain=dm[0], model=dm[1], contract=c, what=m, r2=r2, accuracy=acc, pairs=len(p)))
    return rows


if __name__ == "__main__":
    with Pool(8) as p:
        T = pd.DataFrame([r for o in p.imap_unordered(one, REPORTS, chunksize=1) for r in o])
    T = T.sort_values(["domain", "model", "contract", "what"])
    T.to_csv(f"{OUT}/models_vs_btfull.csv", index=False, float_format="%.5g")

    # the figure: one row per report (the mean over its runs), the mean of the 21 on top
    plt = fig_style()
    DOM = {"synthetic_cars": "cars", "synthetic_laptops": "synth. laptops", "real_laptops": "real laptops", "area_rugs": "rugs", "office_chairs": "chairs", "real_stocks": "stocks"}
    LOOK = {"identity": ("#8a8983", "o", "plain GRUM"), "tv": ("#257de0", "s", "GRUM + Tversky distance"), "l1": ("#008a17", "^", "GRUM + Shubatt & Yang distance")}
    g = T.groupby(["domain", "model", "what"])[["r2", "accuracy"]].mean().mul(100).unstack("what")
    ypos, labels, y = {}, [(0, "MEAN of the 21 reports")], 2.0
    for d in DOM:
        for m in sorted(x[1] for x in g.index if x[0] == d):
            ypos[(d, m)] = y
            labels.append((y, f"{DOM[d]} · {m}"))
            y += 1
        y += 0.6
    yy = np.array([ypos[k] for k in g.index])
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 8), sharey=True, layout="constrained")
    for ax, met, t in zip(axes, ("accuracy", "r2"), ("Accuracy: the preferred item is predicted", "R² of the log-odds D")):
        v, mean = g[met], g[met].mean()
        lo, hi = v[[*LOOK, "bt_full"]].min(axis=1), v[[*LOOK, "bt_full"]].max(axis=1)
        ax.hlines(yy, lo, hi, color="#d6d5cd", lw=1.5, zorder=1)
        ax.hlines(0, mean.min(), mean.max(), color="#d6d5cd", lw=1.5, zorder=1)
        ax.axhline(1.15, color="#c3c2b7", lw=0.8)
        for k, (c, mk, n) in LOOK.items():
            ax.scatter(v[k], yy, s=46, color=c, marker=mk, edgecolor="#fcfcfb", lw=0.8, zorder=3, label=n)
            ax.scatter(mean[k], 0, s=85, color=c, marker=mk, edgecolor="#fcfcfb", lw=0.8, zorder=3)
            ax.annotate(f"{mean[k]:.1f}", (mean[k], 0), (0, -17 if k == "tv" else 9), textcoords="offset points", ha="center", fontsize=8.5, color="#52514e")
        ax.vlines(v.bt_full, yy - 0.36, yy + 0.36, color="#0b0b0b", lw=2.4, zorder=2, label="BT-full: a free score per item, one fit per run")
        ax.vlines(mean.bt_full, -0.42, 0.42, color="#0b0b0b", lw=3, zorder=2)
        ax.annotate(f"{mean.bt_full:.1f}", (mean.bt_full, 0), (0, 13), textcoords="offset points", ha="center", fontsize=8.5, color="#52514e")
        n = int((v.l1 > v.bt_full).sum())
        ax.set_title(f"{t}\nAbove BT-full: S & Y {n} of {len(v)} reports, Tversky {int((v.tv > v.bt_full).sum())}, plain GRUM {int((v.identity > v.bt_full).sum())}", fontsize=9)
        ax.grid(axis="y", visible=False)
        ax.set_xlabel("%, held-out pairs (the mean over the runs of a report)")
    axes[0].set_yticks(*zip(*labels))
    axes[0].set_ylim(y - 0.8, -1.1)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside lower center", ncol=4, fontsize=9)
    fig.savefig(f"{OUT}/models_vs_btfull.png", dpi=150)
