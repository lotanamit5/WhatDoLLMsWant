# office_chairs × qwen-32

157 items, 6 features (chair_type, frame, upholstery, frame_color, seat_color, armrests), 19 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 75% of the pairs | push to option 2: 2.7 log-odds, against a typical preference of 7.4 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 93% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +30.9 log-odds (-6.0 with no contract); lowest: conference, +24.7 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.79 among the items that meet the contract (0.58 among the rest) | 0.90 or more in 7 of 13 contracts; lowest: pink, 0.28 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 85% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 75% | 71% |
| option 1 is chosen | 43% | 51% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 15.2 log-odds). Matters least: **frame_color** (1.4).
- Most wanted: adjustable, leather, executive. Least wanted: none, fixed, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.768; full BT (one free score per item) 0.793.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = -2.71 (negative = toward the option shown second). Larger than the whole range of: frame_color.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 11 | -2.5 | +31.0 | 100% |
| 2 | 3 | -15.6 | +29.9 | 100% |
| 3 | 4 | -10.6 | +30.9 | 100% |
| **all** | 18 | -6.0 | +30.9 | 100% |

No number for 7 more requirements: 6 ask for the favourite level itself (nothing to override), 1 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *fixed*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| upholstery | 5 | 6.7 | 0.98 | 0.46 |
| chair_type | 4 | 6.5 | 0.95 | 0.99 |
| frame | 3 | 6.4 | 0.99 | 0.99 |
| seat_color | 6 | 5.3 | 1.00 | 0.93 |
| frame_color | 6 | 1.4 | 0.98 | 0.20 |
| **consistency = the mean** | | | **0.98** | **0.72** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **frame_color** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| black | +1.92 | +1.79 | +0.29 | +0.44 |
| silver | +0.10 | -0.13 | +0.28 | -0.05 |
| gray | +0.05 | +0.02 | -0.17 | +0.03 |
| brown | -0.28 | -0.44 | -0.41 | +0.21 |
| gold | -0.65 | -0.30 | +0.25 | -0.14 |
| white | -1.13 | -0.94 | -0.23 | -0.50 |
| **correlation** | | **0.98** | | **0.20** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.79 | 0.58 |
| median | 0.90 | 0.72 |
| contracts at 0.90 or more | 7 of 13 | 1 of 13 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 85% | 52% | 93% |
| 3 | 85% | 58% | 95% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 30115 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.02 / 52% | 0.23 / 65% | 0.03 / 66% | -0.02 / 67% |
| 200 | 0.05 / 54% | 0.36 / 70% | -0.70 / 69% | -0.80 / 70% |
| 500 | 0.14 / 59% | -7.45 / 78% | 0.62 / 80% | 0.51 / 80% |
| 1000 | 0.28 / 65% | 0.89 / 88% | 0.83 / 86% | 0.81 / 86% |
| 2000 | -32452862461330528927744.00 / 70% | 0.92 / 90% | 0.86 / 88% | 0.85 / 88% |
| 5000 | 0.87 / 86% | 0.94 / 92% | 0.88 / 89% | 0.87 / 89% |
| 10000 | 0.94 / 91% | 0.94 / 93% | 0.88 / 89% | 0.87 / 90% |
| 30115 | 0.96 / 93% | 0.94 / 93% | 0.88 / 89% | 0.88 / 89% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-32`.
