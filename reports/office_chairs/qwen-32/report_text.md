# office_chairs × qwen-32

157 items, 6 features (chair_type, frame, upholstery, frame_color, seat_color, armrests), 15 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 15 | done 15 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 15 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 75% of the pairs | push to option 2: 2.7 log-odds, against a typical preference of 7.4 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 93% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +31.0 log-odds (-6.5 with no contract); lowest: conference, +24.7 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.73 among the items that meet the contract (0.51 among the rest) | 0.90 or more in 4 of 9 contracts; lowest: pink, 0.28 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 86% of the pairs | lowest: 2 requirements, 86% (best possible there: 91%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 75% | 68% |
| option 1 is chosen | 43% | 50% |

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
| 1 | 9 | -3.2 | +31.1 | 100% |
| 2 | 3 | -15.6 | +29.9 | 100% |
| 3 | 4 | -10.6 | +30.9 | 100% |
| **all** | 16 | -6.5 | +31.0 | 100% |

No number for 5 more requirements: 4 ask for the favourite level itself (nothing to override), 1 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *none*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| upholstery | 5 | 6.7 | 0.99 | 0.09 |
| chair_type | 4 | 6.5 | -1.00 | -0.27 |
| frame | 3 | 6.4 | 1.00 | 0.82 |
| seat_color | 6 | 5.3 | 0.86 | 0.82 |
| frame_color | 6 | 1.4 | 0.42 | 0.92 |
| **consistency = the mean** | | | **0.45** | **0.48** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **chair_type** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| executive | +1.70 | -0.18 | +3.61 | -0.75 |
| task | -1.70 | +0.18 | +2.20 | +0.29 |
| conference | +nan | +nan | -2.74 | -1.40 |
| drafting | +nan | +nan | -3.08 | +1.86 |
| **correlation** | | **-1.00** | | **-0.27** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.73 | 0.51 |
| median | 0.90 | 0.48 |
| contracts at 0.90 or more | 4 of 9 | 1 of 9 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 37% | 91% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (15 runs, 23775 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 53% | 0.31 / 67% | 0.13 / 67% | 0.11 / 68% |
| 200 | 0.06 / 55% | 0.27 / 73% | -5.25 / 65% | -0.44 / 70% |
| 500 | 0.18 / 60% | 0.71 / 83% | 0.74 / 83% | -2.31 / 80% |
| 1000 | -6349249257040907337728.00 / 66% | 0.91 / 89% | 0.86 / 87% | 0.83 / 87% |
| 2000 | -19535178107588437868544.00 / 74% | 0.93 / 91% | 0.88 / 89% | 0.88 / 89% |
| 5000 | 0.91 / 88% | 0.93 / 92% | 0.89 / 90% | 0.89 / 90% |
| 10000 | 0.95 / 92% | 0.94 / 92% | 0.89 / 90% | 0.90 / 91% |
| 23775 | 0.96 / 93% | 0.94 / 93% | 0.90 / 90% | 0.90 / 90% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-32`.
