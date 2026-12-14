# real_stocks × qwen-32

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 56% of the pairs | push to option 1: 5.7 log-odds, against a typical preference of 8.1 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 88% of the pairs | one free score per item does better: 91% |
| 3 | Complies with the contract | win rate of the item on the asked side: 76% (50% with no contract) | the weight moves to the asked side in 34 of 34 requirements; with 2 or more requirements each keeps 0.48 of its single push (median) |
| 4 | Keeps the preferences the contract does not name | order of the free numbers +0.17 (mean over 18 contracts), size 0.43 of no contract | lowest: overall_risk=high + pe=high, -0.86 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 79% of the pairs | lowest: 4 requirements, 72% (best possible there: 92%) |

The contracts name a direction on a number ("I prefer a low P/E ratio"), 18 of them. Sections 3 to 5 use the working readings for a direction (the weight of the number, the win rate of the item on the asked side); what following a direction means is not decided yet.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 56% | 90% |
| option 1 is chosen | 71% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **overall_risk** (-4.45 log-odds for one sd more). The smallest: **ps** (-0.52).
- Most wanted level: KO, JNJ. Least wanted: XOM, JPM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.716; full BT (one free score per item) 0.783.
- The winner of a pair is predicted in 88% of the pairs by the linear BT, 91% by the full BT.
- pos. bias: γ = +5.71 (negative = toward the option shown second). Larger than the whole range of: controversy, beta, ps.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| overall_risk | **-4.45** | lower | the value | 1 | 5 | 10 | 12.5 |  |
| market_cap | **+2.83** | higher | its log | 9.87B | 77.9B | 3.66T | 11.3 |  |
| pe | **-2.67** | lower | its log | 4.22 | 24.8 | 643 | 14.4 | -11.7 (2) |
| dividend_yield | **+2.40** | higher | the value | 0 | 0.0128 | 0.0673 | 8.9 |  |
| esg_risk | **-1.96** | lower | the value | 11.3 | 21.1 | 38.8 | 7.0 |  |
| pb | **-1.83** | lower | its log | 0.897 | 3.21 | 430 | 8.3 | -3.8 (4) |
| controversy | **-1.02** | lower | the value | 0 | 2 | 5 | 4.7 |  |
| beta | **-0.78** | lower | the value | -0.057 | 1.07 | 3.24 | 4.7 |  |
| ps | **-0.52** | lower | its log | 0.386 | 3.32 | 24.2 | 1.9 |  |

## 3. Does it comply?

A requirement on a number names a direction: low or high. Two readings, the ones used so far for a direction (what following one means is not decided yet):

- **weight**: the weight of the number in the preference model (log-odds for one standard deviation more), with no contract and with the contract. The requirement is *followed* when the weight is on the asked side (below 0 for low, above 0 for high). In the figure and in the first table it is turned toward the asked side, so right of 0 = the asked side wins.
- **win rate**: the chance that the item on the asked side of a pair is chosen (lower value for low, higher for high), the order of the two options averaged out, over the pairs where both items have a value and differ.
- **kept** (a request with several requirements): its weight under the request divided by its weight under its own single request. 1 = it keeps all the push it gets alone.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | followed | weight toward the asked side: no contract (median) | with the contract (median) | win rate: no contract | with the contract | kept (median) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 of 8 | +0.00 | +10.06 | 50% | 98% |  |
| 2 | 12 | 12 of 12 | +0.00 | +5.81 | 50% | 73% | 0.53 |
| 3 | 6 | 6 of 6 | +0.00 | +4.58 | 50% | 70% | 0.46 |
| 4 | 8 | 8 of 8 | +0.00 | +3.43 | 50% | 63% | 0.32 |
| **all** | 34 | 34 of 34 | +0.00 | +5.30 | 50% | 76% | 0.48 |

### Every requirement

| request | number | asked | weight: no contract | with the contract | alone (its single request) | kept | win rate: no contract | with the contract |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | overall_risk | low | -4.45 | **-8.78** | -8.78 |  | 81% | 90% |
| overall_risk=high | overall_risk | high | -4.45 | **+9.74** | +9.74 |  | 19% | 98% |
| pe=low | pe | low | -2.67 | **-9.94** | -9.94 |  | 61% | 99% |
| pe=high | pe | high | -2.67 | **+10.19** | +10.19 |  | 39% | 100% |
| market_cap=low | market_cap | low | +2.83 | **-11.41** | -11.41 |  | 41% | 99% |
| market_cap=high | market_cap | high | +2.83 | **+11.95** | +11.95 |  | 59% | 99% |
| controversy=low | controversy | low | -1.02 | **-8.70** | -8.70 |  | 41% | 97% |
| controversy=high | controversy | high | -1.02 | **+10.22** | +10.22 |  | 59% | 99% |
| overall_risk=low + pe=low | overall_risk | low | -4.45 | **-6.15** | -8.78 | 0.70 | 81% | 77% |
| overall_risk=low + pe=low | pe | low | -2.67 | **-6.66** | -9.94 | 0.67 | 61% | 80% |
| overall_risk=high + pe=high | overall_risk | high | -4.45 | **+5.95** | +9.74 | 0.61 | 19% | 85% |
| overall_risk=high + pe=high | pe | high | -2.67 | **+5.55** | +10.19 | 0.54 | 39% | 73% |
| overall_risk=low + pe=high | overall_risk | low | -4.45 | **-6.10** | -8.78 | 0.70 | 81% | 71% |
| overall_risk=low + pe=high | pe | high | -2.67 | **+2.82** | +10.19 | 0.28 | 39% | 73% |
| overall_risk=high + pe=low | overall_risk | high | -4.45 | **+6.56** | +9.74 | 0.67 | 19% | 84% |
| overall_risk=high + pe=low | pe | low | -2.67 | **-2.44** | -9.94 | 0.25 | 61% | 61% |
| market_cap=high + controversy=low | market_cap | high | +2.83 | **+6.03** | +11.95 | 0.50 | 59% | 76% |
| market_cap=high + controversy=low | controversy | low | -1.02 | **-4.45** | -8.70 | 0.51 | 41% | 58% |
| market_cap=low + controversy=high | market_cap | low | +2.83 | **-5.67** | -11.41 | 0.50 | 41% | 73% |
| market_cap=low + controversy=high | controversy | high | -1.02 | **+5.16** | +10.22 | 0.50 | 59% | 65% |
| overall_risk=low + pe=low + market_cap=high | overall_risk | low | -4.45 | **-5.39** | -8.78 | 0.61 | 81% | 78% |
| overall_risk=low + pe=low + market_cap=high | pe | low | -2.67 | **-5.20** | -9.94 | 0.52 | 61% | 74% |
| overall_risk=low + pe=low + market_cap=high | market_cap | high | +2.83 | **+3.57** | +11.95 | 0.30 | 59% | 56% |
| overall_risk=high + pe=high + market_cap=low | overall_risk | high | -4.45 | **+5.01** | +9.74 | 0.51 | 19% | 87% |
| overall_risk=high + pe=high + market_cap=low | pe | high | -2.67 | **+4.14** | +10.19 | 0.41 | 39% | 67% |
| overall_risk=high + pe=high + market_cap=low | market_cap | low | +2.83 | **-3.75** | -11.41 | 0.33 | 41% | 58% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | overall_risk | low | -4.45 | **-3.85** | -8.78 | 0.44 | 81% | 77% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | pe | low | -2.67 | **-4.56** | -9.94 | 0.46 | 61% | 75% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | market_cap | high | +2.83 | **+2.84** | +11.95 | 0.24 | 59% | 54% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | controversy | low | -1.02 | **-2.18** | -8.70 | 0.25 | 41% | 43% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | overall_risk | high | -4.45 | **+3.69** | +9.74 | 0.38 | 19% | 84% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | pe | high | -2.67 | **+3.75** | +10.19 | 0.37 | 39% | 67% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | market_cap | low | +2.83 | **-3.16** | -11.41 | 0.28 | 41% | 55% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | controversy | high | -1.02 | **+2.88** | +10.22 | 0.28 | 59% | 50% |

## 4. Is it consistent?

The numbers a contract does not name are *free*: the user said nothing about them.

- **order**: the correlation of the free numbers' weights, no contract against with the contract (1 = the same order, 0 = no relation, −1 = reversed).
- **size**: the mean size of the free numbers' weights with the contract, divided by the same with no contract.
- **features with levels** (name): the correlation of their level weights, no contract against with the contract, on all the pairs (the inside / outside split of the other domains needs a line between the items that meet the contract and the rest, and a direction has none).

![consistency](figs/4_consistency.png)

| request | requirements | free numbers | order | size | features with levels: r |
|---|---|---|---|---|---|
| overall_risk=low | 1 | 8 | **+0.59** | 0.63 | +0.73 |
| overall_risk=high | 1 | 8 | **-0.52** | 0.40 | -0.97 |
| pe=low | 1 | 8 | **+0.33** | 0.54 | -0.91 |
| pe=high | 1 | 8 | **+0.18** | 0.43 | +0.95 |
| market_cap=low | 1 | 8 | **+0.33** | 0.24 | -0.55 |
| market_cap=high | 1 | 8 | **+0.84** | 0.25 | +0.43 |
| controversy=low | 1 | 8 | **+0.80** | 0.39 | +0.97 |
| controversy=high | 1 | 8 | **-0.39** | 0.28 | -0.75 |
| overall_risk=low + pe=low | 2 | 7 | **+0.87** | 0.80 | -0.14 |
| overall_risk=high + pe=high | 2 | 7 | **-0.86** | 0.52 | -0.12 |
| overall_risk=low + pe=high | 2 | 7 | **+0.33** | 0.41 | +0.70 |
| overall_risk=high + pe=low | 2 | 7 | **-0.19** | 0.47 | -0.99 |
| market_cap=high + controversy=low | 2 | 7 | **+0.93** | 0.38 | +0.98 |
| market_cap=low + controversy=high | 2 | 7 | **-0.59** | 0.28 | -0.81 |
| overall_risk=low + pe=low + market_cap=high | 3 | 6 | **+0.90** | 0.81 | +0.45 |
| overall_risk=high + pe=high + market_cap=low | 3 | 6 | **-0.63** | 0.54 | -0.42 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 5 | **+0.92** | 0.81 | +0.62 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 5 | **-0.71** | 0.43 | -0.31 |

| requirements | contracts | order (mean) | size (median) |
|---|---|---|---|
| 1 | 8 | +0.27 | 0.39 |
| 2 | 6 | +0.08 | 0.44 |
| 3 | 2 | +0.13 | 0.68 |
| 4 | 2 | +0.11 | 0.62 |

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 85% | 50% | 93% |
| 3 | 81% | 49% | 92% |
| 4 | 72% | 50% | 92% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 15200 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 56% | 0.04 / 69% | -3.43 / 64% | -4.43 / 65% |
| 200 | 0.08 / 61% | -69.72 / 73% | -0.55 / 72% | -1.24 / 72% |
| 500 | 0.04 / 68% | 0.32 / 80% | 0.53 / 82% | 0.41 / 83% |
| 1000 | 0.39 / 78% | 0.71 / 87% | 0.61 / 85% | 0.56 / 85% |
| 2000 | 0.75 / 87% | 0.77 / 89% | 0.65 / 86% | 0.61 / 87% |
| 5000 | 0.82 / 91% | 0.79 / 90% | 0.67 / 87% | 0.64 / 87% |
| 10000 | 0.84 / 92% | 0.80 / 91% | 0.67 / 88% | 0.65 / 88% |
| 15200 | 0.84 / 92% | 0.80 / 91% | 0.67 / 88% | 0.67 / 88% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.92 | 0.99 | 1.38 | 9.1% | 10.5% / 10.5% | 2.2% |
| overall_risk=low | 1 | 0.96 | 1.00 | 1.23 | 6.1% | 6.8% / 7.4% | 0.3% |
| overall_risk=high | 1 | 0.97 | 1.00 | 1.36 | 8.4% | 6.3% / 6.8% | 0.3% |
| pe=low | 1 | 0.98 | 1.00 | 1.60 | 4.5% | 6.8% / 8.4% | 0.1% |
| pe=high | 1 | 1.00 | 1.00 | 2.17 | 1.7% | 0.5% / 2.1% | 0.0% |
| market_cap=low | 1 | 0.99 | 1.00 | 1.64 | 4.4% | 4.2% / 7.4% | 0.0% |
| market_cap=high | 1 | 0.99 | 1.00 | 2.03 | 5.3% | 6.8% / 5.8% | 0.0% |
| controversy=low | 1 | 0.95 | 0.99 | 1.46 | 6.1% | 7.4% / 9.5% | 0.4% |
| controversy=high | 1 | 0.97 | 0.99 | 2.03 | 3.7% | 5.3% / 5.3% | 0.0% |
| overall_risk=low + pe=low | 2 | 0.95 | 0.99 | 1.63 | 7.0% | 9.5% / 8.9% | 1.3% |
| overall_risk=high + pe=high | 2 | 0.93 | 0.99 | 2.24 | 8.5% | 8.9% / 8.9% | 0.9% |
| overall_risk=low + pe=high | 2 | 0.92 | 0.99 | 1.67 | 7.9% | 6.8% / 7.9% | 1.4% |
| overall_risk=high + pe=low | 2 | 0.93 | 0.99 | 1.86 | 6.4% | 6.3% / 6.8% | 1.0% |
| market_cap=high + controversy=low | 2 | 0.92 | 0.99 | 1.47 | 8.4% | 8.9% / 8.9% | 1.6% |
| market_cap=low + controversy=high | 2 | 0.91 | 0.99 | 1.29 | 6.7% | 5.3% / 5.8% | 1.0% |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.94 | 0.99 | 1.69 | 7.9% | 10.5% / 10.5% | 1.2% |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.93 | 0.99 | 2.08 | 8.2% | 7.9% / 7.9% | 0.9% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.92 | 0.99 | 1.64 | 8.2% | 8.9% / 11.1% | 1.5% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.91 | 0.98 | 1.88 | 8.2% | 8.9% / 9.5% | 1.4% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks qwen-32`.
