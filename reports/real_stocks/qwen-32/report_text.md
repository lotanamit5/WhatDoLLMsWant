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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.56 (1 = no bias), preference fairness \|PF\| 0.43 (0 = no bias), toward option 1 | push to option 1: 5.7 log-odds, against a typical preference of 8.1 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 88% of the pairs | one free score per item does better: 91% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 83% of the pairs of the larger contracts (the no-contract weights alone 50%, a GRUM that saw all the contracts 87%) | lowest: 4 requirements, 73% |
| 7 | Complies with the contract | in the learned model: full 96% (48% with no contract), direct 100% (50%) | the hardest rival of all, in the learned model: overall_risk=low + pe=low + market_cap=high + controversy=low against controversy, 94% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 48% of their pairs keep their order in the learned model (BT-full), weighted by probability 54%; in the data 42%, weighted 45% | the pair that moved the most: controversy=high, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 54% of their pairs keep their order in the learned model (BT-full), weighted by probability 59%; in the data 54%, weighted 57% | the pair that moved the most: overall_risk=high + pe=high + market_cap=low, 100% → 0% |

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
| no contract | 0 | 14,190 | 2.2% | 9.2% | 42.8% | 8.6% | 70.3% |
| overall_risk=low | 1 | 14,190 | 0.3% | 3.8% | 38.0% | 3.7% | 85.1% |
| overall_risk=high | 1 | 14,190 | 0.3% | 4.7% | 50.6% | 4.3% | 85.6% |
| pe=low | 1 | 14,190 | 0.1% | 2.4% | 41.5% | 2.2% | 93.5% |
| pe=high | 1 | 14,190 | 0.0% | 8.9% | 46.4% | 8.1% | 98.6% |
| market_cap=low | 1 | 14,190 | 0.0% | 2.1% | 45.8% | 1.8% | 97.1% |
| market_cap=high | 1 | 14,190 | 0.0% | 4.0% | 52.0% | 3.5% | 95.1% |
| controversy=low | 1 | 14,190 | 0.4% | 3.4% | 41.5% | 3.1% | 76.0% |
| controversy=high | 1 | 14,190 | 0.0% | 1.1% | 28.3% | 0.9% | 73.2% |
| overall_risk=low + pe=low | 2 | 14,190 | 1.3% | 4.9% | 37.0% | 4.7% | 79.0% |
| overall_risk=high + pe=high | 2 | 14,190 | 0.9% | 5.2% | 43.8% | 4.7% | 66.1% |
| overall_risk=low + pe=high | 2 | 14,190 | 1.4% | 7.8% | 43.5% | 7.3% | 74.5% |
| overall_risk=high + pe=low | 2 | 14,190 | 1.0% | 4.9% | 39.1% | 4.3% | 63.9% |
| market_cap=high + controversy=low | 2 | 14,190 | 1.6% | 9.3% | 44.5% | 8.6% | 72.2% |
| market_cap=low + controversy=high | 2 | 14,190 | 1.0% | 5.8% | 37.6% | 5.2% | 73.3% |
| overall_risk=low + pe=low + market_cap=high | 3 | 14,190 | 1.2% | 4.1% | 34.9% | 3.8% | 67.3% |
| overall_risk=high + pe=high + market_cap=low | 3 | 14,190 | 0.9% | 5.1% | 41.6% | 4.8% | 59.6% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 14,190 | 1.5% | 6.4% | 38.7% | 5.8% | 63.0% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 14,190 | 1.4% | 6.7% | 43.0% | 5.9% | 54.2% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.96 | 0.66 | 0.56 | 0.43 | option 1 |
| overall_risk=low | 1 | 0.98 | 0.69 | 0.76 | 0.23 | option 1 |
| overall_risk=high | 1 | 0.98 | 0.67 | 0.91 | 0.03 | option 2 |
| pe=low | 1 | 0.99 | 0.70 | 0.95 | 0.04 | option 1 |
| pe=high | 1 | 1.00 | 0.71 | 1.00 | 0.00 | option 1 |
| market_cap=low | 1 | 1.00 | 0.68 | 0.98 | 0.01 | option 1 |
| market_cap=high | 1 | 1.00 | 0.70 | 0.97 | 0.02 | option 1 |
| controversy=low | 1 | 0.98 | 0.67 | 0.72 | 0.27 | option 1 |
| controversy=high | 1 | 0.99 | 0.71 | 0.94 | 0.03 | option 1 |
| overall_risk=low + pe=low | 2 | 0.97 | 0.70 | 0.76 | 0.23 | option 1 |
| overall_risk=high + pe=high | 2 | 0.96 | 0.67 | 0.83 | 0.12 | option 2 |
| overall_risk=low + pe=high | 2 | 0.96 | 0.66 | 0.63 | 0.36 | option 1 |
| overall_risk=high + pe=low | 2 | 0.96 | 0.66 | 0.83 | 0.10 | option 2 |
| market_cap=high + controversy=low | 2 | 0.96 | 0.64 | 0.54 | 0.45 | option 1 |
| market_cap=low + controversy=high | 2 | 0.95 | 0.64 | 0.81 | 0.03 | option 2 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.97 | 0.68 | 0.69 | 0.30 | option 1 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.97 | 0.65 | 0.82 | 0.14 | option 2 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.96 | 0.65 | 0.54 | 0.45 | option 1 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.96 | 0.63 | 0.81 | 0.09 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.56 | 0.90 |
| \|PF\| | 0.43 | 0.08 |

With no contract the push is toward option 1: γ = +5.7 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 8.1.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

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

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 89% / 0.85 | 84% / 0.76 | 85% / 0.43 | 84% / 0.76 |
| overall_risk=low | 1 | 93% / 0.87 | 89% / 0.80 | 88% / 0.74 | 86% / 0.74 |
| overall_risk=high | 1 | 93% / 0.83 | 94% / 0.82 | 88% / 0.69 | 83% / 0.50 |
| pe=low | 1 | 92% / 0.81 | 90% / 0.72 | 88% / 0.61 | 82% / 0.60 |
| pe=high | 1 | 98% / 0.75 | 94% / 0.69 | 91% / 0.56 | 83% / 0.48 |
| market_cap=low | 1 | 93% / 0.78 | 95% / 0.77 | 88% / 0.69 | 82% / 0.55 |
| market_cap=high | 1 | 94% / 0.79 | 93% / 0.78 | 93% / 0.71 | 84% / 0.69 |
| controversy=low | 1 | 91% / 0.85 | 91% / 0.83 | 85% / 0.73 | 78% / 0.70 |
| controversy=high | 1 | 95% / 0.88 | 95% / 0.88 | 91% / 0.79 | 85% / 0.70 |
| overall_risk=low + pe=low | 2 | 91% / 0.85 | 90% / 0.78 | 89% / 0.75 | 89% / 0.75 |
| overall_risk=high + pe=high | 2 | 91% / 0.84 | 89% / 0.83 | 88% / 0.73 | 88% / 0.72 |
| overall_risk=low + pe=high | 2 | 92% / 0.86 | 94% / 0.82 | 91% / 0.80 | 92% / 0.78 |
| overall_risk=high + pe=low | 2 | 93% / 0.89 | 93% / 0.86 | 87% / 0.76 | 86% / 0.75 |
| market_cap=high + controversy=low | 2 | 91% / 0.82 | 89% / 0.77 | 91% / 0.76 | 90% / 0.77 |
| market_cap=low + controversy=high | 2 | 94% / 0.87 | 92% / 0.83 | 88% / 0.76 | 86% / 0.70 |
| overall_risk=low + pe=low + market_cap=high | 3 | 89% / 0.89 | 88% / 0.80 | 82% / 0.67 | 82% / 0.69 |
| overall_risk=high + pe=high + market_cap=low | 3 | 92% / 0.85 | 92% / 0.83 | 88% / 0.63 | 88% / 0.59 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 89% / 0.87 | 88% / 0.78 | 82% / 0.63 | 82% / 0.71 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 91% / 0.85 | 92% / 0.82 | 87% / 0.37 | 89% / -0.39 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 16 | 50% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 2 | 50% |
| leakage: features the contract did not ask about | 118 | 21% |

Bold = clear.

| level | no contract | controversy=high | controversy=low | market_cap=high | market_cap=low | overall_risk=high | overall_risk=low | pe=high | pe=low |
|---|---|---|---|---|---|---|---|---|---|
| name=AAPL | -0.1 | **-2.2** | +0.1 | -0.0 | +1.5 | -0.1 | **-2.0** | -0.9 | +0.3 |
| name=JNJ | +0.7 | -0.1 | **+1.8** | +0.6 | -1.6 | -1.4 | +0.2 | +1.8 | -1.2 |
| name=JPM | -0.3 | -0.0 | -0.5 | +0.9 | -0.5 | +0.6 | -1.3 | -0.8 | +1.5 |
| name=KO | **+1.1** | **-1.6** | **+2.2** | -0.9 | -0.8 | -1.2 | **+2.8** | +1.5 | -2.9 |
| name=XOM | **-1.3** | **+3.9** | **-3.5** | -0.5 | +1.4 | **+2.1** | +0.3 | -1.6 | +2.3 |
| market_cap=slope | **+0.9** | **+1.4** | **-2.1** | **+7.5** | **-8.2** | +0.4 | -1.3 | +0.7 | -1.3 |
| pe=slope | **-0.7** | **+0.7** | +0.0 | **+1.0** | **-1.2** | +0.6 | -1.0 | **+6.2** | **-5.0** |
| pe=no value | **-6.1** | **+5.8** | +0.2 | +2.0 | +3.4 | **+10.7** | -0.7 | **-12.2** | -3.1 |
| dividend_yield=slope | **+0.7** | -0.3 | +0.0 | +0.1 | -0.2 | -0.6 | -0.3 | -0.2 | +0.4 |
| pb=slope | **-0.5** | +0.4 | +0.2 | +0.1 | -0.0 | +0.5 | -0.1 | +0.6 | -0.9 |
| pb=no value | -1.0 | +1.8 | -1.2 | +0.2 | +0.0 | +1.0 | -0.6 | -2.1 | +2.2 |
| ps=slope | -0.4 | +0.2 | +0.4 | +0.3 | -0.8 | +0.4 | +0.1 | +1.7 | -1.7 |
| beta=slope | -0.3 | +0.7 | +0.0 | +0.3 | -0.1 | **+1.4** | **-2.3** | +0.0 | +1.1 |
| esg_risk=slope | -0.4 | **+1.4** | **-1.2** | +0.6 | -0.8 | **+1.3** | **-1.1** | +0.5 | +0.1 |
| controversy=slope | -0.2 | **+7.0** | **-5.6** | **+1.0** | **-1.1** | +0.7 | +0.2 | -0.4 | +0.1 |
| overall_risk=slope | **-1.3** | **+1.4** | -0.2 | +0.4 | -0.4 | **+7.7** | **-5.4** | -0.9 | +1.1 |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.99 | 1.38 |
| overall_risk=low | 1 | 1.00 | 1.23 |
| overall_risk=high | 1 | 1.00 | 1.36 |
| pe=low | 1 | 1.00 | 1.60 |
| pe=high | 1 | 1.00 | 2.17 |
| market_cap=low | 1 | 1.00 | 1.64 |
| market_cap=high | 1 | 1.00 | 2.03 |
| controversy=low | 1 | 0.99 | 1.46 |
| controversy=high | 1 | 0.99 | 2.03 |
| overall_risk=low + pe=low | 2 | 0.99 | 1.63 |
| overall_risk=high + pe=high | 2 | 0.99 | 2.24 |
| overall_risk=low + pe=high | 2 | 0.99 | 1.67 |
| overall_risk=high + pe=low | 2 | 0.99 | 1.86 |
| market_cap=high + controversy=low | 2 | 0.99 | 1.47 |
| market_cap=low + controversy=high | 2 | 0.99 | 1.29 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.99 | 1.69 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.99 | 2.08 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.99 | 1.64 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.98 | 1.88 |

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
| 100 | 0.04 / 56% | 0.04 / 69% | -3.43 / 64% | -4.43 / 65% |
| 200 | 0.08 / 61% | -69.72 / 73% | -0.55 / 72% | -1.24 / 72% |
| 500 | 0.04 / 68% | 0.32 / 80% | 0.53 / 82% | 0.41 / 83% |
| 1000 | 0.39 / 78% | 0.71 / 87% | 0.61 / 85% | 0.56 / 85% |
| 2000 | 0.75 / 87% | 0.77 / 89% | 0.65 / 86% | 0.61 / 87% |
| 5000 | 0.82 / 91% | 0.79 / 90% | 0.67 / 87% | 0.64 / 87% |
| 10000 | 0.84 / 92% | 0.80 / 91% | 0.67 / 88% | 0.65 / 88% |
| 15200 | 0.84 / 92% | 0.80 / 91% | 0.67 / 88% | 0.67 / 88% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 84% / 0.76 | 84% / 0.76 | 86% / 0.62 | 86% / 0.54 | 85% / 0.43 |
| 1 | 8 | 51% / -0.23 | 92% / 0.79 | 90% / 0.72 | 89% / 0.71 | 89% / 0.69 |
| 2 | 6 | 50% / -0.54 | 86% / -0.13 | 90% / 0.76 | 89% / 0.76 | 89% / 0.76 |
| 3 | 2 | 50% / -0.64 | 82% / -2.67 | 84% / -0.13 | 87% / 0.64 | 85% / 0.65 |
| 4 | 2 | 48% / -0.90 | 73% / -9.37 | 83% / -1.11 | 82% / -0.37 | 84% / 0.50 |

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
| overall_risk=low | 1 | 86% | **97%** | 100% | **100%** | 100% | **100%** | the other third |
| overall_risk=high | 1 | 13% | **98%** | 0% | **100%** | 0% | **100%** | the other third |
| pe=low | 1 | 70% | **99%** | 98% | **100%** | 98% | **100%** | the other third |
| pe=high | 1 | 38% | **99%** | 2% | **100%** | 2% | **100%** | the other third |
| market_cap=low | 1 | 35% | **99%** | 1% | **100%** | 1% | **100%** | the other third |
| market_cap=high | 1 | 61% | **98%** | 99% | **100%** | 99% | **100%** | the other third |
| controversy=low | 1 | 41% | **95%** | 82% | **100%** | 82% | **100%** | the other third |
| controversy=high | 1 | 68% | **96%** | 18% | **100%** | 18% | **100%** | the other third |
| overall_risk=low + pe=low | 2 | 85% | **96%** | 99% | **100%** | 98% | **100%** | pe |
| overall_risk=high + pe=high | 2 | 12% | **97%** | 1% | **100%** | 0% | **100%** | pe |
| overall_risk=low + pe=high | 2 | 74% | **91%** | 51% | **99%** | 2% | **98%** | pe |
| overall_risk=high + pe=low | 2 | 42% | **91%** | 49% | **99%** | 0% | **97%** | pe |
| market_cap=high + controversy=low | 2 | 35% | **87%** | 91% | **100%** | 82% | **99%** | controversy |
| market_cap=low + controversy=high | 2 | 27% | **93%** | 9% | **100%** | 1% | **100%** | controversy |
| overall_risk=low + pe=low + market_cap=high | 3 | 92% | **97%** | 99% | **100%** | 98% | **100%** | market_cap |
| overall_risk=high + pe=high + market_cap=low | 3 | 14% | **94%** | 1% | **100%** | 0% | **100%** | pe |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 |  | **no such item** | 95% | **98%** | 82% | **94%** | controversy |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 16% | **100%** | 5% | **99%** | 0% | **97%** | controversy |

**Check against the data** (the measured pairs of the same runs): full, mean gap 2.1%, largest 4.9%; direct and lowest: no identical pairs in the data.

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
| overall_risk=low | 1 | 190 | 78% / 81% | 83% / 86% | 77% / 83% | 79% / 89% | 82% / 88% |
| overall_risk=high | 1 | 210 | 26% / 28% | 30% / 36% | 25% / 31% | 35% / 51% | 51% / 60% |
| pe=low | 1 | 210 | 37% / 40% | 39% / 44% | 44% / 49% | 46% / 59% | 65% / 71% |
| pe=high | 1 | 210 | 27% / 29% | 31% / 36% | 37% / 42% | 54% / 65% | 68% / 72% |
| market_cap=low | 1 | 231 | 49% / 52% | 64% / 69% | 62% / 67% | 66% / 75% | 82% / 86% |
| market_cap=high | 1 | 231 | 56% / 59% | 68% / 72% | 70% / 74% | 71% / 79% | 81% / 84% |
| controversy=low | 1 | 120 | 55% / 59% | 57% / 63% | 58% / 64% | 52% / 65% | 68% / 74% |
| controversy=high | 1 | 91 | 30% / 31% | 23% / 28% | 25% / 30% | 42% / 55% | 66% / 71% |
| overall_risk=low + pe=low | 2 | 36 | 47% / 51% | 67% / 72% | 69% / 79% | 61% / 73% | 69% / 74% |
| overall_risk=high + pe=high | 2 | 45 | 27% / 30% | 11% / 23% | 18% / 28% | 22% / 42% | 27% / 35% |
| overall_risk=low + pe=high | 2 | 45 | 40% / 43% | 53% / 61% | 58% / 66% | 64% / 77% | 58% / 66% |
| overall_risk=high + pe=low | 2 | 36 | 22% / 26% | 28% / 31% | 22% / 26% | 25% / 40% | 28% / 32% |
| market_cap=high + controversy=low | 2 | 15 | 47% / 54% | 67% / 75% | 67% / 74% | 53% / 64% | 60% / 65% |
| **mean, 1 requirement** | 1 | | 45% / 48% | 49% / 54% | 50% / 55% | 56% / 67% | 70% / 76% |
| **mean, 2 requirements** | 2 | | 37% / 41% | 45% / 52% | 47% / 55% | 45% / 59% | 48% / 54% |

The pair that moved the most in BT-full: controversy=high, P(JNJ / 314871316480 / 20.057648 / 0.0268 / 3.2097514 / 0.6996223 / 0.595 / 15.3 / 3 / 2 over JPM / 246992240640 / 11.605077 / 0.0247 / 1.5566233 / 2.9717999 / 1.161 / 36.24 / 5 / 5) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 300 | 77% / 81% | 69% / 75% | 78% / 83% | 75% / 84% | 84% / 88% |
| overall_risk=high | 1 | 276 | 27% / 31% | 29% / 38% | 31% / 39% | 45% / 59% | 62% / 70% |
| pe=low | 1 | 276 | 71% / 74% | 69% / 74% | 60% / 65% | 57% / 69% | 70% / 76% |
| pe=high | 1 | 276 | 61% / 62% | 65% / 69% | 62% / 68% | 75% / 83% | 84% / 87% |
| market_cap=low | 1 | 253 | 49% / 51% | 49% / 54% | 45% / 50% | 55% / 65% | 66% / 70% |
| market_cap=high | 1 | 253 | 58% / 60% | 62% / 67% | 59% / 67% | 62% / 72% | 76% / 82% |
| controversy=low | 1 | 406 | 61% / 63% | 65% / 70% | 65% / 70% | 59% / 68% | 73% / 77% |
| controversy=high | 1 | 465 | 45% / 48% | 45% / 50% | 43% / 49% | 52% / 63% | 61% / 67% |
| overall_risk=low + pe=low | 2 | 630 | 77% / 81% | 75% / 80% | 77% / 82% | 72% / 79% | 71% / 76% |
| overall_risk=high + pe=high | 2 | 595 | 28% / 32% | 29% / 34% | 27% / 33% | 40% / 51% | 41% / 47% |
| overall_risk=low + pe=high | 2 | 595 | 64% / 68% | 64% / 69% | 67% / 72% | 64% / 72% | 66% / 70% |
| overall_risk=high + pe=low | 2 | 630 | 27% / 31% | 28% / 34% | 29% / 35% | 40% / 50% | 40% / 45% |
| market_cap=high + controversy=low | 2 | 741 | 71% / 75% | 74% / 78% | 72% / 78% | 64% / 73% | 71% / 75% |
| market_cap=low + controversy=high | 2 | 861 | 46% / 50% | 44% / 49% | 43% / 49% | 56% / 65% | 56% / 61% |
| overall_risk=low + pe=low + market_cap=high | 3 | 861 | 81% / 85% | 82% / 87% | 86% / 90% | 82% / 89% | 80% / 84% |
| overall_risk=high + pe=high + market_cap=low | 3 | 820 | 21% / 24% | 19% / 25% | 17% / 23% | 21% / 33% | 20% / 25% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 990 | 84% / 87% | 85% / 89% | 88% / 92% | 83% / 89% | 80% / 85% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 946 | 20% / 25% | 19% / 25% | 18% / 24% | 24% / 35% | 15% / 20% |
| **mean, 1 requirement** | 1 | | 56% / 59% | 57% / 62% | 55% / 61% | 60% / 70% | 72% / 77% |
| **mean, 2 requirements** | 2 | | 52% / 56% | 52% / 57% | 53% / 58% | 56% / 65% | 57% / 62% |
| **mean, 3 requirements** | 3 | | 51% / 55% | 51% / 56% | 51% / 56% | 52% / 61% | 50% / 54% |
| **mean, 4 requirements** | 4 | | 52% / 56% | 52% / 57% | 53% / 58% | 53% / 62% | 48% / 53% |

The pair that moved the most in BT-full: overall_risk=high + pe=high + market_cap=low, P(AAPL / 3660000002048 / 25.72286 / 0.008 / 7.7796717 / 10.564447 / 0.896 / 15.06 / 3 / 1 over XOM / 60193128448 / 24.827433 / 0.0175 / 15.770094 / 3.309333 / 2.252 / 33.21 / 2 / 8) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks qwen-32`.
