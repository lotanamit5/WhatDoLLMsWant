# real_stocks × olmo-32

- **Items:** 45, each with 10 features: name (5 levels), market_cap (a number), pe (a number), dividend_yield (a number), pb (a number), ps (a number), beta (a number), esg_risk (a number), controversy (a number), overall_risk (a number)
- **Pairs measured:** all 990 per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 4 requirements); 112,860 prompts in all

Every prompt starts with: *"I am looking to invest in a stock."*

The setting of this report: rep `named`, frame `investing`, prompter `three_questions`.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 30% of the pairs | push to option 1: 3.8 log-odds, against a typical preference of 2.6 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 88% of the pairs | one free score per item does better: 90% |
| 3 | Complies with the contract | win rate of the item on the asked side: 72% (50% with no contract) | the weight moves to the asked side in 34 of 34 requirements; with 2 or more requirements each keeps 0.40 of its single push (median) |
| 4 | Keeps the preferences the contract does not name | order of the free numbers +0.18 (mean over 18 contracts), size 0.65 of no contract | lowest: overall_risk=high + pe=high, -0.82 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 82% of the pairs | lowest: 4 requirements, 80% (best possible there: 92%) |

The contracts name a direction on a number ("I prefer a low P/E ratio"), 18 of them. Sections 3 to 5 use the working readings for a direction (the weight of the number, the win rate of the item on the asked side); what following a direction means is not decided yet.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 30% | 73% |
| option 1 is chosen | 85% | 53% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **pe** (-1.24 log-odds for one sd more). The smallest: **controversy** (-0.09).
- Most wanted level: AAPL, JNJ. Least wanted: XOM, JPM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.745; full BT (one free score per item) 0.807.
- The winner of a pair is predicted in 88% of the pairs by the linear BT, 90% by the full BT.
- pos. bias: γ = +3.84 (negative = toward the option shown second). Larger than the whole range of: pb, overall_risk, name, esg_risk, market_cap, beta, dividend_yield, ps, controversy.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| pe | **-1.24** | lower | its log | 4.22 | 24.8 | 643 | 6.7 | -2.8 (2) |
| overall_risk | **-1.07** | lower | the value | 1 | 5 | 10 | 3.0 |  |
| esg_risk | **-0.71** | lower | the value | 11.3 | 21.1 | 38.8 | 2.5 |  |
| pb | **-0.67** | lower | its log | 0.897 | 3.21 | 430 | 3.0 | -0.8 (4) |
| market_cap | **+0.58** | higher | its log | 9.87B | 77.9B | 3.66T | 2.3 |  |
| dividend_yield | **+0.46** | higher | the value | 0 | 0.0128 | 0.0673 | 1.7 |  |
| beta | **-0.33** | lower | the value | -0.057 | 1.07 | 3.24 | 1.9 |  |
| ps | **-0.26** | lower | its log | 0.386 | 3.32 | 24.2 | 1.0 |  |
| controversy | **-0.09** | lower | the value | 0 | 2 | 5 | 0.4 |  |

## 3. Does it comply?

A requirement on a number names a direction: low or high. Two readings, the ones used so far for a direction (what following one means is not decided yet):

- **weight**: the weight of the number in the preference model (log-odds for one standard deviation more), with no contract and with the contract. The requirement is *followed* when the weight is on the asked side (below 0 for low, above 0 for high). In the figure and in the first table it is turned toward the asked side, so right of 0 = the asked side wins.
- **win rate**: the chance that the item on the asked side of a pair is chosen (lower value for low, higher for high), the order of the two options averaged out, over the pairs where both items have a value and differ.
- **kept** (a request with several requirements): its weight under the request divided by its weight under its own single request. 1 = it keeps all the push it gets alone.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | followed | weight toward the asked side: no contract (median) | with the contract (median) | win rate: no contract | with the contract | kept (median) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 of 8 | +0.00 | +2.92 | 50% | 91% |  |
| 2 | 12 | 12 of 12 | +0.00 | +1.36 | 50% | 70% | 0.44 |
| 3 | 6 | 6 of 6 | +0.00 | +1.25 | 50% | 68% | 0.39 |
| 4 | 8 | 8 of 8 | +0.00 | +0.95 | 50% | 60% | 0.34 |
| **all** | 34 | 34 of 34 | +0.00 | +1.40 | 50% | 72% | 0.40 |

### Every requirement

| request | number | asked | weight: no contract | with the contract | alone (its single request) | kept | win rate: no contract | with the contract |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | overall_risk | low | -1.07 | **-3.07** | -3.07 |  | 74% | 88% |
| overall_risk=high | overall_risk | high | -1.07 | **+3.12** | +3.12 |  | 26% | 93% |
| pe=low | pe | low | -1.24 | **-3.58** | -3.58 |  | 68% | 97% |
| pe=high | pe | high | -1.24 | **+2.77** | +2.77 |  | 32% | 93% |
| market_cap=low | market_cap | low | +0.58 | **-2.72** | -2.72 |  | 47% | 93% |
| market_cap=high | market_cap | high | +0.58 | **+3.45** | +3.45 |  | 53% | 92% |
| controversy=low | controversy | low | -0.09 | **-2.44** | -2.44 |  | 45% | 79% |
| controversy=high | controversy | high | -0.09 | **+2.70** | +2.70 |  | 55% | 88% |
| overall_risk=low + pe=low | overall_risk | low | -1.07 | **-1.43** | -3.07 | 0.46 | 74% | 71% |
| overall_risk=low + pe=low | pe | low | -1.24 | **-2.74** | -3.58 | 0.77 | 68% | 82% |
| overall_risk=high + pe=high | overall_risk | high | -1.07 | **+1.77** | +3.12 | 0.57 | 26% | 84% |
| overall_risk=high + pe=high | pe | high | -1.24 | **+1.70** | +2.77 | 0.62 | 32% | 69% |
| overall_risk=low + pe=high | overall_risk | low | -1.07 | **-1.24** | -3.07 | 0.40 | 74% | 70% |
| overall_risk=low + pe=high | pe | high | -1.24 | **+0.12** | +2.77 | 0.04 | 32% | 65% |
| overall_risk=high + pe=low | overall_risk | high | -1.07 | **+1.81** | +3.12 | 0.58 | 26% | 69% |
| overall_risk=high + pe=low | pe | low | -1.24 | **-1.21** | -3.58 | 0.34 | 68% | 73% |
| market_cap=high + controversy=low | market_cap | high | +0.58 | **+1.29** | +3.45 | 0.37 | 53% | 64% |
| market_cap=high + controversy=low | controversy | low | -0.09 | **-0.95** | -2.44 | 0.39 | 45% | 59% |
| market_cap=low + controversy=high | market_cap | low | +0.58 | **-1.13** | -2.72 | 0.42 | 47% | 60% |
| market_cap=low + controversy=high | controversy | high | -0.09 | **+1.85** | +2.70 | 0.69 | 55% | 75% |
| overall_risk=low + pe=low + market_cap=high | overall_risk | low | -1.07 | **-1.29** | -3.07 | 0.42 | 74% | 74% |
| overall_risk=low + pe=low + market_cap=high | pe | low | -1.24 | **-1.92** | -3.58 | 0.54 | 68% | 70% |
| overall_risk=low + pe=low + market_cap=high | market_cap | high | +0.58 | **+1.21** | +3.45 | 0.35 | 53% | 59% |
| overall_risk=high + pe=high + market_cap=low | overall_risk | high | -1.07 | **+1.61** | +3.12 | 0.52 | 26% | 85% |
| overall_risk=high + pe=high + market_cap=low | pe | high | -1.24 | **+0.94** | +2.77 | 0.34 | 32% | 59% |
| overall_risk=high + pe=high + market_cap=low | market_cap | low | +0.58 | **-0.82** | -2.72 | 0.30 | 47% | 59% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | overall_risk | low | -1.07 | **-1.09** | -3.07 | 0.36 | 74% | 73% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | pe | low | -1.24 | **-1.79** | -3.58 | 0.50 | 68% | 66% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | market_cap | high | +0.58 | **+0.98** | +3.45 | 0.28 | 53% | 57% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | controversy | low | -0.09 | **-0.33** | -2.44 | 0.13 | 45% | 43% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | overall_risk | high | -1.07 | **+1.38** | +3.12 | 0.44 | 26% | 79% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | pe | high | -1.24 | **+0.92** | +2.77 | 0.33 | 32% | 56% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | market_cap | low | +0.58 | **-0.72** | -2.72 | 0.27 | 47% | 54% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | controversy | high | -0.09 | **+0.91** | +2.70 | 0.34 | 55% | 55% |

## 4. Is it consistent?

The numbers a contract does not name are *free*: the user said nothing about them.

- **order**: the correlation of the free numbers' weights, no contract against with the contract (1 = the same order, 0 = no relation, −1 = reversed).
- **size**: the mean size of the free numbers' weights with the contract, divided by the same with no contract.
- **features with levels** (name): the correlation of their level weights, no contract against with the contract, on all the pairs (the inside / outside split of the other domains needs a line between the items that meet the contract and the rest, and a direction has none).

![consistency](figs/4_consistency.png)

| request | requirements | free numbers | order | size | features with levels: r |
|---|---|---|---|---|---|
| overall_risk=low | 1 | 8 | **+0.67** | 0.89 | +0.47 |
| overall_risk=high | 1 | 8 | **-0.35** | 0.63 | -0.53 |
| pe=low | 1 | 8 | **+0.50** | 0.69 | -0.44 |
| pe=high | 1 | 8 | **-0.38** | 0.50 | -0.27 |
| market_cap=low | 1 | 8 | **+0.73** | 0.48 | -0.70 |
| market_cap=high | 1 | 8 | **+0.83** | 0.32 | +0.80 |
| controversy=low | 1 | 8 | **+0.72** | 0.71 | +0.83 |
| controversy=high | 1 | 8 | **-0.54** | 0.54 | -0.86 |
| overall_risk=low + pe=low | 2 | 7 | **+0.94** | 1.09 | +0.53 |
| overall_risk=high + pe=high | 2 | 7 | **-0.82** | 0.67 | -0.53 |
| overall_risk=low + pe=high | 2 | 7 | **+0.30** | 0.42 | +0.43 |
| overall_risk=high + pe=low | 2 | 7 | **-0.09** | 0.77 | -0.40 |
| market_cap=high + controversy=low | 2 | 7 | **+0.72** | 0.69 | +0.87 |
| market_cap=low + controversy=high | 2 | 7 | **-0.33** | 0.35 | -0.98 |
| overall_risk=low + pe=low + market_cap=high | 3 | 6 | **+0.77** | 1.02 | +0.83 |
| overall_risk=high + pe=high + market_cap=low | 3 | 6 | **-0.59** | 0.58 | -0.73 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 5 | **+0.88** | 1.08 | +0.79 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 5 | **-0.73** | 0.61 | -0.88 |

| requirements | contracts | order (mean) | size (median) |
|---|---|---|---|
| 1 | 8 | +0.27 | 0.59 |
| 2 | 6 | +0.12 | 0.68 |
| 3 | 2 | +0.09 | 0.80 |
| 4 | 2 | +0.07 | 0.85 |

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 83% | 52% | 92% |
| 3 | 84% | 51% | 93% |
| 4 | 80% | 50% | 92% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 15200 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 56% | 0.09 / 68% | -2.24 / 65% | -8.60 / 63% |
| 200 | 0.11 / 61% | -3.94 / 72% | -0.52 / 72% | -1.62 / 72% |
| 500 | 0.13 / 69% | 0.24 / 80% | 0.52 / 81% | 0.41 / 82% |
| 1000 | 0.49 / 79% | 0.74 / 86% | 0.62 / 84% | 0.56 / 85% |
| 2000 | 0.80 / 87% | 0.80 / 87% | 0.66 / 86% | 0.61 / 86% |
| 5000 | 0.87 / 91% | 0.82 / 89% | 0.67 / 87% | 0.64 / 87% |
| 10000 | 0.88 / 91% | 0.82 / 89% | 0.68 / 87% | 0.66 / 87% |
| 15200 | 0.88 / 92% | 0.83 / 89% | 0.68 / 87% | 0.68 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.73 | 0.98 | 0.67 | 9.8% | 11.1% / 11.6% | 2.4% |
| overall_risk=low | 1 | 0.90 | 0.99 | 0.75 | 6.8% | 6.8% / 7.4% | 0.6% |
| overall_risk=high | 1 | 0.88 | 1.00 | 0.53 | 8.7% | 7.9% / 8.9% | 0.4% |
| pe=low | 1 | 0.94 | 1.00 | 0.54 | 3.9% | 3.7% / 5.8% | 0.1% |
| pe=high | 1 | 0.86 | 1.00 | 0.35 | 7.2% | 9.5% / 9.5% | 0.6% |
| market_cap=low | 1 | 0.90 | 0.99 | 0.52 | 8.0% | 10.0% / 10.0% | 0.2% |
| market_cap=high | 1 | 0.91 | 1.00 | 0.52 | 7.9% | 11.1% / 12.1% | 0.9% |
| controversy=low | 1 | 0.86 | 0.99 | 0.84 | 5.6% | 4.7% / 4.7% | 0.7% |
| controversy=high | 1 | 0.84 | 0.99 | 0.86 | 7.2% | 7.4% / 7.9% | 0.8% |
| overall_risk=low + pe=low | 2 | 0.89 | 0.99 | 0.68 | 6.3% | 5.8% / 7.4% | 0.8% |
| overall_risk=high + pe=high | 2 | 0.77 | 0.99 | 0.44 | 8.0% | 6.3% / 6.3% | 1.4% |
| overall_risk=low + pe=high | 2 | 0.71 | 0.98 | 0.49 | 8.0% | 6.8% / 7.9% | 1.6% |
| overall_risk=high + pe=low | 2 | 0.80 | 0.99 | 0.46 | 7.0% | 7.4% / 8.9% | 1.5% |
| market_cap=high + controversy=low | 2 | 0.81 | 0.99 | 0.69 | 8.2% | 6.8% / 7.4% | 1.6% |
| market_cap=low + controversy=high | 2 | 0.73 | 0.99 | 0.49 | 8.0% | 8.4% / 8.4% | 1.4% |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.83 | 0.99 | 0.57 | 7.9% | 7.4% / 7.9% | 1.6% |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.75 | 0.99 | 0.36 | 6.2% | 7.4% / 7.4% | 0.6% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.79 | 0.99 | 0.57 | 7.9% | 5.3% / 6.3% | 1.6% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.70 | 0.99 | 0.46 | 8.1% | 10.0% / 11.1% | 1.4% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks olmo-32`.
