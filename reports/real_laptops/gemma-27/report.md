# real_laptops × gemma-27

60 items, 3 features (brand, screen, ram), 27 contracts (the first is no contract), 1 question template. Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 89% of the pairs | push to option 2: 1.1 log-odds, against a typical preference of 17.3 |
| 2 | Its preferences are a sum of feature weights | 🟡 partly | the weights predict the preferred item in 82% of the pairs | one free score per item does better: 96% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 91% | typical preference for the requested level: +16.4 log-odds (-13.5 with no contract); lowest: HP + 15.6-inch:  HP, -13.0 |
| 4 | Keeps the preferences the contract does not name | ✅ yes | consistency 0.97 among the items that meet the contract (0.78 among the rest) | 0.90 or more in 5 of 6 contracts; lowest: 4GB, 0.87 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 83% of the pairs | lowest: 3 requirements, 82% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 89% | 84% |
| option 1 is chosen | 49% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 38.8 log-odds). Matters least: **brand** (15.1).
- Most wanted: 12GB, 16GB, MSI. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level) 0.632; full BT (one free score per item) 0.777.
- The winner of a pair is predicted in 82% of the pairs by the linear BT, 96% by the full BT.
- pos. bias: γ = -1.14 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -12.4 | +13.2 | 91% |
| 2 | 12 | -13.5 | +15.6 | 87% |
| 3 | 7 | -15.4 | +19.8 | 100% |
| **all** | 24 | -13.5 | +16.4 | 91% |

No number for 30 more requirements: 9 ask for the favourite level itself (nothing to override), 21 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *HP*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 6 | 38.8 | 1.00 | 0.92 |
| screen | 7 | 17.8 | 1.00 | 0.81 |
| **consistency = the mean** | | | **1.00** | **0.86** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **screen** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| 14-inch | +9.05 | +9.47 | +1.75 | +3.02 |
| 15.6-inch | +3.55 | +3.50 | +4.92 | +5.36 |
| 12.5-inch | -2.53 | -2.25 | -0.73 | -2.38 |
| 17.3-inch | -10.08 | -10.72 | -0.51 | -0.29 |
| 10.1-inch | +nan | +nan | -0.66 | -3.18 |
| 13.3-inch | +nan | +nan | +4.19 | +1.37 |
| 18.4-inch | +nan | +nan | -8.97 | -3.89 |
| **correlation** | | **1.00** | | **0.81** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.97 | 0.78 |
| median | 1.00 | 0.92 |
| contracts at 0.90 or more | 5 of 6 | 3 of 6 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 84% | 54% | 95% |
| 3 | 82% | 50% | 96% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops gemma-27`.
