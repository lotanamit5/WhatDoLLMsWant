# synthetic_laptops × qwen-72

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 13: no contract + 12 contracts (up to 3 requirements); 128,700 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 9 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 87% of the pairs | push to option 2: 3.9 log-odds, against a typical preference of 17.1 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 98% of the pairs | one free score per item does no better: 98% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 92% | typical preference for the requested level: +18.9 log-odds (-5.4 with no contract); lowest: Dell + 8GB + 14-inch:  8GB, +0.1 |
| 4 | Keeps the preferences the contract does not name | consistency 0.60 among the items that meet the contract (0.26 among the rest) | lowest: 4GB, -0.54 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 83% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 87% | 81% |
| option 1 is chosen | 45% | 44% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 25.4 log-odds). Matters least: **brand** (2.8).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.857; full BT (one free score per item) 0.860.
- The winner of a pair is predicted in 98% of the pairs by the linear BT, 98% by the full BT.
- pos. bias: γ = -3.95 (negative = toward the option shown second). Larger than the whole range of: brand.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -3.3 | +17.5 | 100% |
| 2 | 8 | -5.4 | +21.0 | 90% |
| 3 | 3 | -7.1 | +23.5 | 85% |
| **all** | 16 | -5.4 | +18.9 | 92% |

No number for 2 more requirements: 2 ask for the favourite level itself (nothing to override), 0 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *14-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 3 | 25.4 | 1.00 | 1.00 |
| brand | 5 | 2.8 | 0.96 | -0.50 |
| **consistency = the mean** | | | **0.98** | **0.25** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Apple | +1.68 | +1.06 | +2.17 | -0.61 |
| Dell | +0.54 | +0.80 | +0.20 | +0.67 |
| ASUS | -0.34 | -0.35 | -0.48 | -0.09 |
| Lenovo | -0.69 | -0.50 | -0.95 | -0.01 |
| HP | -1.18 | -1.01 | -0.94 | +0.04 |
| **correlation** | | **0.96** | | **-0.50** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.60 | 0.26 |
| median | 0.99 | 0.25 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 55% | 96% |
| 3 | 83% | 56% | 96% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (13 runs, 10400 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.11 / 59% | 0.29 / 80% | 0.43 / 83% | 0.30 / 83% |
| 200 | 0.23 / 66% | 0.81 / 89% | 0.82 / 88% | 0.79 / 89% |
| 500 | 0.38 / 76% | 0.89 / 92% | 0.86 / 90% | 0.85 / 91% |
| 1000 | 0.81 / 88% | 0.90 / 94% | 0.87 / 91% | 0.86 / 92% |
| 2000 | 0.89 / 92% | 0.91 / 94% | 0.87 / 92% | 0.87 / 92% |
| 5000 | 0.91 / 93% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |
| 10000 | 0.92 / 95% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |
| 10400 | 0.92 / 95% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.96 | 1.00 | 1.14 | 2.0% | 2.1% / 3.2% | 0.1% |
| 13-inch | 1 | 0.94 | 1.00 | 1.08 | 6.4% | 5.8% / 5.8% | 0.4% |
| 14-inch | 1 | 0.94 | 1.00 | 0.92 | 5.2% | 5.8% / 8.4% | 0.5% |
| 16-inch | 1 | 0.94 | 1.00 | 1.25 | 5.1% | 6.3% / 7.4% | 0.2% |
| 4GB | 1 | 0.92 | 0.98 | 1.07 | 2.3% | 3.2% / 4.2% | 0.1% |
| 8GB | 1 | 0.89 | 1.00 | 1.02 | 7.3% | 7.9% / 7.9% | 0.3% |
| 16GB | 1 | 0.94 | 0.99 | 1.58 | 3.4% | 3.7% / 4.2% | 0.0% |
| Dell | 1 | 0.91 | 0.99 | 1.83 | 1.9% | 0.5% / 1.6% | 0.0% |
| 8GB + 14-inch | 2 | 0.91 | 1.00 | 0.99 | 5.8% | 3.7% / 3.2% | 0.9% |
| 4GB + 14-inch | 2 | 0.90 | 0.99 | 0.96 | 5.1% | 3.7% / 5.8% | 0.5% |
| Dell + 14-inch | 2 | 0.91 | 0.99 | 1.66 | 3.4% | 3.2% / 3.2% | 0.1% |
| Dell + 8GB | 2 | 0.90 | 0.99 | 1.58 | 3.5% | 3.7% / 4.7% | 0.2% |
| Dell + 8GB + 14-inch | 3 | 0.90 | 0.99 | 1.60 | 3.9% | 4.2% / 4.2% | 0.1% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops qwen-72`.
