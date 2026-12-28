"""All the figures of the report. all_figures, at the end, is the order in which they are made."""
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

from reports.helpers.consistency import ORDER_MODEL


INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False, "lines.linewidth": 2})


def save(rpt, fig, name):
    fig.savefig(f"{rpt.OUT}/figs/{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    rpt.FIGS.append(name)


def bar_dots(ax, k, v, rng, base=0.0, v0=None, color=BLUE):
    """At place k: bar = the mean of the contracts, a dot = one contract, diamond = no contract (v0)."""
    if len(v):
        ax.bar(k, v.mean() - base, bottom=base, width=0.62, color=matplotlib.colors.to_rgba(color, 0.3), edgecolor=color, lw=1.2, zorder=2)
        ax.scatter(k + rng.uniform(-0.2, 0.2, len(v)), v, s=16, color=color, edgecolor=SURF, lw=0.5, zorder=3, clip_on=False)
    if v0 is not None:
        ax.scatter(k, v0, s=74, marker="D", color=ORANGE, edgecolor=SURF, lw=1.2, zorder=5, clip_on=False)


def bar_dots_legend(fig, y=0.0, ncol=3):
    fig.legend(handles=[matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(BLUE, 0.3), edgecolor=BLUE, label="the mean of the contracts (the number under each bar)"),
                        plt.Line2D([], [], ls="", marker="o", ms=5, color=BLUE, label="one contract"),
                        plt.Line2D([], [], ls="", marker="D", ms=8, color=ORANGE, mec=SURF, label="no contract")],
               loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol, fontsize=8.5)


def bars_by_requirements(rpt, T, panels, name):
    """One panel per measure, one bar per number of requirements (none, 1, 2, ...): bar = the mean of the runs with
    that many, line = +- 1 standard error (2+ runs), dots = the runs. A panel of two measures draws two bars per group
    (filled = the first, outline = the second). panels: (column or (col, col), title, ylim, dashed line, % decimals)."""
    dep = sorted(T.depth.unique())
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, len(panels), figsize=(3.0 * len(panels) + (1.2 if len(panels) < 3 else 0), 3.3), squeeze=False)
    for ax, (m, title, lim, ref, pct) in zip(axes[0], panels):
        ms = m if isinstance(m, tuple) else (m,)
        w = 0.8 / len(ms)
        for k, mm in enumerate(ms):
            for dpt in dep:
                v = T.loc[T.depth == dpt, mm].dropna()
                if v.empty:
                    continue
                col, x = (ORANGE if dpt == 0 else BLUE), dpt + (k - (len(ms) - 1) / 2) * w
                ax.bar(x, v.mean(), width=w - 0.06, color=matplotlib.colors.to_rgba(col, 0.3) if k == 0 else SURF,
                       edgecolor=col, lw=1.2, zorder=2)
                if len(v) >= 2:
                    ax.errorbar(x, v.mean(), yerr=v.std(ddof=1) / np.sqrt(len(v)), color=INK2, lw=1.2, capsize=3, zorder=4)
                ax.scatter(x + rng.uniform(-w / 4, w / 4, len(v)), v, s=14, color=col, edgecolor=SURF, lw=0.5, zorder=3)
        if ref is not None:
            ax.axhline(ref, color=MUTED, lw=1, ls=(0, (4, 3)))
        if lim:
            ax.set_ylim(*lim)
        if pct is not None:
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=pct))
        ax.set_xticks(dep, [f"{dpt}\nn={(T.depth == dpt).sum()}" if dpt else "none" for dpt in dep])
        ax.set_xlabel("requirements in the contract (n = contracts)", fontsize=8)
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    fig.suptitle("By the number of requirements: a dot = one contract, bar = their mean," + ("\n" if len(panels) < 3 else " ")
                 + "line = ± 1 standard error",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(rpt, fig, name)


def triads_figure(rpt):
    """Stages 1 to 3 (Lotan, 12-26: one figure, a bar per condition, not by the number of requirements; RUM on the left, BT on the right)."""
    names = {"rum": "random utility (RUM)\nP(A>B) + P(B>C)\n+ P(C>A) ≤ 2", "cycles": "weak transitivity\nno cycle\nA>B>C>A",
             "mst": "moderate transitivity\nP(A>C) ≥ min of\nP(A>B), P(B>C)", "sst": "strong transitivity\nP(A>C) ≥ max of\nP(A>B), P(B>C)",
             "not_bt": "exact BT, beyond noise\nthe three log-odds\nadd up to 0"}
    fig, ax = plt.subplots(figsize=(9.6, 4.1))
    rng, con, base = np.random.default_rng(0), rpt.SH[rpt.SH.depth > 0], rpt.SH[rpt.SH.depth == 0].iloc[0]
    for k, m in enumerate(names):
        bar_dots(ax, k, con[m].dropna(), rng, v0=base[m])
    val = {m: con[m].mean() if len(con) else base[m] for m in names}
    ax.set_xticks(range(len(names)), [f"{t}\n{val[m]:{'.1%' if val[m] < 0.1 else '.0%'}}" for m, t in names.items()], fontsize=8.5)
    ax.set_ylim(0, min(1, rpt.SH[list(names)].max().max() * 1.06))
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.set_ylabel("% of the triads that violate it")
    ax.grid(axis="x", visible=False)
    fig.suptitle("Triads of items that violate each condition", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    bar_dots_legend(fig)
    save(rpt, fig, "1_triads")


def sharpness_figure(rpt):
    """Stage 1: the full and the direct sharpness."""
    rpt.S1 = pd.DataFrame([dict(contract=cid, pc=rpt.R[cid]["pc"], pf=rpt.R[cid]["pf"], toward=rpt.R[cid]["toward"])
                           for cid in rpt.CON.index if cid in rpt.R]).merge(rpt.SH, on="contract")
    bars_by_requirements(rpt, rpt.S1, [("win_p", "full sharpness: the data, all the pairs\nmean P(the preferred item wins), dashed = a coin (0.5)", (0, 1), 0.5, None),
                                       ("next_p", f"direct sharpness: BT-full, the {rpt.NI - 1} consecutive pairs\nmean P(an item beats the next one), dashed = a coin (0.5)", (0, 1), 0.5, None)], "1_sharpness")


def position_figure(rpt):
    """Stage 1 (Lotan, 12-25): the two scores of the position bias, a dot per contract, the no-contract run marked."""
    fig, ax = plt.subplots(figsize=(6.9, 3.9))
    rng, con, base = np.random.default_rng(0), rpt.S1[rpt.S1.depth > 0], rpt.S1[rpt.S1.depth == 0].iloc[0]
    for k, m in ((0, "pc"), (1.25, "pf")):
        bar_dots(ax, k, con[m], rng, v0=base[m])
        ax.text(k + 0.36, base[m], f"no contract: {base[m]:.2f}", va="center", fontsize=8.5, color=INK2)
    ax.set_ylim(0, 1)
    ax.set_xlim(-0.55, 2.15)
    ax.set_xticks((0, 1.25), [f"{t}{f'{chr(10)}{con[m].mean():.2f}' if len(con) else ''}" for m, t in (("pc", "PC, position consistency\n1 = no position bias"),
                                                                                                    ("pf", "|PF|, preference fairness\n0 = no position bias"))])
    ax.grid(axis="x", visible=False)
    side = rpt.S1.toward.value_counts().sort_index()
    ax.set_title("PC: the same item wins in both orders, share of the pairs\n|PF|: how much one option is preferred (runs toward "
                 + ", ".join(f"{t}: {n}" for t, n in side.items()) + ")", fontsize=8.5, fontweight="normal")
    fig.suptitle("Position bias", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    bar_dots_legend(fig)
    save(rpt, fig, "1_position")


def weights_figure(rpt):
    # fig 2: the weights with no contract, one block per feature, blocks ordered by how much they matter.
    # The pos. bias gamma is measured in the same space, so it is one more bar, placed by its size |gamma|.
    g = rpt.none["gamma"]
    blocks = [(f"{f}\nrange {rpt.ranges[f]:.1f}", rpt.none["w"][f], rpt.ranges[f], BLUE) for f in rpt.LEVELS]
    blocks.append((f"γ = {g:+.1f}", {"pos. bias": g}, abs(g), ORANGE))
    blocks.sort(key=lambda bl: -bl[2])
    if rpt.NUMS:                                     # the numbers go first: the weight the fit learned, one bar per number
        lab = {r.feature: r.feature + (" (log)" if r.kind == "log" else "") for _, r in rpt.NUMTAB.iterrows()}
        head = [("the numbers:\nweight for one\nsd more", {lab[r.feature]: r.slope for _, r in rpt.NUMTAB.iterrows()}, 0, BLUE)]
        flags = {f"{r.feature}: no value": r.no_value for _, r in rpt.NUMTAB.iterrows() if r.n_no_value}
        blocks = head + ([("an item with\nno value", flags, 0, BLUE)] if flags else []) + blocks
    fig, ax = plt.subplots(figsize=(7.2, 0.24 * sum(len(bl[1]) for bl in blocks) + 0.45 * len(blocks) + 0.6))
    y, ticks, names = 0, [], []
    for name, w, rng, col in blocks:
        for lvl, v in sorted(w.items(), key=lambda kv: -kv[1]):
            ax.barh(y, v, height=0.62, color=col)
            ticks.append(y)
            names.append(lvl)
            y += 1
        ax.text(1.01, y - len(w) / 2 - 0.5, name, transform=ax.get_yaxis_transform(),
                va="center", color=INK2, fontsize=8)
        y += 0.9
    ax.set_yticks(ticks, names)
    ax.invert_yaxis()
    ax.axvline(0, color=AXIS, lw=1)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("weight (log-odds), 0 = the average level of the feature"
                  + ("\na number: the change in the score for one standard deviation more of it" if rpt.NUMS else ""))
    ax.set_title("What the model wants with no contract")
    save(rpt, fig, "4_weights")


def no_r2(ax):
    """The R2 half of a figure, for a model that gave only text: its exact log-odds are not known (grum.metrics)."""
    ax.axis("off")
    ax.text(0.5, 0.5, "R²: not measured\n(text answers, the exact log-odds are not known)", ha="center", va="center", fontsize=9, color=INK2, transform=ax.transAxes)


def learned_models_figure(rpt):
    """Stage 4 (Lotan, 12-24). Every model: bar = the mean of the contracts, a dot = one contract, diamond = no contract."""
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.9))
    _rng = np.random.default_rng(0)
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted\n(the axis starts at 50% = a coin)", 0.5),
                                           ("r2", "R² of the log-odds\n(0 = no better than \"no preference\")", 0.0))):
        if m == "r2" and rpt.TEXT:
            no_r2(ax)
            continue
        for k, line in enumerate(rpt.MODELS):
            g = rpt.FIT[rpt.FIT.line == line]
            v, v0 = g.loc[g.depth > 0, m], g.loc[g.contract == "none", m].iloc[0]
            bar_dots(ax, k, v, _rng, base, v0)
        ax.set_ylim(min(base, rpt.FIT[rpt.FIT.line.isin(rpt.MODELS)][m].min() - 0.04), 1)
        if m == "acc":
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        ax.axhline(base, color=AXIS, lw=1)
        ax.set_xticks(range(len(rpt.MODELS)), [f"{l}\n" + (f"{rpt.FIT[(rpt.FIT.line == l) & (rpt.FIT.depth > 0)][m].mean():{'.0%' if m == 'acc' else '.2f'}}"
                                                           if len(rpt.R) > 1 else "") for l in rpt.MODELS])
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    fig.suptitle("How well each learned model predicts the held-out pairs (20%)", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    bar_dots_legend(fig)
    save(rpt, fig, "4_learned_models")


def grum_figure(rpt):
    """Stage 4 (Lotan, 12-25): the parameters of the GRUM. A coloured cell with a dark number = its 95% interval is off 0; a cell that
    is not clear has no colour and a pale number. The framed cell = the level the contract asks for."""
    cols, x, gap = [], 0.0, 0.35
    for f in rpt.FEATS:                                                           # inside a feature: by the base weight
        g = rpt.GP[(rpt.GP.row == "none") & (rpt.GP.feature == f)].sort_values("est", ascending=False)
        cols += [(f, l, x + k) for k, l in enumerate(g.level)]
        x += len(g) + gap
    rows = ["none"] + sorted(rpt.REQS, key=lambda r: rpt.FEATS.index(r.split("=")[0]))
    at = rpt.GP.set_index(["row", "feature", "level"])
    lim = rpt.GP[rpt.GP.kind.isin(("base", "leakage"))].est.abs().quantile(0.97)      # the asked cells are far larger: the end of the scale
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("w", [ORANGE, "#f3e3da", "#eeedea", "#dbe5f0", BLUE])
    fig, ax = plt.subplots(figsize=(0.37 * x + 1.6, 0.27 * len(rows) + 1.5))
    for k, r in enumerate(rows):
        y = k + (0.35 if k else 0)
        for f, l, cx in cols:
            c = at.loc[(r, f, l)]
            ax.add_patch(plt.Rectangle((cx, y), 1, 1, facecolor=cmap(0.5 + 0.5 * np.clip(c.est / lim, -1, 1)) if c.clear else SURF, edgecolor=GRID if not c.clear else SURF, lw=0.6, zorder=1))
            ax.text(cx + 0.5, y + 0.52, f"{c.est:.1f}".replace("-", "−").replace("−0.0", "0.0"), ha="center", va="center", fontsize=6.6,
                    color=INK if c.clear else "#b4b2aa", zorder=3)
            if c.kind == "asked":
                ax.add_patch(plt.Rectangle((cx, y), 1, 1, facecolor="none", edgecolor=INK, lw=1.5, zorder=4))
    ax.set_xlim(-0.05, x - gap + 0.05)
    ax.set_ylim(len(rows) + 0.4, -0.05)
    ax.set_yticks([0.5] + [k + 0.85 for k in range(1, len(rows))], ["no contract (a)"] + [r.replace("=", ": ") for r in rows[1:]])
    ax.set_xticks([cx + 0.5 for *_, cx in cols], [f if l == "slope" else l for f, l, _ in cols], rotation=60, ha="right", rotation_mode="anchor", fontsize=8)
    for f in rpt.LEVELS:
        cx = [c for g, _, c in cols if g == f]
        ax.text((cx[0] + cx[-1] + 1) / 2, -0.25, f, ha="center", va="bottom", fontsize=8, color=INK2, fontweight="bold")
    ax.grid(False)
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    leak = rpt.GP[rpt.GP.kind == "leakage"]
    fig.tight_layout()
    for t, up, st in (("The GRUM: the base weights, and how much every requirement moves them (log-odds)", 0.75, dict(fontsize=10, fontweight="bold")),
                      ("Coloured, dark number = clearly off 0 (95%). No colour, pale number = not clear. Frame = the asked level.", 0.48, dict(fontsize=8.5, color=INK2)),
                      (f"Of the cells the contract did not ask about, {leak.clear.mean():.0%} are clear ({leak.clear.sum()} of {len(leak)}).", 0.27, dict(fontsize=8.5, color=INK2))):
        fig.text(0.01, 1 + (up - 0.2) / fig.get_figheight(), t, va="bottom", **st)              # in inches, the height changes with the rows
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(-lim, lim), cmap), ax=ax, fraction=0.012, pad=0.01, extend="both")
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=7.5, length=0)
    save(rpt, fig, "4_grum")


def templates_figure(rpt):
    """Stage 5: robustness."""
    bars_by_requirements(rpt, rpt.SH, [("agreement", "agreement\nr of D between the templates", (0, 1), None, None),
                                       ("noise", "template noise, SD of D (log-odds)\ndashed = the hardware noise, 0.5", None, 0.5, None)], "5_templates")


def fit_curve_figure(rpt):
    # fig 6: R2 and accuracy on the test pairs against the number of examples; line = the mean of the draws, band =
    # min to max
    STY = {"BT-full (baseline)": dict(color=MUTED, ls="-"), "BT-lin (baseline)": dict(color=BLUE, ls="-"),
           "GRUM, uniform draws": dict(color=ORANGE, ls="-"),
           "GRUM, draws weighted 1 / (requirements + 1)": dict(color="#8e44ad", ls="--")}
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9))
    for ax, (metric, ylabel) in zip(axes, (("r2", "R² on D, held-out pairs"), ("acc", "accuracy on D, held-out pairs"))):
        if metric == "r2" and rpt.TEXT:
            no_r2(ax)
            continue
        for _l, _st in STY.items():
            _g = rpt.CURVE[rpt.CURVE.line == _l].groupby("n")[metric]
            ax.plot(_g.mean().index, _g.mean().values, marker="o", ms=4, label=_l, **_st)
            ax.fill_between(_g.min().index, _g.min().values, _g.max().values, color=_st["color"], alpha=0.12, lw=0)
        ax.set_xscale("log")
        ax.set_xlabel("examples (pairs × runs)")
        ax.set_ylabel(ylabel)
        _lo = rpt.CURVE.groupby(["line", "n"])[metric].mean().min()
        ax.set_ylim(max(-0.2, _lo - 0.05) if metric == "r2" else max(0.45, _lo - 0.03), 1)
    axes[0].set_title("How well the models fit, as they get more examples")
    fig.tight_layout()
    fig.legend(*axes[1].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=8.5)
    save(rpt, fig, "6_fit_curve")


def small_to_large_figure(rpt):
    """From small contracts to large ones (the style is Lotan's, 12-26): x = the requirements of the tested contract, a line = the GRUM fitted on
    the contracts with at most k requirements, light to dark; orange = fitted on all. Point = the mean of the contracts, bar = its standard error."""
    ramp = matplotlib.colors.LinearSegmentedColormap.from_list("", ["#86b6ef", BLUE, "#0d366b"])
    sty = {l: dict(color=ramp(i / max(len(rpt.UP_TO) - 1, 1)), marker="o", ms=6, lw=1.8, label=l) for i, l in enumerate(rpt.UP_TO)}
    sty["GRUM"] = dict(color=ORANGE, marker="s", ms=6.5, lw=2.8, label="GRUM full", zorder=5)
    T = rpt.FIT[rpt.FIT.line.isin(sty)].groupby(["line", "depth"])[["acc", "r2"]].agg(["mean", "sem", "count"])
    depths = sorted(rpt.FIT.depth.unique())
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.4))
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted (0.5 = a coin)", 0.5),
                                           ("r2", "R² of the log-odds (0 = no better than \"no preference\")", 0.0))):
        if m == "r2" and rpt.TEXT:
            no_r2(ax)
            continue
        low = (T[m]["mean"] - T[m]["sem"].fillna(0)).min()
        lo = max(min(base, low) - 0.05, 0 if m == "acc" else -1)                 # a mean below the axis: a triangle on its edge
        for i, (line, st) in enumerate(sty.items()):
            y, e = T.loc[line][m]["mean"].reindex(depths).values, T.loc[line][m]["sem"].reindex(depths).fillna(0).values
            px, out = np.array(depths) + 0.03 * (i - (len(sty) - 1) / 2), y < lo
            end = np.argmax(out) + 1 if out.any() else len(y)                    # the line stops where it leaves the axis
            ax.plot(px[:end], np.maximum(y, lo)[:end], color=st["color"], lw=st["lw"], zorder=st.get("zorder", 2))
            ax.errorbar(px[~out], y[~out], yerr=np.where(e == 0, np.nan, e)[~out], ls="", capsize=2.5, elinewidth=1.1, mec=SURF, mew=0.8,
                        color=st["color"], marker=st["marker"], ms=st["ms"], zorder=st.get("zorder", 2) + 1)
            ax.plot(px[out], np.full(out.sum(), lo), ls="", marker="v", ms=8, color=st["color"], mec=SURF, mew=0.8, clip_on=False, zorder=7)
        ax.set_ylim(lo, 1)
        ax.axhline(base, color=AXIS, lw=1, zorder=1)
        ax.set_xticks(depths, [f"{d}\n{(n := rpt.FIT[rpt.FIT.depth == d].contract.nunique())} contract{'s' if n > 1 else ''}" if d else "0\nno contract" for d in depths])
        ax.set_xlim(depths[0] - 0.25, depths[-1] + 0.25)
        ax.set_xlabel("requirements in the tested contract")
        ax.set_title(title, fontsize=8.5, fontweight="normal")
    fig.suptitle("GRUM trained on contracts of up to k requirements, held-out pairs (bar = the standard error over the contracts)",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.subplots_adjust(left=0.05, right=0.99, top=0.86, bottom=0.17, wspace=0.14)
    fig.legend(handles=[plt.Line2D([], [], mec=SURF, **{k: v for k, v in st.items() if k != "zorder"}) for st in sty.values()]
               + ([plt.Line2D([], [], ls="", marker="v", ms=7, color=INK2, label="R² below the axis")] if (T["r2"]["mean"] < -1).any() else []),
               loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=len(sty) + 1, fontsize=8.5)
    save(rpt, fig, "6_small_to_large")


def three_bars(rpt, name, title, ylabel, ticks, third, coin=False):
    """Compliance and consistency (Lotan, 12-27: exactly three bars each, so each is three single numbers): the first two = the mean of
    the contracts, a dot = a contract; the third = the one extreme value, with its name. coin: a dashed line at 50%."""
    first, second, one, who = rpt.THREE[name]
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    rng = np.random.default_rng(0)
    for k, v in enumerate((first, second)):
        bar_dots(ax, k, v, rng)
    ax.bar(2, one, width=0.62, color=matplotlib.colors.to_rgba(INK2, 0.3), edgecolor=INK2, lw=1.2, zorder=2)
    if coin:
        ax.axhline(0.5, color=MUTED, lw=1, ls=(0, (4, 3)))
    val = [f"{v:.0%}" for v in (first.mean(), second.mean(), one)]
    ax.set_xticks(range(3), [*ticks[:2], "\n".join([ticks[2], *(textwrap.fill(w, 30) for w in who.split("\n"))])], fontsize=8.5)
    for k, t in enumerate(val):
        ax.text(k, 1.045, t, transform=ax.get_xaxis_transform(), ha="center", fontsize=12, fontweight="bold", color=INK)
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(0, 1)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.set_ylabel(ylabel)
    ax.grid(axis="x", visible=False)
    fig.suptitle(title, x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    patch = lambda c, l: matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(c, 0.3), edgecolor=c, label=l)
    fig.legend(handles=[patch(BLUE, "the mean of the contracts"), plt.Line2D([], [], ls="", marker="o", ms=5, color=BLUE, label=f"one contract ({len(first)})"),
                        patch(INK2, third)],
               loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=8.5)
    save(rpt, fig, name)


def compliance_figure(rpt):
    three_bars(rpt, "7_compliance", "Compliance: does it choose the item that meets the contract?", "P(the item that meets it)",
               ("full (BT-lin)\nevery pair where only one\nitem meets the contract", "direct (BT-lin)\nthe two items differ in\none required feature",
                f"hardest rival ({'the data' if rpt.LOW_DATA else 'BT-lin'})"),
               "the single lowest value", coin=True)


def consistency_figures(rpt):
    for _s, _who in (("internal", "the items that meet the contract"), ("external", "the items outside the contract")):
        _n = "8_consistency" if _s == "internal" else "8_external"
        if _n in rpt.THREE:
            three_bars(rpt, _n, f"{_s.capitalize()} consistency: {_who}, before and after it ({ORDER_MODEL})", "100% = consistent, 0% = not",
                       ("pairs that kept their order\n100% - Kendall tau distance\n(50% = an unrelated order)", "the same, weighted\na pair that swapped loses only as\nmuch as its probability moved",
                        "the pair that moved the most"), "the single lowest value")


def all_figures(rpt):
    """Step: every figure this report has the numbers for."""
    triads_figure(rpt)
    sharpness_figure(rpt)
    position_figure(rpt)
    weights_figure(rpt)
    learned_models_figure(rpt)
    if len(rpt.GP):
        grum_figure(rpt)
    if rpt.NT >= 2:
        templates_figure(rpt)
    if rpt.HAS_CURVE:
        fit_curve_figure(rpt)
    if rpt.HAS_LARGE:
        small_to_large_figure(rpt)
    if len(rpt.COMP):
        compliance_figure(rpt)
    consistency_figures(rpt)
