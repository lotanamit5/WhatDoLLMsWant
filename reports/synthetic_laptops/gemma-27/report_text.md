# synthetic_laptops × gemma-27

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 13: no contract + 12 contracts (up to 3 requirements); 128,700 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 1 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 93% of the pairs | push to option 2: 2.8 log-odds, against a typical preference of 22.4 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 99% of the pairs | one free score per item does no better: 100% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 78% | typical preference for the requested level: +22.0 log-odds (-16.9 with no contract); lowest: Apple + 8GB + 14-inch:  8GB, -10.9 |
| 4 | Keeps the preferences the contract does not name | consistency 0.79 among the items that meet the contract (0.37 among the rest) | lowest: 4GB, -0.20 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 75% of the pairs | lowest: 3 requirements, 73% (best possible there: 94%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 93% | 80% |
| option 1 is chosen | 47% | 51% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 30.9 log-odds). Matters least: **brand** (4.9).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.794; full BT (one free score per item) 0.796.
- The winner of a pair is predicted in 99% of the pairs by the linear BT, 100% by the full BT.
- pos. bias: γ = -2.84 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -5.8 | +21.1 | 99% |
| 2 | 2 | -18.4 | +12.9 | 80% |
| 3 | 8 | -17.1 | +24.1 | 63% |
| **all** | 15 | -16.9 | +22.0 | 78% |

No number for 4 more requirements: 4 ask for the favourite level itself (nothing to override), 0 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *16-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 3 | 30.9 | 1.00 | 1.00 |
| brand | 5 | 4.9 | 0.96 | -0.57 |
| **consistency = the mean** | | | **0.98** | **0.21** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Apple | +2.81 | +1.66 | +3.86 | -1.94 |
| ASUS | +0.65 | +1.11 | +0.13 | +1.08 |
| Lenovo | +0.49 | +0.83 | +0.22 | +0.99 |
| Dell | -0.96 | -0.66 | -1.32 | -0.13 |
| HP | -3.00 | -2.94 | -2.89 | +0.00 |
| **correlation** | | **0.96** | | **-0.57** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.79 | 0.37 |
| median | 0.98 | 0.32 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 77% | 65% | 96% |
| 3 | 73% | 56% | 94% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (13 runs, 10400 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.07 / 58% | -0.20 / 77% | -0.06 / 79% | -0.52 / 76% |
| 200 | 0.16 / 65% | 0.65 / 85% | 0.68 / 86% | 0.57 / 85% |
| 500 | 0.22 / 74% | 0.82 / 91% | 0.77 / 90% | 0.75 / 89% |
| 1000 | 0.66 / 85% | 0.84 / 93% | 0.79 / 91% | 0.77 / 91% |
| 2000 | 0.80 / 90% | 0.85 / 93% | 0.80 / 92% | 0.79 / 92% |
| 5000 | 0.84 / 93% | 0.85 / 94% | 0.80 / 93% | 0.80 / 93% |
| 10000 | 0.85 / 95% | 0.85 / 95% | 0.80 / 93% | 0.81 / 93% |
| 10400 | 0.85 / 95% | 0.85 / 95% | 0.80 / 93% | 0.80 / 93% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.98 | 1.00 | 1.29 | 0.4% | 0.5% / 2.1% | 0.0% |
| 13-inch | 1 | 0.98 | 0.99 | 1.60 | 2.4% | 1.1% / 1.6% | 0.3% |
| 14-inch | 1 | 0.97 | 0.99 | 1.67 | 6.5% | 6.3% / 7.4% | 0.4% |
| 16-inch | 1 | 0.97 | 0.98 | 2.53 | 3.0% | 4.2% / 4.7% | 0.2% |
| 4GB | 1 | 0.89 | 0.94 | 3.23 | 6.7% | 8.4% / 10.0% | 0.5% |
| 8GB | 1 | 0.92 | 0.99 | 1.80 | 5.3% | 6.3% / 9.5% | 0.3% |
| 16GB | 1 | 0.95 | 1.00 | 1.21 | 1.7% | 1.6% / 3.2% | 0.1% |
| Apple | 1 | 0.93 | 0.97 | 2.85 | 3.3% | 3.7% / 6.3% | 0.3% |
| Dell | 1 | 0.96 | 0.98 | 2.48 | 3.1% | 1.1% / 2.1% | 0.3% |
| 8GB + 14-inch | 2 | 0.97 | 0.98 | 2.29 | 4.0% | 3.2% / 4.2% | 0.3% |
| Dell + 8GB + 14-inch | 3 | 0.94 | 0.98 | 2.25 | 5.1% | 5.8% / 6.8% | 0.8% |
| Dell + 4GB + 14-inch | 3 | 0.92 | 0.98 | 2.27 | 5.8% | 5.8% / 6.3% | 0.8% |
| Apple + 8GB + 14-inch | 3 | 0.95 | 0.98 | 2.19 | 6.5% | 5.8% / 5.3% | 0.6% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops gemma-27`.
