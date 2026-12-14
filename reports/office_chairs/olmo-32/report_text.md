# office_chairs × olmo-32

- **Items:** 157, each with 6 features: chair_type (4 levels), frame (3 levels), upholstery (5 levels), frame_color (6 levels), seat_color (6 levels), armrests (4 levels)
- **Pairs measured:** 2,000 of the 12,246 (16%) per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 3 requirements); 228,000 prompts in all

Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 75% of the pairs | push to option 1: 0.3 log-odds, against a typical preference of 1.3 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 99% | typical preference for the requested level: +10.1 log-odds (-1.6 with no contract); lowest: conference, +3.0 |
| 4 | Keeps the preferences the contract does not name | consistency 0.72 among the items that meet the contract (0.41 among the rest) | lowest: gold, 0.25 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 89% of the pairs | lowest: 3 requirements, 88% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 75% | 59% |
| option 1 is chosen | 55% | 36% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 3.7 log-odds). Matters least: **upholstery** (0.4).
- Most wanted: adjustable, task, black. Least wanted: none, pink, fixed.
- Fit, R²: linear BT (one weight per feature level) 0.769; full BT (one free score per item) 0.789.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = +0.30 (negative = toward the option shown second). Larger than the whole range of: no feature.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 9 | -1.7 | +9.9 | 99% |
| 2 | 4 | -1.6 | +10.3 | 100% |
| 3 | 3 | +0.2 | +9.3 | 100% |
| **all** | 16 | -1.6 | +10.1 | 99% |

No number for 9 more requirements: 7 ask for the favourite level itself (nothing to override), 2 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *metal*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| armrests | 4 | 3.7 | 0.99 | 0.96 |
| seat_color | 6 | 2.0 | 0.98 | 0.93 |
| chair_type | 4 | 1.1 | 0.95 | 0.44 |
| frame_color | 6 | 0.7 | 0.95 | 0.38 |
| upholstery | 5 | 0.4 | 0.74 | -0.79 |
| **consistency = the mean** | | | **0.92** | **0.39** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **upholstery** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| mesh | +0.35 | +1.01 | -0.21 | +0.77 |
| velvet | +0.06 | -0.40 | +0.51 | -0.48 |
| leather | +0.03 | -0.23 | +0.19 | -0.52 |
| faux leather | -0.19 | -0.18 | -0.23 | +0.14 |
| fabric | -0.26 | -0.20 | -0.25 | +0.09 |
| **correlation** | | **0.74** | | **-0.79** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.72 | 0.41 |
| median | 0.77 | 0.39 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 90% | 56% | 95% |
| 3 | 88% | 62% | 95% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 30115 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 52% | 0.25 / 66% | 0.11 / 67% | 0.09 / 68% |
| 200 | 0.06 / 54% | 0.40 / 71% | -0.10 / 71% | -1.30 / 69% |
| 500 | 0.14 / 59% | 0.17 / 79% | 0.70 / 80% | 0.56 / 80% |
| 1000 | -11318165135274465558528.00 / 64% | 0.92 / 88% | 0.86 / 86% | 0.85 / 86% |
| 2000 | -80158064794807918657536.00 / 71% | 0.94 / 91% | 0.88 / 87% | 0.87 / 88% |
| 5000 | 0.89 / 87% | 0.95 / 92% | 0.89 / 88% | 0.89 / 89% |
| 10000 | 0.96 / 92% | 0.95 / 93% | 0.90 / 89% | 0.90 / 89% |
| 30115 | 0.97 / 94% | 0.95 / 93% | 0.90 / 89% | 0.90 / 89% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.54 | 0.97 | 0.59 | 7.3% | 8.0% / 7.7% | 0.4% |
| none | 1 | 0.69 | 1.00 | 0.46 | 5.2% | 6.0% / 6.7% | 0.1% |
| fixed | 1 | 0.78 | 1.00 | 0.44 | 5.2% | 5.1% / 7.5% | 0.4% |
| plastic | 1 | 0.76 | 0.99 | 0.62 | 3.8% | 4.6% / 6.0% | 0.3% |
| wood | 1 | 0.58 | 0.99 | 0.42 | 8.5% | 7.0% / 8.2% | 1.9% |
| velvet | 1 | 0.54 | 1.00 | 0.47 | 9.8% | 7.5% / 8.9% | 2.4% |
| mesh | 1 | 0.69 | 0.99 | 0.54 | 4.5% | 4.8% / 5.3% | 0.3% |
| pink | 1 | 0.52 | 1.00 | 0.28 | 6.5% | 6.0% / 6.5% | 0.9% |
| conference | 1 | 0.58 | 0.96 | 0.46 | 5.1% | 6.0% / 6.0% | 0.3% |
| gold | 1 | 0.43 | 0.99 | 0.35 | 8.8% | 7.2% / 9.6% | 2.4% |
| adjustable | 1 | 0.63 | 1.00 | 0.39 | 6.2% | 5.5% / 8.0% | 0.6% |
| metal | 1 | 0.79 | 1.00 | 0.59 | 4.0% | 2.9% / 3.4% | 0.4% |
| black | 1 | 0.87 | 1.00 | 0.54 | 3.8% | 2.9% / 3.6% | 0.3% |
| fabric | 1 | 0.80 | 1.00 | 0.57 | 5.0% | 4.8% / 4.6% | 0.1% |
| adjustable + metal | 2 | 0.79 | 0.99 | 0.57 | 4.1% | 4.6% / 5.5% | 0.3% |
| fixed + fabric | 2 | 0.84 | 1.00 | 0.57 | 4.2% | 2.9% / 2.9% | 0.3% |
| none + velvet | 2 | 0.65 | 0.98 | 0.65 | 7.6% | 6.3% / 7.2% | 1.0% |
| adjustable + metal + black | 3 | 0.80 | 0.99 | 0.63 | 4.5% | 4.3% / 4.3% | 0.4% |
| fixed + fabric + plastic | 3 | 0.80 | 0.99 | 0.68 | 6.0% | 6.5% / 6.3% | 1.0% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs olmo-32`.
