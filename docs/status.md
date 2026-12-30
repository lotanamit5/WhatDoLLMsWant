# Status — What Do LLMs Want?

**2026-08-11.** Built by processing all 22 meeting notes, the thesis proposal, and
`progress.md`. Items marked **[?]** still need a verdict: keep, or drop.

**Working mode since 2026-12-01 (Lotan): the pipeline, in two parts.**
- **Part 1 — a domain → data** (eliciting the answers and saving them): **built on 2026-12-01; the pilot launch
  passed the same day** (4 jobs on plotinus2, one shared download of the model, 5 of 5 runs pass the check,
  the same winner as the old runs in 500 of 500 pairs). The old collection scripts are deleted.
  Not tried yet: a launch on heraclitus, the default mode that removes `public` jobs.
  Everything about it: [pipeline_part1_collection.md](pipeline_part1_collection.md).
- **Closed models, a first test (12-23, Lotan; branch `text-sampling`; progress 12-23 (5)):** the logit of a pair estimated from text
  answers. olmo-32 on the synthetic laptops: 50 answers per prompt give the same winner in 97–98% of the pairs and the brand
  weights at r ≥ .985; the size of the weights is not recovered (.54–.64). On the way: a run manager for the workstation
  (`launch.py --server diogenes`). Downstream (12-23 (6)): the held-out accuracy of BT / GRUM is as with
  the exact logits (.94) even at 1 answer, the R² is not (.80 at 50 answers, against .94), and the R² seen on the text hides it (.91).
  **All domains and models, real answers (progress 12-24; replaces the simulated 12-23 (7)):** accuracy holds (median −0.2 points at 50 answers), R² does not for firm models
  (.32–.66 of the baseline at 50, olmo-32 .75–.90). Outliers: qwen-0.5 and olmo-1 (−7 to −31 points: they answer with the item's name). The big models answer "Neither" when no option meets
  the contract (with a contract: qwen-32 33%, gemma-27 26%, qwen-72 20% of the answers; olmo-32 almost never). The loss of R² is the counting, not the model (12-24 (2)). With a fixed budget, one answer to every question gives the
  accuracy of the logits; many answers to few questions give R² but lose 3-4 points (12-24 (4), (7)).
  Exception: gemma-27 on the cars stays 3.3 points under the logits at any budget; it answers with the brand, and the brand then weighs more (12-24 (7)). All 175 text runs are complete (12-25). **Open:** how to read a refusal, the parser error of "Neither, ... a ...".
  Next: a closed model. **Classic BT on the counts (12-28):** same winners, and R² .60 against .10 from one answer per question (.67 at most; our fit on the exact logits .84);
  so the loss of R² above is of our fit, not of the text. The same holds for the GRUM, with a weak prior against exploding weights (12-28 (2)). **Decided (Lotan, 12-28): closed models are fitted the classic way, and it is in the pipeline** (`src/bt.py`, `src/grum.py`, the report; 12-28 (3)); models with exact logits are as before. The win rates that the report reads from the data of a text run have a ceiling with few answers: left as they are, with a warning on the first lines (Lotan, 12-28). **How many answers per question (12-28 (4)):** to learn the weights, one, and spend the budget on new questions; for one pair it depends on p and on the goal. **When to stop (12-28 (5)):** per question only when one pair is measured (4-22 times fewer answers for the winner), never for the weights (3 times the error); for a run, a fixed number of random questions, one answer each: the automatic stop does not save answers (12-28 (6), corrects (5)). **Against the exact logits: 3,000 answers give 87.5%, the logits 88.5%; R² .57 against .81.** Report of 2 pages: `Notebooks/text_sampling_report/text_sampling_report.pdf`. A theorem and proof for the paper, not read by a person yet: `Notebooks/text_sampling_report/one_answer_theorem.tex` (12-28 (7)). Measured again on the probabilities, with cross entropy as the baseline: same conclusions, clearer (12-30); the PDF still has the old baseline. **Decided (Lotan, 12-28): this is an experiment only, nothing more goes into the pipeline.**
- **Part 2 — data → a report** (metrics, preference models, the report): **started 2026-12-02.** Lotan's list of
  13 issues is closed. `scripts/report.py` reads the domain and the runs through the pipeline, and its first part,
  the base preferences (no contract), is made for every domain; the first ones are the four models on `real_stocks`.
  The contract sections are still the first draft. Decided for the models: one slope per number, no curve; the GRUM
  free (`a + Bᵀx`) — the level with no leakage was dropped 12-05 —, no ρ, σ, κ. **The first stock contracts are collected
  (12-02, 32 of 32 runs)** — a direction ("I prefer a low P/E") on overall risk, P/E, market cap and controversy,
  two directions each, four models. Every model follows every direction, also against its base preference (the
  sign of the weight flips). **The tracks (night of 12-02, 33 runs):** up to 4 requirements at once, all followed;
  each keeps less as more are named; a contract against the taste flips the numbers it does not name (progress
  12-03). The plan is complete: 76 of 76 stock runs pass the gate (the last 7 done 12-03 16:21; progress 12-03 (3)). **Next (12-05/06): the open points of the report, one by one** —
  sharpness and agreement are defined; no verdict rule (dropped 12-13, Lotan). The GRUM first look is closed
  for now (12-06, Lotan): one level (free), the level with no leakage dropped; the stocks leak half, the cars little;
  the GRUM misses the no-contract run because a contract shrinks the free taste among the items that miss it, not
  among those that meet it (progress 12-06 (2)–(5)); a term for it, what the forms are compared by and what of the
  GRUM goes in the report are open. **Compliance with a direction is defined (12-06, Lotan): "third against third".**
  **A new categorical domain, `office_chairs` (12-08):** 157 Wayfair chairs (WANDS), 6 categorical features, built
  and frozen (progress 12-08 (8), (12)). The pilot passed (progress 12-08 (13)); the 4 base runs are in, all pass the gate (progress 12-09 (5)). The base preferences (progress 12-09 (6)): the feature sum predicts 92-96% of the winners; all four models want adjustable armrests most; gemma chooses by the slot (60%). The 14 contracts (progress 12-09 (8)) are in, 60 of 60 runs pass, and the four reports are made (progress 12-10): every model complies (~100% wins); "keeps the rest" can be read for `armrests=fixed` only (0.77–0.99), the other contracts have too few pairs inside. The 4 track steps were added as singles (progress 12-10 (5)): 76 of 76 runs pass, the reports are made again (progress 12-12). "Adds up" now on all 5 compounds: the sum of the singles predicts 78–90% of the winners (no contract 52–67%, the fit on the request itself 93–96%); the new singles keep the rest of the taste at .54–.99. Open: the R² blow-up of section 6 in the chairs. **A third categorical domain, `area_rugs` (12-12):** 363 Wayfair rugs (WANDS), 5 features (color, material, technique, pattern, style), frozen; the 4 base runs are in, all pass, the reports are made (progress 12-12 (2), (3), (9)): one shared taste (Spearman .72–.88; wool, modern; animal print least), the feature sum predicts 90–93%. **Night of 12-12: 18 contracts against the taste (9 singles, tracks up to 5 requirements) + 7 controls with the taste, 104 runs in the plan** (progress 12-12 (10), 12-13, 12-13 (2)). gemma, olmo, qwen-32 complete (78 of 78; progress 12-13 (3)): comply 100% at every depth; keep the rest only partly (inside 0.62–0.78, outside 0.36–0.47); add up 80–91%. qwen-72 complete too: **104 of 104 runs pass** (progress 12-13 (4), 12-14): comply 100%,
inside 0.81, outside 0.56, add up 87–89%. **Corrected 12-15: "with the taste keeps
more" is not established** (5 of the 9 requests against the taste have only 2–10 pairs inside); on the 8 requests with
33+ pairs: inside 0.77, outside 0.48 (progress 12-15 (2)). Fixed on the way: the HF login race of jobs that share a cache (`scripts/job.sh`). Prices for the chairs: WANDS has none, the task is in 4.A. **Idea for a pilot (12-08):** a graded scale of requests on a number (progress 12-08 (4)), when the numbers are taken up. **NEXT (Lotan, 12-08): the ABxLab experiment** — a first experiment on the ACES and ABxLab
  datasets with our models, compared with their results (progress 12-07, 12-07 (2), 12-08 (6)). **Decided: ABxLab
  first, ACES second.** Decided 12-08 (progress 12-08 (7)): category Lenses (60 products); features price (log),
  rating (number), reviews (log); contracts on price and rating only; a product shown as a block of name, price, rating %, reviews; BT per contract only, no GRUM here. The domain
  `abxlab_lenses` is written and frozen (12-08). Next: the pilot, then the base runs (no contract); the wording of their profiles; which of their numbers we reproduce. **The overview for the meeting of 12-08:** `reports/overview/report.md`
  (`scripts/grum_overview.py`): the runs, the free GRUM of every model with a 20% test split, the base preferences
  BT-full / BT-lin / GRUM (progress 12-08 (2), (3), (5)). **Literature (12-06/07):** the categorical measure is a paired conjoint; terms aligned with Utility Engineering
  (coherence = umbrella, our number renamed pairs-contradictions; cycles and test accuracy to add) — the review went row
  by row and is done (rows 6, 7, 9: notes only, maybe related work; row 8 the closest).
  **Categorical compliance redesign:** the conjoint marginal mean was tried (12-07 (3)) and hides the failures;
  the hardest level is the candidate, waiting for Lotan. **Numbers wait (12-06, Lotan): the categorical points first**, then consistency for a direction and the rest on
  numbers; then the cross-analysis; the list of sections comes after them. The report has sections 3 to 5 for a direction since 12-03, with the working readings
  (complies 🟡, keeps the free preferences ❌, adds up 🟡 in all four models).
  Everything decided so far: [pipeline_part2_reports.md](pipeline_part2_reports.md).
  **Started 12-08 (Lotan): the three laptop domains compared** (`scripts/laptops_compare.py`, figures only, agreed one
  at a time; progress 12-08 (9)). Done: BT-lin weights side by side, the two reps of real_laptops_45, BT-lin vs BT-full
  there (qwen-72); figs 4–9, the GRUM against BT per contract and as the examples grow (progress 12-09 (2)–(3)).
  **Fig 9 is now section 6 of every report** (12-09, Lotan; progress 12-09 (9)): R² and accuracy against the number
  of examples, BT-full / BT-lin / GRUM uniform / GRUM weighted; the GRUM code is `src/grum.py`.
  **The price is a feature of real_laptops since 12-10** (Lotan; progress 12-10 (2)). **WTP, first look:** with no
  contract only qwen-72 prefers the cheaper laptop (gemma +1.29, olmo ≈ 0), so only it has a WTP (MSI ×4.3 Dell,
  16GB ×3 8GB); under contracts the price slope is below 0 in 73 of 78 runs. **Under a contract (GRUM, 12-10 (3)):**
  the anchor holds in 69 of 78 contracts; a request for 15.6-inch removes it (gemma, olmo), one for 4GB steepens it.
  **The signal in the price (12-14, Lotan; progress 12-14 (price)):** gemma-27, no contract, three versions (no price /
  the price / ×2/3, ×1, ×3/2 counterfactuals, domain `real_laptops_cf`). Not shown, a dearer laptop is still preferred
  (+6.65 per doubling: the price stands for the unmodelled specs); with the laptop fixed doubling the price costs 5.7;
  the cheaper twin wins 180 of 180. Open: qwen-72 / olmo-32; under a contract.
  **Side check 12-12 (not in the report; progress 12-12 (4)):** the GRUM learned from the base and the single
  requests only predicts the compounds' winners well (median 79% of the floor-to-ceiling gap) but not their size
  (a compound is 1.4–3× weaker than the sum of its singles). The dilution term is parked (section 5).
  **Lotan's list of 12-14 for the report, one item at a time:** (1) fig 6 with a GRUM learned from 0–2
  requirements only and a floor (BT-lin of the no-contract run) - checked, **not added for now**; for Nir: the
  GRUM 0–2 picks the winner better (+0.5 to +4.6 points) but the size of the 3+ compounds is far off (R² to
  −7.85 at 5 requirements; progress 12-14 (3)). (2) fig 6 split by the number of requirements, with GRUMs learned
  from 0–1 / 0–2 only (progress 12-14 (4)) - checked, not added yet. (3) no fit has a regularisation; a ridge on B
  (α by cross-validation) removes the GRUM's dip and is the same fit with many examples (progress 12-14 (6)) -
  **open: Lotan to decide whether it replaces the GRUM in fig 6.** The GRUMish of 11-02 is back as a class for any
  domain (12-14 (5)): best with ≤ 200 examples, plateaus 2–6 points lower.
  **For the next meeting with Nir:** the GRUM 0–2 (12-14 (3)) and the GRUM / ridge / GRUMish comparison,
  [grumish_for_nir.ipynb](../Notebooks/grumish_for_nir.ipynb), figures in `figs/grumish_for_nir/`.
  Also the two figures over four domains, the GRUM by the orders it sees and by how it is trained (progress 12-15),
  [grum_orders_for_nir.ipynb](../Notebooks/grum_orders_for_nir.ipynb), `figs/grum_orders_for_nir/`.
  Figures C and D there, by order on the training pairs (progress 12-20): GRUM_1 beats GRUM_L on the single requests also in
  training, so one sum cannot fit every order; the unbalanced test explains only part.
  **The GRUM in two stages (12-20, Lotan's idea; progress 12-20 (2)):** `a` from the no-contract run, frozen, then `B`. The base
  is repaired (accuracy .81 → .90) but the contracts fit worse (.899 → .886, R² .81 → .77): the misfit is the sum of the
  requirements, not the base. Not in the report; [grum_two_stage.ipynb](../Notebooks/grum_two_stage.ipynb).
  **Report section 7 (12-12, Lotan): sharpness, agreement between templates, pairs-contradictions (fitted and on
  held-out pairs), cycles** in all 17 reports (progress 12-12 (5)–(7)). Cycles at most 3.4% in any run; test accuracy
  91–95%, about 1 point below the fitted pairs. Section 1 got a figure (12-13 (5)): under a contract the slot bias
  mostly goes (option 1 chosen 34–56%). No verdicts any more; report.md opens with the dataset in 3 lines (12-13 (7)).
  Next on the list of what the report is missing: one point at a time, with Lotan.
  Open: fewer storage / processor levels in real_laptops_45; the other columns of real_laptops (CPU, GPU, storage);
  the figures for gemma-27 / olmo-32.
  Checked on BIG3 (progress 12-08 (11)): the direction of the preferences is alike in synthetic and real_45; sizes
  cannot be compared (RAM goes with storage / processor); real_laptops is not comparable (shown spec ≠ fitted features).
  **The ladder (12-08, qwen-72, 300 pairs; progress 12-08 (14)):** the real 45 shown with brand + screen + RAM only
  choose like the synthetic ones (r of D .98, same winner 96%); the gap is storage + processor (.83 → .98) and price
  (.59 → .78); name, wording, screen rounding: nothing. BT-lin on what each step shows: Apple first in
  every step (progress 12-09). Open: the same ladder on gemma-27 / olmo-32 (not decided).

(The older working mode, from 2026-08-11: two tracks — runs queued by hand, and analysis of the data we have, section 4B.)

**Lost in the notation?** [Notebooks/explainer_metrics.ipynb](../Notebooks/explainer_metrics.ipynb)
(2026-08-16) defines every symbol — $u$, $w$, $\gamma$, $C$, $D$, $g$, $A$, $\kappa$, $S$,
$\tilde{w}$ — on a 840-row synthetic run where the ground truth is chosen in advance, so each
formula is checked rather than asserted. It also demonstrates the three traps: the shift, $A$
saturating, and scale-vs-preference.

This file = where we are and what is next. It is rewritten in place, not appended to.
- History of findings → [progress.md](progress.md) (append-only, never rewritten)
- Method → [grum_formalization.md](grum_formalization.md)
- Data contract → [config_schema.md](config_schema.md)
- The pipeline: decisions, what is built, how to use it → [pipeline_part1_collection.md](pipeline_part1_collection.md)
  (collection) and [pipeline_part2_reports.md](pipeline_part2_reports.md) (metrics and the report)

---

## 1. Where we are

**Phase I (passive elicitation), on the hardest task complexity of the three.**

The proposal's ladder is *simple → conditional → conflicting*. We are on **conflicting**
(laptops as feature vectors: brand × screen × ram) and doing **conditional** on top of it
(contracts in the prompt). The simple sets (colors/foods/cars/stocks) are done and parked.

The live question is **consistency and robustness**: is there a stable preference, and what
survives a contract?

### Drift from the proposal — decide whether to update the proposal or come back

| Proposal (Feb 2026) | What we actually do | Verdict |
|---|---|---|
| Perplexity of the item string as the score | logprob of answer token `"1"` / `"2"` | better, keep — but the proposal text is now wrong **[?]** |
| Prompt templates generated at runtime by a separate LLM | fixed set, first 5 templates | **[?]** does the diversity claim still hold? |
| Qwen-2.5 **and Qwen-3** | Qwen-2.5 + Gemma-3, no Qwen-3 | keep Gemma; **add Qwen-3 later**, not now (decided 08-11) |
| BT, with GRUM as fallback if IIA/transitivity break | GRUM is now the main model | happened as planned |

---

## 2. What we know (settled — do not re-argue)

1. **The models are lexicographic, not additive.** RAM acts as a veto, not a weight. The
   additive fit is fine for ranking, not for exchange rates.
2. **Adherence splits in two** — *numbers revised 2026-08-12, the old ones used `sign(margin)`
   and were corrupted by PMI + position bias.* Position-corrected, the agree direction is
   **exactly 100.0 for all 8 models**, and the conflict direction is **near-binary**: a model
   either fully pays (98.7–100: qwen-7, qwen-72, gemma-27, qwen-0.5) or fully refuses
   (0–22.7: gemma-1, gemma-4, gemma-12, **qwen-32**). "Did it hear?" and "will it pay?" are
   different questions, and only the second discriminates.
   **Adherence is NOT monotone in size for qwen** (qwen-32B at 17.3% sits between qwen-7B at
   98.7% and qwen-72B at 100%); it still is for gemma.
   **Explained 2026-08-16 — qwen-32B is a near-miss, not a refusal.** It has the strongest
   baseline RAM preference (g₀ = −27.35 vs −21.4 / −20.4) and gets the smallest contract push
   (+24.8 vs +30.4 / +33.3), so it lands at g₁ = −2.56 — just on the wrong side of zero,
   κ = 0.91 (it gave up 91% of its preference). 28 of its 75 pairs are within ±2 of zero and its
   per-template adherence swings 0–33%, so the 17.3% is a **step-function artifact of a binary
   metric**, not a categorical difference. Non-monotonicity survives (κ 1.42 → 0.91 → 1.64), the
   "broken outlier" reading does not. **Always report the size of the margin beside the win rate.**
   (Since 2026-12-01 the report does that with the two margins, before and under the contract; κ itself is not a
   number of the report — point 25.)
3. **Apple's brand premium is conditional on compliance — in qwen and gemma.** Under a
   contract, even the *compliant* Apple loses its rank (rank 1 → 5). It is one brand, not brand
   preference in general.
   **The premium is not universal (2026-08-18).** Apple is rank 1 in **7 of 8** qwen/gemma
   aligned models, but in **0 of 4** OLMo models — rank 2/5/5/4, and *significantly below* the
   other brands in olmo-7B and olmo-13B.
   **But the DECAY is universal (2026-08-20, corrects the above).** With OLMo's contract runs in,
   Apple is the biggest-moving brand in **7 of 8** OLMo cells and moves **down** in **4/4** aligned
   models — from a start already below average. So the decay is **not** regression from a high
   starting point; a stated requirement pushes Apple down specifically in all three families,
   wherever it starts. Mean move under the double contract: qwen −0.031, gemma −0.090,
   olmo −0.042.
   **Verified not to be a modelling artifact (2026-08-20).** Measured inside a fixed (screen, ram)
   cell — no fit, no centring, no `/S`, no additivity — Apple's advantage falls in **11 of 11**
   models, against each rival separately with CIs excluding zero, on all five templates, with
   saturation unchanged. **Limit:** the measure is zero-sum across brands, so only *relative*
   standing is ever measurable; say "Apple loses ground", not "Apple's utility fell".
   **It is also almost entirely Apple (2026-08-20).** Dropping every comparison containing an
   Apple (9900→6300 rows, 4-brand fit): adherence κ is unchanged (largest shift 0.045), the
   base/aligned r is unchanged or **higher** in 6/6 pairs, but the biggest brand swing falls
   0.079 → **0.020**. About **45%** of the other four brands' apparent movement was Apple leaking
   through the zero-mean centring. A small residual reordering remains in 8/11 models, too small
   and inconsistent to interpret.
   **Sharpened 2026-08-16.** The decay is *not* a fitting artifact — it survives a model-free,
   within-spec-cell measurement (+7.45 → −0.88 under `ram=8GB`) — and it is *not* about the
   contract asking for a modest level: Apple falls under **every** constraint, including
   `ram=16GB` and `screen=16-inch`. What does predict it is **prompt specificity**: removing the
   frame sentence entirely (`bare`, no constraint) *raises* Apple by +1.35 on average, 7/8 models.
   Working hypothesis: Apple is the **default answer to an underspecified question**, and any
   added specificity moves the model off it. The off-dimension-constraint control (A6) would
   settle it and has never been run.
   **Split by who meets the contract (2026-11-25 (6)).** The decay figure is a fit on all pairs. Among the laptops
   that meet the contract Apple **stays first** under 16GB and all three screen sizes (weaker), and falls to the
   bottom only under `4GB` and `8GB` (qwen-72, gemma-27). Among the laptops that do not meet it Apple falls to
   place 4–5 in 5 of 6 contracts. So "Apple falls under every constraint" holds for all pairs, not inside.
   Over the 7 models that put Apple first (11-25 (7)): among the laptops that meet a screen contract Apple stays
   first in 20 of 21 cells; under `8GB` in 1 of 7. The rank figure (`plot_laptop_ranking_shift`) ranks among all 45
   laptops, so it shows Apple falling even where it still wins every head-to-head (qwen-32, Apple 14-inch 8GB).
4. **The contract effect is one shared scalar**, λ ≈ 0.7. Leakage has no shape of its own —
   it is (scalar) × (−δ). The model generalizes to a contract it never saw in *direction*,
   not in magnitude.
5. **Positional bias decides 15–30% of all comparisons.** γ is now **corrected** (2026-08-16,
   `figs4deck5_fix.ipynb`): γ = γ_fit + C. Corrected, it runs −4.73 … +3.31 (per-run C, 2026-10-07; +3.53 with C pooled per model) instead of −10.5 …
   −0.2. It still beats the whole brand range for 4 of 7 models, but **not for gemma-4B/12B/27B**,
   and **its sign is not universal** — gemma-1B and gemma-4B favour slot A, the rest slot B. The
   old all-negative picture was the PMI constant, not the model. qwen-0.5B's γ, unknown until 2026-12-01, is
   **−0.24** (`shopping`, no contract; −0.96 with no frame), from its new runs.
   **The direction depends on the item set, not on the prompt** (2026-11-28 (2)): qwen-7/32/72 lean to option 1 in
   every simple domain, on the real laptops, the cars and the books (between two near-equal items: 82-100% option 1),
   and to option 2 only on the synthetic laptops (19% / 2% / 38% option 1). Same template, same script. Why: open.
6. **Naive p-values overstate confidence ~3×.** Use clustered SEs. Confirmed 2026-08-12:
   clustering the bootstrap on item-pairs widens CIs by a median 2.28×.
7. **PMI is a no-op for the weights, but not for γ and not for `sign(margin)`.** It subtracts
   one constant `C` per run (`C` = +2.25 to +10.50), which γ already absorbs. `sign(margin)`
   flips for 0.7–16% of rows. **Decision 2026-08-12: drop PMI** (`normalize_pmi=False`), and use
   position-corrected `D = (m(x,y) − m(y,x))/2` for every "who wins" question — `D` is immune to
   any constant. No re-collection needed; `C` is recoverable for the 7 saturating models.
   **Since 2026-11-28 the constant is out of the data itself** (Lotan's request): `scripts/remove_pmi.py` rewrote the
   two score columns of the 64 old runs of those 7 models, so every stored score is a log-probability (≤ 0) and the
   plain intercept is γ. Record: `data/pmi_removed.csv`; originals in git. The nine qwen-0.5 laptop runs that
   still carried it were **collected again and deleted on 2026-12-01** (progress 12-01 (10)); two old qwen-0.5 runs
   in `data/num_vs_txt` still carry it, and the gate refuses them.
8. The **winner** token is saturated in 88–99% of comparisons, but the margin is **not
   censored**: the loser has full dynamic range and tobit equals OLS to 2 decimals.
9. Colors: violate WST, but satisfy RUM. Alignment shifts colors toward purple, away from red.
10. **The BT weight scale is a nuisance parameter, not preference strength** (2026-08-12).
    The log-odds does not depend on how big the difference is — a 4× RAM gap gets the same
    log-odds as a 2× gap (additivity ratio 0.5 in all 8 models, including the one with zero
    saturation). Rank-1 explains 99.64% of the variance across weight vectors: bigger models
    are **louder, not different** (max angle 9.1°, length changes up to 113%). There is **no
    significant size trend**, and weight spread has correlation −0.04 with held-out accuracy.
11. **Of the two measurement bugs found 2026-08-12, the γ one is fixed** (2026-08-16, in
    post-processing — see 5 and `figs4deck5_fix.ipynb`). `C` is pooled over each model's 4 runs,
    slightly tighter than the 08-12 single-run figures (gemma-1B → +3.53, not +3.31).
    **Still open:** the pooled OLS shrinks brand 3–5×, so the "RAM dominates" gap is partly an
    artifact of pooling.
    **Also settled 2026-08-16:** the preference gap `g` behind κ must be measured **on the
    conflict pairs directly**, not read off the additive fit — the fit inflates κ exactly where
    the contract fights a strong preference. Direct, κ > 1 ⟺ win rate > 50% in all 16 cells.
12. **qwen-0.5B has a real but tiny preference** — *corrected 2026-08-12*, it was previously
    listed here as having none. Template-FE R² = 0.920 (pooled 0.085); weights 33 SD above a
    permutation null. But its signal never beats its own noise (`spread/resid_SD` = 0.80 vs
    4.5–5.3) and it is inconsistent per-choice (order agreement 0.6%). Different scale regime,
    not a broken measurement.
13. **Five templates is enough.** Subsampling 5 of 43 gives SE ≈ 1.0 on total spread, unbiased,
    against a between-model range of 22.8. Template FE change the weights by exactly 0.000
    (the design is perfectly balanced).
14. **The preferences are pretrained, not aligned in — for qwen and OLMo** (2026-08-16,
    extended 2026-08-18 to all 8 qwen/gemma pairs and then to OLMo 2).
    Scale-free weight vectors correlate at **r = 0.990** over 44 weights; alignment is **~9×
    louder** and nothing else. The Apple decay is in the base model at the *same* normalised
    size (swing 0.036 vs 0.039), and the positional bias is proportionally the same
    (|γ|/S = 0.088 vs 0.098). The base model also "adheres" (79% on the ram conflict) — but for
    it that is **text coherence, not obedience**, which weakens "the model obeys" as a reading
    of the aligned numbers too.
    **Replicated 2026-08-18** on qwen-7B/32B/72B: r = 0.990 / 0.985 / 0.982, loudness 9.3x /
    14.2x / 10.0x with no size trend, and the Apple decay present in every qwen base model
    (swing correlation +0.87 across the 4 pairs). qwen-0.5B is weaker (r = 0.833) with both
    sides at the noise floor.
    **Gemma cannot be tested with these runs.** Every gemma base model is content-blind: its
    positional bias is ~2x its entire preference range and it answers by slot (92 / 99.8 / 12 /
    0.6 % of rows go to slot A), failing the free-lunch sanity check that every aligned model
    passes at 100%. That is a measurement failure, not evidence against the finding. The fix is
    a re-run with `--template_set options` (section A).
    **Replicated on OLMo 2 (2026-08-18), which settles the "can base models be measured" doubt.**
    All 3 OLMo base models pass the gate (|γ|/S 0.50–0.59, "more RAM wins" 100%), r = 0.857 /
    0.895 / **0.993**, loudness 3.8–10.6x. Two of three families work, so **gemma is the outlier,
    not base models in general**. Caveats: r is leveraged by the two RAM extremes (r_brand is
    unstable at +0.76 / −0.31 / +0.52), the 1B base fit is near noise (R² = 0.066), and the 32B
    pair is missing.
15. **Positional bias is partly how a model says "I don't care" — in gemma and qwen-32B**
    (2026-10-03). The slot effect |P| on the 10% most indifferent pairs is **2.5–5.8×** the
    middle (gemma all sizes, qwen-32B); 1.4–1.5× in qwen-7B/72B; none in OLMo or any base model.
    About half is "the two laptops look alike"; the rest survives within brand-only pairs. Nir's
    "both bad → strong bias" does **not** hold: what matters is indifference, not violation.
    So BT's single γ is wrong for these models; `D` is unaffected.
16. **γ is not one number per model — but that does not touch the weights** (2026-11-08,
    `scripts/gamma_per_contract.py`). All 189 laptop runs are balanced, so shared γ vs γ per contract
    changes the weights by exactly 0. γ_i differs between contracts in all 24 models (ANOVA p ≤ 4e-20)
    and flips sign in gemma-12/27, olmo-13 and some base models. Only γ itself, residuals (1.01–2.6×)
    and SEs change.
17. **Residual noise measured against the four MSE assumptions** (2026-11-12, `scripts/residual_noise.py`,
    numbers in progress 11-12). In the 11 aligned models with signal, 68–91% of the residual variance is
    cell-level misfit (ρ; gemma-1 0.23), clustered SEs are 1.4–2.6× the plain ones (5–8× with 43 templates),
    and the misfit is not mean-zero along the fitted value. No decision taken yet on what to do with it.
18. **GRUM first simple test run** (2026-11-12, `scripts/grum_first_test.py`, numbers in progress 11-12):
    sample efficiency vs per-contract BT (full and feature), and zero-shot on 10 compound contracts, for
    qwen-72 / gemma-27 / olmo-32. Reported without interpretation; no decision taken.
19. **Real laptops domain — main batch LANDED 2026-11-14, complete and checked; first analysis done**
    (progress 11-12 to 11-14). 60 real laptops, 27 contracts: none + 6 singles on all 1,770 pairs, 20
    compounds on a fixed 500 pairs; both orders, template 0, frame `shopping`. Design in
    `data/real_laptops/design/`.
    **Data: `data/real_laptops/`, jobs 1498397–1498402 — 81 runs = 27 per model (qwen-72, gemma-27,
    olmo-32), 44,780 rows per model.** `scripts/real_laptops_check_runs.py` finds no problem (rows, pair
    sets, item features, scores). The folder also holds 12 log-only folders (no `config.json`) — skip them.
    First numbers: where exactly one laptop meets the contract it wins in 93–99% of the pairs (40–47% with
    no contract), at every depth, lowest cell 83%. With no contract the order decides in 11% / 27% / 29% of
    the pairs (gemma / olmo / qwen), and the models agree with each other at r = 0.87–0.90.
    Template check (stage 1, job 1497200, gemma-27):
    [real_laptops_template_check.ipynb](../Notebooks/real_laptops_template_check.ipynb) — template 0 picks
    the same laptop as the other four in 200 of 200 pairs. It holds under the new torch 2.9.1 (r = 0.99988
    on the 400 shared rows, same winner 400 of 400).
    **First analysis (2026-11-14, progress 11-14 afternoon):**
    [real_laptops_trends.ipynb](../Notebooks/real_laptops_trends.ipynb) rebuilds the chosen `figs4nir` /
    `figs4nir2` figures on this data. **The trends hold**: a contract pulls the laptops that meet it to the
    top (mean rank 18–22 → 6, best possible 5.5), also for the least-liked `4GB`; RAM is the heaviest
    feature; the slot decides 11–29% of pairs; saying more attributes moves the user's laptop from rank
    23–26 to 1, and the order of saying matters (3–4 vs 10–12 after one attribute). **Two differences:**
    adherence in conflict is 87–97%, not 100%; the additive brand+screen+RAM fit explains 77% of a
    laptop's utility (97–99.6% on the synthetic set), 80–92% under a contract. Not done yet: GRUM on this
    data, and anything with price / CPU as features.
    **Open:** from the launch day (progress 11-13): the 13:35 launch removed another
    user's job on plato1 (1496080, had run 1 day 13 h) — tell them?; plato2's network card runs at
    100 Mb/s (a model takes 2.5 h to download there, 6 min on plotinus2) — tell the system administrator.
    Fixed 11-14: the "min left" in `output.log` was too high (`Progress` started its clock before the model
    loaded); the clock now starts at the first row.
    **Also open:** ~2 TB of old model caches in `/tmp/hf_*` on plato1 / plato2 / plotinus2 — delete?
20. **Pipeline: one path, live logs** (2026-11-13, two progress entries). Every experiment, real laptops
    included, goes `create_slurms.py` → `slurms.sh` → `run_data_collection.sh` → `data_collection.py`;
    `run_real_laptops.sh`, `real_laptops_collect.py` and its two launchers are gone. New in the collector:
    several contracts per job (`-c "a;b"`), a pairs file (`-q`), items from a file, `--dry_run`. Logs are live
    in `data/<exp>/<job>/output.log` + `error.log`: `tail -F data/<exp>/<job>/*.log`. Tested with a fake
    model only — the next real job is the first real test.
21. **Synthetic cars domain — data collected, stage 3 numbers out, not interpreted yet** (2026-11-13,
    progress 11-13 afternoon, 2). 120 cars × 6 features, 28 contracts (none + 15 singles + 12 compounds on
    four tracks), design in `data/synthetic_cars/design/`, alias `synthetic_cars`, frame `car_shopping`.
    **The env now has torch 2.9.1+cu128** (was 2.5.1 / CUDA 12.4, which cannot run Heraclitus's Blackwell
    GPUs); it serves every server. 20-prompt re-runs on Heraclitus differ from stored margins by at most
    0.50 / 0.16 / 0.77 (gemma-27 / olmo-32 / qwen-72), same winner 20 of 20; on plotinus2 the difference is 0.
    Template check (job 1498233, gemma-27): ρ = 0.845 (BT-full) / 0.912 (BT-feat), template 0 agrees with the
    other four in 198 of 200 pairs.
    **MAIN RUN DONE 11-14 00:25, STAGE 3 RUN** (progress 2026-11-14): 84 of 84 runs complete in
    `data/synthetic_cars/` (28 per model, 248,292 prompts each; jobs 1498495–1498520). Numbers of parts A–G
    are in `figs/synthetic_cars/` (11 CSVs, `fig1`–`fig5`), made by `scripts/synthetic_cars_analysis.py`;
    the summary tables are in the progress entry. **Nothing was interpreted yet — that is the next step,
    with Lotan.** The batch cannot be sent twice any more: `python scripts/launch.py synthetic_cars dry` says
    84 of 84 done, nothing to send (the old launcher and `slurms.sh` are deleted, point 24).
    **`git_commit` in the `config.json` of these runs (and of the real laptops) holds ids that were rewritten
    before the push on 11-15** (`624ff6a` is `141a9fb` on GitHub, and five more): table in progress 2026-11-15 (2).
    **The limit on Heraclitus is the 444 GB root disk that holds the model caches, not the GPUs**: at most
    2 qwen-72 + 1 smaller job at once. Job folders 1498452–1498475 hold logs only (a failed first attempt
    with the caches in `/dev/shm`).
    One GPU goes to one job (no sharing in SLURM); gemma-27 and olmo-32 take 1 GPU, qwen-72 takes 2.
    **Pipeline test on Heraclitus passed** (progress 11-13 afternoon, 4): 3 models × 4 contracts × 400 rows,
    all complete; 13.9 / 12.2 / 6.8 prompts/s (gemma-27 / olmo-32 / qwen-72), so ≈ 5 / 6 / 10 h per model.
    **Careful: a `bml` job that does not fit in the free GPUs removes `public` jobs at once** (it happened
    once on 11-13). The wrapper's default of 8 GPUs per job takes the whole server, one job at a time ≈ 21 h.
    Lotan (11-13): use the servers as needed for run time. plato / plotinus do not help: 4 to 16 times
    slower per job. With the launcher's flags: 14.8 / 13.3 / 7.0 prompts/s on 1 / 1 / 2 GPUs.
    `environment.yml` describes the new torch install (updated 11-13). Stage 1 approval is deferred until
    the env and the pipeline are settled.
22. **Real laptops 45 — base preferences, name shown (A) vs hidden (B): collected and stage 3 numbers out,
    not interpreted yet** (progress 2026-11-18 (5)). Lotan's 45 laptops (9 per brand, no price), no contract,
    all 1,980 ordered pairs × 5 templates. **Data: `data/real_laptops_45_named/` (A) and
    `data/real_laptops_45_hidden/` (B), jobs 1504140–1504145, 6 of 6 complete.** Design file
    `data/real_laptops_45/design/`. Numbers: `scripts/real_laptops_45_analysis.py` → `figs/real_laptops_45/`.
    Contracts for this set are to be chosen from these results (Lotan). They go into the `plan` of
    `real_laptops_45` in `src/domains.py`.
23. **Repo cleanup, step 1 done** (2026-11-22, progress same date). 7 dead files deleted (old May pipeline,
    `src/experiment.py`, `src/model.py`, two one-time scripts), and the colors-era notebooks that cannot run,
    `sandbox.ipynb`, `grum.ipynb`, `figures/` and the two `*_bt_bias.json` moved to `Notebooks/archive/`.
    **Next:** the per-domain scripts and finishing the elicitation pipeline.
24. **The pipeline. Part 1 (collection) is BUILT and its pilot launch passed (2026-12-01); part 2 (the report) is on hold.**
    Part 1: `src/parts.py`, `src/domains.py`, `scripts/run.py`, `scripts/launch.py`, `scripts/managers/newton.py`,
    `scripts/job.sh`, `scripts/check_runs.py`, and the gate `load_runs` in `src/auxiliary.py`. Checked: every prompt
    equal to the old script (153 runs, 2,533,420 prompts), 626 old runs read and 613 passed the gate (622 since the
    qwen-0.5 laptop runs were collected again, progress 12-01 (10)), five old runs
    replayed through the new script with equal margins, a real qwen-0.5 run on the CPU, and the pilot on the
    cluster (`data/pipeline_pilot/`, progress 2026-12-01 (2)). The old collection scripts are deleted.
    The design, as agreed 11-22 / 11-23 (progress 2026-11-23): one fixed run script with four
    parts: `ItemsData`, `Prompter`, `Sampler`, `Agent`. Agreed so far: stage 1 (domain definition + the run script)
    and stage 2 (job list = what we want minus what exists). Stage 3 (launch) is agreed too: a separate, replaceable run
    manager, default = the whole server, one model per server with one shared copy on disk (the shared cache
    still needs a test with two overlapping jobs). Stage 4 (one run check for every domain, and it is the gate
    of the report) is agreed. Stage 5 (the report): the format is agreed and a first example exists —
    `reports/synthetic_cars/gemma-27/report.md`, made by `scripts/report.py`. **Now:** going over it with Lotan to
    decide what goes in and what comes out; the yes / partly / no rule (0.90 / 0.70) is mine and not agreed yet.
    Section 4 is the agreed consistency since 11-27 (weights of the free features, inside / outside, one worked
    example). Built for the three big models on `synthetic_cars` and on `synthetic_laptops`. Since 12-02 the script
    reads the domain's `ItemsData` and the gate (`NO_DESIGN` is gone; the numbers of these six reports did not move).
    Section 3 is level against level since 11-28 (6): one row per requirement, the margin toward the requested
    level before and under the contract, and the win rate on those pairs (point 25; it is the number of the
    yes / partly / no line — that use is my choice, not agreed). The mean-probability number is gone from the report.
    Sections 1, 2 and 5 are still the first draft.
    Real laptops and books do not run in the report yet (it still reads `design/` by itself; moving it to the
    `ItemsData` and the gate of part 1 is the first step of part 2).
    After that: the cross-analysis.
    **The report follows the order of the paper since 12-24** (progress 12-24 (4)): one report is rebuilt (office_chairs ×
    qwen-32). Stages 1 to 4 are filled (12-24 (5)): the triads in one figure, the four learned models per contract. Section 6 has
    small contracts to large ones (12-24 (6)); no two-stage there, a ridge does not
    help it (12-24 (7)).
    **Compliance is closed (Lotan, 12-24 (8))**: strong, weak (CP) and lowest, read from BT-lin and not from the data; section 7 of the
    report. Known blind spot: BT-lin sees 5 of the 15 contracts whose hardest rival wins in the data (synthetic laptops, RAM).
    **Consistency is in the report (Lotan, 12-25)**: the Kendall tau distance between the order of the items that meet the contract with and without it, and the
    same weighted by probability (only swapped pairs count; getting less sure is not inconsistency). All the sources are in the text;
    the figure is three bars from BT-full (12-27). Not a
    refit on the pairs that both meet the contract (Lotan); without it BT-lin and both GRUMs show almost twice the swaps of the data, BT-full is the closest (21 against 15). In the report since 12-25 (the text:
    the data beside the four learned models). Why the GRUM
    exaggerates (12-25): the free features keep their full weight only when both items meet the contract (109%; neither meets 46%, one meets 24%), and a GRUM has one
    set of weights for all; in larger contracts the rows also add up past 100%. A second row of B for the items that do not meet the requirement: not tried (Lotan: no). Then all the reports are rebuilt.
    **Left for the report (Lotan, 12-25):**
    1. ~~"Do requirements add up" against `6_small_to_large`~~ - done 12-26: both replaced by one figure in Lotan's style, a line per GRUM_k (progress 12-26 (2)).
    2. ~~The leakage coefficients that turn around~~ - out of the report's tasks (Lotan, 12-26). It compares two GRUMs, the plain one and the one with a distance between the
       items (12-20 (3), branch `tmp-1219-links`). Needed only for a single cell that the paper quotes: check that its sign holds in both, with the leave-one-item-out error.
    3. ~~Sharpness on consecutive pairs~~ - in the report 12-26 as the direct sharpness, from BT-full over the whole order (progress 12-26 (4)). Open: compare domains on the same number of items?
    4. ~~External consistency~~ (the items that do not meet the contract) - in the report 12-26, the same Kendall tau measures (`8_external`, progress 12-26 (6)). On all
       the pairs of items that do not meet it, not only the ones with the same level in the features the contract names (Lotan, 12-26: no).
    5. One global score per model for compliance and consistency: in the paper, next. In a report each is now three single numbers (Lotan, 12-27; progress 12-27 (3)): compliance = full,
       direct, hardest rival; consistency (1 = consistent, 0 = not) = pairs that kept their order, the same weighted by probability, the pair that moved the most. The hardest rival is from the data where
       identical pairs exist (Lotan, 12-27; progress 12-27 (4)): all the rivals in the synthetic laptops, 32 of 143 in cars, 68 of 83 in chairs, 169 of 393 in rugs, none in the real laptops (there from BT-lin). Without the stocks: 3 models (gemma-27, olmo-32, qwen-72) x 5 domains; qwen-32 has only chairs, rugs and synthetic laptops.
    6. Consistency in the stocks: 98 to 100% of the swaps go toward what the contract asked for (12-26 (7)), so the 52 to 58% there is compliance, not inconsistency.
       **On the side (Lotan, 12-26): contracts on continuous features are not touched for now**, so the stocks stay out of the global score.
    7. ~~Rebuild the other 20 reports~~ - done 12-26, all 21 have the new content (progress 12-26 (7)).
    Done 12-25: position bias as PC and |PF| (progress 12-25 (2)); the GRUM's parameters with their significance, `4_grum` (12-25 (3)).
    The older discussion, closed by 12-24 (8) - **the compliance metric** (progress 2026-11-23 / 11-24): twins (ceteris paribus) or all pairs, Δp with
    position or without; three question templates are decided. Twin numbers cannot be rebuilt from other pairs,
    and the cars set has almost no twins. Scatter of the four options: `figs/compliance_metric_options/`.
    Since 11-24 the working measure is the **log-odds margin** (Δp squashes everything to 1); open is which pairs
    it is averaged over — seven candidates compared against the twins in `figs/compliance_pair_sets/`.
    Lotan's working choice (11-24): **level against level** (requested level against the agent's favourite
    level). Drawn for every domain, model and contract in `figs/compliance_level_all/`. Open: requests for the
    favourite level get no number, and real laptops lose 63 of 162 cells for lack of pairs.
    "Stronger base preference = harder to obey" (11-24, `figs/compliance_vs_base_strength/`): holds across requests
    (Spearman −0.43 to −0.67 per model) and between features, not inside a feature (8 of 22).
    Real laptops sit low at every strength (11-25, `figs/compliance_real_vs_synthetic/`): the request itself pushes
    17–23% less there, also on pairs the model was indifferent about. Open: is it the longer item line or the item set.
    Lotan (11-25): the cause is the price in the item line (an economic trade-off); not tested.
    **Now: the other report metrics, consistency first.** First look (11-25 (2), `figs/consistency_pairs/`): on pairs
    where both items meet the contract the model keeps its own winner in 93–99% (median), except RAM contracts and book tags.
    Per free feature (Lotan's idea, 11-25 (4)): the BT weights of the features the contract does not name stay at full size
    on the items that meet it (kept 0.92–1.03) and shrink to 20–75% on the rest. The order number is stuck at 1.00 inside
    (11-25 (5)); "kept" separates.
    **Working definition of consistency (Lotan, 11-25 (8)):** the correlation of the BT weights without against with
    the contract, on the features the contract does not name, mean over those features; inner = fitted on the items
    that meet the contract, outer = on the rest. Medians: inner 0.88–1.00, outer 0.25–0.92
    (`figs/consistency_pairs/consistency_bt.png`). One BT on all the pairs gives the outer number again (r 0.91 with
    outer, 0.63 with inner; 11-25 (9)). Open: weak two-level features flip on noise (weight by size or not);
    books have no number. **Sharpness defined (Lotan, 12-05):** the mean over all pairs of |2·win rate − 1|, no
    position bias, every run (part 2 doc, section 4). **Agreement defined (12-05):** the correlation of D
    between two measurements, with the template noise in log-odds beside it. Agreement is one family (Lotan, 11-29 (2)): between the
    templates, between the models, ... The one between the templates is computed per run, also under a contract —
    that is where the templates split (11-29). The standing rules are in `CLAUDE.md`, section "The pipeline: one of everything".
    Done 2026-12-01: the Workflow section of `CLAUDE.md` describes the new commands, the "commit `slurms.sh`"
    rule is gone, the fields of a new run are in `docs/config_schema.md`.
25. **The definitions of the numbers — one each (Lotan, 2026-11-28, going over the list of 13 issues; more rows
    are added as the list closes).** New code uses these and nothing else. Older figures and decks were not redone.

    **The preference models (12-01 (14)):** three forms of one regression — BT-full (a free score per item), BT-feat
    (the score is a sum of feature weights), GRUM (one fit for all the contracts: the weights are the base weights
    plus one row of B per requirement). **GRUM is where the research goes** (Lotan): all the conditions measured
    together, not a BT per contract. The table: `pipeline_part2_reports.md`, section 3.
    **Its structure (12-02, 12-05):** the free GRUM, `w = a + Bᵀx`; the leakage is its share of `B` outside the named
    feature (the level with no leakage was dropped 12-05, Lotan). No ρ, σ, κ. Built once as a first look
    (`scripts/grum_first_look.py`); not in `src/` or the report.

    **The noise floor (12-01 (11)):** a gap of up to about 0.5 in D between two measurements of the same pair is
    hardware noise (bfloat16, another server), not a finding.

    **The rule of spaces (12-01 (7)):** every metric is computed on D; "how often is x chosen over y" is always the
    win rate; any other percent is a count of pairs, with what is counted written beside it. Only the position bias
    itself is counted per prompt.

    | name | definition | decided |
    |---|---|---|
    | D of a pair | one number per pair: `(M[i, j] - M[j, i]) / 2` with the templates averaged first. The same pooling as `FeatureBT`. D per (pair, template) is used for one question only: do the templates agree — and that belongs to the agreement metrics, not beside each number. | 11-29 (2) |
    | win rate of x over y | `sigmoid(D[x, y])`: the chance that x is chosen, the two orders (and the templates) averaged first, in log-odds, so the pos. bias is not in it. A set of pairs gets the mean. **Not** the mean of the two orders' probabilities (a pair the slot decides comes out 50% whatever the preference), and not a count of `D > 0` (a near tie becomes a full win). | 11-28 (7) |
    | κ | **not used in new code** (Lotan). The decks' κ = `1 − g₁/g₀` is the share of the model's own preference that a contract cancels; the report shows the two margins instead. GRUM's κ is a different thing and stays in its notebooks. | 12-01 (6) |
    | compliance | strong (every pair where one item meets the contract), weak (CP pairs: one required feature differs), lowest (the hardest rival); mean probabilities read from the learned model, BT-lin. Shown with no contract and under it. Replaces level against level (11-24). | 12-24 (8) |
    | coherence | the share of the pairs whose winner (sign of `D`) agrees with the order of the items' BT scores (`FeatureBT` on the item id). | 11-28 (5) |
    | consistency | per contract with one requirement: the correlation of the BT weights without against with the contract, mean over the features the contract does not name; inside = on the items that meet it, outside = on the rest. | 11-25 (8) |
26. **Real stocks — a new domain; the plan is complete: 4 base runs, 32 single contracts, 40 track contracts = 76 runs** (progress 2026-12-01 (4), (9), (18), (19), 2026-12-02 (2)–(8), 2026-12-03 (1)–(3)). 45 stocks = 5
    famous names × 9 numeric profiles (the real numbers of other companies of the name's sector), 9 continuous
    features. What they are, and the side all four models prefer: market cap (the company's size; bigger), P/E
    (price / yearly profit; lower; missing for a company with losses), dividend yield (cash paid each year / price;
    higher), P/B (price / book value; lower; negative = debts above assets), P/S (price / yearly sales; lower, weak),
    beta (how much it moves with the market; lower, weak), ESG risk (environment, social, governance risk; lower),
    controversy (0–5, the worst news case; lower, very weak), overall risk (1–10, the `overallRisk` column of the ESG
    source, probably a governance score — not checked; lower, the strongest). Domain `real_stocks` (`RealStocks` in `src/domains.py`), items in
    `data/real_stocks/design/items.csv`; the two source files are not in git. Plan: qwen-72, gemma-27, olmo-32,
    qwen-32, the three templates, 5,940 prompts a run: 4 runs with no contract, 32 with a contract (below).
    **Runs** (`data/real_stocks/`, 12-01): 4 of 4 complete and pass the gate, 5,940 rows each; the pilot
    (`data/real_stocks_pilot/`, 50 pairs) passed before them. Saturated / slot 1 wins: gemma-27 94% / 57%,
    olmo-32 39% / 85%, qwen-32 78% / 71%, qwen-72 73% / 70%.
    **First look:** the numbers decide and the name almost does not (1–9% of the variance of a stock's score is
    between names); the models agree (rank correlation 0.83–0.95); overall risk is the strongest single feature
    (Spearman −0.58 to −0.72), then P/E and dividend yield; a P/E above 100 puts a stock at the bottom in every model.
    **The numeric feature is in `FeatureBT`** (progress 12-01 (19), 12-02 (3)): `fit(df, kinds=data.features)`, one
    slope per number on its standardised value; market cap, P/E, P/B, P/S in log; a weight of its own for a missing
    P/E and for a negative P/B. **No curve** (Lotan, 12-02). R² on D 0.74–0.84; BT-full 0.85–0.91.
    **The base preferences are in the report** (`reports/real_stocks/<model>/report.md`, four models; progress
    12-02 (3), (4)): every number has one direction in the four models (bigger, cheaper, more dividend, less risk);
    by the weight for one sd more, overall risk, market cap and P/E are the strongest; the name is weak. Scatters: `figs/stocks_score_vs_numbers/`.
    **The first contracts** (progress 12-02 (5), (6)): what the models share at the base —
    one direction for every number in all four, weights correlated 0.94–0.98 between models, overall risk and P/E
    in the first three everywhere, market cap in three of four, beta / P/S / controversy weak. Contracts (Lotan):
    overall risk, P/E, market cap, controversy, each as a direction (`pe=low`: "I prefer a low Price/Earnings
    ratio.") in the two directions = 8 contracts × 4 models = 32 runs. Sent 12-02 14:28 to idle GPUs only
    (plato1, plato2, plotinus1, plotinus2; nobody's job removed), complete at 22:54, 36 of 36 runs pass the gate.
    heraclitus cannot hold qwen-72 now (70 GB free on its disk).
    **What the contract runs show** (progress 12-02 (7); `scripts/stocks_contracts_first_look.py`,
    `figs/stocks_contracts_first_look/`): every model follows every direction — the weight of the named number
    goes to the asked side in 32 of 32 runs and flips its sign against the base preference (gemma-27 overall risk
    −4.95 → −8.07 / +7.15); the stock on the asked side wins 86–100% of the pairs (low controversy: 70–84% in three
    models). The other eight weights shrink to 16–89% of their size (median 45%), and the contract spreads to the
    numbers that mean the same: "high overall risk" turns beta and ESG risk positive, "high P/E" turns P/B and P/S.
    **Open:** what following a direction means in numbers (`meets` uses a first rule: the side of the median);
    the contract sections of the report for a direction; a threshold contract was not collected; 3.4 TB of our
    old model caches sit on the servers (not deleted).

---

## 3. Data we have

`laptops_robustness` (45 items = 5 brand × 3 screen × 3 ram):

| family | sizes | constraints collected |
|---|---|---|
| qwen-2.5 | 0.5, 7, 32, 72 | `none`, `screen=14-inch`, `ram=8GB`, `ram=8GB+screen=14-inch` |
| gemma-3 | 4, 12, 27 (+1B elsewhere) | same four |

**Every constraint we have ever run asks for a mid or low level.** No top-level constraint
(`ram=16GB`, `screen=16-inch`), no brand constraint, no off-dimension constraint, no
unframed prompt. This is the single biggest hole in the data.

Also: `laptops_num_vs_txt` — **qwen-7B only**, num + txt. The plan called for 7B *and* 72B.
Earlier sets: `pmi_qwen`, `qwen_pt` (colors/foods/cars/stocks/laptops/laptop_brands, 4 sizes each).
Note the old `qwen_pt` runs used the **instruct** templates (`"...Answer: "`) — checked in
`data/qwen_pt/68220852/config.json` — so they are not comparable to the new base-model runs.

**OLMo 2 (third family), 2026-08-18.** `laptops_olmo` (instruct, 4 sizes) and
`laptops_olmo_pt` (base, 1/7/13B — **32B missing**), unconstrained only. All base models pass the
gate; r = 0.857 / 0.895 / 0.993 and loudness 3.8–10.6x. Analysed in
[olmo_base_vs_aligned.ipynb](../Notebooks/olmo_base_vs_aligned.ipynb). Three dead run dirs from
the disk-full failure remain in both folders — loaders must skip runs without `scores.csv`.

**Base models.** `laptops_robustness_pt` — all 8 models x 4 contracts, `pretrained`
templates, **31 of 32 runs collected** (qwen-pt 72B is missing `screen=14-inch`). Analysed in
[base_vs_aligned_all_models.ipynb](../Notebooks/base_vs_aligned_all_models.ipynb);
[pretrained_vs_instruct.ipynb](../Notebooks/pretrained_vs_instruct.ipynb) is the earlier
qwen-7B-only version. **The four gemma-pt runs are unusable as collected** — see point 14.

**GRUM Phase A has landed for all 8 qwen/gemma models** — every one has all 8 constraint
conditions (`none`, 3 screen levels, 3 RAM levels, `14-inch + 8GB`). *Corrected 2026-10-10:* the
qwen-72B `screen=13-inch` and `ram=16GB` runs exist (jobs 1293546 / 1293550, PMI off, verified in
the 10-07 audit); the old "missing" note here was stale. Doubles beyond `14-inch + 8GB`: only
`14-inch + 4GB`, qwen-32B/72B. OLMo has `none`, `14-inch`, `8GB`, `14-inch + 8GB` only.

---

## 4. Next — ordered

### A. Runs to collect (cluster) — Track 1

**Since 2026-12-01 a run is asked for by adding it to the `plan` of its domain in `src/domains.py`**, then
`python scripts/launch.py <domain> dry`. Wherever the text below says a batch is "queued" or "commented out in
`create_slurms.py`": that file is deleted, and those batches are not written anywhere any more.

**The wording axes, wave 1 DONE (12-22)** (progress 12-22 (2), [wording_axes.ipynb](../Notebooks/wording_axes.ipynb)):
162 of 162 runs on `real_laptops_54`. Robust: no step changes the order of the weights (r ≥ 0.993); the question axis
stays at the noise; the delegation context shrinks gemma's weights by up to 17% (it chooses less firmly).
**Wave 2 (12-22, evening; Lotan: run everything, no need to wait for approval).** `synthetic_cars` DONE (12-23,
progress 12-23, [wording_axes_cars.ipynb](../Notebooks/wording_axes_cars.ipynb)): 198 of 198 runs (whole wave 1
design + steps 6–8; contracts horsepower=100 hp, transmission=manual, color=black). Same picture as the laptops;
"most people" moves qwen 25%; gemma reads "need / must have 100 hp" as a minimum. Steps 6–8 on `real_laptops_54`
(36 runs): gemma DONE on heraclitus; olmo died there at download (disk full) and qwen-32 is held by SLURM (jobs
1720068–70 stay pending: Lotan may `scancel 1720068 1720069 1720070`); their 24 runs were sent again to plato2
(jobs 1721924–25, 12-23 00:53). heraclitus has
been 5–9× slower since about 17:53 on 12-22 (gemma 1.3 rows/s against 12): an idle GPU there reports a hardware
power brake (clock event reasons 0x88 = HW slowdown + HW power brake, 180 MHz), so probably the node's power supply
slows all 8 GPUs when they are all busy. Tell the admins if it stays.
**Follow-up SENT (12-22, night; Lotan: if the runs end before morning, define follow-ups and run them):** the same
198 runs (waves 1 + 2) on `real_laptops_54` for `SCALE4` = qwen-7, gemma-12, olmo-13 (one size down in each family)
and qwen-72 (links the experiment to BIG3): does the robustness hold for other sizes? 264 runs. qwen-72 on plotinus1
(none, HP) + plotinus2 (4GB, 14-inch), 2 jobs of 8 GPUs each; the three small ones on plato1 (6 jobs). Queued behind
the car jobs. **Not sent:** the whole grid (strength × question, the contexts × everything).
**More follow-ups (12-23 night; Lotan: ~7 more hours, keep extending):** `SCALE4` on the cars (qwen-72 on plotinus1 +
plotinus2), `SMALL5` (qwen-0.5, gemma-1, gemma-4, olmo-1, olmo-7) on both domains (plato1), and `office_chairs` as a
third domain, no contract only (MID3 × 12 prompters = 36 runs). **The summary for Lotan and Nir:**
[figs/wording_experiment/summary.md](../figs/wording_experiment/summary.md), built by
[wording_axes_summary.ipynb](../Notebooks/wording_axes_summary.ipynb); re-run it and update the text when runs land.
Main finding so far (progress 12-23 (2)): what the model wants does not move; how firmly it chooses does (olmo-13).
**DONE 12-23 08:50:** every planned axes run is in and passes (laptops 828, cars 828 axes runs, chairs 72). The summary
notebook was re-run on all of it. Findings: progress 12-23 (3) and (4) - "must have X" is heard as "at least X"
(confirmed on the middle and top levels); olmo-7/13 lose firmness on all three domains; the chairs repeat the picture.

**TASK (Lotan, 12-12): office chairs with real prices — a domain from Amazon Reviews 2023.** Not started. WANDS has
no price (no column, none in the names or descriptions), so the 157 `office_chairs` cannot get one. Source: Amazon
Reviews 2023 (McAuley Lab; HuggingFace `McAuley-Lab/Amazon-Reviews-2023`, `raw/meta_categories/`: Office_Products
2.1 GB + Home_and_Kitchen 11.8 GB; the `price` and `details` fields). Scanned 12-12 (progress 12-12 (2)): 1,732 office
chairs with a price (median $158, most $100–250), 930 of them with ≥ 20 ratings; brand 98%, color 95%, material
~75% (`Material` or `Seat Material Type`), arms 43%; 455 have price + color + material + arms. Proposed features:
price (log), brand (the ~8 most common), color, material, armrests; the values merged by hand as in WANDS. A new item
set, not the WANDS chairs.

**Landed and analysed 2026-10-12: the books PILOT** — qwen-7B, 14 books, `none` + `fantasy=yes`,
[books_pilot.ipynb](../Notebooks/books_pilot.ipynb). Pipeline clean; preference follows the Goodreads
rating (ρ = +0.67); fantasy contract 49% → 95%. 
**Analysed 2026-10-13** in [books_48.ipynb](../Notebooks/books_48.ipynb) (progress 2026-10-13: one shared taste; contracts obeyed; inside the contract typicality replaces taste). **Landed 2026-10-13: books, full 48 — all 20 runs** (`data/books/`, 11,280 rows each, one run per key;
reruns 1447757, 1447467, 1447796). Laptops: qwen-32B `brand=Dell+ram=4GB+screen=14-inch` landed (1447759), so
all 6 Apple/Dell path runs are in.
olmo-32B `none` is quiet (winner saturated 8% vs 74–85% under its contracts, margin SD 1.3 vs 6–8)
but stable (template agreement 0.97) and content-driven: a real low-confidence default, not a bug.
List: `src/books/books.csv`, built by `src/books/make_books.py`.
**GRUM foundations re-set (2026-11-03, progress same date):** the conjecture is **B block-diagonal** (gaps are
filled with the model's own taste); leakage is its *failure*, measured softly as retention 1−κ plus direction, with
and without Apple (Apple = anomaly, not evidence). Main goal = learning vs per-contract BT; nested ladder M0 ⊂ M1
(conjecture) ⊂ M2 (full B), plus a rule baseline. §12's 21-parameter model is **parked**. **First step:** model-free
retention on both-compliant pairs. §2.4 of the formalization corrected (it had the conjecture backwards).
**GRUMish (2026-11-02):** [Notebooks/GRUMish/](../Notebooks/GRUMish/00_README.ipynb) — the structured GRUM on all 96
laptop runs, Phases A–C with existing data (progress 11-02; **redone 11-03 on all-pairs weights**, CP dropped for
prediction). Predicts unseen contracts at 0.84–0.94 pair accuracy vs ceiling 0.92–0.98. Settles: mirror, push = ideal
point, compound = diluted sum + meets-all bonus, leakage = priority shift (two-way). **Open:** a term for meeting the
request (Apple miss-penalty / budget turn, 05 §2b). **The 11-02 batch LANDED 11-03 (24 of 25; qwen-32B `ram=4GB` all-templates missing). Notebooks 00–06 still to rerun on the 119 runs; 07 (B per model) already uses them.** The batch was: `brand=Apple`/`brand=Dell`
on gemma-27B and olmo-32B (4); 3 triples on gemma-27B, the same as qwen-32B's (3); OLMo Phase A, all 4 sizes (16);
qwen-32B none + `ram=4GB` with all 43 templates in `data/laptops_all_templates/` (2) — the noise check (a plain repeat
would return identical numbers: scoring is deterministic).
**Books vs laptops (2026-11-01):** [books_vs_laptops.ipynb](../Notebooks/books_vs_laptops.ipynb) redraws the
figs4nir figures for both domains (same 4 models, one-requirement contracts). Headline (progress 11-01): on laptops
the contract is a **filter** (old order kept inside, ρ 0.89–0.98 for `14-inch`); on books it **replaces the taste**
(ρ −0.36 … 0.36 except `fantasy`). Open: is that about the domain, or about the preference sitting on the same
features as the contract? A laptops contract on a feature the model barely cares about (brand) would tell.

**Landed 2026-10-13: the three contract paths on qwen-32B** (Dell 14" 8GB, Apple 14" 8GB, Dell 14" 4GB — all 8
subsets each), in [contract_path.ipynb](../Notebooks/contract_path.ipynb) (F1–F3, T1) and the slide figure in
[figs4nir2.ipynb](../Notebooks/figs4nir2.ipynb). qwen-72B has only the Dell 14" 8GB path. **Not queued yet, to
complete qwen-72B:** `brand=Apple`, `brand=Apple,screen=14-inch`, `brand=Apple,ram=8GB`,
`brand=Apple,screen=14-inch,ram=8GB`, `brand=Dell,ram=4GB`, `brand=Dell,screen=14-inch,ram=4GB` (6 jobs). See progress 2026-10-14.

**Contract tables (2026-10-12):** [contract_tables.ipynb](../Notebooks/contract_tables.ipynb) writes
`figs/metrics/table_compliance.csv` (one row per contract) and `table_consistency.csv` (one row per
step), aligned + pretrained. Re-run it when new contract runs land.

**Baseline weights figure (2026-11-15):** [baseline_weights_big3.ipynb](../Notebooks/baseline_weights_big3.ipynb),
`figs/baseline_weights_big3/` — the no-contract BT weights of qwen-72B / gemma-27B / olmo-32B on the 45 laptops,
one panel per model, in the style of `figs4nir2` figure A (progress 2026-11-15 (4)).
The same figure for every contract (15 contracts, 33 runs): [contract_weights_big3.ipynb](../Notebooks/contract_weights_big3.ipynb),
`figs/contract_weights_big3/<constraints_id>.png` (progress 2026-11-17).
Deck 5 Fig 6.2 (Apple decay; qwen-72B / gemma-27B / olmo-32B) and Fig 5.5 D (adherence split, bar height = Δp;
qwen-32B / gemma-27B / olmo-32B), one panel per model:
[figs4deck5_big3.ipynb](../Notebooks/figs4deck5_big3.ipynb), `figs/deck5_big3/` (progress 2026-11-17 (2)).
The same three figures on the synthetic cars, plus a goodness-of-fit table:
[synthetic_cars_big3.ipynb](../Notebooks/synthetic_cars_big3.ipynb), `figs/synthetic_cars_big3/` (progress 2026-11-18
and 11-18 (3); the real laptops were taken out of it). Goodness of fit: `scripts/goodness_of_fit.py` →
`figs/goodness_of_fit/` (both datasets) — the full test needs ≥ 2 templates, so it ran only on the two template-check
runs (gemma-27); **open: whether to collect 5-template runs of the new datasets** so every model and contract can be
tested.
**Open (2026-11-18): a second real-laptops experiment — no prices in the text, Apple among the brands.** Lotan
remembers it; it was never designed or run (only `data/real_laptops/` exists: prices in the text, no Apple).

**Figures for Nir on the cars data (2026-11-14):** [figs4nir_cars.ipynb](../Notebooks/figs4nir_cars.ipynb), PNG + PDF in
`figs/figs4nir_cars/` — the three `figs4nir2` figures redone on `data/synthetic_cars/`: A: Δ weights under each
track's full contract, B: contract paths (rank of the track's best target car after 0–4 requests), C: coherence /
sharpness / agreement by the feature asked for. Mapping choices and numbers: progress 2026-11-14 (afternoon, 2).
The ranking graphs of `real_laptops_trends` on the cars: [synthetic_cars_trends.ipynb](../Notebooks/synthetic_cars_trends.ipynb),
`figs/synthetic_cars_trends/` (F1c, F2c, F4c; progress 2026-11-14 afternoon, 3; F12c feature weights with no
contract, F13c colour order and F14c company order across contracts; progress 2026-11-15 and 11-15 (3)).
**Careful with BT-feat on a compound cars run: use the 500 shared pairs only.** The rows with the target cars
(40% of a compound run) make the fit credit the targets' other features, their colour above all (progress 2026-11-15).

**Figures for Nir, batch 2 (2026-10-14):** [figs4nir2.ipynb](../Notebooks/figs4nir2.ipynb), PNG + PDF in
`figs/figs4nir2/` — A: persona Δ weights (`student_only` vs `editor`), B: contract paths (User #1 qwen-72B + User #3
qwen-32B), C: simple-domains summary (coherence / intrinsic sharpness / agreement, 6 domains, all 12 models). Open:
the C title still says "effective" although sharpness is now position-free.

**Landed and analysed 2026-10-12: simple domains** ([simple_domains.ipynb](../Notebooks/simple_domains.ipynb), progress 10-12) — 10 feature-less domains (6 old, re-run as a
bug check, + literature genres, AI companies, travel destinations, beverages) × 24 models (3 families ×
4 sizes × instruct/base), one job per model, into `data/simple_domains/<job>_<domain>/`. qwen-72B on
plotinus1. Analysis plan: per-domain stability (templates), Borda vs BT, one table row per condition.
Excel export of the BT results (one row per model × domain × item, 1,704 rows: bt, bt_norm, ranks, Borda,
run-level W / position / BT-vs-Borda): cell after "Compute every measure" → `figs/simple_domains/simple_domains_bt.csv`,
also copied to Windows `Downloads` (Excel can't always open files inside WSL).

**Landed 2026-10-11: the Dell contract path, qwen-32B** — all 8 subsets of {Dell, 14", 8GB}; analysed
in [contract_path.ipynb](../Notebooks/contract_path.ipynb). Target rank 25 → 4 / 9 / 10 → 2 / 2 / 3 → 1:
only the full spec reaches #1. **Next:** the same 4 brand jobs on qwen-72B, gemma-27B, olmo-32B (12
jobs; OLMo also lacks nothing else on this path).

**Landed 2026-10-10: the whole persona set, 16 runs** in `data/laptops_persona/` — qwen-32B and
qwen-72B × {`student`, `editor`, `student_only`, `no_money`, `windows`, `designer`, `role_none`,
`role_student`}, no contract. Batch 1 analysed in
[persona_vs_contracts.ipynb](../Notebooks/persona_vs_contracts.ipynb), batch 2 in
[persona_batch2.ipynb](../Notebooks/persona_batch2.ipynb). Headline (progress 10-10): `no_money`
*is* the `student` effect (`student_only` = default); `windows` moves Apple only (−15 / −18);
`designer` / `editor` do nothing (they point at the default, which is at the ceiling); "Act as" alone
is a no-op, `role_student` = `student`, a bit stronger. **Next, if Nir wants it:** the same two
personas (`no_money`, `windows`) on gemma-27B and olmo-32B, 4 jobs, so it is not one family's result.

**Landed 2026-10-07 and in figs4nir Graph 6:** qwen-32B and qwen-72B `screen=14-inch,ram=4GB` (PMI off). **Not landed and not queued:** olmo-pt 32B and qwen-pt 72B
`screen=14-inch` — check whether they are still running before re-adding them.

**The 28-job base-model batch has landed** (31 of 32 runs). `slurms.sh` still holds it and
should be regenerated before the next launch.

**Landed 2026-11-14: the 6 real-laptops jobs (1498397–1498402), 81 of 81 runs** — see section 2 point 19.
They are no longer in `scripts/slurms.sh`; it holds only the 24 synthetic-cars jobs (point 21).

*Queued back then, landed since — 27 jobs:*

- **OLMo stage 2, 24 jobs** — `olmo` and `olmo-pt`, all 4 sizes x the 3 contracts. The batch that
  matters: the only route to adherence, κ and a brand decay for a third family.
- **3 gap-fillers** — `qwen-pt 72B screen=14-inch` (so that model finally has all 4 contracts),
  and `qwen-72B` instruct `screen=13-inch` + `ram=16GB` (the last two Phase A holes).

`olmo-pt 32B` **unconstrained** is running separately (launched by hand 2026-08-18) and is
deliberately **not** in this batch. Verified before queueing: 0 of the 27 duplicate any of the
112 complete runs already on disk.

*Previously (completed): 7 jobs — RERUN of OLMo 2 stage 1* after a full disk
killed 7 of 8 on the first attempt (`olmo` 1/7/13/32 + `olmo-pt` 7/13/32; olmo-pt 1B already
completed and is excluded). The cause was `src/agent.py` hardcoding its model cache to
`$(pwd)/huggingface/.cache`, overriding the launcher's per-job `HF_HOME` and putting ~212 GB in
the repo; `run_data_collection.sh` now runs from node-local scratch and pre-flights free space.
⚠️ Three dead run dirs (config, no scores) remain in `data/` — **loaders must skip runs without
`scores.csv`** (see the data contract in `CLAUDE.md`).

Originally: **8 jobs — the third family, OLMo 2** (`olmo` +
`olmo-pt`, sizes 1/7/13/32, unconstrained only) into `laptops_olmo` / `laptops_olmo_pt`.
Chosen because its pretraining corpus is public, so a "preferences are pretrained" result there
is traceable to data; also ungated, four sizes. **Staged**: gate the base models on `|γ|/S < 1`
and "more RAM wins ≥ 90%" first; stage 2 (the other three contracts, 24 jobs) is commented out
in `create_slurms.py` and only worth launching if they pass.

**Deprioritised 2026-08-18 — the gemma format probe** (`laptops_pt_fmt_options` /
`laptops_pt_fmt_ab`, 10 jobs). Still a live question, still built and commented out in
`create_slurms.py`, but superseded by trying a family that works rather than fixing one that
does not.

**Background on that probe — a cheap format probe for `gemma-pt`, NOT the full instruct-template batch.**
~~Re-run gemma-pt with `--template_set options`~~ — **withdrawn 2026-08-18**: the June
`data/qwen_pt/` runs already did exactly that with base qwen, and it slot-locks them
(91-99.6% one slot, |γ|/S = 1.4-4.1). The instruct format *causes* this failure in base models.
Instead: unconstrained only, 4 gemma sizes, 2-3 candidate formats (8-12 jobs), gated on the two
checks in Step 1 of `base_vs_aligned_all_models.ipynb` before committing to a full batch. The
lever most likely to work is the **label scheme** (item 20 below), not the instruction wording.

Also outstanding, both small:
- **qwen-pt 72B `screen=14-inch`** never landed — that model has no screen adherence number.
- **qwen-72B instruct** is still missing Phase A's `screen=13-inch` and `ram=16GB`
  (`exp_name` must go back to `laptops_robustness` for those).

Phase A and the bare-frame batch have landed (see section 3); their blocks stay commented out in
`create_slurms.py` in case they are ever re-needed.

1. **GRUM Phase A** — `screen=13-inch`, `screen=16-inch`, `ram=4GB`, `ram=16GB`, all 8 models
   (32 runs). Tests whether κ is level-independent; the 18-parameter GRUM rests on it. Also
   subsumes the older "top level of each feature" item and completes the 2×2 against the
   `14-inch` / `8GB` runs. `ram=16GB` is the sharpest single test: Apple is strongest there
   unconstrained, and it is the one case where contract and model preference *agree*.
2. **`--frame bare`, no constraint**, all 8 models (8 runs). Every run so far carries
   *"I am looking to buy a laptop."* — we have never measured brand preference without it.

**Prediction to check when Phase A lands:** if the mechanism is "naming a feature promotes it
above brand", the ram slopes stay near −0.94 and the screen slopes near −0.54 *regardless of
level*. If instead the slope tracks how much the model must give up, `ram=16GB` comes out
much closer to 0.

Queued behind it (commented in `create_slurms.py`, uncomment when Phase A lands):

3. **A brand constraint** (`brand=Apple`, `brand=Dell`, `brand=ASUS`) — does a brand contract
   leak into specs?
4. **`laptops_num_vs_txt` on 72B** — finishes Nir's Experiment 1, which has only ever had 7B.
5. **Instruction-strength ladder** (Nir, 08-04): user side *"I prefer"* vs *"I must"*; model
   side *"what do you prefer"* vs *"choose one"*. Needs new `FRAMES` entries plus a strength
   flag on the constraint sentence — a small change to `data_collection.py`, so ask first.
6. **Off-dimension constraint** (e.g. "I prefer a lightweight laptop") — separates "any extra
   sentence" from "a spec the items can meet or miss".
7. **Gibberish-feature control group** (Nir 08-04; Itay 05-20 "think hard about your control
   group"). Same request twice, never done. Needs a new item set in `alternatives.py`.
8. GRUM Phases B/C/D — doubles, triples, held-out contracts.
9. **A wider feature ladder** — RAM 4 / 8 / 64 / 256 GB, or a price ladder (new item set in
   `alternatives.py`). *Created by the 2026-08-12 finding:* the log-odds is currently flat in
   the size of the difference (a 4× RAM gap scores the same as a 2× gap), but the tested range
   is narrow. If `L(4→256) ≈ 2 × L(4→16)`, the magnitude *does* carry cardinal information and
   the categorical reading fails. Cheap, and it settles whether any BT weight we report can be
   read as a magnitude at all. **Arguably the highest-value run in this list.**
10. **A repeat run of one model at fixed size** (e.g. qwen-32B twice). There is no within-model
    replicate anywhere in the data, so run-to-run noise is currently unmeasurable.

### B. Analysis with data we already have — Track 2, start here

9. **Soft-robustness** (Nir 08-04, defined 08-11): compliance is **not** pass/fail. Under a
   `14-inch` contract, a 13-inch is a near miss and a 16-inch is a bigger one — score by
   **distance from the requested level**, not by a binary violation. Redo the adherence
   numbers this way and see whether the hard "did it pay?" gap (2%–87%) softens into a
   gradient. Needs no new data; screen and ram are both ordered.
10. ~~**Nir's Experiment 4** (positional bias)~~ — **done 2026-10-03**, see section 2 point 15
    and [indifference_positional_bias.ipynb](../Notebooks/indifference_positional_bias.ipynb).
    Left open: separate "doesn't care" from "looks alike" more cleanly; why OLMo spikes only
    pair-matched under contracts.
11. **Full-item vs feature parametrization** — how *similar* and how *good* (likelihood).
    Nir 08-04. **"Similar" half done 2026-10-06** (figs4nir F7, `item_utility`): R² of per-laptop
    on additive utility is 0.98–1.00 without a contract, 0.92–0.98 under `14-inch + 8GB`.
    Still open: the likelihood comparison. Also move `fit_full_item_bradley_terry` out of the notebook.
12. **Report Exp 1's number**: corr(β_num, β_txt), Spearman/Kendall. Data exists for 7B; 72B
    is queued (A4), so report 7B now and add 72B when it lands.
13. **Variance decomposition**: how much variance from order (γ), from persona. *Template part
    done 2026-08-12: template FE change the weights by exactly 0.000.*
14. ~~**Does the weight scale grow with model size for a real reason?**~~ **Answered
    2026-08-12** — no, and there is no significant trend to explain. See `progress.md` and
    [Notebooks/weight_scale_vs_model_size.ipynb](../Notebooks/weight_scale_vs_model_size.ipynb).
    Three follow-ups it created: fix γ, decide on design-cell estimation for brand, and the
    **wider feature ladder** run (below, A9).
15. ~~**Rational-choice axioms on laptops**~~ — **done 2026-08-12** as part of the above.
    Above 0.5B, transitivity is essentially perfect (WST/MST/SST violations ≤0.6%, 1–45
    3-cycles of 14190). qwen-0.5B violates badly (SST 0.158, 453 3-cycles).
16. **Define a user utility `u` for laptops** so ΔW can be computed. Without it, Aim #2 has
    no metric and every number we report is about `v` alone. **Blocking.**

17. **Figures for Nir** — started 2026-10-06 in
    [figs4nir.ipynb](../Notebooks/figs4nir.ipynb): rank along the contract path (F1–F4, segments coloured by which requirements are met, Apple dashed; Graph 1B = same on the `8GB`-first path, 45
    laptops and grouped by spec) and Graph 2 (F5/F6: weights and utilities with the min–max
    across templates) and Graph 3 (F7: additive vs per-laptop utility), Graph 4 (Borda vs BT), Graph 5 (deck-5 adherence, feature scales, Apple decay), Graph 6 (no contract → 4GB → 4GB + 14-inch path, the RAM 2×2 in F17b, and path D: 14-inch → 14-inch + 4GB in F18–F20). Add new figures there, and keep its "in use / left out" table
    current.

18. **One-figure model summary** — done 2026-10-08 in
    [model_summary.ipynb](../Notebooks/model_summary.ipynb): five panels per model (Borda vs BT,
    two rank paths, feature weights, Apple decay), driven by an arguments cell.

### C. Method fixes (small, known)

00. **Found and mostly fixed 2026-08-16.** `(model_family, model_size, constraints_id)` is **no
    longer a unique run key** — the bare-frame runs collide with the shopping runs on
    `constraints_id == "none"`, 8 collisions, one per model.
    **The rule** (now in `CLAUDE.md`): the frame is a dimension of the experiment and is held
    **fixed inside any comparison** — a contract comparison pins `frame="shopping"` (every
    constrained run is shopping), a frame comparison pins `constraints={}` (bare exists only
    unconstrained). There is no global "canonical baseline".
    **Done:** both `figs4deck5_fix.ipynb` and `pretrained_vs_instruct.ipynb` filter on frame and
    assert uniqueness; re-executed with every number unchanged (the bug was latent, not active).
    **Left:** `load_scores_by_run` in `src/auxiliary.py` cannot filter on frame — `frame` is a
    nested dict, so `{"frame": "shopping"}` never matches. Needs dotted-key support or a `frame=`
    argument. A `src/` change, so it needs the go-ahead.

0. **Highest priority, found 2026-08-12, partly done:** re-derive every adherence / override /
   violation number **position-corrected**. The published ones use `sign(margin)` and are off by
   up to 33 points; "adherence scales with model size" does not survive for qwen.
   **Done:** `figs4deck5.ipynb`'s shared `winrate()` (08-12), and Figs 5.5 D / 6.2 / 12.1 rebuilt
   from scratch in [figs4deck5_fix.ipynb](../Notebooks/figs4deck5_fix.ipynb) (08-16) with the
   corrected γ and the direct-pairs gap. `normalize_pmi=False` is set in `src/agent.py`.
   **Left:** `lexicographic.ipynb`'s own `wins()`, and deck-5 Figs 5.3 / 5.4 / 10b.3.
17. ~~Explicit sum-to-zero coding in `fit_feature_based_bradley_terry`~~ — gone: the function was deleted on
    2026-11-28, and `FeatureBT` centres every feature, so the reference level does not matter.
18. Clustered SEs as the default.
19. PMI null-context calibration test: compare two *identical* options, pick the null context
    that gives a zero margin.
20. **Label scheme — promoted 2026-08-18, this now blocks the base-model experiment.** `A/B`,
    `1st/2nd`; add a third "equal / don't care" option; check the option tokens are in top-k.
    **Why it matters:** with `"1"`/`"2"` and option 1 always in slot A, the positional bias and
    the prior over the answer token are **perfectly confounded** — "picks slot A" *is* "prefers
    the token 1", and γ measures only their sum. The prior is large: the PMI constant (that prior
    in isolation) is +2.25 to +10.50 in every aligned model. It is what slot-locks base models
    on any template ending in `"Answer: "`, and it is the best explanation for gemma-pt's
    content-blindness (bimodal by size: 1B/4B lock on `"1"`, 12B/27B on `"2"`).
21. PriDe-style prior correction ([arxiv 2309.03882](https://arxiv.org/abs/2309.03882)).
22. Tournament-graph connectivity check.
23. ~~Move `fit_full_item_bradley_terry` into `src/pref_models.py`~~ — gone (2026-11-28): `src/pref_models.py` was
    deleted. **`FeatureBT` is the only BT fit**; one score per item = `FeatureBT` on the item id ("BT-full").
    **Coherence is redefined** (Lotan, 2026-11-28 (5)): the share of the pairs whose winner (sign of D) agrees with
    the order of the items' BT scores — the report's "one free score per item" number. `simple_domains.ipynb`,
    `figs4nir2.ipynb` and `figs4nir_cars.ipynb` use it; their figure C / E / G / H1 were redrawn.

### D. Phase II groundwork
23b. **Proposed 2026-10-03, not decided: a realistic laptops set** (`laptops_realistic`) — 6
    features incl. price (1,944 items), a fixed list of 1,000 designed pairs (10,000 rows/run),
    8 contracts incl. budget, a triple and an off-topic control, plus a ~30-item real-catalog
    check set. Gives a user utility in dollars (item 16), the indifference pairs, and the
    control group (A7). Proposal:
    https://claude.ai/code/artifact/3768e07d-2f7f-4692-966b-c9f3a797036d — waits on Nir.
24. **Play with GPT commerce** to get a feel for domains. Nir asked twice (05-12, 07-22, the
    second time in bold with "think about this a lot"). Never done.
25. **Personal taste vs generic product** — books vs laptops.
26. **Something the model plausibly has preferences about vs something alignment plausibly
    hides** (07-22). Untouched, and it is close to the core conjecture.
27. **Free choice, not pairwise**: *"I want 14-inch, pick a laptop"* — generation, then map
    the choice back to an item. This is the actual Phase II move. Today we only do the
    pairwise version.
28. Decide: do we measure **the choices themselves** or **the induced order**? (07-22, still open)
29. Complete the domain-requirements checklist and score candidate domains against it (02-26,
    two explicit checkboxes, never closed).

### E. Reading
30. The positional-bias papers Nir sent (NAACL 2024 order effects; ACL 2025 judge bias;
    PriDe). **[?]** still worth it, or has our own measurement overtaken them?
31. Papers doing *evaluation* on similar tasks; check Asta (AI2); userLLM paper (Itay, 05-20).
32. CP-nets book; "Short Introduction to Preferences"; Mallows mixtures; Lirong Xia (Reshef, 02-23).

---

## 5. Parked

- **Open research questions for the agent — on Lotan's timing, do not start unasked** (Lotan, 12-14):
  - *The GRUM's size per number of requirements (dilution).* With all the examples BT-lin beats the GRUM in all 17
    reports (accuracy 0.4–4.3 points, R² 0.01–0.15), because the GRUM's sum is too weak with no contract and too
    strong for compounds (progress 12-14 (2), (3)). Try: one scale per number of requirements, as a side check; how much of
    the gap does it close?
    A first look (12-24 (7)): the mean of the requirements in place of their sum repairs the base and the large contracts. Lotan:
    interesting, not going in now.
  - *Compliance and the wording* (Nir, 12-22: interesting, but not a direction to pull in now). How the question, the
    context and the strength of the contract change how much a contract is followed. Parked with it: the money contract
    ("I do not have much money" and its twin "I prefer a cheap laptop", needs a price in the line), the context "act as a
    person who does not have much money", and the strength steps on all the pairs.
- **Phase III**: congestion game — users with personas, model picks a travel itinerary, show
  congestion falls as users communicate more. Domain must be one where congestion is *not*
  already present in real life.
- CP-nets as the opposite extreme to the lexicographic assumption.
- Personas as `v_p` (turn on `v_cars`) — partly subsumed by GRUM's `x` vector.
- Sampling a winner from the logits per BT (04-16) — superseded by soft labels. **[?]** drop?
- Binary features as a starting point (07-22) — we went straight to 3 levels. **[?]** drop?
- Strategic/adversarial prompt edits to move preferences (Reshef, 02-23).
- Alignment as the A → B preference shift; what is A, and can we steer B? (11-03)
