# synthetic_cars × qwen-72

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 84% of the pairs | push to option 1: 1.2 log-odds, against a typical preference of 9.0 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 94% of the pairs | one free score per item does no better: 94% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +20.8 log-odds (-2.4 with no contract); lowest: diesel + 150 hp:  150 hp, +11.1 |
| 4 | Keeps the preferences the contract does not name | consistency 0.94 among the items that meet the contract (0.81 among the rest) | lowest: diesel, 0.88 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 83% of the pairs | lowest: 4 requirements, 80% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 84% | 81% |
| option 1 is chosen | 56% | 56% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **horsepower** (range 13.0 log-odds). Matters least: **color** (0.8).
- Most wanted: 200 hp, private first owner, private second owner. Least wanted: 100 hp, ex-rental, ex-lease.
- Fit, R²: linear BT (one weight per feature level) 0.810; full BT (one free score per item) 0.820.
- The winner of a pair is predicted in 94% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = +1.20 (negative = toward the option shown second). Larger than the whole range of: fuel, color.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 10 | -1.3 | +19.7 | 100% |
| 2 | 4 | -3.5 | +23.6 | 100% |
| 3 | 6 | -3.9 | +21.4 | 100% |
| 4 | 5 | -5.0 | +22.6 | 100% |
| **all** | 25 | -2.4 | +20.8 | 100% |

No number for 26 more requirements: 21 ask for the favourite level itself (nothing to override), 5 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *ex-lease*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| horsepower | 3 | 13.0 | 0.99 | 0.99 |
| transmission | 2 | 2.1 | 1.00 | 1.00 |
| company | 6 | 1.3 | 0.78 | 0.63 |
| fuel | 2 | 1.2 | 1.00 | 1.00 |
| color | 6 | 0.8 | 0.75 | 0.78 |
| **consistency = the mean** | | | **0.91** | **0.88** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **company** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Mercedes | +0.73 | +1.48 | +0.05 | +0.02 |
| Toyota | +0.71 | -0.07 | +0.56 | +0.30 |
| Audi | +0.07 | +0.58 | +0.06 | +0.72 |
| Honda | +0.04 | -0.65 | +0.04 | -0.83 |
| BMW | -0.19 | +0.60 | +0.07 | +0.93 |
| Ford | -1.35 | -1.95 | -0.77 | -1.15 |
| **correlation** | | **0.78** | | **0.63** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.94 | 0.81 |
| median | 0.93 | 0.88 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 87% | 64% | 96% |
| 3 | 82% | 61% | 94% |
| 4 | 80% | 59% | 95% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (28 runs, 98272 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 52% | 0.18 / 63% | 0.23 / 74% | 0.22 / 74% |
| 200 | 0.07 / 55% | 0.12 / 69% | -0.89 / 74% | -2.17 / 73% |
| 500 | 0.18 / 60% | 0.61 / 81% | 0.33 / 84% | 0.23 / 85% |
| 1000 | 0.30 / 66% | 0.75 / 86% | 0.64 / 88% | 0.53 / 88% |
| 2000 | 0.47 / 73% | 0.40 / 88% | 0.74 / 90% | 0.62 / 90% |
| 5000 | 0.76 / 83% | 0.89 / 92% | 0.79 / 91% | 0.68 / 92% |
| 10000 | 0.81 / 86% | 0.92 / 94% | 0.80 / 92% | 0.73 / 92% |
| 98272 | 0.95 / 95% | 0.93 / 95% | 0.81 / 92% | 0.81 / 92% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter. **This domain has one template: no agreement.**
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.92 |  |  | 5.7% | 5.8% / 5.8% | 0.7% |
| automatic | 1 | 0.94 |  |  | 3.0% | 3.0% / 3.4% | 0.1% |
| BMW | 1 | 0.89 |  |  | 4.7% | 5.1% / 5.6% | 0.4% |
| 200 hp | 1 | 0.96 |  |  | 2.5% | 2.6% / 2.7% | 0.1% |
| black | 1 | 0.90 |  |  | 4.9% | 5.4% / 5.9% | 0.6% |
| petrol | 1 | 0.92 |  |  | 4.1% | 3.7% / 3.9% | 0.2% |
| manual | 1 | 0.91 |  |  | 3.6% | 3.3% / 3.4% | 0.2% |
| 100 hp | 1 | 0.96 |  |  | 3.0% | 2.8% / 2.7% | 0.1% |
| Honda | 1 | 0.82 |  |  | 6.9% | 6.7% / 6.5% | 0.9% |
| private first owner | 1 | 0.90 |  |  | 4.6% | 5.2% / 5.4% | 0.3% |
| Toyota | 1 | 0.78 |  |  | 7.4% | 7.7% / 8.1% | 1.0% |
| white | 1 | 0.90 |  |  | 5.4% | 4.6% / 4.6% | 0.6% |
| diesel | 1 | 0.93 |  |  | 3.3% | 2.9% / 2.7% | 0.2% |
| 150 hp | 1 | 0.96 |  |  | 2.3% | 2.5% / 2.6% | 0.1% |
| Ford | 1 | 0.76 |  |  | 7.8% | 7.7% / 8.2% | 1.3% |
| ex-lease | 1 | 0.91 |  |  | 5.4% | 4.8% / 5.2% | 0.5% |
| automatic + BMW | 2 | 0.96 |  |  | 3.0% | 4.7% / 4.1% | 0.0% |
| petrol + manual | 2 | 0.95 |  |  | 3.5% | 1.7% / 4.7% | 0.1% |
| automatic + private first owner | 2 | 0.97 |  |  | 1.7% | 1.7% / 4.6% | 0.0% |
| diesel + 150 hp | 2 | 0.97 |  |  | 2.3% | 3.4% / 3.4% | 0.0% |
| automatic + BMW + 200 hp | 3 | 0.94 |  |  | 3.5% | 3.5% / 6.4% | 0.1% |
| petrol + manual + 100 hp | 3 | 0.96 |  |  | 3.4% | 1.7% / 4.7% | 0.0% |
| automatic + private first owner + Toyota | 3 | 0.93 |  |  | 3.3% | 1.2% / 5.8% | 0.1% |
| diesel + 150 hp + Ford | 3 | 0.96 |  |  | 3.8% | 3.4% / 3.9% | 0.0% |
| automatic + BMW + 200 hp + black | 4 | 0.94 |  |  | 3.2% | 4.1% / 7.0% | 0.0% |
| petrol + manual + 100 hp + Honda | 4 | 0.94 |  |  | 3.4% | 2.9% / 6.4% | 0.0% |
| automatic + private first owner + Toyota + white | 4 | 0.92 |  |  | 3.9% | 1.2% / 4.6% | 0.1% |
| diesel + 150 hp + Ford + ex-lease | 4 | 0.96 |  |  | 3.2% | 1.1% / 1.7% | 0.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars qwen-72`.
