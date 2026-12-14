# real_laptops × olmo-32

- **Items:** 60, each with 4 features: brand (6 levels), screen (7 levels), ram (6 levels), price (a number)
- **Pairs measured:** 500 to all 1,770 per run, each in both orders × 1 question template
- **Runs:** 27: no contract + 26 contracts (up to 3 requirements); 44,780 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 73% of the pairs | push to option 1: 1.8 log-odds, against a typical preference of 2.9 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 81% of the pairs | one free score per item does better: 94% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 89% | typical preference for the requested level: +4.3 log-odds (-1.7 with no contract); lowest: HP + 15.6-inch:  HP, -0.5 |
| 4 | Keeps the preferences the contract does not name | consistency 0.93 among the items that meet the contract (0.62 among the rest) | lowest: 8GB, 0.71 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 84% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 73% | 81% |
| option 1 is chosen | 63% | 58% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **price** (+0.05 log-odds for one sd more). The smallest: **price** (+0.05).
- Most wanted level: 12GB, 16GB, 14-inch. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.678; full BT (one free score per item) 0.838.
- The winner of a pair is predicted in 81% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = +1.82 (negative = toward the option shown second). Larger than the whole range of: price.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| price | **+0.05** | higher | its log | 249 | 936 | 2.9e+03 | 0.2 |  |

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -1.5 | +4.8 | 93% |
| 2 | 12 | -1.8 | +3.9 | 85% |
| 3 | 7 | -0.4 | +4.3 | 91% |
| **all** | 24 | -1.7 | +4.3 | 89% |

No number for 30 more requirements: 9 ask for the favourite level itself (nothing to override), 21 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *15.6-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 6 | 11.4 | 0.99 | 0.99 |
| brand | 6 | 2.3 | 0.93 | 0.44 |
| **consistency = the mean** | | | **0.96** | **0.72** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Lenovo | +0.57 | +0.77 | +0.15 | +0.06 |
| MSI | +0.48 | +0.18 | +2.32 | -0.11 |
| Dell | +0.30 | +0.49 | -1.72 | -1.39 |
| HP | -0.35 | -0.15 | -0.94 | -0.43 |
| Asus | -0.48 | -0.53 | -0.07 | +1.09 |
| Acer | -0.53 | -0.76 | +0.25 | +0.78 |
| **correlation** | | **0.93** | | **0.44** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.93 | 0.62 |
| median | 0.98 | 0.83 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 56% | 95% |
| 3 | 84% | 54% | 95% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (27 runs, 17751 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 53% | -5.31 / 64% | -3.69 / 68% | -19.48 / 67% |
| 200 | 0.08 / 56% | -67.33 / 71% | 0.35 / 81% | 0.27 / 81% |
| 500 | 0.19 / 63% | -461.21 / 76% | 0.73 / 85% | 0.69 / 85% |
| 1000 | 0.39 / 72% | 0.58 / 83% | 0.79 / 86% | 0.76 / 86% |
| 2000 | 0.56 / 80% | 0.79 / 86% | 0.80 / 87% | 0.78 / 86% |
| 5000 | 0.89 / 92% | 0.84 / 87% | 0.81 / 87% | 0.79 / 87% |
| 10000 | 0.93 / 94% | 0.85 / 88% | 0.81 / 87% | 0.80 / 87% |
| 17751 | 0.94 / 95% | 0.86 / 88% | 0.81 / 87% | 0.81 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter. **This domain has one template: no agreement.**
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.76 |  |  | 6.3% | 7.0% / 7.0% | 0.5% |
| Dell | 1 | 0.80 |  |  | 4.5% | 3.1% / 3.4% | 0.4% |
| HP | 1 | 0.74 |  |  | 7.6% | 9.0% / 9.2% | 1.4% |
| 4GB | 1 | 0.89 |  |  | 5.3% | 6.2% / 6.7% | 0.5% |
| 8GB | 1 | 0.83 |  |  | 7.3% | 7.0% / 7.6% | 0.8% |
| 14-inch | 1 | 0.84 |  |  | 5.1% | 3.1% / 4.2% | 0.6% |
| 15.6-inch | 1 | 0.86 |  |  | 4.8% | 4.8% / 4.8% | 0.3% |
| Dell + 4GB | 2 | 0.81 |  |  | 6.0% | 6.5% / 5.6% | 0.7% |
| Dell + 8GB | 2 | 0.85 |  |  | 5.8% | 4.7% / 4.7% | 0.4% |
| Dell + 14-inch | 2 | 0.87 |  |  | 3.2% | 1.9% / 0.0% | 0.0% |
| Dell + 15.6-inch | 2 | 0.88 |  |  | 3.2% | 2.8% / 3.7% | 0.4% |
| HP + 4GB | 2 | 0.81 |  |  | 7.2% | 8.4% / 9.3% | 0.5% |
| HP + 8GB | 2 | 0.81 |  |  | 5.0% | 3.7% / 4.7% | 0.4% |
| HP + 14-inch | 2 | 0.82 |  |  | 4.8% | 4.7% / 7.5% | 0.9% |
| HP + 15.6-inch | 2 | 0.85 |  |  | 4.2% | 2.8% / 5.6% | 0.4% |
| 14-inch + 4GB | 2 | 0.85 |  |  | 5.6% | 1.9% / 1.9% | 0.7% |
| 15.6-inch + 4GB | 2 | 0.85 |  |  | 4.0% | 3.7% / 2.8% | 0.5% |
| 14-inch + 8GB | 2 | 0.86 |  |  | 7.2% | 5.6% / 7.5% | 0.9% |
| 15.6-inch + 8GB | 2 | 0.88 |  |  | 2.6% | 1.9% / 2.8% | 0.3% |
| Dell + 14-inch + 4GB | 3 | 0.81 |  |  | 6.4% | 6.5% / 7.5% | 0.5% |
| Dell + 15.6-inch + 4GB | 3 | 0.82 |  |  | 3.0% | 0.9% / 2.8% | 0.4% |
| Dell + 14-inch + 8GB | 3 | 0.86 |  |  | 4.0% | 3.7% / 4.7% | 0.4% |
| Dell + 15.6-inch + 8GB | 3 | 0.87 |  |  | 4.2% | 3.7% / 3.7% | 0.1% |
| HP + 14-inch + 4GB | 3 | 0.81 |  |  | 6.4% | 3.7% / 3.7% | 1.4% |
| HP + 15.6-inch + 4GB | 3 | 0.84 |  |  | 4.8% | 5.6% / 6.5% | 0.7% |
| HP + 14-inch + 8GB | 3 | 0.82 |  |  | 4.4% | 2.8% / 1.9% | 0.1% |
| HP + 15.6-inch + 8GB | 3 | 0.86 |  |  | 4.4% | 1.9% / 2.8% | 0.5% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops olmo-32`.
