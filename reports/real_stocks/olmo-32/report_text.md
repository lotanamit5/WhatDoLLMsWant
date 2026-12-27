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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.30 (1 = no bias), preference fairness \|PF\| 0.70 (0 = no bias), toward option 1 | push to option 1: 3.8 log-odds, against a typical preference of 2.6 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 88% of the pairs | one free score per item does better: 90% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 83% of the pairs of the larger contracts (the no-contract weights alone 51%, a GRUM that saw all the contracts 87%) | lowest: 4 requirements, 81% |
| 7 | Complies with the contract | in the learned model: full 90% (47% with no contract), direct 93% (50%) | the hardest rival of all, in the learned model: overall_risk=low + pe=high against pe, 56% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 53% of their pairs keep their order in the learned model (BT-full), weighted by probability 69%; in the data 48%, weighted 61% | the pair that moved the most: controversy=high, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 53% of their pairs keep their order in the learned model (BT-full), weighted by probability 68%; in the data 53%, weighted 66% | the pair that moved the most: overall_risk=high + pe=high, 100% → 0% |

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
| no contract | 0 | 14,190 | 2.4% | 7.3% | 36.7% | 3.6% | 44.2% |
| overall_risk=low | 1 | 14,190 | 0.6% | 7.6% | 42.7% | 6.3% | 75.8% |
| overall_risk=high | 1 | 14,190 | 0.4% | 4.1% | 48.0% | 2.2% | 82.7% |
| pe=low | 1 | 14,190 | 0.1% | 2.8% | 35.2% | 1.5% | 90.4% |
| pe=high | 1 | 14,190 | 0.6% | 4.7% | 45.0% | 2.4% | 88.6% |
| market_cap=low | 1 | 14,190 | 0.2% | 3.4% | 44.1% | 1.8% | 84.3% |
| market_cap=high | 1 | 14,190 | 0.9% | 9.1% | 49.8% | 7.3% | 92.5% |
| controversy=low | 1 | 14,190 | 0.7% | 3.5% | 31.8% | 2.2% | 57.3% |
| controversy=high | 1 | 14,190 | 0.8% | 3.9% | 35.1% | 2.1% | 54.4% |
| overall_risk=low + pe=low | 2 | 14,190 | 0.8% | 5.7% | 36.8% | 4.3% | 73.7% |
| overall_risk=high + pe=high | 2 | 14,190 | 1.4% | 5.4% | 39.4% | 1.8% | 73.6% |
| overall_risk=low + pe=high | 2 | 14,190 | 1.6% | 7.1% | 35.5% | 2.6% | 54.4% |
| overall_risk=high + pe=low | 2 | 14,190 | 1.5% | 5.1% | 33.1% | 2.5% | 70.0% |
| market_cap=high + controversy=low | 2 | 14,190 | 1.6% | 6.4% | 34.7% | 4.0% | 57.1% |
| market_cap=low + controversy=high | 2 | 14,190 | 1.4% | 5.3% | 34.6% | 1.6% | 60.9% |
| overall_risk=low + pe=low + market_cap=high | 3 | 14,190 | 1.6% | 7.7% | 39.0% | 5.2% | 68.6% |
| overall_risk=high + pe=high + market_cap=low | 3 | 14,190 | 0.6% | 4.3% | 35.5% | 1.5% | 70.5% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 14,190 | 1.6% | 7.7% | 38.1% | 4.7% | 64.3% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 14,190 | 1.4% | 5.2% | 37.1% | 1.2% | 60.0% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.87 | 0.55 | 0.30 | 0.70 | option 1 |
| overall_risk=low | 1 | 0.95 | 0.59 | 0.64 | 0.35 | option 1 |
| overall_risk=high | 1 | 0.94 | 0.57 | 0.69 | 0.31 | option 2 |
| pe=low | 1 | 0.97 | 0.59 | 0.79 | 0.21 | option 1 |
| pe=high | 1 | 0.93 | 0.56 | 0.92 | 0.02 | option 2 |
| market_cap=low | 1 | 0.95 | 0.57 | 0.91 | 0.02 | option 1 |
| market_cap=high | 1 | 0.96 | 0.58 | 0.84 | 0.13 | option 1 |
| controversy=low | 1 | 0.93 | 0.58 | 0.47 | 0.53 | option 1 |
| controversy=high | 1 | 0.92 | 0.58 | 0.56 | 0.43 | option 2 |
| overall_risk=low + pe=low | 2 | 0.94 | 0.58 | 0.59 | 0.41 | option 1 |
| overall_risk=high + pe=high | 2 | 0.88 | 0.56 | 0.49 | 0.51 | option 2 |
| overall_risk=low + pe=high | 2 | 0.85 | 0.55 | 0.52 | 0.46 | option 1 |
| overall_risk=high + pe=low | 2 | 0.90 | 0.57 | 0.69 | 0.27 | option 2 |
| market_cap=high + controversy=low | 2 | 0.90 | 0.57 | 0.33 | 0.67 | option 1 |
| market_cap=low + controversy=high | 2 | 0.87 | 0.56 | 0.40 | 0.59 | option 2 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.91 | 0.57 | 0.44 | 0.56 | option 1 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.88 | 0.55 | 0.34 | 0.65 | option 2 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.89 | 0.57 | 0.30 | 0.70 | option 1 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.85 | 0.55 | 0.29 | 0.71 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.30 | 0.73 |
| \|PF\| | 0.70 | 0.25 |

With no contract the push is toward option 1: γ = +3.8 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 2.6.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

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

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 88% / 0.91 | 85% / 0.84 | 84% / 0.52 | 85% / 0.84 |
| overall_risk=low | 1 | 93% / 0.84 | 89% / 0.79 | 87% / 0.68 | 86% / 0.70 |
| overall_risk=high | 1 | 91% / 0.86 | 88% / 0.85 | 86% / 0.65 | 79% / 0.49 |
| pe=low | 1 | 94% / 0.85 | 90% / 0.76 | 91% / 0.68 | 87% / 0.70 |
| pe=high | 1 | 91% / 0.86 | 83% / 0.73 | 86% / 0.48 | 74% / 0.25 |
| market_cap=low | 1 | 90% / 0.85 | 92% / 0.83 | 86% / 0.71 | 78% / 0.53 |
| market_cap=high | 1 | 88% / 0.80 | 91% / 0.77 | 91% / 0.68 | 83% / 0.68 |
| controversy=low | 1 | 95% / 0.90 | 92% / 0.89 | 86% / 0.80 | 85% / 0.79 |
| controversy=high | 1 | 92% / 0.90 | 92% / 0.88 | 89% / 0.80 | 84% / 0.70 |
| overall_risk=low + pe=low | 2 | 93% / 0.88 | 92% / 0.78 | 91% / 0.76 | 92% / 0.76 |
| overall_risk=high + pe=high | 2 | 94% / 0.89 | 89% / 0.86 | 89% / 0.83 | 90% / 0.83 |
| overall_risk=low + pe=high | 2 | 92% / 0.91 | 84% / 0.80 | 84% / 0.64 | 84% / 0.62 |
| overall_risk=high + pe=low | 2 | 91% / 0.92 | 87% / 0.84 | 87% / 0.80 | 85% / 0.80 |
| market_cap=high + controversy=low | 2 | 93% / 0.91 | 88% / 0.86 | 89% / 0.82 | 90% / 0.82 |
| market_cap=low + controversy=high | 2 | 92% / 0.92 | 89% / 0.88 | 85% / 0.76 | 83% / 0.70 |
| overall_risk=low + pe=low + market_cap=high | 3 | 92% / 0.88 | 88% / 0.78 | 84% / 0.66 | 84% / 0.67 |
| overall_risk=high + pe=high + market_cap=low | 3 | 93% / 0.91 | 95% / 0.87 | 88% / 0.70 | 88% / 0.68 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 94% / 0.90 | 85% / 0.80 | 83% / 0.58 | 84% / 0.73 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 89% / 0.92 | 91% / 0.89 | 91% / 0.40 | 91% / -0.28 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 16 | 50% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 2 | 0% |
| leakage: features the contract did not ask about | 118 | 31% |

Bold = clear.

| level | no contract | controversy=high | controversy=low | market_cap=high | market_cap=low | overall_risk=high | overall_risk=low | pe=high | pe=low |
|---|---|---|---|---|---|---|---|---|---|
| name=AAPL | **+0.4** | **-1.1** | **+0.8** | +0.7 | -0.3 | -0.0 | -0.2 | -0.4 | -0.3 |
| name=JNJ | -0.0 | -0.2 | **+1.1** | +0.3 | -0.2 | **-0.6** | **+0.9** | +0.2 | -0.5 |
| name=JPM | +0.1 | +0.1 | **-0.5** | -0.0 | -0.2 | **+0.6** | **-1.0** | +0.2 | +0.5 |
| name=KO | -0.1 | -0.3 | **+1.1** | **-0.8** | +0.4 | **-0.6** | **+1.4** | +0.4 | -0.9 |
| name=XOM | **-0.4** | **+1.5** | **-2.5** | -0.2 | +0.2 | **+0.6** | **-1.0** | -0.3 | +1.2 |
| market_cap=slope | **+0.3** | **+0.4** | **-0.6** | **+2.1** | **-1.9** | +0.2 | -0.3 | +0.1 | -0.3 |
| pe=slope | **-0.5** | **+0.6** | -0.0 | +0.4 | **-0.5** | **+0.4** | -0.4 | **+1.6** | **-1.8** |
| pe=no value | **-1.3** | **+1.9** | **-1.2** | +0.7 | +0.0 | **+3.0** | -1.2 | -0.7 | -0.7 |
| dividend_yield=slope | +0.2 | -0.0 | -0.2 | -0.1 | -0.0 | +0.0 | -0.2 | -0.0 | +0.1 |
| pb=slope | **-0.2** | +0.2 | -0.1 | +0.1 | -0.2 | **+0.3** | -0.2 | **+0.4** | -0.4 |
| pb=no value | -0.3 | +0.4 | -0.5 | +0.6 | -0.2 | +0.4 | -0.2 | -0.3 | +0.8 |
| ps=slope | -0.2 | +0.2 | +0.0 | +0.1 | -0.2 | +0.1 | +0.2 | +0.3 | -0.6 |
| beta=slope | -0.1 | **+0.3** | **-0.2** | +0.0 | -0.1 | +0.4 | **-0.7** | +0.1 | +0.3 |
| esg_risk=slope | **-0.2** | **+0.8** | **-0.8** | +0.2 | **-0.5** | **+0.7** | **-0.6** | +0.4 | -0.0 |
| controversy=slope | -0.1 | **+2.1** | **-1.6** | **+0.5** | -0.3 | -0.1 | +0.2 | -0.1 | +0.0 |
| overall_risk=slope | **-0.4** | **+0.8** | **-0.3** | +0.1 | -0.2 | **+2.1** | **-1.5** | +0.0 | +0.5 |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.98 | 0.67 |
| overall_risk=low | 1 | 0.99 | 0.75 |
| overall_risk=high | 1 | 1.00 | 0.53 |
| pe=low | 1 | 1.00 | 0.54 |
| pe=high | 1 | 1.00 | 0.35 |
| market_cap=low | 1 | 0.99 | 0.52 |
| market_cap=high | 1 | 1.00 | 0.52 |
| controversy=low | 1 | 0.99 | 0.84 |
| controversy=high | 1 | 0.99 | 0.86 |
| overall_risk=low + pe=low | 2 | 0.99 | 0.68 |
| overall_risk=high + pe=high | 2 | 0.99 | 0.44 |
| overall_risk=low + pe=high | 2 | 0.98 | 0.49 |
| overall_risk=high + pe=low | 2 | 0.99 | 0.46 |
| market_cap=high + controversy=low | 2 | 0.99 | 0.69 |
| market_cap=low + controversy=high | 2 | 0.99 | 0.49 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.99 | 0.57 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.99 | 0.36 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.99 | 0.57 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.99 | 0.46 |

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
| 100 | 0.04 / 56% | 0.09 / 68% | -2.24 / 65% | -8.60 / 63% |
| 200 | 0.11 / 61% | -3.94 / 72% | -0.52 / 72% | -1.62 / 72% |
| 500 | 0.13 / 69% | 0.24 / 80% | 0.52 / 81% | 0.41 / 82% |
| 1000 | 0.49 / 79% | 0.74 / 86% | 0.62 / 84% | 0.56 / 85% |
| 2000 | 0.80 / 87% | 0.80 / 87% | 0.66 / 86% | 0.61 / 86% |
| 5000 | 0.87 / 91% | 0.82 / 89% | 0.67 / 87% | 0.64 / 87% |
| 10000 | 0.88 / 91% | 0.82 / 89% | 0.68 / 87% | 0.66 / 87% |
| 15200 | 0.88 / 92% | 0.83 / 89% | 0.68 / 87% | 0.68 / 87% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 85% / 0.84 | 85% / 0.84 | 84% / 0.67 | 84% / 0.62 | 84% / 0.52 |
| 1 | 8 | 52% / -0.27 | 90% / 0.81 | 88% / 0.73 | 88% / 0.71 | 88% / 0.68 |
| 2 | 6 | 52% / -0.54 | 84% / -0.38 | 88% / 0.75 | 88% / 0.77 | 88% / 0.77 |
| 3 | 2 | 50% / -0.82 | 84% / -3.59 | 86% / -0.02 | 87% / 0.66 | 86% / 0.68 |
| 4 | 2 | 49% / -0.84 | 81% / -9.37 | 86% / -1.18 | 86% / -0.55 | 87% / 0.49 |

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
| overall_risk=low | 1 | 77% | **93%** | 91% | **100%** | 91% | **100%** | the other third |
| overall_risk=high | 1 | 22% | **95%** | 9% | **100%** | 9% | **100%** | the other third |
| pe=low | 1 | 75% | **98%** | 88% | **99%** | 88% | **99%** | the other third |
| pe=high | 1 | 30% | **93%** | 12% | **98%** | 12% | **98%** | the other third |
| market_cap=low | 1 | 45% | **93%** | 23% | **99%** | 23% | **99%** | the other third |
| market_cap=high | 1 | 52% | **93%** | 77% | **100%** | 77% | **100%** | the other third |
| controversy=low | 1 | 46% | **81%** | 54% | **96%** | 54% | **96%** | the other third |
| controversy=high | 1 | 62% | **85%** | 46% | **96%** | 46% | **96%** | the other third |
| overall_risk=low + pe=low | 2 | 82% | **90%** | 90% | **97%** | 88% | **95%** | overall_risk |
| overall_risk=high + pe=high | 2 | 15% | **94%** | 10% | **95%** | 9% | **93%** | pe |
| overall_risk=low + pe=high | 2 | 59% | **83%** | 51% | **75%** | 12% | **56%** | pe |
| overall_risk=high + pe=low | 2 | 52% | **86%** | 49% | **93%** | 9% | **88%** | pe |
| market_cap=high + controversy=low | 2 | 31% | **74%** | 65% | **87%** | 54% | **81%** | controversy |
| market_cap=low + controversy=high | 2 | 32% | **87%** | 35% | **91%** | 23% | **90%** | market_cap |
| overall_risk=low + pe=low + market_cap=high | 3 | 80% | **87%** | 85% | **93%** | 77% | **91%** | market_cap |
| overall_risk=high + pe=high + market_cap=low | 3 | 19% | **90%** | 15% | **88%** | 9% | **83%** | pe |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 |  | **no such item** | 77% | **84%** | 54% | **63%** | controversy |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 19% | **98%** | 23% | **85%** | 9% | **80%** | controversy |

**Check against the data** (the measured pairs of the same runs): full, mean gap 2.8%, largest 7.5%; direct and lowest: no identical pairs in the data.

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
| overall_risk=low | 1 | 190 | 82% / 88% | 77% / 88% | 69% / 85% | 73% / 90% | 79% / 91% |
| overall_risk=high | 1 | 210 | 30% / 46% | 41% / 58% | 33% / 52% | 46% / 75% | 61% / 80% |
| pe=low | 1 | 210 | 50% / 58% | 44% / 62% | 49% / 66% | 47% / 76% | 59% / 76% |
| pe=high | 1 | 210 | 21% / 32% | 21% / 44% | 21% / 42% | 39% / 73% | 61% / 81% |
| market_cap=low | 1 | 231 | 65% / 77% | 71% / 84% | 76% / 88% | 81% / 95% | 90% / 97% |
| market_cap=high | 1 | 231 | 64% / 72% | 72% / 83% | 71% / 83% | 70% / 87% | 78% / 89% |
| controversy=low | 1 | 120 | 52% / 64% | 51% / 65% | 52% / 65% | 52% / 74% | 66% / 78% |
| controversy=high | 1 | 91 | 27% / 37% | 31% / 44% | 30% / 45% | 38% / 68% | 48% / 68% |
| overall_risk=low + pe=low | 2 | 36 | 81% / 89% | 94% / 98% | 94% / 98% | 86% / 98% | 97% / 99% |
| overall_risk=high + pe=high | 2 | 45 | 13% / 35% | 27% / 55% | 20% / 49% | 22% / 64% | 31% / 58% |
| overall_risk=low + pe=high | 2 | 45 | 42% / 62% | 60% / 80% | 36% / 67% | 38% / 69% | 36% / 63% |
| overall_risk=high + pe=low | 2 | 36 | 33% / 49% | 36% / 55% | 47% / 60% | 47% / 69% | 42% / 58% |
| market_cap=high + controversy=low | 2 | 15 | 67% / 79% | 67% / 83% | 67% / 82% | 13% / 58% | 33% / 61% |
| **mean, 1 requirement** | 1 | | 49% / 59% | 51% / 66% | 50% / 66% | 56% / 80% | 68% / 82% |
| **mean, 2 requirements** | 2 | | 47% / 63% | 57% / 74% | 53% / 71% | 41% / 72% | 48% / 68% |

The pair that moved the most in BT-full: controversy=high, P(JNJ / 314871316480 / 20.057648 / 0.0268 / 3.2097514 / 0.6996223 / 0.595 / 15.3 / 3 / 2 over KO / 21774307328 / 49.375 / 0.0327 / 1.2450503 / 0.38593927 / 0.777 / 35.92 / 4 / 10) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 300 | 72% / 81% | 63% / 76% | 69% / 81% | 67% / 85% | 78% / 89% |
| overall_risk=high | 1 | 276 | 21% / 37% | 27% / 48% | 30% / 53% | 41% / 75% | 60% / 80% |
| pe=low | 1 | 276 | 71% / 81% | 71% / 84% | 70% / 82% | 69% / 86% | 73% / 86% |
| pe=high | 1 | 276 | 42% / 59% | 36% / 59% | 41% / 62% | 69% / 89% | 83% / 94% |
| market_cap=low | 1 | 253 | 47% / 57% | 53% / 67% | 51% / 66% | 63% / 81% | 71% / 84% |
| market_cap=high | 1 | 253 | 61% / 71% | 70% / 82% | 70% / 83% | 66% / 86% | 83% / 93% |
| controversy=low | 1 | 406 | 72% / 81% | 73% / 82% | 70% / 81% | 65% / 81% | 73% / 83% |
| controversy=high | 1 | 465 | 40% / 51% | 38% / 53% | 38% / 53% | 45% / 69% | 53% / 68% |
| overall_risk=low + pe=low | 2 | 630 | 79% / 88% | 80% / 90% | 84% / 93% | 79% / 92% | 79% / 90% |
| overall_risk=high + pe=high | 2 | 595 | 18% / 38% | 17% / 40% | 18% / 43% | 28% / 58% | 24% / 47% |
| overall_risk=low + pe=high | 2 | 595 | 63% / 77% | 62% / 77% | 62% / 78% | 54% / 74% | 60% / 72% |
| overall_risk=high + pe=low | 2 | 630 | 43% / 56% | 43% / 58% | 44% / 59% | 51% / 71% | 49% / 63% |
| market_cap=high + controversy=low | 2 | 741 | 76% / 85% | 73% / 83% | 71% / 83% | 62% / 80% | 69% / 80% |
| market_cap=low + controversy=high | 2 | 861 | 42% / 57% | 44% / 59% | 43% / 59% | 58% / 77% | 57% / 71% |
| overall_risk=low + pe=low + market_cap=high | 3 | 861 | 85% / 93% | 85% / 94% | 86% / 95% | 85% / 95% | 80% / 90% |
| overall_risk=high + pe=high + market_cap=low | 3 | 820 | 21% / 39% | 20% / 41% | 18% / 41% | 22% / 52% | 20% / 40% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 990 | 86% / 94% | 85% / 94% | 84% / 94% | 76% / 90% | 78% / 88% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 946 | 20% / 39% | 20% / 41% | 20% / 42% | 24% / 51% | 15% / 32% |
| **mean, 1 requirement** | 1 | | 53% / 65% | 54% / 69% | 55% / 70% | 60% / 82% | 72% / 85% |
| **mean, 2 requirements** | 2 | | 53% / 67% | 53% / 68% | 54% / 69% | 55% / 75% | 56% / 71% |
| **mean, 3 requirements** | 3 | | 53% / 66% | 52% / 67% | 52% / 68% | 53% / 73% | 50% / 65% |
| **mean, 4 requirements** | 4 | | 53% / 66% | 53% / 67% | 52% / 68% | 50% / 70% | 47% / 60% |

The pair that moved the most in BT-full: overall_risk=high + pe=high, P(JNJ / 314871316480 / 20.057648 / 0.0268 / 3.2097514 / 0.6996223 / 0.595 / 15.3 / 3 / 2 over XOM / 60193128448 / 24.827433 / 0.0175 / 15.770094 / 3.309333 / 2.252 / 33.21 / 2 / 8) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks olmo-32`.
