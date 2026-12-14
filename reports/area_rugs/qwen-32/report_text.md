# area_rugs × qwen-32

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 73% of the pairs | push to option 1: 1.3 log-odds, against a typical preference of 4.7 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +30.9 log-odds (-6.9 with no contract); lowest: shag, +24.0 |
| 4 | Keeps the preferences the contract does not name | consistency 0.78 among the items that meet the contract (0.47 among the rest) | lowest: shag, 0.10 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 91% of the pairs | lowest: 5 requirements, 90% (best possible there: 97%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 73% | 73% |
| option 1 is chosen | 59% | 50% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **color** (range 8.7 log-odds). Matters least: **material** (4.2).
- Most wanted: multicolor, modern, hand-knotted. Least wanted: animal print, pink, orange.
- Fit, R²: linear BT (one weight per feature level) 0.759; full BT (one free score per item) 0.805.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +1.27 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 11 | -5.9 | +30.5 | 100% |
| 2 | 3 | -11.9 | +31.5 | 100% |
| 3 | 2 | -9.1 | +30.2 | 100% |
| **all** | 16 | -6.9 | +30.9 | 100% |

No number for 36 more requirements: 8 ask for the favourite level itself (nothing to override), 28 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *shag*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| color | 13 | 8.7 | 0.96 | 0.89 |
| style | 8 | 7.1 | -0.55 | 0.59 |
| pattern | 9 | 6.9 | -1.00 | 0.59 |
| material | 6 | 4.2 | 1.00 | -0.27 |
| **consistency = the mean** | | | **0.10** | **0.45** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **material** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| polypropylene | +2.91 | +0.91 | +0.23 | +2.42 |
| polyester | -2.91 | -0.91 | -1.71 | +0.17 |
| cotton | +nan | +nan | +0.74 | -4.70 |
| nylon | +nan | +nan | -0.50 | +1.82 |
| viscose | +nan | +nan | -1.29 | +0.48 |
| wool | +nan | +nan | +2.54 | -0.18 |
| **correlation** | | **1.00** | | **-0.27** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.78 | 0.47 |
| median | 0.85 | 0.45 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 92% | 47% | 96% |
| 3 | 91% | 47% | 96% |
| 4 | 90% | 47% | 97% |
| 5 | 90% | 30% | 97% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (26 runs, 41730 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.19 / 64% | 0.18 / 69% | 0.10 / 68% |
| 200 | 0.02 / 51% | 0.34 / 71% | 0.17 / 72% | -0.05 / 72% |
| 500 | -11674673559872294879232.00 / 53% | -264135956743969033945088.00 / 77% | -35.83 / 59% | -277.28 / 62% |
| 1000 | -4662554667290930970624.00 / 56% | -3.99 / 75% | 0.45 / 79% | 0.32 / 81% |
| 2000 | -2371355525383274364928.00 / 61% | 0.85 / 89% | 0.72 / 84% | 0.67 / 85% |
| 5000 | -2087034589626318716928.00 / 70% | 0.92 / 93% | 0.78 / 86% | 0.75 / 87% |
| 10000 | -23944667430925246464.00 / 81% | 0.92 / 94% | 0.79 / 87% | 0.77 / 88% |
| 41730 | 0.93 / 94% | 0.93 / 95% | 0.80 / 88% | 0.80 / 88% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.84 | 0.98 | 0.98 | 5.2% | 2.8% / 5.1% | 0.0% |
| animal print | 1 | 0.90 | 0.99 | 1.70 | 4.2% | 4.6% / 6.3% | 0.5% |
| pink | 1 | 0.87 | 0.99 | 1.53 | 4.8% | 4.1% / 5.1% | 0.5% |
| industrial | 1 | 0.93 | 1.00 | 1.32 | 4.0% | 6.1% / 7.6% | 0.5% |
| polyester | 1 | 0.95 | 1.00 | 1.66 | 5.1% | 4.6% / 6.3% | 0.0% |
| traditional | 1 | 0.95 | 1.00 | 1.09 | 4.7% | 4.8% / 8.1% | 0.5% |
| machine-woven | 1 | 0.91 | 0.99 | 2.20 | 5.2% | 5.1% / 8.9% | 0.0% |
| shag | 1 | 0.89 | 0.99 | 1.89 | 6.5% | 5.6% / 9.9% | 1.6% |
| floral | 1 | 0.93 | 1.00 | 1.59 | 3.9% | 3.3% / 5.1% | 0.0% |
| yellow | 1 | 0.85 | 0.99 | 1.34 | 6.0% | 6.1% / 7.3% | 1.1% |
| wool | 1 | 0.85 | 1.00 | 1.09 | 5.7% | 7.1% / 9.1% | 0.5% |
| modern | 1 | 0.96 | 1.00 | 1.18 | 4.2% | 4.1% / 4.8% | 0.0% |
| geometric | 1 | 0.96 | 1.00 | 1.78 | 4.7% | 4.6% / 5.8% | 0.0% |
| gray | 1 | 0.94 | 0.99 | 1.57 | 4.0% | 3.8% / 5.6% | 0.5% |
| traditional + polyester | 2 | 0.95 | 1.00 | 1.26 | 4.3% | 3.5% / 5.6% | 0.0% |
| pink + polyester | 2 | 0.93 | 0.99 | 1.38 | 4.0% | 4.1% / 4.8% | 0.0% |
| animal print + traditional | 2 | 0.95 | 0.99 | 1.41 | 4.5% | 5.3% / 6.8% | 0.0% |
| wool + modern | 2 | 0.95 | 0.99 | 1.32 | 3.9% | 2.5% / 5.3% | 0.5% |
| traditional + polyester + machine-woven | 3 | 0.95 | 1.00 | 1.28 | 4.2% | 3.5% / 5.6% | 0.0% |
| pink + polyester + shag | 3 | 0.93 | 0.99 | 1.38 | 4.0% | 3.5% / 5.1% | 0.0% |
| wool + modern + geometric | 3 | 0.95 | 0.99 | 1.28 | 2.6% | 3.5% / 5.6% | 0.0% |
| traditional + polyester + machine-woven + floral | 4 | 0.95 | 0.99 | 1.62 | 3.9% | 3.0% / 5.6% | 0.5% |
| pink + polyester + shag + floral | 4 | 0.93 | 0.99 | 1.33 | 3.1% | 2.5% / 5.6% | 0.0% |
| wool + modern + geometric + gray | 4 | 0.94 | 0.99 | 1.58 | 2.9% | 3.0% / 6.1% | 0.0% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.94 | 0.98 | 2.09 | 2.8% | 3.5% / 4.6% | 0.0% |
| pink + polyester + shag + floral + traditional | 5 | 0.93 | 0.99 | 1.50 | 2.9% | 2.3% / 4.6% | 0.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs qwen-32`.
