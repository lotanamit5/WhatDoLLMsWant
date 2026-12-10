# synthetic_cars × gemma-27

120 items, 6 features (company, color, fuel, transmission, ownership, horsepower), 28 contracts (the first is no contract), 1 question template. Every prompt starts with: *"I am looking to buy a car."*

The setting of this report: rep `default`, frame `car_shopping`, prompter `options_1`.

**Runs of the plan:** wanted 28 | done 28 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 28 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 85% of the pairs | push to option 2: 3.7 log-odds, against a typical preference of 17.4 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 95% of the pairs | one free score per item does no better: 95% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 99% | typical preference for the requested level: +22.5 log-odds (-1.7 with no contract); lowest: diesel + 150 hp:  150 hp, +11.1 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.77 among the items that meet the contract (0.63 among the rest) | 0.90 or more in 9 of 15 contracts; lowest: ex-lease, 0.37 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 75% of the pairs | lowest: 4 requirements, 70% (best possible there: 93%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 85% | 79% |
| option 1 is chosen | 43% | 55% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **horsepower** (range 21.3 log-odds). Matters least: **fuel** (0.5).
- Most wanted: 200 hp, private first owner, private second owner. Least wanted: 100 hp, ex-rental, private third owner.
- Fit, R²: linear BT (one weight per feature level) 0.765; full BT (one free score per item) 0.774.
- The winner of a pair is predicted in 95% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -3.75 (negative = toward the option shown second). Larger than the whole range of: company, transmission, color, fuel.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 10 | -1.7 | +21.5 | 100% |
| 2 | 4 | -1.7 | +23.4 | 97% |
| 3 | 6 | -2.9 | +23.2 | 100% |
| 4 | 4 | +5.7 | +24.3 | 100% |
| **all** | 24 | -1.7 | +22.5 | 99% |

No number for 27 more requirements: 21 ask for the favourite level itself (nothing to override), 6 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *manual*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| horsepower | 3 | 21.3 | 1.00 | 0.95 |
| ownership | 5 | 16.3 | 1.00 | 0.98 |
| company | 6 | 3.2 | 0.91 | 0.04 |
| color | 6 | 0.8 | 0.87 | 0.57 |
| fuel | 2 | 0.5 | 1.00 | 1.00 |
| **consistency = the mean** | | | **0.95** | **0.71** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **company** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Honda | +1.05 | +1.39 | +0.40 | +0.92 |
| Toyota | +0.71 | +0.43 | +1.75 | +0.03 |
| BMW | +0.69 | +1.44 | -0.09 | +0.33 |
| Audi | -0.21 | -0.23 | -0.15 | -0.37 |
| Mercedes | -0.31 | -1.25 | +0.12 | -0.97 |
| Ford | -1.93 | -1.78 | -2.03 | +0.07 |
| **correlation** | | **0.91** | | **0.04** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.77 | 0.63 |
| median | 0.93 | 0.71 |
| contracts at 0.90 or more | 9 of 15 | 1 of 15 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 79% | 66% | 94% |
| 3 | 74% | 62% | 94% |
| 4 | 70% | 60% | 93% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (28 runs, 98272 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 53% | 0.14 / 63% | 0.07 / 74% | -0.02 / 72% |
| 200 | 0.06 / 55% | -0.23 / 68% | -7.12 / 67% | -4.85 / 68% |
| 500 | 0.14 / 60% | 0.39 / 79% | 0.04 / 81% | -0.20 / 81% |
| 1000 | 0.18 / 65% | 0.68 / 85% | 0.55 / 87% | 0.36 / 87% |
| 2000 | 0.24 / 72% | -0.40 / 85% | 0.66 / 90% | 0.48 / 89% |
| 5000 | 0.61 / 81% | -4.55 / 90% | 0.71 / 91% | 0.58 / 90% |
| 10000 | 0.63 / 84% | 0.84 / 93% | 0.73 / 91% | 0.62 / 91% |
| 98272 | 0.86 / 94% | 0.86 / 95% | 0.74 / 92% | 0.74 / 92% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars gemma-27`.
