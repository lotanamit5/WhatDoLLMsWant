# Pipeline, part 2 — from data to a report: the decisions so far

What was decided about the **metrics, the preference models and the report**. Part 1 (collecting the data) is in
[pipeline_part1_collection.md](pipeline_part1_collection.md).

**Started 2026-12-02** (it was on hold while part 1 was built): `scripts/report.py` now reads the domain and the runs
through the pipeline, and its first part — the base preferences — is made for every domain. The contract sections
(3 to 5) are still the first draft; they are built after the metrics and the preference models are chosen.

How to use this file: it is the reference for "what did we decide". Rewrite it in place when a decision changes
(and say why in `docs/progress.md`). The entry in brackets is where the full story is.

---

## 1. What the report is for

- Every (domain, model) gets **the same report**: same sections, same figures. No code per domain.
- The reports must be comparable across models, domains, families and sizes (the **cross-analysis**, not designed yet).
  That is why every report writes `numbers.csv`, one row per number.
- Lotan's requirement (11-23): **sharp and short**. It must be easy to see which behaviours hold, and in what way.
  My reports tend to be over-complicated — keep them down.
- The structure follows the 2026-11-18 whiteboard with Nir. The conjecture has three parts:
  1. models **have** effective preferences;
  2. models **comply** (mostly) with partial preferences;
  3. models **complete** the contract with their own preferences (consistency).
- The metrics named on the whiteboard: **compliance, consistency (inner / outer), sharpness, agreement** (between
  templates, between models). The five "behaviours" of the first draft were my own choice and are **not agreed**.

## 2. The format (agreed 11-23)

| What | Decision |
|---|---|
| Unit | one report per (domain, model): `python scripts/report.py <domain> <model>` |
| The code (Lotan, 12-27) | `reports/helpers/`, one file per topic (section 7); `scripts/report.py` is only the command: it calls the steps in order |
| Setting (12-02) | a report is for one (rep, frame, prompter). Default: the one with the most runs of the model; another one with `--rep / --frame / --prompter`, written to `reports/<domain>/<model>__<rep>__<frame>__<prompter>/`. The page names its setting. |
| **The names on the page (Lotan, 12-29)** | *condition* = the whole text z the model gets, a set of *requests*; *conditional preferences* / *base preferences* = with z / with none; *rule* = RUM, WST, MST, SST. The word *contract* is not used on the page (Nir). The code and the columns of `numbers.csv` keep it. The formal definitions are in [metric_definitions.md](metric_definitions.md). |
| **The new order (Lotan, 12-29), in progress** | Six parts, data and models apart: 1 summary (three questions, one number each: clear preferences, compliance, consistency; decided last), 2 the model has preferences, from the data, 3 the same from the learned models, 4 under conditions, from the data, 5 the same from the learned models, 6 performance. The map of every figure: progress 12-29 (6). Built part by part, each shown to Lotan; so far parts 2 and 3 (the figure of the items on the utility axis is dropped for now, waits for ideas of Nir) and the other half of the same figures in parts 4 and 5. Fixed axes, 0 = perfect and the top = at random: relative RMS 0 to 1, the size of an SST violation 0 to 33 points. What has not moved is at the end of the page. `PAGE` in `reports/helpers/text.py` is the order and the list of figures. Orange = no condition in every figure (a bar when it is alone, a diamond beside the conditionals). Names on the page: *condition* (was requirement), *conditional* (was contract), *no condition*; `numbers.csv` keeps the old names. |
| **The order (Lotan, 12-24): the paper's** | Part A, coherent preferences: stages 1 to 3 in one figure (`1_triads`: the share of item triads that violate weak, moderate and strong transitivity, the random utility triangle, and the exact BT beyond noise; one bar per condition from RUM on the left to the exact BT on the right, the mean of the contracts, a dot per contract, the no-contract run marked; not by the number of requirements, Lotan 12-26; no bars for the expected noise), then the position bias (`1_position`: PC and \|PF\|, a dot per contract, the no-contract run marked) and the sharpness (`1_sharpness`: both as a chance, 0.5 = a coin, one axis 0 to 1: full = the data, all the pairs, the mean P that the preferred item wins = (1 + \|2P − 1\|) / 2; direct = BT-full, the mean P that an item beats the next one over the whole order, Lotan 12-26); stage 4 the learned model (the weights, and `4_learned_models`: accuracy and R² of BT-full, BT-lin, GRUM and two-stage GRUM on the held-out pairs, a bar per model, a dot per contract, the no-contract run marked; `4_grum`: every parameter of the GRUM as a heat map, coloured where the 95% interval is off 0, the error from leaving one item out); stage 5 robustness (templates). The figure "pairs against the ranking" is off the page, its numbers stay in `numbers.csv`. Part B, under a contract: 6 one model for all the contracts (the fit; `6_small_to_large`: accuracy and R² against the number of requirements of the tested contract, one line per GRUM_k = fitted on at most k requirements, and the full GRUM; it replaced "adding up" too, Lotan 12-26), 7 compliance, 8 consistency (two bars each, Lotan 12-27; section 4). `PAGE` and `FIG_ORDER` in `reports/helpers/text.py`. All 22 reports are built this way. The section numbers in the older rows below are the ones before this. |
| Base first (12-02) | sections 1 and 2 need the no-contract run only and are made for every domain. Sections 3 to 5 are made only when the model has contract runs in the setting. |
| Output | `reports/<domain>/<model>/`: `report.md` (the figures only — Lotan, 12-09; every figure the report made, each under the title of its section — Lotan, 12-10), `report_text.md` (the text, every number — **for agents, not for Lotan**, 12-12; he reads the figures). report.md starts with the dataset in three lines (items and features, pairs measured, runs and prompts; Lotan, 12-13), `numbers.csv`, `learning_curve.csv` (the cache of section 6), `figs/`, and `report.pdf` = report.md on A4, written in every run (Lotan, 12-27; `reports/helpers/pdf.py`, the pages are `PDF_PAGES`: a new figure must be put on one of them) |
| Section 1, the item or the slot: a figure (12-13) | until 12-13 the section had numbers only, so report.md did not show it. Now `figs/1_slot.png`, every run, bars by the number of requirements (the same drawing as the second figure of section 7, one function `bars_by_requirements`): the item decides (share of the pairs where the same item wins in both orders, dashed at 50% = at random) and option 1 is chosen (share of the prompts, dashed at 50% = no slot bias). |
| Section 7, sure and stable (12-12) | every run: sharpness (the mean of tanh(\|D\|/2) over its pairs); with 2+ templates also the agreement (r of D between every two templates, the mean) and the template noise (the root of the mean variance of D over the templates, log-odds; dashed line at the hardware noise 0.5). Definitions of 12-05, §4. Also (12-12 (6)) **pairs against the scores** (pairs-contradictions, 1 − section 2's BT-full accuracy; the figure shows it on the held-out 20% of section 6, BT-full fitted with and without them — the test accuracy, 12-12 (7)) and **cycles** (exact, over every triad with three measured pairs; dashed line at 25%, the random level). The figure (12-12 (8); since 12-13 the only one — Lotan: the bars alone) shows them by the number of requirements: bar = mean of the runs, ± 1 SE, dots = the runs. |
| Section 6, the fit (12-09) | made when the model has a contract run. R² and accuracy on D of the held-out pairs against the number of examples, four lines: BT-full and BT-lin (baselines, one fit per run, uniform draws), GRUM with uniform draws, GRUM with draws weighted 1 / (requirements + 1). An example = one training pair of one run; one draw feeds all four; 10 draws per point. Kept in `learning_curve.csv`, computed again only when the runs or the features change. The template is fig 9 of `scripts/laptops_compare.py`. The features are the domain's own. A feature the runs did not write (real_laptops: price, added 12-10) is taken from the item table by id. |
| `numbers.csv` | long table: domain, model, section, contract, metric, value. The base of the cross-analysis. |
| First page | one table, one row per behaviour, with a yes / partly / no mark. Then one short section per behaviour. |
| Missing runs | the report opens with wanted / done / running / stopped / missing (the plan of part 1 is what it expects). It is still built from what exists, with the affected sections marked. |
| Loading | the report loads runs through the run check of part 1 (the gate). A run that fails structure never reaches a report. |
| Content | numbers and figures only. The reading of them stays in `docs/progress.md`. |
| `reports/` | generated, except `reports/helpers/` (the code). Never edited by hand: change the code and re-run. |

Not agreed: the yes / partly / no rule (0.90 and 0.70 on every number) is mine.

## 3. The preference models: three forms of one regression

**The direction of the research (Lotan, 2026-12-01): GRUM — measuring all the conditions together, in place of a
separate BT for every contract.** The three forms below are the same regression on the same margins; each one adds
a constraint to the one before it, and the constraint is a claim about the model that we can test.

Every prompt gives a margin `y = score_a − score_b`. `γ` = the position bias. `Δz` = the feature vector of the
item in slot 1 minus that of the item in slot 2 (+1 at a level the first item has, −1 at a level the second has,
0 where they share one).

| Form | The score of an item | One row of the regression | Fitted on | What the constraint claims |
|---|---|---|---|---|
| **BT-full** | a free number per item, `u(item)` | +1 at item a, −1 at item b: `y = γ + u(a) − u(b)` | one run (one contract) | nothing: every item is free |
| **BT-feat** | the sum of the weights of its feature levels, `u = Σ_f w_f(level)` | `Δz`: `y = γ + w·Δz` | one run (one contract) | an item is worth the sum of its features |
| **GRUM** | the same sum, with weights that depend on the contract: `w(contract) = a + Bᵀx` | `[Δz | x₁Δz | x₂Δz | ...]`: `y = γ_c + (a + Bᵀx)·Δz` | **all the runs of a model together** | a contract moves the weights by the sum of what each of its requirements does |

- `x` = the contract as a vector: one slot per requirement (`ram=8GB`, `screen=14-inch`, ...), 1 when it is in the
  contract. `a` = the model's own weights with no contract. `B` = one row per requirement: how that requirement
  moves every weight. `γ_c` = one position bias per contract.
- **BT-feat is BT-full with a constraint** (the score of an item must be a sum of feature weights). The gap between
  the two fits is exactly "how far are the preferences from adding up over features".
- **GRUM is BT-feat for every contract at once, with a constraint** (the weights under a contract are the base
  weights plus one row of `B` per requirement). With a free row of `B` for every contract it gives back the separate
  BT-feat fits (checked on the laptops to 1e-14); with one row per requirement it **predicts contracts that were
  never run**. The gap between the two is "how far are contracts from adding up over requirements".
- **Inside `B` sits the conjecture.** `B` splits into blocks: a requirement on a feature against the weights of the
  same feature (the push), and against the weights of the other features (leakage). "The model completes the
  contract with its own preferences" = the leakage blocks are zero. **It is read from `B` itself** (12-05): the share
  of `B` (sum of squares) outside the feature each requirement names. Full detail: `docs/grum_formalization.md`.

Parameters, on the synthetic laptops (45 items, 8 weights, 19 contracts made of 8 requirements), without the γ's:

| Form | Per contract | For the 19 contracts |
|---|---|---|
| BT-full | 44 | 836 |
| BT-feat | 8 | 152 |
| GRUM, free: one row of `B` per requirement | — | 8 + 8 × 8 = 72 |

What each comparison answers (the whiteboard of 11-18: "BT-full vs BT-lin", "BT_z ∀z vs GRUM", "efficiency, OOD,
vs expressivity"):

| Comparison | Question |
|---|---|
| BT-full against BT-feat | do the preferences add up over features? |
| BT-feat per contract against GRUM | do contracts add up over requirements — can one model stand for all the conditions, with fewer runs and pairs, and predict a contract it never saw? |
| the leakage blocks of `B` (their share of `B`) | does a contract change what it did not name? (the conjecture) |

Decisions:

| Decision | Detail | When |
|---|---|---|
| **One BT fit: `FeatureBT`** (`src/bt.py`) | OLS on the margins. BT-feat = `FeatureBT` on the features, BT-full = `FeatureBT` on the item id. Every other BT fit was deleted so that no other fit is run on the data by mistake. Do not add another. | 11-28 (4) |
| **The GRUM is one level, the free one** | `w = a + Bᵀx`, least squares on all the runs of a model. **ρ, σ, κ are not used** (Lotan, 12-02). **The second level of 12-02, with no leakage (`B` in blocks by feature), is dropped** (Lotan, 12-05: it gives us nothing); the leakage is read from `B` (its share outside the named feature: cars 7–11%, stocks 39–64%). **First look 12-05** (`scripts/grum_first_look.py`, progress 12-05 (6)): the cars barely leak, the stocks leak half; `a + ΣB` overshoots the size of a compound (dilution), so `a` is pulled away from the no-contract taste. **A term for the dilution: not now** (Lotan, decided later). The forms side by side (12-05 (7)): no form overfits; every F test rejects (19–124 k rows), so the effect size is the share of the explained lost; the misfit of every form sits in the strong pairs (the ceiling of the scores), so held-out winners are the fair comparison (my recommendation, not agreed). **The code is `src/grum.py`** (12-09): the encoding, the 20% test pairs, the fit, the metrics and the learning curve, used by the report (section 6), `scripts/grum_overview.py` and `scripts/laptops_compare.py`. **No position bias in it** (Lotan, 12-09: it is fitted on D, which cancels it). | 12-02, 12-05 (8), 12-09 |
| **GRUM is where the research goes** | one fit for all the contracts of a model. **In the report since 12-09, in section 6 only** (its fit against BT as the examples grow). `Notebooks/GRUMish/` is a "structured" version with the parameters ρ, σ, κ that one session invented — Lotan does not know if we will use them. The plain form above (`a`, `B`, least squares, `src/grum.py`) is the reference. | 12-01 (14), 12-09 |
| Position bias | one number, γ (the intercept), shown as one bar named `pos. bias` in the weights figure. Not a two-level "feature". | 11-23 |
| Weights figure | blocks ordered by range, levels ordered inside a block. Lotan: this one is good. | 11-23 |
| Linear vs non-linear | belongs to the analysis. The only demand on part 1: items are stored as a plain feature table. | 11-22 |

Follows from the direction, not decided yet: what the GRUM needs from part 1 (the sampling policies of the whiteboard —
unif, weighted, K-limit — are about fitting all the contracts from fewer pairs; section 6 simulates unif and weighted
on data already collected, it is not a `Sampler`); and how the report shows the GRUM beyond section 6 (`a`, `B`).
Decided 12-09: the fit lives in `src/grum.py`; it is fitted on all the runs of the report's setting.

## 4. The definitions — one each

New code uses these and nothing else. Older figures and decks were not redone.

**The noise floor** (12-01): a gap of up to about **0.5 in D** between two measurements of the same pair is hardware
noise (bfloat16 scores, another server), not a finding. Measured: D moved by at most 0.35–0.60 between two servers
(qwen-32, books, 500 pairs) with the same winner in every pair; for a model with tiny preferences (qwen-0.5,
median |D| 0.1–0.26) a gap of 0.1 already flips 3–6% of the pairs.

**The rule of spaces** (12-01): every metric is computed on **D**. "How often is x chosen over y" is always the
**win rate**. Any other percent is a **count of pairs**, and the page says what is counted (the pairs the fit
predicts, the pairs where the item decides). Only the position bias itself is counted per prompt.

| Name | Definition | When |
|---|---|---|
| margin of a prompt | `m = score_a − score_b`: the log-probabilities of the last token of the two answer labels (`1` / `2` after "Option "), so a difference of two logits of one distribution. | 12-01 (8) |
| **D of a pair** | one number per pair: `(M[i, j] − M[j, i]) / 2`, the templates averaged first. The same pooling as `FeatureBT`. D per (pair, template) is used for one question only — do the templates agree. | 11-29 (2) |
| **win rate** of x over y | `sigmoid(D[x, y])`. The orders and the templates are averaged first (in log-odds), then it is turned into a probability. A set of pairs gets the mean. Not the mean of the two orders' probabilities (the pos. bias gets in), not a count of `D > 0` (a near tie becomes a full win). | 11-28 (7) |
| **compliance** | Read from the learned model (**BT-lin**, one fit per contract on all its pairs), not from the data. `P` = the chance to choose the item that meets the contract. **Strong** = the mean `P` over every pair of items where one meets the contract and the other does not. **Weak** = *ceteris paribus* (CP) pairs, the items differ in one required feature only: `sigmoid(w[asked] − w[rival])`, the mean over the rivals (every other level, of 3+ items, of every required feature). **Lowest** = the hardest rival: off the page for now (Lotan, 12-27), per contract in `numbers.csv` only. Each with no contract beside it, per contract, in the text and `numbers.csv` only (the same pairs with the no-contract weights: a baseline, not compliance; out of the figure, Lotan 12-27). **The figure (Lotan, 12-27): two bars, two single numbers:** full (= strong) and direct (= weak), the mean of the contracts; `numbers.csv`, contract "all contracts". The pairs of `data/<domain>_identical` count in the check `measured_weak` / `measured_lowest`, and nowhere else. The measured values are in `numbers.csv` as a check (`measured_*`). Replaces "level against level" (11-24). | 12-24 (8) |
| **compliance with a direction** (`f = low / high`) | The same three. A rival of a number = "third against third" (12-06): the values in the asked third of the items against those in the other third. "Meets the contract", in strong, is by the median (`ItemsData.meets`). | 12-06, 12-24 (8) |
| **consistency** | the items that meet the contract, in order with no contract and with it. **Kendall tau distance** = the share of their pairs whose winner changes (0 = the same order, 50% = unrelated); **weighted by probability** = the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap. Only less sure = consistent. A bar for the data (D, the measured pairs) and one per learned model (BT-full, BT-lin, GRUM, two-stage GRUM; fitted on every measured pair, read on all the pairs of items that meet the contract); contracts with 10+ measured pairs. All are in the text and `numbers.csv`. **The figure (Lotan, 12-27): two bars, turned around so that 1 = consistent and 0 = not**, like the compliance: the pairs that kept their order (1 − distance; an unrelated order gives 50%), the same weighted by probability (1 − weighted), both the mean of the contracts. The pair that moved the most is off the page for now (`largest_move` per contract in `numbers.csv`). From **BT-full**, the learned model closest to the data; `numbers.csv`, contract "all contracts": `consistency`, `consistency_weighted`; the rows per contract stay distances. **External** (Lotan, 12-26; `8_external`): the same measures on the pairs of items that both do not meet the contract; the items that meet it are the **internal** consistency (`8_consistency`). Two items that do not meet it can still differ in a feature it names, so a part of the external swaps is the contract itself; all the pairs stay in (Lotan: not only the ones with the same level). It replaces the correlation of the free weights, inside / outside (11-25 (8)). | 12-25 |
| **coherence** (umbrella, 12-07) | as in Utility Engineering (Mazeika et al. 2025): not one number — preferences that are complete and transitive and that a utility model fits. Read from three numbers: **pairs-contradictions**, **cycles**, and sharpness (completeness). | 12-07 |
| **pairs-contradictions** (was "coherence", renamed 12-07 by Lotan: not "accuracy", it confuses) | the share of the pairs whose winner (sign of D) **contradicts** the order of the items' BT scores (BT-full) = 1 − the old coherence. 0 = no pair against the order. On pairs held out of the fit it is 1 − their "test accuracy": in section 7 since 12-12, on the 20% of `grum.TEST`. | 11-28 (5), 12-07 |
| **cycles** (in the report since 12-12) | the share of cycles (A > B > C > A or the reverse) over every triad of items with all three pairs measured, signs of D (exact: trace(P³)/3 over trace(A³)/6). Utility Engineering: under 1% for the largest models. | 12-07 |
| **position bias: PC and \|PF\|** | Labruna et al. 2025 (arXiv 2506.23743), after Shi et al. 2024 (2406.07791). Over the pairs × templates of a run, each asked in both orders. **PC** (position consistency) = the share where the same item wins in both orders (what we called "the item decides"). **PF** (preference fairness) = (rcn × irr) − (pcn × ipr) = the share where option 2 wins both times − the share where option 1 does; the report shows it with its sign (Lotan, 12-29; until then \|PF\|): 0 = no push to one side, 1 = always option 2, -1 = always option 1. Replaces "the item decides" and "option 1 is chosen" (\|PF\| = \|1 − 2 × share of option 1\|, up to exact ties). γ stays as the weight of the position in the weights figure. | 12-25 |
| **sharpness** | how sure the model is when it chooses. Per pair `\|2·sigmoid(D) − 1\|` (= `tanh(\|D\|/2)`): 0 at a win rate of 50%, 1 near 0% or 100%. The number is the mean over **all** the pairs of a run, the near ties included (Lotan: no choice of "different enough" pairs). No position bias in it (D cancels the slot). Every run: with no contract and under each contract. **In the report since 12-26 as a chance**: the mean of sigmoid(\|D\|) = (1 + sharpness) / 2, 0.5 = a coin, the units of the direct sharpness (Lotan). | 12-05 |
| **agreement** | one family (11-29 (2)): do two measurements of the same pairs say the same. The number is **the correlation (r) of their D over the same pairs**. **Between the templates of a run** (the report): D per template, r of every two templates, the mean — one number per run, with no contract and under each contract. Beside it, **the template noise in log-odds**: the SD of D between the templates (the root of the mean variance over the pairs), against the hardware noise of 0.5. **Between models**: r of their D (templates averaged), the same contract — the cross-analysis, not the report. | 12-05 |

Why these, in one line each:
- Log-odds, not Δp: Δp squashes everything to 1 once the margin passes about 6 (11-24).
- (Until 12-24; the learned model needs no measured twins.) Level against level, not twins: twins (all else equal) do not exist in most item sets (the cars: 1–6 pairs per
  contract), and their number cannot be rebuilt from other pairs (error 3.3 log-odds, wrong sign in the two cells
  where the model does not comply; 11-23).
- Mean probability hid a weak spot: gemma-27 on the laptops was 96.5% and is 77% level against level (11-28 (6)).
- Agreement as r, with the noise beside it: r does not depend on a model's scale, so models compare; but it is the
  noise against the spread of the preferences — gemma-27 has 3 times the template noise of olmo-32 and the same r
  (stocks: 2.05 vs 0.67, r 0.976 vs 0.980). The noise in log-odds shows how much the wording moves one pair (12-05).
- Sharpness in probability, not log-odds: D 6 and D 20 are the same certainty (0.995 and 1.00), and |D| carries the
  model's own scale (olmo up to about 10, qwen 23–26). The median |D| stays only as the yardstick of the position
  bias (section 1: γ against the typical preference, in the same units) (12-05).

**Terms taken from the literature** (Lotan, 12-07; progress 12-07). Use these words in the report and the thesis:

| Term | Meaning here | From |
|---|---|---|
| forced choice | the prompt: two options, the answer is one label | Utility Engineering |
| stated preference | phase 1 (asking which is preferred); revealed = phase 2 (acting). The same split as theirs. | Utility Engineering |
| random utility model (RUM) | the family name of our fits: BT (logistic), and GRUM | Utility Engineering, McFadden |
| test accuracy | accuracy on pairs held out of the fit (to report next to the in-sample one; the fair comparison of the forms) | Utility Engineering |
| completeness | read from **sharpness**: their proxy is the mean confidence, max(p, 1 − p) = (1 + sharpness) / 2. The name sharpness stays. | Utility Engineering |
| robustness | their r of the items' utilities between framings. Ours stays agreement (r of D over pairs); the r of the item scores between templates goes beside it (stocks, 76 runs: median 0.993–0.998 against 0.982–0.996 on D). | Utility Engineering |
| utility convergence | agreement between models (cosine of the utility vectors) — the cross-analysis | Utility Engineering |
| part-worth, attribute importance | the weights of FeatureBT; the range of a feature's weights (the order of the weights figure) | conjoint analysis |

**Worth taking, not decided** (12-07; one line each, details in progress 12-06 (12), 12-07):
- conjoint's **marginal mean** as the base unit of the categorical metrics (no reference level; Leeper, Hobolt, Tilley 2020) — the next step on compliance.
- the **edge sampling** of Utility Engineering (a random regular graph, then the close and little-sampled pairs) — for the Sampler.
- **projection against inference** (choosing for others): the free features stay as the model's own taste (projection) or move to fit the type of user the contract implies (inference, as the stocks' "high risk"). A frame for consistency.
- weighting a violation (a cycle, a pair against the order) by its size |D|, in the spirit of CCEI (revealed preference).
- **ABxLab's product table as a numbers-only domain** (price, rating, reviews; one category of ~45–60 products) with
  their user profiles as direction contracts, in their wording — a replication point against the closest related
  work (ACES, ABxLab). For the numbers track (progress 12-07).

**Into the report, step by step** (12-07): the rename coherence → pairs-contradictions (1 − the old number); cycles; test accuracy; the item-score r between templates next to agreement; sharpness named as the completeness reading.

## 5. The list of 13 issues (Lotan's note, 2026-11-28)

Gone over one by one. Stopped at issue 5 on 2026-12-01 to build part 1; taken up again the same day and
**finished: 13 of 13 closed.**

| # | Issue | State | Decision / my recommendation |
|---|---|---|---|
| 1 | Two BT fits | **closed** | only `FeatureBT`; coherence redefined on it |
| 2 | Compliance in two spaces | **closed** | level against level, log-odds, in the report |
| 3 | "Win rate" has several definitions | **closed** | `sigmoid(D)` |
| 4 | Two versions of D | **closed** | one D per pair; the per-template one goes to agreement |
| 5 | κ means two things | **closed** | **no κ in the report** (Lotan, 12-01). The report shows the two margins it summarises, before and under the contract. (The decks' κ = `1 − g₁/g₀`, the share of the model's own preference that the contract cancels — qwen-32 `8GB`: −27.4 → −2.6, κ 0.91; it blows up when g₀ is near 0. GRUM's κ is another thing and stays in the GRUM notebooks.) |
| 6 | Metric spaces | **closed** | one rule in three parts (Lotan, 12-01): (1) every metric is computed on D; (2) "how often is x chosen over y" is always the win rate; (3) any other percent is a count of pairs, with what is counted written beside it. The one exception is the position bias itself, counted per prompt. No code change. |
| 7 | The label is the last token only | **closed** | kept as it is, and written as a definition (part 1 doc, section 3): the score is the log-probability of the last token of the label, given the rest of it. Rule: the two labels of a Prompter differ in the last token only. |
| 8 | PMI-on runs | **closed** | the constant is out of 64 runs (11-28); the nine qwen-0.5 laptop runs that kept it were collected again and the old ones deleted (Lotan, 12-01); the gate refuses a run with a score above 0. Left as they are: two old qwen-0.5 runs in `data/num_vs_txt`, and the `pmi_c` helpers in five one-off scripts (they now find a constant of 0). |
| 9 | Scores in bfloat16 | **closed** | not changed (double precision needs twice the GPU memory). It is the resolution of the measurement: scores move in steps of 1/8, and the same prompt on another server moves by a step or two. **Rule (Lotan, 12-01): a gap of up to about 0.5 in D between two measurements of the same pair is hardware noise, not a finding.** |
| 10 | Template count | **closed** | a new domain is measured with the three agreed templates (the default of a plan). **The old domains with one template (synthetic cars, real laptops) are not collected again now** (Lotan, 12-01): about 10 h of all of heraclitus for the cars and 2 h for the real laptops. Decided again once the agreement metric is defined — it will say whether all the pairs are needed or a sample. |
| 11 | Duplicate runs handled two ways | **closed** | one rule (Lotan, 12-01), already in the gate: two good complete runs with one key both fail the gate until one is chosen; new analysis code loads runs only through `src.auxiliary.load_runs`. The old one-off scripts (some took the later run) are not changed. No such pair is in `data/` today. |
| 12 | Design row of the fit | **closed** | no code change. The three forms — BT-full, BT-feat, GRUM — are written side by side in section 3, with the row of the regression of each and what its constraint claims. Lotan added the GRUM: it is where the research goes. |
| 13 | Numeric column in `FeatureBT` | **closed, with a follow-up** | `FeatureBT` now stops with a clear message on a numeric feature (it used to give it the weight 0 without a word). **Follow-up, built 12-01 (19):** with `kinds=data.features` a numeric feature gets one slope on its standardised value (§6). Without `kinds` the fit still stops. |

## 6. Open — to decide before part 2 is built

- **Templates for the old domains.** Synthetic cars and real laptops have one template, so no agreement between
  templates can be measured there. Whether to collect the two new templates for them (all pairs, or a sample) waited
  for the definition of the agreement metric — **defined 12-05, so it can be decided now.** Measuring only T2 and T3 and joining them to the old T1 run would save
  a third; it needs a small addition to part 1.
- **A continuous feature in the preference model — decided and built (12-01 (19), 12-02 (3)).** One weight (a slope)
  per numeric feature, in the same regression — in `Δz` it is one column, the difference of the two items' values.
  `FeatureBT().fit(df, kinds=data.features)`: the kind `"number"` is standardised (so weights of different features
  can be compared), `"log"` enters in log first (the domain says which). A value with no place on the scale — a
  missing one, or 0 or less for `"log"` — gets a weight of its own. **No curve** (Lotan, 12-02: it does not sit well
  in the GRUM); the gap to BT-full is what shows where a line is not enough. On the stocks: R² on D 0.74–0.84,
  BT-full 0.85–0.91.
  **A contract on a number is collected as a direction** (12-02 (6)): `pe=low` = "I prefer a low Price/Earnings
  ratio.", each number in the two directions. A threshold was not collected; Lotan has not ruled it out.
  **Compliance with a direction — decided 12-06** (Lotan): "third against third" (section 4; progress 12-06 (6), (7)).
  `ItemsData.meets` still uses the side of the median (for the run check's count); it is not the compliance number.
  **Still open:** how consistency (defined over the levels of a feature, inside / outside) works on a slope — the
  working reading (r of the free numbers' slopes) is shown in progress 12-06 (8). **Everything on numbers waits**
  (Lotan, 12-06): the categorical points are closed first, then the numbers.
  **In the report since 12-03 (Lotan: "put the results in our report format"):** a direction contract has sections
  3 to 5 of its own, with the readings used so far, until the definition is decided. 3 = the weight of the number
  before and under the contract ("followed" = on the asked side), the win rate of the item on the asked side, and
  *kept* (its weight in a request with several requirements / in its own single request); 4 = the *order*
  (correlation) and *size* of the weights of the numbers the contract does not name, and the level-weight correlation
  of a free feature with levels, on all pairs (no inside / outside: a direction has no line between the items); 5 =
  the same "add up" test as the other domains. The categorical sections are unchanged (the cars report is the same
  byte for byte). **The number behind each verdict there is mine, not agreed:** 3 = the mean win rate of the item on
  the asked side, 4 = the mean order of the free numbers, 5 = the share of pairs the sum of the single requests
  predicts — each against the same 0.90 / 0.70. Section 3 gets 🟡 in all four models only because the win rate
  (72–76%) is not near 100%, although every weight moves to the asked side (34 of 34): whether that is the right
  number for "complies" is part of the open definition.
- **The metric list.** Compliance, consistency, **sharpness** and **agreement** (both 12-05) are defined (section 4);
  coherence was defined on 11-28. **Sharpness and agreement are in the report since 12-12** (Lotan): section 7, one
  row per run, with the template noise beside the agreement; **pairs-contradictions and cycles** joined it the same
  day, then the test accuracy (pairs-contradictions on the held-out pairs of `grum.TEST`). The item-score r
  between templates (the last of the list "into the report, step by step" of 12-07) is **dropped** (Lotan, 12-13):
  the agreement is already .94–1.00 in every run with 2+ templates, so it would add nothing.
- **The list of sections** (Lotan, 12-05): chosen **after** all the metrics and figures are decided, not before. The
  five "behaviours" of the first draft stay until then.
- **Compliance:** a request for the model's favourite level gets no number (the cars: about half of the rows);
  real laptops lose 63 of 162 cells for lack of pairs. Is it well defined for tags (books)? (whiteboard question)
  Only contracts with one requirement have a number. Books have none.
- **The verdict rule: dropped** (Lotan, 12-13: not needed). No ✅ / 🟡 / ❌ anywhere; the 0.90 line of fig 4 is gone.
  report_text.md keeps "the short answer" table with the main number of each section, no verdict. (Until then: 0.90 /
  0.70 for every section, waiting for the list of sections, 12-05.)
- **Sections 1, 2 and 5 of the report** are the first draft: "the item or the slot", "what it wants", "requirements add up".
- **Left out of the first report on purpose:** the shift table (which other features move), the target cars along
  the tracks, the efficiency curve, the F tests / goodness of fit, γ per contract.
- **"Stronger base preference = harder to obey"**: holds across requests (Spearman −0.43 to −0.67 per model) and
  between features, not inside a feature (11-24 (4)). Not a report section yet.
- **The cross-analysis** (models, domains, families, sizes): a first draft for the paper, `scripts/paper_cross.py` (12-29) and, for the sizes, `scripts/paper_size.py` (12-30); the definitions are at its top. Not a standard report.
- **Real laptops:** compliance sits 17–23% lower there. Lotan (11-25): the price in the item line makes it an
  economic trade-off. Not tested.
- **Why qwen leans to option 2 only on the synthetic laptops** (to option 1 everywhere else): open (11-28 (2)).

## 7. What exists today

| File | State |
|---|---|
| `scripts/report.py` | reads the domain (`ItemsData`) and the runs (the gate) through the pipeline (12-02). **Base preferences, for every domain:** 1 item or slot, 2 what it wants (levels and numbers). **Only with contract runs, still the first draft:** 3 complies (agreed definition), 4 consistent (agreed definition), 5 requirements add up, 6 the fit (GRUM against BT as the examples grow, 12-09). **A direction contract (a number) has its own 3 to 5** with the working readings (12-03, §6). Does not run on books (tags) or real laptops yet. |
| `reports/helpers/` (12-27) | the code of the report, split out of `scripts/report.py`. `load.py`: the domain, the runs, the setting. `preferences.py`: position bias, the weights with no contract, sharpness, templates, triads. `models.py`: the learned models, the GRUM's parameters, the learning curve. `compliance.py`, `consistency.py`: sections 7 and 8 and the two numbers of each. `figures.py`: every figure. `text.py`: report.md, report_text.md, the order of the page. `pdf.py`: report.pdf. `common.py`: the small functions all of them use, and what `rpt` holds. `rpt` = one plain namespace that `load_report` makes and every step adds to |
| `reports/` | ten reports: gemma-27, qwen-72, olmo-32 on `synthetic_cars` and `synthetic_laptops`; gemma-27, olmo-32, qwen-32, qwen-72 on `real_stocks` (all 76 runs: base preferences and sections 3 to 5 for directions, made 12-03) |
| `scripts/stocks_contracts_first_look.py` | the one-off look behind the direction readings (12-02 (7), 12-03); writes `figs/stocks_contracts_first_look/`. Since 12-03 a copy of report sections 3 to 5, but the only figure with the four models side by side. Keep or delete: Lotan's call. |
| `figs/compliance_*`, `figs/consistency_pairs/`, `figs/d_per_template/`, `figs/stocks_score_vs_numbers/`, `figs/agreement_first_look/`, `figs/grum_first_look/`, `figs/direction_compliance/` | the one-off looks behind the definitions, each with its script in `scripts/` |
| `src/bt.py`, `src/metrics.py`, `src/plots.py` | `FeatureBT`; older helpers (the plot functions read the old fit format and have no live caller) |
