# area_rugs × qwen-72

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 84% of the pairs | push to option 1: 0.7 log-odds, against a typical preference of 6.5 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +24.2 log-odds (-7.4 with no contract); lowest: pink, +17.5 |
| 4 | Keeps the preferences the contract does not name | consistency 0.81 among the items that meet the contract (0.56 among the rest) | lowest: shag, 0.33 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 88% of the pairs | lowest: 4 requirements, 87% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 84% | 79% |
| option 1 is chosen | 54% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **material** (range 10.6 log-odds). Matters least: **technique** (4.9).
- Most wanted: wool, multicolor, modern. Least wanted: animal print, polyester, orange.
- Fit, R²: linear BT (one weight per feature level) 0.835; full BT (one free score per item) 0.896.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +0.72 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 10 | -5.7 | +23.0 | 100% |
| 2 | 3 | -13.3 | +25.9 | 100% |
| 3 | 2 | -13.8 | +24.1 | 100% |
| **all** | 15 | -7.4 | +24.2 | 100% |

No number for 37 more requirements: 8 ask for the favourite level itself (nothing to override), 29 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *floral*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| material | 6 | 10.6 | 0.82 | 0.75 |
| color | 13 | 7.9 | 0.35 | 0.35 |
| style | 8 | 7.1 | 0.95 | 0.31 |
| technique | 8 | 4.9 | 0.79 | 0.84 |
| **consistency = the mean** | | | **0.73** | **0.56** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **style** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| glam | +2.69 | +2.90 | +0.57 | +0.77 |
| modern | +1.93 | +1.50 | +3.89 | +0.17 |
| farmhouse | +0.90 | +2.12 | -0.41 | +0.70 |
| boho | +0.84 | +3.27 | +1.66 | +2.63 |
| coastal | +0.24 | +0.14 | +1.85 | +0.81 |
| traditional | -1.43 | -1.28 | -3.22 | +1.88 |
| industrial | -5.17 | -8.65 | -0.85 | -4.59 |
| lodge | +nan | +nan | -3.50 | -2.37 |
| **correlation** | | **0.95** | | **0.31** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.81 | 0.56 |
| median | 0.88 | 0.56 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 89% | 45% | 97% |
| 3 | 88% | 44% | 96% |
| 4 | 87% | 43% | 96% |
| 5 | 89% | 28% | 97% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (26 runs, 41730 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.19 / 64% | 0.12 / 68% | -0.10 / 69% |
| 200 | 0.02 / 51% | 0.34 / 69% | 0.11 / 71% | -0.18 / 73% |
| 500 | -1932017866050397274112.00 / 53% | -219269187955046242844672.00 / 77% | -52.79 / 59% | -660.25 / 62% |
| 1000 | 0.09 / 56% | -3.10 / 76% | 0.43 / 78% | 0.16 / 80% |
| 2000 | -15264668508754488066048.00 / 61% | 0.88 / 89% | 0.71 / 83% | 0.61 / 84% |
| 5000 | -8534045633104536666112.00 / 70% | 0.93 / 93% | 0.77 / 85% | 0.72 / 87% |
| 10000 | -2232055312198217216.00 / 82% | 0.94 / 94% | 0.79 / 86% | 0.75 / 87% |
| 41730 | 0.95 / 94% | 0.94 / 95% | 0.79 / 87% | 0.79 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.89 | 0.99 | 0.91 | 4.7% | 4.8% / 7.3% | 0.0% |
| animal print | 1 | 0.79 | 0.99 | 0.94 | 5.4% | 4.3% / 5.6% | 1.1% |
| pink | 1 | 0.79 | 1.00 | 0.98 | 5.0% | 4.8% / 6.6% | 0.0% |
| industrial | 1 | 0.93 | 1.00 | 1.23 | 3.5% | 2.3% / 4.1% | 0.0% |
| polyester | 1 | 0.93 | 1.00 | 1.54 | 5.0% | 3.5% / 4.8% | 0.0% |
| traditional | 1 | 0.95 | 1.00 | 1.71 | 3.9% | 4.6% / 5.6% | 0.0% |
| machine-woven | 1 | 0.92 | 0.99 | 2.57 | 4.0% | 5.3% / 6.6% | 0.5% |
| shag | 1 | 0.90 | 0.98 | 1.45 | 3.6% | 2.3% / 3.8% | 1.1% |
| floral | 1 | 0.90 | 1.00 | 1.29 | 4.1% | 5.6% / 6.8% | 0.0% |
| yellow | 1 | 0.77 | 0.99 | 0.93 | 4.6% | 5.1% / 6.6% | 0.5% |
| wool | 1 | 0.72 | 1.00 | 1.34 | 5.9% | 5.6% / 9.4% | 0.5% |
| modern | 1 | 0.95 | 1.00 | 1.63 | 3.8% | 3.0% / 4.8% | 0.5% |
| geometric | 1 | 0.95 | 1.00 | 1.61 | 3.4% | 3.0% / 4.8% | 0.5% |
| gray | 1 | 0.86 | 1.00 | 1.19 | 4.3% | 5.6% / 8.1% | 0.0% |
| traditional + polyester | 2 | 0.93 | 1.00 | 1.02 | 2.3% | 1.5% / 3.3% | 0.0% |
| pink + polyester | 2 | 0.87 | 1.00 | 0.97 | 3.7% | 4.1% / 6.6% | 0.5% |
| animal print + traditional | 2 | 0.94 | 1.00 | 1.34 | 3.5% | 4.3% / 5.6% | 0.0% |
| wool + modern | 2 | 0.90 | 1.00 | 0.87 | 4.0% | 4.3% / 4.8% | 0.0% |
| traditional + polyester + machine-woven | 3 | 0.93 | 1.00 | 0.97 | 3.8% | 3.3% / 4.3% | 0.0% |
| pink + polyester + shag | 3 | 0.86 | 1.00 | 0.86 | 4.2% | 4.1% / 6.6% | 0.0% |
| wool + modern + geometric | 3 | 0.88 | 1.00 | 0.97 | 4.0% | 4.8% / 5.6% | 0.5% |
| traditional + polyester + machine-woven + floral | 4 | 0.90 | 1.00 | 0.88 | 4.0% | 3.8% / 5.6% | 0.0% |
| pink + polyester + shag + floral | 4 | 0.83 | 1.00 | 0.82 | 3.5% | 3.3% / 4.6% | 0.0% |
| wool + modern + geometric + gray | 4 | 0.84 | 1.00 | 0.80 | 4.1% | 4.6% / 4.6% | 0.0% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.88 | 1.00 | 0.84 | 2.9% | 2.8% / 3.3% | 0.0% |
| pink + polyester + shag + floral + traditional | 5 | 0.86 | 1.00 | 0.88 | 3.4% | 3.3% / 4.8% | 0.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs qwen-72`.
