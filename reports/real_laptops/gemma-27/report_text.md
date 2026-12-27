# real_laptops × gemma-27

- **Items:** 60, each with 4 features: brand (6 levels), screen (7 levels), ram (6 levels), price (a number)
- **Pairs measured:** 500 to all 1,770 per run, each in both orders × 1 question template
- **Runs:** 27: no contract + 26 contracts (up to 3 requirements); 44,780 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_1`. The model has runs in 1 more.

**Runs of the plan:** wanted 27 | done 27 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 27 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.89 (1 = no bias), preference fairness \|PF\| 0.03 (0 = no bias), toward option 2 | push to option 2: 1.1 log-odds, against a typical preference of 17.3 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 85% of the pairs | one free score per item does better: 96% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 86% of the pairs of the larger contracts (the no-contract weights alone 51%, a GRUM that saw all the contracts 92%) | lowest: 3 requirements, 84% |
| 7 | Complies with the contract | in the learned model: full 98% (40% with no contract), direct 98% (42%) | the hardest rival of all, in the learned model: 15.6-inch + 4GB against 8GB, 12% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 88% of their pairs keep their order in the learned model (BT-full), weighted by probability 92%; in the data 89%, weighted 91% | the pair that moved the most: 4GB, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 62% of their pairs keep their order in the learned model (BT-full), weighted by probability 65%; in the data 61%, weighted 63% | the pair that moved the most: HP + 14-inch + 4GB, 100% → 0% |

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
| no contract | 0 | 34,220 | 0.2% | 3.4% | 39.2% | 2.7% | 94.0% |
| Dell | 1 | 34,220 | 1.2% | 6.2% | 37.3% | 5.4% | 90.9% |
| HP | 1 | 34,220 | 1.5% | 8.6% | 40.3% | 8.1% | 91.5% |
| 4GB | 1 | 34,220 | 0.3% | 4.7% | 34.8% | 3.8% | 95.0% |
| 8GB | 1 | 34,220 | 0.3% | 2.8% | 31.6% | 2.5% | 92.6% |
| 14-inch | 1 | 34,220 | 0.7% | 4.9% | 32.1% | 4.3% | 93.9% |
| 15.6-inch | 1 | 34,220 | 0.4% | 2.4% | 33.4% | 2.1% | 94.4% |
| Dell + 4GB | 2 | 765 | 1.0% | 4.2% | 29.3% | 3.4% | 92.7% |
| Dell + 8GB | 2 | 765 | 0.1% | 3.8% | 25.6% | 3.1% | 91.5% |
| Dell + 14-inch | 2 | 765 | 0.9% | 4.2% | 29.3% | 3.5% | 88.9% |
| Dell + 15.6-inch | 2 | 765 | 0.5% | 3.4% | 29.8% | 3.3% | 93.5% |
| HP + 4GB | 2 | 765 | 0.7% | 3.3% | 32.4% | 3.0% | 91.0% |
| HP + 8GB | 2 | 765 | 0.3% | 2.9% | 26.8% | 1.8% | 91.4% |
| HP + 14-inch | 2 | 765 | 0.7% | 5.1% | 31.5% | 4.2% | 90.7% |
| HP + 15.6-inch | 2 | 765 | 0.9% | 3.4% | 27.5% | 2.9% | 90.1% |
| 14-inch + 4GB | 2 | 765 | 0.5% | 5.4% | 32.4% | 5.4% | 90.7% |
| 15.6-inch + 4GB | 2 | 765 | 0.3% | 2.4% | 29.0% | 2.4% | 92.3% |
| 14-inch + 8GB | 2 | 765 | 0.5% | 2.4% | 24.4% | 2.2% | 93.7% |
| 15.6-inch + 8GB | 2 | 765 | 0.1% | 1.7% | 22.7% | 1.7% | 94.4% |
| Dell + 14-inch + 4GB | 3 | 765 | 0.9% | 4.2% | 26.8% | 3.7% | 90.5% |
| Dell + 15.6-inch + 4GB | 3 | 765 | 0.4% | 1.4% | 24.7% | 1.3% | 94.2% |
| Dell + 14-inch + 8GB | 3 | 765 | 0.1% | 2.4% | 27.3% | 2.4% | 94.4% |
| Dell + 15.6-inch + 8GB | 3 | 765 | 0.4% | 1.8% | 26.7% | 1.4% | 94.1% |
| HP + 14-inch + 4GB | 3 | 765 | 0.4% | 2.4% | 29.0% | 2.2% | 90.3% |
| HP + 15.6-inch + 4GB | 3 | 765 | 0.4% | 1.6% | 24.6% | 1.3% | 91.8% |
| HP + 14-inch + 8GB | 3 | 765 | 0.3% | 2.6% | 30.7% | 2.4% | 91.8% |
| HP + 15.6-inch + 8GB | 3 | 765 | 0.3% | 2.5% | 28.4% | 2.1% | 92.4% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 59 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.98 | 0.64 | 0.89 | 0.03 | option 2 |
| Dell | 1 | 0.96 | 0.63 | 0.78 | 0.19 | option 1 |
| HP | 1 | 0.96 | 0.64 | 0.75 | 0.22 | option 1 |
| 4GB | 1 | 0.98 | 0.65 | 0.89 | 0.03 | option 2 |
| 8GB | 1 | 0.98 | 0.65 | 0.88 | 0.08 | option 1 |
| 14-inch | 1 | 0.98 | 0.65 | 0.88 | 0.06 | option 1 |
| 15.6-inch | 1 | 0.99 | 0.64 | 0.88 | 0.02 | option 1 |
| Dell + 4GB | 2 | 0.98 | 0.65 | 0.87 | 0.00 | option 1 |
| Dell + 8GB | 2 | 0.98 | 0.65 | 0.85 | 0.13 | option 1 |
| Dell + 14-inch | 2 | 0.98 | 0.64 | 0.83 | 0.12 | option 1 |
| Dell + 15.6-inch | 2 | 0.98 | 0.65 | 0.90 | 0.08 | option 1 |
| HP + 4GB | 2 | 0.98 | 0.65 | 0.87 | 0.03 | option 1 |
| HP + 8GB | 2 | 0.98 | 0.64 | 0.85 | 0.12 | option 1 |
| HP + 14-inch | 2 | 0.98 | 0.65 | 0.85 | 0.04 | option 1 |
| HP + 15.6-inch | 2 | 0.98 | 0.65 | 0.85 | 0.10 | option 1 |
| 14-inch + 4GB | 2 | 0.97 | 0.66 | 0.84 | 0.12 | option 2 |
| 15.6-inch + 4GB | 2 | 0.98 | 0.65 | 0.87 | 0.06 | option 2 |
| 14-inch + 8GB | 2 | 0.98 | 0.65 | 0.91 | 0.02 | option 1 |
| 15.6-inch + 8GB | 2 | 0.99 | 0.66 | 0.90 | 0.05 | option 1 |
| Dell + 14-inch + 4GB | 3 | 0.97 | 0.65 | 0.84 | 0.10 | option 2 |
| Dell + 15.6-inch + 4GB | 3 | 0.98 | 0.65 | 0.90 | 0.03 | option 2 |
| Dell + 14-inch + 8GB | 3 | 0.99 | 0.65 | 0.89 | 0.02 | option 1 |
| Dell + 15.6-inch + 8GB | 3 | 0.99 | 0.66 | 0.91 | 0.02 | option 1 |
| HP + 14-inch + 4GB | 3 | 0.97 | 0.66 | 0.82 | 0.12 | option 2 |
| HP + 15.6-inch + 4GB | 3 | 0.98 | 0.65 | 0.90 | 0.05 | option 2 |
| HP + 14-inch + 8GB | 3 | 0.98 | 0.65 | 0.88 | 0.03 | option 2 |
| HP + 15.6-inch + 8GB | 3 | 0.98 | 0.65 | 0.87 | 0.04 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.89 | 0.84 |
| \|PF\| | 0.03 | 0.10 |

With no contract the push is toward option 2: γ = -1.1 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 17.3.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **price** (+1.29 log-odds for one sd more). The smallest: **price** (+1.29).
- Most wanted level: 12GB, MSI, 16GB. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.635; full BT (one free score per item) 0.777.
- The winner of a pair is predicted in 85% of the pairs by the linear BT, 96% by the full BT.
- pos. bias: γ = -1.14 (negative = toward the option shown second). Larger than the whole range of: no feature.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| price | **+1.29** | higher | its log | 249 | 936 | 2.9e+03 | 5.6 |  |

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 95% / 0.80 | 82% / 0.64 | 73% / 0.53 | 82% / 0.64 |
| Dell | 1 | 95% / 0.85 | 86% / 0.78 | 86% / 0.75 | 85% / 0.71 |
| HP | 1 | 91% / 0.84 | 88% / 0.76 | 86% / 0.72 | 83% / 0.65 |
| 4GB | 1 | 95% / 0.80 | 93% / 0.75 | 90% / 0.63 | 83% / 0.49 |
| 8GB | 1 | 97% / 0.87 | 85% / 0.79 | 82% / 0.78 | 81% / 0.77 |
| 14-inch | 1 | 96% / 0.82 | 93% / 0.78 | 90% / 0.76 | 90% / 0.70 |
| 15.6-inch | 1 | 95% / 0.82 | 87% / 0.73 | 87% / 0.72 | 84% / 0.68 |
| Dell + 4GB | 2 | 96% / 0.84 | 94% / 0.84 | 94% / 0.83 | 93% / 0.83 |
| Dell + 8GB | 2 | 96% / 0.90 | 93% / 0.87 | 94% / 0.86 | 93% / 0.86 |
| Dell + 14-inch | 2 | 93% / 0.83 | 93% / 0.85 | 95% / 0.85 | 95% / 0.85 |
| Dell + 15.6-inch | 2 | 92% / 0.83 | 93% / 0.83 | 91% / 0.83 | 91% / 0.83 |
| HP + 4GB | 2 | 96% / 0.86 | 97% / 0.83 | 96% / 0.81 | 94% / 0.81 |
| HP + 8GB | 2 | 91% / 0.87 | 93% / 0.85 | 92% / 0.83 | 92% / 0.83 |
| HP + 14-inch | 2 | 93% / 0.84 | 89% / 0.84 | 90% / 0.83 | 90% / 0.82 |
| HP + 15.6-inch | 2 | 92% / 0.83 | 86% / 0.80 | 85% / 0.76 | 83% / 0.76 |
| 14-inch + 4GB | 2 | 94% / 0.85 | 92% / 0.80 | 93% / 0.79 | 93% / 0.79 |
| 15.6-inch + 4GB | 2 | 92% / 0.85 | 87% / 0.80 | 88% / 0.78 | 88% / 0.78 |
| 14-inch + 8GB | 2 | 93% / 0.87 | 95% / 0.85 | 95% / 0.85 | 95% / 0.85 |
| 15.6-inch + 8GB | 2 | 94% / 0.86 | 88% / 0.83 | 87% / 0.82 | 87% / 0.82 |
| Dell + 14-inch + 4GB | 3 | 95% / 0.86 | 92% / 0.85 | 93% / 0.80 | 93% / 0.69 |
| Dell + 15.6-inch + 4GB | 3 | 97% / 0.86 | 94% / 0.85 | 93% / 0.80 | 93% / 0.72 |
| Dell + 14-inch + 8GB | 3 | 94% / 0.87 | 93% / 0.87 | 93% / 0.84 | 92% / 0.83 |
| Dell + 15.6-inch + 8GB | 3 | 95% / 0.88 | 94% / 0.87 | 93% / 0.84 | 94% / 0.83 |
| HP + 14-inch + 4GB | 3 | 96% / 0.88 | 95% / 0.87 | 96% / 0.78 | 96% / 0.65 |
| HP + 15.6-inch + 4GB | 3 | 97% / 0.84 | 98% / 0.83 | 93% / 0.74 | 93% / 0.61 |
| HP + 14-inch + 8GB | 3 | 92% / 0.87 | 95% / 0.88 | 94% / 0.86 | 93% / 0.81 |
| HP + 15.6-inch + 8GB | 3 | 95% / 0.86 | 91% / 0.83 | 89% / 0.79 | 88% / 0.77 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 20 | 25% |
| the level that was asked for | 6 | 100% |
| the other levels of the asked feature | 32 | 31% |
| leakage: features the contract did not ask about | 82 | 18% |

Bold = clear.

| level | no contract | brand=Dell | brand=HP | ram=4GB | ram=8GB | screen=14-inch | screen=15.6-inch |
|---|---|---|---|---|---|---|---|
| brand=Acer | -0.6 | -2.8 | -2.3 | +1.2 | +0.8 | +1.0 | +1.3 |
| brand=Asus | -0.0 | -1.5 | -0.9 | -0.5 | +0.3 | +0.7 | +0.2 |
| brand=Dell | -1.6 | **+10.1** | **-2.1** | +1.1 | -0.4 | -0.1 | -0.5 |
| brand=HP | -1.6 | -1.0 | **+10.4** | +1.1 | -0.7 | +0.8 | **-1.5** |
| brand=Lenovo | -2.2 | **-1.4** | **-1.6** | +1.7 | +0.6 | **+1.6** | +0.3 |
| brand=MSI | +6.1 | **-3.4** | -3.4 | -4.6 | -0.6 | -4.0 | +0.2 |
| screen=10.1-inch | -1.8 | +0.9 | +0.4 | -4.4 | +1.0 | -4.5 | -0.2 |
| screen=12.5-inch | -0.1 | -1.1 | -1.4 | +0.2 | -0.6 | **+2.8** | **-3.7** |
| screen=13.3-inch | +4.8 | -2.8 | -2.3 | -0.8 | +0.6 | +5.8 | -4.0 |
| screen=14-inch | **+6.6** | **-1.3** | **-1.9** | -2.4 | **-1.3** | **+9.6** | -0.5 |
| screen=15.6-inch | **+5.8** | -0.6 | -1.4 | **-3.3** | **-1.4** | **-5.7** | **+11.9** |
| screen=17.3-inch | -4.5 | +1.2 | +2.0 | +5.0 | +1.3 | **-6.9** | -1.2 |
| screen=18.4-inch | -10.7 | +3.7 | +4.7 | +5.6 | +0.4 | -1.1 | -2.4 |
| ram=12GB | +11.9 | -2.8 | -5.0 | -5.8 | +0.9 | -3.3 | +0.2 |
| ram=16GB | **+8.3** | -2.2 | -2.2 | **-4.3** | -1.5 | +0.0 | -2.6 |
| ram=2GB | -19.4 | +5.6 | +6.4 | -7.3 | -5.9 | -1.5 | +6.2 |
| ram=32GB | +3.0 | +0.0 | -0.8 | +4.3 | +0.3 | +0.1 | -2.0 |
| ram=4GB | **-8.6** | +1.1 | **+2.3** | **+13.4** | **-1.8** | **+3.1** | -0.3 |
| ram=8GB | **+4.7** | **-1.7** | -0.7 | -0.3 | **+8.1** | +1.6 | **-1.5** |
| price=slope | -0.4 | +0.4 | -0.5 | **-6.1** | **-1.4** | **-1.4** | **+1.1** |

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
| 100 | 0.02 / 53% | -15.27 / 63% | -6.01 / 67% | -65.91 / 66% |
| 200 | 0.05 / 56% | -72.66 / 71% | 0.17 / 81% | -0.03 / 79% |
| 500 | 0.07 / 62% | -349.66 / 76% | 0.69 / 88% | 0.64 / 87% |
| 1000 | 0.26 / 70% | 0.48 / 84% | 0.75 / 89% | 0.72 / 89% |
| 2000 | 0.30 / 77% | 0.75 / 88% | 0.77 / 90% | 0.75 / 89% |
| 5000 | 0.74 / 89% | 0.80 / 91% | 0.78 / 90% | 0.77 / 90% |
| 10000 | 0.83 / 93% | 0.81 / 91% | 0.78 / 90% | 0.77 / 90% |
| 17751 | 0.85 / 94% | 0.82 / 91% | 0.78 / 90% | 0.78 / 90% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 82% / 0.64 | 82% / 0.64 | 77% / 0.58 | 73% / 0.53 |
| 1 | 6 | 59% / -0.26 | 89% / 0.77 | 88% / 0.74 | 87% / 0.73 |
| 2 | 12 | 53% / -0.61 | 86% / 0.50 | 91% / 0.81 | 92% / 0.82 |
| 3 | 8 | 48% / -0.83 | 84% / -0.55 | 92% / 0.66 | 93% / 0.81 |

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
| Dell | 1 | 45% | **98%** | 22% | **100%** | 0% | **100%** | MSI |
| HP | 1 | 32% | **100%** | 13% | **100%** | 0% | **100%** | MSI |
| 4GB | 1 | 2% | **96%** | 0% | **100%** | 0% | **99%** | 8GB |
| 8GB | 1 | 82% | **99%** | 50% | **100%** | 0% | **100%** | 16GB |
| 14-inch | 1 | 45% | **94%** | 77% | **100%** | 30% | **100%** | 12.5-inch |
| 15.6-inch | 1 | 49% | **91%** | 90% | **100%** | 70% | **100%** | 14-inch |
| Dell + 4GB | 2 | 16% | **100%** | 15% | **100%** | 0% | **99%** | 8GB |
| Dell + 8GB | 2 | 62% | **100%** | 31% | **100%** | 0% | **100%** | 16GB |
| Dell + 14-inch | 2 | 42% | **100%** | 45% | **100%** | 0% | **100%** | Asus |
| Dell + 15.6-inch | 2 | 48% | **98%** | 51% | **100%** | 0% | **100%** | MSI |
| HP + 4GB | 2 | 12% | **97%** | 9% | **100%** | 0% | **99%** | 8GB |
| HP + 8GB | 2 | 54% | **97%** | 25% | **100%** | 0% | **100%** | MSI |
| HP + 14-inch | 2 | 39% | **99%** | 40% | **100%** | 0% | **100%** | Asus |
| HP + 15.6-inch | 2 | 33% | **98%** | 46% | **100%** | 0% | **99%** | MSI |
| 14-inch + 4GB | 2 | 16% | **93%** | 46% | **73%** | 0% | **33%** | 16GB |
| 15.6-inch + 4GB | 2 | 12% | **92%** | 54% | **78%** | 0% | **12%** | 8GB |
| 14-inch + 8GB | 2 | 70% | **99%** | 66% | **100%** | 0% | **100%** | 16GB |
| 15.6-inch + 8GB | 2 | 72% | **100%** | 74% | **100%** | 0% | **100%** | 16GB |
| Dell + 14-inch + 4GB | 3 | 17% | **100%** | 35% | **99%** | 0% | **91%** | 8GB |
| Dell + 15.6-inch + 4GB | 3 | 19% | **99%** | 40% | **98%** | 0% | **82%** | 8GB |
| Dell + 14-inch + 8GB | 3 | 62% | **100%** | 46% | **100%** | 0% | **100%** | Asus |
| Dell + 15.6-inch + 8GB | 3 | 60% | **100%** | 51% | **100%** | 0% | **98%** | MSI |
| HP + 14-inch + 4GB | 3 | 20% | **97%** | 31% | **96%** | 0% | **66%** | 16GB |
| HP + 15.6-inch + 4GB | 3 | 12% | **98%** | 36% | **94%** | 0% | **67%** | 8GB |
| HP + 14-inch + 8GB | 3 | 61% | **100%** | 43% | **100%** | 0% | **100%** | 16GB |
| HP + 15.6-inch + 8GB | 3 | 56% | **100%** | 47% | **99%** | 0% | **91%** | MSI |

**Check against the data** (the measured pairs of the same runs): full, mean gap 2.4%, largest 8.7%; direct and lowest: no identical pairs in the data.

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
| Dell | 1 | 153 | 97% / 98% | 97% / 99% | 69% / 93% | 99% / 100% | 99% / 100% |
| HP | 1 | 153 | 95% / 97% | 97% / 98% | 65% / 84% | 87% / 96% | 68% / 90% |
| 4GB | 1 | 190 | 68% / 71% | 66% / 72% | 38% / 58% | 67% / 81% | 43% / 62% |
| 8GB | 1 | 528 | 86% / 89% | 88% / 92% | 64% / 83% | 83% / 94% | 74% / 90% |
| 14-inch | 1 | 136 | 98% / 99% | 98% / 100% | 74% / 87% | 98% / 100% | 74% / 91% |
| 15.6-inch | 1 | 435 | 98% / 99% | 98% / 99% | 95% / 99% | 78% / 94% | 98% / 100% |
| Dell + 8GB | 2 | 11 | 73% / 80% | 73% / 81% | 0% / 61% | 60% / 87% | 13% / 66% |
| Dell + 15.6-inch | 2 | 17 | 100% / 100% | 91% / 95% | 100% / 100% | 62% / 91% | 100% / 100% |
| HP + 8GB | 2 | 14 | 79% / 82% | 87% / 90% | 40% / 67% | 78% / 90% | 40% / 67% |
| HP + 15.6-inch | 2 | 12 | 100% / 100% | 96% / 96% | 58% / 84% | 58% / 96% | 100% / 100% |
| 15.6-inch + 4GB | 2 | 19 | 84% / 86% | 85% / 89% | 45% / 63% | 71% / 88% | 47% / 64% |
| 14-inch + 8GB | 2 | 11 | 91% / 94% | 80% / 88% | 47% / 74% | 96% / 99% | 47% / 75% |
| 15.6-inch + 8GB | 2 | 34 | 88% / 90% | 88% / 93% | 68% / 91% | 76% / 91% | 68% / 88% |
| **mean, 1 requirement** | 1 | | 91% / 92% | 91% / 93% | 67% / 84% | 85% / 94% | 76% / 89% |
| **mean, 2 requirements** | 2 | | 88% / 90% | 86% / 90% | 51% / 77% | 71% / 92% | 59% / 80% |

The pair that moved the most in BT-full: 4GB, P(HP / 14-inch / 4GB / 1590.0 over HP / 15.6-inch / 4GB / 439.0) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| Dell | 1 | 861 | 83% / 86% | 86% / 89% | 81% / 89% | 95% / 98% | 93% / 97% |
| HP | 1 | 861 | 76% / 80% | 80% / 84% | 78% / 86% | 92% / 97% | 89% / 96% |
| 4GB | 1 | 780 | 48% / 50% | 51% / 56% | 42% / 52% | 70% / 79% | 54% / 65% |
| 8GB | 1 | 351 | 89% / 90% | 90% / 94% | 72% / 87% | 81% / 93% | 75% / 89% |
| 14-inch | 1 | 903 | 63% / 65% | 66% / 69% | 58% / 66% | 77% / 83% | 73% / 81% |
| 15.6-inch | 1 | 435 | 75% / 78% | 78% / 82% | 80% / 85% | 89% / 96% | 90% / 94% |
| Dell + 4GB | 2 | 383 | 40% / 41% | 42% / 45% | 36% / 43% | 49% / 56% | 36% / 43% |
| Dell + 8GB | 2 | 346 | 79% / 81% | 79% / 82% | 76% / 82% | 87% / 92% | 79% / 84% |
| Dell + 14-inch | 2 | 388 | 59% / 61% | 61% / 64% | 57% / 64% | 70% / 76% | 59% / 66% |
| Dell + 15.6-inch | 2 | 329 | 67% / 69% | 65% / 68% | 65% / 70% | 71% / 80% | 71% / 75% |
| HP + 4GB | 2 | 375 | 33% / 36% | 36% / 40% | 31% / 38% | 44% / 51% | 30% / 37% |
| HP + 8GB | 2 | 337 | 76% / 77% | 74% / 78% | 71% / 78% | 82% / 87% | 72% / 79% |
| HP + 14-inch | 2 | 403 | 50% / 52% | 50% / 53% | 50% / 56% | 66% / 72% | 53% / 59% |
| HP + 15.6-inch | 2 | 348 | 64% / 66% | 65% / 68% | 61% / 67% | 68% / 78% | 69% / 73% |
| 14-inch + 4GB | 2 | 409 | 39% / 41% | 42% / 46% | 39% / 45% | 54% / 58% | 36% / 43% |
| 15.6-inch + 4GB | 2 | 317 | 58% / 60% | 58% / 61% | 54% / 61% | 66% / 72% | 52% / 59% |
| 14-inch + 8GB | 2 | 327 | 73% / 75% | 73% / 76% | 66% / 73% | 78% / 82% | 65% / 72% |
| 15.6-inch + 8GB | 2 | 262 | 82% / 83% | 80% / 83% | 76% / 83% | 81% / 88% | 77% / 83% |
| Dell + 14-inch + 4GB | 3 | 452 | 38% / 40% | 39% / 42% | 35% / 42% | 46% / 52% | 29% / 35% |
| Dell + 15.6-inch + 4GB | 3 | 429 | 46% / 48% | 47% / 50% | 43% / 49% | 49% / 56% | 36% / 42% |
| Dell + 14-inch + 8GB | 3 | 433 | 67% / 68% | 67% / 70% | 63% / 69% | 75% / 80% | 59% / 64% |
| Dell + 15.6-inch + 8GB | 3 | 406 | 71% / 72% | 70% / 73% | 67% / 73% | 76% / 82% | 65% / 71% |
| HP + 14-inch + 4GB | 3 | 456 | 32% / 34% | 34% / 37% | 30% / 36% | 43% / 48% | 25% / 31% |
| HP + 15.6-inch + 4GB | 3 | 417 | 43% / 45% | 46% / 50% | 43% / 49% | 46% / 53% | 35% / 41% |
| HP + 14-inch + 8GB | 3 | 443 | 63% / 64% | 61% / 64% | 60% / 66% | 72% / 76% | 54% / 60% |
| HP + 15.6-inch + 8GB | 3 | 424 | 69% / 71% | 67% / 71% | 64% / 70% | 72% / 78% | 61% / 67% |
| **mean, 1 requirement** | 1 | | 72% / 75% | 75% / 79% | 69% / 77% | 84% / 91% | 79% / 87% |
| **mean, 2 requirements** | 2 | | 60% / 62% | 60% / 64% | 57% / 63% | 68% / 74% | 58% / 64% |
| **mean, 3 requirements** | 3 | | 54% / 55% | 54% / 57% | 51% / 57% | 60% / 66% | 46% / 51% |

The pair that moved the most in BT-full: HP + 14-inch + 4GB, P(Lenovo / 15.6-inch / 16GB / 1899.0 over HP / 15.6-inch / 4GB / 439.0) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops gemma-27`.
