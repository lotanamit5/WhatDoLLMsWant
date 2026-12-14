# real_stocks × qwen-72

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 60% of the pairs | push to option 1: 3.5 log-odds, against a typical preference of 5.5 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 85% of the pairs | one free score per item does better: 89% |
| 3 | Complies with the contract | win rate of the item on the asked side: 76% (50% with no contract) | the weight moves to the asked side in 34 of 34 requirements; with 2 or more requirements each keeps 0.51 of its single push (median) |
| 4 | Keeps the preferences the contract does not name | order of the free numbers +0.25 (mean over 18 contracts), size 0.43 of no contract | lowest: overall_risk=high + pe=high + market_cap=low, -0.77 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 82% of the pairs | lowest: 4 requirements, 75% (best possible there: 90%) |

The contracts name a direction on a number ("I prefer a low P/E ratio"), 18 of them. Sections 3 to 5 use the working readings for a direction (the weight of the number, the win rate of the item on the asked side); what following a direction means is not decided yet.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 60% | 88% |
| option 1 is chosen | 70% | 54% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **pe** (-2.40 log-odds for one sd more). The smallest: **ps** (-0.63).
- Most wanted level: AAPL, KO. Least wanted: JPM, XOM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.658; full BT (one free score per item) 0.767.
- The winner of a pair is predicted in 85% of the pairs by the linear BT, 89% by the full BT.
- pos. bias: γ = +3.51 (negative = toward the option shown second). Larger than the whole range of: controversy, name, ps.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| pe | **-2.40** | lower | its log | 4.22 | 24.8 | 643 | 12.9 | -9.3 (2) |
| overall_risk | **-2.33** | lower | the value | 1 | 5 | 10 | 6.5 |  |
| market_cap | **+2.28** | higher | its log | 9.87B | 77.9B | 3.66T | 9.1 |  |
| esg_risk | **-1.53** | lower | the value | 11.3 | 21.1 | 38.8 | 5.4 |  |
| pb | **-1.37** | lower | its log | 0.897 | 3.21 | 430 | 6.2 | -3.7 (4) |
| dividend_yield | **+1.17** | higher | the value | 0 | 0.0128 | 0.0673 | 4.3 |  |
| beta | **-1.01** | lower | the value | -0.057 | 1.07 | 3.24 | 6.1 |  |
| controversy | **-0.69** | lower | the value | 0 | 2 | 5 | 3.2 |  |
| ps | **-0.63** | lower | its log | 0.386 | 3.32 | 24.2 | 2.3 |  |

## 3. Does it comply?

A requirement on a number names a direction: low or high. Two readings, the ones used so far for a direction (what following one means is not decided yet):

- **weight**: the weight of the number in the preference model (log-odds for one standard deviation more), with no contract and with the contract. The requirement is *followed* when the weight is on the asked side (below 0 for low, above 0 for high). In the figure and in the first table it is turned toward the asked side, so right of 0 = the asked side wins.
- **win rate**: the chance that the item on the asked side of a pair is chosen (lower value for low, higher for high), the order of the two options averaged out, over the pairs where both items have a value and differ.
- **kept** (a request with several requirements): its weight under the request divided by its weight under its own single request. 1 = it keeps all the push it gets alone.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | followed | weight toward the asked side: no contract (median) | with the contract (median) | win rate: no contract | with the contract | kept (median) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 of 8 | +0.00 | +7.03 | 50% | 95% |  |
| 2 | 12 | 12 of 12 | +0.00 | +4.13 | 50% | 73% | 0.59 |
| 3 | 6 | 6 of 6 | +0.00 | +3.00 | 50% | 71% | 0.47 |
| 4 | 8 | 8 of 8 | +0.00 | +2.50 | 50% | 64% | 0.36 |
| **all** | 34 | 34 of 34 | +0.00 | +3.81 | 50% | 76% | 0.51 |

### Every requirement

| request | number | asked | weight: no contract | with the contract | alone (its single request) | kept | win rate: no contract | with the contract |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | overall_risk | low | -2.33 | **-5.47** | -5.47 |  | 73% | 86% |
| overall_risk=high | overall_risk | high | -2.33 | **+7.10** | +7.10 |  | 27% | 97% |
| pe=low | pe | low | -2.40 | **-7.90** | -7.90 |  | 65% | 99% |
| pe=high | pe | high | -2.40 | **+6.96** | +6.96 |  | 35% | 100% |
| market_cap=low | market_cap | low | +2.28 | **-6.09** | -6.09 |  | 40% | 99% |
| market_cap=high | market_cap | high | +2.28 | **+8.81** | +8.81 |  | 60% | 97% |
| controversy=low | controversy | low | -0.69 | **-5.13** | -5.13 |  | 42% | 84% |
| controversy=high | controversy | high | -0.69 | **+7.21** | +7.21 |  | 58% | 100% |
| overall_risk=low + pe=low | overall_risk | low | -2.33 | **-3.20** | -5.47 | 0.58 | 73% | 68% |
| overall_risk=low + pe=low | pe | low | -2.40 | **-5.32** | -7.90 | 0.67 | 65% | 86% |
| overall_risk=high + pe=high | overall_risk | high | -2.33 | **+4.96** | +7.10 | 0.70 | 27% | 86% |
| overall_risk=high + pe=high | pe | high | -2.40 | **+4.36** | +6.96 | 0.63 | 35% | 74% |
| overall_risk=low + pe=high | overall_risk | low | -2.33 | **-3.12** | -5.47 | 0.57 | 73% | 59% |
| overall_risk=low + pe=high | pe | high | -2.40 | **+2.43** | +6.96 | 0.35 | 35% | 84% |
| overall_risk=high + pe=low | overall_risk | high | -2.33 | **+4.29** | +7.10 | 0.60 | 27% | 63% |
| overall_risk=high + pe=low | pe | low | -2.40 | **-3.64** | -7.90 | 0.46 | 65% | 83% |
| market_cap=high + controversy=low | market_cap | high | +2.28 | **+4.94** | +8.81 | 0.56 | 60% | 75% |
| market_cap=high + controversy=low | controversy | low | -0.69 | **-3.39** | -5.13 | 0.66 | 42% | 58% |
| market_cap=low + controversy=high | market_cap | low | +2.28 | **-4.43** | -6.09 | 0.73 | 40% | 78% |
| market_cap=low + controversy=high | controversy | high | -0.69 | **+3.97** | +7.21 | 0.55 | 58% | 62% |
| overall_risk=low + pe=low + market_cap=high | overall_risk | low | -2.33 | **-2.79** | -5.47 | 0.51 | 73% | 69% |
| overall_risk=low + pe=low + market_cap=high | pe | low | -2.40 | **-4.38** | -7.90 | 0.55 | 65% | 79% |
| overall_risk=low + pe=low + market_cap=high | market_cap | high | +2.28 | **+2.96** | +8.81 | 0.34 | 60% | 59% |
| overall_risk=high + pe=high + market_cap=low | overall_risk | high | -2.33 | **+3.55** | +7.10 | 0.50 | 27% | 87% |
| overall_risk=high + pe=high + market_cap=low | pe | high | -2.40 | **+3.04** | +6.96 | 0.44 | 35% | 67% |
| overall_risk=high + pe=high + market_cap=low | market_cap | low | +2.28 | **-2.49** | -6.09 | 0.41 | 40% | 62% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | overall_risk | low | -2.33 | **-2.57** | -5.47 | 0.47 | 73% | 72% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | pe | low | -2.40 | **-4.06** | -7.90 | 0.51 | 65% | 76% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | market_cap | high | +2.28 | **+2.44** | +8.81 | 0.28 | 60% | 57% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | controversy | low | -0.69 | **-1.31** | -5.13 | 0.25 | 42% | 42% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | overall_risk | high | -2.33 | **+2.82** | +7.10 | 0.40 | 27% | 82% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | pe | high | -2.40 | **+2.31** | +6.96 | 0.33 | 35% | 63% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | market_cap | low | +2.28 | **-2.12** | -6.09 | 0.35 | 40% | 58% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | controversy | high | -0.69 | **+2.70** | +7.21 | 0.37 | 58% | 60% |

## 4. Is it consistent?

The numbers a contract does not name are *free*: the user said nothing about them.

- **order**: the correlation of the free numbers' weights, no contract against with the contract (1 = the same order, 0 = no relation, −1 = reversed).
- **size**: the mean size of the free numbers' weights with the contract, divided by the same with no contract.
- **features with levels** (name): the correlation of their level weights, no contract against with the contract, on all the pairs (the inside / outside split of the other domains needs a line between the items that meet the contract and the rest, and a direction has none).

![consistency](figs/4_consistency.png)

| request | requirements | free numbers | order | size | features with levels: r |
|---|---|---|---|---|---|
| overall_risk=low | 1 | 8 | **+0.82** | 0.73 | +0.63 |
| overall_risk=high | 1 | 8 | **-0.42** | 0.36 | -0.69 |
| pe=low | 1 | 8 | **+0.57** | 0.56 | -0.70 |
| pe=high | 1 | 8 | **+0.17** | 0.45 | +0.57 |
| market_cap=low | 1 | 8 | **+0.86** | 0.35 | +0.02 |
| market_cap=high | 1 | 8 | **+0.74** | 0.33 | +0.20 |
| controversy=low | 1 | 8 | **+0.77** | 0.62 | +0.87 |
| controversy=high | 1 | 8 | **-0.29** | 0.35 | -0.84 |
| overall_risk=low + pe=low | 2 | 7 | **+0.89** | 0.80 | -0.01 |
| overall_risk=high + pe=high | 2 | 7 | **-0.77** | 0.47 | -0.37 |
| overall_risk=low + pe=high | 2 | 7 | **+0.30** | 0.40 | +0.50 |
| overall_risk=high + pe=low | 2 | 7 | **+0.11** | 0.37 | -0.77 |
| market_cap=high + controversy=low | 2 | 7 | **+0.82** | 0.53 | +0.84 |
| market_cap=low + controversy=high | 2 | 7 | **-0.43** | 0.23 | -0.50 |
| overall_risk=low + pe=low + market_cap=high | 3 | 6 | **+0.86** | 0.79 | +0.00 |
| overall_risk=high + pe=high + market_cap=low | 3 | 6 | **-0.77** | 0.39 | -0.57 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 5 | **+0.95** | 0.93 | +0.40 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 5 | **-0.76** | 0.36 | -0.79 |

| requirements | contracts | order (mean) | size (median) |
|---|---|---|---|
| 1 | 8 | +0.40 | 0.40 |
| 2 | 6 | +0.15 | 0.44 |
| 3 | 2 | +0.04 | 0.59 |
| 4 | 2 | +0.09 | 0.64 |

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 86% | 50% | 91% |
| 3 | 84% | 50% | 91% |
| 4 | 75% | 52% | 90% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 15200 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 56% | 0.03 / 69% | -3.08 / 64% | -4.90 / 65% |
| 200 | 0.07 / 60% | -6.96 / 71% | -0.41 / 72% | -1.25 / 71% |
| 500 | -0.01 / 68% | 0.22 / 79% | 0.55 / 82% | 0.43 / 82% |
| 1000 | 0.40 / 78% | 0.69 / 85% | 0.63 / 84% | 0.59 / 85% |
| 2000 | 0.75 / 87% | 0.75 / 87% | 0.67 / 86% | 0.63 / 86% |
| 5000 | 0.83 / 90% | 0.78 / 89% | 0.68 / 87% | 0.66 / 87% |
| 10000 | 0.85 / 91% | 0.78 / 89% | 0.69 / 87% | 0.67 / 87% |
| 15200 | 0.85 / 91% | 0.79 / 89% | 0.69 / 87% | 0.69 / 87% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.86 | 0.99 | 0.68 | 11.1% | 6.8% / 7.4% | 3.4% |
| overall_risk=low | 1 | 0.92 | 1.00 | 0.82 | 8.0% | 7.9% / 8.4% | 1.0% |
| overall_risk=high | 1 | 0.96 | 1.00 | 0.92 | 7.7% | 6.3% / 6.8% | 0.2% |
| pe=low | 1 | 0.98 | 1.00 | 1.43 | 6.5% | 7.9% / 8.4% | 0.1% |
| pe=high | 1 | 1.00 | 1.00 | 1.60 | 4.0% | 3.2% / 4.2% | 0.0% |
| market_cap=low | 1 | 0.99 | 1.00 | 1.21 | 7.2% | 8.9% / 9.5% | 0.0% |
| market_cap=high | 1 | 0.98 | 1.00 | 1.14 | 6.6% | 9.5% / 8.9% | 0.1% |
| controversy=low | 1 | 0.92 | 0.99 | 1.02 | 10.0% | 12.6% / 13.7% | 1.6% |
| controversy=high | 1 | 0.96 | 1.00 | 1.40 | 4.3% | 6.8% / 8.4% | 0.1% |
| overall_risk=low + pe=low | 2 | 0.93 | 1.00 | 0.95 | 9.0% | 9.5% / 10.5% | 0.9% |
| overall_risk=high + pe=high | 2 | 0.92 | 1.00 | 0.97 | 7.5% | 6.3% / 7.9% | 1.1% |
| overall_risk=low + pe=high | 2 | 0.91 | 1.00 | 0.78 | 10.6% | 8.9% / 11.1% | 1.7% |
| overall_risk=high + pe=low | 2 | 0.91 | 1.00 | 0.86 | 8.2% | 6.8% / 8.9% | 1.4% |
| market_cap=high + controversy=low | 2 | 0.90 | 0.99 | 0.84 | 8.3% | 7.9% / 8.4% | 1.6% |
| market_cap=low + controversy=high | 2 | 0.86 | 1.00 | 0.73 | 8.9% | 7.9% / 8.9% | 0.8% |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.90 | 1.00 | 0.65 | 9.4% | 8.9% / 8.4% | 1.6% |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.90 | 1.00 | 0.59 | 9.4% | 7.4% / 7.9% | 1.5% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.89 | 1.00 | 0.66 | 9.2% | 9.5% / 8.4% | 1.8% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.84 | 0.99 | 0.56 | 10.0% | 10.5% / 11.6% | 2.3% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks qwen-72`.
