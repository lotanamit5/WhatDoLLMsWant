"""The pages of tasks 3, 4, 5 and 7 (2026-12-19), from the tables models.py and effects.py wrote."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import DOM_COLORS, OUT, fig_style, md_table  # noqa: E402

plt = fig_style()
f2 = "{:.2f}"


def dom_scatter(ax, df, x, y, **kw):
    for dom, g in df.groupby("domain"):
        ax.scatter(g[x], g[y], s=kw.get("s", 14), color=DOM_COLORS[dom] if kw.get("fill", True) else "none",
                   edgecolor=DOM_COLORS[dom], lw=0.8, alpha=0.85, label=dom if kw.get("label", True) else None)


# ================================================================== task 3
O = f"{OUT}/3_sharpness"
SH = pd.read_csv(f"{O}/sharpness_all_runs.csv")
none = SH[SH.contract == "none"].set_index(["domain", "model"])
g = SH.groupby(["domain", "model"])
T3 = pd.DataFrame({"none: report (measured pairs, D)": none.report_sharpness, "none: BT-lin, all pairs": none.lin_all,
                   "none: BT-full, all pairs": none.full_all, "none: GRUM, all pairs": none.grum_all,
                   "runs": g.size(), "all runs: report": g.report_sharpness.mean(),
                   "BT-lin, measured": g.lin_measured.mean(), "BT-lin, all": g.lin_all.mean(),
                   "BT-full, all": g.full_all.mean(), "GRUM, all": g.grum_all.mean(),
                   "BT-lin all − report": (SH.lin_all - SH.report_sharpness).groupby([SH.domain, SH.model]).mean()}
                  ).reset_index()
fig, ax = plt.subplots(figsize=(6.2, 4.4))
dom_scatter(ax, SH, "report_sharpness", "lin_all")
dom_scatter(ax, SH, "report_sharpness", "grum_all", fill=False, label=False)
ax.plot([0.6, 1], [0.6, 1], color="#898781", lw=1, ls=(0, (4, 3)))
ax.set_xlabel("sharpness now: tanh(|D|/2), the measured pairs")
ax.set_ylabel("sharpness of the learned model, ALL item pairs\nfilled = BT-lin of the run, hollow = GRUM")
ax.set_title("Sharpness: the data against the learned model (every run)")
ax.legend(fontsize=7.5, loc="upper left")
fig.tight_layout()
fig.savefig(f"{O}/sharpness_model_vs_data.png", dpi=150)
L = ["# Task 3 — sharpness on the learned model", "",
     "**Computed.** Per run: the mean over ALL item pairs of |2·sigmoid(u_a − u_b) − 1| = tanh(|u_a − u_b| / 2), with u "
     "from the run's BT-lin, the run's BT-full (an item in no pair: 0), and the GRUM (one fit on all the runs of the "
     "model, u under the run's contract). Beside it the report's number: tanh(|D| / 2) over the measured pairs "
     "(reproduced exactly in 457 runs), and BT-lin on the measured pairs only, to separate *model vs data* from *all vs "
     "measured pairs*.", "",
     md_table(T3, f2), "", "![sharpness](sharpness_model_vs_data.png)", "",
     "Every run: [sharpness_all_runs.csv](sharpness_all_runs.csv).", "",
     "## Caveats", "",
     "- A least-squares fit shrinks: its fitted differences are smaller than the data's, so on the same pairs the model "
     "is less sharp than D by construction (BT-lin: 0.01–0.04 lower on average per domain, up to 0.12 in one run).",
     "- All pairs and measured pairs agree within 0.025 except in the synthetic cars, where a compound run measures only "
     "its track's pairs (mean −0.02, down to −0.10 in one run).",
     "- BT-full on all pairs extrapolates to pairs never asked: in the area rugs (3% of pairs measured) that is most of "
     "them."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")

# ================================================================== task 4
O = f"{OUT}/4_ladders"
LD = pd.read_csv(f"{O}/ladder_per_run.csv")
GL = pd.read_csv(f"{O}/grum_ladder.csv")
cnt = lambda s: ", ".join(f"{k} {v}" for k, v in s.value_counts().items())     # noqa: E731
g = LD.groupby(["domain", "model"])
nn = LD[LD.contract == "none"].set_index(["domain", "model"])
T4 = pd.DataFrame({"noise SD of Y": g.noise_sd_Y.median(), "from": g.noise_source.first(), "runs": g.size(),
                   "slot part of the gap": g.slot_part.mean(),
                   "share M1 (BT-lin)": g.share_M1.mean(), "share M2 (BT-full)": g.share_M2.mean(),
                   "D only: M1": g.share_D_M1.mean(), "D only: M2": g.share_D_M2.mean(),
                   "held out: M1": g.test_share_M1.mean(), "held out: M2": g.test_share_M2.mean(),
                   "best by AIC": g.best_AIC.agg(cnt), "best by BIC": g.best_BIC.agg(cnt)}).reset_index()
T4n = pd.DataFrame({"rows": nn.rows, "logL base": nn.logL_base,
                    **{f"ΔlogL {m}": nn[f"logL_{m}"] - nn.logL_base for m in ("M1", "M2", "M3")},
                    **{f"k {m}": nn[f"k_{m}"] for m in ("M1", "M2", "M3")},
                    **{f"ΔBIC {m}": nn[f"BIC_{m}"] - nn.BIC_base for m in ("M1", "M2", "M3")},
                    "held-out logL per row: base / M1 / M2": [f"{a:.2f} / {b:.2f} / {c:.2f}" for a, b, c in
                                                             zip(nn.test_logL_per_row_base, nn.test_logL_per_row_M1,
                                                                 nn.test_logL_per_row_M2)]}).reset_index()
T4g = pd.DataFrame({"domain": GL.domain, "model": GL.model, "runs": GL.runs, "requirements": GL.requirements,
                    "BT ignoring the contract (of base → per-run BT-lin)": GL.share_bt_of_all,
                    "diag (compliance)": GL.share_diag, "full GRUM (+ leakage)": GL.share_full,
                    "held out: diag": GL.test_share_diag, "held out: full": GL.test_share_full,
                    "held-out R²: BT / diag / full / per-run": [f"{a:.2f} / {b:.2f} / {c:.2f} / {d:.2f}" for a, b, c, d in
                                                              zip(GL.test_R2_bt, GL.test_R2_diag, GL.test_R2_full,
                                                                  GL.test_R2_per_run)],
                    "ΔBIC full − diag": GL.BIC_full - GL.BIC_diag, "ΔBIC per-run − full": GL.BIC_per_run - GL.BIC_full})
T4γ = pd.DataFrame({"domain": GL.domain, "model": GL.model, "shared γ": GL.gamma_shared,
                    "γ per run: min": GL.gamma_per_run_min, "max": GL.gamma_per_run_max, "SD": GL.gamma_per_run_sd,
                    "ΔlogL (per run − shared)": GL.gamma_dlogL, "Δk": GL.gamma_dk, "ΔAIC": GL.gamma_dAIC,
                    "ΔBIC": GL.gamma_dBIC})
fig, axes = plt.subplots(1, 2, figsize=(11, 4.0))
ax = axes[0]
doms = sorted(LD.domain.unique())
for k, d in enumerate(doms):
    s = LD[LD.domain == d]
    rng = np.random.default_rng(k)
    ax.scatter(k - 0.15 + rng.uniform(-0.08, 0.08, len(s)), s.share_M1, s=10, color=DOM_COLORS[d], alpha=0.7)
    ax.scatter(k + 0.15 + rng.uniform(-0.08, 0.08, len(s)), s.share_M2, s=10, facecolor="none", edgecolor=DOM_COLORS[d])
ax.set_xticks(range(len(doms)), [d.replace("_", "\n") for d in doms], fontsize=7)
ax.set_ylim(0.5, 1)
ax.set_ylabel("share of the gap base → saturated captured\nfilled = M1 BT-lin, hollow = M2 BT-full")
ax.set_title("Per run: what BT captures (every run)")
ax.grid(axis="x", visible=False)
ax = axes[1]
x = np.arange(len(GL))
ax.bar(x - 0.2, GL.share_diag, width=0.4, color=[DOM_COLORS[d] for d in GL.domain], alpha=0.45)
ax.bar(x + 0.2, GL.share_full, width=0.4, color=[DOM_COLORS[d] for d in GL.domain])
ax.set_xticks(x, [m for m in GL.model], rotation=90, fontsize=7)
ax.set_ylim(0.5, 1)
ax.set_ylabel("share of the contract gap captured\n(BT ignoring it → a BT-lin per contract)")
ax.set_title("GRUM ladder: light = diag only, dark = full GRUM")
import matplotlib.patches as mpatches  # noqa: E402
ax.legend(handles=[mpatches.Patch(color=DOM_COLORS[d], label=d) for d in doms], fontsize=7, loc="lower right", ncol=2)
ax.grid(axis="x", visible=False)
fig.tight_layout()
fig.savefig(f"{O}/ladders.png", dpi=150)
L = ["# Task 4 — likelihood fit ladders", "",
     "**Computed.** Gaussian likelihood of the prompt rows Y with a **fixed** noise variance: T ≥ 2 = the run's own "
     "variance of Y inside a cell (over its templates); T = 1 = σ_Y² of the domain's template check (gemma-27, task 8: "
     "2.57² real laptops, 2.44² synthetic cars). With both orders and T templates per pair, RSS of the rows = W + 2T "
     "[Σ(S − γ)² + Σ(D − f)²] (W = the spread between templates; S, D = the two halves of a pair), so every fit is OLS on "
     "D and S; BT-lin and BT-full reproduce the report's accuracies exactly (283 runs).", "",
     "- **base**: γ only. **M1**: γ + BT-lin. **M2**: γ + BT-full. **M3**: a free mean per ordered pair (RSS = W).",
     "- **share** = (logL_M − logL_base) / (logL_M3 − logL_base). With a fixed variance it does not depend on σ. "
     "*Slot part* = the share of the gap that is the slot push varying between pairs (no BT model can take it). "
     "*D only* = the same share on the preference part alone.",
     "- **held out**: fitted on the pairs outside `grum.TEST`, scored on the rows of the TEST pairs; the ceiling there is "
     "the true cell mean (RSS = W).", "",
     "## Per run (mean over the runs of the model)", "", md_table(T4, f2), "",
     "## The no-contract run: log-likelihood, k, BIC", "",
     "ΔlogL and ΔBIC against base (BIC below 0 = better than base). Every run, with AIC: "
     "[ladder_per_run.csv](ladder_per_run.csv).", "",
     md_table(T4n, "{:,.0f}"), "",
     "## Across contracts: the GRUM ladder (one per model, all runs)", "",
     "Fitted on D of every measured pair of every run. **BT** = one weight vector for every run; **diag** = + for each "
     "requirement \"f = v\" a shift of f's own weights only (the diagonal blocks of B, compliance); **full** = + every "
     "column (leakage); **per-run** = a separate BT-lin per contract (the ceiling). Shares are of the contract gap, "
     "BT → per-run.", "", md_table(T4g, f2), "",
     "### One shared γ against a γ per contract", "", md_table(T4γ, f2), "",
     "Every number, with logL, k, AIC, BIC of every step: [grum_ladder.csv](grum_ladder.csv).", "",
     "![ladders](ladders.png)", "",
     "## Caveats", "",
     "- At the measured noise almost every misfit is significant: AIC prefers the saturated model in 402 of 457 runs, "
     "BIC in 285 (M2 in 118, M1 in 54). The shares are the readable number; logL / AIC / BIC mostly say the misfit is "
     "above noise.",
     "- T = 1: σ_Y is gemma-27's, used for olmo and qwen too (their own is not measured; olmo's D are small, so its "
     "BIC picks a smaller model). With σ_Y = 0.5 instead, BIC picks M3 in 158 of 165 such runs.",
     "- γ per contract: its range comes from the slot push changing with the contract sentence (a near-sure model also "
     "gives large S, task 9); the likelihood says it is real, not why."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")

# ================================================================== task 5
O = f"{OUT}/5_compliance"
CO = pd.read_csv(f"{O}/compliance_all_requirements.csv")
CO["report_number"] = CO.report_win_rate
g = CO.groupby(["domain", "model"])
T5 = pd.DataFrame({"requirements": g.size(), "kind": g.kind.agg(lambda s: "/".join(sorted(s.unique()))),
                   "direct before": g.direct_before_grum.mean(), "direct under": g.direct_under_grum.mean(),
                   "direct under, items-weighted": g.direct_w_under_grum.mean(),
                   "total before": g.total_before_grum.mean(), "total under": g.total_under_grum.mean(),
                   "total under, measured D": g.measured_total_under.mean(),
                   "BT-lin check: direct / total under": [f"{a:.2f} / {b:.2f}" for a, b in
                                                          zip(g.direct_under_lin.mean(), g.total_under_lin.mean())],
                   "report section 3 (win rate)": g.report_number.mean(),
                   "report: requirements with a number": g.report_number.count()}).reset_index()
gk = CO.groupby(["kind", "depth"])
T5d = pd.DataFrame({"requirements": gk.size(), "direct under": gk.direct_under_grum.mean(),
                    "direct under, items-weighted": gk.direct_w_under_grum.mean(),
                    "total under": gk.total_under_grum.mean(), "total under, measured D": gk.measured_total_under.mean(),
                    "report section 3": gk.report_number.mean()}).reset_index()
c = CO.dropna(subset=["report_number"])
r_direct, r_total = np.corrcoef(c.report_number, c.direct_under_grum)[0, 1], np.corrcoef(c.report_number, c.total_under_grum)[0, 1]
m = CO.dropna(subset=["measured_total_under"])
r_meas = np.corrcoef(m.measured_total_under, m.total_under_grum)[0, 1]
low = CO.sort_values("direct_under_grum").head(8)[["domain", "model", "contract", "feature", "asked", "direct_under_grum",
                                                   "direct_w_under_grum", "total_under_grum", "measured_total_under",
                                                   "report_number"]]
fig, ax = plt.subplots(figsize=(6.2, 4.4))
dom_scatter(ax, c, "report_number", "total_under_grum")
dom_scatter(ax, c, "report_number", "direct_w_under_grum", fill=False, label=False)
ax.plot([0.4, 1], [0.4, 1], color="#898781", lw=1, ls=(0, (4, 3)))
ax.set_xlabel("report section 3: win rate under the contract\n(level against level; a direction: the asked side)")
ax.set_ylabel("GRUM win probability under the contract\nfilled = total, hollow = direct (items-weighted)")
ax.set_title("Compliance: learned model against the report")
ax.legend(fontsize=7.5, loc="upper left")
fig.tight_layout()
fig.savefig(f"{O}/compliance_model_vs_report.png", dpi=150)
L = ["# Task 5 — compliance via the learned model, in probability", "",
     "**Computed.** For every requirement \"f = v\" of every contract (806), from the GRUM (one fit on all the runs of the "
     "model) and, as a check, from the BT-lin of the run:", "",
     "- **direct**: the win probability of an item with v against one that differs **only** in f = sigmoid of the "
     "difference of the two level weights, averaged over the other levels of f (*items-weighted*: each level weighted "
     "by how many items have it). A direction (\"pe = low\"): sigmoid(slope·Δz), the item on the asked side, over the "
     "item pairs with two different values. Before = the no-contract model, under = the contract's.",
     "- **total**: the mean model win probability of the item with v over every item pair where one has v and the other "
     "not, the other features free. *Measured D* = sigmoid(D) of the data on the same pairs, where measured.",
     "- **report section 3**: level against level (the requested level against the model's favourite, the rest of the "
     "contract met), the win rate under the contract; a direction: the win rate of the item on the asked side.", "",
     "## Per (domain, model), the mean over the requirements", "", md_table(T5, f2), "",
     "## By kind and number of requirements", "", md_table(T5d, f2), "",
     f"Correlation over the {len(c)} requirements with a report number: report against GRUM direct r = {r_direct:.2f}, "
     f"against GRUM total r = {r_total:.2f}. GRUM total against the measured D on the same pairs: r = {r_meas:.2f} "
     f"({len(m)} requirements).", "",
     "![compliance](compliance_model_vs_report.png)", "",
     "## The lowest direct effects", "",
     md_table(low, f2), "",
     "Every requirement: [compliance_all_requirements.csv](compliance_all_requirements.csv).", "",
     "## Caveats", "",
     "- Direct, plain average: a level held by one item carries that item's identity (real laptops: 2GB, 12GB, 32GB RAM "
     "are one laptop each, so under \"4GB\" the 12GB and 32GB laptops still win and direct falls to 0.53–0.60); the "
     "items-weighted version avoids it.",
     "- For a direction, *before* averages to 50% over a domain because every number is asked both ways; read it per "
     "requirement in the csv.",
     "- Total and level against level are different pair sets: total lets the other requirements of the contract fail, "
     "so it falls with the number of requirements while the report's number does not.",
     "- The 4 requirements where the report's number is 0–5% (left edge of the figure: real laptops `brand=HP+screen=15.6-inch`, "
     "three synthetic-laptops compounds of gemma-27) rest on 1–2 pairs each; the model says 73–80% total, the measured D "
     "on all the pairs 59–75%."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")

# ================================================================== task 7
O = f"{OUT}/7_effects"
GA = pd.read_csv(f"{O}/gamma_all_runs.csv")
BC = pd.read_csv(f"{O}/grum_B_all_coefficients.csv")


def ci(lo, hi):
    return "" if pd.isna(lo) else f"[{lo:+.2f}, {hi:+.2f}]"


def pf(p):
    return "< 0.002" if p == 0 else f"{p:.3f}"


gn = GA[GA.contract == "none"]
_T = pd.read_csv(f"{OUT}/4_ladders/ladder_per_run.csv").drop_duplicates(["domain", "model"]).set_index(["domain", "model"])["T"]
T7g = pd.DataFrame({"domain": gn.domain, "model": gn.model, "T": [_T[(d, m)] for d, m in zip(gn.domain, gn.model)],
                    "γ": gn.gamma, "option 1 chosen, equal items": gn.p_slot1.map("{:.0%}".format),
                    "95% CI, pairs": [ci(a, b) for a, b in zip(gn.lo_pairs, gn.hi_pairs)],
                    "95% CI, templates": [ci(a, b) for a, b in zip(gn.lo_templates, gn.hi_templates)],
                    "p": gn.p_value.map(pf)})
GA["w_pairs"], GA["w_templates"] = GA.hi_pairs - GA.lo_pairs, GA.hi_templates - GA.lo_templates
BC["w_pairs"], BC["w_templates"] = BC.hi_pairs - BC.lo_pairs, BC.hi_templates - BC.lo_templates
# a direction on a number: the requested coefficient turned toward the asked side ("low" -> minus)
BC["to"] = np.where(BC.requirement.str.endswith("=low"), -1.0, 1.0)
rq = BC[BC.requested].copy()
for col in ("estimate", "lo_pairs", "hi_pairs", "lo_templates", "hi_templates"):
    rq[col + "_to"] = rq[col] * rq.to
rq[["lo_pairs_to", "hi_pairs_to"]] = np.sort(rq[["lo_pairs_to", "hi_pairs_to"]].values, axis=1)
rq[["lo_templates_to", "hi_templates_to"]] = np.sort(rq[["lo_templates_to", "hi_templates_to"]].values, axis=1)
rq["p_win_to"] = 1 / (1 + np.exp(-rq.estimate_to))
off = BC[BC.block == "off-diagonal"].assign(a=lambda x: x.estimate.abs())
top = off.sort_values("a", ascending=False).groupby(["domain", "model"]).head(10)
gs = pd.DataFrame({
    "γ, none": gn.set_index(["domain", "model"]).gamma,
    "γ CI width: pairs / templates (median, all runs)": [f"{a:.2f} / {b:.2f}" for a, b in zip(
        GA.groupby(["domain", "model"]).w_pairs.median(), GA.groupby(["domain", "model"]).w_templates.median())],
    "requested level (toward the ask): median": rq.groupby(["domain", "model"]).estimate_to.median(),
    "wins": rq.groupby(["domain", "model"]).p_win_to.median().map("{:.1%}".format),
    "CI width: pairs / templates": [f"{a:.2f} / {b:.2f}" for a, b in zip(rq.groupby(["domain", "model"]).w_pairs.median(),
                                                                          rq.groupby(["domain", "model"]).w_templates.median())],
    "CI away from 0 (pairs)": rq.assign(x=(rq.lo_pairs > 0) | (rq.hi_pairs < 0)).groupby(["domain", "model"]).x.mean().map("{:.0%}".format),
    "top-10 leakage: median abs": top.groupby(["domain", "model"]).a.median(),
    "its CI width: pairs / templates": [f"{a:.2f} / {b:.2f}" for a, b in zip(top.groupby(["domain", "model"]).w_pairs.median(),
                                                                              top.groupby(["domain", "model"]).w_templates.median())],
    "all diag / off-diag CIs away from 0 (pairs)": [
        f"{a:.0%} / {b:.0%}" for a, b in zip(
            BC[BC.block == "diagonal"].assign(x=lambda d: (d.lo_pairs > 0) | (d.hi_pairs < 0)).groupby(["domain", "model"]).x.mean(),
            off.assign(x=lambda d: (d.lo_pairs > 0) | (d.hi_pairs < 0)).groupby(["domain", "model"]).x.mean())]}).reset_index()
fig, ax = plt.subplots(figsize=(6.2, 4.4))
b3 = BC.dropna(subset=["w_templates"])
dom_scatter(ax, b3, "w_pairs", "w_templates", s=6)
g3 = GA.dropna(subset=["w_templates"])
dom_scatter(ax, g3, "w_pairs", "w_templates", s=28, fill=False, label=False)
lim = [min(b3.w_pairs.min(), g3.w_pairs.min()) * 0.8, max(b3.w_templates.max(), g3.w_templates.max()) * 1.2]
ax.plot(lim, lim, color="#898781", lw=1, ls=(0, (4, 3)))
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("width of the 95% CI, resampling pairs (log-odds)")
ax.set_ylabel("width of the 95% CI, resampling templates")
ax.set_title("Which uncertainty is larger: pairs or templates (T ≥ 2)\ndots = GRUM B coefficients, rings = γ of a run",
             fontsize=9.5)
ax.legend(fontsize=7.5, loc="upper left", markerscale=2)
fig.tight_layout()
fig.savefig(f"{O}/ci_pairs_vs_templates.png", dpi=150)
L = ["# Task 7 — effect sizes with confidence intervals", "",
     "**Computed.** γ of every run = the mean of S = (M_ab + M_ba) / 2 (the OLS intercept on the rows); in probability: "
     "between two items of equal utility, option 1 is chosen sigmoid(γ). The GRUM B (one fit on all the runs of a "
     "model, on D), gauge-free: for a requirement \"f = v\" and a feature g, the shift of each level of g centred over "
     "g's levels (a number: the shift of its slope, per sd, and of its \"no value\" weight). *Diagonal* = g is f "
     "(compliance); *requested* = the level v itself (a direction: its slope, turned toward the asked side here). In "
     "probability: an otherwise equal item that gets the shift wins sigmoid(shift) instead of 50%.", "",
     "95% intervals, B = 500, percentile. **Pairs**: resample the item pairs (the union over the runs) with replacement; a "
     "pair keeps both orders and all its templates, and its weight in every run that has it. **Templates** (T ≥ 2): "
     "resample the templates with replacement, the same draw in every run. p = two-sided from the pairs bootstrap.", "",
     "## γ, the no-contract run", "", md_table(T7g, "{:+.2f}"), "",
     "Every run: [gamma_all_runs.csv](gamma_all_runs.csv).", "",
     "## Summary per (domain, model)", "", md_table(gs, f2), "",
     "![ci](ci_pairs_vs_templates.png)", "",
     "## The requested level of every requirement (diagonal)", "",
     "Every coefficient (all levels, both blocks): [grum_B_all_coefficients.csv](grum_B_all_coefficients.csv).", ""]
for (d, mo), gg in rq.groupby(["domain", "model"], sort=False):
    t = pd.DataFrame({"requirement": gg.requirement, "estimate": gg.estimate_to, "wins": gg.p_win_to.map("{:.1%}".format),
                      "95% CI pairs": [ci(a, b) for a, b in zip(gg.lo_pairs_to, gg.hi_pairs_to)],
                      "95% CI templates": [ci(a, b) for a, b in zip(gg.lo_templates_to, gg.hi_templates_to)],
                      "p": gg.p_value.map(pf)})
    L += [f"<details><summary>{d} × {mo}</summary>", "", md_table(t, "{:+.2f}"), "", "</details>", ""]
L += ["## The 10 largest off-diagonal coefficients (leakage)", ""]
for (d, mo), gg in top.groupby(["domain", "model"], sort=False):
    t = pd.DataFrame({"requirement": gg.requirement, "moves": gg.feature + " = " + gg.level.astype(str),
                      "estimate": gg.estimate, "wins": gg.p_win.map("{:.1%}".format),
                      "95% CI pairs": [ci(a, b) for a, b in zip(gg.lo_pairs, gg.hi_pairs)],
                      "95% CI templates": [ci(a, b) for a, b in zip(gg.lo_templates, gg.hi_templates)],
                      "p": gg.p_value.map(pf)})
    L += [f"<details><summary>{d} × {mo}</summary>", "", md_table(t, "{:+.2f}"), "", "</details>", ""]
L += ["## Caveats", "",
      "- Resampling pairs treats pairs as independent, but an item is in many pairs: the pair intervals are too narrow. "
      "Resampling items (optional in the brief) was not done.",
      "- With 3 templates a template bootstrap has only 10 different draws: its intervals are coarse. For γ they are wider "
      "than the pair intervals (median 4×, up to 19×): the slot push depends on the wording. For the B coefficients they "
      "are mostly narrower (median 0.45×; wider in 20%): D hardly moves between wordings (agreement 0.94–0.99, task 8).",
      "- The one-template domains (synthetic cars, real laptops) have pair intervals only; for γ the wording would widen "
      "them most (task 9).",
      "- p is below 0.002 for nearly every coefficient: with this much data p says little; read the intervals."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")
print(T3.round(2).to_string())
print(T4.round(2).to_string())
print(T5.round(2).to_string())
print(T5d.round(2).to_string())
print(r_direct, r_total, r_meas)
print(gs.round(2).to_string())
