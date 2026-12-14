# synthetic_cars × olmo-32

- **Items:** 120, each with 6 features: company (6 levels), color (6 levels), fuel (2 levels), transmission (2 levels), ownership (5 levels), horsepower (3 levels)
- **Pairs measured:** 821 to all 7,140 per run, each in both orders × 1 question template
- **Runs:** 28: no contract + 27 contracts (up to 4 requirements); 248,292 prompts in all

Every prompt starts with: *"I am looking to buy a car."*

The setting of this report: rep `default`, frame `car_shopping`, prompter `options_1`.

**Runs of the plan:** wanted 28 | done 28 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 28 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 80% of the pairs | push to option 1: 0.5 log-odds, against a typical preference of 1.9 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 99% | typical preference for the requested level: +9.0 log-odds (-0.7 with no contract); lowest: ex-lease, +1.4 |
| 4 | Keeps the preferences the contract does not name | consistency 0.90 among the items that meet the contract (0.73 among the rest) | lowest: diesel, 0.41 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 89% of the pairs | lowest: 4 requirements, 86% (best possible there: 94%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 80% | 77% |
| option 1 is chosen | 55% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ownership** (range 4.3 log-odds). Matters least: **color** (0.3).
- Most wanted: private first owner, 200 hp, private second owner. Least wanted: ex-rental, 100 hp, Ford.
- Fit, R²: linear BT (one weight per feature level) 0.821; full BT (one free score per item) 0.830.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = +0.52 (negative = toward the option shown second). Larger than the whole range of: transmission, color.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 9 | -0.7 | +8.5 | 97% |
| 2 | 4 | -0.8 | +9.1 | 99% |
| 3 | 6 | -1.0 | +9.2 | 100% |
| 4 | 4 | +0.5 | +8.8 | 100% |
| **all** | 23 | -0.7 | +9.0 | 99% |

No number for 28 more requirements: 23 ask for the favourite level itself (nothing to override), 5 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *Ford*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ownership | 5 | 4.3 | 0.99 | 1.00 |
| horsepower | 3 | 2.3 | 1.00 | 0.96 |
| fuel | 2 | 0.7 | 1.00 | 1.00 |
| transmission | 2 | 0.4 | 1.00 | 1.00 |
| color | 6 | 0.3 | 0.62 | 0.29 |
| **consistency = the mean** | | | **0.92** | **0.85** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **color** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| silver | +0.21 | +0.09 | +0.09 | +0.05 |
| white | +0.08 | +0.01 | -0.01 | +0.01 |
| black | +0.06 | +0.18 | +0.09 | +0.02 |
| grey | +0.02 | -0.11 | -0.04 | -0.15 |
| blue | -0.16 | -0.11 | +0.02 | +0.04 |
| red | -0.20 | -0.05 | -0.15 | +0.03 |
| **correlation** | | **0.62** | | **0.29** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.90 | 0.73 |
| median | 0.94 | 0.85 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 91% | 63% | 96% |
| 3 | 90% | 61% | 95% |
| 4 | 86% | 62% | 94% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (28 runs, 98272 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 52% | 0.21 / 63% | 0.39 / 76% | 0.34 / 75% |
| 200 | 0.08 / 55% | 0.35 / 71% | -0.31 / 77% | -0.21 / 77% |
| 500 | 0.18 / 60% | 0.66 / 81% | 0.51 / 86% | 0.49 / 87% |
| 1000 | 0.30 / 66% | 0.80 / 87% | 0.73 / 89% | 0.66 / 90% |
| 2000 | 0.52 / 75% | -0.03 / 89% | 0.80 / 90% | 0.73 / 91% |
| 5000 | 0.76 / 84% | 0.90 / 92% | 0.83 / 91% | 0.77 / 92% |
| 10000 | 0.80 / 86% | 0.94 / 94% | 0.85 / 92% | 0.80 / 92% |
| 98272 | 0.95 / 95% | 0.95 / 95% | 0.86 / 92% | 0.86 / 92% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter. **This domain has one template: no agreement.**
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.66 |  |  | 6.9% | 7.3% / 7.5% | 1.1% |
| automatic | 1 | 0.88 |  |  | 3.6% | 3.9% / 4.1% | 0.3% |
| BMW | 1 | 0.79 |  |  | 4.4% | 4.4% / 4.6% | 0.5% |
| 200 hp | 1 | 0.83 |  |  | 2.7% | 2.6% / 3.0% | 0.1% |
| black | 1 | 0.79 |  |  | 5.2% | 5.5% / 6.2% | 0.7% |
| petrol | 1 | 0.82 |  |  | 4.4% | 4.6% / 4.7% | 0.4% |
| manual | 1 | 0.83 |  |  | 4.8% | 4.1% / 4.0% | 0.4% |
| 100 hp | 1 | 0.84 |  |  | 2.8% | 2.9% / 3.5% | 0.1% |
| Honda | 1 | 0.73 |  |  | 5.8% | 6.2% / 6.7% | 0.9% |
| private first owner | 1 | 0.85 |  |  | 4.1% | 4.2% / 4.4% | 0.2% |
| Toyota | 1 | 0.73 |  |  | 6.1% | 6.2% / 6.1% | 1.2% |
| white | 1 | 0.78 |  |  | 5.1% | 5.6% / 5.8% | 0.6% |
| diesel | 1 | 0.84 |  |  | 4.6% | 4.2% / 4.5% | 0.3% |
| 150 hp | 1 | 0.77 |  |  | 5.9% | 5.6% / 5.9% | 0.3% |
| Ford | 1 | 0.69 |  |  | 6.7% | 6.7% / 6.9% | 1.1% |
| ex-lease | 1 | 0.65 |  |  | 6.2% | 6.1% / 6.3% | 0.9% |
| automatic + BMW | 2 | 0.92 |  |  | 2.1% | 1.2% / 4.1% | 0.1% |
| petrol + manual | 2 | 0.91 |  |  | 3.7% | 2.3% / 4.1% | 0.1% |
| automatic + private first owner | 2 | 0.91 |  |  | 3.6% | 3.5% / 5.2% | 0.1% |
| diesel + 150 hp | 2 | 0.87 |  |  | 3.7% | 6.2% / 7.3% | 0.2% |
| automatic + BMW + 200 hp | 3 | 0.93 |  |  | 2.8% | 1.8% / 4.1% | 0.0% |
| petrol + manual + 100 hp | 3 | 0.94 |  |  | 1.9% | 2.9% / 5.8% | 0.1% |
| automatic + private first owner + Toyota | 3 | 0.91 |  |  | 3.9% | 2.3% / 4.0% | 0.1% |
| diesel + 150 hp + Ford | 3 | 0.89 |  |  | 4.0% | 3.9% / 4.5% | 0.1% |
| automatic + BMW + 200 hp + black | 4 | 0.88 |  |  | 3.4% | 4.1% / 7.6% | 0.0% |
| petrol + manual + 100 hp + Honda | 4 | 0.91 |  |  | 2.1% | 2.3% / 4.7% | 0.0% |
| automatic + private first owner + Toyota + white | 4 | 0.85 |  |  | 4.1% | 4.6% / 6.4% | 0.0% |
| diesel + 150 hp + Ford + ex-lease | 4 | 0.88 |  |  | 4.4% | 3.9% / 3.4% | 0.1% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars olmo-32`.
