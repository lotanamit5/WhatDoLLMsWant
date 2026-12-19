"""The pages of tasks 1, 2 and 6 (2026-12-19), from the tables triads.py wrote. Also the compression check of task 2
(observed only): in a transitive triad x > y > z, BT says D_xz = D_xy + D_yz; compression = |D_xy| + |D_yz| - |D_xz|
(> 0: the long edge is shorter than the two short ones together, as on a scale with a ceiling).
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import DOM_COLORS, OUT, REPORTS, fig_style, load, measured, md_table, triads  # noqa: E402

A = pd.read_csv(f"{OUT}/triads_all_runs.csv")
S1 = pd.read_csv(f"{OUT}/triads_t1_template_sigma.csv")
TOP = pd.read_csv(f"{OUT}/2_triangle/worst_triads.csv")
A["ratio"] = A.obs_cycles / A.exp_cycles
A["above"] = A.obs_cycles > A.hi_cycles
A["below"] = A.obs_cycles < A.lo_cycles
plt = fig_style()
pct = lambda v: "" if pd.isna(v) else f"{100 * v:.2f}%"      # noqa: E731

# ------------------------------------------------------------------ compression (task 2), observed
comp = []
for d, m in REPORTS:
    R = load(d, m)
    for cid, run in R["runs"].items():
        D = run["D"]
        i, j = measured(D)
        tri = triads(i, j, R["NI"])
        if len(tri) == 0:
            continue
        a, b, c = tri.T
        x, y, z = D[a, b], D[b, c], -D[a, c]
        sx, sy, sz = np.sign(x), np.sign(y), np.sign(z)
        trans = ~((sx == sy) & (sy == sz)) & (sx != 0) & (sy != 0) & (sz != 0)
        ax_, ay, az = np.abs(x), np.abs(y), np.abs(z)
        longe = np.where(sy == sz, ax_, np.where(sx == sz, ay, az))
        chain = ax_ + ay + az - longe
        cm = (chain - longe)[trans]
        comp.append(dict(domain=d, model=m, contract=cid, compression_mean=cm.mean(),
                         compressed_share=(cm > 0).mean(), long_over_chain=np.median(longe[trans] / chain[trans])))
COMP = pd.DataFrame(comp)
A = A.drop(columns=[c for c in COMP.columns if c in A and c not in ("domain", "model", "contract")])
A = A.merge(COMP, on=["domain", "model", "contract"], how="left")
A.to_csv(f"{OUT}/triads_all_runs.csv", index=False)

# ================================================================== task 1
O = f"{OUT}/1_cycles"
none = A[A.contract == "none"].set_index(["domain", "model"])
g = A.groupby(["domain", "model"])
T1 = pd.DataFrame({
    "T": g["T"].first(), "triads (median)": g.triads.median(), "noise SD of D": g.noise_sd_D.median(),
    "none: observed": none.obs_cycles.map(pct), "none: expected": none.exp_cycles.map(pct),
    "none: 95% interval": [f"{pct(lo)} – {pct(hi)}" for lo, hi in zip(none.lo_cycles, none.hi_cycles)],
    "runs": g.size(), "all runs: observed (mean)": g.obs_cycles.mean().map(pct),
    "all runs: expected (mean)": g.exp_cycles.mean().map(pct),
    "runs above / below the interval": [f"{a} / {b}" for a, b in zip(g.above.sum(), g.below.sum())],
    "observed / expected (median)": g.ratio.median()}).reset_index()
s1 = S1.groupby(["domain", "model"]).agg(exp=("exp_cycles", "mean"), lo=("lo_cycles", "mean"), hi=("hi_cycles", "mean"),
                                         noise=("noise_sd_D", "first")).reset_index()
s1 = s1.merge(A[A["T"] == 1].groupby(["domain", "model"]).agg(obs=("obs_cycles", "mean"), exp05=("exp_cycles_sd05", "mean"),
                                                             exp035=("exp_cycles", "mean")).reset_index())
s1t = pd.DataFrame({"domain": s1.domain, "model": s1.model, "observed (mean)": s1.obs.map(pct),
                    "noise 0.35": s1.exp035.map(pct), "noise 0.5": s1.exp05.map(pct),
                    "noise = template check": [f"{pct(e)} (σ {n:.2f})" for e, n in zip(s1.exp, s1.noise)]})
fig, ax = plt.subplots(figsize=(6.4, 4.4))
for dom, gg in A.groupby("domain"):
    ax.scatter(100 * gg.exp_cycles, 100 * gg.obs_cycles, s=14, color=DOM_COLORS[dom], label=dom, alpha=0.8, edgecolor="none")
for dom, gg in S1.merge(A[["domain", "model", "contract", "obs_cycles"]]).groupby("domain"):
    ax.scatter(100 * gg.exp_cycles, 100 * gg.obs_cycles, s=16, facecolor="none", edgecolor=DOM_COLORS[dom], lw=0.8)
hi = 100 * max(A.obs_cycles.max(), A.exp_cycles.max(), S1.exp_cycles.max()) * 1.05
ax.plot([0, hi], [0, hi], color="#898781", lw=1, ls=(0, (4, 3)))
ax.set_xlabel("expected under BT + noise, % of the triads (mean of 500 draws)\n"
              "hollow: one-template domains with the template-check noise")
ax.set_ylabel("observed, % of the triads")
ax.set_title("Cycles: observed against what BT + noise gives")
ax.legend(fontsize=7.5)
fig.tight_layout()
fig.savefig(f"{O}/cycles_obs_vs_exp.png", dpi=150)
L = ["# Task 1 — cycles against what BT expects", "",
     "**Computed.** Per run: the share of cyclic triads (A>B>C>A or the reverse) by the sign of D, over every triad "
     "with all three pairs measured — `report.py` `cycles()`, reproduced exactly (max difference 1e−16 over 457 runs). "
     "Expected: a parametric bootstrap from BT-full (γ + β_a − β_b; γ cancels in D): D = β_a − β_b + noise per pair, "
     "the share again, B = 500. Noise SD of D = the run's template noise / √T (T ≥ 2), or 0.5 / √2 = 0.35 when T = 1 "
     "(0.5 = the noise of one prompt). Every run of the 21 reports (457).", "",
     "One row per (domain, model): the no-contract run, then all the runs. Every run: "
     "[../triads_all_runs.csv](../triads_all_runs.csv) (columns obs_cycles, exp_cycles, lo_cycles, hi_cycles).", "",
     md_table(T1, "{:.2f}"), "", "![cycles](cycles_obs_vs_exp.png)", "",
     "## The one-template domains: the expected share with other noise levels", "",
     "Mean over the runs. *Template check* = the noise of D of one template measured on the gemma-27 template check "
     "of the domain (task 8) — what another wording would move; olmo / qwen were not measured, so it is gemma's.", "",
     md_table(s1t), "",
     "## Caveats", "",
     "- Cycles are rare everywhere (0–3.4%); with expected shares near 0, observed / expected is unstable (a few "
     "cycles in 34,000 triads give a ratio of 10+). Read the counts above / below the interval.",
     "- The area rugs have ~190 triads per run (2,000 of 65,703 pairs measured): their intervals are wide.",
     "- For T = 1 the answer depends on the noise level: with 0.35 (or 0.5) most runs have more cycles than BT + noise "
     "gives; with the template-check noise (1.75–1.83) BT + noise gives about as many as observed for gemma and more "
     "for olmo and qwen (that noise was measured on gemma only, and olmo's D are small)."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")

# ================================================================== task 2
O = f"{OUT}/2_triangle"
T2 = pd.DataFrame({
    "none: mean abs Δ": none.obs_abs_mean, "none: RMS": none.obs_rms, "none: 95th pct": none.obs_q95,
    "none, noise only: mean abs Δ": none.exp_abs_mean, "noise only: RMS": none.exp_rms,
    "noise only: 95th pct": none.exp_q95,
    "all runs: RMS (median)": g.obs_rms.median(), "noise only: RMS (median)": g.exp_rms.median(),
    "RMS / noise RMS (median)": (A.obs_rms / A.exp_rms).groupby([A.domain, A.model]).median(),
    "compression (mean, none)": none.compression_mean, "compressed share (none)": none.compressed_share,
    "long / (two short), median, none": none.long_over_chain}).reset_index()
fig, ax = plt.subplots(figsize=(6.4, 4.4))
for dom, gg in A.groupby("domain"):
    ax.scatter(gg.exp_rms, gg.obs_rms, s=14, color=DOM_COLORS[dom], label=dom, alpha=0.8, edgecolor="none")
lo, hi = A[["exp_rms", "obs_rms"]].min().min() * 0.8, A[["exp_rms", "obs_rms"]].max().max() * 1.2
ax.plot([lo, hi], [lo, hi], color="#898781", lw=1, ls=(0, (4, 3)))
ax.text(hi / 1.5, hi / 1.5 * 0.75, "= noise only", color="#898781", fontsize=8, ha="right")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("RMS of Δ under BT + noise (log-odds)")
ax.set_ylabel("RMS of Δ, observed (log-odds)")
ax.set_title("Triangle residual Δ = D_ab + D_bc + D_ca: every run")
ax.legend(fontsize=7.5)
fig.tight_layout()
fig.savefig(f"{O}/rms_obs_vs_noise.png", dpi=150)
L = ["# Task 2 — triangle residual: mean, RMS and 95th percentile", "",
     "**Computed.** Per run, every triad with three measured pairs: Δ(a,b,c) = D_ab + D_bc + D_ca (log-odds, the order "
     "averaged out; `goodness_of_fit.py` `intransitivity_mean_abs`). BT says Δ = 0. Mean |Δ|, RMS and the 95th "
     "percentile of |Δ|; *noise only* = the same three under the bootstrap of task 1 (BT-full + noise). "
     "**Compression** (observed): in a transitive triad x > y > z, |D_xy| + |D_yz| − |D_xz|; above 0 = the long edge is "
     "shorter than the two short ones together; *compressed share* = the share of transitive triads where it is above 0.",
     "", md_table(T2, "{:.2f}"), "", "![rms](rms_obs_vs_noise.png)", "",
     "Every run: [../triads_all_runs.csv](../triads_all_runs.csv) (obs_abs_mean, obs_rms, obs_q95, exp_*; compression_mean, "
     "compressed_share, long_over_chain).", "",
     "## The 10 worst triads, no-contract runs", "",
     "Every run: [worst_triads.csv](worst_triads.csv). D in log-odds; cycle = the three signs agree.", ""]
for (d, m), gg in TOP[TOP.contract == "none"].groupby(["domain", "model"], sort=False):
    L += [f"<details><summary>{d} × {m}</summary>", "",
          md_table(gg[["rank", "item_a", "item_b", "item_c", "D_ab", "D_bc", "D_ca", "delta", "cycle"]], "{:+.1f}"),
          "", "</details>", ""]
L += ["## Caveats", "",
      "- The noise-only numbers use the noise of task 1; for T = 1 that is 0.35. With the template-check noise instead "
      "(1.75–1.83, noise-only RMS 3.0–3.2), gemma and qwen stay above it in every run; olmo (RMS 2.1–2.6) does not "
      "([../triads_t1_template_sigma.csv](../triads_t1_template_sigma.csv)).",
      "- Most of the residual is one-sided: compression. A scale with a ceiling (log-odds that stop growing for the "
      "pairs the model is surest about) gives exactly this; noise gives a compressed share of 50%.",
      "- Δ is in log-odds, so a model with large D (gemma: median |D| 13–22) has large Δ; RMS / noise RMS is the number "
      "to compare across models.",
      "- Area rugs: ~190 triads per run."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")

# ================================================================== task 6
O = f"{OUT}/6_hierarchy"
TESTS = [("rum", "RUM triangle"), ("cycles", "WST (= cycles)"), ("mst", "MST (extra)"), ("sst", "SST"),
         ("bt_beyond", "exact BT beyond noise")]
L = ["# Task 6 — hierarchy of assumption tests", "",
     "**Computed.** Per run, on the triads with three measured pairs, P = win rate = sigmoid(D). The share of triads "
     "that violate each, weakest first:", "",
     "- **RUM** (a mixture of rankings): 1 ≤ P(a>b) + P(b>c) + P(c>a) ≤ 2.",
     "- **WST** (weak stochastic transitivity): P(a>b) ≥ ½ and P(b>c) ≥ ½ ⇒ P(a>c) ≥ ½. A violation is exactly a cycle "
     "of task 1.",
     "- **MST** (moderate, added): P(a>c) ≥ min(P(a>b), P(b>c)).",
     "- **SST** (strong): P(a>c) ≥ max(P(a>b), P(b>c)). A cycle violates MST and SST too.",
     "- **Exact BT**: |Δ| of task 2 above the 95th percentile of |Δ| under BT + noise (so 5% under BT).", "",
     "RUM is not inside WST (neither implies the other); the order is the usual one. Every cell: observed, and in "
     "brackets the share under BT + noise (the bootstrap of task 1, mean of 500 draws). *none* = the no-contract run; "
     "*all* = the mean over every run of the model.", ""]
for dom, gd in A.groupby("domain"):
    rows = []
    for m, gm in gd.groupby("model"):
        for lab, sub in (("none", gm[gm.contract == "none"]), (f"all ({len(gm)})", gm)):
            r = {"model": m, "runs": lab}
            for k, name in TESTS:
                r[name] = f"{100 * sub[f'obs_{k}'].mean():.1f}% ({100 * sub[f'exp_{k}'].mean():.1f}%)"
            rows.append(r)
    L += [f"### {dom}", "", md_table(pd.DataFrame(rows)), ""]
agg = pd.DataFrame([dict(domain=d, test=name, observed=gd[f"obs_{k}"].mean(), null=gd[f"exp_{k}"].mean())
                    for d, gd in A.groupby("domain") for k, name in TESTS])
fig, axes = plt.subplots(1, len(TESTS), figsize=(13, 3.4), sharey=False)
doms = sorted(A.domain.unique())
for ax, (k, name) in zip(axes, TESTS):
    sub = agg[agg.test == name].set_index("domain").reindex(doms)
    x = np.arange(len(doms))
    ax.bar(x - 0.2, 100 * sub.observed, width=0.38, color=[DOM_COLORS[d] for d in doms])
    ax.bar(x + 0.2, 100 * sub.null, width=0.38, color="none", edgecolor=[DOM_COLORS[d] for d in doms], lw=1.2)
    ax.set_xticks(x, [{"area_rugs": "rugs", "office_chairs": "chairs", "real_laptops": "real\nlaptops",
                       "real_stocks": "stocks", "synthetic_cars": "cars", "synthetic_laptops": "synth.\nlaptops"}[d]
                      for d in doms], fontsize=7)
    ax.set_title(name, fontsize=9)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("% of the triads that violate it\nfilled = observed, outline = BT + noise")
fig.suptitle("Assumption tests, weakest to strongest (mean over every run of every model)", x=0.01, ha="left",
             fontsize=10, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{O}/hierarchy.png", dpi=150)
L += ["![hierarchy](hierarchy.png)", "",
      "Every run: [../triads_all_runs.csv](../triads_all_runs.csv) (obs_rum, obs_cycles, obs_mst, obs_sst, obs_bt_beyond, "
      "and exp_* for the null).", "",
      "## Caveats", "",
      "- WST, MST and SST compare probabilities with ≥, so noise alone breaks them near ties: the bracket is the number "
      "to compare with, not 0.",
      "- *Exact BT* depends on the noise level fully; for T = 1 it is 0.35 (task 1). With the template-check noise the "
      "threshold is about 5 times higher.",
      "- P = sigmoid(D) treats D as calibrated log-odds; the scores are log-probabilities of one token, so it is a "
      "working assumption."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")
print(T1.to_string())
print(T2.round(2).to_string())
print(agg.round(3).to_string())
