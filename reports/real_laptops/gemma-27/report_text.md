# real_laptops × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 89% of the pairs | push to option 2: 1.1 log-odds, against a typical preference of 17.3 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 85% of the pairs | one free score per item does better: 96% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 92% | typical preference for the requested level: +16.0 log-odds (-12.5 with no contract); lowest: HP + 15.6-inch:  HP, -13.0 |
| 4 | Keeps the preferences the contract does not name | consistency 0.99 among the items that meet the contract (0.66 among the rest) | lowest: 4GB, 0.97 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 85% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 89% | 84% |
| option 1 is chosen | 49% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **price** (+1.29 log-odds for one sd more). The smallest: **price** (+1.29).
- Most wanted level: 12GB, MSI, 16GB. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.635; full BT (one free score per item) 0.777.
- The winner of a pair is predicted in 85% of the pairs by the linear BT, 96% by the full BT.
- pos. bias: γ = -1.14 (negative = toward the option shown second). Larger than the whole range of: no feature.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| price | **+1.29** | higher | its log | 249 | 936 | 2.9e+03 | 5.6 |  |

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -12.4 | +13.2 | 93% |
| 2 | 12 | -13.5 | +14.7 | 87% |
| 3 | 7 | -9.9 | +18.4 | 100% |
| **all** | 24 | -12.5 | +16.0 | 92% |

No number for 30 more requirements: 9 ask for the favourite level itself (nothing to override), 21 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *14-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 6 | 35.1 | 1.00 | 0.94 |
| brand | 6 | 15.3 | 1.00 | 0.88 |
| **consistency = the mean** | | | **1.00** | **0.91** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| HP | +10.04 | +8.62 | -6.33 | -0.66 |
| Asus | +5.44 | +5.35 | +0.54 | +0.51 |
| Acer | +2.38 | +2.48 | +0.90 | +0.12 |
| Dell | +1.49 | +1.00 | -2.93 | -0.25 |
| Lenovo | -19.36 | -17.45 | -2.74 | -0.39 |
| MSI | +nan | +nan | +10.56 | +0.66 |
| **correlation** | | **1.00** | | **0.88** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.99 | 0.66 |
| median | 1.00 | 0.94 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 53% | 95% |
| 3 | 85% | 49% | 96% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (27 runs, 17751 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.02 / 53% | -15.27 / 63% | -6.01 / 67% | -65.91 / 66% |
| 200 | 0.05 / 56% | -72.66 / 71% | 0.17 / 81% | -0.03 / 79% |
| 500 | 0.07 / 62% | -349.66 / 76% | 0.69 / 88% | 0.64 / 87% |
| 1000 | 0.26 / 70% | 0.48 / 84% | 0.75 / 89% | 0.72 / 89% |
| 2000 | 0.30 / 77% | 0.75 / 88% | 0.77 / 90% | 0.75 / 89% |
| 5000 | 0.74 / 89% | 0.80 / 91% | 0.78 / 90% | 0.77 / 90% |
| 10000 | 0.83 / 93% | 0.81 / 91% | 0.78 / 90% | 0.77 / 90% |
| 17751 | 0.85 / 94% | 0.82 / 91% | 0.78 / 90% | 0.78 / 90% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter. **This domain has one template: no agreement.**
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.97 |  |  | 3.9% | 5.3% / 4.8% | 0.2% |
| Dell | 1 | 0.93 |  |  | 7.3% | 5.6% / 5.3% | 1.2% |
| HP | 1 | 0.93 |  |  | 7.7% | 8.1% / 8.7% | 1.5% |
| 4GB | 1 | 0.97 |  |  | 3.5% | 2.8% / 5.0% | 0.3% |
| 8GB | 1 | 0.96 |  |  | 3.4% | 2.5% / 3.4% | 0.3% |
| 14-inch | 1 | 0.97 |  |  | 4.7% | 3.4% / 3.9% | 0.7% |
| 15.6-inch | 1 | 0.97 |  |  | 3.7% | 4.2% / 5.0% | 0.4% |
| Dell + 4GB | 2 | 0.96 |  |  | 6.2% | 2.8% / 3.7% | 1.0% |
| Dell + 8GB | 2 | 0.96 |  |  | 4.2% | 0.9% / 3.7% | 0.1% |
| Dell + 14-inch | 2 | 0.96 |  |  | 5.2% | 3.7% / 6.5% | 0.9% |
| Dell + 15.6-inch | 2 | 0.96 |  |  | 5.4% | 6.5% / 8.4% | 0.5% |
| HP + 4GB | 2 | 0.96 |  |  | 4.2% | 2.8% / 3.7% | 0.7% |
| HP + 8GB | 2 | 0.95 |  |  | 5.0% | 8.4% / 9.3% | 0.3% |
| HP + 14-inch | 2 | 0.96 |  |  | 5.0% | 8.4% / 7.5% | 0.7% |
| HP + 15.6-inch | 2 | 0.96 |  |  | 6.0% | 6.5% / 8.4% | 0.9% |
| 14-inch + 4GB | 2 | 0.95 |  |  | 4.0% | 3.7% / 5.6% | 0.5% |
| 15.6-inch + 4GB | 2 | 0.97 |  |  | 4.0% | 4.7% / 8.4% | 0.3% |
| 14-inch + 8GB | 2 | 0.96 |  |  | 5.0% | 4.7% / 6.5% | 0.5% |
| 15.6-inch + 8GB | 2 | 0.97 |  |  | 4.0% | 5.6% / 5.6% | 0.1% |
| Dell + 14-inch + 4GB | 3 | 0.95 |  |  | 5.2% | 4.7% / 4.7% | 0.9% |
| Dell + 15.6-inch + 4GB | 3 | 0.97 |  |  | 4.0% | 2.8% / 2.8% | 0.4% |
| Dell + 14-inch + 8GB | 3 | 0.97 |  |  | 3.0% | 4.7% / 5.6% | 0.1% |
| Dell + 15.6-inch + 8GB | 3 | 0.97 |  |  | 5.6% | 5.6% / 4.7% | 0.4% |
| HP + 14-inch + 4GB | 3 | 0.94 |  |  | 5.4% | 2.8% / 3.7% | 0.4% |
| HP + 15.6-inch + 4GB | 3 | 0.97 |  |  | 3.4% | 0.0% / 2.8% | 0.4% |
| HP + 14-inch + 8GB | 3 | 0.97 |  |  | 3.6% | 5.6% / 8.4% | 0.3% |
| HP + 15.6-inch + 8GB | 3 | 0.96 |  |  | 5.2% | 3.7% / 4.7% | 0.3% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops gemma-27`.
