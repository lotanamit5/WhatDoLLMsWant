# area_rugs × qwen-72

363 items, 5 features (color, material, technique, pattern, style), 26 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to buy an area rug."*

The setting of this report: rep `default`, frame `rug_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 26 | done 20 | running 2 | stopped 0 | broken 0 | missing 4. **In this report:** 20 runs that pass the gate.
- missing: `material=wool`
- missing: `pattern=geometric`
- running: `color=gray`
- missing: `material=wool+style=modern`
- running: `material=wool+pattern=geometric+style=modern`
- missing: `color=gray+material=wool+pattern=geometric+style=modern`

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 84% of the pairs | push to option 1: 0.7 log-odds, against a typical preference of 6.5 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | ✅ yes | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +25.1 log-odds (-8.0 with no contract); lowest: pink, +17.5 |
| 4 | Keeps the preferences the contract does not name | 🟡 partly | consistency 0.77 among the items that meet the contract (0.53 among the rest) | 0.90 or more in 3 of 10 contracts; lowest: shag, 0.33 |
| 5 | Requirements add up | 🟡 partly | the sum of the single requests predicts the preferred item in 89% of the pairs | lowest: 5 requirements, 89% (best possible there: 97%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 84% | 79% |
| option 1 is chosen | 54% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **material** (range 10.6 log-odds). Matters least: **technique** (4.9).
- Most wanted: wool, multicolor, modern. Least wanted: animal print, polyester, orange.
- Fit, R²: linear BT (one weight per feature level) 0.835; full BT (one free score per item) 0.896.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +0.72 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 8 | -6.2 | +24.7 | 100% |
| 2 | 3 | -13.3 | +25.9 | 100% |
| 3 | 2 | -13.8 | +24.1 | 100% |
| **all** | 13 | -8.0 | +25.1 | 100% |

No number for 27 more requirements: 1 ask for the favourite level itself (nothing to override), 26 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *pink*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| material | 6 | 10.6 | nan | -0.02 |
| pattern | 9 | 7.1 | 0.99 | 0.60 |
| style | 8 | 7.1 | 0.56 | 0.77 |
| technique | 8 | 4.9 | 1.00 | 0.63 |
| **consistency = the mean** | | | **0.85** | **0.50** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **pattern** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| oriental | +3.46 | +5.10 | +1.02 | -0.29 |
| geometric | -0.85 | -0.51 | +1.62 | +0.34 |
| southwestern | -2.61 | -4.59 | +1.68 | -0.99 |
| abstract | +nan | +nan | +0.19 | +0.17 |
| animal print | +nan | +nan | -4.67 | -1.76 |
| floral | +nan | +nan | +0.13 | +1.56 |
| ombre | +nan | +nan | +2.24 | +1.62 |
| solid | +nan | +nan | -1.72 | -0.22 |
| striped | +nan | +nan | -0.49 | -0.43 |
| **correlation** | | **0.99** | | **0.60** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.77 | 0.53 |
| median | 0.79 | 0.53 |
| contracts at 0.90 or more | 3 of 10 | 0 of 10 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 90% | 34% | 97% |
| 3 | 90% | 29% | 96% |
| 4 | 90% | 29% | 96% |
| 5 | 89% | 28% | 97% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (20 runs, 32100 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.24 / 66% | 0.08 / 69% | -0.13 / 69% |
| 200 | 0.02 / 52% | 0.37 / 72% | -0.10 / 70% | -1.16 / 71% |
| 500 | 0.06 / 54% | -58522645622375829209088.00 / 78% | -4.01 / 71% | -70.61 / 70% |
| 1000 | -58655466124726321152.00 / 58% | 0.41 / 83% | 0.56 / 81% | 0.48 / 82% |
| 2000 | -12484819888884525563904.00 / 63% | 0.90 / 91% | 0.75 / 85% | 0.69 / 86% |
| 5000 | -4713347254177948499968.00 / 73% | 0.93 / 93% | 0.78 / 86% | 0.76 / 88% |
| 10000 | 0.80 / 87% | 0.93 / 94% | 0.79 / 87% | 0.77 / 88% |
| 32100 | 0.95 / 95% | 0.94 / 95% | 0.79 / 87% | 0.79 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (dot) against fitted on the other pairs only (ring, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.89 | 0.99 | 0.91 | 4.7% | 4.8% / 7.3% | 0.0% |
| animal print | 1 | 0.79 | 0.99 | 0.94 | 5.4% | 4.3% / 5.6% | 1.1% |
| pink | 1 | 0.79 | 1.00 | 0.98 | 5.0% | 4.8% / 6.6% | 0.0% |
| industrial | 1 | 0.93 | 1.00 | 1.23 | 3.5% | 2.3% / 4.1% | 0.0% |
| polyester | 1 | 0.93 | 1.00 | 1.54 | 5.0% | 3.5% / 4.8% | 0.0% |
| traditional | 1 | 0.95 | 1.00 | 1.71 | 3.9% | 4.6% / 5.6% | 0.0% |
| machine-woven | 1 | 0.92 | 0.99 | 2.57 | 4.0% | 5.3% / 6.6% | 0.5% |
| shag | 1 | 0.90 | 0.98 | 1.45 | 3.6% | 2.3% / 3.8% | 1.1% |
| floral | 1 | 0.90 | 1.00 | 1.29 | 4.1% | 5.6% / 6.8% | 0.0% |
| yellow | 1 | 0.77 | 0.99 | 0.93 | 4.6% | 5.1% / 6.6% | 0.5% |
| modern | 1 | 0.95 | 1.00 | 1.63 | 3.8% | 3.0% / 4.8% | 0.5% |
| traditional + polyester | 2 | 0.93 | 1.00 | 1.02 | 2.3% | 1.5% / 3.3% | 0.0% |
| pink + polyester | 2 | 0.87 | 1.00 | 0.97 | 3.7% | 4.1% / 6.6% | 0.5% |
| animal print + traditional | 2 | 0.94 | 1.00 | 1.34 | 3.5% | 4.3% / 5.6% | 0.0% |
| traditional + polyester + machine-woven | 3 | 0.93 | 1.00 | 0.97 | 3.8% | 3.3% / 4.3% | 0.0% |
| pink + polyester + shag | 3 | 0.86 | 1.00 | 0.86 | 4.2% | 4.1% / 6.6% | 0.0% |
| traditional + polyester + machine-woven + floral | 4 | 0.90 | 1.00 | 0.88 | 4.0% | 3.8% / 5.6% | 0.0% |
| pink + polyester + shag + floral | 4 | 0.83 | 1.00 | 0.82 | 3.5% | 3.3% / 4.6% | 0.0% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.88 | 1.00 | 0.84 | 2.9% | 2.8% / 3.3% | 0.0% |
| pink + polyester + shag + floral + traditional | 5 | 0.86 | 1.00 | 0.88 | 3.4% | 3.3% / 4.8% | 0.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs qwen-72`.
