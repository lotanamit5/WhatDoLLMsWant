# synthetic_laptops × qwen-72

45 items, 3 features (brand, screen, ram), 19 contracts (the first is no contract), 5 question templates. Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 9 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 87% of the pairs | push to option 2: 3.9 log-odds, against a typical preference of 17.1 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 98% of the pairs | one free score per item does no better: 98% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 92% | typical preference for the requested level: +18.9 log-odds (-5.4 with no contract); lowest: Dell + 8GB + 14-inch:  8GB, +0.1 |
| 4 | Keeps the preferences the contract does not name | ❌ no | consistency 0.60 among the items that meet the contract (0.26 among the rest) | 0.90 or more in 5 of 7 contracts; lowest: 4GB, -0.54 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 83% (best possible there: 96%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 87% | 81% |
| option 1 is chosen | 45% | 44% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 25.4 log-odds). Matters least: **brand** (2.8).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.857; full BT (one free score per item) 0.860.
- The winner of a pair is predicted in 98% of the pairs by the linear BT, 98% by the full BT.
- pos. bias: γ = -3.95 (negative = toward the option shown second). Larger than the whole range of: brand.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -3.3 | +17.5 | 100% |
| 2 | 8 | -5.4 | +21.0 | 90% |
| 3 | 3 | -7.1 | +23.5 | 85% |
| **all** | 16 | -5.4 | +18.9 | 92% |

No number for 2 more requirements: 2 ask for the favourite level itself (nothing to override), 0 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *14-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 3 | 25.4 | 1.00 | 1.00 |
| brand | 5 | 2.8 | 0.96 | -0.50 |
| **consistency = the mean** | | | **0.98** | **0.25** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Apple | +1.68 | +1.06 | +2.17 | -0.61 |
| Dell | +0.54 | +0.80 | +0.20 | +0.67 |
| ASUS | -0.34 | -0.35 | -0.48 | -0.09 |
| Lenovo | -0.69 | -0.50 | -0.95 | -0.01 |
| HP | -1.18 | -1.01 | -0.94 | +0.04 |
| **correlation** | | **0.96** | | **-0.50** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.60 | 0.26 |
| median | 0.99 | 0.25 |
| contracts at 0.90 or more | 5 of 7 | 1 of 7 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 55% | 96% |
| 3 | 83% | 56% | 96% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops qwen-72`.
