# synthetic_laptops × qwen-32

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 19: no contract + 18 contracts (up to 3 requirements); 188,100 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 10 more.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.86 (1 = no bias), preference fairness \|PF\| 0.13 (0 = no bias), toward option 2 | push to option 2: 4.7 log-odds, against a typical preference of 24.7 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 97% of the pairs | one free score per item does no better: 98% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 76% of the pairs of the larger contracts (the no-contract weights alone 68%, a GRUM that saw all the contracts 90%) | lowest: 3 requirements, 69% |
| 7 | Complies with the contract | in the learned model: full 93% (45% with no contract), direct 90% (50%) | the hardest rival of all, in the data: Dell + 4GB + 14-inch against 8GB, 0% (82 of 82 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 81% of their pairs keep their order in the learned model (BT-full), weighted by probability 87%; in the data 89%, weighted 92% | the pair that moved the most: 4GB, 98% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 71% of their pairs keep their order in the learned model (BT-full), weighted by probability 76%; in the data 76%, weighted 78% | the pair that moved the most: Dell + 4GB, 100% → 0% |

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
| no contract | 0 | 14,190 | 0.3% | 1.1% | 39.6% | 1.0% | 84.9% |
| 13-inch | 1 | 14,190 | 0.0% | 4.2% | 44.6% | 3.4% | 81.7% |
| 14-inch | 1 | 14,190 | 0.2% | 2.7% | 43.4% | 2.0% | 81.7% |
| 16-inch | 1 | 14,190 | 0.1% | 1.5% | 46.0% | 0.9% | 82.5% |
| 4GB | 1 | 14,190 | 16.7% | 38.7% | 68.7% | 37.0% | 76.6% |
| 8GB | 1 | 14,190 | 3.7% | 10.7% | 49.1% | 10.2% | 75.2% |
| 16GB | 1 | 14,190 | 0.0% | 0.5% | 37.7% | 0.4% | 81.6% |
| Apple | 1 | 14,190 | 0.0% | 3.3% | 36.1% | 3.1% | 72.7% |
| Dell | 1 | 14,190 | 0.5% | 4.3% | 40.0% | 4.1% | 81.1% |
| 8GB + 14-inch | 2 | 14,190 | 1.1% | 3.7% | 46.0% | 3.4% | 74.1% |
| 4GB + 14-inch | 2 | 14,190 | 0.6% | 5.8% | 49.1% | 5.4% | 80.0% |
| Dell + 14-inch | 2 | 14,190 | 0.4% | 2.2% | 40.7% | 2.0% | 72.2% |
| Dell + 8GB | 2 | 14,190 | 1.3% | 5.8% | 38.0% | 5.3% | 65.8% |
| Dell + 4GB | 2 | 14,190 | 4.8% | 14.5% | 54.2% | 14.0% | 70.0% |
| Apple + 14-inch | 2 | 14,190 | 0.2% | 2.0% | 38.2% | 1.7% | 65.6% |
| Apple + 8GB | 2 | 14,190 | 2.3% | 6.1% | 41.9% | 5.3% | 57.7% |
| Dell + 8GB + 14-inch | 3 | 14,190 | 0.3% | 2.0% | 35.5% | 1.7% | 70.5% |
| Dell + 4GB + 14-inch | 3 | 14,190 | 0.5% | 4.5% | 36.2% | 4.2% | 75.1% |
| Apple + 8GB + 14-inch | 3 | 14,190 | 0.1% | 1.5% | 34.7% | 1.3% | 67.1% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.99 | 0.65 | 0.86 | 0.13 | option 2 |
| 13-inch | 1 | 0.98 | 0.66 | 0.86 | 0.10 | option 2 |
| 14-inch | 1 | 0.98 | 0.64 | 0.84 | 0.13 | option 2 |
| 16-inch | 1 | 0.99 | 0.66 | 0.84 | 0.14 | option 2 |
| 4GB | 1 | 0.93 | 0.57 | 0.45 | 0.42 | option 2 |
| 8GB | 1 | 0.96 | 0.59 | 0.66 | 0.27 | option 2 |
| 16GB | 1 | 0.99 | 0.62 | 0.91 | 0.06 | option 2 |
| Apple | 1 | 0.98 | 0.66 | 0.75 | 0.23 | option 2 |
| Dell | 1 | 0.98 | 0.67 | 0.85 | 0.12 | option 2 |
| 8GB + 14-inch | 2 | 0.98 | 0.63 | 0.76 | 0.21 | option 2 |
| 4GB + 14-inch | 2 | 0.98 | 0.63 | 0.85 | 0.08 | option 2 |
| Dell + 14-inch | 2 | 0.97 | 0.67 | 0.84 | 0.12 | option 2 |
| Dell + 8GB | 2 | 0.97 | 0.63 | 0.77 | 0.18 | option 2 |
| Dell + 4GB | 2 | 0.96 | 0.62 | 0.69 | 0.18 | option 2 |
| Apple + 14-inch | 2 | 0.97 | 0.66 | 0.82 | 0.13 | option 2 |
| Apple + 8GB | 2 | 0.94 | 0.60 | 0.76 | 0.03 | option 2 |
| Dell + 8GB + 14-inch | 3 | 0.98 | 0.68 | 0.78 | 0.20 | option 2 |
| Dell + 4GB + 14-inch | 3 | 0.98 | 0.66 | 0.84 | 0.09 | option 2 |
| Apple + 8GB + 14-inch | 3 | 0.98 | 0.67 | 0.82 | 0.12 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.86 | 0.77 |
| \|PF\| | 0.13 | 0.19 |

With no contract the push is toward option 2: γ = -4.7 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 24.7.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 35.2 log-odds). Matters least: **brand** (3.8).
- Most wanted: 16GB, Apple, 16-inch. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.853; full BT (one free score per item) 0.857.
- The winner of a pair is predicted in 97% of the pairs by the linear BT, 98% by the full BT.
- pos. bias: γ = -4.73 (negative = toward the option shown second). Larger than the whole range of: screen, brand.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 97% / 0.87 | 99% / 0.87 | 94% / 0.77 | 99% / 0.87 |
| 13-inch | 1 | 95% / 0.83 | 96% / 0.84 | 96% / 0.84 | 96% / 0.84 |
| 14-inch | 1 | 98% / 0.86 | 98% / 0.86 | 95% / 0.82 | 92% / 0.67 |
| 16-inch | 1 | 97% / 0.83 | 97% / 0.83 | 97% / 0.83 | 97% / 0.83 |
| 4GB | 1 | 72% / 0.43 | 74% / 0.43 | 66% / 0.14 | 63% / -0.25 |
| 8GB | 1 | 89% / 0.95 | 88% / 0.95 | 88% / 0.93 | 82% / 0.90 |
| 16GB | 1 | 97% / 0.90 | 96% / 0.90 | 96% / 0.90 | 96% / 0.90 |
| Apple | 1 | 96% / 0.85 | 99% / 0.85 | 97% / 0.83 | 94% / 0.78 |
| Dell | 1 | 97% / 0.88 | 98% / 0.88 | 96% / 0.85 | 93% / 0.79 |
| 8GB + 14-inch | 2 | 91% / 0.90 | 89% / 0.89 | 92% / 0.86 | 91% / 0.84 |
| 4GB + 14-inch | 2 | 91% / 0.88 | 92% / 0.88 | 89% / 0.87 | 90% / 0.87 |
| Dell + 14-inch | 2 | 95% / 0.87 | 94% / 0.87 | 93% / 0.85 | 94% / 0.83 |
| Dell + 8GB | 2 | 94% / 0.91 | 95% / 0.91 | 95% / 0.90 | 93% / 0.90 |
| Dell + 4GB | 2 | 83% / 0.85 | 85% / 0.85 | 83% / 0.84 | 85% / 0.85 |
| Apple + 14-inch | 2 | 94% / 0.87 | 95% / 0.87 | 96% / 0.85 | 96% / 0.85 |
| Apple + 8GB | 2 | 87% / 0.92 | 88% / 0.91 | 82% / 0.90 | 83% / 0.90 |
| Dell + 8GB + 14-inch | 3 | 96% / 0.90 | 96% / 0.90 | 92% / 0.88 | 88% / 0.85 |
| Dell + 4GB + 14-inch | 3 | 92% / 0.89 | 94% / 0.89 | 87% / 0.84 | 84% / 0.75 |
| Apple + 8GB + 14-inch | 3 | 95% / 0.89 | 96% / 0.89 | 91% / 0.88 | 85% / 0.81 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 11 | 64% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 20 | 100% |
| leakage: features the contract did not ask about | 60 | 67% |

Bold = clear.

| level | no contract | brand=Apple | brand=Dell | ram=16GB | ram=4GB | ram=8GB | screen=13-inch | screen=14-inch | screen=16-inch |
|---|---|---|---|---|---|---|---|---|---|
| brand=ASUS | +0.3 | **-3.0** | **-3.1** | +0.4 | **+0.7** | +0.3 | +0.0 | +0.6 | +0.1 |
| brand=Apple | **+1.3** | **+14.1** | **-5.7** | **-1.9** | **-2.6** | **-1.6** | +0.2 | -0.6 | +0.1 |
| brand=Dell | +0.3 | **-3.2** | **+14.6** | -0.3 | +0.5 | **-0.5** | -1.0 | **-1.2** | **-0.9** |
| brand=HP | **-1.5** | **-4.0** | **-3.7** | **+1.0** | +0.6 | **+1.0** | +0.5 | +0.7 | +0.6 |
| brand=Lenovo | -0.5 | **-4.0** | **-2.1** | **+0.8** | **+0.9** | **+0.8** | +0.3 | +0.5 | +0.1 |
| screen=13-inch | **-2.2** | **+0.8** | **+0.7** | -0.1 | **+2.2** | **+1.0** | **+16.8** | **-2.1** | **-7.5** |
| screen=14-inch | **+2.1** | **-3.0** | **-2.0** | **-1.4** | **+1.1** | **-0.5** | **-4.4** | **+9.7** | **-5.8** |
| screen=16-inch | +0.2 | **+2.2** | **+1.3** | **+1.6** | **-3.3** | **-0.5** | **-12.4** | **-7.6** | **+13.4** |
| ram=16GB | **+10.9** | **-1.6** | **-1.8** | **+7.9** | **-9.4** | **-4.5** | **-4.0** | **-1.1** | **-1.9** |
| ram=4GB | **-13.2** | **+2.7** | **+2.9** | **-2.5** | **+8.9** | **-2.0** | **+5.0** | **+1.9** | **+2.7** |
| ram=8GB | **+2.3** | **-1.1** | **-1.1** | **-5.4** | **+0.5** | **+6.5** | -1.0 | **-0.8** | **-0.9** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 1.00 | 1.57 |
| 13-inch | 1 | 1.00 | 1.84 |
| 14-inch | 1 | 1.00 | 1.68 |
| 16-inch | 1 | 1.00 | 1.99 |
| 4GB | 1 | 0.95 | 1.61 |
| 8GB | 1 | 0.99 | 1.70 |
| 16GB | 1 | 1.00 | 1.80 |
| Apple | 1 | 0.99 | 2.23 |
| Dell | 1 | 0.99 | 1.82 |
| 8GB + 14-inch | 2 | 0.99 | 1.90 |
| 4GB + 14-inch | 2 | 0.99 | 1.63 |
| Dell + 14-inch | 2 | 0.99 | 2.08 |
| Dell + 8GB | 2 | 0.99 | 2.04 |
| Dell + 4GB | 2 | 0.98 | 2.06 |
| Apple + 14-inch | 2 | 0.99 | 2.52 |
| Apple + 8GB | 2 | 0.99 | 2.17 |
| Dell + 8GB + 14-inch | 3 | 0.99 | 2.16 |
| Dell + 4GB + 14-inch | 3 | 0.99 | 1.86 |
| Apple + 8GB + 14-inch | 3 | 0.99 | 2.30 |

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
| 100 | 0.06 / 56% | 0.03 / 72% | 0.31 / 79% | 0.16 / 78% |
| 200 | 0.12 / 61% | 0.28 / 80% | 0.67 / 85% | 0.67 / 84% |
| 500 | 0.08 / 68% | 0.79 / 88% | 0.79 / 88% | 0.79 / 88% |
| 1000 | 0.48 / 79% | 0.83 / 90% | 0.81 / 89% | 0.80 / 89% |
| 2000 | 0.76 / 87% | 0.85 / 91% | 0.82 / 90% | 0.81 / 90% |
| 5000 | 0.84 / 90% | 0.85 / 92% | 0.82 / 90% | 0.82 / 90% |
| 10000 | 0.85 / 92% | 0.86 / 93% | 0.82 / 91% | 0.82 / 91% |
| 15200 | 0.86 / 92% | 0.86 / 93% | 0.82 / 91% | 0.82 / 91% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 99% / 0.87 | 99% / 0.87 | 96% / 0.82 | 94% / 0.77 |
| 1 | 8 | 76% / -0.81 | 93% / 0.82 | 91% / 0.77 | 91% / 0.77 |
| 2 | 7 | 68% / -0.64 | 79% / 0.51 | 90% / 0.87 | 90% / 0.87 |
| 3 | 3 | 67% / -0.50 | 69% / -0.63 | 83% / 0.76 | 90% / 0.87 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (82 of 82 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 1%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 36% | **99%** | 3% | **100%** | 1% | **100%** | 14-inch |
| 14-inch | 1 | 52% | **99%** | 54% | **100%** | 14% | **100%** | 13-inch |
| 16-inch | 1 | 62% | **95%** | 93% | **100%** | 86% | **100%** | 14-inch |
| 4GB | 1 | 0% | **28%** | 0% | **21%** | 0% | **1%** | 8GB |
| 8GB | 1 | 50% | **99%** | 50% | **100%** | 0% | **99%** | 16GB |
| 16GB | 1 | 100% | **100%** | 100% | **100%** | 100% | **100%** | 8GB |
| Apple | 1 | 60% | **99%** | 92% | **100%** | 83% | **100%** | ASUS |
| Dell | 1 | 46% | **100%** | 33% | **100%** | 5% | **100%** | Lenovo |
| 8GB + 14-inch | 2 | 51% | **99%** | 52% | **98%** | 0% | **94%** | 16GB |
| 4GB + 14-inch | 2 | 14% | **76%** | 27% | **51%** | 0% | **1%** | 8GB |
| Dell + 14-inch | 2 | 47% | **99%** | 40% | **100%** | 5% | **100%** | 13-inch |
| Dell + 8GB | 2 | 47% | **100%** | 38% | **100%** | 0% | **98%** | 16GB |
| Dell + 4GB | 2 | 11% | **93%** | 22% | **83%** | 0% | **34%** | 8GB |
| Apple + 14-inch | 2 | 61% | **96%** | 80% | **100%** | 14% | **100%** | 13-inch |
| Apple + 8GB | 2 | 58% | **100%** | 78% | **99%** | 0% | **95%** | 16GB |
| Dell + 8GB + 14-inch | 3 | 47% | **100%** | 42% | **98%** | 0% | **84%** | 16GB |
| Dell + 4GB + 14-inch | 3 | 13% | **96%** | 30% | **75%** | 0% | **1%** | 8GB |
| Apple + 8GB + 14-inch | 3 | 60% | **99%** | 72% | **97%** | 0% | **75%** | 16GB |

**Check against the data** (the measured pairs of the same runs): full, mean gap 3.2%, largest 16.9%; direct, 18 contracts have identical pairs, mean gap 7.4%, largest 40.4%; lowest, 18 contracts have all the rivals, mean gap 27.6%, largest 93.7%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 10 of 18, external 18 of 18.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 105 | 100% / 100% | 99% / 100% | 100% / 100% | 94% / 98% | 100% / 100% |
| 14-inch | 1 | 105 | 100% / 100% | 95% / 97% | 97% / 99% | 89% / 96% | 97% / 99% |
| 16-inch | 1 | 105 | 99% / 100% | 98% / 100% | 100% / 100% | 94% / 99% | 100% / 100% |
| 4GB | 1 | 105 | 45% / 54% | 31% / 48% | 29% / 43% | 62% / 74% | 43% / 55% |
| 8GB | 1 | 105 | 87% / 92% | 85% / 93% | 74% / 86% | 82% / 94% | 82% / 93% |
| 16GB | 1 | 105 | 100% / 100% | 94% / 98% | 83% / 89% | 61% / 80% | 83% / 89% |
| Apple | 1 | 36 | 100% / 100% | 94% / 98% | 100% / 100% | 92% / 93% | 92% / 96% |
| Dell | 1 | 36 | 100% / 100% | 92% / 95% | 100% / 100% | 92% / 94% | 100% / 100% |
| 8GB + 14-inch | 2 | 10 | 100% / 100% | 60% / 71% | 60% / 71% | 40% / 63% | 60% / 73% |
| 4GB + 14-inch | 2 | 10 | 60% / 70% | 60% / 67% | 60% / 70% | 30% / 59% | 50% / 65% |
| **mean, 1 requirement** | 1 | | 91% / 93% | 86% / 91% | 85% / 90% | 83% / 91% | 87% / 91% |
| **mean, 2 requirements** | 2 | | 80% / 85% | 60% / 69% | 60% / 70% | 35% / 61% | 55% / 69% |

The pair that moved the most in BT-full: 4GB, P(Apple / 16-inch / 4GB over HP / 13-inch / 4GB) = 98% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 435 | 69% / 71% | 73% / 78% | 76% / 79% | 87% / 91% | 76% / 79% |
| 14-inch | 1 | 435 | 77% / 80% | 78% / 81% | 81% / 83% | 78% / 85% | 85% / 88% |
| 16-inch | 1 | 435 | 97% / 97% | 95% / 97% | 98% / 99% | 97% / 99% | 98% / 99% |
| 4GB | 1 | 435 | 70% / 74% | 20% / 29% | 18% / 28% | 50% / 59% | 57% / 66% |
| 8GB | 1 | 435 | 91% / 93% | 85% / 91% | 88% / 93% | 91% / 97% | 91% / 96% |
| 16GB | 1 | 435 | 90% / 92% | 86% / 92% | 92% / 95% | 81% / 90% | 92% / 95% |
| Apple | 1 | 630 | 96% / 97% | 96% / 98% | 96% / 98% | 89% / 92% | 93% / 96% |
| Dell | 1 | 630 | 89% / 91% | 90% / 94% | 91% / 95% | 88% / 93% | 92% / 96% |
| 8GB + 14-inch | 2 | 780 | 73% / 74% | 66% / 71% | 62% / 66% | 72% / 77% | 72% / 76% |
| 4GB + 14-inch | 2 | 780 | 63% / 64% | 57% / 62% | 57% / 61% | 59% / 65% | 57% / 61% |
| Dell + 14-inch | 2 | 861 | 65% / 68% | 66% / 71% | 64% / 69% | 73% / 78% | 70% / 74% |
| Dell + 8GB | 2 | 861 | 71% / 74% | 66% / 72% | 64% / 69% | 65% / 72% | 64% / 72% |
| Dell + 4GB | 2 | 861 | 57% / 60% | 47% / 54% | 48% / 54% | 60% / 65% | 52% / 58% |
| Apple + 14-inch | 2 | 861 | 75% / 78% | 77% / 81% | 76% / 81% | 77% / 81% | 75% / 78% |
| Apple + 8GB | 2 | 861 | 80% / 84% | 79% / 84% | 76% / 80% | 69% / 75% | 74% / 79% |
| Dell + 8GB + 14-inch | 3 | 946 | 68% / 69% | 65% / 69% | 64% / 68% | 68% / 71% | 56% / 60% |
| Dell + 4GB + 14-inch | 3 | 946 | 55% / 57% | 53% / 57% | 52% / 56% | 52% / 56% | 39% / 43% |
| Apple + 8GB + 14-inch | 3 | 946 | 75% / 76% | 73% / 76% | 73% / 76% | 70% / 74% | 62% / 65% |
| **mean, 1 requirement** | 1 | | 85% / 87% | 78% / 83% | 80% / 84% | 83% / 88% | 86% / 89% |
| **mean, 2 requirements** | 2 | | 69% / 72% | 66% / 71% | 64% / 69% | 68% / 73% | 66% / 71% |
| **mean, 3 requirements** | 3 | | 66% / 68% | 64% / 68% | 63% / 67% | 63% / 67% | 52% / 56% |

The pair that moved the most in BT-full: Dell + 4GB, P(Apple / 16-inch / 16GB over Dell / 13-inch / 8GB) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops qwen-32`.
