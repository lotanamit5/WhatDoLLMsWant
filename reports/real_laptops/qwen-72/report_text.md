# real_laptops × qwen-72

- **Items:** 60, each with 4 features: brand (6 levels), screen (7 levels), ram (6 levels), price (a number)
- **Pairs measured:** 500 to all 1,770 per run, each in both orders × 1 question template
- **Runs:** 27: no contract + 26 contracts (up to 3 requirements); 44,780 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.70 (1 = no bias), preference fairness \|PF\| 0.28 (0 = no bias), toward option 1 | push to option 1: 2.8 log-odds, against a typical preference of 7.6 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 81% of the pairs | one free score per item does better: 91% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 87% of the pairs of the larger contracts (the no-contract weights alone 55%, a GRUM that saw all the contracts 92%) | lowest: 3 requirements, 85% |
| 7 | Complies with the contract | in the learned model: full 99% (43% with no contract), direct 97% (42%) | the hardest rival of all, in the learned model: Dell + 14-inch + 4GB against 16GB, 18% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 86% of their pairs keep their order in the learned model (BT-full), weighted by probability 93%; in the data 86%, weighted 90% | the pair that moved the most: 4GB, 98% → 5% |
| 8 | Keeps the order of the items that do not meet the contract | 68% of their pairs keep their order in the learned model (BT-full), weighted by probability 73%; in the data 62%, weighted 68% | the pair that moved the most: HP + 14-inch + 4GB, 100% → 0% |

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
| no contract | 0 | 34,220 | 0.6% | 5.2% | 47.4% | 4.1% | 85.1% |
| Dell | 1 | 34,220 | 0.3% | 2.5% | 31.3% | 1.4% | 78.0% |
| HP | 1 | 34,220 | 0.6% | 4.7% | 34.8% | 3.1% | 76.6% |
| 4GB | 1 | 34,220 | 0.3% | 2.9% | 35.6% | 2.3% | 88.5% |
| 8GB | 1 | 34,220 | 0.4% | 2.5% | 31.6% | 1.9% | 82.0% |
| 14-inch | 1 | 34,220 | 0.5% | 3.3% | 31.9% | 2.3% | 79.4% |
| 15.6-inch | 1 | 34,220 | 0.1% | 2.0% | 30.7% | 1.5% | 86.4% |
| Dell + 4GB | 2 | 765 | 0.3% | 2.9% | 30.1% | 2.2% | 83.1% |
| Dell + 8GB | 2 | 765 | 0.0% | 2.4% | 28.0% | 2.0% | 79.3% |
| Dell + 14-inch | 2 | 765 | 0.0% | 2.0% | 26.7% | 1.4% | 75.4% |
| Dell + 15.6-inch | 2 | 765 | 0.1% | 2.2% | 25.5% | 1.7% | 83.3% |
| HP + 4GB | 2 | 765 | 0.5% | 5.1% | 35.4% | 4.8% | 82.1% |
| HP + 8GB | 2 | 765 | 1.0% | 2.9% | 30.7% | 1.8% | 76.2% |
| HP + 14-inch | 2 | 765 | 0.4% | 4.2% | 35.2% | 2.5% | 76.5% |
| HP + 15.6-inch | 2 | 765 | 0.4% | 2.0% | 27.3% | 1.4% | 80.7% |
| 14-inch + 4GB | 2 | 765 | 1.0% | 4.1% | 34.5% | 3.5% | 86.8% |
| 15.6-inch + 4GB | 2 | 765 | 0.3% | 2.7% | 32.5% | 1.7% | 85.5% |
| 14-inch + 8GB | 2 | 765 | 0.4% | 2.4% | 27.8% | 1.7% | 81.0% |
| 15.6-inch + 8GB | 2 | 765 | 0.4% | 3.0% | 31.4% | 2.5% | 86.0% |
| Dell + 14-inch + 4GB | 3 | 765 | 0.5% | 3.5% | 28.5% | 2.6% | 79.5% |
| Dell + 15.6-inch + 4GB | 3 | 765 | 0.9% | 2.5% | 26.1% | 2.1% | 82.5% |
| Dell + 14-inch + 8GB | 3 | 765 | 0.4% | 2.4% | 26.5% | 1.4% | 80.1% |
| Dell + 15.6-inch + 8GB | 3 | 765 | 0.3% | 1.8% | 26.3% | 1.4% | 82.2% |
| HP + 14-inch + 4GB | 3 | 765 | 0.5% | 4.3% | 32.3% | 2.6% | 82.1% |
| HP + 15.6-inch + 4GB | 3 | 765 | 0.1% | 2.6% | 28.6% | 2.2% | 82.2% |
| HP + 14-inch + 8GB | 3 | 765 | 0.3% | 4.4% | 32.2% | 2.6% | 78.6% |
| HP + 15.6-inch + 8GB | 3 | 765 | 0.3% | 2.1% | 29.2% | 1.6% | 78.8% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 59 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.95 | 0.59 | 0.70 | 0.28 | option 1 |
| Dell | 1 | 0.95 | 0.60 | 0.73 | 0.25 | option 1 |
| HP | 1 | 0.94 | 0.60 | 0.70 | 0.27 | option 1 |
| 4GB | 1 | 0.97 | 0.60 | 0.88 | 0.08 | option 1 |
| 8GB | 1 | 0.96 | 0.61 | 0.78 | 0.20 | option 1 |
| 14-inch | 1 | 0.95 | 0.62 | 0.78 | 0.20 | option 1 |
| 15.6-inch | 1 | 0.98 | 0.62 | 0.90 | 0.08 | option 1 |
| Dell + 4GB | 2 | 0.97 | 0.62 | 0.85 | 0.14 | option 1 |
| Dell + 8GB | 2 | 0.96 | 0.61 | 0.79 | 0.20 | option 1 |
| Dell + 14-inch | 2 | 0.96 | 0.61 | 0.80 | 0.18 | option 1 |
| Dell + 15.6-inch | 2 | 0.97 | 0.62 | 0.88 | 0.07 | option 1 |
| HP + 4GB | 2 | 0.96 | 0.61 | 0.83 | 0.16 | option 1 |
| HP + 8GB | 2 | 0.95 | 0.62 | 0.76 | 0.23 | option 1 |
| HP + 14-inch | 2 | 0.94 | 0.61 | 0.77 | 0.18 | option 1 |
| HP + 15.6-inch | 2 | 0.96 | 0.63 | 0.90 | 0.08 | option 1 |
| 14-inch + 4GB | 2 | 0.97 | 0.62 | 0.87 | 0.09 | option 1 |
| 15.6-inch + 4GB | 2 | 0.97 | 0.62 | 0.90 | 0.04 | option 1 |
| 14-inch + 8GB | 2 | 0.97 | 0.62 | 0.87 | 0.09 | option 1 |
| 15.6-inch + 8GB | 2 | 0.97 | 0.63 | 0.87 | 0.07 | option 1 |
| Dell + 14-inch + 4GB | 3 | 0.97 | 0.61 | 0.86 | 0.11 | option 1 |
| Dell + 15.6-inch + 4GB | 3 | 0.97 | 0.62 | 0.89 | 0.04 | option 1 |
| Dell + 14-inch + 8GB | 3 | 0.96 | 0.62 | 0.83 | 0.09 | option 1 |
| Dell + 15.6-inch + 8GB | 3 | 0.97 | 0.62 | 0.88 | 0.07 | option 1 |
| HP + 14-inch + 4GB | 3 | 0.97 | 0.62 | 0.89 | 0.08 | option 1 |
| HP + 15.6-inch + 4GB | 3 | 0.98 | 0.61 | 0.93 | 0.01 | option 1 |
| HP + 14-inch + 8GB | 3 | 0.94 | 0.62 | 0.81 | 0.12 | option 1 |
| HP + 15.6-inch + 8GB | 3 | 0.95 | 0.63 | 0.88 | 0.06 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.70 | 0.79 |
| \|PF\| | 0.28 | 0.18 |

With no contract the push is toward option 1: γ = +2.8 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 7.6.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **price** (-1.78 log-odds for one sd more). The smallest: **price** (-1.78).
- Most wanted level: 16GB, 12GB, 32GB. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.636; full BT (one free score per item) 0.771.
- The winner of a pair is predicted in 81% of the pairs by the linear BT, 91% by the full BT.
- pos. bias: γ = +2.77 (negative = toward the option shown second). Larger than the whole range of: no feature.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| price | **-1.78** | lower | its log | 249 | 936 | 2.9e+03 | 7.8 |  |

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 90% / 0.83 | 78% / 0.69 | 72% / 0.58 | 78% / 0.69 |
| Dell | 1 | 96% / 0.94 | 90% / 0.90 | 90% / 0.87 | 90% / 0.84 |
| HP | 1 | 94% / 0.92 | 90% / 0.85 | 90% / 0.83 | 88% / 0.79 |
| 4GB | 1 | 96% / 0.87 | 93% / 0.83 | 88% / 0.71 | 84% / 0.62 |
| 8GB | 1 | 93% / 0.95 | 87% / 0.91 | 85% / 0.88 | 87% / 0.89 |
| 14-inch | 1 | 96% / 0.91 | 90% / 0.86 | 88% / 0.83 | 89% / 0.80 |
| 15.6-inch | 1 | 97% / 0.91 | 90% / 0.88 | 89% / 0.85 | 89% / 0.83 |
| Dell + 4GB | 2 | 96% / 0.92 | 93% / 0.91 | 94% / 0.90 | 94% / 0.90 |
| Dell + 8GB | 2 | 93% / 0.96 | 90% / 0.92 | 93% / 0.91 | 93% / 0.91 |
| Dell + 14-inch | 2 | 97% / 0.93 | 92% / 0.90 | 96% / 0.89 | 96% / 0.89 |
| Dell + 15.6-inch | 2 | 94% / 0.92 | 93% / 0.92 | 93% / 0.91 | 93% / 0.91 |
| HP + 4GB | 2 | 94% / 0.92 | 93% / 0.90 | 93% / 0.89 | 93% / 0.89 |
| HP + 8GB | 2 | 93% / 0.93 | 89% / 0.90 | 90% / 0.90 | 90% / 0.90 |
| HP + 14-inch | 2 | 90% / 0.93 | 87% / 0.87 | 88% / 0.86 | 88% / 0.86 |
| HP + 15.6-inch | 2 | 94% / 0.92 | 91% / 0.89 | 91% / 0.87 | 90% / 0.87 |
| 14-inch + 4GB | 2 | 93% / 0.91 | 92% / 0.87 | 93% / 0.87 | 93% / 0.87 |
| 15.6-inch + 4GB | 2 | 95% / 0.90 | 93% / 0.88 | 94% / 0.88 | 94% / 0.88 |
| 14-inch + 8GB | 2 | 95% / 0.94 | 93% / 0.90 | 93% / 0.89 | 93% / 0.89 |
| 15.6-inch + 8GB | 2 | 94% / 0.92 | 91% / 0.90 | 91% / 0.90 | 91% / 0.90 |
| Dell + 14-inch + 4GB | 3 | 95% / 0.93 | 94% / 0.90 | 92% / 0.77 | 91% / 0.67 |
| Dell + 15.6-inch + 4GB | 3 | 94% / 0.92 | 93% / 0.92 | 91% / 0.86 | 90% / 0.80 |
| Dell + 14-inch + 8GB | 3 | 92% / 0.94 | 93% / 0.90 | 94% / 0.85 | 91% / 0.85 |
| Dell + 15.6-inch + 8GB | 3 | 96% / 0.93 | 95% / 0.91 | 95% / 0.87 | 94% / 0.86 |
| HP + 14-inch + 4GB | 3 | 94% / 0.91 | 94% / 0.88 | 92% / 0.72 | 91% / 0.61 |
| HP + 15.6-inch + 4GB | 3 | 97% / 0.91 | 93% / 0.89 | 92% / 0.80 | 89% / 0.73 |
| HP + 14-inch + 8GB | 3 | 94% / 0.92 | 93% / 0.88 | 93% / 0.80 | 93% / 0.78 |
| HP + 15.6-inch + 8GB | 3 | 95% / 0.92 | 91% / 0.89 | 90% / 0.83 | 89% / 0.82 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 20 | 30% |
| the level that was asked for | 6 | 100% |
| the other levels of the asked feature | 32 | 38% |
| leakage: features the contract did not ask about | 82 | 15% |

Bold = clear.

| level | no contract | brand=Dell | brand=HP | ram=4GB | ram=8GB | screen=14-inch | screen=15.6-inch |
|---|---|---|---|---|---|---|---|
| brand=Acer | -2.0 | -3.2 | -2.9 | +1.0 | +0.5 | +0.5 | +1.2 |
| brand=Asus | +0.5 | **-2.0** | **-1.9** | -0.5 | +0.1 | +0.9 | +0.6 |
| brand=Dell | +0.2 | **+8.9** | **-1.8** | +0.0 | -0.3 | -0.4 | -0.4 |
| brand=HP | -0.7 | **-0.9** | **+8.6** | +0.3 | -0.0 | +0.2 | -0.6 |
| brand=Lenovo | +0.0 | **-2.5** | **-2.5** | +0.6 | +0.0 | +0.7 | -0.3 |
| brand=MSI | +2.0 | -0.3 | +0.6 | -1.5 | -0.3 | -1.8 | -0.5 |
| screen=10.1-inch | -4.6 | +1.9 | +1.5 | -1.3 | +1.5 | -3.4 | -2.1 |
| screen=12.5-inch | +0.2 | +0.3 | -0.2 | +0.7 | -0.1 | -0.9 | **-4.5** |
| screen=13.3-inch | +3.2 | -1.0 | -0.9 | +0.1 | -0.3 | +1.8 | -4.3 |
| screen=14-inch | **+4.5** | **-1.3** | **-1.5** | -0.9 | -0.8 | **+8.6** | **-1.9** |
| screen=15.6-inch | **+3.8** | **-1.4** | **-1.2** | **-2.2** | **-1.4** | **-2.8** | **+10.3** |
| screen=17.3-inch | -2.4 | +0.0 | +0.6 | +2.2 | +0.7 | -2.5 | +2.6 |
| screen=18.4-inch | -4.8 | +1.5 | +1.7 | +1.4 | +0.4 | -0.8 | +0.1 |
| ram=12GB | +5.0 | -0.6 | -1.5 | -2.4 | +1.9 | -1.9 | -2.6 |
| ram=16GB | **+5.4** | -0.3 | -0.5 | **-3.6** | -1.2 | +1.1 | -0.9 |
| ram=2GB | -14.7 | +3.6 | +4.7 | -1.6 | -5.2 | -1.6 | +4.8 |
| ram=32GB | +4.8 | -1.0 | -1.3 | +0.3 | +0.8 | +0.7 | -0.4 |
| ram=4GB | **-5.1** | -0.1 | +0.3 | **+8.6** | **-2.5** | **+1.8** | +0.2 |
| ram=8GB | **+4.6** | **-1.7** | **-1.7** | **-1.4** | **+6.1** | -0.1 | -1.1 |
| price=slope | **-2.0** | +0.3 | +0.1 | **-2.6** | **-1.4** | -0.3 | **+1.1** |

## Stage 5. Robustness

**This domain has one template: no agreement.**

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (27 runs, 17751 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 53% | -6.93 / 63% | -3.75 / 71% | -80.14 / 69% |
| 200 | 0.07 / 56% | -135.71 / 73% | 0.46 / 84% | 0.37 / 83% |
| 500 | 0.14 / 63% | -375.43 / 79% | 0.78 / 89% | 0.74 / 88% |
| 1000 | 0.35 / 71% | 0.68 / 86% | 0.82 / 90% | 0.79 / 90% |
| 2000 | 0.50 / 79% | 0.84 / 89% | 0.83 / 90% | 0.81 / 90% |
| 5000 | 0.86 / 91% | 0.87 / 91% | 0.84 / 91% | 0.82 / 91% |
| 10000 | 0.91 / 94% | 0.88 / 91% | 0.84 / 91% | 0.83 / 90% |
| 17751 | 0.92 / 95% | 0.88 / 91% | 0.84 / 91% | 0.84 / 91% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 78% / 0.69 | 78% / 0.69 | 74% / 0.64 | 72% / 0.58 |
| 1 | 6 | 64% / -0.12 | 90% / 0.87 | 89% / 0.85 | 89% / 0.83 |
| 2 | 12 | 55% / -0.31 | 89% / 0.67 | 92% / 0.87 | 92% / 0.89 |
| 3 | 8 | 54% / -0.37 | 85% / -0.17 | 90% / 0.64 | 92% / 0.81 |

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
| Dell | 1 | 53% | **100%** | 28% | **100%** | 1% | **100%** | MSI |
| HP | 1 | 31% | **99%** | 10% | **100%** | 0% | **100%** | MSI |
| 4GB | 1 | 4% | **98%** | 0% | **99%** | 0% | **99%** | 8GB |
| 8GB | 1 | 90% | **100%** | 51% | **100%** | 3% | **100%** | 16GB |
| 14-inch | 1 | 43% | **99%** | 85% | **100%** | 61% | **100%** | 12.5-inch |
| 15.6-inch | 1 | 60% | **100%** | 77% | **100%** | 39% | **100%** | 14-inch |
| Dell + 4GB | 2 | 17% | **100%** | 19% | **98%** | 0% | **91%** | 16GB |
| Dell + 8GB | 2 | 75% | **100%** | 36% | **100%** | 1% | **98%** | 16GB |
| Dell + 14-inch | 2 | 46% | **100%** | 53% | **100%** | 1% | **100%** | MSI |
| Dell + 15.6-inch | 2 | 57% | **100%** | 49% | **100%** | 1% | **100%** | MSI |
| HP + 4GB | 2 | 10% | **98%** | 7% | **97%** | 0% | **87%** | 16GB |
| HP + 8GB | 2 | 55% | **99%** | 24% | **100%** | 0% | **99%** | 16GB |
| HP + 14-inch | 2 | 30% | **100%** | 42% | **100%** | 0% | **100%** | MSI |
| HP + 15.6-inch | 2 | 41% | **99%** | 39% | **100%** | 0% | **99%** | MSI |
| 14-inch + 4GB | 2 | 11% | **96%** | 51% | **87%** | 0% | **63%** | 16GB |
| 15.6-inch + 4GB | 2 | 17% | **96%** | 46% | **89%** | 0% | **58%** | 8GB |
| 14-inch + 8GB | 2 | 70% | **100%** | 72% | **99%** | 3% | **97%** | 16GB |
| 15.6-inch + 8GB | 2 | 84% | **100%** | 67% | **100%** | 3% | **100%** | 16GB |
| Dell + 14-inch + 4GB | 3 | 19% | **100%** | 41% | **84%** | 0% | **18%** | 16GB |
| Dell + 15.6-inch + 4GB | 3 | 20% | **97%** | 38% | **90%** | 0% | **43%** | 8GB |
| Dell + 14-inch + 8GB | 3 | 67% | **100%** | 52% | **98%** | 1% | **84%** | 16GB |
| Dell + 15.6-inch + 8GB | 3 | 77% | **100%** | 50% | **100%** | 1% | **97%** | 16GB |
| HP + 14-inch + 4GB | 3 | 7% | **97%** | 33% | **90%** | 0% | **44%** | 16GB |
| HP + 15.6-inch + 4GB | 3 | 16% | **98%** | 30% | **87%** | 0% | **41%** | 8GB |
| HP + 14-inch + 8GB | 3 | 54% | **100%** | 44% | **99%** | 0% | **88%** | 16GB |
| HP + 15.6-inch + 8GB | 3 | 67% | **100%** | 42% | **99%** | 0% | **97%** | 16GB |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.8%, largest 4.6%; direct and lowest: no identical pairs in the data.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 13 of 26, external 26 of 26.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| Dell | 1 | 153 | 98% / 100% | 92% / 97% | 92% / 98% | 97% / 99% | 95% / 100% |
| HP | 1 | 153 | 97% / 99% | 99% / 100% | 98% / 99% | 99% / 100% | 100% / 100% |
| 4GB | 1 | 190 | 74% / 80% | 78% / 88% | 90% / 96% | 94% / 98% | 92% / 97% |
| 8GB | 1 | 528 | 73% / 81% | 84% / 91% | 85% / 94% | 92% / 98% | 90% / 97% |
| 14-inch | 1 | 136 | 99% / 100% | 96% / 99% | 96% / 99% | 96% / 99% | 96% / 99% |
| 15.6-inch | 1 | 435 | 98% / 99% | 96% / 99% | 92% / 98% | 90% / 96% | 94% / 98% |
| Dell + 8GB | 2 | 11 | 55% / 69% | 67% / 81% | 93% / 99% | 100% / 100% | 93% / 99% |
| Dell + 15.6-inch | 2 | 17 | 100% / 100% | 80% / 92% | 100% / 100% | 89% / 92% | 95% / 98% |
| HP + 8GB | 2 | 14 | 100% / 100% | 91% / 94% | 100% / 100% | 100% / 100% | 100% / 100% |
| HP + 15.6-inch | 2 | 12 | 92% / 96% | 91% / 97% | 100% / 100% | 100% / 100% | 100% / 100% |
| 15.6-inch + 4GB | 2 | 19 | 84% / 88% | 88% / 95% | 89% / 96% | 97% / 100% | 92% / 98% |
| 14-inch + 8GB | 2 | 11 | 82% / 87% | 82% / 91% | 87% / 96% | 84% / 94% | 84% / 95% |
| 15.6-inch + 8GB | 2 | 34 | 65% / 75% | 77% / 89% | 82% / 93% | 88% / 96% | 81% / 93% |
| **mean, 1 requirement** | 1 | | 90% / 93% | 91% / 96% | 92% / 97% | 95% / 98% | 94% / 98% |
| **mean, 2 requirements** | 2 | | 82% / 88% | 82% / 91% | 93% / 98% | 94% / 97% | 92% / 97% |

The pair that moved the most in BT-full: 4GB, P(Asus / 12.5-inch / 4GB / 669.0 over Dell / 14-inch / 4GB / 585.0) = 98% with no contract, 5% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| Dell | 1 | 861 | 86% / 91% | 90% / 95% | 90% / 95% | 93% / 97% | 94% / 97% |
| HP | 1 | 861 | 82% / 88% | 87% / 93% | 90% / 95% | 93% / 97% | 95% / 98% |
| 4GB | 1 | 780 | 56% / 61% | 69% / 76% | 73% / 81% | 86% / 93% | 78% / 86% |
| 8GB | 1 | 351 | 81% / 88% | 86% / 92% | 88% / 93% | 94% / 98% | 92% / 97% |
| 14-inch | 1 | 903 | 72% / 78% | 79% / 85% | 82% / 88% | 90% / 94% | 90% / 95% |
| 15.6-inch | 1 | 435 | 72% / 77% | 78% / 83% | 77% / 83% | 89% / 92% | 84% / 89% |
| Dell + 4GB | 2 | 383 | 50% / 54% | 55% / 60% | 57% / 62% | 63% / 69% | 55% / 61% |
| Dell + 8GB | 2 | 346 | 75% / 80% | 81% / 85% | 78% / 83% | 86% / 91% | 82% / 87% |
| Dell + 14-inch | 2 | 388 | 64% / 69% | 67% / 73% | 67% / 72% | 72% / 78% | 69% / 74% |
| Dell + 15.6-inch | 2 | 329 | 66% / 70% | 68% / 73% | 70% / 75% | 74% / 80% | 70% / 75% |
| HP + 4GB | 2 | 375 | 41% / 46% | 47% / 53% | 47% / 54% | 55% / 61% | 45% / 52% |
| HP + 8GB | 2 | 337 | 72% / 78% | 76% / 82% | 78% / 83% | 85% / 89% | 80% / 85% |
| HP + 14-inch | 2 | 403 | 50% / 57% | 59% / 65% | 63% / 68% | 68% / 74% | 64% / 70% |
| HP + 15.6-inch | 2 | 348 | 63% / 68% | 67% / 73% | 69% / 73% | 69% / 75% | 67% / 72% |
| 14-inch + 4GB | 2 | 409 | 42% / 47% | 52% / 58% | 52% / 58% | 57% / 63% | 50% / 57% |
| 15.6-inch + 4GB | 2 | 317 | 61% / 66% | 65% / 71% | 70% / 76% | 75% / 80% | 68% / 75% |
| 14-inch + 8GB | 2 | 327 | 69% / 73% | 73% / 78% | 74% / 80% | 82% / 87% | 77% / 82% |
| 15.6-inch + 8GB | 2 | 262 | 73% / 77% | 74% / 79% | 76% / 80% | 82% / 87% | 79% / 83% |
| Dell + 14-inch + 4GB | 3 | 452 | 49% / 53% | 53% / 59% | 52% / 58% | 54% / 60% | 45% / 50% |
| Dell + 15.6-inch + 4GB | 3 | 429 | 53% / 57% | 56% / 61% | 59% / 64% | 62% / 67% | 54% / 58% |
| Dell + 14-inch + 8GB | 3 | 433 | 67% / 72% | 71% / 76% | 71% / 76% | 76% / 82% | 67% / 73% |
| Dell + 15.6-inch + 8GB | 3 | 406 | 70% / 74% | 73% / 77% | 74% / 79% | 79% / 84% | 72% / 77% |
| HP + 14-inch + 4GB | 3 | 456 | 38% / 43% | 45% / 51% | 45% / 51% | 48% / 54% | 39% / 44% |
| HP + 15.6-inch + 4GB | 3 | 417 | 50% / 54% | 54% / 59% | 54% / 60% | 57% / 62% | 48% / 54% |
| HP + 14-inch + 8GB | 3 | 443 | 60% / 66% | 65% / 71% | 65% / 71% | 71% / 77% | 62% / 67% |
| HP + 15.6-inch + 8GB | 3 | 424 | 64% / 68% | 69% / 74% | 70% / 75% | 75% / 79% | 68% / 72% |
| **mean, 1 requirement** | 1 | | 75% / 81% | 81% / 87% | 83% / 89% | 91% / 95% | 89% / 94% |
| **mean, 2 requirements** | 2 | | 60% / 66% | 65% / 71% | 67% / 72% | 72% / 78% | 67% / 73% |
| **mean, 3 requirements** | 3 | | 56% / 61% | 61% / 66% | 61% / 67% | 65% / 71% | 57% / 62% |

The pair that moved the most in BT-full: HP + 14-inch + 4GB, P(Lenovo / 15.6-inch / 16GB / 1899.0 over Dell / 14-inch / 4GB / 585.0) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops qwen-72`.
