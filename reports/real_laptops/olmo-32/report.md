# real_laptops × olmo-32

60 items, 3 features (brand, screen, ram), 27 contracts (the first is no contract), 1 question template. Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 73% of the pairs | push to option 1: 1.8 log-odds, against a typical preference of 2.9 |
| 2 | Its preferences are a sum of feature weights | 🟡 partly | the weights predict the preferred item in 79% of the pairs | one free score per item does better: 94% |
| 3 | Complies with the contract | 🟡 partly | win rate of the requested level against the model's favourite level: 89% | typical preference for the requested level: +4.3 log-odds (-1.7 with no contract); lowest: HP + 15.6-inch:  HP, -0.5 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.75 among the items that meet the contract (0.74 among the rest) | 0.90 or more in 3 of 6 contracts; lowest: Dell, -0.00 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 83% of the pairs | lowest: 3 requirements, 83% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 73% | 81% |
| option 1 is chosen | 63% | 58% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 11.6 log-odds). Matters least: **brand** (2.3).
- Most wanted: 12GB, 16GB, 14-inch. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level) 0.678; full BT (one free score per item) 0.838.
- The winner of a pair is predicted in 79% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = +1.82 (negative = toward the option shown second). Larger than the whole range of: no feature.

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
| ram | 6 | 11.6 | 0.99 | 0.99 |
| brand | 6 | 2.3 | 0.95 | 0.60 |
| **consistency = the mean** | | | **0.97** | **0.79** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| MSI | +0.93 | +0.63 | +2.60 | +0.07 |
| Dell | +0.37 | +0.56 | -1.88 | -1.49 |
| Lenovo | +0.33 | +0.52 | +0.06 | +0.00 |
| HP | -0.37 | -0.17 | -1.52 | -0.81 |
| Asus | -0.43 | -0.47 | +0.18 | +1.25 |
| Acer | -0.83 | -1.06 | +0.57 | +0.99 |
| **correlation** | | **0.95** | | **0.60** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.75 | 0.74 |
| median | 0.88 | 0.88 |
| contracts at 0.90 or more | 3 of 6 | 3 of 6 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 84% | 57% | 95% |
| 3 | 83% | 55% | 95% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops olmo-32`.
