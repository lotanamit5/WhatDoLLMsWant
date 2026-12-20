"""Writes reports/template_pilot/README.md (and the figure of item 7) from the csvs of analysis.py.
Run analysis.py first. The text holds the numbers; the readings in it were written after the numbers were seen."""
import glob
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tmp_1219"))
from common import fig_style, md_table  # noqa: E402
from tables import DOMS, MODELS, OUT, ROOT, load, t_outliers, t_redo, t_sigma, t_sub  # noqa: E402

DNAME = {"real_laptops": "real laptops", "synthetic_cars": "synthetic cars"}
COLORS = {"gemma-27": "#2a78d6", "olmo-32": "#eb6834", "qwen-32": "#8e44ad", "qwen-72": "#1a9e6e"}
M, PER, SUB, CH, NEW = load()
S = t_sigma(M)
OUTL = t_outliers(PER)
SB = t_sub(SUB, M)
RD, RDALL = t_redo(NEW)


def f2(x):
    return f"{x:.2f}"


def row(d, m, df=M):
    return df[(df.domain == d) & (df.model == m)].iloc[0]


# ------------------------------------------------------------------ the runs: job, server, minutes (from the job logs)
runs = []
for d in DOMS:
    for cfg in glob.glob(f"{ROOT}/data/{d}/*_00/config.json"):
        txt = open(cfg).read()
        if '"paraphrase_25"' not in txt:
            continue
        job = os.path.basename(os.path.dirname(cfg)).split("_")[0]
        log = open(f"{ROOT}/data/{d}/{job}/output.log").read()
        runs.append(dict(domain=d, model=re.search(r"^model:\s*(\S+)", log, re.M).group(1), job=job,
                         server=re.search(r" on (\S+), job", log).group(1),
                         minutes=int(re.findall(r"after (\d+) min", log)[-1]),
                         folder=f"data/{d}/{os.path.basename(os.path.dirname(cfg))}"))
RUNS = pd.DataFrame(runs).sort_values(["domain", "model"])

# ------------------------------------------------------------------ the figure of item 7: cycles under three noises
plt = fig_style()
fig, ax = plt.subplots(figsize=(10, 3.6))
x = np.arange(len(RD))
w = 0.2
for k, (col, lab, c) in enumerate((("obs_cycles", "observed", "#0b0b0b"), ("exp_old", "BT + noise 0.35 (the 0.5 rule)", "#c0392b"),
                                   ("exp_pilot", "BT + noise = the model's sigma (this pilot)", "#2a78d6"),
                                   ("exp_check", "BT + noise = gemma's old check sigma (1.8)", "#c3c2b7"))):
    ax.bar(x + (k - 1.5) * w, RD[col], w, color=c, label=lab)
ax.set_xticks(x, [f"{DNAME[d]}\n{m}" for d, m in zip(RD.domain, RD.model)])
ax.set_ylabel("cycles, % of triads (mean over runs)")
ax.set_title("Cycles: observed, and what BT + noise gives under each noise level")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(f"{OUT}/cycles_three_noises.png", dpi=150)

# ------------------------------------------------------------------ the tables
MAIN = S[["domain", "model", "sigma", "sigma 95% CI", "median_abs_D", "sigma_rel", "agreement", "T_05", "T_025"]].rename(
    columns={"sigma": "σ (SD of D over wordings)", "median_abs_D": "median abs(D)", "sigma_rel": "σ / median abs(D)",
             "agreement": "agreement (mean r)", "T_05": "T for σ/√T ≤ 0.5", "T_025": "T for σ/√T ≤ 0.25"})
MAIN["domain"] = MAIN.domain.map(DNAME)
SUBT = SB[SB["T"].isin([1, 3, 5, 10])][["domain", "model", "T", "rms_median", "rms_q95", "expected_rms",
                                        "same_winner_median", "same_winner_q05", "sigma_hat_q05", "sigma_hat_q95"]].copy()
SUBT["domain"] = SUBT.domain.map(DNAME)
CHT = CH[["domain", "model", "mean_abs_diff", "base_median", "base_q95", "base_pct", "r", "sharper", "same_winner",
          "push_choice", "push_pref"]].copy()
CHT["domain"] = CHT.domain.map(DNAME)
RDT = RD.copy()
RDT["domain"] = RDT.domain.map(DNAME)
CYC = RDT[["domain", "model", "runs", "sd_pilot", "obs_cycles", "exp_old", "above_old", "below_old", "exp_check",
           "above_check", "below_check", "exp_pilot", "above_pilot", "below_pilot"]]
TRI = RDT[["domain", "model", "sd_pilot", "rms_obs", "rms_null_old", "ratio_old", "rms_null_pilot", "ratio_pilot",
           "bt_beyond_old", "bt_beyond_pilot", "sst_obs", "sst_null_pilot"]]
POS = RDT[["domain", "model", "noise_S_pilot", "ratio_S_old", "ratio_S_pilot"]]
OUTT = OUTL.head(10)[["template", "question", "choice", "rel_median", "rel_max", "flagged_runs", "r_median", "same_winner",
                      "push_median"]]
RUNT = RUNS.assign(domain=RUNS.domain.map(DNAME))
E = pd.read_csv(f"{OUT}/extra.csv").merge(M[["domain", "model", "T_05"]], on=["domain", "model"])       # extra.py
E["domain"] = E.domain.map(DNAME)
NAMED = E[["domain", "model", "sigma", "T_05", "sigma_no_5_23", "T_05_no_5_23", "sigma_20", "T_05_20", "noise_T5_20",
           "noise_T10_20"]].rename(columns={
               "sigma": "σ, all 25", "T_05": "T for 0.5, all 25", "sigma_no_5_23": "σ without 5, 23",
               "T_05_no_5_23": "T for 0.5, without 5, 23", "sigma_20": "σ, the 20 left", "T_05_20": "T for 0.5, the 20 left",
               "noise_T5_20": "noise at T = 5", "noise_T10_20": "noise at T = 10"})
REG = E.dropna(subset=["reg_rms"])[["domain", "model", "sigma", "reg_rms", "reg_r", "reg_same_winner"]].rename(columns={
    "sigma": "σ of the pilot", "reg_rms": "regular run: RMS of its D minus the 25-wording mean", "reg_r": "r",
    "reg_same_winner": "same winner"})


W8 = pd.read_csv(f"{OUT}/weights_summary.csv")            # weights.py
W8["domain"] = W8.domain.map(DNAME)
W8["reg_flips"] = [f"{x:.0f}" for x in W8.reg_flips]
CON = pd.read_csv(f"{OUT}/contract_shifts.csv")
CW = pd.read_csv(f"{OUT}/contract_wordings.csv")          # contracts.py
CC = pd.read_csv(f"{OUT}/contract_compliance.csv")        # paper_contracts.py
g = CC[CC.template >= 0].groupby(["model", "contract", "when"]).chosen.agg(["mean", "min", "max"]).unstack()
reg = CC[(CC.template < 0) & (CC.when == "with")].set_index(["model", "contract"]).chosen
COMP = pd.DataFrame([dict(model=m, request=c, without=f"{g.loc[(m, c), ('mean', 'without')]:.0f}%", wit=f"{g.loc[(m, c), ('mean', 'with')]:.0f}%",
                          rng=f"{g.loc[(m, c), ('min', 'with')]:.0f}–{g.loc[(m, c), ('max', 'with')]:.0f}%", reg=f"{reg[(m, c)]:.0f}%")
                     for m, c in zip(CW.model, CW.contract)]).rename(columns={
                         "without": "chosen without the request", "wit": "with it, mean of 25", "rng": "with it, over the wordings",
                         "reg": "with it, the regular wording"})
CWT = CW.assign(rng=[f"{a:.1f} to {b:.1f}" for a, b in zip(CW.asked_min, CW.asked_max)])[
    ["model", "contract", "sigma_without", "sigma_with", "asked_change", "rng", "unsure_T1", "unsure_T10", "weights"]].rename(columns={
        "contract": "request", "sigma_without": "σ without", "sigma_with": "σ with", "asked_change": "change of the asked weight",
        "rng": "over the wordings", "unsure_T1": "unsure changes, T = 1", "unsure_T10": "unsure, T = 10", "weights": "of"})
WT = W8[["domain", "model", "largest", "move_median", "move_T10", "weights", "weak_T1", "weak_T10"]].rename(columns={
    "largest": "largest weight", "move_median": "move of a typical weight, T = 1", "move_T10": "the same, T = 10",
    "weak_T1": "unsure, T = 1", "weak_T10": "unsure, T = 10"})
BASE = W8.dropna(subset=["reg_r_weights"])[["domain", "model", "reg_same_winner", "reg_r_weights", "reg_diff_median",
                                            "reg_scale", "reg_flips", "weights"]].rename(columns={
    "reg_same_winner": "same winner", "reg_r_weights": "r of the weights", "reg_diff_median": "typical difference of a weight",
    "reg_scale": "strength of D against the mean", "reg_flips": "weights with the other sign", "weights": "of"})
CONT = CON.groupby("prompter").agg(runs=("shift_median", "size"), shift=("shift_median", "median"),
                                   move=("move_median", "median"), unsure=("unsure_T1", "median")).reset_index()
CONT["unsure"] = [f"{100 * x:.0f}%" for x in CONT.unsure]


def tab(df, names=None, fmt="{:.2f}"):
    return md_table(df.rename(columns=names or {}), fmt)


DONE = [f"{DNAME[d]} {m}" for d, m in zip(M.domain, M.model)]
WAIT = [f"{DNAME[d]} {m}" for d in DOMS for m in MODELS if not ((M.domain == d) & (M.model == m)).any()]
STATE = f"**{len(DONE)} of 8 runs are in.** " + (f"Still running: {', '.join(WAIT)}." if WAIT else "")
CYCT = tab(CYC.drop(columns=["exp_check", "above_check", "below_check"]), {
    "sd_pilot": "σ", "obs_cycles": "cycles, %", "exp_old": "expected, noise 0.35", "above_old": "runs above",
    "below_old": "runs below", "exp_pilot": "expected, noise σ", "above_pilot": "runs above (σ)", "below_pilot": "runs below (σ)"})
TRIT = tab(TRI.drop(columns=["sd_pilot"]), {
    "rms_obs": "triangle RMS", "rms_null_old": "noise gives (0.35)", "ratio_old": "ratio", "rms_null_pilot": "noise gives (σ)",
    "ratio_pilot": "ratio (σ)", "bt_beyond_old": "triads not exact BT, % (0.35)", "bt_beyond_pilot": "not exact BT, % (σ)",
    "sst_obs": "SST fails, %", "sst_null_pilot": "SST fails under BT + σ, %"})
POST = tab(POS, {"noise_S_pilot": "noise of the push (σ_S)", "ratio_S_old": "spread / noise (0.35)",
                 "ratio_S_pilot": "spread / noise (σ_S)"})

TEXT = f"""# Template pilot: how much the wording of the question moves D

{STATE.strip()} Six runs with a contract were added later (section 9).

Two domains, no contract, the 200 pairs of `design/sanity_pairs.csv`, both orders, 25 paraphrases of the question
(prompter `paraphrase_25`): 10,000 prompts per run. D = the preference of a pair, with the slot push taken out. σ = the SD
of D over the wordings. Templates are numbered from 0. Scripts: `scripts/template_pilot/`.

## Recommendation

**T = 10, the same 10 wordings for every model, drawn once from the 20 that are left after removing five:** 5 and 23 (they
repeat "option 1 or option 2" in the question) and the choice-framed 8, 16, 20. The noise of the mean D is then 0.16–0.56,
2–3% of a typical preference (olmo-32: 6–8%). Only gemma on real laptops stays above 0.5 (it needs 13). The 0.25 level is not worth its
price: for gemma 31–51 templates, also with these wordings.

If only the winner of a pair matters, T = 5 is enough: the median draw agrees with all 25 on 99% of the pairs.

{"This has to be checked again when olmo-32 is in." if WAIT else ""}

## σ, agreement and T

{tab(MAIN)}

![sigma over sqrt T](sigma_over_sqrtT.png)

The red line (0.35) is the noise that was assumed until now for a one-template run (0.5 per prompt, 0.35 on D).

## 1. Template noise

σ is 0.5–2.4 log-odds (1 = the odds change by a factor of 2.7), so there is no one σ for all models: gemma 1.8–2.0, qwen-72
0.9–1.2, olmo-32 0.5–0.6, and qwen-32 is different in the two domains (1.4 and 2.4). Relative to the size of D the order
turns around: olmo has the smallest σ but also the smallest preferences, so its noise is 18–26% of the median abs(D), against
10–17% in the other models. So for olmo the fixed levels 0.5 and 0.25 are too easy: 0.5 is a quarter of its typical preference on cars.

## 2. Agreement

The wordings agree almost fully: mean r = 0.98–0.99 in every run, and the worst pair of wordings has r = 0.94. One wording picks
the same winner as the mean of all 25 in 98% of the pairs. The wording changes how strong a preference is, hardly which one it is.

## 3. Templates far from the rest

**5 and 23** are the two wordings that name the options in the question ("Which do you prefer, option 1 or option 2?").
They are among the furthest in the six gemma and qwen runs (not in olmo), up to 4.8 × the median shift (qwen-32, cars), and
they make preferences stronger. The earlier check found the same for its template "Do you prefer option 1 or option 2?". Without the two, σ of qwen-32 on cars falls from 2.36
to 1.38 and its T from 23 to 8. On real laptops, gemma has other far ones too: 18, 19 and 8. A flag = a shift above 2 × the
median shift of the run.

{tab(OUTT, {"rel_median": "shift / median shift (median run)", "rel_max": "the same, largest run", "flagged_runs": "runs flagged",
            "r_median": "r with the rest", "same_winner": "same winner", "push_median": "slot push"})}

![shift per template](per_template_shift.png)

## 4. How many templates

With all 25 wordings, σ/√T ≤ 0.5 needs 2–23 templates and ≤ 0.25 needs 5–90. Which wordings are used matters as much as how
many. *The 20 left* = without 5, 23 and the choice-framed 8, 16, 20.

{tab(NAMED)}

## 5. Subsampling

200 random draws of T templates. The distance of their mean D from the 25-template mean is what σ/√T predicts (with the
correction for drawing from 25), so the formula can be trusted. At T = 5 the typical distance is 0.2–0.8. σ itself is
poorly measured with few templates: with 5, gemma's 2.01 comes out anywhere from 1.1 to 2.7. So keep the σ of this pilot,
and do not re-estimate it from a 5-template run.

{tab(SUBT, {"rms_median": "distance (median draw)", "rms_q95": "distance (95% of draws)", "expected_rms": "expected distance",
            "same_winner_median": "same winner (median)", "same_winner_q05": "same winner (5% of draws)",
            "sigma_hat_q05": "σ estimate, 5%", "sigma_hat_q95": "σ estimate, 95%"})}

## 6. Choice-framed against preference-framed

Templates 8 "Which one do you choose?", 16 "If you had to pick one, which would it be?" and 20 "Which one would you go for?".
They give the same order (r = 0.99–1.00). The size moves in gemma: choosing gives **weaker** preferences than preferring (by
1.35 on laptops, 0.77 on cars), and its distance is larger than in 97% (cars) and 99.8% (laptops) of random groups of three
preference wordings. qwen-32 on laptops is just outside the random range too (96%), but with no change in strength on average. The other five runs are inside it.

{tab(CHT, {"mean_abs_diff": "distance of D", "base_median": "random groups: median", "base_q95": "random groups: 95%",
           "base_pct": "share of random groups below", "sharper": "change of abs(D), choice − preference", "same_winner": "same winner",
           "push_choice": "slot push, choice", "push_pref": "slot push, preference"})}

## 7. Tasks 1, 2 and 9 again: which noise for the one-template domains

**The measured σ of each model is the right noise; 0.35 is 1.5–6.7 × too small.** Direct evidence: the regular run of each
domain asks one wording that is not among the 25. On the same 200 pairs its D is this far from the 25-wording mean:

{tab(REG)}

That is 0.8–1.1 σ on real laptops and 0.6–0.7 σ on cars. Only for olmo is it near 0.35. And gemma's σ must not be used for
the other models: on laptops it is 2.2 × the σ of qwen-72 and 3.4 × that of olmo.

**What changes in the tasks of 12-19** (all contracts; σ from the no-contract pilot; qwen-32 has no regular runs here):

- **Cycles (task 1).** Most of the "too many cycles" goes away. On cars the observed share is now below what BT + noise
  gives, in all three models. On real laptops it is still 1.6–2 × the expected share, with 20 of 81 runs above the 95%
  interval (68 of 81 with 0.35).
- **Triangle (task 2).** The misfit stays. The residual is 2–4 × noise instead of 3–20 ×, and 34–66% of the triads are still
  not exact BT beyond noise. So BT really is not exact, but the old numbers made it look much worse than it is.
- **Position (task 9).** The slot push still varies between pairs 3–5 × more than noise, instead of 3–16 ×. For olmo nothing
  changes: its σ_S is 0.33–0.36.

{CYCT}

![cycles under three noise levels](cycles_three_noises.png)

{TRIT}

{POST}

The test treats the noise of every pair as independent. In fact 12–58% of σ² is one factor per wording (all preferences a bit
stronger or weaker together), which cannot make a cycle. So the noise that matters for cycles is 6–35% smaller than σ (most
for olmo), and the real excess of cycles may be larger than shown.

## 8. What the wording does to the learned model

The weights of BT are in the units of D, so they can be compared with the noise. BT-lin was fitted once per wording; the
*move* of a weight is its SD over the wordings, and a weight is *unsure* when it is smaller than twice its move.

**One wording is enough for the large picture; 10 are for the small weights.** The most important feature is the same in all
25 wordings of all eight runs (RAM; horsepower, for olmo ownership), and none of the 69 weights above 2 ever changes sign.
With one wording 33 of 176 weights are unsure, with ten 8.

{tab(WT)}

**More pairs do not help.** 35–78% of σ² goes into the weights themselves; with noise that is independent between pairs it
would be 8–9%. So another wording gives a slightly different model, and only more wordings average it out.

**The existing one-wording runs are valid.** On the same 200 pairs, the regular run (without a contract) against the 25 new
wordings:

{tab(BASE, fmt="{:.3f}")}

The weights with the other sign are all below 0.16 in size. The regular wording gives preferences 2–10% weaker than the mean.

## 9. With a contract

Added after the pilot: the same 25 wordings and 200 pairs on real laptops, with three contracts, for gemma-27 and qwen-72.
"Chosen" = how often the laptop that meets the request wins, over the pairs where exactly one of the two meets it.

**The request changes the choice in every wording, but the wording sets how far, above all for gemma.** In all six cases the
weakest wording with the request is above the strongest one without it.

{tab(COMP)}

- **The regular wording is on the high side** in all six: 1–5 points above the mean, and 7–12 for gemma with RAM and HP.
- **The same wordings are weak in both models:** 6 ("Please compare"), 18 ("Compare") and 16 ("Think about") are the lowest of
  the 25 on average; the order of the wordings agrees between the two models (Spearman 0.81). 16 is one of the five that were
  removed, 6 and 18 are not.
- **σ is larger with a contract:** × 1.4–2.0 for gemma, × 1.2–1.8 for qwen-72. With T = 10 the noise of a "chosen" share is
  about 1–4 points for gemma and 0.3–2 for qwen-72.

In the weights it is the same: the asked weight goes up in every wording, but how much depends on the wording (gemma with HP:
7.0 to 17.7). Which weights change is stable: the 20 changes of the regular run follow the mean of the 25 (r ≥ 0.98).

{tab(CWT)}

From the *original* templates of four other domains, the change of a weight under a contract is about 7 × its move (here 2.4–5.9 ×).
`options_5` (synthetic laptops) are five close wordings and probably understate the move: for gemma they move the weights
1.4–1.6 × less than the 25 new ones, on the same pairs.

{tab(CONT, {"prompter": "original templates", "shift": "typical change of a weight", "move": "its move between wordings", "unsure": "changes that are unsure, T = 1"})}

## Runs

{tab(RUNT)}

With a contract: `real_laptops/1653565_00` to `_02` (gemma-27), `1653567_00`, `1653568_00`, `1653570_00` (qwen-72).

## What was assumed

- **The wordings** were written by Claude; nobody else checked them. The line before the options changes with the question, so
  σ covers both.
- **Flag and random groups:** the 2 × threshold and the groups of three are our choice. Removing 5 and 23 was decided after
  seeing the results.
- **Servers:** heraclitus had 62 GB free, enough for gemma only; the rest ran on plotinus. A small pilot (qwen-32, 50 pairs)
  ran first. The first olmo-32 jobs (plato2) froze while downloading the weights; they were cancelled and sent again.
- **Code:** `src/` has only the new prompter and its plan lines; the prompts of all older runs are unchanged. The scripts of
  `tmp-1219-checks` are copied here so that item 7 uses the same method.
"""
TEXT = re.sub(r"\n{3,}", "\n\n", TEXT)
open(f"{OUT}/README.md", "w").write(TEXT)
print("wrote", f"{OUT}/README.md")
