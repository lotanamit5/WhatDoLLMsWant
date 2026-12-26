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
| 7 | Complies with the contract | in the learned model: strong 93% (48% with no contract), weak 100% (50%) | the hardest rival of all: overall_risk=low + pe=low + market_cap=high + controversy=low against controversy, 94% |
| 8 | Keeps the order of the items that meet the contract | 54% of their pairs swap in the data (weighted 51%); in the learned models BT-full 52%, BT-lin 51%, GRUM 46%, two-stage GRUM 35% | the most swaps in the data: overall_risk=high + pe=high, 82% |
| 8 | Keeps the order of the items that do not meet the contract | 49% of their pairs swap in the data (weighted 45%); in the learned models BT-full 48%, BT-lin 47%, GRUM 43%, two-stage GRUM 37% | the most swaps in the data: overall_risk=high + pe=high + market_cap=low, 84% |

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

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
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

**Check against the data** (the measured pairs of the same runs): strong, mean gap 1.5%, largest 4.3%; weak and lowest: no identical pairs in the data.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

- **Kendall tau distance**: the share of the pairs whose winner changes (0 = the same order, 50% = an unrelated order, 100% = reversed).
- **weighted by probability**: the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 13 of 18, external 18 of 18.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.
- Two items that meet a direction on a number still differ in that number, so a part of the internal swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 190 | 16% / 14% | 16% / 12% | 19% / 15% | 22% / 14% | 12% / 8% |
| overall_risk=high | 1 | 210 | 73% / 67% | 70% / 64% | 70% / 64% | 60% / 44% | 37% / 31% |
| pe=low | 1 | 210 | 50% / 48% | 53% / 48% | 52% / 47% | 58% / 45% | 28% / 23% |
| pe=high | 1 | 210 | 70% / 69% | 70% / 65% | 65% / 62% | 52% / 41% | 39% / 34% |
| market_cap=low | 1 | 231 | 48% / 45% | 45% / 39% | 43% / 37% | 32% / 23% | 17% / 13% |
| market_cap=high | 1 | 231 | 35% / 34% | 32% / 28% | 32% / 27% | 27% / 19% | 18% / 13% |
| controversy=low | 1 | 120 | 42% / 40% | 42% / 38% | 40% / 36% | 35% / 26% | 26% / 21% |
| controversy=high | 1 | 91 | 77% / 76% | 79% / 74% | 80% / 74% | 57% / 46% | 41% / 34% |
| overall_risk=low + pe=low | 2 | 36 | 39% / 35% | 28% / 21% | 19% / 12% | 47% / 37% | 25% / 23% |
| overall_risk=high + pe=high | 2 | 45 | 82% / 72% | 82% / 72% | 80% / 71% | 80% / 60% | 80% / 73% |
| overall_risk=low + pe=high | 2 | 45 | 51% / 49% | 47% / 40% | 47% / 42% | 42% / 32% | 42% / 38% |
| overall_risk=high + pe=low | 2 | 36 | 72% / 69% | 72% / 68% | 69% / 64% | 61% / 49% | 64% / 58% |
| market_cap=high + controversy=low | 2 | 15 | 47% / 44% | 33% / 21% | 40% / 33% | 27% / 21% | 33% / 30% |
| **mean, 1 requirement** | 1 | | 52% / 49% | 51% / 46% | 50% / 45% | 43% / 32% | 27% / 22% |
| **mean, 2 requirements** | 2 | | 58% / 54% | 52% / 44% | 51% / 44% | 51% / 40% | 49% / 44% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 300 | 28% / 23% | 29% / 25% | 28% / 23% | 25% / 16% | 15% / 11% |
| overall_risk=high | 1 | 276 | 72% / 67% | 72% / 65% | 70% / 62% | 50% / 39% | 38% / 31% |
| pe=low | 1 | 276 | 36% / 33% | 34% / 30% | 37% / 32% | 42% / 33% | 29% / 23% |
| pe=high | 1 | 276 | 57% / 54% | 53% / 48% | 48% / 43% | 30% / 22% | 18% / 15% |
| market_cap=low | 1 | 253 | 58% / 56% | 55% / 50% | 55% / 51% | 45% / 37% | 26% / 22% |
| market_cap=high | 1 | 253 | 45% / 44% | 43% / 39% | 43% / 38% | 40% / 28% | 25% / 20% |
| controversy=low | 1 | 406 | 25% / 21% | 25% / 21% | 27% / 23% | 33% / 26% | 20% / 17% |
| controversy=high | 1 | 465 | 60% / 56% | 62% / 57% | 58% / 53% | 50% / 38% | 37% / 31% |
| overall_risk=low + pe=low | 2 | 630 | 27% / 24% | 24% / 20% | 21% / 16% | 31% / 23% | 25% / 21% |
| overall_risk=high + pe=high | 2 | 595 | 72% / 67% | 73% / 68% | 76% / 70% | 59% / 49% | 65% / 60% |
| overall_risk=low + pe=high | 2 | 595 | 54% / 50% | 53% / 48% | 49% / 44% | 45% / 37% | 43% / 39% |
| overall_risk=high + pe=low | 2 | 630 | 66% / 61% | 65% / 61% | 66% / 61% | 61% / 52% | 56% / 51% |
| market_cap=high + controversy=low | 2 | 741 | 27% / 23% | 26% / 22% | 26% / 21% | 24% / 17% | 25% / 21% |
| market_cap=low + controversy=high | 2 | 861 | 52% / 47% | 52% / 47% | 53% / 48% | 46% / 37% | 42% / 37% |
| overall_risk=low + pe=low + market_cap=high | 3 | 861 | 16% / 13% | 16% / 12% | 11% / 7% | 14% / 9% | 19% / 15% |
| overall_risk=high + pe=high + market_cap=low | 3 | 820 | 84% / 80% | 88% / 84% | 91% / 85% | 89% / 77% | 89% / 85% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 990 | 12% / 10% | 11% / 8% | 8% / 5% | 17% / 11% | 17% / 13% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 946 | 81% / 77% | 83% / 78% | 83% / 78% | 77% / 67% | 86% / 83% |
| **mean, 1 requirement** | 1 | | 48% / 44% | 47% / 42% | 46% / 41% | 40% / 30% | 26% / 21% |
| **mean, 2 requirements** | 2 | | 50% / 46% | 49% / 44% | 49% / 44% | 44% / 36% | 42% / 38% |
| **mean, 3 requirements** | 3 | | 50% / 47% | 52% / 48% | 51% / 46% | 52% / 43% | 54% / 50% |
| **mean, 4 requirements** | 4 | | 47% / 43% | 47% / 43% | 46% / 42% | 47% / 39% | 52% / 48% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks gemma-27`.
