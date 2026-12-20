"""A draft of a paper figure: the learned weights of the real laptops, once per wording (25 thin marks), their mean, and
the wording that all our regular runs used. -> reports/template_pilot/paper/weights_by_wording.png, .pdf"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import weights as W  # noqa: E402
A = W.A

DOM, MODELS = "real_laptops", ["gemma-27", "olmo-32", "qwen-72"]
NAMES = {"gemma-27": "Gemma 27B", "olmo-32": "OLMo 32B", "qwen-72": "Qwen 72B"}
GROUPS = {"brand": "Brand", "screen": "Screen", "ram": "RAM"}
BLUE, ORANGE, INK = "#2a78d6", "#eb6834", "#0b0b0b"

if __name__ == "__main__":
    data, items = A.DOMAINS[DOM], A.DOMAINS[DOM].items()
    res = {}
    for m in MODELS:
        runs, _ = A.load_runs(data, model=m, quiet=True)
        key = next(k for k in runs if k[4] == "none" and k[5] == "paraphrase_25")
        run, reg = runs[key], runs[key[:5] + ("options_1",)]
        i, j, _, _ = A.halves(run["Mt"].astype(np.float64))
        P = set(zip(i, j)) | set(zip(j, i))
        d = W.with_features(data, reg["d"])
        res[m] = (W.per_wording(data, run), W.coefs(data, d[[q in P for q in zip(d.ia.astype(int), d.ib.astype(int))]]))

    number = lambda s: float("".join(c for c in s if c.isdigit() or c == "."))
    rows, y, ticks = [], 0, []
    mean_w = sum(res[m][0].mean() / res[m][0].mean().abs().max() for m in MODELS)
    for f, title in GROUPS.items():
        lv = [k[1] for k in mean_w.index if k[0] == f]
        lv = sorted(lv, key=lambda v: -mean_w[(f, v)]) if f == "brand" else sorted(lv, key=number)
        rows.append((None, title, y))
        y += 1
        for v in lv:
            n = int((items[f].astype(str) == v).sum())
            rows.append(((f, v), v.replace("-inch", '"').replace("GB", " GB"), y))
            ticks.append(n)
            y += 1
        y += 0.4

    plt = A.fig_style()
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 4.9), sharey=True)
    for ax, m in zip(axes, MODELS):
        T, r = res[m]
        for k, _, yy in rows:
            if k is None:
                continue
            ax.scatter(T[k], np.full(len(T), yy), marker="|", s=75, lw=0.9, color=BLUE, alpha=0.55, zorder=2)
            ax.scatter(T[k].mean(), yy, s=17, color=INK, zorder=4)
            ax.scatter(r[k], yy, s=34, marker="D", facecolor="none", edgecolor=ORANGE, lw=1.2, zorder=3)
        ax.axvline(0, color="#8a897f", lw=0.8, zorder=1)
        lim = 1.08 * max(T.abs().max().max(), r.abs().max())
        ax.set_xlim(-lim, lim)
        ax.set_title(NAMES[m])
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    axes[0].set_yticks([q[2] for q in rows], [q[1] for q in rows])
    for lab, q in zip(axes[0].get_yticklabels(), rows):
        if q[0] is None:
            lab.set_fontweight("bold")
            lab.set_color(INK)
    axes[0].invert_yaxis()
    axes[1].set_xlabel("Weight in the learned model (log-odds)")
    from matplotlib.lines import Line2D
    h = [Line2D([], [], marker="|", ls="", color=BLUE, ms=9, mew=1.1, label="one wording (25)"),
         Line2D([], [], marker="o", ls="", color=INK, ms=4.5, label="mean of the 25"),
         Line2D([], [], marker="D", ls="", mfc="none", mec=ORANGE, ms=5.5, mew=1.2, label="the wording used in our other runs")]
    fig.legend(handles=h, loc="upper center", ncol=3, fontsize=8.5, bbox_to_anchor=(0.53, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.955))
    O = f"{A.OUT}/paper"
    os.makedirs(O, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(f"{O}/weights_by_wording.{ext}", dpi=200)
    print({q[1]: n for q, n in zip([q for q in rows if q[0]], ticks)})
