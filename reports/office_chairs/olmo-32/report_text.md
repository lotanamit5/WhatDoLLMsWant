# office_chairs × olmo-32

157 items, 6 features (chair_type, frame, upholstery, frame_color, seat_color, armrests), 15 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 15 | done 15 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 15 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 75% of the pairs | push to option 1: 0.3 log-odds, against a typical preference of 1.3 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 99% | typical preference for the requested level: +10.3 log-odds (-1.8 with no contract); lowest: conference, +3.0 |
| 4 | Keeps the preferences the contract does not name | ❌ no | consistency 0.65 among the items that meet the contract (0.42 among the rest) | 0.90 or more in 3 of 9 contracts; lowest: gold, 0.25 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 86% of the pairs | lowest: 2 requirements, 86% (best possible there: 92%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 75% | 54% |
| option 1 is chosen | 55% | 33% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 3.7 log-odds). Matters least: **upholstery** (0.4).
- Most wanted: adjustable, task, black. Least wanted: none, pink, fixed.
- Fit, R²: linear BT (one weight per feature level) 0.769; full BT (one free score per item) 0.789.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = +0.30 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 7 | -1.9 | +10.9 | 99% |
| 2 | 4 | -1.6 | +10.3 | 100% |
| 3 | 3 | +0.2 | +9.3 | 100% |
| **all** | 14 | -1.8 | +10.3 | 99% |

No number for 7 more requirements: 5 ask for the favourite level itself (nothing to override), 2 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *plastic*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| armrests | 4 | 3.7 | 0.99 | -0.33 |
| seat_color | 6 | 2.0 | 0.99 | 0.87 |
| chair_type | 4 | 1.1 | 0.74 | 0.42 |
| frame_color | 6 | 0.7 | 0.02 | 0.40 |
| upholstery | 5 | 0.4 | -0.50 | 0.20 |
| **consistency = the mean** | | | **0.45** | **0.31** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **armrests** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| adjustable | +2.39 | +1.77 | +1.81 | +0.03 |
| flip-up | +0.94 | +0.68 | +0.47 | -0.05 |
| fixed | -0.98 | -0.97 | -0.48 | -0.34 |
| none | -2.36 | -1.48 | -1.80 | +0.35 |
| **correlation** | | **0.99** | | **-0.33** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.65 | 0.42 |
| median | 0.57 | 0.31 |
| contracts at 0.90 or more | 3 of 9 | 1 of 9 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 44% | 92% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (15 runs, 23775 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 52% | 0.31 / 67% | 0.10 / 66% | 0.20 / 69% |
| 200 | 0.07 / 55% | 0.32 / 73% | -1.53 / 68% | 0.14 / 73% |
| 500 | -10229845247757463322624.00 / 60% | 0.74 / 83% | 0.72 / 82% | 0.59 / 82% |
| 1000 | -41242701051894190571520.00 / 67% | 0.92 / 89% | 0.86 / 86% | 0.88 / 87% |
| 2000 | 0.56 / 75% | 0.94 / 91% | 0.89 / 88% | 0.90 / 89% |
| 5000 | 0.93 / 89% | 0.95 / 92% | 0.89 / 89% | 0.91 / 90% |
| 10000 | 0.96 / 92% | 0.95 / 93% | 0.90 / 90% | 0.91 / 91% |
| 23775 | 0.97 / 93% | 0.95 / 93% | 0.90 / 90% | 0.90 / 90% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs olmo-32`.
