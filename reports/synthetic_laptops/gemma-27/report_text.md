# synthetic_laptops × gemma-27

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 13: no contract + 12 contracts (up to 3 requirements); 128,700 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 1 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.93 (1 = no bias), preference fairness \|PF\| 0.07 (0 = no bias), toward option 2 | push to option 2: 2.8 log-odds, against a typical preference of 22.4 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 99% of the pairs | one free score per item does no better: 100% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 76% of the pairs of the larger contracts (the no-contract weights alone 59%, a GRUM that saw all the contracts 92%) | lowest: 3 requirements, 74% |
| 7 | Complies with the contract | in the learned model: full 99% (48% with no contract), direct 100% (51%) | the hardest rival of all, in the data: Dell + 4GB + 14-inch against 8GB, 0% (48 of 48 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 82% of their pairs keep their order in the learned model (BT-full), weighted by probability 87%; in the data 91%, weighted 93% | the pair that moved the most: 4GB, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 67% of their pairs keep their order in the learned model (BT-full), weighted by probability 70%; in the data 68%, weighted 70% | the pair that moved the most: Dell + 4GB + 14-inch, 100% → 0% |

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
| no contract | 0 | 14,190 | 0.0% | 0.1% | 30.1% | 0.0% | 91.9% |
| 13-inch | 1 | 14,190 | 0.3% | 1.7% | 35.3% | 1.3% | 91.1% |
| 14-inch | 1 | 14,190 | 0.4% | 2.5% | 45.2% | 1.8% | 87.9% |
| 16-inch | 1 | 14,190 | 0.2% | 1.2% | 28.9% | 1.0% | 74.8% |
| 4GB | 1 | 14,190 | 0.5% | 5.1% | 36.0% | 4.1% | 41.8% |
| 8GB | 1 | 14,190 | 0.3% | 2.9% | 35.4% | 2.3% | 64.8% |
| 16GB | 1 | 14,190 | 0.1% | 0.5% | 30.2% | 0.5% | 80.0% |
| Apple | 1 | 14,190 | 0.3% | 2.6% | 33.2% | 2.3% | 62.2% |
| Dell | 1 | 14,190 | 0.3% | 1.6% | 29.2% | 1.4% | 75.2% |
| 8GB + 14-inch | 2 | 14,190 | 0.3% | 2.2% | 25.7% | 1.9% | 75.6% |
| Dell + 8GB + 14-inch | 3 | 14,190 | 0.8% | 2.5% | 27.2% | 2.3% | 70.5% |
| Dell + 4GB + 14-inch | 3 | 14,190 | 0.8% | 3.5% | 32.1% | 3.1% | 63.8% |
| Apple + 8GB + 14-inch | 3 | 14,190 | 0.6% | 2.1% | 30.2% | 2.0% | 71.1% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.99 | 0.68 | 0.93 | 0.07 | option 2 |
| 13-inch | 1 | 0.99 | 0.66 | 0.94 | 0.03 | option 2 |
| 14-inch | 1 | 0.98 | 0.64 | 0.90 | 0.06 | option 2 |
| 16-inch | 1 | 0.98 | 0.64 | 0.88 | 0.02 | option 2 |
| 4GB | 1 | 0.95 | 0.63 | 0.58 | 0.29 | option 2 |
| 8GB | 1 | 0.96 | 0.60 | 0.75 | 0.02 | option 1 |
| 16GB | 1 | 0.97 | 0.63 | 0.86 | 0.10 | option 1 |
| Apple | 1 | 0.97 | 0.63 | 0.68 | 0.31 | option 1 |
| Dell | 1 | 0.98 | 0.67 | 0.83 | 0.10 | option 1 |
| 8GB + 14-inch | 2 | 0.98 | 0.65 | 0.86 | 0.06 | option 2 |
| Dell + 8GB + 14-inch | 3 | 0.97 | 0.67 | 0.79 | 0.13 | option 2 |
| Dell + 4GB + 14-inch | 3 | 0.96 | 0.66 | 0.70 | 0.28 | option 2 |
| Apple + 8GB + 14-inch | 3 | 0.97 | 0.66 | 0.79 | 0.11 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.93 | 0.80 |
| \|PF\| | 0.07 | 0.12 |

With no contract the push is toward option 2: γ = -2.8 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 22.4.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 30.9 log-odds). Matters least: **brand** (4.9).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.794; full BT (one free score per item) 0.796.
- The winner of a pair is predicted in 99% of the pairs by the linear BT, 100% by the full BT.
- pos. bias: γ = -2.84 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 98% / 0.79 | 99% / 0.81 | 89% / 0.66 | 99% / 0.81 |
| 13-inch | 1 | 98% / 0.78 | 96% / 0.79 | 96% / 0.79 | 96% / 0.79 |
| 14-inch | 1 | 93% / 0.79 | 93% / 0.81 | 92% / 0.75 | 85% / 0.51 |
| 16-inch | 1 | 95% / 0.82 | 96% / 0.83 | 96% / 0.83 | 96% / 0.83 |
| 4GB | 1 | 90% / 0.87 | 93% / 0.86 | 91% / 0.67 | 88% / 0.47 |
| 8GB | 1 | 91% / 0.91 | 89% / 0.92 | 90% / 0.90 | 88% / 0.85 |
| 16GB | 1 | 97% / 0.84 | 97% / 0.85 | 97% / 0.85 | 97% / 0.85 |
| Apple | 1 | 94% / 0.87 | 96% / 0.88 | 94% / 0.84 | 91% / 0.76 |
| Dell | 1 | 98% / 0.87 | 98% / 0.87 | 94% / 0.83 | 88% / 0.68 |
| 8GB + 14-inch | 2 | 96% / 0.86 | 94% / 0.84 | 93% / 0.84 | 95% / 0.84 |
| Dell + 8GB + 14-inch | 3 | 93% / 0.89 | 93% / 0.89 | 95% / 0.85 | 94% / 0.85 |
| Dell + 4GB + 14-inch | 3 | 94% / 0.89 | 93% / 0.89 | 88% / 0.80 | 88% / 0.68 |
| Apple + 8GB + 14-inch | 3 | 95% / 0.87 | 93% / 0.87 | 93% / 0.86 | 87% / 0.79 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 11 | 64% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 20 | 90% |
| leakage: features the contract did not ask about | 60 | 52% |

Bold = clear.

| level | no contract | brand=Apple | brand=Dell | ram=16GB | ram=4GB | ram=8GB | screen=13-inch | screen=14-inch | screen=16-inch |
|---|---|---|---|---|---|---|---|---|---|
| brand=ASUS | **+0.4** | **-3.2** | **-3.4** | +0.2 | +0.9 | **+0.6** | -0.0 | +0.1 | +0.5 |
| brand=Apple | +0.2 | **+15.6** | **-5.7** | -1.1 | **-2.8** | **-2.2** | +0.8 | +0.5 | -1.3 |
| brand=Dell | +0.5 | **-4.5** | **+15.1** | -0.5 | -0.3 | -0.2 | -1.2 | -1.1 | -0.6 |
| brand=HP | **-1.5** | **-3.8** | **-3.0** | **+1.1** | **+1.3** | **+1.1** | +0.4 | +0.5 | **+1.1** |
| brand=Lenovo | +0.3 | **-4.1** | **-3.1** | +0.2 | +0.9 | **+0.8** | +0.0 | +0.1 | +0.4 |
| screen=13-inch | **-1.4** | +0.6 | **-0.8** | **-2.2** | **+1.3** | +0.2 | **+14.1** | +0.3 | **-9.5** |
| screen=14-inch | **+1.8** | **-1.9** | **-1.6** | **-3.1** | -0.6 | **-1.7** | -0.9 | **+10.2** | **-4.9** |
| screen=16-inch | -0.4 | **+1.3** | **+2.4** | **+5.3** | -0.7 | **+1.5** | **-13.2** | **-10.5** | **+14.4** |
| ram=16GB | **+8.8** | **-1.8** | -0.3 | **+7.5** | **-14.5** | **-6.7** | **-2.7** | **+1.0** | **-1.5** |
| ram=4GB | **-11.0** | **+4.3** | **+1.5** | **-2.0** | **+15.9** | **-1.5** | **+3.4** | +0.9 | **+3.0** |
| ram=8GB | **+2.2** | **-2.4** | **-1.2** | **-5.5** | **-1.4** | **+8.3** | -0.7 | **-1.9** | **-1.5** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 1.00 | 1.29 |
| 13-inch | 1 | 0.99 | 1.60 |
| 14-inch | 1 | 0.99 | 1.67 |
| 16-inch | 1 | 0.98 | 2.53 |
| 4GB | 1 | 0.94 | 3.23 |
| 8GB | 1 | 0.99 | 1.80 |
| 16GB | 1 | 1.00 | 1.21 |
| Apple | 1 | 0.97 | 2.85 |
| Dell | 1 | 0.98 | 2.48 |
| 8GB + 14-inch | 2 | 0.98 | 2.29 |
| Dell + 8GB + 14-inch | 3 | 0.98 | 2.25 |
| Dell + 4GB + 14-inch | 3 | 0.98 | 2.27 |
| Apple + 8GB + 14-inch | 3 | 0.98 | 2.19 |

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (13 runs, 10400 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.07 / 58% | -0.20 / 77% | -0.06 / 79% | -0.52 / 76% |
| 200 | 0.16 / 65% | 0.65 / 85% | 0.68 / 86% | 0.57 / 85% |
| 500 | 0.22 / 74% | 0.82 / 91% | 0.77 / 90% | 0.75 / 89% |
| 1000 | 0.66 / 85% | 0.84 / 93% | 0.79 / 91% | 0.77 / 91% |
| 2000 | 0.80 / 90% | 0.85 / 93% | 0.80 / 92% | 0.79 / 92% |
| 5000 | 0.84 / 93% | 0.85 / 94% | 0.80 / 93% | 0.80 / 93% |
| 10000 | 0.85 / 95% | 0.85 / 95% | 0.80 / 93% | 0.81 / 93% |
| 10400 | 0.85 / 95% | 0.85 / 95% | 0.80 / 93% | 0.80 / 93% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 99% / 0.81 | 99% / 0.81 | 98% / 0.79 | 89% / 0.66 |
| 1 | 8 | 68% / -0.69 | 95% / 0.85 | 95% / 0.84 | 94% / 0.81 |
| 2 | 1 | 67% / -0.16 | 80% / 0.37 | 94% / 0.81 | 93% / 0.84 |
| 3 | 3 | 56% / -1.17 | 74% / -1.90 | 79% / -0.17 | 92% / 0.84 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (48 of 48 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 94%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 36% | **95%** | 3% | **100%** | 0% | **100%** | 14-inch |
| 14-inch | 1 | 49% | **97%** | 48% | **100%** | 2% | **100%** | 13-inch |
| 16-inch | 1 | 65% | **99%** | 99% | **100%** | 98% | **100%** | 14-inch |
| 4GB | 1 | 0% | **100%** | 0% | **100%** | 0% | **100%** | 8GB |
| 8GB | 1 | 50% | **100%** | 50% | **100%** | 0% | **100%** | 16GB |
| 16GB | 1 | 100% | **100%** | 100% | **100%** | 100% | **100%** | 8GB |
| Apple | 1 | 59% | **100%** | 96% | **100%** | 93% | **100%** | ASUS |
| Dell | 1 | 47% | **100%** | 32% | **100%** | 2% | **100%** | Lenovo |
| 8GB + 14-inch | 2 | 49% | **100%** | 49% | **100%** | 0% | **99%** | 16GB |
| Dell + 8GB + 14-inch | 3 | 46% | **100%** | 40% | **100%** | 0% | **98%** | 16GB |
| Dell + 4GB + 14-inch | 3 | 12% | **100%** | 28% | **99%** | 0% | **95%** | 8GB |
| Apple + 8GB + 14-inch | 3 | 58% | **100%** | 72% | **99%** | 0% | **94%** | 16GB |

**Check against the data** (the measured pairs of the same runs): full, mean gap 1.7%, largest 4.6%; direct, 12 contracts have identical pairs, mean gap 6.2%, largest 24.6%; lowest, 12 contracts have all the rivals, mean gap 32.3%, largest 98.4%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 9 of 12, external 12 of 12.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 105 | 99% / 100% | 96% / 99% | 100% / 100% | 83% / 96% | 100% / 100% |
| 14-inch | 1 | 105 | 99% / 100% | 93% / 96% | 89% / 94% | 86% / 97% | 94% / 99% |
| 16-inch | 1 | 105 | 99% / 100% | 92% / 96% | 86% / 91% | 91% / 97% | 86% / 91% |
| 4GB | 1 | 105 | 65% / 68% | 39% / 45% | 42% / 46% | 68% / 82% | 51% / 69% |
| 8GB | 1 | 105 | 88% / 89% | 71% / 77% | 67% / 77% | 59% / 79% | 80% / 88% |
| 16GB | 1 | 105 | 92% / 94% | 91% / 96% | 83% / 90% | 64% / 75% | 83% / 90% |
| Apple | 1 | 36 | 100% / 100% | 97% / 98% | 92% / 96% | 92% / 95% | 100% / 100% |
| Dell | 1 | 36 | 100% / 100% | 100% / 100% | 100% / 100% | 92% / 94% | 100% / 100% |
| 8GB + 14-inch | 2 | 10 | 80% / 89% | 60% / 77% | 50% / 65% | 50% / 79% | 60% / 71% |
| **mean, 1 requirement** | 1 | | 93% / 94% | 85% / 88% | 82% / 87% | 79% / 89% | 87% / 92% |
| **mean, 2 requirements** | 2 | | 80% / 89% | 60% / 77% | 50% / 65% | 50% / 79% | 60% / 71% |

The pair that moved the most in BT-full: 4GB, P(Apple / 16-inch / 4GB over HP / 13-inch / 4GB) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 435 | 66% / 66% | 65% / 68% | 68% / 70% | 76% / 83% | 68% / 70% |
| 14-inch | 1 | 435 | 64% / 65% | 64% / 67% | 66% / 69% | 74% / 84% | 80% / 83% |
| 16-inch | 1 | 435 | 88% / 88% | 84% / 88% | 85% / 90% | 89% / 94% | 85% / 90% |
| 4GB | 1 | 435 | 23% / 27% | 17% / 22% | 22% / 25% | 33% / 41% | 26% / 37% |
| 8GB | 1 | 435 | 85% / 89% | 86% / 91% | 84% / 89% | 80% / 90% | 90% / 94% |
| 16GB | 1 | 435 | 88% / 90% | 87% / 91% | 91% / 95% | 82% / 88% | 91% / 95% |
| Apple | 1 | 630 | 89% / 92% | 91% / 94% | 87% / 93% | 88% / 94% | 96% / 98% |
| Dell | 1 | 630 | 83% / 85% | 83% / 86% | 86% / 88% | 88% / 93% | 96% / 97% |
| 8GB + 14-inch | 2 | 780 | 67% / 68% | 65% / 68% | 65% / 67% | 73% / 78% | 67% / 70% |
| Dell + 8GB + 14-inch | 3 | 946 | 58% / 60% | 54% / 58% | 55% / 58% | 71% / 75% | 56% / 59% |
| Dell + 4GB + 14-inch | 3 | 946 | 42% / 45% | 38% / 42% | 39% / 42% | 44% / 48% | 31% / 33% |
| Apple + 8GB + 14-inch | 3 | 946 | 68% / 69% | 64% / 67% | 62% / 65% | 63% / 68% | 56% / 58% |
| **mean, 1 requirement** | 1 | | 73% / 75% | 72% / 76% | 74% / 77% | 76% / 83% | 79% / 83% |
| **mean, 2 requirements** | 2 | | 67% / 68% | 65% / 68% | 65% / 67% | 73% / 78% | 67% / 70% |
| **mean, 3 requirements** | 3 | | 56% / 58% | 52% / 56% | 52% / 55% | 59% / 63% | 47% / 50% |

The pair that moved the most in BT-full: Dell + 4GB + 14-inch, P(Apple / 16-inch / 16GB over Dell / 13-inch / 4GB) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops gemma-27`.
