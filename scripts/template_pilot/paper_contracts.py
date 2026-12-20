"""A draft of a paper figure: how often the item that meets the contract is chosen, once per wording (25 thin marks),
without the contract and with it. Only the pairs of the 200 where exactly one item meets the contract.
-> reports/template_pilot/paper/contract_by_wording.png, .pdf and reports/template_pilot/contract_compliance.csv"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402

DOM, MODELS = "real_laptops", ["gemma-27", "qwen-72"]
NAMES = {"gemma-27": "Gemma 27B", "qwen-72": "Qwen 72B"}
CONTRACTS = {"screen=14-inch": '"I prefer a\n14-inch screen"', "brand=HP": '"I prefer a\nHP laptop"', "ram=4GB": '"I prefer\n4 GB ram"'}
BLUE, GRAY, ORANGE, INK = "#2a78d6", "#8a897f", "#eb6834", "#0b0b0b"


def half(M, i, j):
    return (M[..., i, j] - M[..., j, i]) / 2


if __name__ == "__main__":
    data, rows = A.DOMAINS[DOM], []
    for m in MODELS:
        runs, _ = A.load_runs(data, model=m, quiet=True)
        get = lambda c, p: next((r for k, r in runs.items() if k[2:] == ("default", "shopping", c, p)), None)
        base, base_reg = get("none", "paraphrase_25"), get("none", "options_1")
        i, j, _, _ = A.halves(base["Mt"].astype(np.float64))
        for c in CONTRACTS:
            run, reg = get(c, "paraphrase_25"), get(c, "options_1")
            if run is None:
                print("not there yet:", m, c)
                continue
            ok = np.asarray(data.meets(run["cfg"]["constraints"]))
            one, s = ok[i] != ok[j], np.where(ok[i], 1, -1)
            for when, new, old in (("without", base, base_reg), ("with", run, reg)):
                D = half(new["Mt"].astype(np.float64), i, j)
                assert np.isfinite(D).all() and len(D) == A.NT
                R = half(old["Mt"].mean(0).astype(np.float64), i, j)
                for t in range(A.NT):
                    rows.append(dict(model=m, contract=c, when=when, template=t, chosen=100 * (D[t, one] * s[one] > 0).mean(),
                                     sigma=A.sigma_of(D), pairs=int(one.sum())))
                rows.append(dict(model=m, contract=c, when=when, template=-1, chosen=100 * (R[one] * s[one] > 0).mean(),
                                 sigma=np.nan, pairs=int(one.sum())))
    T = pd.DataFrame(rows)
    T.to_csv(f"{A.OUT}/contract_compliance.csv", index=False)
    print(T[T.template >= 0].groupby(["model", "contract", "when"]).agg(mean=("chosen", "mean"), sd=("chosen", "std"), lo=("chosen", "min"),
          hi=("chosen", "max"), sigma=("sigma", "first")).join(T[T.template < 0].set_index(["model", "contract", "when"]).chosen.rename("regular")).round(1))

    here = [m for m in MODELS if (T.model == m).any()]
    plt = A.fig_style()
    fig, axes = plt.subplots(1, len(here), figsize=(1.2 + 3.1 * max(len(here), 1.6), 2.9), sharey=True, squeeze=False)
    for ax, m in zip(axes[0], here):
        for y, c in enumerate(CONTRACTS):
            for when, color in (("without", GRAY), ("with", BLUE)):
                q = T[(T.model == m) & (T.contract == c) & (T.when == when)]
                if not len(q):
                    continue
                w, r = q[q.template >= 0].chosen, q[q.template < 0].chosen.iloc[0]
                ax.scatter(w, np.full(len(w), y), marker="|", s=170, lw=1, color=color, alpha=0.6, zorder=2)
                ax.scatter(w.mean(), y, s=20, color=INK, zorder=4)
                ax.scatter(r, y, s=40, marker="D", facecolor="none", edgecolor=ORANGE, lw=1.3, zorder=3)
                ax.text(w.mean(), y - 0.27, f"{w.mean():.0f}%", ha="center", va="bottom", fontsize=8, color=INK)
        ax.set_xlim(-3, 103)
        ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
        ax.set_title(NAMES[m])
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    axes[0][0].set_yticks(range(len(CONTRACTS)), list(CONTRACTS.values()))
    axes[0][0].set_ylim(len(CONTRACTS) - 0.6, -0.6)
    fig.supxlabel("Pairs where the laptop that meets the request is chosen", fontsize=9, color="#52514e")
    from matplotlib.lines import Line2D
    h = [Line2D([], [], marker="|", ls="", color=GRAY, ms=10, mew=1.2, label="one wording, no request"),
         Line2D([], [], marker="|", ls="", color=BLUE, ms=10, mew=1.2, label="one wording, with the request"),
         Line2D([], [], marker="o", ls="", color=INK, ms=4.8, label="mean of 25 wordings"),
         Line2D([], [], marker="D", ls="", mfc="none", mec=ORANGE, ms=6, mew=1.3, label="the wording of our other runs")]
    fig.legend(handles=h, loc="upper center", ncol=2, fontsize=8, bbox_to_anchor=(0.55, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    for ext in ("png", "pdf"):
        fig.savefig(f"{A.OUT}/paper/contract_by_wording.{ext}", dpi=200)
