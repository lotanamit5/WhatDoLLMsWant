"""The pages: report_text.md (the text with every number, for agents) and report.md (the figures alone, for Lotan). A section = a function that
gives its lines; a line "@@6a" opens a part, write_text puts the parts in the order of PAGE."""
import os
import sys

import numpy as np
import pandas as pd

from reports.helpers.common import MIN_LEVEL_ITEMS, short
from reports.helpers.consistency import DATA, MIN_SWAP_PAIRS, ORDER_MODEL
from reports.helpers.models import CURVE_DRAWS, LINES


STATES = ("done", "running", "stopped", "broken", "missing")


# the order of the paper (Lotan, 2026-12-24): part A = the coherency metrics, stages 1 to 5; part B = conditional preferences.
# Stages 1 to 3 share one figure, the triads.
PAGE = [("1", "Stages 1 to 3. Revealed preferences, random utility, model class", "A. Does it have coherent preferences?"), ("4", "Stage 4. The learned model", ""),
        ("5", "Stage 5. Robustness", ""), ("6", "6. One model for all the contracts", "B. Preferences under a contract"),
        ("7", "7. Compliance", ""), ("8", "8. Consistency", "")]
FIG_ORDER = ["1_triads", "1_position", "1_sharpness", "4_weights", "4_learned_models", "4_grum", "5_templates", "6_fit_curve", "6_small_to_large", "7_compliance", "8_consistency", "8_external"]


def percent(v, d=1):
    return "" if pd.isna(v) else f"{v:.{d}%}"


def summary_rows(rpt):
    """rpt.summary = the rows of "the short answer"."""
    rpt.summary = [
        ("1", "Chooses by the item, not by its place in the prompt (revealed)", rpt.none["pc"],
         f"position consistency PC {rpt.none['pc']:.2f} (1 = no bias), preference fairness \\|PF\\| {rpt.none['pf']:.2f} (0 = no bias), toward {rpt.none['toward']}",
         f"push to option {'1' if rpt.none['gamma'] > 0 else '2'}: {abs(rpt.none['gamma']):.1f} log-odds, "
         f"against a typical preference of {np.median(rpt.abs_d):.1f}"),
        ("4", "Its preferences are a sum of feature weights (learned model)", rpt.none["acc_feat"],
         f"the weights predict the preferred item in {rpt.none['acc_feat']:.0%} of the pairs",
         f"one free score per item {'does no better' if rpt.none['acc_full'] - rpt.none['acc_feat'] < 0.02 else 'does better'}: {rpt.none['acc_full']:.0%}"),
    ]
    if len(rpt.COMP):
        COMP_WHAT = (f"in the learned model: full {rpt.COMP.strong_after.mean():.0%} ({rpt.COMP.strong_before.mean():.0%} with no contract), "
                     f"direct {rpt.COMP.weak_after.mean():.0%} ({rpt.COMP.weak_before.mean():.0%})")
        COMP_HOW = f"the hardest rival of all, {'in the data' if rpt.LOW_DATA else 'in the learned model'}: " + rpt.LOW_WHO.replace("\n", " ") + f", {rpt.LOW:.0%} ({rpt.LOW_FROM})"
    KEEPS = []
    for _s, _t in rpt.SIDES.items():
        _km = _t.groupby("line")[["kept", "kept_w"]].mean()
        _f, _d, _l, _w0 = rpt.THREE["8_consistency" if _s == "internal" else "8_external"]
        KEEPS.append(("8", f"Keeps the order of the items that {'' if _s == 'internal' else 'do not '}meet the contract", _f.mean(),
                      f"{_f.mean():.0%} of their pairs keep their order in the learned model ({ORDER_MODEL}), weighted by probability {_d.mean():.0%}; in the data "
                      f"{_km.kept[DATA]:.0%}, weighted {_km.kept_w[DATA]:.0%}", "the pair that moved the most: " + _w0.replace("\n", ", ")))
    if rpt.HAS_CON:
        rpt.summary += [
            ("7", "Complies with the contract", rpt.COMP.strong_after.mean(), COMP_WHAT, COMP_HOW),
        ]

    if rpt.HAS_DIR:
        rpt.summary += [
            ("7", "Complies with the contract", rpt.COMP.strong_after.mean(), COMP_WHAT, COMP_HOW),
        ]
    if rpt.HAS_LARGE:
        _big = rpt.FIT[rpt.FIT.depth >= 2].groupby("line").acc.mean()
        _by = rpt.FIT[(rpt.FIT.depth >= 2) & (rpt.FIT.line == "GRUM_1")].groupby("depth").acc.mean()
        rpt.summary.append(("6", "Small contracts predict large ones", _big["GRUM_1"],
                            f"a GRUM that saw 0 or 1 requirement predicts the preferred item in {_big['GRUM_1']:.0%} of the pairs of the larger contracts "
                            f"(the no-contract weights alone {_big['GRUM_0']:.0%}, a GRUM that saw all the contracts {_big['GRUM']:.0%})",
                            f"lowest: {_by.idxmin()} requirements, {_by.min():.0%}"))

    rpt.summary += KEEPS


def dataset(rpt):
    """rpt.DATASET = the three lines about the items, the pairs and the runs, at the top of both pages and of the PDF."""
    _np = [int(np.isfinite(c["D"][rpt.TU, rpt.TJ]).sum()) for c in rpt.R.values()]
    _lo, _hi, _every = min(_np), max(_np), rpt.NI * (rpt.NI - 1) // 2
    _nr = len(rpt.R) - 1
    rpt.DATASET = [f"- **Items:** {rpt.NI}, each with {len(rpt.FEATS)} feature{'s' if len(rpt.FEATS) > 1 else ''}: " + ", ".join(
                   f"{f} ({'a number' if k in ('number', 'log') else f'{rpt.ITEMS[f].nunique()} levels'})" for f, k in rpt.data.features.items()),
                   f"- **Pairs measured:** " + (f"all {_every:,}" if _lo == _hi == _every else
                                                f"{_lo:,} of the {_every:,} ({_lo / _every:.0%})" if _lo == _hi else
                                                f"{_lo:,} to {'all ' if _hi == _every else ''}{_hi:,}" + ("" if _hi == _every else f" of the {_every:,}"))
                   + f" per run, each in both orders × {rpt.NT} question template{'s' if rpt.NT > 1 else ''}",
                   f"- **Runs:** {len(rpt.R)}: no contract" + (f" + {_nr} contract{'s' if _nr > 1 else ''} (up to {rpt.CON.depth.max()} "
                   f"requirements)" if _nr else "") + f"; {sum(len(c['d']) for c in rpt.R.values()):,} prompts in all"]
    if rpt.TEXT:
        _k = np.mean([c["W"].sum() / len(c["d"]) for c in rpt.R.values()])
        rpt.DATASET.append(f"- **Answers:** text, {_k:.3g} clear answers per prompt; every model is fitted on the choices themselves (classic Bradley-Terry), so there is no R². "
                           f"The numbers read from the data itself (win rates, full sharpness, \"in the data\") cannot be above {(2 * _k + 1) / (2 * _k + 2):.2f}: with few answers trust the learned models")


def head(rpt):
    L = [f"# {rpt.DOMAIN} × {rpt.MODEL}", ""] + rpt.DATASET + ["",
         (f"Every prompt starts with: *\"{rpt.none['prompt']}\"*" if rpt.none["prompt"] else "No sentence before the question."), "",
         f"The setting of this report: rep `{rpt.REP}`, frame `{rpt.FRAME}`, prompter `{rpt.PROMPTER}`."
         + (f" The model has runs in {len(rpt.SETTINGS) - 1} more." if len(rpt.SETTINGS) > 1 else ""), "",
         f"**Runs of the plan:** wanted {len(rpt.wanted)} | " + " | ".join(f"{st} {rpt.n_state.get(st, 0)}" for st in STATES)
         + f". **In this report:** {len(rpt.R)} run{'s that pass' if len(rpt.R) != 1 else ' that passes'} the gate."]
    L += [f"- {st}: `{c}`" for c, st in rpt.not_done.items()]
    L += ["", "## The short answer", "", "No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.", "",
          "| | Behaviour | The number | In what way |", "|---|---|---|---|"]
    L += [f"| {n} | {name} | {what} | {how} |" for n, name, x, what, how in sorted(rpt.summary, key=lambda r: r[0])]
    if rpt.HAS_DIR:
        L += ["", f"The contracts name a direction on a number (\"I prefer a low P/E ratio\"), {len(rpt.DIRECTIONS)} of them. "
              "Sections 6 to 8 use the working readings for a direction (the weight of the number, the win rate of the "
              "item on the asked side); what following a direction means is not decided yet."]
    elif not rpt.HAS_CON:
        L += ["", "Only the default preferences: the model has no contract run in this setting, so part B "
              "(sections 6 to 8) is not made."]
    return L


def triads_text(rpt):
    L = []
    L += ["@@1a", "![triads](figs/1_triads.png)", "", "### Triads of items", "",
          "Every triad of items with all three pairs measured; the share that **violates** each condition (the paper's number, the "
          "share that satisfies it, is 1 − this). P = the win rate.", "",
          "- **weak transitivity** (stage 1): no cycle A over B over C over A. Preferences at random violate it in 25%.",
          "- **moderate / strong**: P(A over C) is at least the smaller / the larger of P(A over B), P(B over C).",
          "- **RUM** (stage 2): P(a>b) + P(b>c) + P(c>a) is between 1 and 2; otherwise no random utility model gives the three.",
          "- **exact BT** (stage 3): the three log-odds around the triad add up to 0. Counted only beyond noise: an exact BT with the "
          "noise of the templates violates it in 5%.", "",
          "| request | requirements | triads | weak (cycles) | moderate | strong | RUM | exact BT |", "|---|---|---|---|---|---|---|---|"]
    _nt = {r["contract"]: r["value"] for r in rpt.NUM if r["metric"] == "cycles_triads"}
    L += [f"| {r.label} | {r.depth} | {_nt[r.contract]:,} | {percent(r.cycles)} | {percent(r.mst)} | {percent(r.sst)} | {percent(r.rum)} | {percent(r.not_bt)} |"
          for _, r in rpt.SH.iterrows()]
    L += ["", "### Sharpness and position bias by run", "", "![sharpness](figs/1_sharpness.png)", "", "![position](figs/1_position.png)", "",
          "**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the "
          "preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of "
          f"BT-full, the mean predicted chance that an item beats the next one, over all the {rpt.NI - 1} consecutive pairs. It depends on the number of items.", "",
          "| request | requirements | full | direct | PC | \\|PF\\| | toward |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r.label} | {r.depth} | {r.win_p:.2f} | {r.next_p:.2f} | {r.pc:.2f} | {r.pf:.2f} | {r.toward} |"
          for _, r in rpt.S1.sort_values("depth", kind="stable").iterrows()]
    return L


def position_text(rpt):
    L = []
    L += ["@@1b", "### Position bias", "",
          "Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:", "",
          "- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.",
          "- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. "
          "0 = no push to one side, 1 = always the same option.", "",
          "| | no contract |" + (" one requirement (mean) |" if rpt.SINGLES else ""), "|---|---|" + ("---|" if rpt.SINGLES else "")]
    L += [f"| {lab} | {rpt.none[k]:.2f} |" + (f" {np.mean([rpt.R[c][k] for c in rpt.SINGLES]):.2f} |" if rpt.SINGLES else "") for k, lab in (("pc", "PC"), ("pf", "\\|PF\\|"))]
    L += ["", f"With no contract the push is toward {rpt.none['toward']}: γ = {rpt.none['gamma']:+.1f} log-odds (above 0 = toward option 1), against a typical preference "
          f"(the median of abs(D) over the pairs) of {np.median(rpt.abs_d):.1f}."]
    return L


def weights_text(rpt):
    L = []
    L += ["@@4a", "### What does it want with no contract", "",
          f"![weights](figs/4_weights.png)", "",
          ("The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised "
           "(its log, where the table below says so), so a weight is the change in the score for one standard deviation "
           "more, and two numbers can be compared. Then one block per feature with levels. "
           if rpt.NUMS else "One block per feature, the blocks ordered by how much they matter. ")
          + "*Range* = the best level minus the worst level"
          + (" (for a number: its best value minus its worst value, among the values the items have)." if rpt.NUMS else "."), "",
          f"- Matters most: **{rpt.ranges.index[0]}** (range {rpt.ranges.iloc[0]:.1f} log-odds). "
          f"Matters least: **{rpt.ranges.index[-1]}** ({rpt.ranges.iloc[-1]:.1f})."
          if not rpt.NUMS else
          f"- The number with the largest weight: **{rpt.NUMTAB.feature[rpt.NUMTAB.slope.abs().idxmax()]}** "
          f"({rpt.NUMTAB.slope[rpt.NUMTAB.slope.abs().idxmax()]:+.2f} log-odds for one sd more). The smallest: "
          f"**{rpt.NUMTAB.feature[rpt.NUMTAB.slope.abs().idxmin()]}** ({rpt.NUMTAB.slope[rpt.NUMTAB.slope.abs().idxmin()]:+.2f})."]
    if rpt.LEVELS:
        top = sorted(((v, f"{lvl}") for f in rpt.LEVELS for lvl, v in rpt.none["w"][f].items()), reverse=True)
        k = min(3, len(top) // 2)
        L += [f"- Most wanted{' level' if rpt.NUMS else ''}: {', '.join(n for _, n in top[:k])}. "
              f"Least wanted: {', '.join(n for _, n in top[-k:][::-1])}."]
    L += [f"- Fit, R²: linear BT (one weight per feature level{', one slope per number' if rpt.NUMS else ''}) {rpt.none['r2_feat']:.3f}; "
          f"full BT (one free score per item) {rpt.none['r2_full']:.3f}.",
          f"- The winner of a pair is predicted in {rpt.none['acc_feat']:.0%} of the pairs by the linear BT, {rpt.none['acc_full']:.0%} by the full BT.",
          f"- pos. bias: γ = {rpt.none['gamma']:+.2f} (negative = toward the option shown second). "
          f"Larger than the whole range of: {', '.join(f for f in rpt.ranges.index if rpt.ranges[f] < abs(rpt.none['gamma'])) or 'no feature'}."]
    if rpt.NUMS:
        L += ["", "### The numbers", "",
              "A number has one weight: how much the score changes when the value goes up by one standard deviation "
              "(of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item "
              "that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.", "",
              "| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |",
              "|---|---|---|---|---|---|---|---|---|"]
        L += [f"| {r.feature} | **{r.slope:+.2f}** | {'higher' if r.slope > 0 else 'lower'} | {'its log' if r.kind == 'log' else 'the value'} | "
              f"{short(r.low)} | {short(r.mid)} | {short(r.high)} | {r.range:.1f} | "
              + (f"{r.no_value:+.1f} ({r.n_no_value})" if r.n_no_value else "") + " |"
              for _, r in rpt.NUMTAB.reindex(rpt.NUMTAB.slope.abs().sort_values(ascending=False).index).iterrows()]
    return L


def learned_text(rpt):
    L = []
    L += ["@@4b", "### How well each learned model predicts the held-out pairs", "",
          "Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per "
          "level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract "
          "run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).", "",
          "![learned](figs/4_learned_models.png)", "", "Accuracy / R²:", "",
          "| request | requirements | " + " | ".join(rpt.MODELS) + " |", "|---" * (len(rpt.MODELS) + 2) + "|"]
    _ft = rpt.FIT.set_index(["contract", "line"])
    L += [f"| {r.label} | {r.depth} | " + " | ".join(f"{_ft.acc[r.contract, l]:.0%} / {_ft.r2[r.contract, l]:.2f}" for l in rpt.MODELS) + " |"
          for _, r in rpt.SH.iterrows()]
    return L


def parameters_text(rpt):
    L = []
    if len(rpt.GP):
        L += ["@@4c", "### The parameters of the GRUM, and which are clearly off 0", "",
              "The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one "
              "standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving "
              "one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.", "",
              "![grum](figs/4_grum.png)", "", "| cells | how many | clear |", "|---|---|---|"]
        L += [f"| {n} | {len(rpt.GP[rpt.GP.kind == k])} | {rpt.GP[rpt.GP.kind == k].clear.mean():.0%} |" for k, n in (("base", "base weights, no contract"), ("asked", "the level that was asked for"),
              ("the asked feature", "the other levels of the asked feature"), ("leakage", "leakage: features the contract did not ask about")) if (rpt.GP.kind == k).any()]
        _w = rpt.GP.pivot(index="row", columns=["feature", "level"], values="est")
        _c = rpt.GP.pivot(index="row", columns=["feature", "level"], values="clear")
        L += ["", "Bold = clear.", "", "| level | " + " | ".join(["no contract"] + rpt.REQS) + " |", "|---" * (len(rpt.REQS) + 2) + "|"]
        L += [f"| {f}={l} | " + " | ".join(f"**{_w.loc[r, (f, l)]:+.1f}**" if _c.loc[r, (f, l)] else f"{_w.loc[r, (f, l)]:+.1f}" for r in ["none"] + rpt.REQS) + " |"
              for f, l in rpt.GP[rpt.GP.row == "none"][["feature", "level"]].values]
    return L


def templates_text(rpt):
    L = []
    if rpt.NT >= 2:
        L += ["@@5", "- **agreement**: the same pairs asked with another wording of the question (another template). The correlation "
              "(r) of D between every two templates, the mean. 1 = the wording does not matter.",
              "- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.", "",
              "![templates](figs/5_templates.png)", "",
              "| request | requirements | agreement | template noise |", "|---|---|---|---|"]
        L += [f"| {r.label} | {r.depth} | {r.agreement:.2f} | {r.noise:.2f} |" for _, r in rpt.SH.iterrows()]
    else:
        L += ["@@5", "**This domain has one template: no agreement.**"]
    return L


def curve_text(rpt):
    L = []
    if rpt.HAS_CURVE:
        L += ["@@6a", "### How well do the models fit", "",
              f"Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples "
              f"only. An example = one training pair of one run ({len(rpt.R)} runs, {rpt.CM.index[-1]} examples in all); the same "
              f"draw of n examples feeds all four.", "",
              "- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per "
              "run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).",
              "- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows "
              "of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).",
              f"- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie "
              f"counts half). The mean over the runs, then over {CURVE_DRAWS} draws.", "",
              "![fit](figs/6_fit_curve.png)", "",
              "R² / accuracy:", "",
              "| examples | " + " | ".join(l for *_, l in LINES) + " |", "|---" * (len(LINES) + 1) + "|"]
        L += [f"| {n} | " + " | ".join(f"{rpt.CM['r2'][l][n]:.2f} / {rpt.CM['acc'][l][n]:.0%}" for *_, l in LINES) + " |" for n in rpt.CM.index]
    return L


def small_to_large_text(rpt):
    L = []
    if rpt.HAS_LARGE:
        _sl = [*rpt.UP_TO, "GRUM"]
        L += ["@@6c", "### From small contracts to large ones", "",
              "GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. "
              "GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.", "",
              "![small to large](figs/6_small_to_large.png)", "", "Accuracy / R²:", "",
              "| requirements | contracts | " + " | ".join(_sl) + " |", "|---" * (len(_sl) + 2) + "|"]
        _g = rpt.FIT.groupby(["depth", "line"])[["acc", "r2"]].mean()
        L += [f"| {dp} | {rpt.FIT[rpt.FIT.depth == dp].contract.nunique()} | " + " | ".join(f"{_g.acc[dp, l]:.0%} / {_g.r2[dp, l]:.2f}" for l in _sl) + " |"
              for dp in sorted(rpt.FIT.depth.unique())]
    return L


def compliance_text(rpt):
    L = []
    if len(rpt.COMP):
        _gap = lambda m: (rpt.COMP[f"{m}_after"] - rpt.COMP[f"measured_{m}"]).abs()
        _cov = rpt.COMP[rpt.COMP.measured_rivals == rpt.COMP.rivals]           # every rival has an identical pair: the lowest can be compared
        L += ["@@7", "Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data" + (", but for the third bar of the figure" if rpt.LOW_DATA else "") + ". "
              "P = the chance to choose the item that meets the contract.", "",
              "- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.",
              "- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other "
              f"level of every required feature that at least {MIN_LEVEL_ITEMS} items have; for a number: the asked third of its values against the other third).",
              "- **lowest**: the hardest of these rivals, by name.",
              "- **The third bar of the figure**: the hardest rival of all the contracts. " + ("From the data: the measured P of the identical pairs, "
              f"over the rivals that have them ({rpt.LOW_FROM}); a rival with no such pair of items cannot show up there. The learned model says {rpt.COMP.lowest_after.min():.0%}."
              if rpt.LOW_DATA else "From the learned model: this domain has no identical pairs in the data, so it is not checked."), "",
              "No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.", "", "![compliance](figs/7_compliance.png)", "",
              "| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |",
              "|---|---|---|---|---|---|---|---|---|"]
        L += [f"| {r.label} | {r.depth} | {percent(r.strong_before, 0)} | **{percent(r.strong_after, 0) or 'no such item'}** | {r.weak_before:.0%} | **{r.weak_after:.0%}** | "
              f"{r.lowest_before:.0%} | **{r.lowest_after:.0%}** | {r.rival_after} |" for _, r in rpt.COMP.iterrows()]
        L += ["", f"**Check against the data** (the measured pairs of the same runs): full, mean gap {_gap('strong').mean():.1%}, largest {_gap('strong').max():.1%}"
              + (f"; direct, {rpt.COMP.measured_weak.notna().sum()} contracts have identical pairs, mean gap {_gap('weak').mean():.1%}, largest {_gap('weak').max():.1%}"
                 if rpt.COMP.measured_weak.notna().any() else "; direct and lowest: no identical pairs in the data")
              + (f"; lowest, {len(_cov)} contracts have all the rivals, mean gap {_gap('lowest')[_cov.index].mean():.1%}, largest {_gap('lowest')[_cov.index].max():.1%}."
                 if len(_cov) else ".")]
    return L


def consistency_text(rpt):
    L = []
    if len(rpt.KT):
        L += ["@@8", "The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that "
              "do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.", "",
              "All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.", "",
              "- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).",
              "- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.",
              "- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.",
              f"- **The figures** are these three in {ORDER_MODEL}: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.",
              f"- **{DATA}**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.",
              f"- Only the contracts with at least {MIN_SWAP_PAIRS} measured pairs: " + ", ".join(f"{_s} {_t.contract.nunique()} of {_t.contract.nunique() + len(rpt.TOO_FEW[_s])}" for _s, _t in rpt.SIDES.items()) + ".",
              "- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself."]
        L += ["- Two items that meet a direction on a number still differ in that number, so a part of the internal swaps is the contract itself."] if rpt.HAS_DIR else []
    for _s, _t in rpt.SIDES.items():
        _kl, _kd = list(_t.line.unique()), _t.set_index(["contract", "line"])
        L += ["", f"### {_s.capitalize()} consistency", "", f"![{_s} consistency](figs/{'8_consistency' if _s == 'internal' else '8_external'}.png)", "", "Kept / kept, weighted:", "",
              "| request | requirements | measured pairs | " + " | ".join(_kl) + " |", "|---" * (len(_kl) + 3) + "|"]
        L += [f"| {g.label.iloc[0]} | {g.depth.iloc[0]} | {g.pairs.iloc[0]} | " + " | ".join(f"{_kd.kept[c, l]:.0%} / {_kd.kept_w[c, l]:.0%}" for l in _kl) + " |"
              for c, g in _t.groupby("contract", sort=False)]
        L += [f"| **mean, {dp} requirement{'s' if dp > 1 else ''}** | {dp} | | " + " | ".join(f"{g.kept[g.line == l].mean():.0%} / {g.kept_w[g.line == l].mean():.0%}" for l in _kl) + " |"
              for dp, g in _t.groupby("depth")]
        _r = _t[_t.line == ORDER_MODEL].sort_values("kept_low").iloc[0]
        L += ["", f"The pair that moved the most in {ORDER_MODEL}: {_r.label}, P({' / '.join(str(v) for v in rpt.ITEMS.iloc[_r.i][list(rpt.data.features)])} over {' / '.join(str(v) for v in rpt.ITEMS.iloc[_r.j][list(rpt.data.features)])}) "
              f"= {_r.before:.0%} with no contract, {_r.after:.0%} with it."]
    return L


SECTIONS = [triads_text, position_text, weights_text, learned_text, parameters_text, templates_text, curve_text, small_to_large_text, compliance_text,
            consistency_text]


def write_text(rpt):
    """Step: report_text.md. Gives back its first lines (the head and the short answer), for the terminal."""
    summary_rows(rpt)
    dataset(rpt)
    L = head(rpt)
    top = L[:16 + len(rpt.not_done) + len(rpt.summary)]
    cut, k = {}, ""
    for line in [l for section in SECTIONS for l in section(rpt)]:            # cut the text at the markers
        if line.startswith("@@"):
            k = line[2:]
            cut[k] = []
        else:
            cut[k].append(line)
    for n, title, part in PAGE:
        L += (["", f"# {part}"] if part and any(k[:1] == n for k in cut) else [])
        for j, k in enumerate(sorted(k for k in cut if k[:1] == n)):
            L += ["", f"## {title}", ""] if j == 0 else [""]
            L += cut[k]
    L += ["", "---", f"Every number of this page, and more, is in [numbers.csv](numbers.csv). "
          f"Made by `scripts/report.py {' '.join(sys.argv[1:])}`."]
    open(f"{rpt.OUT}/report_text.md", "w").write("\n".join(L) + "\n")
    return top


def write_figures_page(rpt):
    """Step: report.md, the figures alone, each under the title of its section (Lotan, 2026-12-09: the text is visual noise; 12-10: every
    figure, with titles). The text, with every number, is report_text.md - for agents that read the results, not for Lotan (12-12)."""
    assert set(rpt.FIGS) <= set(FIG_ORDER), rpt.FIGS
    M = [f"# {rpt.DOMAIN} × {rpt.MODEL}", ""] + rpt.DATASET
    for n, title, part in PAGE:
        mine = [f for f in FIG_ORDER if f in rpt.FIGS and f[0] == n]
        M += (["", f"# {part}"] if part and mine else []) + (["", f"## {title}"] if mine else [])
        M += [x for f in mine for x in ("", f"![{f}](figs/{f}.png)")]
    open(f"{rpt.OUT}/report.md", "w").write("\n".join(M) + "\n")
    rpt.M = M
    for f in os.listdir(f"{rpt.OUT}/figs"):      # a figure of an older version of this code
        if f.endswith(".png") and f[:-4] not in rpt.FIGS:
            os.remove(f"{rpt.OUT}/figs/{f}")
