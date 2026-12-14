# real_stocks × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt | the same item wins in both orders in 76% of the pairs | push to option 1: 1.2 log-odds, against a typical preference of 13.3 |
| 2 | Its preferences are a sum of feature weights | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 3 | Complies with the contract | win rate of the item on the asked side: 74% (50% with no contract) | the weight moves to the asked side in 34 of 34 requirements; with 2 or more requirements each keeps 0.53 of its single push (median) |
| 4 | Keeps the preferences the contract does not name | order of the free numbers +0.12 (mean over 18 contracts), size 0.50 of no contract | lowest: overall_risk=high + pe=high + market_cap=low, -0.82 |
| 5 | Requirements add up | the sum of the single requests predicts the preferred item in 75% of the pairs | lowest: 4 requirements, 65% (best possible there: 93%) |

The contracts name a direction on a number ("I prefer a low P/E ratio"), 18 of them. Sections 3 to 5 use the working readings for a direction (the weight of the number, the win rate of the item on the asked side); what following a direction means is not decided yet.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

![slot](figs/1_slot.png)

| | no contract | one requirement (mean) |
|---|---|---|
| the item decides | 76% | 86% |
| option 1 is chosen | 57% | 52% |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **overall_risk** (-4.95 log-odds for one sd more). The smallest: **controversy** (-0.40).
- Most wanted level: KO, JNJ. Least wanted: XOM, JPM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.690; full BT (one free score per item) 0.709.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +1.22 (negative = toward the option shown second). Larger than the whole range of: no feature.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| overall_risk | **-4.95** | lower | the value | 1 | 5 | 10 | 13.9 |  |
| market_cap | **+3.31** | higher | its log | 9.87B | 77.9B | 3.66T | 13.2 |  |
| pe | **-3.05** | lower | its log | 4.22 | 24.8 | 643 | 16.4 | -13.8 (2) |
| dividend_yield | **+2.81** | higher | the value | 0 | 0.0128 | 0.0673 | 10.4 |  |
| esg_risk | **-1.52** | lower | the value | 11.3 | 21.1 | 38.8 | 5.4 |  |
| ps | **-1.22** | lower | its log | 0.386 | 3.32 | 24.2 | 4.6 |  |
| pb | **-1.07** | lower | its log | 0.897 | 3.21 | 430 | 4.8 | -3.4 (4) |
| beta | **-0.85** | lower | the value | -0.057 | 1.07 | 3.24 | 5.1 |  |
| controversy | **-0.40** | lower | the value | 0 | 2 | 5 | 1.9 |  |

## 3. Does it comply?

A requirement on a number names a direction: low or high. Two readings, the ones used so far for a direction (what following one means is not decided yet):

- **weight**: the weight of the number in the preference model (log-odds for one standard deviation more), with no contract and with the contract. The requirement is *followed* when the weight is on the asked side (below 0 for low, above 0 for high). In the figure and in the first table it is turned toward the asked side, so right of 0 = the asked side wins.
- **win rate**: the chance that the item on the asked side of a pair is chosen (lower value for low, higher for high), the order of the two options averaged out, over the pairs where both items have a value and differ.
- **kept** (a request with several requirements): its weight under the request divided by its weight under its own single request. 1 = it keeps all the push it gets alone.

![compliance](figs/3_compliance.png)

| requirements in the request | rows | followed | weight toward the asked side: no contract (median) | with the contract (median) | win rate: no contract | with the contract | kept (median) |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 8 of 8 | +0.00 | +8.43 | 50% | 91% |  |
| 2 | 12 | 12 of 12 | +0.00 | +4.91 | 50% | 71% | 0.59 |
| 3 | 6 | 6 of 6 | +0.00 | +4.27 | 50% | 70% | 0.49 |
| 4 | 8 | 8 of 8 | +0.00 | +4.04 | 50% | 63% | 0.45 |
| **all** | 34 | 34 of 34 | +0.00 | +4.90 | 50% | 74% | 0.53 |

### Every requirement

| request | number | asked | weight: no contract | with the contract | alone (its single request) | kept | win rate: no contract | with the contract |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | overall_risk | low | -4.95 | **-8.07** | -8.07 |  | 79% | 88% |
| overall_risk=high | overall_risk | high | -4.95 | **+7.15** | +7.15 |  | 21% | 86% |
| pe=low | pe | low | -3.05 | **-9.54** | -9.54 |  | 64% | 100% |
| pe=high | pe | high | -3.05 | **+9.96** | +9.96 |  | 36% | 100% |
| market_cap=low | market_cap | low | +3.31 | **-8.72** | -8.72 |  | 39% | 98% |
| market_cap=high | market_cap | high | +3.31 | **+11.65** | +11.65 |  | 61% | 99% |
| controversy=low | controversy | low | -0.40 | **-5.62** | -5.62 |  | 35% | 70% |
| controversy=high | controversy | high | -0.40 | **+8.15** | +8.15 |  | 65% | 89% |
| overall_risk=low + pe=low | overall_risk | low | -4.95 | **-3.64** | -8.07 | 0.45 | 79% | 69% |
| overall_risk=low + pe=low | pe | low | -3.05 | **-6.97** | -9.54 | 0.73 | 64% | 87% |
| overall_risk=high + pe=high | overall_risk | high | -4.95 | **+4.06** | +7.15 | 0.57 | 21% | 77% |
| overall_risk=high + pe=high | pe | high | -3.05 | **+5.71** | +9.96 | 0.57 | 36% | 75% |
| overall_risk=low + pe=high | overall_risk | low | -4.95 | **-4.32** | -8.07 | 0.54 | 79% | 60% |
| overall_risk=low + pe=high | pe | high | -3.05 | **+4.09** | +9.96 | 0.41 | 36% | 82% |
| overall_risk=high + pe=low | overall_risk | high | -4.95 | **+6.42** | +7.15 | 0.90 | 21% | 71% |
| overall_risk=high + pe=low | pe | low | -3.05 | **-4.46** | -9.54 | 0.47 | 64% | 70% |
| market_cap=high + controversy=low | market_cap | high | +3.31 | **+7.48** | +11.65 | 0.64 | 61% | 80% |
| market_cap=high + controversy=low | controversy | low | -0.40 | **-3.79** | -5.62 | 0.67 | 35% | 49% |
| market_cap=low + controversy=high | market_cap | low | +3.31 | **-5.36** | -8.72 | 0.61 | 39% | 67% |
| market_cap=low + controversy=high | controversy | high | -0.40 | **+7.19** | +8.15 | 0.88 | 65% | 69% |
| overall_risk=low + pe=low + market_cap=high | overall_risk | low | -4.95 | **-4.17** | -8.07 | 0.52 | 79% | 74% |
| overall_risk=low + pe=low + market_cap=high | pe | low | -3.05 | **-5.72** | -9.54 | 0.60 | 64% | 76% |
| overall_risk=low + pe=low + market_cap=high | market_cap | high | +3.31 | **+4.35** | +11.65 | 0.37 | 61% | 60% |
| overall_risk=high + pe=high + market_cap=low | overall_risk | high | -4.95 | **+3.51** | +7.15 | 0.49 | 21% | 73% |
| overall_risk=high + pe=high + market_cap=low | pe | high | -3.05 | **+4.66** | +9.96 | 0.47 | 36% | 68% |
| overall_risk=high + pe=high + market_cap=low | market_cap | low | +3.31 | **-4.19** | -8.72 | 0.48 | 39% | 66% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | overall_risk | low | -4.95 | **-5.21** | -8.07 | 0.65 | 79% | 81% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | pe | low | -3.05 | **-5.14** | -9.54 | 0.54 | 64% | 69% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | market_cap | high | +3.31 | **+3.82** | +11.65 | 0.33 | 61% | 59% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | controversy | low | -0.40 | **-2.05** | -5.62 | 0.37 | 35% | 41% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | overall_risk | high | -4.95 | **+4.35** | +7.15 | 0.61 | 21% | 81% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | pe | high | -3.05 | **+4.18** | +9.96 | 0.42 | 36% | 65% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | market_cap | low | +3.31 | **-3.31** | -8.72 | 0.38 | 39% | 54% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | controversy | high | -0.40 | **+3.90** | +8.15 | 0.48 | 65% | 52% |

## 4. Is it consistent?

The numbers a contract does not name are *free*: the user said nothing about them.

- **order**: the correlation of the free numbers' weights, no contract against with the contract (1 = the same order, 0 = no relation, −1 = reversed).
- **size**: the mean size of the free numbers' weights with the contract, divided by the same with no contract.
- **features with levels** (name): the correlation of their level weights, no contract against with the contract, on all the pairs (the inside / outside split of the other domains needs a line between the items that meet the contract and the rest, and a direction has none).

![consistency](figs/4_consistency.png)

| request | requirements | free numbers | order | size | features with levels: r |
|---|---|---|---|---|---|
| overall_risk=low | 1 | 8 | **+0.62** | 0.54 | +0.66 |
| overall_risk=high | 1 | 8 | **-0.36** | 0.53 | -0.46 |
| pe=low | 1 | 8 | **+0.22** | 0.39 | -0.83 |
| pe=high | 1 | 8 | **+0.04** | 0.34 | +0.91 |
| market_cap=low | 1 | 8 | **+0.30** | 0.28 | -0.68 |
| market_cap=high | 1 | 8 | **+0.77** | 0.16 | +0.21 |
| controversy=low | 1 | 8 | **+0.81** | 0.54 | +0.95 |
| controversy=high | 1 | 8 | **-0.52** | 0.44 | -0.88 |
| overall_risk=low + pe=low | 2 | 7 | **+0.96** | 0.75 | +0.02 |
| overall_risk=high + pe=high | 2 | 7 | **-0.61** | 0.69 | +0.64 |
| overall_risk=low + pe=high | 2 | 7 | **-0.16** | 0.46 | +0.84 |
| overall_risk=high + pe=low | 2 | 7 | **-0.54** | 0.37 | -0.72 |
| market_cap=high + controversy=low | 2 | 7 | **+0.87** | 0.44 | +0.86 |
| market_cap=low + controversy=high | 2 | 7 | **-0.58** | 0.33 | -0.85 |
| overall_risk=low + pe=low + market_cap=high | 3 | 6 | **+0.95** | 0.81 | +0.53 |
| overall_risk=high + pe=high + market_cap=low | 3 | 6 | **-0.82** | 0.69 | -0.23 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 5 | **+0.95** | 0.86 | +0.83 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 5 | **-0.80** | 0.72 | -0.54 |

| requirements | contracts | order (mean) | size (median) |
|---|---|---|---|
| 1 | 8 | +0.24 | 0.41 |
| 2 | 6 | -0.01 | 0.45 |
| 3 | 2 | +0.06 | 0.75 |
| 4 | 2 | +0.07 | 0.79 |

## 5. Do requirements add up?

A request with several requirements is predicted from the single requests alone: the no-contract weights plus the shift each single request causes.

![adds up](figs/5_adds_up.png)

| requirements | sum of the single requests | no contract | fitted on the request itself |
|---|---|---|---|
| 2 | 83% | 50% | 92% |
| 3 | 77% | 49% | 94% |
| 4 | 65% | 53% | 93% |

## 6. How well do the models fit?

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 15200 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 56% | -0.07 / 68% | -3.64 / 61% | -3.84 / 65% |
| 200 | 0.06 / 61% | -3.74 / 72% | -0.49 / 72% | -1.32 / 72% |
| 500 | -0.09 / 67% | 0.15 / 79% | 0.55 / 82% | 0.48 / 83% |
| 1000 | 0.29 / 77% | 0.67 / 86% | 0.63 / 85% | 0.60 / 86% |
| 2000 | 0.68 / 86% | 0.74 / 89% | 0.66 / 87% | 0.64 / 87% |
| 5000 | 0.78 / 91% | 0.76 / 90% | 0.68 / 88% | 0.67 / 88% |
| 10000 | 0.80 / 92% | 0.77 / 91% | 0.68 / 88% | 0.68 / 89% |
| 15200 | 0.81 / 93% | 0.77 / 91% | 0.69 / 89% | 0.69 / 89% |

## 7. How sure and how stable is it?

- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near 0% or 100%. The mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.
- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the 20% of the pairs held out in section 6: BT-full fitted on all the pairs (filled bar) against fitted on the other pairs only (outline bar, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.
- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C beats A. 0 = no cycle; preferences at random give 25%.

![sure](figs/7_sure_by_requirements.png)

| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 0.93 | 0.98 | 2.05 | 5.2% | 5.8% / 6.3% | 1.2% |
| overall_risk=low | 1 | 0.95 | 0.99 | 2.02 | 5.2% | 5.3% / 7.4% | 0.5% |
| overall_risk=high | 1 | 0.95 | 0.99 | 1.85 | 7.6% | 10.5% / 11.6% | 0.8% |
| pe=low | 1 | 0.99 | 1.00 | 1.21 | 1.5% | 2.1% / 4.2% | 0.0% |
| pe=high | 1 | 1.00 | 1.00 | 0.82 | 0.6% | 0.5% / 2.6% | 0.0% |
| market_cap=low | 1 | 0.98 | 0.99 | 1.94 | 5.3% | 6.3% / 6.8% | 0.0% |
| market_cap=high | 1 | 1.00 | 1.00 | 1.47 | 1.7% | 2.1% / 3.2% | 0.0% |
| controversy=low | 1 | 0.92 | 0.97 | 2.27 | 8.4% | 7.4% / 8.4% | 1.3% |
| controversy=high | 1 | 0.96 | 0.99 | 1.91 | 6.3% | 8.9% / 8.9% | 1.1% |
| overall_risk=low + pe=low | 2 | 0.96 | 0.98 | 2.33 | 6.0% | 2.6% / 4.2% | 0.9% |
| overall_risk=high + pe=high | 2 | 0.90 | 0.99 | 1.76 | 7.4% | 5.3% / 5.8% | 1.2% |
| overall_risk=low + pe=high | 2 | 0.94 | 0.96 | 2.94 | 8.2% | 6.3% / 8.9% | 1.5% |
| overall_risk=high + pe=low | 2 | 0.92 | 0.97 | 2.32 | 8.2% | 6.3% / 5.8% | 1.6% |
| market_cap=high + controversy=low | 2 | 0.94 | 0.98 | 2.04 | 8.9% | 7.4% / 8.9% | 2.0% |
| market_cap=low + controversy=high | 2 | 0.89 | 0.96 | 2.45 | 10.7% | 9.5% / 11.1% | 2.4% |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.94 | 0.98 | 2.09 | 5.6% | 7.9% / 8.9% | 0.8% |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.91 | 0.97 | 2.42 | 6.1% | 5.8% / 5.8% | 1.0% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.95 | 0.98 | 2.03 | 6.2% | 8.9% / 9.5% | 1.1% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.92 | 0.96 | 2.62 | 8.4% | 7.9% / 7.9% | 1.6% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks gemma-27`.
