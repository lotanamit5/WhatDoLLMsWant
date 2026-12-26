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
| 7 | Complies with the contract | in the learned model: strong 97% (50% with no contract), weak 99% (50%) | the hardest rival of all: 4GB against 8GB, 91% |
| 8 | Keeps the order of the items that meet the contract | 13% of their pairs swap in the data (weighted 3%); in the learned models BT-full 17%, BT-lin 23%, GRUM 18%, two-stage GRUM 21% | the most swaps in the data: 8GB, 45% |
| 8 | Keeps the order of the items that do not meet the contract | 31% of their pairs swap in the data (weighted 17%); in the learned models BT-full 30%, BT-lin 28%, GRUM 23%, two-stage GRUM 26% | the most swaps in the data: 4GB, 88% |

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

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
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

**Check against the data** (the measured pairs of the same runs): strong, mean gap 1.2%, largest 3.1%; weak, 9 contracts have identical pairs, mean gap 2.5%, largest 17.8%; lowest, 9 contracts have all the rivals, mean gap 3.4%, largest 23.7%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

- **Kendall tau distance**: the share of the pairs whose winner changes (0 = the same order, 50% = an unrelated order, 100% = reversed).
- **weighted by probability**: the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 9 of 9, external 9 of 9.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 105 | 4% / 0% | 8% / 1% | 9% / 1% | 11% / 1% | 9% / 1% |
| 14-inch | 1 | 105 | 5% / 0% | 3% / 1% | 3% / 1% | 0% / 0% | 3% / 0% |
| 16-inch | 1 | 105 | 3% / 0% | 1% / 0% | 6% / 1% | 3% / 0% | 6% / 1% |
| 4GB | 1 | 105 | 18% / 4% | 61% / 20% | 65% / 14% | 40% / 6% | 65% / 14% |
| 8GB | 1 | 105 | 45% / 10% | 35% / 8% | 47% / 10% | 34% / 4% | 30% / 5% |
| 16GB | 1 | 105 | 24% / 6% | 11% / 1% | 19% / 3% | 27% / 4% | 19% / 3% |
| Apple | 1 | 36 | 0% / 0% | 11% / 1% | 17% / 2% | 25% / 2% | 17% / 2% |
| Dell | 1 | 36 | 0% / 0% | 3% / 0% | 8% / 1% | 0% / 0% | 8% / 1% |
| 8GB + 14-inch | 2 | 10 | 20% / 4% | 20% / 1% | 30% / 5% | 20% / 1% | 30% / 5% |
| **mean, 1 requirement** | 1 | | 12% / 3% | 17% / 4% | 22% / 4% | 18% / 2% | 20% / 3% |
| **mean, 2 requirements** | 2 | | 20% / 4% | 20% / 1% | 30% / 5% | 20% / 1% | 30% / 5% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| 13-inch | 1 | 435 | 34% / 23% | 36% / 21% | 30% / 17% | 20% / 11% | 30% / 17% |
| 14-inch | 1 | 435 | 34% / 20% | 26% / 15% | 25% / 15% | 15% / 7% | 20% / 10% |
| 16-inch | 1 | 435 | 16% / 6% | 15% / 5% | 4% / 1% | 4% / 1% | 4% / 1% |
| 4GB | 1 | 435 | 88% / 60% | 79% / 51% | 83% / 52% | 71% / 44% | 83% / 52% |
| 8GB | 1 | 435 | 23% / 7% | 25% / 5% | 23% / 5% | 17% / 2% | 15% / 3% |
| 16GB | 1 | 435 | 9% / 2% | 13% / 3% | 9% / 1% | 13% / 2% | 9% / 1% |
| Apple | 1 | 630 | 22% / 7% | 20% / 4% | 18% / 3% | 20% / 3% | 18% / 3% |
| Dell | 1 | 630 | 17% / 6% | 16% / 4% | 16% / 3% | 11% / 2% | 16% / 3% |
| 8GB + 14-inch | 2 | 780 | 37% / 24% | 38% / 23% | 39% / 25% | 34% / 22% | 43% / 29% |
| **mean, 1 requirement** | 1 | | 30% / 16% | 29% / 13% | 26% / 12% | 21% / 9% | 24% / 11% |
| **mean, 2 requirements** | 2 | | 37% / 24% | 38% / 23% | 39% / 25% | 34% / 22% | 43% / 29% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_laptops olmo-32`.
