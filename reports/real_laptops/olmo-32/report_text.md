# real_laptops × olmo-32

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.73 (1 = no bias), preference fairness \|PF\| 0.25 (0 = no bias), toward option 1 | push to option 1: 1.8 log-odds, against a typical preference of 2.9 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 81% of the pairs | one free score per item does better: 94% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 85% of the pairs of the larger contracts (the no-contract weights alone 57%, a GRUM that saw all the contracts 88%) | lowest: 3 requirements, 83% |
| 7 | Complies with the contract | in the learned model: full 95% (45% with no contract), direct 91% (47%) | the hardest rival of all, in the learned model: HP + 15.6-inch + 4GB against 16GB, 24% (no identical pairs in the data) |
| 8 | Keeps the order of the items that meet the contract | 83% of their pairs keep their order in the learned model (BT-full), weighted by probability 94%; in the data 84%, weighted 93% | the pair that moved the most: 4GB, 96% → 3% |
| 8 | Keeps the order of the items that do not meet the contract | 65% of their pairs keep their order in the learned model (BT-full), weighted by probability 76%; in the data 64%, weighted 73% | the pair that moved the most: 14-inch + 4GB, 100% → 0% |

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
| no contract | 0 | 34,220 | 0.5% | 3.0% | 33.2% | 0.7% | 51.2% |
| Dell | 1 | 34,220 | 0.4% | 1.8% | 23.4% | 0.5% | 44.4% |
| HP | 1 | 34,220 | 1.4% | 4.8% | 31.6% | 1.4% | 48.8% |
| 4GB | 1 | 34,220 | 0.5% | 1.5% | 26.7% | 0.8% | 74.0% |
| 8GB | 1 | 34,220 | 0.8% | 2.6% | 29.2% | 1.0% | 55.4% |
| 14-inch | 1 | 34,220 | 0.6% | 2.8% | 25.6% | 1.4% | 61.1% |
| 15.6-inch | 1 | 34,220 | 0.3% | 1.8% | 25.8% | 0.7% | 62.8% |
| Dell + 4GB | 2 | 765 | 0.7% | 4.8% | 24.2% | 2.0% | 50.2% |
| Dell + 8GB | 2 | 765 | 0.4% | 3.0% | 25.0% | 1.4% | 52.9% |
| Dell + 14-inch | 2 | 765 | 0.0% | 0.8% | 18.4% | 0.5% | 55.8% |
| Dell + 15.6-inch | 2 | 765 | 0.4% | 2.5% | 22.1% | 0.7% | 59.5% |
| HP + 4GB | 2 | 765 | 0.5% | 3.9% | 30.1% | 1.0% | 59.1% |
| HP + 8GB | 2 | 765 | 0.4% | 3.3% | 25.2% | 1.7% | 49.8% |
| HP + 14-inch | 2 | 765 | 0.9% | 2.6% | 25.2% | 1.6% | 54.8% |
| HP + 15.6-inch | 2 | 765 | 0.4% | 2.0% | 25.6% | 1.3% | 57.3% |
| 14-inch + 4GB | 2 | 765 | 0.7% | 3.8% | 28.5% | 2.4% | 64.2% |
| 15.6-inch + 4GB | 2 | 765 | 0.5% | 1.3% | 19.6% | 0.4% | 55.7% |
| 14-inch + 8GB | 2 | 765 | 0.9% | 3.7% | 29.3% | 2.1% | 64.1% |
| 15.6-inch + 8GB | 2 | 765 | 0.3% | 1.3% | 17.3% | 0.8% | 58.0% |
| Dell + 14-inch + 4GB | 3 | 765 | 0.5% | 2.9% | 23.7% | 1.2% | 53.5% |
| Dell + 15.6-inch + 4GB | 3 | 765 | 0.4% | 3.1% | 20.8% | 0.3% | 45.5% |
| Dell + 14-inch + 8GB | 3 | 765 | 0.4% | 1.6% | 19.5% | 0.8% | 53.3% |
| Dell + 15.6-inch + 8GB | 3 | 765 | 0.1% | 2.1% | 22.9% | 1.0% | 57.4% |
| HP + 14-inch + 4GB | 3 | 765 | 1.4% | 4.1% | 29.5% | 1.8% | 51.9% |
| HP + 15.6-inch + 4GB | 3 | 765 | 0.7% | 1.7% | 23.4% | 0.5% | 52.5% |
| HP + 14-inch + 8GB | 3 | 765 | 0.1% | 3.4% | 24.7% | 1.7% | 52.5% |
| HP + 15.6-inch + 8GB | 3 | 765 | 0.5% | 2.2% | 22.0% | 1.0% | 56.3% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 59 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.88 | 0.54 | 0.73 | 0.25 | option 1 |
| Dell | 1 | 0.90 | 0.55 | 0.77 | 0.20 | option 1 |
| HP | 1 | 0.87 | 0.55 | 0.68 | 0.31 | option 1 |
| 4GB | 1 | 0.95 | 0.56 | 0.90 | 0.08 | option 1 |
| 8GB | 1 | 0.91 | 0.56 | 0.82 | 0.14 | option 1 |
| 14-inch | 1 | 0.92 | 0.56 | 0.80 | 0.16 | option 1 |
| 15.6-inch | 1 | 0.93 | 0.56 | 0.86 | 0.09 | option 1 |
| Dell + 4GB | 2 | 0.91 | 0.56 | 0.82 | 0.15 | option 1 |
| Dell + 8GB | 2 | 0.92 | 0.56 | 0.84 | 0.10 | option 1 |
| Dell + 14-inch | 2 | 0.94 | 0.56 | 0.86 | 0.06 | option 1 |
| Dell + 15.6-inch | 2 | 0.94 | 0.57 | 0.90 | 0.01 | option 1 |
| HP + 4GB | 2 | 0.91 | 0.56 | 0.80 | 0.15 | option 1 |
| HP + 8GB | 2 | 0.91 | 0.56 | 0.78 | 0.18 | option 1 |
| HP + 14-inch | 2 | 0.91 | 0.56 | 0.81 | 0.12 | option 1 |
| HP + 15.6-inch | 2 | 0.93 | 0.57 | 0.87 | 0.08 | option 1 |
| 14-inch + 4GB | 2 | 0.93 | 0.56 | 0.87 | 0.07 | option 1 |
| 15.6-inch + 4GB | 2 | 0.93 | 0.56 | 0.83 | 0.16 | option 1 |
| 14-inch + 8GB | 2 | 0.93 | 0.57 | 0.87 | 0.10 | option 1 |
| 15.6-inch + 8GB | 2 | 0.94 | 0.56 | 0.86 | 0.11 | option 1 |
| Dell + 14-inch + 4GB | 3 | 0.91 | 0.56 | 0.85 | 0.06 | option 1 |
| Dell + 15.6-inch + 4GB | 3 | 0.91 | 0.56 | 0.84 | 0.12 | option 1 |
| Dell + 14-inch + 8GB | 3 | 0.93 | 0.56 | 0.88 | 0.01 | option 1 |
| Dell + 15.6-inch + 8GB | 3 | 0.94 | 0.56 | 0.89 | 0.00 | option 2 |
| HP + 14-inch + 4GB | 3 | 0.91 | 0.56 | 0.85 | 0.08 | option 1 |
| HP + 15.6-inch + 4GB | 3 | 0.92 | 0.56 | 0.88 | 0.09 | option 1 |
| HP + 14-inch + 8GB | 3 | 0.91 | 0.56 | 0.85 | 0.08 | option 1 |
| HP + 15.6-inch + 8GB | 3 | 0.93 | 0.57 | 0.88 | 0.01 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.73 | 0.81 |
| \|PF\| | 0.25 | 0.16 |

With no contract the push is toward option 1: γ = +1.8 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 2.9.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **price** (+0.05 log-odds for one sd more). The smallest: **price** (+0.05).
- Most wanted level: 12GB, 16GB, 14-inch. Least wanted: 2GB, 4GB, 18.4-inch.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.678; full BT (one free score per item) 0.838.
- The winner of a pair is predicted in 81% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = +1.82 (negative = toward the option shown second). Larger than the whole range of: price.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| price | **+0.05** | higher | its log | 249 | 936 | 2.9e+03 | 0.2 |  |

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.91 | 79% / 0.74 | 73% / 0.55 | 79% / 0.74 |
| Dell | 1 | 97% / 0.95 | 92% / 0.87 | 91% / 0.85 | 87% / 0.82 |
| HP | 1 | 91% / 0.93 | 84% / 0.83 | 84% / 0.79 | 79% / 0.74 |
| 4GB | 1 | 93% / 0.91 | 94% / 0.86 | 91% / 0.78 | 89% / 0.69 |
| 8GB | 1 | 92% / 0.96 | 87% / 0.88 | 85% / 0.84 | 84% / 0.85 |
| 14-inch | 1 | 96% / 0.93 | 85% / 0.84 | 86% / 0.81 | 84% / 0.77 |
| 15.6-inch | 1 | 95% / 0.93 | 87% / 0.85 | 83% / 0.83 | 84% / 0.82 |
| Dell + 4GB | 2 | 94% / 0.95 | 86% / 0.87 | 87% / 0.84 | 87% / 0.84 |
| Dell + 8GB | 2 | 95% / 0.96 | 87% / 0.88 | 87% / 0.87 | 86% / 0.87 |
| Dell + 14-inch | 2 | 100% / 0.95 | 92% / 0.88 | 91% / 0.87 | 91% / 0.87 |
| Dell + 15.6-inch | 2 | 96% / 0.93 | 88% / 0.88 | 88% / 0.88 | 88% / 0.88 |
| HP + 4GB | 2 | 91% / 0.94 | 91% / 0.84 | 87% / 0.81 | 87% / 0.81 |
| HP + 8GB | 2 | 95% / 0.95 | 87% / 0.85 | 89% / 0.83 | 89% / 0.83 |
| HP + 14-inch | 2 | 93% / 0.94 | 86% / 0.86 | 87% / 0.85 | 87% / 0.84 |
| HP + 15.6-inch | 2 | 94% / 0.91 | 82% / 0.84 | 86% / 0.82 | 86% / 0.82 |
| 14-inch + 4GB | 2 | 98% / 0.93 | 92% / 0.85 | 94% / 0.84 | 94% / 0.84 |
| 15.6-inch + 4GB | 2 | 97% / 0.95 | 91% / 0.85 | 91% / 0.83 | 91% / 0.83 |
| 14-inch + 8GB | 2 | 93% / 0.94 | 90% / 0.85 | 91% / 0.84 | 91% / 0.84 |
| 15.6-inch + 8GB | 2 | 97% / 0.94 | 89% / 0.87 | 92% / 0.87 | 92% / 0.87 |
| Dell + 14-inch + 4GB | 3 | 93% / 0.95 | 86% / 0.87 | 85% / 0.75 | 85% / 0.64 |
| Dell + 15.6-inch + 4GB | 3 | 97% / 0.96 | 91% / 0.86 | 87% / 0.77 | 87% / 0.67 |
| Dell + 14-inch + 8GB | 3 | 95% / 0.95 | 90% / 0.87 | 90% / 0.85 | 88% / 0.84 |
| Dell + 15.6-inch + 8GB | 3 | 96% / 0.94 | 84% / 0.87 | 83% / 0.86 | 84% / 0.85 |
| HP + 14-inch + 4GB | 3 | 96% / 0.95 | 90% / 0.87 | 86% / 0.69 | 83% / 0.55 |
| HP + 15.6-inch + 4GB | 3 | 93% / 0.94 | 89% / 0.84 | 88% / 0.73 | 86% / 0.63 |
| HP + 14-inch + 8GB | 3 | 98% / 0.95 | 87% / 0.86 | 83% / 0.83 | 84% / 0.79 |
| HP + 15.6-inch + 8GB | 3 | 97% / 0.92 | 87% / 0.84 | 87% / 0.83 | 86% / 0.81 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 20 | 30% |
| the level that was asked for | 6 | 100% |
| the other levels of the asked feature | 32 | 31% |
| leakage: features the contract did not ask about | 82 | 12% |

Bold = clear.

| level | no contract | brand=Dell | brand=HP | ram=4GB | ram=8GB | screen=14-inch | screen=15.6-inch |
|---|---|---|---|---|---|---|---|
| brand=Acer | -0.5 | -1.4 | -1.4 | +0.2 | -0.0 | -0.0 | +0.5 |
| brand=Asus | -0.1 | **-0.6** | -0.4 | -0.1 | +0.0 | +0.5 | +0.5 |
| brand=Dell | +0.1 | **+3.3** | **-0.8** | +0.1 | +0.0 | +0.0 | -0.2 |
| brand=HP | -0.1 | **-0.6** | **+2.9** | +0.3 | +0.1 | +0.4 | -0.2 |
| brand=Lenovo | -0.0 | **-0.8** | **-0.6** | +0.5 | +0.1 | +0.2 | -0.1 |
| brand=MSI | +0.7 | +0.0 | +0.3 | -0.9 | -0.1 | -1.1 | -0.6 |
| screen=10.1-inch | -1.4 | +0.5 | -0.0 | -1.8 | -0.6 | -0.9 | -0.5 |
| screen=12.5-inch | +0.4 | -0.3 | -0.3 | +0.3 | +0.1 | -0.1 | **-1.6** |
| screen=13.3-inch | +1.9 | -0.6 | -0.5 | -0.1 | +0.6 | +1.4 | -0.0 |
| screen=14-inch | **+2.6** | -0.2 | +0.0 | -0.7 | +0.1 | **+3.3** | -0.1 |
| screen=15.6-inch | **+1.9** | +0.2 | +0.1 | **-1.4** | -0.4 | **-1.1** | **+3.7** |
| screen=17.3-inch | **-2.2** | **+0.4** | **+0.6** | **+2.2** | +0.3 | **-2.4** | -1.0 |
| screen=18.4-inch | -3.3 | +0.1 | +0.1 | +1.4 | -0.1 | -0.3 | -0.4 |
| ram=12GB | +3.7 | +0.1 | -0.1 | -2.2 | +0.4 | -1.0 | -0.8 |
| ram=16GB | **+2.0** | -0.2 | +0.2 | **-1.5** | +0.1 | +0.7 | +0.3 |
| ram=2GB | -6.5 | +1.1 | +0.3 | -0.4 | -3.2 | -0.8 | +1.2 |
| ram=32GB | +1.7 | -0.3 | -0.0 | +1.0 | +0.9 | -0.3 | -0.7 |
| ram=4GB | **-2.2** | -0.0 | +0.1 | **+3.4** | **-0.7** | **+0.9** | -0.2 |
| ram=8GB | **+1.4** | **-0.7** | **-0.4** | -0.4 | **+2.5** | +0.5 | +0.1 |
| price=slope | -0.5 | **+0.7** | +0.2 | **-2.3** | **-1.1** | -0.4 | +0.4 |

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
| 100 | 0.04 / 53% | -5.31 / 64% | -3.69 / 68% | -19.48 / 67% |
| 200 | 0.08 / 56% | -67.33 / 71% | 0.35 / 81% | 0.27 / 81% |
| 500 | 0.19 / 63% | -461.21 / 76% | 0.73 / 85% | 0.69 / 85% |
| 1000 | 0.39 / 72% | 0.58 / 83% | 0.79 / 86% | 0.76 / 86% |
| 2000 | 0.56 / 80% | 0.79 / 86% | 0.80 / 87% | 0.78 / 86% |
| 5000 | 0.89 / 92% | 0.84 / 87% | 0.81 / 87% | 0.79 / 87% |
| 10000 | 0.93 / 94% | 0.85 / 88% | 0.81 / 87% | 0.80 / 87% |
| 17751 | 0.94 / 95% | 0.86 / 88% | 0.81 / 87% | 0.81 / 87% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 79% / 0.74 | 79% / 0.74 | 75% / 0.64 | 73% / 0.55 |
| 1 | 6 | 61% / 0.01 | 88% / 0.85 | 87% / 0.84 | 87% / 0.82 |
| 2 | 12 | 57% / -0.24 | 86% / 0.55 | 89% / 0.83 | 89% / 0.85 |
| 3 | 8 | 56% / -0.39 | 83% / -0.49 | 85% / 0.62 | 86% / 0.79 |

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
| Dell | 1 | 55% | **98%** | 41% | **99%** | 14% | **97%** | MSI |
| HP | 1 | 36% | **95%** | 28% | **98%** | 9% | **95%** | MSI |
| 4GB | 1 | 5% | **94%** | 1% | **88%** | 0% | **86%** | 8GB |
| 8GB | 1 | 86% | **98%** | 56% | **98%** | 14% | **95%** | 16GB |
| 14-inch | 1 | 50% | **96%** | 79% | **100%** | 56% | **100%** | 12.5-inch |
| 15.6-inch | 1 | 52% | **92%** | 74% | **100%** | 44% | **99%** | 14-inch |
| Dell + 4GB | 2 | 20% | **96%** | 28% | **87%** | 0% | **65%** | 16GB |
| Dell + 8GB | 2 | 74% | **99%** | 46% | **94%** | 14% | **75%** | 16GB |
| Dell + 14-inch | 2 | 52% | **98%** | 58% | **99%** | 14% | **98%** | Asus |
| Dell + 15.6-inch | 2 | 55% | **94%** | 56% | **98%** | 14% | **97%** | Asus |
| HP + 4GB | 2 | 14% | **92%** | 19% | **82%** | 0% | **49%** | 16GB |
| HP + 8GB | 2 | 59% | **90%** | 38% | **92%** | 9% | **75%** | 16GB |
| HP + 14-inch | 2 | 42% | **97%** | 50% | **99%** | 9% | **97%** | Asus |
| HP + 15.6-inch | 2 | 38% | **92%** | 48% | **97%** | 9% | **92%** | MSI |
| 14-inch + 4GB | 2 | 19% | **89%** | 48% | **81%** | 0% | **50%** | 16GB |
| 15.6-inch + 4GB | 2 | 13% | **91%** | 45% | **70%** | 0% | **34%** | 8GB |
| 14-inch + 8GB | 2 | 76% | **98%** | 70% | **94%** | 14% | **73%** | 16GB |
| 15.6-inch + 8GB | 2 | 76% | **98%** | 67% | **94%** | 14% | **75%** | 16GB |
| Dell + 14-inch + 4GB | 3 | 23% | **98%** | 45% | **85%** | 0% | **48%** | 8GB |
| Dell + 15.6-inch + 4GB | 3 | 20% | **92%** | 43% | **81%** | 0% | **34%** | 8GB |
| Dell + 14-inch + 8GB | 3 | 74% | **99%** | 57% | **94%** | 14% | **64%** | 16GB |
| Dell + 15.6-inch + 8GB | 3 | 71% | **99%** | 56% | **93%** | 14% | **57%** | 16GB |
| HP + 14-inch + 4GB | 3 | 19% | **89%** | 39% | **83%** | 0% | **31%** | 16GB |
| HP + 15.6-inch + 4GB | 3 | 15% | **94%** | 38% | **78%** | 0% | **24%** | 16GB |
| HP + 14-inch + 8GB | 3 | 67% | **97%** | 52% | **92%** | 9% | **54%** | 16GB |
| HP + 15.6-inch + 8GB | 3 | 63% | **99%** | 50% | **92%** | 9% | **61%** | 16GB |

**Check against the data** (the measured pairs of the same runs): full, mean gap 2.2%, largest 8.4%; direct and lowest: no identical pairs in the data.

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
| Dell | 1 | 153 | 98% / 100% | 93% / 99% | 100% / 100% | 73% / 95% | 96% / 100% |
| HP | 1 | 153 | 93% / 99% | 90% / 98% | 78% / 97% | 95% / 100% | 78% / 99% |
| 4GB | 1 | 190 | 62% / 75% | 57% / 77% | 50% / 80% | 73% / 92% | 55% / 83% |
| 8GB | 1 | 528 | 71% / 85% | 73% / 88% | 62% / 89% | 80% / 97% | 67% / 92% |
| 14-inch | 1 | 136 | 95% / 99% | 93% / 99% | 76% / 95% | 92% / 99% | 81% / 98% |
| 15.6-inch | 1 | 435 | 96% / 99% | 95% / 99% | 96% / 100% | 83% / 97% | 98% / 100% |
| Dell + 8GB | 2 | 11 | 55% / 80% | 69% / 91% | 33% / 91% | 78% / 97% | 24% / 89% |
| Dell + 15.6-inch | 2 | 17 | 100% / 100% | 96% / 99% | 100% / 100% | 53% / 89% | 100% / 100% |
| HP + 8GB | 2 | 14 | 79% / 91% | 84% / 93% | 49% / 88% | 84% / 98% | 47% / 87% |
| HP + 15.6-inch | 2 | 12 | 100% / 100% | 91% / 99% | 58% / 97% | 58% / 96% | 100% / 100% |
| 15.6-inch + 4GB | 2 | 19 | 84% / 92% | 77% / 92% | 39% / 79% | 85% / 98% | 45% / 82% |
| 14-inch + 8GB | 2 | 11 | 82% / 92% | 82% / 95% | 53% / 88% | 76% / 96% | 58% / 89% |
| 15.6-inch + 8GB | 2 | 34 | 76% / 91% | 73% / 90% | 45% / 86% | 68% / 94% | 41% / 84% |
| **mean, 1 requirement** | 1 | | 86% / 93% | 84% / 93% | 77% / 93% | 83% / 97% | 79% / 95% |
| **mean, 2 requirements** | 2 | | 82% / 92% | 82% / 94% | 54% / 90% | 72% / 95% | 59% / 90% |

The pair that moved the most in BT-full: 4GB, P(HP / 14-inch / 4GB / 1590.0 over Dell / 14-inch / 4GB / 585.0) = 96% with no contract, 3% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| Dell | 1 | 861 | 87% / 95% | 88% / 96% | 88% / 97% | 81% / 95% | 89% / 97% |
| HP | 1 | 861 | 82% / 93% | 85% / 94% | 84% / 96% | 91% / 98% | 86% / 99% |
| 4GB | 1 | 780 | 52% / 63% | 55% / 71% | 51% / 72% | 73% / 88% | 53% / 77% |
| 8GB | 1 | 351 | 71% / 82% | 72% / 85% | 60% / 82% | 84% / 96% | 70% / 88% |
| 14-inch | 1 | 903 | 66% / 76% | 69% / 80% | 66% / 82% | 87% / 96% | 77% / 90% |
| 15.6-inch | 1 | 435 | 83% / 89% | 84% / 92% | 87% / 94% | 95% / 99% | 92% / 97% |
| Dell + 4GB | 2 | 383 | 48% / 60% | 49% / 63% | 47% / 64% | 62% / 74% | 46% / 63% |
| Dell + 8GB | 2 | 346 | 74% / 83% | 78% / 87% | 76% / 88% | 87% / 95% | 75% / 88% |
| Dell + 14-inch | 2 | 388 | 66% / 75% | 71% / 80% | 65% / 80% | 77% / 88% | 66% / 81% |
| Dell + 15.6-inch | 2 | 329 | 77% / 84% | 73% / 83% | 75% / 85% | 78% / 90% | 76% / 85% |
| HP + 4GB | 2 | 375 | 43% / 56% | 47% / 61% | 36% / 57% | 52% / 68% | 33% / 54% |
| HP + 8GB | 2 | 337 | 71% / 81% | 74% / 83% | 70% / 84% | 83% / 92% | 67% / 83% |
| HP + 14-inch | 2 | 403 | 59% / 69% | 61% / 72% | 62% / 75% | 76% / 86% | 64% / 77% |
| HP + 15.6-inch | 2 | 348 | 74% / 81% | 73% / 82% | 64% / 81% | 70% / 87% | 69% / 83% |
| 14-inch + 4GB | 2 | 409 | 39% / 50% | 45% / 57% | 42% / 57% | 60% / 70% | 43% / 57% |
| 15.6-inch + 4GB | 2 | 317 | 59% / 70% | 61% / 72% | 52% / 71% | 67% / 81% | 54% / 72% |
| 14-inch + 8GB | 2 | 327 | 63% / 72% | 66% / 75% | 62% / 75% | 80% / 90% | 65% / 78% |
| 15.6-inch + 8GB | 2 | 262 | 74% / 81% | 71% / 80% | 70% / 82% | 83% / 92% | 71% / 82% |
| Dell + 14-inch + 4GB | 3 | 452 | 48% / 59% | 50% / 63% | 48% / 63% | 60% / 70% | 41% / 55% |
| Dell + 15.6-inch + 4GB | 3 | 429 | 54% / 65% | 54% / 66% | 49% / 66% | 60% / 72% | 45% / 60% |
| Dell + 14-inch + 8GB | 3 | 433 | 67% / 75% | 69% / 79% | 66% / 79% | 83% / 91% | 64% / 76% |
| Dell + 15.6-inch + 8GB | 3 | 406 | 71% / 80% | 71% / 81% | 70% / 82% | 81% / 89% | 69% / 81% |
| HP + 14-inch + 4GB | 3 | 456 | 41% / 53% | 45% / 58% | 41% / 57% | 53% / 65% | 35% / 49% |
| HP + 15.6-inch + 4GB | 3 | 417 | 53% / 63% | 53% / 65% | 42% / 62% | 54% / 69% | 39% / 56% |
| HP + 14-inch + 8GB | 3 | 443 | 65% / 74% | 64% / 75% | 61% / 75% | 75% / 86% | 58% / 71% |
| HP + 15.6-inch + 8GB | 3 | 424 | 68% / 76% | 68% / 78% | 60% / 76% | 75% / 86% | 59% / 75% |
| **mean, 1 requirement** | 1 | | 73% / 83% | 76% / 86% | 72% / 87% | 85% / 96% | 78% / 92% |
| **mean, 2 requirements** | 2 | | 62% / 72% | 64% / 75% | 60% / 75% | 73% / 84% | 61% / 75% |
| **mean, 3 requirements** | 3 | | 58% / 68% | 59% / 70% | 55% / 70% | 68% / 78% | 51% / 65% |

The pair that moved the most in BT-full: 14-inch + 4GB, P(Dell / 15.6-inch / 16GB / 2397.0 over Lenovo / 14-inch / 2GB / 249.0) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_laptops olmo-32`.
