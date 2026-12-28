"""Full and direct compliance, one figure per (domain, model) that has contracts (Lotan, 2026-12-24).

Full = the mean probability of choosing the item that meets the contract, over every measured pair where one item
meets it and the other does not. Direct = the same mean over the identical pairs only: the two items differ in one
feature, a required one. Each dot is one identical pair. The probability of a pair is sigmoid(D): D is measured (the
mean log-odds over the templates and the two orders), no fitted weights.

One wording per model: the one of the domain's own runs; where only the wording experiment ran, its base wording
(axes_q1_b_b).

The same measure on the probabilities of three fitted models, over the same pairs (<model>_fitted.png, four panels):
    BT-lin      one weight per level, one fit per contract
    GRUM        w(c) = a + B x, one fit on all the contracts of the model (src/grum.py)
    two-stage   the GRUM with a fitted on the no-contract run alone and frozen, then B (Lotan, progress 2026-12-20 (2))
All three are fitted on every measured pair, so on the pairs they are compared with too - except the extra pairs below.

Office chairs and area rugs: the identical pairs that the 2,000 random pairs missed were measured apart (12-24,
scripts/missing_identical_pairs.py, data/<domain>_identical/). They count in the direct compliance only: the full one
and the fits stay on the random pairs.

    python scripts/compliance_full_vs_direct_look.py                       # all
    python scripts/compliance_full_vs_direct_look.py synthetic_cars        # one domain

Writes figs/compliance_full_vs_direct/<domain>/<model>.png and <model>_fitted.png, contracts.csv (one row per contract),
pairs.csv (one row per dot), scatter_<fitted model>.png (predicted against measured), README.md and README_fitted.md (all the figures on one page).
"""
import os, re, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from multiprocessing import Pool
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
from matplotlib.legend import Legend
from src import domains, grum
from src.auxiliary import find_runs, load_runs

OUT = "figs/compliance_full_vs_direct"
SOURCES = ["measured", "BT-lin", "GRUM", "two-stage GRUM"]
SLOTS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#ec4647"]    # one color per feature
SHAPES = ["^", "o", "*", "s", "D", "v", "P", "X", "p", "h", "<", ">", "d"]                # one shape per rival level
SIZE = {"*": 95, "o": 36, "^": 44, "s": 32, "D": 28}
INK, INK2, FULL, DIRECT = "#191919", "#666666", "#dedede", "#6a4ce2"
IN = .92                                                                                 # inches per contract
WORDS = {1: "one requirement", 2: "two requirements", 3: "three requirements", 4: "four requirements",
         5: "five requirements"}
UP = {"ram": "RAM", "cpu": "CPU", "gpu": "GPU", "pe": "P/E"}
sig = lambda x: 1 / (1 + np.exp(-np.clip(x, -500, 500)))
name = lambda f: UP.get(f, f.replace("_", " "))


def order(level):
    n = re.search(r"\d+(\.\d+)?", level)
    return (float(n.group()) if n else 0, level)


def text(level, f, shared):
    """How a level is written on the figure: a level that says nothing alone gets the name of its feature."""
    if level in ("yes", "no"): return name(f) if level == "yes" else f"not {name(f)}"
    if level in ("low", "high"): return f"{level} {name(f)}"
    if level == "none": return f"no {name(f)}"
    return f"{level} {name(f)}" if level in shared else level


def wrap(s, w=12):
    lines = [""]
    for word in " ".join(x.replace("-", "- ") if len(x) > w else x for x in s.split(" ")).split(" "):
        if lines[-1] and len(lines[-1]) + len(word) + 1 > w: lines.append("")
        lines[-1] = (lines[-1] + " " + word).strip()
    return "\n".join(lines)


def pick(keys):
    """The runs of one wording: the domain's own, else the base of the wording experiment."""
    g = {}
    for k in keys:
        if k[4] != "none": g.setdefault((k[2], k[3], k[5]), []).append(k)
    own = {s: v for s, v in g.items() if not s[2].startswith("axes_")}
    if own: return max(own.items(), key=lambda x: len(x[1]))
    base = {s: v for s, v in g.items() if s[2] == "axes_q1_b_b"}
    return next(iter(base.items())) if base else (None, [])


def identical_pairs(data, rep):
    """{feature: the matrix of the pairs of items that differ in this feature and in nothing else}."""
    I = data.items(); A = {f: np.array([str(x) for x in I[f]], dtype=object) for f in data.features}
    differ = {f: a[:, None] != a[None, :] for f, a in A.items()}
    n_differ = sum(x.astype(int) for x in differ.values())
    shown = np.array([data.reps[rep](r) for _, r in I.iterrows()], dtype=object)
    if ((n_differ == 0) & (shown[:, None] != shown[None, :])).any():      # the text says more than the features (books:
        n_differ = np.full_like(n_differ, -1)                             # the title), so no two items are identical
    return {f: x & (n_differ == 1) for f, x in differ.items()}


def one(job):
    dom, m = job
    data = domains.DOMAINS[dom]; I = data.items(); F = list(data.features)
    R, _ = load_runs(data, m, quiet=True)
    wording, keys = pick(R)
    if not keys: return [], []
    more = load_runs(data, m, folder=f"data/{dom}_identical", quiet=True)[0]    # {} where there is no such folder
    A = {f: np.array([str(x) for x in I[f]], dtype=object) for f in F}
    twins = identical_pairs(data, wording[0])
    levels = {f: sorted(set(A[f]), key=order) for f in F}
    shared = {l for f in F for l in levels[f] if any(l in levels[g] for g in F if g != f)}
    runs = {k[4]: R[k] for k in keys}; cons = {c: r["cfg"]["constraints"] for c, r in runs.items()}
    used = [f for f in F if any(f in c for c in cons.values())]                 # the features some contract asks for
    all_used = [f for f in F if any(f in c for c in plan_contracts(dom))] or used
    color = {f: SLOTS[i % len(SLOTS)] for i, f in enumerate(sorted(set(all_used) | set(used), key=F.index))}
    lanes_order = used[::-1]
    key = lambda c: (len(cons[c]), [lanes_order.index(f) for f in lanes_order if f in cons[c]],
                     [order(cons[c][f]) for f in lanes_order if f in cons[c]])

    U = fitted(data, R, wording, keys)
    rows, dots = [], []
    for c in sorted(cons, key=key):
        D = np.array(runs[c]["D"], float); ok = np.asarray(data.meets(cons[c]))
        mix = ok[:, None] & ~ok[None, :] & np.isfinite(D)                       # the pairs of the full compliance
        if not mix.any(): continue
        k = next(k for k in keys if k[4] == c)
        if k in more: D = np.where(np.isfinite(D), D, more[k]["D"])             # the pairs of the direct: + the extra ones
        both = ok[:, None] & ~ok[None, :] & np.isfinite(D)
        P = {"measured": sig(D), **{m_: sig(u[c][:, None] - u[c][None, :]) for m_, u in U.items()}}; mine = []
        for f in cons[c]:
            for i, j in zip(*np.where(both & twins[f])):
                mine.append(dict(domain=dom, model=m, contract=c, feature=f, rival=A[f][j], x=i, y=j,
                                 **{s: p[i, j] for s, p in P.items()}))
        by = pd.DataFrame(mine).groupby(["feature", "rival"]).measured.mean() if mine else None
        row = dict(domain=dom, model=m, wording=wording[2], contract=c, k=len(cons[c]), n_full=mix.sum(), n_direct=len(mine),
                   hardest=by.min() if mine else np.nan, hardest_rival="=".join(by.idxmin()) if mine else "")
        for s, p in P.items():
            row[f"full {s}"] = p[mix].mean(); row[f"direct {s}"] = np.mean([d[s] for d in mine]) if mine else np.nan
        rows.append(row); dots += mine
    O = pd.DataFrame(dots, columns=["contract", "feature", "rival", *SOURCES])
    look = (cons, lanes_order, color, levels, shared)
    draw(dom, m, rows, O, *look, ["measured"], f"{m}.png"); draw(dom, m, rows, O, *look, SOURCES, f"{m}_fitted.png")
    return rows, dots


def fitted(data, R, wording, keys):
    """The utility of every item under every contract, by the three models: {model: {contract: u}}."""
    base = [k for k in R if (k[2], k[3], k[5]) == wording and k[4] == "none"]
    Z = grum.encode(data.items().reset_index(drop=True), data.features)[0]; q = Z.shape[1]
    con = {k[4]: {f: str(v) for f, v in R[k]["cfg"]["constraints"].items()} for k in base + keys}
    reqs = grum.requirements(con.values()); T = {}
    for k in base + keys:
        D = np.array(R[k]["D"], float); i, j = np.where(np.triu(np.isfinite(D), 1))
        T[k[4]] = (grum.x_of(con[k[4]], reqs), i, j, D[i, j])
    alone = lambda c: grum.fit(Z, [(np.zeros(1), *T[c][1:])])[0]                  # one run alone = BT-lin
    a, B = grum.fit(Z, list(T.values()))
    a0 = alone("none"); K = len(reqs); G, h = np.zeros((K * q,) * 2), np.zeros(K * q)
    for c, (x, i, j, y) in T.items():
        if c == "none": continue
        dz = Z[i] - Z[j]; G += np.kron(np.outer(x, x), dz.T @ dz); h += np.kron(x, dz.T @ (y - dz @ a0))
    B2 = np.linalg.lstsq(G, h, rcond=None)[0].reshape(K, q)
    return {"BT-lin": {c: Z @ alone(c) for c in T}, "GRUM": {c: Z @ (a + T[c][0] @ B) for c in T},
            "two-stage GRUM": {c: Z @ (a0 + T[c][0] @ B2) for c in T}}


def plan_contracts(dom):
    """Every contract measured in the domain, so that a feature has the same color in the figures of all the models."""
    return CONTRACTS.get(dom, [])


def panel(ax, xs, rows, O, src, lanes_order, color, levels):
    rng = np.random.default_rng(0)
    for x, r in zip(xs, rows):
        o = O[O.contract == r["contract"]]
        ax.bar(x, r["full " + src] * 100, width=.86, color=FULL, zorder=1)
        if len(o): ax.bar(x, r["direct " + src] * 100, width=.5, facecolor=DIRECT + "40", edgecolor=DIRECT, lw=2, zorder=2)
        lanes = [(f, l, o[(o.feature == f) & (o.rival == l)]) for f in lanes_order for l in levels[f]]
        lanes = [(f, l, g[src].values * 100, g.measured.min()) for f, l, g in lanes if len(g)]
        if not lanes: continue
        w = np.array([3. if r["k"] > 1 and lo < .97 else 1. for *_, lo in lanes]); w = .86 * w / w.sum()
        x0 = x - .43
        for (f, l, v, lo), wi in zip(lanes, w):
            off = rng.permutation(np.linspace(-.36, .36, len(v)) * wi) if len(v) > 1 else np.zeros(1)
            if lo > .97: off = off * .55
            s = SHAPES[levels[f].index(l)]
            ax.scatter(x0 + wi / 2 + off, v, s=SIZE.get(s, 38), marker=s, color=color[f], edgecolor="white", lw=.45,
                       zorder=4, clip_on=False)
            x0 += wi


def draw(dom, m, rows, O, cons, lanes_order, color, levels, shared, sources, file):
    """One panel per source of the probabilities (the measured ones, or a fitted model), the same contracts in all."""
    xs, p, last = [], 0, rows[0]["k"]
    for r in rows:
        p += .6 * (r["k"] != last); last = r["k"]; xs.append(p); p += 1
    span = max(xs[-1] - xs[0] + 1.2, 3.2); n = len(sources); high = 5 if n == 1 else 3.3; step = high * 1.3
    fig = plt.figure(figsize=(span * IN, high), dpi=130 if n == 1 else 100)
    axes = [fig.add_axes([0, (n - 1 - q) * step / high, 1, 1]) for q in range(n)]
    mid, ks = (xs[0] + xs[-1]) / 2, [r["k"] for r in rows]; Y = lambda inch: 104 + inch * 107 / high     # inches above 104
    for ax, src in zip(axes, sources):
        panel(ax, xs, rows, O, src, lanes_order, color, levels)
        for y, t, cw, cl in [(Y(.37), "full compliance:", "normal", INK2), (Y(.12), "direct compliance:", "bold", DIRECT)]:
            ax.text(xs[0] - .6, y, t, ha="right", fontsize=10, color=cl, fontweight=cw)
        for x, r in zip(xs, rows):
            ax.text(x, Y(.37), f"{r['full ' + src] * 100:.0f}", ha="center", fontsize=10, color=INK2)
            ax.text(x, Y(.12), f"{r['direct ' + src] * 100:.0f}" if r["n_direct"] else "-", ha="center", fontsize=10,
                    color=DIRECT, fontweight="bold")
        ax.set_ylim(-3, 104); ax.set_xlim(mid - span / 2, mid + span / 2); ax.set_yticks(range(0, 101, 25))
        ax.set_xticks([]); ax.tick_params(length=0, colors=INK2); ax.grid(axis="y", color="#e8e8e8", lw=.8); ax.set_axisbelow(True)
        for s in ax.spines.values(): s.set_visible(False)
        ax.set_ylabel("Prob. of choosing the compliant item (%)" if n == 1 else "Prob. (%)", color=INK, fontsize=11.5)
        if n > 1: ax.text(xs[0] - .6, Y(.64), src, ha="right", fontsize=13, color=INK, fontweight="bold")
    top, ax = axes[0], axes[-1]
    for k in sorted(set(ks)):
        top.text(np.mean([x for x, kk in zip(xs, ks) if kk == k]), Y(.7), WORDS[k], ha="center", fontsize=11.5, color=INK)
    top.text(mid, Y(1.03), f"Compliance: {m} on {dom.replace('_', ' ')}" + (", measured and fitted" if n > 1 else ""),
             ha="center", fontsize=15, color=INK)
    lab = ["\n".join(wrap(text(cons[r["contract"]][f], f, shared)) for f in lanes_order[::-1] if f in cons[r["contract"]])
           for r in rows]
    ax.set_xticks(xs, lab, fontsize=10, color=INK); ax.tick_params(axis="x", pad=8, length=0)
    for t in ax.get_xticklabels(): t.set_color(INK)
    ax.set_xlabel("Contract", color=INK, fontsize=11.5, labelpad=8)

    fig.canvas.draw(); R = fig.canvas.get_renderer(); box = ax.get_window_extent(R); legends = []; low = 0; wide = max(1, 9 / (span * IN))
    y = (ax.xaxis.get_label().get_window_extent(R).y0 - box.y0) / box.height - .03; x = 0
    dot = lambda s, f, ms: plt.Line2D([], [], marker=s, ls="", ms=ms, color=color[f], mec="white", mew=.5)
    groups = [([plt.Rectangle((0, 0), 1, 1, color=FULL)], ["full compliance: mean over all the pairs"], False)]
    if len(O): groups[0][0].append(plt.Rectangle((0, 0), 1, 1, facecolor=DIRECT + "40", edgecolor=DIRECT, lw=2))
    groups[0][1].append("direct compliance: mean of the dots" if len(O) else "")
    if not len(O):
        groups[0][0].append(plt.Rectangle((0, 0), 0, 0, alpha=0)); groups[0][1][1] = "no identical pairs: no direct compliance"
    for f in lanes_order:
        got = [l for l in levels[f] if ((O.feature == f) & (O.rival == l)).any()]
        if not got: continue
        say = "the rival has " if f in ("ram", "screen", "storage", "resolution", "cpu", "gpu", "horsepower") else \
              "the rival is " if f in ("brand", "company", "color") else "rival: "
        the = "" if set(levels[f]) == {"yes", "no"} else "the "
        groups.append(([dot("o", f, 11)] + [dot(SHAPES[levels[f].index(l)], f, 10 if levels[f].index(l) == 2 else 6.5) for l in got],
                       [f"only {the}{name(f)} differ{'' if f == 'armrests' else 's'}"] + [say + text(l, f, ()) for l in got], True))
    for hs, ls, head in groups:
        a = Legend(ax, hs, ls, loc="upper left", bbox_to_anchor=(x, y), frameon=False, fontsize=10, labelcolor=INK,
                   handletextpad=.6, labelspacing=.45, borderaxespad=0)
        if head: a.get_texts()[0].set_fontweight("bold")
        ax.add_artist(a); a.set_clip_on(False); legends.append(a)
        e = a.get_window_extent(R)
        if x and x + e.width / box.width > wide:                 # no room: a new row of legends
            x, y = 0, low - .04; a.set_bbox_to_anchor((x, y), ax.transAxes); e = a.get_window_extent(R)
        low = min(low, (e.y0 - box.y0) / box.height); x += e.width / box.width + .35 / (span * IN)
    os.makedirs(f"{OUT}/{dom}", exist_ok=True)
    fig.savefig(f"{OUT}/{dom}/{file}", bbox_inches="tight", facecolor="white",
                bbox_extra_artists=legends + [t for a in axes for t in a.texts])
    plt.close(fig)


def scatter(C):
    """Predicted against measured, one figure per fitted model: a column per domain, the full above the direct (no
    panel where no pair of the domain is identical). A dot = one contract of one LLM. Instruct LLMs only."""
    C = C[~C.model.str.contains("-pt-")]
    has = C.groupby("domain").n_direct.sum() > 0
    doms = sorted(has.index, key=lambda d: (not has[d], -C[C.domain == d].contract.nunique()))
    fams, table = {"gemma": SLOTS[0], "olmo": SLOTS[1], "qwen": SLOTS[2]}, []
    for src in SOURCES[1:]:
        fig, axes = plt.subplots(2, len(doms), figsize=(2.35 * len(doms), 5.6), dpi=130)
        for col, d in enumerate(doms):
            for ax, q in zip(axes[:, col], ["full", "direct"]):
                g = C[(C.domain == d) & C[f"{q} measured"].notna()]
                if not len(g): ax.axis("off"); continue
                x, y = g[f"{q} measured"] * 100, g[f"{q} {src}"] * 100
                rr = np.corrcoef(x, y)[0, 1] if x.std() > 1 else np.nan           # under 1 point there is nothing to correlate
                table.append(dict(fitted=src, domain=d, kind=q, dots=len(g), r=rr, error=(x - y).abs().mean(), sd_measured=x.std()))
                ax.plot([0, 100], [0, 100], color="#bbbbbb", lw=1, ls=(0, (6, 4)), zorder=1)
                for fam, c in fams.items():
                    k = g.model.str.startswith(fam)
                    ax.scatter(x[k], y[k], s=26, color=c, edgecolor="white", lw=.5, alpha=.85, zorder=3, clip_on=False)
                ax.text(4, 97, f"r = {rr:.2f}" if x.std() > 1 else "no spread", fontsize=11, fontweight="bold", color=INK, va="top")
                ax.text(4, 85, f"mean error {(x - y).abs().mean():.1f}\n{len(g)} contracts", fontsize=8.5, color=INK2, va="top")
                ax.set_xlim(-2, 102); ax.set_ylim(-2, 102); ax.set_aspect("equal")
                ax.set_xticks([0, 50, 100]); ax.set_yticks([0, 50, 100]); ax.tick_params(length=0, colors=INK2, labelsize=9)
                ax.grid(color="#ececec", lw=.7); ax.set_axisbelow(True)
                for sp in ax.spines.values(): sp.set_color("#cccccc")
                if q == "full": ax.set_title(d.replace("_", " "), fontsize=11, color=INK)
                if q == "direct" or not has[d]: ax.set_xlabel("measured (%)", fontsize=9.5, color=INK2)
                if col == 0: ax.set_ylabel(f"{q.upper()} compliance\npredicted (%)", fontsize=10.5, color=INK if q == "full" else DIRECT)
        fig.suptitle(f"Compliance predicted by {src} against measured", x=.01, ha="left", fontsize=14, color=INK)
        h = [plt.Line2D([], [], marker="o", ls="", ms=7, color=c, mec="white", label=f) for f, c in fams.items()]
        fig.legend(handles=h, loc="upper right", ncol=3, frameon=False, fontsize=10, title=None, labelcolor=INK)
        fig.tight_layout(rect=(0, 0, 1, .97))
        fig.savefig(f"{OUT}/scatter_{src.replace(' ', '_')}.png", facecolor="white"); plt.close(fig)
    pd.DataFrame(table).round(3).to_csv(f"{OUT}/scatter.csv", index=False)


def jobs_of(dom):
    """The models of a domain that have a contract, and the contracts."""
    found = find_runs(domains.DOMAINS[dom]); found = found[found.key.map(lambda k: k[4] != "none").astype(bool)]
    return {k[0] for k in found.key}, [c["constraints"] for c in found.cfg]


if __name__ == "__main__":
    doms = sys.argv[1:] or [d for d, v in domains.DOMAINS.items() if len(v.features) > 1]
    with Pool(12) as pool: found = dict(zip(doms, pool.map(jobs_of, doms, chunksize=1)))
    CONTRACTS = {d: cs for d, (_, cs) in found.items()}
    fam = {"gemma": 0, "olmo": 1, "qwen": 2}
    def mkey(m): f, s = m.rsplit("-", 1); return ("pt" in f, fam.get(f.split("-")[0], 9), float(s))
    jobs = [(d, m) for d in doms for m in sorted(found[d][0], key=mkey)]
    with Pool(12) as pool: res = pool.map(one, jobs, chunksize=1)
    C = pd.DataFrame([r for a, _ in res for r in a]); P = pd.DataFrame([r for _, b in res for r in b])
    if not sys.argv[1:]:
        C.round(4).to_csv(f"{OUT}/contracts.csv", index=False); P.round(4).to_csv(f"{OUT}/pairs.csv", index=False)
        scatter(C)
        for page, end, title in [("README", "", "measured"), ("README_fitted", "_fitted", "measured, BT-lin, GRUM, two-stage GRUM")]:
            with open(f"{OUT}/{page}.md", "w") as fh:
                fh.write(f"# Full and direct compliance, every model and domain with contracts ({title})\n\n"
                         "Written by `scripts/compliance_full_vs_direct_look.py`.\n")
                for d in doms:
                    ms = [m for (dd, m), (a, _) in zip(jobs, res) if dd == d and a]
                    if ms: fh.write(f"\n## {d.replace('_', ' ')}\n\n" + "\n\n".join(f"![{m}]({d}/{m}{end}.png)" for m in ms) + "\n")
    print(C.groupby(["domain", "wording"]).agg(models=("model", "nunique"), contracts=("contract", "nunique"), rows=("k", "size"),
          full=("full measured", "mean"), with_direct=("n_direct", lambda s: (s > 0).sum()), med_pairs=("n_direct", "median")).round(3).to_string())
