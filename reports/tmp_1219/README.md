# Checks of 2026-12-19: goodness of fit and metric checks (exploratory)

Temporary. Nothing in `scripts/report.py`, `src/`, `data/` or the regular reports was changed. Scripts:
`scripts/tmp_1219/`. Every check runs on the **457 runs of the 21 regular reports** (6 domains × 3–4 models), the same
runs and setting `report.py` uses, read through the gate. Where a number exists in a regular report, it was reproduced
exactly first: cycles (457 runs), sharpness (457), BT-lin and BT-full accuracy (283).

| task | page | the main finding, in one line |
|---|---|---|
| 1 | [1_cycles](1_cycles/README.md) | cycles are rare (0.3–1.0%); above BT + noise in stocks and the one-template domains, not in the three-template ones |
| 2 | [2_triangle](2_triangle/README.md) | the triangle residual is 3.5–11 × noise, and it is mostly one-sided: compression |
| 3 | [3_sharpness](3_sharpness/README.md) | the learned model on all pairs is 0.03 less sharp than D on the measured pairs (median) |
| 4 | [4_ladders](4_ladders/README.md) | BT-lin captures 84% of what a free cell mean captures; across contracts the diagonal GRUM 68–91%, the full GRUM 86–96% |
| 5 | [5_compliance](5_compliance/README.md) | direct effect under a contract 82–100%; total 69–94%; the model matches the measured D (r = 0.88) |
| 6 | [6_hierarchy](6_hierarchy/README.md) | RUM, WST, MST hold for 97–99% of triads; SST fails in 30% (12% under BT + noise); exact BT in 46–77% |
| 7 | [7_effects](7_effects/README.md) | every requested level is clear of 0; for γ the wording is the larger uncertainty, for B the pairs are |
| 8 | [8_templates](8_templates/README.md) | template noise of D is 1.75–1.83 (gemma); 13–14 templates bring it under 0.5; 25 paraphrases + config ready, not launched |
| 9 | [9_position](9_position/README.md) | the slot push of one pair varies 2–22 × (median 6 ×) more than noise; in gemma it is largest in near-tie pairs |

## 1. Cycles against what BT expects

Cycles are rare: 0.3–1.0% of the triads on average per domain, at most 3.4% in one run. In the three-template domains
(rugs, chairs, synthetic laptops) the observed share is what BT + noise gives (39 of 216 runs above the 95% interval,
28 below). In the stocks it is 8 × higher (1.0% against 0.13%; 64 of 76 runs above). In the one-template domains
(synthetic cars, real laptops) it is higher too with the 0.5 rule, but not with the noise one template really has (task 8):
then BT + noise gives as many cycles as observed (gemma) or more (olmo, qwen). [1_cycles](1_cycles/README.md)

## 2. Triangle residual: RMS and 95th percentile

The residual Δ = D_ab + D_bc + D_ca is far above noise in nearly every run: the RMS is 3.5 × noise in the rugs and chairs,
5–6 × in stocks and synthetic laptops, 8.5–11 × in real laptops and cars. It is not random: in 75–87% of the transitive
triads the long edge is **shorter** than the two short ones together (noise gives 50%; median long / (two short) 0.83,
gemma 0.69). This is what a scale with a ceiling gives, and it explains why the cycles are rare while BT is far from exact.
The 10 worst triads of every no-contract run are listed. [2_triangle](2_triangle/README.md)

## 3. Sharpness on the learned model

Over all item pairs, BT-lin gives a sharpness 0.03 lower than the report's number (median; GRUM 0.03, BT-full about the
same). All pairs against measured pairs changes almost nothing (within 0.025) except the compound runs of the synthetic cars.
So the report's number is not inflated by which pairs were measured; the small gap is the shrinkage of a fit.
[3_sharpness](3_sharpness/README.md)

## 4. Likelihood fit ladders

With a fixed noise variance (own templates, or the template check for T = 1), BT-lin captures a median 84% of the gap
between γ only and a free mean per ordered pair, BT-full 87% (stocks lowest: 73% / 79%; held-out the same). 6% of the gap
(up to 29%) is the slot push varying between pairs, which no BT can take. AIC still prefers the saturated model in 402 of 457
runs: at the measured noise the misfit is real. Across contracts: BT that ignores the contract takes 3–42% of what a
BT-lin per contract takes; adding only the diagonal blocks of B (compliance) takes 68–91% of the rest, the full GRUM 86–96%
(held-out the same). Leakage matters most in the stocks (diagonal 68% → full 87%). One γ per contract beats one shared γ by
every criterion (γ per run from −9.2 to +11.9). [4_ladders](4_ladders/README.md)

## 5. Compliance via the learned model, in probability

Direct effect (only the requested feature differs), from the GRUM: before the contract 50–64%, under it 90–100% for levels,
82–95% for directions in the stocks. Total effect (other features free): 69–94% under the contract, close to the measured D
on the same pairs (r = 0.88 over 806 requirements); it falls with the number of requirements (levels: 98% with one, 81%
with five), the report's level-against-level number does not. BT-lin per run gives the same numbers. A plain average over
levels is hurt by levels held by one item (real-laptop RAM: direct 0.53–0.60); weighting by items fixes it. Four report
numbers of 0–5% rest on 1–2 pairs. [5_compliance](5_compliance/README.md)

## 6. Hierarchy of assumption tests

Share of triads that violate each, mean over 457 runs (under BT + noise in brackets): RUM triangle 1.8% (0.2%), WST = cycles
0.5% (0.2%), MST 2.7% (0.8%), SST 30% (12%), exact BT beyond noise 46–77% (5%). The weak conditions hold almost everywhere;
the break is between MST and SST, which fits the compression of task 2. [6_hierarchy](6_hierarchy/README.md)

## 7. Effect sizes with confidence intervals

γ of the no-contract run ranges from −8.2 (office chairs, gemma: option 2 chosen 100% between equal items) to +5.7 (stocks,
qwen-32: option 1 99.7%). The requested level of every requirement has a shift of +2.1 to +27.8 log-odds (the item with it
wins 89–100%; a direction: +1.5 to +8.2 per sd, 82–100%), every 95% interval clear of 0 (pairs and templates). 60–91% of the off-diagonal coefficients (leakage) are clear
of 0; the largest are 1–6 log-odds (the stocks' "no P/E" under "high overall risk": +8 to +16). Uncertainty: for γ the
template interval is 4 × the pair interval (median), for B it is 0.45 ×. [7_effects](7_effects/README.md)

## 8. Template pilot (prepared, not launched)

The two template checks (gemma-27, 5 templates, 200 pairs): template noise of D σ = 1.83 (real laptops) and 1.75 (cars),
agreement r = 0.99; template 1 ("Do you prefer option 1 or option 2?") moves D most. σ / √T falls under 0.5 at T = 14 / 13
(T = 6 for the median 3-template run, 25 for the noisiest). 25 paraphrases written (same task; 5 more written and rejected
because they change it) and a run config: gemma-27, no contract, the same 200 pairs, 10,000 prompts per domain. To launch,
the prompter and the plan line go into `src/` — not done. [8_templates](8_templates/README.md)

## 9. Position bias per pair

The slot push of one pair, γ_ab = (M[a,b] + M[b,a]) / 2, varies between pairs 2–22 × more than noise gives (median 6 ×);
in 27% of the pairs it has the other sign than γ. In gemma it is largest where the model is least sure (r with |D| = −0.72
median), in the other models it barely depends on |D|. The 10 pairs with the largest deviation are listed per run.
[9_position](9_position/README.md)

## What was assumed

- **The runs:** the 21 regular reports, in `report.py`'s default setting. Branch `tmp-1219-checks` starts from `main`
  (which contains all of `pipeline-part1`).
- **Noise of D or S of one pair:** T ≥ 2 = the run's template noise / √T; T = 1 = 0.5 per prompt → 0.35 on D and S (the
  reading of task 9). Tasks 1, 2, 6 also with 0.5 on D, and with the measured template-check noise (gemma's, for all three
  models).
- **Task 4:** fixed variance of a prompt = the run's own spread over its templates; T = 1: σ_Y of the gemma template check
  (2.57 / 2.44) for all three models.
- **"Diagonal B"** = the diagonal blocks of `docs/grum_formalization.md` (a requirement on f moves only f's weights);
  coefficients are read centred within a feature, so they do not depend on the dropped level.
- **Task 6:** MST added between WST and SST. **Task 7:** pairs and templates bootstrapped separately; items not done
  (optional). **Task 8:** the paraphrases were written by Claude (the agent of this session); no other model checked them.
