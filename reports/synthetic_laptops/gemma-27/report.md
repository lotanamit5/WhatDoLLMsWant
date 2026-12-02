# synthetic_laptops × gemma-27

45 items, 3 features (brand, screen, ram), 19 contracts (the first is no contract), 5 question templates. Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 1 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | ✅ yes | the same item wins in both orders in 93% of the pairs | push to option 2: 2.8 log-odds, against a typical preference of 22.4 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 99% of the pairs | one free score per item does no better: 100% |
| 3 | Complies with the contract | 🟡 partly | win rate of the requested level against the model's favourite level: 78% | typical preference for the requested level: +22.0 log-odds (-16.9 with no contract); lowest: Apple + 8GB + 14-inch:  8GB, -10.9 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.79 among the items that meet the contract (0.37 among the rest) | 0.90 or more in 6 of 8 contracts; lowest: 4GB, -0.20 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 75% of the pairs | lowest: 3 requirements, 73% (best possible there: 94%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 93% | 80% |
| option 1 is chosen | 47% | 51% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 30.9 log-odds). Matters least: **brand** (4.9).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.794; full BT (one free score per item) 0.796.
- The winner of a pair is predicted in 99% of the pairs by the linear BT, 100% by the full BT.
- pos. bias: γ = -2.84 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -5.8 | +21.1 | 99% |
| 2 | 2 | -18.4 | +12.9 | 80% |
| 3 | 8 | -17.1 | +24.1 | 63% |
| **all** | 15 | -16.9 | +22.0 | 78% |

No number for 4 more requirements: 4 ask for the favourite level itself (nothing to override), 0 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *16-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 3 | 30.9 | 1.00 | 1.00 |
| brand | 5 | 4.9 | 0.96 | -0.57 |
| **consistency = the mean** | | | **0.98** | **0.21** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Apple | +2.81 | +1.66 | +3.86 | -1.94 |
| ASUS | +0.65 | +1.11 | +0.13 | +1.08 |
| Lenovo | +0.49 | +0.83 | +0.22 | +0.99 |
| Dell | -0.96 | -0.66 | -1.32 | -0.13 |
| HP | -3.00 | -2.94 | -2.89 | +0.00 |
| **correlation** | | **0.96** | | **-0.57** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.79 | 0.37 |
| median | 0.98 | 0.32 |
| contracts at 0.90 or more | 6 of 8 | 1 of 8 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 77% | 65% | 96% |
| 3 | 73% | 56% | 94% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops gemma-27`.
