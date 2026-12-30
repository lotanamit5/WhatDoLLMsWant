"""The size of the model: the draft figure for the paper (Lotan, 2026-12-30). Beside scripts/paper_cross.py, whose functions it uses.

    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/paper_size.py         (about 10 seconds, no new runs)

Writes figs/paper_cross/9_size.png, .pdf and size.csv (one row per model x domain; the ten small domains are in the csv only).

MODELS       12 = three families x four sizes: gemma 1 / 4 / 12 / 27, olmo 1 / 7 / 13 / 32, qwen 0.5 / 7 / 32 / 72.
DOMAINS      the three where all 12 ran the same contracts: synthetic laptops (45 items, all the pairs, 5 templates, 7 contracts), and, from the
             wording experiment, real laptops (real_laptops_54) and cars: 200 pairs, 3 contracts each, 12 wordings x 3 templates.
             D = the mean of all the wordings. So these are NOT the numbers of the reports (other items, pairs, contracts).
compliance   full, BT-lin, as in the report.                consistency   external, from the data (200 pairs are too few for BT-full): the
             share of the pairs that do not meet the contract whose winner stays.
sharpness    mean sigmoid|D|, no contract.                  position      the share where the same item wins in both orders, no contract.
agreement    no contract: r of D with the largest model of each of the two other families, the mean.
same change  the shared change of paper_cross.py, pairs where no item meets the contract, with the same two models. control = they got another
             contract (no shared requirement)."""
import itertools
import os
import sys
from multiprocessing import Pool
from types import SimpleNamespace

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import pandas as pd

from reports.helpers.common import sig
from reports.helpers.preferences import position_bias
from scripts.paper_cross import INK2, MIN_PAIRS, OUT, flexible, left_over, plt, save
from src import grum
from src.auxiliary import load_runs
from src.domains import ALIGNED, DOMAINS, SIMPLE

SETS = {"synthetic_laptops": "synthetic laptops", "real_laptops_54": "real laptops", "synthetic_cars": "cars"}
FAMILY = {f: sorted([m for m in ALIGNED if m.startswith(f)], key=lambda m: float(m.split("-")[1])) for f in ("gemma", "olmo", "qwen")}
COLOR = {"gemma": ("#257de0", "^"), "olmo": ("#f47230", "D"), "qwen": ("#00b894", "s")}
WORDINGS = [f"axes_q{q}_b_b" for q in range(1, 9)] + [f"axes_q1_b_{x}" for x in "acd"] + ["axes_q5_b_c"]      # asked with no contract and with each
family = lambda m: m.split("-")[0]
corr = lambda a, b: np.corrcoef(a, b)[0, 1]


def load(a):
    """{contract: (its dict, D, every template)} of one model on one domain, the wordings together."""
    d, m = a
    use = ["options_5"] if d == "synthetic_laptops" else ["options_43"] if d in SIMPLE else WORDINGS
    R = {k: r for k, r in load_runs(DOMAINS[d], m, quiet=True)[0].items() if k[5] in use and k[3] == DOMAINS[d].frame}
    out = {}
    for c in sorted({k[4] for k in R}):
        runs = [r for k, r in R.items() if k[4] == c]
        if len(runs) == len(use):                               # a contract that was asked in some of the wordings only is left out
            out[c] = ({f: str(v) for f, v in runs[0]["cfg"]["constraints"].items()}, np.mean([r["D"] for r in runs], 0), np.concatenate([r["Mt"] for r in runs]))
    return d, m, out


def domain_rows(a):
    d, R = a
    data = DOMAINS[d]
    items = data.items().reset_index(drop=True)
    n, iu = len(items), np.triu_indices(len(items), 1)
    ok = np.all([np.isfinite(R[m]["none"][1][iu]) for m in R], 0)
    I, J = iu[0][ok], iu[1][ok]
    con = {c: R[ALIGNED[0]][c][0] for c in R[ALIGNED[0]] if c != "none" and all(c in R[m] for m in R)}
    D = {(m, c): R[m][c][1][I, J].astype(float) for m in R for c in ["none", *con]}
    assert all(np.isfinite(v).all() for v in D.values()), d
    meet = {c: np.asarray(data.meets(k)) for c, k in con.items()}
    none = {c: ~g[I] & ~g[J] for c, g in meet.items()}
    Z = grum.encode(items, data.features)[0] if con else None
    rows = []
    for m in R:
        top = [f[-1] for k, f in FAMILY.items() if k != family(m)]
        d0 = D[m, "none"]
        row = dict(domain=d, model=m, family=family(m), size=float(m.split("-")[1]), contracts=len(con), sharpness=sig(abs(d0)).mean(),
                   position=position_bias(SimpleNamespace(NI=n), dict(Mt=R[m]["none"][2]))[0], agreement=np.mean([corr(d0, D[b, "none"]) for b in top]))
        full, kept, same, control = [], [], [], []
        for c, g in meet.items():
            u = Z @ grum.fit(Z, [(np.zeros(1), I, J, D[m, c])])[0]
            full.append(sig(u[g][:, None] - u[~g][None, :]).mean())
            q = none[c]
            kept.append((np.sign(d0[q]) == np.sign(D[m, c][q])).mean())
            for b in top:
                X = flexible(d0[q], D[b, "none"][q])
                same.append(corr(left_over(D[m, c][q], X), left_over(D[b, c][q], X)))
                for k in con:
                    p = q & none[k]
                    if not set(con[k].items()) & set(con[c].items()) and p.sum() >= MIN_PAIRS:
                        X = flexible(d0[p], D[b, "none"][p])
                        control.append(corr(left_over(D[m, c][p], X), left_over(D[b, k][p], X)))
        if con:
            row.update(compliance=np.mean(full), consistency=np.mean(kept), same_change=np.mean(same), control=np.mean(control))
        rows.append(row)
    return rows


def fig_size(T):
    """9: six scores against the size of the model; a line = the mean of the three domains, a small dot = one domain."""
    T = T[T.domain.isin(SETS)]
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 5.4), gridspec_kw=dict(wspace=0.22, hspace=0.42))
    panels = [("compliance", "compliance", (0.2, 1)), ("same_change", "same change as other models\nunder a contract (r)", (-0.3, 1)), ("consistency", "external consistency", (0.5, 1)),
              ("agreement", "agreement with other models,\nno contract (r)", (0, 1)), ("sharpness", "sharpness", (0.5, 1)), ("position", "position consistency", (0, 1))]
    for ax, (s, title, lim) in zip(axes.flat, panels):
        for f, (color, mark) in COLOR.items():
            t = T[T.family == f]
            ax.scatter(t["size"], t[s], s=13, color=color, alpha=0.35, lw=0, zorder=2)
            g = t.groupby("size")[s].mean()
            ax.plot(g.index, g, color=color, marker=mark, ms=7, lw=2, markeredgecolor="white", label=f, zorder=3)
        if s == "same_change":
            g = T.assign(step=[FAMILY[f].index(m) for f, m in zip(T.family, T.model)]).groupby("step")[["size", "control"]].agg({"size": lambda x: np.exp(np.log(x).mean()), "control": "mean"})
            ax.plot(g["size"], g.control, color="#8a8880", lw=1.5, ls=(0, (3, 2)), zorder=1)
            ax.text(85, 0.02, "another contract", ha="right", va="bottom", fontsize=8, color=INK2)
        ax.set_xscale("log")
        ax.set_xticks([0.5, 1, 4, 12, 32, 72], ["0.5", "1", "4", "12", "32", "72"])
        ax.minorticks_off()
        ax.set_xlim(0.4, 90)
        pad = 0.03 * (lim[1] - lim[0])
        ax.set_ylim(lim[0] - pad, lim[1] + pad)
        ticks = [t for t in (0, 0.25, 0.5, 0.75, 1) if lim[0] <= t <= lim[1]]
        ax.set_yticks(ticks, [f"{t:g}" for t in ticks] if s in ("agreement", "same_change") else [f"{100 * t:.0f}%" for t in ticks])
        ax.grid(axis="y", color="#e6e5e0", lw=0.8)
        ax.tick_params(length=0, colors=INK2)
        ax.spines[:].set_visible(False)
        ax.set_title(title, fontsize=10, fontweight="bold")
    fig.supxlabel("size of the model, billion parameters", fontsize=9, color=INK2, y=0.02)
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False)
    save(fig, "9_size")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(min(30, os.cpu_count())) as pool:
        R = {d: {} for d in [*SETS, *SIMPLE]}
        for d, m, r in pool.map(load, itertools.product(R, ALIGNED), chunksize=1):
            R[d][m] = r
        T = pd.DataFrame(sum(pool.map(domain_rows, R.items(), chunksize=1), []))
    T.to_csv(f"{OUT}/size.csv", index=False)
    fig_size(T)
    cols = ["compliance", "same_change", "control", "consistency", "agreement", "sharpness", "position"]
    T["step"] = [FAMILY[f].index(m) for f, m in zip(T.family, T.model)]
    T["set"] = T.domain.where(T.domain.isin(SETS), "small domains")
    print(T.groupby("domain").contracts.first().to_string())
    print(T.groupby(["set", "model"])[cols].mean().round(2).to_string())
    print(T.groupby([T.set == "small domains", "step"])[cols].mean().round(3).to_string())
