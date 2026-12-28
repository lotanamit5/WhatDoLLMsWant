# synthetic_laptops × qwen-72

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 13: no contract + 12 contracts (up to 3 requirements); 128,700 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`. The model has runs in 9 more.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 13 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.87 (1 = no bias), preference fairness \|PF\| 0.10 (0 = no bias), toward option 2 | push to option 2: 3.9 log-odds, against a typical preference of 17.1 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 98% of the pairs | one free score per item does no better: 98% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 87% of the pairs of the larger contracts (the no-contract weights alone 58%, a GRUM that saw all the contracts 91%) | lowest: 3 requirements, 84% |
| 7 | Complies with the contract | in the learned model: full 98% (47% with no contract), direct 98% (50%) | the hardest rival of all, in the data: 4GB + 14-inch against 8GB, 1% (44 of 44 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 73% of their pairs keep their order in the learned model (BT-full), weighted by probability 81%; in the data 74%, weighted 80% | the pair that moved the most: 4GB, 99% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 66% of their pairs keep their order in the learned model (BT-full), weighted by probability 73%; in the data 64%, weighted 69% | the pair that moved the most: Dell + 8GB + 14-inch, 100% → 0% |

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
| no contract | 0 | 14,190 | 0.1% | 0.8% | 39.0% | 0.5% | 82.1% |
| 13-inch | 1 | 14,190 | 0.4% | 1.2% | 39.9% | 0.9% | 83.7% |
| 14-inch | 1 | 14,190 | 0.5% | 1.5% | 38.0% | 1.4% | 84.3% |
| 16-inch | 1 | 14,190 | 0.2% | 0.6% | 32.3% | 0.4% | 79.1% |
| 4GB | 1 | 14,190 | 0.1% | 3.5% | 27.5% | 2.8% | 62.9% |
| 8GB | 1 | 14,190 | 0.3% | 1.0% | 31.8% | 0.5% | 60.5% |
| 16GB | 1 | 14,190 | 0.0% | 0.1% | 29.6% | 0.0% | 66.1% |
| Dell | 1 | 14,190 | 0.0% | 0.9% | 32.2% | 0.5% | 62.8% |
| 8GB + 14-inch | 2 | 14,190 | 0.9% | 2.5% | 33.6% | 2.1% | 74.1% |
| 4GB + 14-inch | 2 | 14,190 | 0.5% | 2.7% | 35.7% | 2.0% | 71.1% |
| Dell + 14-inch | 2 | 14,190 | 0.1% | 0.9% | 33.6% | 0.6% | 63.2% |
| Dell + 8GB | 2 | 14,190 | 0.2% | 0.8% | 26.6% | 0.4% | 52.5% |
| Dell + 8GB + 14-inch | 3 | 14,190 | 0.1% | 0.6% | 30.7% | 0.2% | 57.7% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.98 | 0.63 | 0.87 | 0.10 | option 2 |
| 13-inch | 1 | 0.97 | 0.63 | 0.84 | 0.15 | option 2 |
| 14-inch | 1 | 0.97 | 0.62 | 0.75 | 0.24 | option 2 |
| 16-inch | 1 | 0.97 | 0.62 | 0.85 | 0.14 | option 2 |
| 4GB | 1 | 0.96 | 0.60 | 0.70 | 0.23 | option 2 |
| 8GB | 1 | 0.94 | 0.59 | 0.81 | 0.10 | option 1 |
| 16GB | 1 | 0.97 | 0.61 | 0.92 | 0.04 | option 1 |
| Dell | 1 | 0.96 | 0.63 | 0.80 | 0.16 | option 2 |
| 8GB + 14-inch | 2 | 0.96 | 0.63 | 0.78 | 0.18 | option 2 |
| 4GB + 14-inch | 2 | 0.95 | 0.61 | 0.69 | 0.30 | option 2 |
| Dell + 14-inch | 2 | 0.95 | 0.65 | 0.83 | 0.17 | option 2 |
| Dell + 8GB | 2 | 0.95 | 0.62 | 0.77 | 0.16 | option 2 |
| Dell + 8GB + 14-inch | 3 | 0.95 | 0.64 | 0.79 | 0.15 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.87 | 0.81 |
| \|PF\| | 0.10 | 0.15 |

With no contract the push is toward option 2: γ = -3.9 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 17.1.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 25.4 log-odds). Matters least: **brand** (2.8).
- Most wanted: 16GB, 16-inch, Apple. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.857; full BT (one free score per item) 0.860.
- The winner of a pair is predicted in 98% of the pairs by the linear BT, 98% by the full BT.
- pos. bias: γ = -3.95 (negative = toward the option shown second). Larger than the whole range of: brand.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 97% / 0.87 | 99% / 0.87 | 91% / 0.80 | 99% / 0.87 |
| 13-inch | 1 | 94% / 0.85 | 92% / 0.85 | 92% / 0.85 | 92% / 0.85 |
| 14-inch | 1 | 92% / 0.87 | 92% / 0.87 | 92% / 0.85 | 87% / 0.78 |
| 16-inch | 1 | 93% / 0.88 | 93% / 0.88 | 93% / 0.88 | 93% / 0.88 |
| 4GB | 1 | 96% / 0.93 | 95% / 0.92 | 88% / 0.75 | 88% / 0.70 |
| 8GB | 1 | 92% / 0.99 | 94% / 0.99 | 96% / 0.95 | 92% / 0.91 |
| 16GB | 1 | 96% / 0.94 | 96% / 0.94 | 96% / 0.94 | 96% / 0.94 |
| Dell | 1 | 98% / 0.92 | 98% / 0.92 | 97% / 0.90 | 94% / 0.86 |
| 8GB + 14-inch | 2 | 97% / 0.93 | 94% / 0.92 | 91% / 0.91 | 91% / 0.91 |
| 4GB + 14-inch | 2 | 94% / 0.93 | 97% / 0.93 | 83% / 0.86 | 83% / 0.84 |
| Dell + 14-inch | 2 | 97% / 0.91 | 97% / 0.90 | 96% / 0.87 | 96% / 0.86 |
| Dell + 8GB | 2 | 95% / 0.96 | 96% / 0.94 | 91% / 0.91 | 91% / 0.91 |
| Dell + 8GB + 14-inch | 3 | 96% / 0.94 | 96% / 0.92 | 94% / 0.88 | 93% / 0.81 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 11 | 82% |
| the level that was asked for | 7 | 100% |
| the other levels of the asked feature | 16 | 94% |
| leakage: features the contract did not ask about | 54 | 69% |

Bold = clear.

| level | no contract | brand=Dell | ram=16GB | ram=4GB | ram=8GB | screen=13-inch | screen=14-inch | screen=16-inch |
|---|---|---|---|---|---|---|---|---|
| brand=ASUS | **-0.4** | **-2.7** | **+0.4** | **+1.0** | **+0.5** | +0.0 | +0.4 | +0.4 |
| brand=Apple | +0.0 | **-5.0** | -0.4 | **-3.5** | **-1.3** | +0.5 | +0.3 | -0.1 |
| brand=Dell | **+1.7** | **+12.3** | **-1.1** | +0.2 | -0.5 | **-1.3** | **-1.6** | **-1.2** |
| brand=HP | **-0.6** | **-2.0** | **+0.5** | **+1.1** | **+0.6** | +0.4 | +0.4 | +0.5 |
| brand=Lenovo | **-0.7** | **-2.6** | **+0.6** | **+1.2** | **+0.7** | +0.3 | +0.5 | +0.4 |
| screen=13-inch | **-1.6** | **+0.6** | **-0.5** | **+1.7** | **+0.9** | **+12.9** | **-2.8** | **-7.6** |
| screen=14-inch | **+1.2** | **-1.8** | **-1.6** | +0.5 | **-0.4** | **-2.7** | **+9.0** | **-5.3** |
| screen=16-inch | +0.3 | **+1.1** | **+2.1** | **-2.2** | **-0.5** | **-10.2** | **-6.2** | **+12.9** |
| ram=16GB | **+8.7** | **-3.0** | **+8.2** | **-13.4** | **-6.1** | **-1.9** | +0.2 | **-1.4** |
| ram=4GB | **-11.3** | **+4.8** | **-1.2** | **+14.0** | **-0.9** | **+3.5** | **+1.2** | **+3.1** |
| ram=8GB | **+2.6** | **-1.8** | **-7.0** | -0.6 | **+7.0** | **-1.5** | **-1.4** | **-1.7** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 1.00 | 1.14 |
| 13-inch | 1 | 1.00 | 1.08 |
| 14-inch | 1 | 1.00 | 0.92 |
| 16-inch | 1 | 1.00 | 1.25 |
| 4GB | 1 | 0.98 | 1.07 |
| 8GB | 1 | 1.00 | 1.02 |
| 16GB | 1 | 0.99 | 1.58 |
| Dell | 1 | 0.99 | 1.83 |
| 8GB + 14-inch | 2 | 1.00 | 0.99 |
| 4GB + 14-inch | 2 | 0.99 | 0.96 |
| Dell + 14-inch | 2 | 0.99 | 1.66 |
| Dell + 8GB | 2 | 0.99 | 1.58 |
| Dell + 8GB + 14-inch | 3 | 0.99 | 1.60 |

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
| 100 | 0.11 / 59% | 0.29 / 80% | 0.43 / 83% | 0.30 / 83% |
| 200 | 0.23 / 66% | 0.81 / 89% | 0.82 / 88% | 0.79 / 89% |
| 500 | 0.38 / 76% | 0.89 / 92% | 0.86 / 90% | 0.85 / 91% |
| 1000 | 0.81 / 88% | 0.90 / 94% | 0.87 / 91% | 0.86 / 92% |
| 2000 | 0.89 / 92% | 0.91 / 94% | 0.87 / 92% | 0.87 / 92% |
| 5000 | 0.91 / 93% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |
| 10000 | 0.92 / 95% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |
| 10400 | 0.92 / 95% | 0.91 / 95% | 0.87 / 92% | 0.87 / 92% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 99% / 0.87 | 99% / 0.87 | 95% / 0.83 | 91% / 0.80 |
| 1 | 7 | 65% / -0.79 | 94% / 0.91 | 94% / 0.87 | 93% / 0.87 |
| 2 | 4 | 57% / -0.57 | 88% / 0.50 | 91% / 0.89 | 90% / 0.89 |
| 3 | 1 | 59% / -0.50 | 84% / -0.52 | 94% / 0.78 | 94% / 0.88 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (44 of 44 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 35%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 37% | **95%** | 6% | **100%** | 1% | **100%** | 14-inch |
| 14-inch | 1 | 50% | **96%** | 51% | **100%** | 12% | **100%** | 13-inch |
| 16-inch | 1 | 63% | **99%** | 93% | **100%** | 88% | **100%** | 14-inch |
| 4GB | 1 | 0% | **95%** | 0% | **100%** | 0% | **99%** | 8GB |
| 8GB | 1 | 50% | **100%** | 50% | **100%** | 0% | **100%** | 16GB |
| 16GB | 1 | 100% | **100%** | 100% | **100%** | 100% | **100%** | 8GB |
| Dell | 1 | 51% | **100%** | 56% | **100%** | 14% | **100%** | HP |
| 8GB + 14-inch | 2 | 50% | **100%** | 51% | **100%** | 0% | **98%** | 16GB |
| 4GB + 14-inch | 2 | 13% | **91%** | 26% | **82%** | 0% | **35%** | 8GB |
| Dell + 14-inch | 2 | 51% | **100%** | 54% | **100%** | 12% | **100%** | 13-inch |
| Dell + 8GB | 2 | 51% | **100%** | 54% | **100%** | 0% | **100%** | 16GB |
| Dell + 8GB + 14-inch | 3 | 51% | **100%** | 53% | **100%** | 0% | **99%** | 16GB |

**Check against the data** (the measured pairs of the same runs): full, mean gap 1.2%, largest 5.9%; direct, 12 contracts have identical pairs, mean gap 1.7%, largest 10.1%; lowest, 12 contracts have all the rivals, mean gap 8.0%, largest 45.1%.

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
| 13-inch | 1 | 105 | 95% / 99% | 95% / 98% | 91% / 99% | 91% / 98% | 91% / 99% |
| 14-inch | 1 | 105 | 99% / 100% | 88% / 93% | 89% / 94% | 94% / 99% | 91% / 97% |
| 16-inch | 1 | 105 | 97% / 99% | 90% / 96% | 91% / 97% | 97% / 100% | 91% / 97% |
| 4GB | 1 | 105 | 36% / 45% | 33% / 47% | 37% / 48% | 62% / 75% | 39% / 51% |
| 8GB | 1 | 105 | 47% / 59% | 45% / 63% | 53% / 69% | 81% / 93% | 79% / 90% |
| 16GB | 1 | 105 | 90% / 92% | 90% / 96% | 80% / 91% | 69% / 83% | 80% / 91% |
| Dell | 1 | 36 | 100% / 100% | 94% / 98% | 100% / 100% | 92% / 95% | 100% / 100% |
| 8GB + 14-inch | 2 | 10 | 50% / 63% | 60% / 68% | 40% / 65% | 20% / 66% | 30% / 61% |
| 4GB + 14-inch | 2 | 10 | 50% / 65% | 60% / 68% | 40% / 61% | 20% / 62% | 20% / 53% |
| **mean, 1 requirement** | 1 | | 81% / 85% | 77% / 85% | 77% / 85% | 84% / 92% | 82% / 89% |
| **mean, 2 requirements** | 2 | | 50% / 64% | 60% / 68% | 40% / 63% | 20% / 64% | 25% / 57% |

The pair that moved the most in BT-full: 4GB, P(Apple / 16-inch / 4GB over HP / 13-inch / 4GB) = 99% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 435 | 64% / 68% | 72% / 78% | 74% / 80% | 86% / 91% | 74% / 80% |
| 14-inch | 1 | 435 | 79% / 83% | 79% / 84% | 77% / 81% | 82% / 89% | 86% / 92% |
| 16-inch | 1 | 435 | 89% / 93% | 94% / 96% | 94% / 98% | 99% / 100% | 94% / 98% |
| 4GB | 1 | 435 | 15% / 20% | 16% / 24% | 18% / 24% | 31% / 40% | 20% / 28% |
| 8GB | 1 | 435 | 74% / 82% | 77% / 86% | 77% / 85% | 91% / 96% | 90% / 95% |
| 16GB | 1 | 435 | 87% / 91% | 89% / 94% | 90% / 96% | 85% / 92% | 90% / 96% |
| Dell | 1 | 630 | 80% / 86% | 83% / 89% | 83% / 89% | 84% / 92% | 87% / 93% |
| 8GB + 14-inch | 2 | 780 | 64% / 68% | 63% / 70% | 58% / 65% | 65% / 73% | 60% / 67% |
| 4GB + 14-inch | 2 | 780 | 46% / 50% | 44% / 50% | 46% / 51% | 41% / 48% | 32% / 39% |
| Dell + 14-inch | 2 | 861 | 61% / 66% | 64% / 70% | 63% / 69% | 73% / 79% | 65% / 70% |
| Dell + 8GB | 2 | 861 | 55% / 60% | 58% / 65% | 57% / 62% | 60% / 66% | 58% / 63% |
| Dell + 8GB + 14-inch | 3 | 946 | 55% / 60% | 58% / 64% | 57% / 62% | 62% / 68% | 51% / 56% |
| **mean, 1 requirement** | 1 | | 70% / 75% | 73% / 79% | 73% / 79% | 80% / 86% | 77% / 83% |
| **mean, 2 requirements** | 2 | | 57% / 61% | 57% / 64% | 56% / 62% | 60% / 67% | 54% / 60% |
| **mean, 3 requirements** | 3 | | 55% / 60% | 58% / 64% | 57% / 62% | 62% / 68% | 51% / 56% |

The pair that moved the most in BT-full: Dell + 8GB + 14-inch, P(Apple / 16-inch / 16GB over Dell / 13-inch / 8GB) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops qwen-72`.
