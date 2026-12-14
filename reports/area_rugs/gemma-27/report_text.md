# area_rugs × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 76% of the pairs | push to option 2: 4.1 log-odds, against a typical preference of 13.9 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 93% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +25.1 log-odds (-11.8 with no contract); lowest: traditional + polyester + machine-woven:  polyester, +22.4 |
| 4 | Keeps the preferences the contract does not name | consistency 0.67 among the items that meet the contract (0.36 among the rest) | lowest: shag, -0.06 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 80% of the pairs | lowest: 4 requirements, 77% (best possible there: 94%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 76% | 60% |
| option 1 is chosen | 40% | 69% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **style** (range 13.5 log-odds). Matters least: **technique** (8.0).
- Most wanted: wool, modern, hand-knotted. Least wanted: animal print, lodge, traditional.
- Fit, R²: linear BT (one weight per feature level) 0.727; full BT (one free score per item) 0.782.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -4.11 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 11 | -9.7 | +25.2 | 100% |
| 2 | 2 | -17.1 | +25.3 | 100% |
| 3 | 2 | -17.3 | +22.8 | 100% |
| **all** | 15 | -11.8 | +25.1 | 100% |

No number for 37 more requirements: 8 ask for the favourite level itself (nothing to override), 29 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *polyester*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| style | 8 | 13.5 | 0.74 | 0.95 |
| pattern | 9 | 9.4 | 0.83 | 0.39 |
| color | 13 | 8.2 | 0.92 | 0.81 |
| technique | 8 | 8.0 | 0.14 | -0.68 |
| **consistency = the mean** | | | **0.66** | **0.37** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **technique** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| hand-woven | +3.12 | -7.27 | +3.70 | -1.77 |
| tufted | +2.22 | +4.69 | -0.80 | +0.23 |
| hooked | +0.58 | +3.28 | -1.47 | -0.06 |
| machine-woven | -0.73 | +2.87 | -2.54 | +1.87 |
| shag | -1.07 | +2.34 | -1.87 | +1.64 |
| flatweave | -4.12 | -5.92 | -1.66 | -0.34 |
| braided | +nan | +nan | -1.36 | -0.69 |
| hand-knotted | +nan | +nan | +6.01 | -0.88 |
| **correlation** | | **0.14** | | **-0.68** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.67 | 0.36 |
| median | 0.72 | 0.37 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 83% | 46% | 94% |
| 3 | 78% | 48% | 94% |
| 4 | 77% | 46% | 94% |
| 5 | 83% | 29% | 94% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (26 runs, 41730 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.21 / 64% | 0.11 / 67% | -0.08 / 67% |
| 200 | 0.02 / 51% | 0.34 / 70% | 0.04 / 70% | -0.49 / 68% |
| 500 | -11838839463283668287488.00 / 53% | -2834226248057244702736384.00 / 76% | -173.42 / 59% | -2579.01 / 58% |
| 1000 | -164001768785888444416.00 / 56% | -7.87 / 72% | -1.47 / 76% | 0.10 / 78% |
| 2000 | -17755777993977955876864.00 / 61% | 0.78 / 85% | 0.67 / 82% | 0.61 / 83% |
| 5000 | -9529184982966378430464.00 / 68% | 0.87 / 90% | 0.74 / 85% | 0.71 / 86% |
| 10000 | 0.54 / 78% | 0.88 / 91% | 0.76 / 86% | 0.74 / 87% |
| 41730 | 0.89 / 91% | 0.89 / 93% | 0.77 / 87% | 0.77 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.94 | 0.97 | 2.38 | 4.8% | 4.8% / 6.8% | 0.5% |
| animal print | 1 | 0.80 | 0.95 | 2.40 | 6.9% | 7.6% / 10.1% | 2.1% |
| pink | 1 | 0.79 | 0.96 | 2.17 | 7.0% | 6.3% / 9.4% | 1.6% |
| industrial | 1 | 0.94 | 0.99 | 2.08 | 4.6% | 4.6% / 7.1% | 0.0% |
| polyester | 1 | 0.90 | 0.99 | 1.99 | 7.5% | 6.6% / 10.1% | 0.5% |
| traditional | 1 | 0.95 | 0.99 | 1.66 | 5.3% | 6.6% / 8.9% | 0.0% |
| machine-woven | 1 | 0.91 | 0.98 | 2.56 | 4.3% | 3.3% / 7.3% | 0.5% |
| shag | 1 | 0.88 | 0.97 | 2.51 | 6.2% | 6.6% / 10.1% | 1.6% |
| floral | 1 | 0.92 | 0.99 | 2.06 | 4.1% | 3.8% / 7.6% | 0.0% |
| yellow | 1 | 0.65 | 0.95 | 1.94 | 9.9% | 8.9% / 13.9% | 0.5% |
| wool | 1 | 0.64 | 1.00 | 1.06 | 11.4% | 9.9% / 15.7% | 0.5% |
| modern | 1 | 0.96 | 0.99 | 1.78 | 4.8% | 5.3% / 7.6% | 1.1% |
| geometric | 1 | 0.95 | 0.99 | 1.90 | 4.0% | 3.8% / 6.3% | 0.0% |
| gray | 1 | 0.84 | 0.98 | 2.14 | 5.9% | 6.3% / 8.4% | 1.1% |
| traditional + polyester | 2 | 0.87 | 0.99 | 1.70 | 6.2% | 6.8% / 8.6% | 0.0% |
| pink + polyester | 2 | 0.81 | 0.97 | 2.00 | 7.3% | 7.1% / 9.4% | 0.5% |
| animal print + traditional | 2 | 0.89 | 0.99 | 1.62 | 6.6% | 7.8% / 10.6% | 0.0% |
| wool + modern | 2 | 0.87 | 0.98 | 2.17 | 5.7% | 5.6% / 7.6% | 0.0% |
| traditional + polyester + machine-woven | 3 | 0.93 | 0.98 | 2.25 | 5.3% | 6.3% / 8.6% | 0.0% |
| pink + polyester + shag | 3 | 0.71 | 0.98 | 1.87 | 7.8% | 8.6% / 11.6% | 1.1% |
| wool + modern + geometric | 3 | 0.88 | 0.98 | 2.11 | 4.7% | 3.0% / 5.8% | 0.0% |
| traditional + polyester + machine-woven + floral | 4 | 0.93 | 0.97 | 2.94 | 5.9% | 7.8% / 10.4% | 0.0% |
| pink + polyester + shag + floral | 4 | 0.78 | 0.97 | 2.28 | 7.3% | 8.9% / 10.6% | 0.0% |
| wool + modern + geometric + gray | 4 | 0.88 | 0.97 | 2.77 | 5.2% | 3.5% / 5.3% | 0.5% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.91 | 0.95 | 3.36 | 6.0% | 6.1% / 10.1% | 0.0% |
| pink + polyester + shag + floral + traditional | 5 | 0.86 | 0.96 | 2.82 | 6.1% | 7.8% / 12.2% | 0.5% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs gemma-27`.
