# office_chairs × qwen-72

157 items, 6 features (chair_type, frame, upholstery, frame_color, seat_color, armrests), 15 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 15 | done 15 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 15 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 89% of the pairs | push to option 2: 1.1 log-odds, against a typical preference of 9.3 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 95% of the pairs | one free score per item does no better: 96% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +24.4 log-odds (-6.5 with no contract); lowest: conference, +16.1 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.76 among the items that meet the contract (0.52 among the rest) | 0.90 or more in 3 of 9 contracts; lowest: plastic, 0.32 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 88% of the pairs | lowest: 2 requirements, 88% (best possible there: 93%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 89% | 74% |
| option 1 is chosen | 49% | 57% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 19.2 log-odds). Matters least: **frame_color** (1.7).
- Most wanted: adjustable, flip-up, leather. Least wanted: none, pink, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.855; full BT (one free score per item) 0.877.
- The winner of a pair is predicted in 95% of the pairs by the linear BT, 96% by the full BT.
- pos. bias: γ = -1.06 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 9 | -4.2 | +24.5 | 100% |
| 2 | 3 | -16.8 | +24.8 | 100% |
| 3 | 4 | -9.2 | +22.8 | 100% |
| **all** | 16 | -6.5 | +24.4 | 100% |

No number for 5 more requirements: 4 ask for the favourite level itself (nothing to override), 1 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *none*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| frame | 3 | 6.9 | 1.00 | 0.98 |
| seat_color | 6 | 6.6 | 0.98 | 0.98 |
| upholstery | 5 | 5.6 | 0.43 | 0.29 |
| chair_type | 4 | 2.5 | 1.00 | -0.38 |
| frame_color | 6 | 1.7 | 1.00 | 0.66 |
| **consistency = the mean** | | | **0.88** | **0.50** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **chair_type** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| executive | +1.70 | +0.47 | +1.51 | -1.04 |
| task | -1.70 | -0.47 | +0.64 | +0.84 |
| conference | +nan | +nan | -0.91 | +0.30 |
| drafting | +nan | +nan | -1.23 | -0.10 |
| **correlation** | | **1.00** | | **-0.38** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.76 | 0.52 |
| median | 0.88 | 0.50 |
| contracts at 0.90 or more | 3 of 9 | 0 of 9 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 88% | 29% | 93% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (15 runs, 23775 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 53% | 0.34 / 69% | 0.17 / 70% | 0.12 / 71% |
| 200 | 0.06 / 55% | 0.35 / 75% | -3.39 / 69% | -0.45 / 73% |
| 500 | 0.18 / 61% | 0.73 / 85% | 0.75 / 84% | -6.44 / 82% |
| 1000 | -17995645720457772007424.00 / 67% | 0.92 / 91% | 0.87 / 88% | 0.84 / 89% |
| 2000 | -17942033388350459609088.00 / 76% | 0.94 / 92% | 0.89 / 90% | 0.88 / 90% |
| 5000 | 0.92 / 90% | 0.94 / 94% | 0.90 / 91% | 0.89 / 92% |
| 10000 | 0.95 / 93% | 0.95 / 94% | 0.90 / 92% | 0.90 / 92% |
| 23775 | 0.96 / 94% | 0.95 / 94% | 0.90 / 92% | 0.90 / 92% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-72`.
