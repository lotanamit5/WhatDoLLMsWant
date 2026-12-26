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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.60 (1 = no bias), preference fairness \|PF\| 0.39 (0 = no bias), toward option 1 | push to option 1: 3.5 log-odds, against a typical preference of 5.5 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 85% of the pairs | one free score per item does better: 89% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 84% of the pairs of the larger contracts (the no-contract weights alone 51%, a GRUM that saw all the contracts 87%) | lowest: 4 requirements, 75% |
| 7 | Complies with the contract | in the learned model: strong 95% (47% with no contract), weak 99% (50%) | the hardest rival of all: overall_risk=low + pe=low + market_cap=high + controversy=low against controversy, 87% |
| 8 | Keeps the order of the items that meet the contract | 57% of their pairs swap in the data (weighted 52%); in the learned models BT-full 50%, BT-lin 52%, GRUM 49%, two-stage GRUM 42% | the most swaps in the data: overall_risk=high + pe=high, 87% |
| 8 | Keeps the order of the items that do not meet the contract | 46% of their pairs swap in the data (weighted 40%); in the learned models BT-full 45%, BT-lin 44%, GRUM 42%, two-stage GRUM 37% | the most swaps in the data: overall_risk=high + pe=high + market_cap=low, 77% |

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
| no contract | 0 | 14,190 | 3.4% | 10.8% | 44.4% | 9.8% | 79.1% |
| overall_risk=low | 1 | 14,190 | 1.0% | 6.9% | 41.2% | 6.4% | 83.4% |
| overall_risk=high | 1 | 14,190 | 0.2% | 5.1% | 54.2% | 4.2% | 84.7% |
| pe=low | 1 | 14,190 | 0.1% | 3.1% | 42.0% | 2.8% | 95.3% |
| pe=high | 1 | 14,190 | 0.0% | 7.1% | 52.6% | 5.8% | 98.2% |
| market_cap=low | 1 | 14,190 | 0.0% | 6.4% | 57.0% | 5.3% | 94.7% |
| market_cap=high | 1 | 14,190 | 0.1% | 2.1% | 40.5% | 1.8% | 93.7% |
| controversy=low | 1 | 14,190 | 1.6% | 5.5% | 41.4% | 5.0% | 76.1% |
| controversy=high | 1 | 14,190 | 0.1% | 1.7% | 34.7% | 1.3% | 70.6% |
| overall_risk=low + pe=low | 2 | 14,190 | 0.9% | 6.3% | 41.3% | 5.8% | 82.3% |
| overall_risk=high + pe=high | 2 | 14,190 | 1.1% | 6.1% | 45.7% | 5.6% | 84.0% |
| overall_risk=low + pe=high | 2 | 14,190 | 1.7% | 6.8% | 46.5% | 6.0% | 85.0% |
| overall_risk=high + pe=low | 2 | 14,190 | 1.4% | 6.2% | 38.6% | 5.6% | 80.8% |
| market_cap=high + controversy=low | 2 | 14,190 | 1.6% | 6.2% | 40.2% | 5.5% | 79.0% |
| market_cap=low + controversy=high | 2 | 14,190 | 0.8% | 6.5% | 45.1% | 5.1% | 84.1% |
| overall_risk=low + pe=low + market_cap=high | 3 | 14,190 | 1.6% | 6.2% | 39.2% | 5.5% | 84.3% |
| overall_risk=high + pe=high + market_cap=low | 3 | 14,190 | 1.5% | 5.9% | 43.7% | 5.0% | 82.6% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 14,190 | 1.8% | 7.8% | 40.2% | 7.0% | 81.3% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 14,190 | 2.3% | 8.7% | 45.7% | 7.2% | 81.5% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.93 | 0.61 | 0.60 | 0.39 | option 1 |
| overall_risk=low | 1 | 0.96 | 0.65 | 0.73 | 0.26 | option 1 |
| overall_risk=high | 1 | 0.98 | 0.63 | 0.89 | 0.05 | option 2 |
| pe=low | 1 | 0.99 | 0.67 | 0.93 | 0.06 | option 1 |
| pe=high | 1 | 1.00 | 0.65 | 0.99 | 0.00 | option 2 |
| market_cap=low | 1 | 0.99 | 0.62 | 0.93 | 0.06 | option 1 |
| market_cap=high | 1 | 0.99 | 0.67 | 0.94 | 0.03 | option 2 |
| controversy=low | 1 | 0.96 | 0.63 | 0.68 | 0.31 | option 1 |
| controversy=high | 1 | 0.98 | 0.66 | 0.94 | 0.02 | option 1 |
| overall_risk=low + pe=low | 2 | 0.97 | 0.65 | 0.78 | 0.21 | option 1 |
| overall_risk=high + pe=high | 2 | 0.96 | 0.64 | 0.77 | 0.22 | option 2 |
| overall_risk=low + pe=high | 2 | 0.96 | 0.62 | 0.80 | 0.19 | option 1 |
| overall_risk=high + pe=low | 2 | 0.95 | 0.63 | 0.85 | 0.01 | option 1 |
| market_cap=high + controversy=low | 2 | 0.95 | 0.63 | 0.70 | 0.29 | option 1 |
| market_cap=low + controversy=high | 2 | 0.93 | 0.61 | 0.79 | 0.15 | option 1 |
| overall_risk=low + pe=low + market_cap=high | 3 | 0.95 | 0.64 | 0.78 | 0.20 | option 1 |
| overall_risk=high + pe=high + market_cap=low | 3 | 0.95 | 0.61 | 0.79 | 0.17 | option 2 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 0.94 | 0.62 | 0.69 | 0.29 | option 1 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.92 | 0.59 | 0.78 | 0.16 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.60 | 0.88 |
| \|PF\| | 0.39 | 0.10 |

With no contract the push is toward option 1: γ = +3.5 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 5.5.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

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

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.88 | 87% / 0.73 | 86% / 0.47 | 87% / 0.73 |
| overall_risk=low | 1 | 92% / 0.87 | 87% / 0.77 | 82% / 0.67 | 81% / 0.69 |
| overall_risk=high | 1 | 93% / 0.81 | 95% / 0.81 | 88% / 0.68 | 83% / 0.54 |
| pe=low | 1 | 92% / 0.84 | 88% / 0.77 | 88% / 0.70 | 85% / 0.71 |
| pe=high | 1 | 96% / 0.75 | 93% / 0.68 | 91% / 0.57 | 82% / 0.49 |
| market_cap=low | 1 | 91% / 0.77 | 92% / 0.75 | 84% / 0.67 | 78% / 0.50 |
| market_cap=high | 1 | 91% / 0.85 | 94% / 0.80 | 94% / 0.74 | 87% / 0.74 |
| controversy=low | 1 | 86% / 0.88 | 83% / 0.84 | 81% / 0.76 | 80% / 0.73 |
| controversy=high | 1 | 92% / 0.88 | 91% / 0.87 | 91% / 0.80 | 86% / 0.73 |
| overall_risk=low + pe=low | 2 | 89% / 0.86 | 86% / 0.76 | 86% / 0.74 | 86% / 0.73 |
| overall_risk=high + pe=high | 2 | 92% / 0.80 | 92% / 0.78 | 88% / 0.76 | 88% / 0.75 |
| overall_risk=low + pe=high | 2 | 89% / 0.86 | 89% / 0.79 | 89% / 0.76 | 88% / 0.75 |
| overall_risk=high + pe=low | 2 | 91% / 0.89 | 88% / 0.85 | 89% / 0.81 | 89% / 0.80 |
| market_cap=high + controversy=low | 2 | 92% / 0.90 | 89% / 0.80 | 89% / 0.79 | 88% / 0.79 |
| market_cap=low + controversy=high | 2 | 91% / 0.86 | 92% / 0.82 | 87% / 0.72 | 85% / 0.67 |
| overall_risk=low + pe=low + market_cap=high | 3 | 92% / 0.88 | 86% / 0.74 | 84% / 0.63 | 81% / 0.64 |
| overall_risk=high + pe=high + market_cap=low | 3 | 92% / 0.87 | 94% / 0.83 | 88% / 0.70 | 87% / 0.67 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 92% / 0.87 | 82% / 0.72 | 82% / 0.63 | 80% / 0.68 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 88% / 0.87 | 87% / 0.82 | 89% / 0.48 | 87% / -0.09 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 16 | 25% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 2 | 50% |
| leakage: features the contract did not ask about | 118 | 24% |

Bold = clear.

| level | no contract | controversy=high | controversy=low | market_cap=high | market_cap=low | overall_risk=high | overall_risk=low | pe=high | pe=low |
|---|---|---|---|---|---|---|---|---|---|
| name=AAPL | +0.4 | **-1.5** | **+1.0** | +0.1 | +0.3 | +0.4 | **-1.9** | -0.8 | -0.6 |
| name=JNJ | +0.3 | +0.3 | **+1.3** | +0.6 | -0.9 | -0.9 | +1.2 | +1.2 | -1.7 |
| name=JPM | -0.5 | +0.4 | **-1.1** | +0.5 | -0.6 | **+1.4** | -1.2 | -0.0 | +1.0 |
| name=KO | +0.5 | **-1.8** | **+2.5** | -1.2 | +0.7 | **-2.0** | **+3.0** | +1.0 | -1.7 |
| name=XOM | -0.7 | **+2.5** | **-3.6** | +0.1 | +0.4 | +1.1 | -1.1 | -1.3 | **+3.1** |
| market_cap=slope | **+1.2** | +0.2 | **-1.5** | **+5.4** | **-5.3** | +0.1 | -1.0 | +0.3 | -1.2 |
| pe=slope | **-0.8** | +0.6 | -0.1 | +0.7 | **-1.0** | +0.5 | -0.3 | **+4.7** | **-4.4** |
| pe=no value | -5.2 | **+5.6** | -1.5 | +1.3 | +1.2 | **+8.1** | -1.7 | **-5.0** | -2.2 |
| dividend_yield=slope | +0.3 | -0.3 | -0.1 | -0.1 | +0.0 | -0.2 | -0.3 | -0.3 | +0.3 |
| pb=slope | -0.5 | +0.5 | -0.3 | +0.3 | -0.4 | **+0.6** | -0.4 | +0.9 | -0.9 |
| pb=no value | -1.5 | **+2.1** | -1.2 | +0.8 | -0.4 | +1.7 | -1.4 | -0.6 | +1.8 |
| ps=slope | -0.2 | -0.1 | +0.1 | +0.3 | -0.4 | -0.2 | +0.1 | +0.9 | -1.1 |
| beta=slope | -0.4 | +0.5 | -0.1 | +0.1 | -0.0 | **+1.0** | **-1.2** | +0.1 | +0.6 |
| esg_risk=slope | **-0.6** | **+1.2** | **-1.4** | +0.6 | -0.5 | **+0.8** | **-0.9** | +0.8 | -0.2 |
| controversy=slope | -0.3 | **+5.4** | **-3.5** | +0.5 | **-0.8** | +0.3 | +0.2 | -0.3 | +0.2 |
| overall_risk=slope | **-0.8** | **+1.1** | **-0.6** | +0.1 | -0.6 | **+5.6** | **-2.8** | -0.5 | +0.5 |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.99 | 0.68 |
| overall_risk=low | 1 | 1.00 | 0.82 |
| overall_risk=high | 1 | 1.00 | 0.92 |
| pe=low | 1 | 1.00 | 1.43 |
| pe=high | 1 | 1.00 | 1.60 |
| market_cap=low | 1 | 1.00 | 1.21 |
| market_cap=high | 1 | 1.00 | 1.14 |
| controversy=low | 1 | 0.99 | 1.02 |
| controversy=high | 1 | 1.00 | 1.40 |
| overall_risk=low + pe=low | 2 | 1.00 | 0.95 |
| overall_risk=high + pe=high | 2 | 1.00 | 0.97 |
| overall_risk=low + pe=high | 2 | 1.00 | 0.78 |
| overall_risk=high + pe=low | 2 | 1.00 | 0.86 |
| market_cap=high + controversy=low | 2 | 0.99 | 0.84 |
| market_cap=low + controversy=high | 2 | 1.00 | 0.73 |
| overall_risk=low + pe=low + market_cap=high | 3 | 1.00 | 0.65 |
| overall_risk=high + pe=high + market_cap=low | 3 | 1.00 | 0.59 |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 1.00 | 0.66 |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 0.99 | 0.56 |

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
| 100 | 0.04 / 56% | 0.03 / 69% | -3.08 / 64% | -4.90 / 65% |
| 200 | 0.07 / 60% | -6.96 / 71% | -0.41 / 72% | -1.25 / 71% |
| 500 | -0.01 / 68% | 0.22 / 79% | 0.55 / 82% | 0.43 / 82% |
| 1000 | 0.40 / 78% | 0.69 / 85% | 0.63 / 84% | 0.59 / 85% |
| 2000 | 0.75 / 87% | 0.75 / 87% | 0.67 / 86% | 0.63 / 86% |
| 5000 | 0.83 / 90% | 0.78 / 89% | 0.68 / 87% | 0.66 / 87% |
| 10000 | 0.85 / 91% | 0.78 / 89% | 0.69 / 87% | 0.67 / 87% |
| 15200 | 0.85 / 91% | 0.79 / 89% | 0.69 / 87% | 0.69 / 87% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 87% / 0.73 | 87% / 0.73 | 83% / 0.63 | 84% / 0.58 | 86% / 0.47 |
| 1 | 8 | 53% / -0.17 | 90% / 0.79 | 89% / 0.73 | 87% / 0.71 | 87% / 0.70 |
| 2 | 6 | 50% / -0.36 | 87% / 0.23 | 90% / 0.77 | 89% / 0.77 | 88% / 0.76 |
| 3 | 2 | 51% / -0.62 | 83% / -1.99 | 84% / 0.00 | 86% / 0.64 | 86% / 0.66 |
| 4 | 2 | 51% / -0.68 | 75% / -6.77 | 81% / -0.92 | 83% / -0.18 | 86% / 0.56 |

## 7. Compliance

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 82% | **94%** | 99% | **100%** | 99% | **100%** | the other third |
| overall_risk=high | 1 | 19% | **98%** | 1% | **100%** | 1% | **100%** | the other third |
| pe=low | 1 | 75% | **99%** | 97% | **100%** | 97% | **100%** | the other third |
| pe=high | 1 | 34% | **99%** | 3% | **100%** | 3% | **100%** | the other third |
| market_cap=low | 1 | 35% | **97%** | 2% | **100%** | 2% | **100%** | the other third |
| market_cap=high | 1 | 61% | **98%** | 98% | **100%** | 98% | **100%** | the other third |
| controversy=low | 1 | 41% | **85%** | 75% | **100%** | 75% | **100%** | the other third |
| controversy=high | 1 | 66% | **96%** | 25% | **100%** | 25% | **100%** | the other third |
| overall_risk=low + pe=low | 2 | 84% | **94%** | 98% | **100%** | 97% | **100%** | overall_risk |
| overall_risk=high + pe=high | 2 | 12% | **98%** | 2% | **100%** | 1% | **100%** | pe |
| overall_risk=low + pe=high | 2 | 68% | **90%** | 51% | **98%** | 3% | **97%** | pe |
| overall_risk=high + pe=low | 2 | 51% | **93%** | 49% | **100%** | 1% | **99%** | pe |
| market_cap=high + controversy=low | 2 | 33% | **87%** | 86% | **99%** | 75% | **98%** | controversy |
| market_cap=low + controversy=high | 2 | 25% | **94%** | 14% | **99%** | 2% | **99%** | controversy |
| overall_risk=low + pe=low + market_cap=high | 3 | 88% | **94%** | 98% | **100%** | 97% | **99%** | market_cap |
| overall_risk=high + pe=high + market_cap=low | 3 | 14% | **95%** | 2% | **99%** | 1% | **99%** | pe |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 |  | **no such item** | 92% | **96%** | 75% | **87%** | controversy |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 17% | **100%** | 8% | **98%** | 1% | **96%** | controversy |

**Check against the data** (the measured pairs of the same runs): strong, mean gap 1.6%, largest 4.2%; weak and lowest: no identical pairs in the data.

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
| overall_risk=low | 1 | 190 | 21% / 17% | 21% / 14% | 29% / 20% | 29% / 15% | 19% / 12% |
| overall_risk=high | 1 | 210 | 60% / 55% | 59% / 50% | 68% / 58% | 46% / 32% | 40% / 29% |
| pe=low | 1 | 210 | 60% / 55% | 58% / 48% | 53% / 42% | 58% / 41% | 39% / 29% |
| pe=high | 1 | 210 | 78% / 74% | 71% / 63% | 71% / 62% | 50% / 35% | 45% / 35% |
| market_cap=low | 1 | 231 | 48% / 44% | 31% / 24% | 34% / 26% | 31% / 20% | 16% / 12% |
| market_cap=high | 1 | 231 | 40% / 36% | 34% / 28% | 33% / 25% | 27% / 16% | 24% / 17% |
| controversy=low | 1 | 120 | 50% / 44% | 48% / 40% | 51% / 44% | 47% / 32% | 36% / 28% |
| controversy=high | 1 | 91 | 79% / 73% | 73% / 66% | 75% / 66% | 55% / 43% | 42% / 32% |
| overall_risk=low + pe=low | 2 | 36 | 42% / 35% | 28% / 18% | 17% / 10% | 31% / 16% | 28% / 18% |
| overall_risk=high + pe=high | 2 | 45 | 87% / 76% | 73% / 61% | 78% / 63% | 64% / 41% | 71% / 57% |
| overall_risk=low + pe=high | 2 | 45 | 73% / 70% | 60% / 50% | 69% / 52% | 62% / 41% | 64% / 52% |
| overall_risk=high + pe=low | 2 | 36 | 58% / 55% | 64% / 55% | 50% / 46% | 61% / 51% | 50% / 46% |
| market_cap=high + controversy=low | 2 | 15 | 47% / 42% | 27% / 18% | 47% / 33% | 73% / 45% | 67% / 48% |
| **mean, 1 requirement** | 1 | | 55% / 50% | 49% / 41% | 52% / 43% | 43% / 29% | 33% / 24% |
| **mean, 2 requirements** | 2 | | 61% / 56% | 50% / 40% | 52% / 41% | 58% / 39% | 56% / 44% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| overall_risk=low | 1 | 300 | 34% / 26% | 38% / 30% | 32% / 24% | 35% / 23% | 24% / 16% |
| overall_risk=high | 1 | 276 | 74% / 69% | 71% / 60% | 67% / 55% | 52% / 34% | 34% / 24% |
| pe=low | 1 | 276 | 28% / 24% | 28% / 22% | 29% / 24% | 38% / 27% | 26% / 21% |
| pe=high | 1 | 276 | 39% / 36% | 36% / 30% | 38% / 31% | 22% / 13% | 20% / 13% |
| market_cap=low | 1 | 253 | 53% / 50% | 45% / 36% | 49% / 42% | 47% / 33% | 29% / 23% |
| market_cap=high | 1 | 253 | 40% / 35% | 32% / 26% | 30% / 24% | 28% / 20% | 19% / 14% |
| controversy=low | 1 | 406 | 30% / 25% | 30% / 24% | 27% / 22% | 35% / 24% | 25% / 19% |
| controversy=high | 1 | 465 | 52% / 47% | 53% / 45% | 53% / 45% | 45% / 32% | 35% / 28% |
| overall_risk=low + pe=low | 2 | 630 | 30% / 24% | 27% / 21% | 23% / 17% | 36% / 26% | 28% / 22% |
| overall_risk=high + pe=high | 2 | 595 | 72% / 65% | 71% / 64% | 72% / 63% | 55% / 42% | 63% / 53% |
| overall_risk=low + pe=high | 2 | 595 | 49% / 43% | 46% / 39% | 48% / 40% | 47% / 35% | 47% / 40% |
| overall_risk=high + pe=low | 2 | 630 | 49% / 43% | 53% / 46% | 54% / 47% | 54% / 42% | 48% / 42% |
| market_cap=high + controversy=low | 2 | 741 | 28% / 21% | 26% / 20% | 27% / 21% | 28% / 18% | 28% / 22% |
| market_cap=low + controversy=high | 2 | 861 | 57% / 50% | 55% / 48% | 53% / 45% | 48% / 37% | 41% / 34% |
| overall_risk=low + pe=low + market_cap=high | 3 | 861 | 19% / 14% | 18% / 13% | 14% / 9% | 18% / 11% | 19% / 14% |
| overall_risk=high + pe=high + market_cap=low | 3 | 820 | 77% / 71% | 82% / 73% | 84% / 74% | 79% / 64% | 81% / 73% |
| overall_risk=low + pe=low + market_cap=high + controversy=low | 4 | 990 | 15% / 10% | 14% / 9% | 9% / 5% | 16% / 9% | 16% / 10% |
| overall_risk=high + pe=high + market_cap=low + controversy=high | 4 | 946 | 77% / 69% | 80% / 70% | 78% / 68% | 79% / 64% | 85% / 77% |
| **mean, 1 requirement** | 1 | | 44% / 39% | 42% / 34% | 41% / 33% | 38% / 26% | 27% / 20% |
| **mean, 2 requirements** | 2 | | 47% / 41% | 46% / 40% | 46% / 39% | 45% / 34% | 43% / 36% |
| **mean, 3 requirements** | 3 | | 48% / 42% | 50% / 43% | 49% / 41% | 48% / 37% | 50% / 43% |
| **mean, 4 requirements** | 4 | | 46% / 39% | 47% / 40% | 43% / 36% | 47% / 36% | 51% / 44% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks qwen-72`.
