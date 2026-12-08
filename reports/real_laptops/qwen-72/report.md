# real_laptops × qwen-72

60 items, 3 features (brand, screen, ram), 27 contracts (the first is no contract), 1 question template. Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | ❌ no | the same item wins in both orders in 70% of the pairs | push to option 1: 2.8 log-odds, against a typical preference of 7.6 |
| 2 | Its preferences are a sum of feature weights | 🟡 partly | the weights predict the preferred item in 80% of the pairs | one free score per item does better: 91% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 96% | typical preference for the requested level: +13.1 log-odds (-3.2 with no contract); lowest: HP + 15.6-inch:  HP, -1.2 |
| 4 | Keeps the preferences the contract does not name | ✅ yes | consistency 0.97 among the items that meet the contract (0.79 among the rest) | 0.90 or more in 6 of 6 contracts; lowest: 8GB, 0.91 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 82% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 70% | 79% |
| option 1 is chosen | 64% | 59% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 19.0 log-odds). Matters least: **brand** (5.9).
- Most wanted: 12GB, 16GB, 15.6-inch. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level) 0.621; full BT (one free score per item) 0.771.
- The winner of a pair is predicted in 80% of the pairs by the linear BT, 91% by the full BT.
- pos. bias: γ = +2.77 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -2.5 | +13.0 | 97% |
| 2 | 12 | -3.2 | +12.6 | 93% |
| 3 | 7 | -3.2 | +13.9 | 100% |
| **all** | 24 | -3.2 | +13.1 | 96% |

No number for 30 more requirements: 9 ask for the favourite level itself (nothing to override), 21 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *15.6-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 6 | 19.0 | 1.00 | 0.86 |
| brand | 6 | 5.9 | 0.97 | 0.62 |
| **consistency = the mean** | | | **0.99** | **0.74** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Lenovo | +2.04 | +1.73 | -0.89 | -1.09 |
| MSI | +0.73 | +0.54 | +8.18 | +1.00 |
| Asus | +0.34 | +0.02 | +1.78 | +3.16 |
| Dell | +0.29 | +0.72 | -3.80 | -2.02 |
| Acer | -1.54 | -1.11 | -1.22 | +1.12 |
| HP | -1.86 | -1.90 | -4.05 | -2.16 |
| **correlation** | | **0.97** | | **0.62** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.97 | 0.79 |
| median | 0.99 | 0.83 |
| contracts at 0.90 or more | 6 of 6 | 3 of 6 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 87% | 56% | 95% |
| 3 | 82% | 54% | 96% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops qwen-72`.
