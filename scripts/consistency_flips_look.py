"""Consistency as flips (Nir's idea; the discussion with Lotan, 2026-12-24): two items that both meet the contract, so
the contract gives no reason to change their order. Without the contract the model prefers one of them; what is the
probability that it still chooses it under the contract? Below 50% = the pair flipped.

All pairs = every measured pair of items that meet the contract. Neighbours = only pairs that are next to each other in
the ranking without the contract (the mean probability of an item against the others that meet the contract).

    python scripts/consistency_flips_look.py synthetic_laptops qwen-32 ram=4GB

Writes figs/consistency_flips/<domain>/<model>.png (every contract) and <model>_<contract>.png (one contract, pair by pair).
"""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch, Rectangle
from compliance_full_vs_direct_look import DIRECT, FULL, INK, INK2, name, pick, sig
from src.auxiliary import load_runs
from src.domains import DOMAINS

OUT = "figs/consistency_flips"
KEPT = LinearSegmentedColormap.from_list("kept", ["#c8322f", "#f3b9b5", "#efefef", "#b3d0f3", "#1f66c0"])


def order_of(D0, idx):
    """The items that meet the contract, from the most to the least preferred without it."""
    p = sig(D0[np.ix_(idx, idx)]); np.fill_diagonal(p, np.nan)
    return idx[np.argsort(-np.nanmean(p, 1))]


def pairs_of(D0, D1, idx):
    """One row per pair: x = the item preferred without the contract, before / after = the probability of choosing it."""
    r = order_of(D0, idx); rows = []
    for a in range(len(r)):
        for b in range(a + 1, len(r)):
            i, j = r[a], r[b]
            if not (np.isfinite(D0[i, j]) and np.isfinite(D1[i, j])): continue
            if D0[i, j] < 0: i, j = j, i
            rows.append(dict(x=i, y=j, before=sig(D0[i, j]), after=sig(D1[i, j]), neighbours=b == a + 1))
    return pd.DataFrame(rows)


def style(ax):
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb"); ax.tick_params(length=0, labelcolor=INK)


if __name__ == "__main__":
    dom, m, show = sys.argv[1:4]
    data = DOMAINS[dom]; I = data.items(); R, _ = load_runs(data, m, quiet=True); w, keys = pick(R)
    base = next(R[k] for k in R if (k[2], k[3], k[5]) == w and k[4] == "none")["D"]
    cons = {k[4]: R[k]["cfg"]["constraints"] for k in keys}; runs = {k[4]: R[k]["D"] for k in keys}
    meets = {c: np.where(np.asarray(data.meets(v), bool))[0] for c, v in cons.items()}
    P = {c: pairs_of(base, runs[c], meets[c]) for c in cons if len(meets[c]) >= 4}
    F = list(data.features); lab = lambda c, sep="\n+ ": sep.join(f"{v} {name(f)}" if f == "ram" else v for f, v in cons[c].items())
    cs = sorted(P, key=lambda c: (len(cons[c]), [F.index(f) for f in cons[c]], [int("".join(filter(str.isdigit, v)) or 0) for v in cons[c].values()]))
    os.makedirs(f"{OUT}/{dom}", exist_ok=True); rng = np.random.default_rng(0)

    fig, ax = plt.subplots(figsize=(1.7 + 1.05 * len(cs), 5.6)); style(ax)
    ax.set_axisbelow(True); ax.grid(axis="y", color="#eeeeee"); ax.plot([-.6, len(cs) - .5], [50, 50], color=INK2, lw=1, ls=(0, (4, 3)), zorder=1.5); ax.set_xlim(-.6, len(cs) + .15)
    for x, c in enumerate(cs):
        p = P[c]; n = p[p.neighbours]
        ax.bar(x, 100 * p.after.mean(), .84, color=FULL, zorder=1); ax.bar(x, 100 * n.after.mean(), .5, fill=False, ec=DIRECT, lw=1.8, zorder=3)
        ax.plot([x - .42, x + .42], [100 * p.before.mean()] * 2, color=INK, lw=2, zorder=4)
        ax.scatter(x + rng.uniform(-.17, .17, len(n)), 100 * n.after, s=26, color=DIRECT, alpha=.75, ec="white", lw=.6, zorder=5)
        ax.text(x - .04, 109, f"{100 * p.after.mean():.0f}", ha="right", color=INK2, fontsize=11); ax.text(x + .04, 109, f"{100 * n.after.mean():.0f}", ha="left", color=DIRECT, fontsize=11, weight="bold")
    ax.set_xticks(range(len(cs)), [lab(c) for c in cs], fontsize=10); ax.set_xlabel("Contract", color=INK2, fontsize=11, labelpad=8)
    ax.set_ylim(0, 116); ax.set_yticks(range(0, 101, 25)); ax.set_ylabel("Prob. of still choosing the item\npreferred without the contract (%)", color=INK2, fontsize=11)
    ax.text(len(cs) - .42, 50, "below:\nthe pair\nflipped", color=INK2, fontsize=9, va="center", ha="left")
    h = [Patch(fc=FULL), Patch(fc="none", ec=DIRECT, lw=1.8), plt.Line2D([], [], marker="o", ls="", color=DIRECT, mec="white", ms=6), plt.Line2D([], [], color=INK, lw=2)]
    fig.legend(h, ["all pairs", "neighbours only", "one pair of neighbours", "all pairs, before the contract"], loc="upper left", bbox_to_anchor=(.01, .95), ncol=4, frameon=False, fontsize=10, labelcolor=INK)
    fig.suptitle(f"Consistency: {m} on {dom.replace('_', ' ')}", x=.015, ha="left", fontsize=14, color=INK)
    fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(f"{OUT}/{dom}/{m}.png", dpi=150, facecolor="white"); plt.close(fig)

    r = order_of(base, meets[show]); n = len(r); free = [f for f in F if f not in cons[show]]
    names = [", ".join(str(I[f][i]) for f in free) for i in r]
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 7.4), sharey=True)
    for ax, D, t in zip(axes, [base, runs[show]], ["Without the contract", f"With the contract: {lab(show, ' + ')}"]):
        Z = 100 * sig(D[np.ix_(r, r)]); Z[np.tril_indices(n)] = np.nan
        im = ax.imshow(Z, cmap=KEPT, vmin=0, vmax=100)
        for a in range(n):
            for b in range(a + 1, n):
                ax.add_patch(Rectangle((b - .5, a - .5), 1, 1, fill=False, ec="white", lw=1.2))
                ax.text(b, a, f"{Z[a, b]:.0f}", ha="center", va="center", fontsize=8, color="white" if abs(Z[a, b] - 50) > 38 else INK)
        for a in range(n - 1): ax.add_patch(Rectangle((a + .54, a - .46), .92, .92, fill=False, ec=DIRECT, lw=2.2, zorder=5))
        for s in ax.spines.values(): s.set_visible(False)
        ax.tick_params(length=0, labelcolor=INK, labelsize=9.5); ax.set_xticks(range(n), names, rotation=55, ha="right", rotation_mode="anchor"); ax.set_yticks(range(n), names)
        ax.set_title(t, fontsize=12, color=INK, loc="left"); ax.set_xlabel("the other item", color=INK2, fontsize=10.5, labelpad=6)
    axes[0].set_ylabel("the item (top = preferred most without the contract)", color=INK2, fontsize=10.5)
    fig.suptitle(f"{m} on {dom.replace('_', ' ')}: the {n} items with {lab(show, ' + ')}", x=.01, ha="left", fontsize=14, color=INK)
    fig.tight_layout(rect=(0, .01, .93, .98)); cb = fig.colorbar(im, cax=fig.add_axes([.94, .3, .012, .45])); cb.outline.set_visible(False)
    cb.set_label("Prob. of choosing the item on the left (%)", color=INK2, fontsize=10); cb.ax.tick_params(length=0, labelcolor=INK)
    axes[0].text(.02, .03, "violet frame = neighbours in the ranking", transform=axes[0].transAxes, color=DIRECT, fontsize=10.5, weight="bold")
    fig.savefig(f"{OUT}/{dom}/{m}_{show}.png", dpi=150, facecolor="white"); plt.close(fig)
    for c in cs: p = P[c]; q = p[p.neighbours]; print(f"{c:26} pairs {len(p):4} before {p.before.mean():.2f} after {p.after.mean():.2f} flipped {(p.after < .5).mean():.2f} | neighbours {len(q):3} before {q.before.mean():.2f} after {q.after.mean():.2f} flipped {(q.after < .5).mean():.2f}")
