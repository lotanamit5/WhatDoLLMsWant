# area_rugs × olmo-32

- **Items:** 363, each with 5 features: color (13 levels), material (6 levels), technique (8 levels), pattern (9 levels), style (8 levels)
- **Pairs measured:** 2,000 of the 65,703 (3%) per run, each in both orders × 3 question templates
- **Runs:** 26: no contract + 25 contracts (up to 5 requirements); 312,000 prompts in all

Every prompt starts with: *"I am looking to buy an area rug."*

The setting of this report: rep `default`, frame `rug_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 26 | done 26 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 26 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 71% of the pairs | push to option 2: 0.1 log-odds, against a typical preference of 0.7 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 90% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +9.0 log-odds (-1.1 with no contract); lowest: shag, +4.9 |
| 4 | Keeps the preferences the contract does not name | consistency 0.62 among the items that meet the contract (0.38 among the rest) | lowest: animal print, 0.00 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 89% of the pairs | lowest: 5 requirements, 87% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 71% | 63% |
| option 1 is chosen | 47% | 55% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **style** (range 1.4 log-odds). Matters least: **technique** (0.5).
- Most wanted: modern, wool, multicolor. Least wanted: industrial, pink, animal print.
- Fit, R²: linear BT (one weight per feature level) 0.664; full BT (one free score per item) 0.735.
- The winner of a pair is predicted in 90% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -0.12 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 10 | -0.9 | +8.7 | 100% |
| 2 | 4 | -1.5 | +9.1 | 100% |
| 3 | 2 | -1.3 | +9.7 | 100% |
| **all** | 16 | -1.1 | +9.0 | 100% |

No number for 36 more requirements: 11 ask for the favourite level itself (nothing to override), 25 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *geometric*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| style | 8 | 1.4 | 0.30 | 0.06 |
| color | 13 | 1.1 | 0.81 | 0.68 |
| material | 6 | 0.8 | 0.66 | 0.72 |
| technique | 8 | 0.5 | 0.75 | 0.21 |
| **consistency = the mean** | | | **0.63** | **0.42** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **style** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| modern | +0.55 | +2.42 | +0.60 | +2.23 |
| farmhouse | +0.40 | -0.13 | +0.08 | -1.05 |
| boho | +0.25 | -0.22 | +0.33 | -0.50 |
| lodge | +0.19 | -0.23 | +0.33 | +0.35 |
| coastal | -0.04 | -1.24 | +0.15 | -0.88 |
| glam | -0.20 | +0.14 | -0.32 | -0.46 |
| traditional | -0.39 | -1.64 | -0.30 | -1.23 |
| industrial | -0.76 | +0.89 | -0.88 | +1.53 |
| **correlation** | | **0.30** | | **0.06** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.62 | 0.38 |
| median | 0.75 | 0.42 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 91% | 47% | 96% |
| 3 | 90% | 48% | 96% |
| 4 | 88% | 45% | 96% |
| 5 | 87% | 33% | 96% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (26 runs, 41730 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.18 / 63% | 0.01 / 67% | 0.05 / 69% |
| 200 | 0.02 / 51% | 0.33 / 69% | 0.10 / 71% | 0.01 / 72% |
| 500 | 0.05 / 53% | 0.56 / 76% | -57.29 / 59% | -236.26 / 62% |
| 1000 | 0.09 / 56% | -1.15 / 77% | 0.37 / 78% | -0.71 / 79% |
| 2000 | -22002728639965658349568.00 / 61% | 0.90 / 89% | 0.69 / 82% | 0.63 / 83% |
| 5000 | -3334360493828130996224.00 / 70% | 0.94 / 92% | 0.76 / 85% | 0.74 / 86% |
| 10000 | 0.73 / 82% | 0.95 / 93% | 0.78 / 85% | 0.76 / 86% |
| 41730 | 0.96 / 94% | 0.95 / 94% | 0.79 / 86% | 0.79 / 86% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.35 | 0.94 | 0.27 | 5.1% | 5.3% / 5.8% | 0.0% |
| animal print | 1 | 0.57 | 0.99 | 0.37 | 5.1% | 8.1% / 9.9% | 0.5% |
| pink | 1 | 0.63 | 0.98 | 0.46 | 5.1% | 4.6% / 6.8% | 0.0% |
| industrial | 1 | 0.84 | 0.99 | 0.54 | 3.9% | 4.1% / 5.6% | 0.0% |
| polyester | 1 | 0.72 | 0.99 | 0.84 | 5.4% | 5.1% / 6.6% | 0.0% |
| traditional | 1 | 0.83 | 1.00 | 0.52 | 4.5% | 3.0% / 4.3% | 0.0% |
| machine-woven | 1 | 0.66 | 0.99 | 0.61 | 6.0% | 9.4% / 9.4% | 0.0% |
| shag | 1 | 0.53 | 0.98 | 0.36 | 4.7% | 6.6% / 9.4% | 0.5% |
| floral | 1 | 0.81 | 0.99 | 0.68 | 4.7% | 5.6% / 5.3% | 0.0% |
| yellow | 1 | 0.54 | 0.99 | 0.37 | 5.9% | 6.3% / 8.9% | 1.1% |
| wool | 1 | 0.63 | 1.00 | 0.57 | 5.0% | 6.1% / 6.8% | 0.0% |
| modern | 1 | 0.83 | 0.99 | 0.64 | 4.8% | 4.8% / 6.1% | 0.0% |
| geometric | 1 | 0.88 | 1.00 | 0.57 | 3.8% | 5.1% / 5.8% | 0.0% |
| gray | 1 | 0.75 | 1.00 | 0.43 | 3.6% | 5.3% / 6.3% | 0.0% |
| traditional + polyester | 2 | 0.81 | 0.99 | 0.51 | 4.3% | 4.8% / 7.3% | 0.5% |
| pink + polyester | 2 | 0.64 | 0.98 | 0.53 | 5.1% | 4.8% / 5.6% | 2.1% |
| animal print + traditional | 2 | 0.81 | 1.00 | 0.46 | 3.0% | 4.3% / 4.6% | 0.0% |
| wool + modern | 2 | 0.80 | 0.99 | 0.60 | 4.0% | 5.3% / 6.6% | 0.5% |
| traditional + polyester + machine-woven | 3 | 0.84 | 0.99 | 0.49 | 3.5% | 2.5% / 4.1% | 0.0% |
| pink + polyester + shag | 3 | 0.59 | 0.99 | 0.48 | 4.4% | 3.3% / 4.3% | 1.1% |
| wool + modern + geometric | 3 | 0.81 | 0.99 | 0.63 | 4.5% | 4.6% / 5.8% | 0.0% |
| traditional + polyester + machine-woven + floral | 4 | 0.80 | 0.99 | 0.56 | 4.2% | 3.3% / 4.8% | 1.1% |
| pink + polyester + shag + floral | 4 | 0.64 | 0.99 | 0.54 | 4.2% | 5.1% / 7.3% | 0.0% |
| wool + modern + geometric + gray | 4 | 0.75 | 0.98 | 0.66 | 4.2% | 4.1% / 4.6% | 0.0% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.74 | 0.98 | 0.59 | 3.8% | 3.0% / 3.5% | 0.0% |
| pink + polyester + shag + floral + traditional | 5 | 0.73 | 0.99 | 0.54 | 3.9% | 4.3% / 6.1% | 0.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs olmo-32`.
