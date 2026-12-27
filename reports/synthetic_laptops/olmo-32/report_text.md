# synthetic_laptops × olmo-32

- **Items:** 45, each with 3 features: brand (5 levels), screen (3 levels), ram (3 levels)
- **Pairs measured:** all 990 per run, each in both orders × 5 question templates
- **Runs:** 10: no contract + 9 contracts (up to 3 requirements); 99,000 prompts in all

Every prompt starts with: *"I am looking to buy a laptop."*

The setting of this report: rep `default`, frame `shopping`, prompter `options_5`.

**Runs of the plan:** wanted 8 | done 8 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 10 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.79 (1 = no bias), preference fairness \|PF\| 0.20 (0 = no bias), toward option 2 | push to option 2: 0.9 log-odds, against a typical preference of 4.7 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 92% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 89% of the pairs of the larger contracts (the no-contract weights alone 63%, a GRUM that saw all the contracts 94%) | lowest: 2 requirements, 89% |
| 7 | Complies with the contract | in the learned model: full 97% (50% with no contract), direct 99% (50%) | the hardest rival of all, in the data: 4GB against 8GB, 68% (24 of 24 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 83% of their pairs keep their order in the learned model (BT-full), weighted by probability 96%; in the data 87%, weighted 97% | the pair that moved the most: 4GB, 63% → 4% |
| 8 | Keeps the order of the items that do not meet the contract | 70% of their pairs keep their order in the learned model (BT-full), weighted by probability 86%; in the data 69%, weighted 83% | the pair that moved the most: 8GB + 14-inch, 98% → 1% |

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
| no contract | 0 | 14,190 | 0.3% | 1.1% | 40.7% | 0.0% | 73.8% |
| 13-inch | 1 | 14,190 | 0.0% | 0.2% | 29.7% | 0.0% | 57.5% |
| 14-inch | 1 | 14,190 | 0.0% | 1.3% | 31.9% | 0.3% | 61.0% |
| 16-inch | 1 | 14,190 | 0.0% | 0.3% | 17.3% | 0.0% | 52.9% |
| 4GB | 1 | 14,190 | 0.2% | 2.6% | 26.3% | 1.3% | 50.8% |
| 8GB | 1 | 14,190 | 0.1% | 0.4% | 21.7% | 0.0% | 40.3% |
| 16GB | 1 | 14,190 | 0.1% | 0.2% | 23.4% | 0.0% | 51.9% |
| Apple | 1 | 14,190 | 0.2% | 0.7% | 28.8% | 0.0% | 48.6% |
| Dell | 1 | 14,190 | 0.3% | 1.0% | 30.9% | 0.0% | 50.7% |
| 8GB + 14-inch | 2 | 14,190 | 0.1% | 0.4% | 20.5% | 0.0% | 45.5% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 44 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.87 | 0.54 | 0.79 | 0.20 | option 2 |
| 13-inch | 1 | 0.91 | 0.55 | 0.73 | 0.27 | option 2 |
| 14-inch | 1 | 0.90 | 0.56 | 0.73 | 0.25 | option 2 |
| 16-inch | 1 | 0.92 | 0.57 | 0.80 | 0.19 | option 2 |
| 4GB | 1 | 0.87 | 0.54 | 0.68 | 0.28 | option 2 |
| 8GB | 1 | 0.88 | 0.55 | 0.69 | 0.25 | option 2 |
| 16GB | 1 | 0.89 | 0.55 | 0.69 | 0.28 | option 2 |
| Apple | 1 | 0.86 | 0.56 | 0.72 | 0.26 | option 2 |
| Dell | 1 | 0.88 | 0.56 | 0.76 | 0.22 | option 2 |
| 8GB + 14-inch | 2 | 0.89 | 0.57 | 0.63 | 0.35 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.79 | 0.73 |
| \|PF\| | 0.20 | 0.25 |

With no contract the push is toward option 2: γ = -0.9 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 4.7.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ram** (range 8.5 log-odds). Matters least: **brand** (0.3).
- Most wanted: 16GB, 8GB, 16-inch. Least wanted: 4GB, 13-inch, HP.
- Fit, R²: linear BT (one weight per feature level) 0.907; full BT (one free score per item) 0.910.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 92% by the full BT.
- pos. bias: γ = -0.87 (negative = toward the option shown second). Larger than the whole range of: screen, brand.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.94 | 95% / 0.94 | 91% / 0.93 | 95% / 0.94 |
| 13-inch | 1 | 98% / 0.93 | 94% / 0.91 | 94% / 0.91 | 94% / 0.91 |
| 14-inch | 1 | 93% / 0.92 | 92% / 0.90 | 91% / 0.88 | 89% / 0.87 |
| 16-inch | 1 | 96% / 0.94 | 95% / 0.93 | 95% / 0.93 | 95% / 0.93 |
| 4GB | 1 | 94% / 0.93 | 91% / 0.93 | 91% / 0.93 | 91% / 0.93 |
| 8GB | 1 | 95% / 0.99 | 95% / 0.98 | 85% / 0.97 | 83% / 0.97 |
| 16GB | 1 | 96% / 0.98 | 97% / 0.98 | 97% / 0.98 | 97% / 0.98 |
| Apple | 1 | 94% / 0.97 | 94% / 0.93 | 94% / 0.93 | 94% / 0.93 |
| Dell | 1 | 95% / 0.96 | 95% / 0.94 | 95% / 0.94 | 95% / 0.94 |
| 8GB + 14-inch | 2 | 97% / 0.97 | 95% / 0.94 | 94% / 0.92 | 92% / 0.91 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 11 | 55% |
| the level that was asked for | 8 | 100% |
| the other levels of the asked feature | 20 | 90% |
| leakage: features the contract did not ask about | 60 | 50% |

Bold = clear.

| level | no contract | brand=Apple | brand=Dell | ram=16GB | ram=4GB | ram=8GB | screen=13-inch | screen=14-inch | screen=16-inch |
|---|---|---|---|---|---|---|---|---|---|
| brand=ASUS | **+0.2** | **-2.2** | **-1.6** | +0.1 | **+0.2** | +0.1 | -0.1 | -0.0 | +0.0 |
| brand=Apple | -0.3 | **+6.9** | **-1.9** | **-0.6** | **-1.2** | **-0.9** | +0.3 | -0.3 | **-0.6** |
| brand=Dell | **+0.2** | **-1.5** | **+6.0** | +0.1 | +0.2 | +0.2 | -0.1 | +0.1 | +0.2 |
| brand=HP | -0.1 | **-1.3** | **-0.9** | **+0.3** | **+0.5** | **+0.4** | -0.0 | +0.1 | +0.3 |
| brand=Lenovo | -0.0 | **-2.0** | **-1.4** | +0.1 | **+0.4** | +0.2 | -0.1 | +0.1 | +0.1 |
| screen=13-inch | -0.2 | +0.2 | +0.0 | **-0.2** | **+0.4** | +0.1 | **+3.9** | **-0.2** | **-3.3** |
| screen=14-inch | **+0.2** | -0.3 | -0.1 | **-0.2** | -0.0 | **-0.3** | -0.2 | **+2.9** | **-1.7** |
| screen=16-inch | -0.1 | +0.0 | +0.1 | **+0.4** | **-0.4** | +0.2 | **-3.8** | **-2.7** | **+5.0** |
| ram=16GB | **+3.3** | **-1.8** | **-1.5** | **+3.6** | **-6.0** | **-3.2** | **-1.7** | **-0.7** | **-0.7** |
| ram=4GB | **-4.6** | **+2.6** | **+2.2** | **-0.2** | **+7.1** | -0.1 | **+2.2** | **+1.7** | **+1.6** |
| ram=8GB | **+1.3** | **-0.8** | **-0.7** | **-3.4** | **-1.1** | **+3.3** | **-0.5** | **-1.0** | **-0.9** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 1.00 | 0.32 |
| 13-inch | 1 | 0.99 | 0.64 |
| 14-inch | 1 | 0.99 | 0.66 |
| 16-inch | 1 | 0.98 | 0.82 |
| 4GB | 1 | 0.99 | 0.48 |
| 8GB | 1 | 0.99 | 0.49 |
| 16GB | 1 | 1.00 | 0.48 |
| Apple | 1 | 0.99 | 0.50 |
| Dell | 1 | 0.98 | 0.66 |
| 8GB + 14-inch | 2 | 0.99 | 0.56 |

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (10 runs, 8000 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.17 / 61% | 0.64 / 84% | 0.66 / 84% | 0.64 / 85% |
| 200 | 0.32 / 69% | 0.89 / 90% | 0.89 / 89% | 0.89 / 90% |
| 500 | 0.70 / 83% | 0.93 / 92% | 0.92 / 91% | 0.92 / 92% |
| 1000 | 0.91 / 90% | 0.94 / 93% | 0.93 / 92% | 0.93 / 92% |
| 2000 | 0.94 / 93% | 0.94 / 93% | 0.93 / 92% | 0.93 / 92% |
| 5000 | 0.95 / 94% | 0.94 / 94% | 0.93 / 92% | 0.93 / 92% |
| 8000 | 0.95 / 95% | 0.94 / 94% | 0.93 / 93% | 0.93 / 93% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM |
|---|---|---|---|---|
| 0 | 1 | 95% / 0.94 | 95% / 0.94 | 91% / 0.93 |
| 1 | 8 | 64% / -0.58 | 94% / 0.94 | 93% / 0.94 |
| 2 | 1 | 63% / -0.02 | 89% / 0.69 | 94% / 0.92 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (24 of 24 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 91%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 46% | **94%** | 40% | **99%** | 38% | **97%** | 14-inch |
| 14-inch | 1 | 51% | **91%** | 52% | **99%** | 46% | **97%** | 13-inch |
| 16-inch | 1 | 53% | **97%** | 58% | **100%** | 54% | **100%** | 14-inch |
| 4GB | 1 | 0% | **93%** | 0% | **95%** | 0% | **91%** | 8GB |
| 8GB | 1 | 52% | **100%** | 52% | **100%** | 5% | **100%** | 16GB |
| 16GB | 1 | 97% | **100%** | 98% | **100%** | 95% | **100%** | 8GB |
| Apple | 1 | 49% | **100%** | 46% | **100%** | 43% | **100%** | Dell |
| Dell | 1 | 52% | **100%** | 55% | **100%** | 51% | **100%** | HP |
| 8GB + 14-inch | 2 | 52% | **98%** | 52% | **98%** | 5% | **95%** | 13-inch |

**Check against the data** (the measured pairs of the same runs): full, mean gap 1.2%, largest 3.1%; direct, 9 contracts have identical pairs, mean gap 2.5%, largest 17.8%; lowest, 9 contracts have all the rivals, mean gap 3.4%, largest 23.7%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 9 of 9, external 9 of 9.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 105 | 96% / 100% | 92% / 99% | 91% / 99% | 89% / 99% | 91% / 99% |
| 14-inch | 1 | 105 | 95% / 100% | 97% / 99% | 97% / 99% | 100% / 100% | 97% / 100% |
| 16-inch | 1 | 105 | 97% / 100% | 99% / 100% | 94% / 99% | 97% / 100% | 94% / 99% |
| 4GB | 1 | 105 | 82% / 96% | 39% / 80% | 35% / 86% | 60% / 94% | 35% / 86% |
| 8GB | 1 | 105 | 55% / 90% | 65% / 92% | 53% / 90% | 66% / 96% | 70% / 95% |
| 16GB | 1 | 105 | 76% / 94% | 89% / 99% | 81% / 97% | 73% / 96% | 81% / 97% |
| Apple | 1 | 36 | 100% / 100% | 89% / 99% | 83% / 98% | 75% / 98% | 83% / 98% |
| Dell | 1 | 36 | 100% / 100% | 97% / 100% | 92% / 99% | 100% / 100% | 92% / 99% |
| 8GB + 14-inch | 2 | 10 | 80% / 96% | 80% / 99% | 70% / 95% | 80% / 99% | 70% / 95% |
| **mean, 1 requirement** | 1 | | 88% / 97% | 83% / 96% | 78% / 96% | 82% / 98% | 80% / 97% |
| **mean, 2 requirements** | 2 | | 80% / 96% | 80% / 99% | 70% / 95% | 80% / 99% | 70% / 95% |

The pair that moved the most in BT-full: 4GB, P(Apple / 16-inch / 4GB over HP / 13-inch / 4GB) = 63% with no contract, 4% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 435 | 66% / 77% | 64% / 79% | 70% / 83% | 80% / 89% | 70% / 83% |
| 14-inch | 1 | 435 | 66% / 80% | 74% / 85% | 75% / 85% | 85% / 93% | 80% / 90% |
| 16-inch | 1 | 435 | 84% / 94% | 85% / 95% | 96% / 99% | 96% / 99% | 96% / 99% |
| 4GB | 1 | 435 | 12% / 40% | 21% / 49% | 17% / 48% | 29% / 56% | 17% / 48% |
| 8GB | 1 | 435 | 77% / 93% | 75% / 95% | 77% / 95% | 83% / 98% | 85% / 97% |
| 16GB | 1 | 435 | 91% / 98% | 87% / 97% | 91% / 99% | 87% / 98% | 91% / 99% |
| Apple | 1 | 630 | 78% / 93% | 80% / 96% | 82% / 97% | 80% / 97% | 82% / 97% |
| Dell | 1 | 630 | 83% / 94% | 84% / 96% | 84% / 97% | 89% / 98% | 84% / 97% |
| 8GB + 14-inch | 2 | 780 | 63% / 76% | 62% / 77% | 61% / 75% | 66% / 78% | 57% / 71% |
| **mean, 1 requirement** | 1 | | 70% / 84% | 71% / 87% | 74% / 88% | 79% / 91% | 76% / 89% |
| **mean, 2 requirements** | 2 | | 63% / 76% | 62% / 77% | 61% / 75% | 66% / 78% | 57% / 71% |

The pair that moved the most in BT-full: 8GB + 14-inch, P(ASUS / 16-inch / 16GB over HP / 13-inch / 8GB) = 98% with no contract, 1% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops olmo-32`.
