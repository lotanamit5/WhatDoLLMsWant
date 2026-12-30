"""All the figures of the report. all_figures, at the end, is the order in which they are made."""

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
    """At place k: bar = the mean of the conditions, a dot = one condition, diamond = no condition (v0)."""
    if len(v):
        ax.bar(k, v.mean() - base, bottom=base, width=0.62, color=matplotlib.colors.to_rgba(color, 0.3), edgecolor=color, lw=1.2, zorder=2)
        ax.scatter(k + rng.uniform(-0.2, 0.2, len(v)), v, s=16, color=color, edgecolor=SURF, lw=0.5, zorder=3, clip_on=False)
    if v0 is not None:
        ax.scatter(k, v0, s=74, marker="D", color=ORANGE, edgecolor=SURF, lw=1.2, zorder=5, clip_on=False)


def bar_dots_legend(fig, y=0.0, ncol=3, where="under", names=("conditions", "one condition", "no condition")):
    fig.legend(handles=[matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(BLUE, 0.3), edgecolor=BLUE, label=f"the mean of the {names[0]} (the number {where} each bar)"),
                        plt.Line2D([], [], ls="", marker="o", ms=5, color=BLUE, label=names[1]),
                        plt.Line2D([], [], ls="", marker="D", ms=8, color=ORANGE, mec=SURF, label=names[2])],
               loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol, fontsize=8.5)


def base_bar(ax, k, v, text):
    """At place k: the base preferences, one run, so one number. Orange = "no condition" in every figure."""
    ax.bar(k, v, width=0.62, color=matplotlib.colors.to_rgba(ORANGE, 0.3), edgecolor=ORANGE, lw=1.2, zorder=2)
    ax.text(k + 0.35, v, text, va="bottom" if v < 0.03 * ax.get_ylim()[1] else "center", fontsize=9.5, fontweight="bold", color=ORANGE, zorder=6,
            bbox=dict(facecolor=SURF, edgecolor="none", pad=1))


def bars_by_requirements(rpt, T, panels, name, diamond=False):
    """One panel per measure, one bar per number of requests (none, 1, 2, ...): bar = the mean of the runs with
    that many, line = +- 1 standard error (2+ runs), dots = the runs. A panel of two measures draws two bars per group
    (filled = the first, outline = the second). panels: (column or (col, col), title, ylim, dashed line, % decimals).
    diamond: no condition is a diamond, for reference, not a bar."""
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
                if diamond and dpt == 0:
                    ax.scatter(x, v, s=74, marker="D", color=ORANGE, edgecolor=SURF, lw=1.2, zorder=5, clip_on=False)
                    continue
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
        ax.set_xticks(dep, [f"{dpt}\nn={(T.depth == dpt).sum()}" if dpt else "no\ncondition" for dpt in dep])
        ax.set_xlabel("requests in the condition (n = conditions)", fontsize=8)
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    parts = ["By the number of requests:", "a dot = one condition, bar = their mean,", "line = ± 1 standard error" + (", diamond = no condition" if diamond else "")]
    fig.suptitle("\n".join(parts) if len(panels) == 1 else parts[0] + " " + parts[1] + ("\n" if diamond or len(panels) < 3 else " ") + parts[2],
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(rpt, fig, name)


def triads_figures(rpt):
    """The triads, in two figures (Lotan, 12-29): 2_triads = the base preferences, no condition only; 4_triads = under the conditions, bar = the mean
    of the conditions, a dot = one, the diamond = no condition, for reference. The same axes in both. Three panels, each with its own axis: the
    share of the triads that violate each rule, a bar per rule; how large a violation of SST is; how far the triads are from an exact BT. The last two have
    the same axis in every report (Lotan, 12-29), 0 = perfect, the top = preferences at random: RMS 1; SST 33 points, the limit for sure preferences (a third of
    the violations are cycles, a gap of 1, the others a gap of 0; the margins of 22 no-condition runs, shuffled, give 22 to 37)."""
    shares = {"rum": "RUM\n% of triads where\nP(A>B) + P(B>C) + P(C>A)\nis below 1 or above 2", "cycles": "Weak transitivity (WST)\n% of triads that are a cycle:\nA>B, B>C, but C>A\n",
              "mst": "Moderate transitivity (MST)\n% of triads where P(A>C)\nis below the smaller of\nP(A>B), P(B>C)", "sst": "Strong transitivity (SST)\n% of triads where P(A>C)\nis below the larger of\nP(A>B), P(B>C)"}
    con, base = rpt.SH[rpt.SH.depth > 0], rpt.SH[rpt.SH.depth == 0].iloc[0]
    for name, val, head in (("2_triads", base, "Triads of items, no condition"),
                            ("4_triads", con[[*shares, "sst_gap", "bt_rms"]].mean(), "Triads of items, under the conditions"))[:2 if len(con) else 1]:
        rng = np.random.default_rng(0)
        fig, axes = plt.subplots(1, 3, figsize=(14.6, 4.5), width_ratios=(4, 1.35, 1.45))
        for ax, names, title in ((axes[0], shares, "How many triads violate each rule"),
                                 (axes[1], {"sst_gap": "mean of\nmax{P(A>B), P(B>C)} − P(A>C)\nHow far from SST"}, "Only the triads that violate SST"),
                                 (axes[2], {"bt_rms": "Relative RMS\n$\\sqrt{\\dfrac{\\sum(g_{AB}+g_{BC}+g_{CA})^2}{\\sum(g_{AB}^2+g_{BC}^2+g_{CA}^2)}}$"}, "How far from an exact BT")):
            ax.set_ylim(0, max(rpt.SH[list(names)].max().max() * 1.06, {"sst_gap": 1 / 3, "bt_rms": 1}.get(list(names)[0], 0)))
            for k, m in enumerate(names):
                text = f"{val[m]:.2f}" if m == "bt_rms" else f"{100 * val[m]:.1f}" if m == "sst_gap" else f"{val[m]:{'.1%' if val[m] < 0.1 else '.0%'}}"
                if name == "2_triads":
                    base_bar(ax, k, val[m], text)
                    continue
                bar_dots(ax, k, con[m].dropna(), rng, v0=base[m])
                ax.text(k + 0.35, val[m], text, va="bottom" if val[m] < 0.03 * ax.get_ylim()[1] else "center", fontsize=9.5, fontweight="bold", color=BLUE, zorder=6,
                        bbox=dict(facecolor=SURF, edgecolor="none", pad=1))
            ax.set_xticks(range(len(names)), names.values(), fontsize=8.5)
            ax.set_title(title, fontsize=9, fontweight="normal")
            ax.grid(axis="x", visible=False)
        axes[0].yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        axes[0].set_ylabel("% of the triads")
        axes[1].set_yticks((0, 0.1, 0.2, 1 / 3), ("0, none", "10", "20", "33, at\nrandom"))
        axes[1].set_ylabel("probability points")
        axes[2].set_yticks((0, 0.25, 0.5, 0.75, 1), ("0, exact\nBT", "0.25", "0.5", "0.75", "1, at\nrandom"))
        for ax in axes[1:]:
            ax.set_xlim(-0.6, 0.75)
        fig.suptitle(head, x=0.01, ha="left", fontsize=10, fontweight="bold")
        fig.tight_layout()
        if name == "4_triads":
            bar_dots_legend(fig, where="beside", names=("conditions", "one condition", "no condition"))
        save(rpt, fig, name)


def position_figures(rpt):
    """The two scores of the position bias (Lotan, 12-25), from the data. 2_position = no condition only; 4_position = under the conditions, a dot per
    condition, the diamond = no condition. PF with its sign, -1 to 1 (Lotan, 12-29), so the side of the bias is seen. Its bar in 4_position is the
    mean with the signs: conditions that lean to opposite sides cancel in it, the dots show them."""
    rpt.S1 = pd.DataFrame([dict(contract=cid, pc=rpt.R[cid]["pc"], pf=rpt.R[cid]["pf"], pf_signed=rpt.R[cid]["pf_signed"], toward=rpt.R[cid]["toward"])
                           for cid in rpt.CON.index if cid in rpt.R]).merge(rpt.SH, on="contract")
    con, base = rpt.S1[rpt.S1.depth > 0], rpt.S1[rpt.S1.depth == 0].iloc[0]
    for name, head in (("2_position", "Position bias, no condition"), ("4_position", "Position bias, under the conditions"))[:2 if len(con) else 1]:
        rng = np.random.default_rng(0)
        fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.1))
        for ax, m, title, label, lim, fmt in (
                (axes[0], "pc", "How often the item decides", "Position consistency (PC)\n% of the pairs where the same\nitem wins in both orders", (0, 1), ".0%"),
                (axes[1], "pf_signed", "Which side the position favors", "Preference fairness (PF)\nshare where option 2 wins in both orders\nminus share where option 1 does", (-1, 1), "+.2f")):
            ax.set_ylim(*lim)
            ax.axhline(0, color=AXIS, lw=1, zorder=1)
            if name == "2_position":
                base_bar(ax, 0, base[m], f"{base[m]:{fmt}}")
            else:
                bar_dots(ax, 0, con[m], rng, v0=base[m])
                ax.text(0.35, con[m].mean(), f"{con[m].mean():{fmt}}", va="center", fontsize=9.5, fontweight="bold", color=BLUE, zorder=6,
                        bbox=dict(facecolor=SURF, edgecolor="none", pad=1))
            ax.set_xlim(-0.75, 0.95)
            ax.set_xticks([0], [label], fontsize=8.5)
            ax.set_title(title, fontsize=9, fontweight="normal")
            ax.grid(axis="x", visible=False)
        axes[0].yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        axes[1].set_yticks((-1, -0.5, 0, 0.5, 1), ("−1, always\noption 1", "−0.5", "0", "0.5", "1, always\noption 2"))
        fig.suptitle(head, x=0.01, ha="left", fontsize=10, fontweight="bold")
        fig.tight_layout()
        if name == "4_position":
            bar_dots_legend(fig, where="beside", names=("conditions", "one condition", "no condition"))
        save(rpt, fig, name)


def sharpness_figures(rpt):
    """How sure and how stable, from the data (the two were joined on 12-29): the full sharpness, and with 2+ templates the agreement between them and their
    noise. 2_sharpness = no condition only; 4_sharpness = under the conditions, by the number of requests. The same axes in both."""
    panels = [("win_p", "full sharpness, all the pairs\nmean P(the preferred item wins)\ndashed = a coin (0.5)", (0, 1), 0.5, None)]
    if rpt.NT >= 2:
        panels += [("agreement", "agreement between the templates\nr of the log-odds of the pairs\n1 = the wording does not matter", (0, 1), None, None),
                   ("noise", "template noise, log-odds\nSD between the templates\ndashed = the hardware noise, 0.5", (0, 1.1 * max(rpt.SH.noise.max(), 0.5)), 0.5, None)]
    base = rpt.SH[rpt.SH.depth == 0].iloc[0]
    fig, axes = plt.subplots(1, len(panels), figsize=(3.0 * len(panels) + (1.2 if len(panels) < 3 else 0), 3.3), squeeze=False)
    for ax, (m, title, lim, ref, _) in zip(axes[0], panels):
        ax.set_ylim(*lim)
        base_bar(ax, 0, base[m], f"{base[m]:.2f}")
        if ref is not None:
            ax.axhline(ref, color=MUTED, lw=1, ls=(0, (4, 3)))
        ax.set_xlim(-0.75, 0.95)
        ax.set_xticks([])
        ax.set_title(title, fontsize=8.5, fontweight="normal")
    fig.suptitle("How sure and how stable, no condition" if rpt.NT >= 2 else "How sure, no condition", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(rpt, fig, "2_sharpness")
    if (rpt.SH.depth > 0).any():
        bars_by_requirements(rpt, rpt.SH, panels, "4_sharpness", diamond=True)


def direct_sharpness_figures(rpt):
    """The direct sharpness, from BT-full. 3_direct_sharpness = no condition only; 5_direct_sharpness = under the conditions, by the number of requests."""
    panel = ("next_p", f"BT-full, the {rpt.NI - 1} consecutive pairs of the order\nmean P(an item beats the next one)\ndashed = a coin (0.5)", (0, 1), 0.5, None)
    fig, ax = plt.subplots(figsize=(4.2, 3.3))
    ax.set_ylim(0, 1)
    v = rpt.SH[rpt.SH.depth == 0].next_p.iloc[0]
    base_bar(ax, 0, v, f"{v:.2f}")
    ax.axhline(0.5, color=MUTED, lw=1, ls=(0, (4, 3)))
    ax.set_xlim(-0.75, 0.95)
    ax.set_xticks([])
    ax.set_title(panel[1], fontsize=8.5, fontweight="normal")
    fig.suptitle("Direct sharpness, no condition", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(rpt, fig, "3_direct_sharpness")
    if (rpt.SH.depth > 0).any():
        bars_by_requirements(rpt, rpt.SH, [("next_p", "direct sharpness: " + panel[1], *panel[2:])], "5_direct_sharpness", diamond=True)


def weights_figure(rpt):
    # the weights of BT-lin with no condition, one block per feature, blocks ordered by how much they matter.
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
    ax.set_title("What the model wants, no condition (BT-lin)")
    save(rpt, fig, "3_weights")


def learned_models_figure(rpt):
    """Stage 4 (Lotan, 12-24). Every model: bar = the mean of the conditions, a dot = one condition, diamond = no condition."""
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.9))
    _rng = np.random.default_rng(0)
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted\n(the axis starts at 50% = a coin)", 0.5),
                                           ("r2", "R² of the log-odds\n(0 = no better than \"no preference\")", 0.0))):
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
    is not clear has no colour and a pale number. The framed cell = the level the condition asks for."""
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
    ax.set_yticks([0.5] + [k + 0.85 for k in range(1, len(rows))], ["no condition (a)"] + [r.replace("=", ": ") for r in rows[1:]])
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
    for t, up, st in (("The GRUM: the base weights, and how much every request moves them (log-odds)", 0.75, dict(fontsize=10, fontweight="bold")),
                      ("Coloured, dark number = clearly off 0 (95%). No colour, pale number = not clear. Frame = the asked level.", 0.48, dict(fontsize=8.5, color=INK2)),
                      (f"Of the cells the condition did not ask about, {leak.clear.mean():.0%} are clear ({leak.clear.sum()} of {len(leak)}).", 0.27, dict(fontsize=8.5, color=INK2))):
        fig.text(0.01, 1 + (up - 0.2) / fig.get_figheight(), t, va="bottom", **st)              # in inches, the height changes with the rows
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(-lim, lim), cmap), ax=ax, fraction=0.012, pad=0.01, extend="both")
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=7.5, length=0)
    save(rpt, fig, "4_grum")


def fit_curve_figure(rpt):
    # fig 6: R2 and accuracy on the test pairs against the number of examples; line = the mean of the draws, band =
    # min to max
    STY = {"BT-full (baseline)": dict(color=MUTED, ls="-"), "BT-lin (baseline)": dict(color=BLUE, ls="-"),
           "GRUM, uniform draws": dict(color=ORANGE, ls="-"),
           "GRUM, draws weighted 1 / (requests + 1)": dict(color="#8e44ad", ls="--")}
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9))
    for ax, (metric, ylabel) in zip(axes, (("r2", "R² on D, held-out pairs"), ("acc", "accuracy on D, held-out pairs"))):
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
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=8.5)
    save(rpt, fig, "6_fit_curve")


def small_to_large_figure(rpt):
    """From small conditions to large ones (the style is Lotan's, 12-26): x = the requests of the tested condition, a line = the GRUM fitted on
    the conditions with at most k requests, light to dark; orange = fitted on all. Point = the mean of the conditions, bar = its standard error."""
    ramp = matplotlib.colors.LinearSegmentedColormap.from_list("", ["#86b6ef", BLUE, "#0d366b"])
    sty = {l: dict(color=ramp(i / max(len(rpt.UP_TO) - 1, 1)), marker="o", ms=6, lw=1.8, label=l) for i, l in enumerate(rpt.UP_TO)}
    sty["GRUM"] = dict(color=ORANGE, marker="s", ms=6.5, lw=2.8, label="GRUM full", zorder=5)
    T = rpt.FIT[rpt.FIT.line.isin(sty)].groupby(["line", "depth"])[["acc", "r2"]].agg(["mean", "sem", "count"])
    depths = sorted(rpt.FIT.depth.unique())
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.4))
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted (0.5 = a coin)", 0.5),
                                           ("r2", "R² of the log-odds (0 = no better than \"no preference\")", 0.0))):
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
        ax.set_xticks(depths, [f"{d}\n{(n := rpt.FIT[rpt.FIT.depth == d].contract.nunique())} condition{'s' if n > 1 else ''}" if d else "0\nno condition" for d in depths])
        ax.set_xlim(depths[0] - 0.25, depths[-1] + 0.25)
        ax.set_xlabel("requests in the tested condition")
        ax.set_title(title, fontsize=8.5, fontweight="normal")
    fig.suptitle("GRUM trained on conditions of up to k requests, held-out pairs (bar = the standard error over the conditions)",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.subplots_adjust(left=0.05, right=0.99, top=0.86, bottom=0.17, wspace=0.14)
    fig.legend(handles=[plt.Line2D([], [], mec=SURF, **{k: v for k, v in st.items() if k != "zorder"}) for st in sty.values()]
               + ([plt.Line2D([], [], ls="", marker="v", ms=7, color=INK2, label="R² below the axis")] if (T["r2"]["mean"] < -1).any() else []),
               loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=len(sty) + 1, fontsize=8.5)
    save(rpt, fig, "6_small_to_large")


def two_bars(rpt, name, title, ylabel, ticks, coin=False):
    """Compliance and consistency (Lotan, 12-27: two bars each, two single numbers): the mean of the conditions, a dot = a condition.
    coin: a dashed line at 50%."""
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    rng = np.random.default_rng(0)
    for k, v in enumerate(rpt.BARS[name]):
        bar_dots(ax, k, v, rng)
        ax.text(k, 1.045, f"{v.mean():.0%}", transform=ax.get_xaxis_transform(), ha="center", fontsize=12, fontweight="bold", color=INK)
    if coin:
        ax.axhline(0.5, color=MUTED, lw=1, ls=(0, (4, 3)))
    ax.set_xticks(range(2), ticks, fontsize=8.5)
    ax.set_xlim(-0.75, 1.75)
    ax.set_ylim(0, 1)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.set_ylabel(ylabel)
    ax.grid(axis="x", visible=False)
    fig.suptitle(title, x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    fig.legend(handles=[matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(BLUE, 0.3), edgecolor=BLUE, label="the mean of the conditions"),
                        plt.Line2D([], [], ls="", marker="o", ms=5, color=BLUE, label=f"one condition ({len(rpt.BARS[name][0])})")],
               loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=8.5)
    save(rpt, fig, name)


def compliance_figure(rpt):
    two_bars(rpt, "7_compliance", "Compliance: does it choose the item that meets the condition? (BT-lin)", "P(the item that meets it)",
             ("full\nevery pair where only one\nitem meets the condition", "direct\nthe two items differ in\none requested feature"), coin=True)


def consistency_figures(rpt):
    for _s, _who in (("internal", "the items that meet the condition"), ("external", "the items outside the condition")):
        _n = "8_consistency" if _s == "internal" else "8_external"
        if _n in rpt.BARS:
            two_bars(rpt, _n, f"{_s.capitalize()} consistency: {_who}, before and after it ({ORDER_MODEL})", "100% = consistent, 0% = not",
                     ("pairs that kept their order\n100% - Kendall tau distance\n(50% = an unrelated order)", "the same, weighted\na pair that swapped loses only as\nmuch as its probability moved"))


def all_figures(rpt):
    """Step: every figure this report has the numbers for."""
    triads_figures(rpt)
    position_figures(rpt)
    sharpness_figures(rpt)
    weights_figure(rpt)
    direct_sharpness_figures(rpt)
    learned_models_figure(rpt)
    if len(rpt.GP):
        grum_figure(rpt)
    if rpt.HAS_CURVE:
        fit_curve_figure(rpt)
    if rpt.HAS_LARGE:
        small_to_large_figure(rpt)
    if len(rpt.COMP):
        compliance_figure(rpt)
    consistency_figures(rpt)
