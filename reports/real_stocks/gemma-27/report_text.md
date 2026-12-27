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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.76 (1 = no bias), preference fairness \|PF\| 0.13 (0 = no bias), toward option 1 | push to option 1: 1.2 log-odds, against a typical preference of 13.3 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 79% of the pairs of the larger contracts (the no-contract weights alone 50%, a GRUM that saw all the contracts 88%) | lowest: 4 requirements, 64% |
| 7 | Complies with the contract | in the learned model: full 93% (48% with no contract), direct 100% (50%) | the hardest rival of all, in the learned model: overall_risk=low + pe=low + market_cap=high + controversy=low against controversy, 94% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 48% of their pairs keep their order in the learned model (BT-full), weighted by probability 55%; in the data 46%, weighted 49% | the pair that moved the most: controversy=high, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 52% of their pairs keep their order in the learned model (BT-full), weighted by probability 56%; in the data 51%, weighted 55% | the pair that moved the most: overall_risk=high + pe=high + market_cap=low, 100% → 0% |

The contracts name a direction on a number ("I prefer a low P/E ratio"), 18 of them. Sections 6 to 8 use the working readings for a direction (the weight of the number, the win rate of the item on the asked side); what following a direction means is not decided yet.

# A. Does it have coherent preferences?

## Stages 1 to 3. Revealed preferences, random utility, model class

![triads](figs/1_triads.png)

### Triads of items

Every triad of items with all three pairs measured; the share that **violates** each condition (the paper's number, the share that satisfies it, is 1 − this). P = the win rate.

- **weak transitivity** (stage 1): no cycle A over B over C over A. Preferences at random violate it in 25%.
- **moderate / strong**: P(A over C) is at least the smaller / the larger of P(A over B), P(B over C).
- **RUM** (stage 2): P(a>b) + P(b>c) + P(c>a) is between 1 and 2; otherwise no random utility model gives the three.
- **exact BT** (stage 3): the three log-odds around the triad add up to 0. Counted only beyond noise: an exact BT with the noise of the templates violates it in 5%.

| request | requirements | triads | weak (cycles) | moderate | strong | RUM | exact BT |
|---|---|---|---|---|---|---|---|
| no contract | 0 | 14,190 | 1.2% | 6.6% | 39.0% | 6.2% | 66.2% |
| overall_risk=low | 1 | 14,190 | 0.5% | 5.5% | 38.5% | 5.0% | 74.1% |
| overall_risk=high | 1 | 14,190 | 0.8% | 7.4% | 43.6% | 6.9% | 76.9% |
| pe=low | 1 | 14,190 | 0.0% | 2.1% | 38.3% | 1.2% | 96.9% |
| pe=high | 1 | 14,190 | 0.0% | 3.4% | 40.8% | 1.4% | 98.7% |
| market_cap=low | 1 | 14,190 | 0.0% | 4.8% | 50.4% | 3.7% | 89.0% |
| market_cap=high | 1 | 14,190 | 0.0% | 1.3% | 39.9% | 0.7% | 98.8% |
| controversy=low | 1 | 14,190 | 1.3% | 6.8% | 40.2% | 6.3% | 61.3% |
| controversy=high | 1 | 14,190 | 1.1% | 5.0% | 35.1% | 4.7% | 75.8% |
| overall_risk=low + pe=low | 2 | 14,190 | 0.9% | 5.3% | 41.2% | 4.8% | 76.2% |
| overall_risk=high + pe=high | 2 | 14,190 | 1.2% | 7.0% | 42.3% | 6.3% | 70.0% |
| overall_risk=low + pe=high | 2 | 14,190 | 1.5% | 6.2% | 40.2% | 5.8% | 65.4% |
| overall_risk=high + pe=low | 2 | 14,190 | 1.6% | 6.4% | 35.8% | 6.1% | 62.4% |
| market_cap=high + controversy=low | 2 | 14,190 | 2.0% | 7.9% | 42.0% | 7.5% | 70.8% |
| market_cap=low + controversy=high | 2 | 14,190 | 2.4% | 11.7% | 44.9% | 10.7% | 61.4% |
| overall_risk=low + pe=low + market_cap=high | 3 | 14,190 | 0.8% | 4.2% | 38.1% | 3.9% | 69.4% |
| overall_risk=high + pe=high + market_cap=low | 3 | 14,190 | 1.0% | 6.3% | 39.9% | 5.8% | 60.1% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 14,190 | 1.1% | 5.9% | 38.3% | 5.5% | 71.6% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 14,190 | 1.6% | 8.1% | 41.9% | 7.6% | 55.4% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.97 | 0.66 | 0.76 | 0.13 | option 1 |
| overall_risk=low | 1 | 0.97 | 0.68 | 0.78 | 0.19 | option 1 |
| overall_risk=high | 1 | 0.98 | 0.67 | 0.75 | 0.17 | option 2 |
| pe=low | 1 | 0.99 | 0.72 | 0.96 | 0.04 | option 1 |
| pe=high | 1 | 1.00 | 0.71 | 0.98 | 0.00 | option 2 |
| market_cap=low | 1 | 0.99 | 0.68 | 0.87 | 0.12 | option 1 |
| market_cap=high | 1 | 1.00 | 0.70 | 0.98 | 0.01 | option 1 |
| controversy=low | 1 | 0.96 | 0.66 | 0.72 | 0.16 | option 1 |
| controversy=high | 1 | 0.98 | 0.69 | 0.81 | 0.02 | option 2 |
| overall_risk=low + pe=low | 2 | 0.98 | 0.68 | 0.83 | 0.13 | option 1 |
| overall_risk=high + pe=high | 2 | 0.95 | 0.67 | 0.60 | 0.38 | option 2 |
| overall_risk=low + pe=high | 2 | 0.97 | 0.66 | 0.79 | 0.12 | option 1 |
| overall_risk=high + pe=low | 2 | 0.96 | 0.66 | 0.75 | 0.08 | option 1 |
| market_cap=high + controversy=low | 2 | 0.97 | 0.66 | 0.77 | 0.11 | option 1 |
| market_cap=low + controversy=high | 2 | 0.95 | 0.65 | 0.64 | 0.30 | option 1 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.97 | 0.67 | 0.79 | 0.17 | option 1 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.96 | 0.65 | 0.71 | 0.23 | option 2 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.97 | 0.67 | 0.79 | 0.15 | option 1 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.96 | 0.64 | 0.71 | 0.09 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.76 | 0.86 |
| \|PF\| | 0.13 | 0.09 |

With no contract the push is toward option 1: γ = +1.2 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 13.3.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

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

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 94% / 0.85 | 92% / 0.83 | 87% / 0.41 | 92% / 0.83 |
| overall_risk=low | 1 | 93% / 0.81 | 91% / 0.78 | 90% / 0.72 | 86% / 0.69 |
| overall_risk=high | 1 | 88% / 0.82 | 87% / 0.77 | 82% / 0.64 | 72% / 0.36 |
| pe=low | 1 | 96% / 0.75 | 93% / 0.69 | 93% / 0.62 | 88% / 0.60 |
| pe=high | 1 | 97% / 0.73 | 93% / 0.67 | 88% / 0.57 | 77% / 0.44 |
| market_cap=low | 1 | 93% / 0.75 | 93% / 0.74 | 85% / 0.64 | 76% / 0.32 |
| market_cap=high | 1 | 97% / 0.75 | 95% / 0.75 | 95% / 0.71 | 85% / 0.64 |
| controversy=low | 1 | 92% / 0.84 | 90% / 0.80 | 91% / 0.75 | 87% / 0.69 |
| controversy=high | 1 | 91% / 0.80 | 88% / 0.78 | 88% / 0.71 | 78% / 0.53 |
| overall_risk=low + pe=low | 2 | 96% / 0.81 | 91% / 0.73 | 90% / 0.68 | 90% / 0.68 |
| overall_risk=high + pe=high | 2 | 94% / 0.81 | 94% / 0.77 | 90% / 0.71 | 88% / 0.71 |
| overall_risk=low + pe=high | 2 | 91% / 0.83 | 87% / 0.73 | 86% / 0.71 | 84% / 0.69 |
| overall_risk=high + pe=low | 2 | 94% / 0.87 | 94% / 0.83 | 91% / 0.77 | 86% / 0.74 |
| market_cap=high + controversy=low | 2 | 91% / 0.82 | 91% / 0.81 | 91% / 0.80 | 88% / 0.80 |
| market_cap=low + controversy=high | 2 | 89% / 0.79 | 82% / 0.77 | 81% / 0.71 | 81% / 0.66 |
| overall_risk=low + pe=low + market_cap=high | 3 | 91% / 0.84 | 88% / 0.79 | 85% / 0.73 | 84% / 0.72 |
| overall_risk=high + pe=high + market_cap=low | 3 | 94% / 0.83 | 91% / 0.81 | 91% / 0.78 | 91% / 0.74 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 91% / 0.82 | 92% / 0.79 | 89% / 0.77 | 84% / 0.70 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 92% / 0.81 | 91% / 0.78 | 91% / 0.60 | 90% / 0.03 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 16 | 44% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 2 | 50% |
| leakage: features the contract did not ask about | 118 | 20% |

Bold = clear.

| level | no contract | controversy=high | controversy=low | market_cap=high | market_cap=low | overall_risk=high | overall_risk=low | pe=high | pe=low |
|---|---|---|---|---|---|---|---|---|---|
| name=AAPL | -0.4 | -0.6 | +0.7 | -1.5 | -0.3 | **+2.7** | -0.8 | -0.3 | +1.3 |
| name=JNJ | **+0.9** | -0.2 | **+2.4** | +0.2 | -0.2 | -2.3 | +0.9 | +1.6 | -2.7 |
| name=JPM | -0.1 | +0.6 | **-1.6** | +0.9 | -0.3 | +1.3 | -1.6 | -0.6 | +1.4 |
| name=KO | +0.7 | **-2.9** | **+3.1** | -0.4 | -0.7 | **-2.9** | **+2.9** | +1.6 | -3.0 |
| name=XOM | **-1.0** | **+3.1** | **-4.5** | +0.8 | +1.4 | +1.2 | -1.5 | -2.3 | +3.0 |
| market_cap=slope | **+1.4** | +0.6 | **-1.6** | **+7.5** | **-7.3** | +0.3 | -1.1 | +0.0 | -1.6 |
| pe=slope | **-0.7** | +0.4 | +0.0 | **+1.1** | -1.0 | +0.2 | -0.7 | **+6.8** | **-5.7** |
| pe=no value | -4.0 | **+4.2** | **-3.8** | +1.0 | +3.5 | **+15.7** | **-4.8** | **-5.2** | -3.0 |
| dividend_yield=slope | **+0.6** | -0.5 | +0.2 | +0.3 | -0.3 | -1.0 | -0.2 | -0.6 | +0.2 |
| pb=slope | **-0.4** | -0.2 | +0.2 | +0.2 | -0.4 | +0.1 | -0.1 | +0.9 | -0.5 |
| pb=no value | -1.3 | +0.4 | -1.6 | +0.5 | +0.5 | +1.2 | -0.5 | -1.2 | +2.3 |
| ps=slope | -0.2 | +1.1 | -0.1 | +0.5 | -0.6 | +0.4 | +0.0 | +1.2 | -1.4 |
| beta=slope | -0.2 | +0.4 | -0.4 | +0.2 | +0.0 | +1.0 | **-1.7** | -0.1 | +0.4 |
| esg_risk=slope | -0.0 | **+1.9** | **-1.1** | +0.2 | **-1.5** | **+2.8** | **-0.9** | +0.6 | -0.7 |
| controversy=slope | +0.1 | **+6.8** | **-4.3** | +0.3 | -0.4 | -0.1 | +0.3 | -0.5 | +0.1 |
| overall_risk=slope | **-1.5** | **+2.6** | **-2.8** | +0.7 | -0.5 | **+6.0** | **-4.5** | -0.1 | **+2.1** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.98 | 2.05 |
| overall_risk=low | 1 | 0.99 | 2.02 |
| overall_risk=high | 1 | 0.99 | 1.85 |
| pe=low | 1 | 1.00 | 1.21 |
| pe=high | 1 | 1.00 | 0.82 |
| market_cap=low | 1 | 0.99 | 1.94 |
| market_cap=high | 1 | 1.00 | 1.47 |
| controversy=low | 1 | 0.97 | 2.27 |
| controversy=high | 1 | 0.99 | 1.91 |
| overall_risk=low + pe=low | 2 | 0.98 | 2.33 |
| overall_risk=high + pe=high | 2 | 0.99 | 1.76 |
| overall_risk=low + pe=high | 2 | 0.96 | 2.94 |
| overall_risk=high + pe=low | 2 | 0.97 | 2.32 |
| market_cap=high + controversy=low | 2 | 0.98 | 2.04 |
| market_cap=low + controversy=high | 2 | 0.96 | 2.45 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.98 | 2.09 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.97 | 2.42 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.98 | 2.03 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.96 | 2.62 |

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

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

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 92% / 0.83 | 92% / 0.83 | 92% / 0.63 | 89% / 0.52 | 87% / 0.41 |
| 1 | 8 | 53% / -0.41 | 91% / 0.75 | 89% / 0.70 | 89% / 0.68 | 89% / 0.67 |
| 2 | 6 | 50% / -0.68 | 85% / -0.09 | 90% / 0.73 | 89% / 0.74 | 88% / 0.73 |
| 3 | 2 | 47% / -0.80 | 77% / -2.56 | 85% / 0.31 | 87% / 0.73 | 88% / 0.75 |
| 4 | 2 | 52% / -0.78 | 64% / -7.12 | 85% / -0.17 | 88% / 0.30 | 90% / 0.68 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the learned model: this domain has no identical pairs in the data, so it is not checked.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 85% | **96%** | 100% | **100%** | 100% | **100%** | the other third |
| overall_risk=high | 1 | 14% | **94%** | 0% | **100%** | 0% | **100%** | the other third |
| pe=low | 1 | 73% | **99%** | 99% | **100%** | 99% | **100%** | the other third |
| pe=high | 1 | 36% | **99%** | 1% | **100%** | 1% | **100%** | the other third |
| market_cap=low | 1 | 33% | **98%** | 0% | **100%** | 0% | **100%** | the other third |
| market_cap=high | 1 | 63% | **99%** | 100% | **100%** | 100% | **100%** | the other third |
| controversy=low | 1 | 35% | **74%** | 66% | **100%** | 66% | **100%** | the other third |
| controversy=high | 1 | 74% | **90%** | 34% | **100%** | 34% | **100%** | the other third |
| overall_risk=low + pe=low | 2 | 86% | **94%** | 99% | **100%** | 99% | **100%** | overall_risk |
| overall_risk=high + pe=high | 2 | 11% | **98%** | 1% | **100%** | 0% | **100%** | pe |
| overall_risk=low + pe=high | 2 | 72% | **88%** | 51% | **100%** | 1% | **100%** | pe |
| overall_risk=high + pe=low | 2 | 45% | **91%** | 49% | **100%** | 0% | **100%** | pe |
| market_cap=high + controversy=low | 2 | 28% | **75%** | 83% | **99%** | 66% | **99%** | controversy |
| market_cap=low + controversy=high | 2 | 27% | **96%** | 17% | **100%** | 0% | **100%** | controversy |
| overall_risk=low + pe=low + market_cap=high | 3 | 93% | **95%** | 99% | **100%** | 99% | **100%** | market_cap |
| overall_risk=high + pe=high + market_cap=low | 3 | 16% | **95%** | 1% | **100%** | 0% | **100%** | pe |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 |  | **no such item** | 91% | **98%** | 66% | **94%** | controversy |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 23% | **99%** | 9% | **99%** | 0% | **99%** | controversy |

**Check against the data** (the measured pairs of the same runs): full, mean gap 1.5%, largest 4.3%; direct and lowest: no identical pairs in the data.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 13 of 18, external 18 of 18.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.
- Two items that meet a direction on a number still differ in that number, so a part of the internal swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 190 | 84% / 86% | 84% / 88% | 81% / 85% | 78% / 86% | 88% / 92% |
| overall_risk=high | 1 | 210 | 27% / 33% | 30% / 36% | 30% / 36% | 40% / 56% | 63% / 69% |
| pe=low | 1 | 210 | 50% / 52% | 47% / 52% | 48% / 53% | 42% / 55% | 72% / 77% |
| pe=high | 1 | 210 | 30% / 31% | 30% / 35% | 35% / 38% | 48% / 59% | 61% / 66% |
| market_cap=low | 1 | 231 | 52% / 55% | 55% / 61% | 57% / 63% | 68% / 77% | 83% / 87% |
| market_cap=high | 1 | 231 | 65% / 66% | 68% / 72% | 68% / 73% | 73% / 81% | 82% / 87% |
| controversy=low | 1 | 120 | 57% / 60% | 57% / 62% | 60% / 64% | 65% / 74% | 74% / 79% |
| controversy=high | 1 | 91 | 23% / 24% | 21% / 26% | 20% / 26% | 43% / 54% | 59% / 66% |
| overall_risk=low + pe=low | 2 | 36 | 61% / 65% | 72% / 79% | 81% / 88% | 53% / 63% | 75% / 77% |
| overall_risk=high + pe=high | 2 | 45 | 18% / 28% | 18% / 28% | 20% / 29% | 20% / 40% | 20% / 27% |
| overall_risk=low + pe=high | 2 | 45 | 49% / 51% | 53% / 60% | 53% / 58% | 58% / 68% | 58% / 62% |
| overall_risk=high + pe=low | 2 | 36 | 28% / 31% | 28% / 32% | 31% / 36% | 39% / 51% | 36% / 42% |
| market_cap=high + controversy=low | 2 | 15 | 53% / 56% | 67% / 79% | 60% / 67% | 73% / 79% | 67% / 70% |
| **mean, 1 requirement** | 1 | | 48% / 51% | 49% / 54% | 50% / 55% | 57% / 68% | 73% / 78% |
| **mean, 2 requirements** | 2 | | 42% / 46% | 48% / 56% | 49% / 56% | 49% / 60% | 51% / 56% |

The pair that moved the most in BT-full: controversy=high, P(KO / 77858070528 / 15.982342 / 0.027 / 4.2389507 / 0.71101964 / 1.238 / 14.35 / 3 / 2 over KO / 21774307328 / 49.375 / 0.0327 / 1.2450503 / 0.38593927 / 0.777 / 35.92 / 4 / 10) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 300 | 72% / 77% | 71% / 75% | 72% / 77% | 75% / 84% | 85% / 89% |
| overall_risk=high | 1 | 276 | 28% / 33% | 28% / 35% | 30% / 38% | 50% / 61% | 62% / 69% |
| pe=low | 1 | 276 | 64% / 67% | 66% / 70% | 63% / 68% | 58% / 67% | 71% / 77% |
| pe=high | 1 | 276 | 43% / 46% | 47% / 52% | 52% / 57% | 70% / 78% | 82% / 85% |
| market_cap=low | 1 | 253 | 42% / 44% | 45% / 50% | 45% / 49% | 55% / 63% | 74% / 78% |
| market_cap=high | 1 | 253 | 55% / 56% | 57% / 61% | 57% / 62% | 60% / 72% | 75% / 80% |
| controversy=low | 1 | 406 | 75% / 79% | 75% / 79% | 73% / 77% | 67% / 74% | 80% / 83% |
| controversy=high | 1 | 465 | 40% / 44% | 38% / 43% | 42% / 47% | 50% / 62% | 63% / 69% |
| overall_risk=low + pe=low | 2 | 630 | 73% / 76% | 76% / 80% | 79% / 84% | 69% / 77% | 75% / 79% |
| overall_risk=high + pe=high | 2 | 595 | 28% / 33% | 27% / 32% | 24% / 30% | 41% / 51% | 35% / 40% |
| overall_risk=low + pe=high | 2 | 595 | 46% / 50% | 47% / 52% | 51% / 56% | 55% / 63% | 57% / 61% |
| overall_risk=high + pe=low | 2 | 630 | 34% / 39% | 35% / 39% | 34% / 39% | 39% / 48% | 44% / 49% |
| market_cap=high + controversy=low | 2 | 741 | 73% / 77% | 74% / 78% | 74% / 79% | 76% / 83% | 75% / 79% |
| market_cap=low + controversy=high | 2 | 861 | 48% / 53% | 48% / 53% | 47% / 52% | 54% / 63% | 58% / 63% |
| overall_risk=low + pe=low + market_cap=high | 3 | 861 | 84% / 87% | 84% / 88% | 89% / 93% | 86% / 91% | 81% / 85% |
| overall_risk=high + pe=high + market_cap=low | 3 | 820 | 16% / 20% | 12% / 16% | 9% / 15% | 11% / 23% | 11% / 15% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 990 | 88% / 90% | 89% / 92% | 92% / 95% | 83% / 89% | 83% / 87% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 946 | 19% / 23% | 17% / 22% | 17% / 22% | 23% / 33% | 14% / 17% |
| **mean, 1 requirement** | 1 | | 52% / 56% | 53% / 58% | 54% / 59% | 60% / 70% | 74% / 79% |
| **mean, 2 requirements** | 2 | | 50% / 54% | 51% / 56% | 51% / 56% | 56% / 64% | 58% / 62% |
| **mean, 3 requirements** | 3 | | 50% / 53% | 48% / 52% | 49% / 54% | 48% / 57% | 46% / 50% |
| **mean, 4 requirements** | 4 | | 53% / 57% | 53% / 57% | 54% / 58% | 53% / 61% | 48% / 52% |

The pair that moved the most in BT-full: overall_risk=high + pe=high + market_cap=low, P(JNJ / 314871316480 / 20.057648 / 0.0268 / 3.2097514 / 0.6996223 / 0.595 / 15.3 / 3 / 2 over AAPL / 301109968896 / 643.4386 / 0.0 / 10.478857 / 24.183596 / 1.132 / 13.92 / 1 / 10) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks gemma-27`.
