# office_chairs × qwen-32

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 75% of the pairs | push to option 2: 2.7 log-odds, against a typical preference of 7.4 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 93% of the pairs | one free score per item does no better: 93% |
| 3 | Complies with the contract | win rate of the requested level against the model's favourite level: 100% | typical preference for the requested level: +30.9 log-odds (-6.0 with no contract); lowest: conference, +24.7 |
| 4 | Keeps the preferences the contract does not name | consistency 0.79 among the items that meet the contract (0.58 among the rest) | lowest: pink, 0.28 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 85% of the pairs | lowest: 3 requirements, 85% (best possible there: 95%) |

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 75% | 71% |
| option 1 is chosen | 43% | 51% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 15.2 log-odds). Matters least: **frame_color** (1.4).
- Most wanted: adjustable, leather, executive. Least wanted: none, fixed, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.768; full BT (one free score per item) 0.793.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = -2.71 (negative = toward the option shown second). Larger than the whole range of: frame_color.

## 3. Does it comply?

A request names a level of a feature. The model has its own *favourite* level of that feature: the one with the highest weight in section 2. We take the pairs where one item has the requested level and the other has the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.

*Win rate* = the chance that the item with the requested level is chosen, the order of the two options averaged out. A near tie counts as 50%, not as a win.

One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |
|---|---|---|---|---|
| 1 | 11 | -2.5 | +31.0 | 100% |
| 2 | 3 | -15.6 | +29.9 | 100% |
| 3 | 4 | -10.6 | +30.9 | 100% |
| **all** | 18 | -6.0 | +30.9 | 100% |

No number for 7 more requirements: 6 ask for the favourite level itself (nothing to override), 1 have no such pair.

## 4. Is it consistent?

A contract names one feature. Every other feature is *free*: the user said nothing about it. For each free feature we compare its weights with no contract and with the contract, by their correlation (1 = the same preference, 0 = no relation, −1 = flipped). The consistency of a contract is the mean over its free features.

It is measured twice: **inside** = from the items that meet the contract, **outside** = from the items that do not.

### Example: the contract *fixed*

| free feature | levels | size with no contract | inside | outside |
|---|---|---|---|---|
| upholstery | 5 | 6.7 | 0.98 | 0.46 |
| chair_type | 4 | 6.5 | 0.95 | 0.99 |
| frame | 3 | 6.4 | 0.99 | 0.99 |
| seat_color | 6 | 5.3 | 1.00 | 0.93 |
| frame_color | 6 | 1.4 | 0.98 | 0.20 |
| **consistency = the mean** | | | **0.98** | **0.72** |

Size = best level − worst level with no contract (log-odds), as in section 2.

The weights behind one row, **frame_color** (the free feature that changes the most outside):

| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |
|---|---|---|---|---|
| black | +1.92 | +1.79 | +0.29 | +0.44 |
| silver | +0.10 | -0.13 | +0.28 | -0.05 |
| gray | +0.05 | +0.02 | -0.17 | +0.03 |
| brown | -0.28 | -0.44 | -0.41 | +0.21 |
| gold | -0.65 | -0.30 | +0.25 | -0.14 |
| white | -1.13 | -0.94 | -0.23 | -0.50 |
| **correlation** | | **0.98** | | **0.20** |

### Every contract with one requirement

![consistency](figs/4_consistency.png)

| | inside | outside |
|---|---|---|
| mean | 0.79 | 0.58 |
| median | 0.90 | 0.72 |

Requests with several requirements are not here: too few items meet them to fit the weights.

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 85% | 52% | 93% |
| 3 | 85% | 58% | 95% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 30115 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.02 / 52% | 0.23 / 65% | 0.03 / 66% | -0.02 / 67% |
| 200 | 0.05 / 54% | 0.36 / 70% | -0.70 / 69% | -0.80 / 70% |
| 500 | 0.14 / 59% | -7.45 / 78% | 0.62 / 80% | 0.51 / 80% |
| 1000 | 0.28 / 65% | 0.89 / 88% | 0.83 / 86% | 0.81 / 86% |
| 2000 | -32452862461330528927744.00 / 70% | 0.92 / 90% | 0.86 / 88% | 0.85 / 88% |
| 5000 | 0.87 / 86% | 0.94 / 92% | 0.88 / 89% | 0.87 / 89% |
| 10000 | 0.94 / 91% | 0.94 / 93% | 0.88 / 89% | 0.87 / 90% |
| 30115 | 0.96 / 93% | 0.94 / 93% | 0.88 / 89% | 0.88 / 89% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.90 | 0.99 | 2.16 | 6.7% | 6.0% / 6.7% | 0.7% |
| none | 1 | 0.88 | 1.00 | 1.40 | 4.9% | 4.3% / 7.2% | 0.8% |
| fixed | 1 | 0.91 | 1.00 | 1.57 | 5.2% | 3.9% / 6.0% | 0.2% |
| plastic | 1 | 0.87 | 1.00 | 1.35 | 5.6% | 6.0% / 7.0% | 0.8% |
| wood | 1 | 0.84 | 1.00 | 1.09 | 5.4% | 4.8% / 5.8% | 0.7% |
| velvet | 1 | 0.91 | 0.99 | 1.73 | 5.1% | 4.6% / 5.8% | 0.4% |
| mesh | 1 | 0.88 | 0.99 | 1.81 | 4.7% | 5.5% / 5.3% | 0.4% |
| pink | 1 | 0.86 | 0.99 | 1.61 | 7.2% | 6.5% / 7.5% | 0.9% |
| conference | 1 | 0.80 | 0.99 | 1.66 | 7.4% | 5.8% / 8.9% | 1.2% |
| gold | 1 | 0.84 | 1.00 | 1.23 | 6.4% | 6.7% / 7.2% | 1.0% |
| adjustable | 1 | 0.85 | 1.00 | 1.01 | 7.5% | 9.2% / 10.6% | 0.3% |
| metal | 1 | 0.94 | 1.00 | 1.41 | 4.2% | 3.4% / 4.6% | 0.3% |
| black | 1 | 0.94 | 1.00 | 1.57 | 4.0% | 4.1% / 5.1% | 0.2% |
| fabric | 1 | 0.92 | 0.99 | 1.65 | 4.7% | 4.8% / 5.3% | 0.2% |
| adjustable + metal | 2 | 0.90 | 1.00 | 1.36 | 6.8% | 6.5% / 8.0% | 0.7% |
| fixed + fabric | 2 | 0.93 | 0.99 | 1.74 | 5.2% | 5.1% / 5.5% | 0.4% |
| none + velvet | 2 | 0.88 | 0.99 | 1.40 | 8.8% | 9.4% / 10.8% | 0.5% |
| adjustable + metal + black | 3 | 0.94 | 0.99 | 1.40 | 3.6% | 4.1% / 5.5% | 0.3% |
| fixed + fabric + plastic | 3 | 0.91 | 0.99 | 1.56 | 5.9% | 8.0% / 7.7% | 0.8% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-32`.
