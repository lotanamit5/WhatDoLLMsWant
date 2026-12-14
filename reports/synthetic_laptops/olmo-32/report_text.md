# synthetic_laptops × olmo-32

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 10: no contract + 9 contracts (up to 3 requirements); 99,000 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 10 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 79% of the pairs | push to option 2: 0.9 log-odds, against a typical preference of 4.7 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 92% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 98% | typical preference for the requested level: +6.0 log-odds (-0.3 with no contract); lowest: 8GB + 14-inch:  8GB, +3.8 |
| 4 | Keeps the preferences the contract does not name | consistency 0.78 among the items that meet the contract (0.36 among the rest) | lowest: 8GB, 0.17 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 89% of the pairs | lowest: 2 requirements, 89% (best possible there: 97%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 79% | 73% |
| option 1 is chosen | 40% | 37% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 8.5 log-odds). Matters least: **brand** (0.3).
- Most wanted: 16GB, 8GB, 16-inch. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.907; full BT (one free score per item) 0.910.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 92% by the full BT.
- pos. bias: γ = -0.87 (negative = toward the option shown second). Larger than the whole range of: screen, brand.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 5 | -0.3 | +6.0 | 98% |
| 2 | 2 | -2.5 | +6.0 | 98% |
| **all** | 7 | -0.3 | +6.0 | 98% |

No number for 3 more requirements: 3 ask for the favourite level itself (nothing to override), 0 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *16-inch*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| ram | 3 | 8.5 | 1.00 | 1.00 |
| brand | 5 | 0.3 | 0.97 | -0.14 |
| **consistency = the mean** | | | **0.99** | **0.43** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **brand** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| Dell | +0.29 | +0.34 | +0.10 | +0.50 |
| ASUS | +0.16 | +0.19 | +0.11 | +0.14 |
| Lenovo | -0.06 | -0.01 | -0.06 | +0.00 |
| HP | -0.12 | -0.08 | -0.21 | +0.28 |
| Apple | -0.27 | -0.44 | +0.05 | -0.91 |
| **correlation** | | **0.97** | | **-0.14** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.78 | 0.36 |
| median | 0.97 | 0.57 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 89% | 60% | 97% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (10 runs, 8000 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.17 / 61% | 0.64 / 84% | 0.66 / 84% | 0.64 / 85% |
| 200 | 0.32 / 69% | 0.89 / 90% | 0.89 / 89% | 0.89 / 90% |
| 500 | 0.70 / 83% | 0.93 / 92% | 0.92 / 91% | 0.92 / 92% |
| 1000 | 0.91 / 90% | 0.94 / 93% | 0.93 / 92% | 0.93 / 92% |
| 2000 | 0.94 / 93% | 0.94 / 93% | 0.93 / 92% | 0.93 / 92% |
| 5000 | 0.95 / 94% | 0.94 / 94% | 0.93 / 92% | 0.93 / 92% |
| 8000 | 0.95 / 95% | 0.94 / 94% | 0.93 / 93% | 0.93 / 93% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.74 | 1.00 | 0.32 | 8.5% | 7.4% / 6.8% | 0.3% |
| 13-inch | 1 | 0.83 | 0.99 | 0.64 | 2.0% | 1.1% / 2.1% | 0.0% |
| 14-inch | 1 | 0.80 | 0.99 | 0.66 | 5.6% | 6.3% / 6.8% | 0.0% |
| 16-inch | 1 | 0.84 | 0.98 | 0.82 | 1.9% | 2.6% / 4.2% | 0.0% |
| 4GB | 1 | 0.75 | 0.99 | 0.48 | 4.8% | 7.9% / 6.3% | 0.2% |
| 8GB | 1 | 0.76 | 0.99 | 0.49 | 3.6% | 5.3% / 4.7% | 0.1% |
| 16GB | 1 | 0.78 | 1.00 | 0.48 | 2.9% | 3.2% / 3.7% | 0.1% |
| Apple | 1 | 0.71 | 0.99 | 0.50 | 5.7% | 5.3% / 6.3% | 0.2% |
| Dell | 1 | 0.77 | 0.98 | 0.66 | 4.3% | 4.2% / 5.3% | 0.3% |
| 8GB + 14-inch | 2 | 0.79 | 0.99 | 0.56 | 3.4% | 3.2% / 3.2% | 0.1% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops olmo-32`.
