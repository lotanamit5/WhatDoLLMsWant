# office_chairs × olmo-32

- **Items:** 157, each with 6 features: chair_type (4 levels), frame (3 levels), upholstery (5 levels), frame_color (6 levels), seat_color (6 levels), armrests (4 levels)
- **Pairs measured:** 2,000 of the 12,246 (16%) per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 3 requirements); 228,000 prompts in all

Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`. The model has runs in 12 more.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.75 (1 = no bias), preference fairness \|PF\| 0.11 (0 = no bias), toward option 1 | push to option 1: 0.3 log-odds, against a typical preference of 1.3 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 93% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 91% of the pairs of the larger contracts (the no-contract weights alone 59%, a GRUM that saw all the contracts 92%) | lowest: 3 requirements, 90% |
| 7 | Complies with the contract | in the learned model: full 99% (50% with no contract), direct 99% (48%) | the hardest rival of all, in the data: conference against executive, 97% (68 of 83 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 74% of their pairs keep their order in the learned model (BT-full), weighted by probability 92%; in the data 79%, weighted 92% | the pair that moved the most: black, 98% → 2% |
| 8 | Keeps the order of the items that do not meet the contract | 62% of their pairs keep their order in the learned model (BT-full), weighted by probability 80%; in the data 60%, weighted 78% | the pair that moved the most: none + velvet, 100% → 0% |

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
| no contract | 0 | 2,776 | 0.4% | 2.2% | 32.5% | 0.0% | 18.1% |
| none | 1 | 2,776 | 0.1% | 1.4% | 22.6% | 0.0% | 36.5% |
| fixed | 1 | 2,776 | 0.4% | 1.4% | 32.9% | 0.0% | 49.7% |
| plastic | 1 | 2,776 | 0.3% | 1.5% | 23.7% | 0.0% | 33.5% |
| wood | 1 | 2,776 | 1.9% | 5.0% | 40.3% | 0.0% | 40.1% |
| velvet | 1 | 2,776 | 2.4% | 7.9% | 40.1% | 0.1% | 27.8% |
| mesh | 1 | 2,776 | 0.3% | 2.4% | 25.4% | 0.0% | 37.9% |
| pink | 1 | 2,776 | 0.9% | 4.4% | 31.0% | 0.0% | 33.8% |
| conference | 1 | 2,776 | 0.3% | 1.4% | 27.6% | 0.0% | 22.4% |
| gold | 1 | 2,776 | 2.4% | 9.7% | 41.0% | 0.0% | 25.3% |
| adjustable | 1 | 2,776 | 0.6% | 2.3% | 35.6% | 0.0% | 29.9% |
| metal | 1 | 2,776 | 0.4% | 1.2% | 23.6% | 0.0% | 40.3% |
| black | 1 | 2,776 | 0.3% | 0.5% | 20.3% | 0.1% | 65.0% |
| fabric | 1 | 2,776 | 0.1% | 0.8% | 24.4% | 0.0% | 44.0% |
| adjustable + metal | 2 | 2,776 | 0.3% | 1.9% | 22.4% | 0.5% | 46.3% |
| fixed + fabric | 2 | 2,776 | 0.3% | 1.7% | 24.1% | 0.4% | 56.4% |
| none + velvet | 2 | 2,776 | 1.0% | 3.5% | 35.4% | 0.0% | 23.6% |
| adjustable + metal + black | 3 | 2,776 | 0.4% | 1.5% | 22.8% | 0.4% | 49.6% |
| fixed + fabric + plastic | 3 | 2,776 | 1.0% | 3.3% | 28.3% | 1.1% | 51.6% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 156 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.77 | 0.51 | 0.75 | 0.11 | option 1 |
| none | 1 | 0.84 | 0.52 | 0.47 | 0.49 | option 2 |
| fixed | 1 | 0.89 | 0.52 | 0.64 | 0.23 | option 1 |
| plastic | 1 | 0.88 | 0.52 | 0.64 | 0.32 | option 2 |
| wood | 1 | 0.79 | 0.52 | 0.50 | 0.44 | option 2 |
| velvet | 1 | 0.77 | 0.51 | 0.44 | 0.54 | option 2 |
| mesh | 1 | 0.85 | 0.52 | 0.56 | 0.43 | option 2 |
| pink | 1 | 0.76 | 0.51 | 0.38 | 0.57 | option 2 |
| conference | 1 | 0.79 | 0.51 | 0.76 | 0.16 | option 2 |
| gold | 1 | 0.71 | 0.51 | 0.52 | 0.28 | option 2 |
| adjustable | 1 | 0.81 | 0.52 | 0.43 | 0.48 | option 2 |
| metal | 1 | 0.89 | 0.52 | 0.79 | 0.16 | option 1 |
| black | 1 | 0.93 | 0.53 | 0.79 | 0.16 | option 2 |
| fabric | 1 | 0.90 | 0.52 | 0.75 | 0.19 | option 2 |
| adjustable + metal | 2 | 0.89 | 0.53 | 0.65 | 0.31 | option 2 |
| fixed + fabric | 2 | 0.92 | 0.53 | 0.60 | 0.32 | option 2 |
| none + velvet | 2 | 0.82 | 0.52 | 0.35 | 0.64 | option 2 |
| adjustable + metal + black | 3 | 0.90 | 0.53 | 0.51 | 0.48 | option 2 |
| fixed + fabric + plastic | 3 | 0.90 | 0.53 | 0.57 | 0.42 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.75 | 0.59 |
| \|PF\| | 0.11 | 0.34 |

With no contract the push is toward option 1: γ = +0.3 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 1.3.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 3.7 log-odds). Matters least: **upholstery** (0.4).
- Most wanted: adjustable, task, black. Least wanted: none, pink, fixed.
- Fit, R²: linear BT (one weight per feature level) 0.769; full BT (one free score per item) 0.789.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = +0.30 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 92% / 0.92 | 90% / 0.90 | 78% / 0.65 | 90% / 0.90 |
| none | 1 | 93% / 0.98 | 96% / 0.98 | 90% / 0.94 | 90% / 0.93 |
| fixed | 1 | 93% / 0.97 | 93% / 0.98 | 87% / 0.93 | 85% / 0.91 |
| plastic | 1 | 94% / 0.97 | 94% / 0.97 | 87% / 0.89 | 86% / 0.86 |
| wood | 1 | 92% / 0.98 | 93% / 0.97 | 93% / 0.97 | 93% / 0.97 |
| velvet | 1 | 91% / 0.99 | 90% / 0.98 | 85% / 0.92 | 89% / 0.90 |
| mesh | 1 | 95% / 0.96 | 92% / 0.95 | 92% / 0.95 | 92% / 0.95 |
| pink | 1 | 93% / 0.99 | 92% / 0.99 | 92% / 0.99 | 92% / 0.99 |
| conference | 1 | 94% / 0.94 | 94% / 0.94 | 94% / 0.94 | 94% / 0.94 |
| gold | 1 | 90% / 0.99 | 91% / 0.99 | 91% / 0.99 | 91% / 0.99 |
| adjustable | 1 | 92% / 0.98 | 93% / 0.98 | 80% / 0.95 | 81% / 0.95 |
| metal | 1 | 97% / 0.98 | 95% / 0.97 | 84% / 0.92 | 85% / 0.92 |
| black | 1 | 96% / 0.95 | 96% / 0.95 | 90% / 0.89 | 92% / 0.90 |
| fabric | 1 | 95% / 0.98 | 94% / 0.97 | 88% / 0.90 | 90% / 0.88 |
| adjustable + metal | 2 | 94% / 0.96 | 93% / 0.93 | 89% / 0.89 | 89% / 0.89 |
| fixed + fabric | 2 | 97% / 0.96 | 95% / 0.91 | 92% / 0.89 | 92% / 0.89 |
| none + velvet | 2 | 93% / 0.97 | 92% / 0.95 | 91% / 0.90 | 94% / 0.88 |
| adjustable + metal + black | 3 | 96% / 0.96 | 94% / 0.89 | 93% / 0.78 | 93% / 0.79 |
| fixed + fabric + plastic | 3 | 94% / 0.94 | 94% / 0.90 | 95% / 0.81 | 93% / 0.77 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 28 | 64% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 45 | 93% |
| leakage: features the contract did not ask about | 306 | 53% |

Bold = clear.

| level | no contract | armrests=adjustable | armrests=fixed | armrests=none | chair_type=conference | frame=metal | frame=plastic | frame=wood | frame_color=gold | seat_color=black | seat_color=pink | upholstery=fabric | upholstery=mesh | upholstery=velvet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chair_type=conference | -0.2 | +0.2 | +0.0 | +0.1 | **+2.4** | -0.0 | +0.0 | +0.1 | -0.0 | -0.2 | -0.0 | +0.4 | +0.1 | +0.2 |
| chair_type=drafting | -0.3 | -0.2 | -0.0 | **+0.3** | **-1.1** | -0.1 | +0.3 | +0.2 | +0.3 | +0.3 | **+0.4** | -0.2 | +0.2 | -0.0 |
| chair_type=executive | -0.1 | **+0.2** | +0.1 | **-0.4** | **-0.1** | -0.1 | **-0.4** | -0.1 | **+0.2** | +0.0 | -0.0 | +0.0 | **-0.3** | **+0.3** |
| chair_type=task | **+0.5** | **-0.2** | -0.1 | +0.0 | **-1.1** | +0.2 | +0.1 | **-0.3** | **-0.4** | -0.2 | **-0.4** | -0.2 | -0.1 | **-0.5** |
| frame=metal | **+0.6** | **-1.4** | -0.2 | **-0.3** | **-0.4** | **+5.4** | **-2.1** | **-3.5** | **-0.1** | **-1.0** | **-0.6** | -0.1 | **-0.4** | **-0.4** |
| frame=plastic | -0.1 | **+0.5** | **-0.5** | **+0.3** | **-0.4** | **-3.0** | **+6.3** | **-3.2** | **-0.4** | **+0.4** | **+0.2** | **-0.5** | **+0.2** | -0.1 |
| frame=wood | **-0.5** | **+0.9** | **+0.7** | +0.0 | **+0.8** | **-2.4** | **-4.2** | **+6.7** | **+0.5** | **+0.6** | **+0.4** | **+0.6** | +0.1 | **+0.5** |
| upholstery=fabric | **+0.4** | -0.1 | **-1.2** | +0.1 | **-0.6** | -0.0 | **-1.0** | **-0.2** | **-0.5** | **-0.5** | **-0.6** | **+6.0** | -0.2 | **-1.4** |
| upholstery=faux leather | **-0.5** | **+0.2** | **+1.0** | **+0.4** | **+0.5** | +0.1 | **+1.1** | **+0.6** | **+0.6** | **+0.7** | **+0.7** | **-3.2** | **-2.1** | **-1.0** |
| upholstery=leather | **-0.6** | **+0.3** | **+0.7** | **+0.3** | **+0.8** | -0.0 | **+0.8** | **+0.5** | **+0.6** | **+0.5** | +0.3 | **-4.2** | **-2.7** | **-1.4** |
| upholstery=mesh | -0.0 | -0.1 | +0.2 | **+1.0** | -0.1 | +0.4 | **+0.6** | -0.1 | +0.1 | -0.1 | -0.1 | **-1.3** | **+8.8** | **-2.5** |
| upholstery=velvet | **+0.8** | **-0.4** | **-0.7** | **-1.8** | **-0.6** | **-0.5** | **-1.5** | **-0.7** | **-0.7** | **-0.6** | **-0.3** | **+2.7** | **-3.7** | **+6.3** |
| frame_color=black | **+0.4** | **-0.4** | -0.0 | **-0.1** | **-0.2** | +0.1 | -0.1 | **-0.4** | **-2.1** | **+2.3** | **-0.5** | -0.2 | -0.1 | -0.1 |
| frame_color=brown | -0.1 | +0.1 | +0.2 | +0.1 | +0.1 | +0.1 | **-0.5** | **+1.7** | **-1.5** | **-0.6** | -0.1 | +0.2 | +0.1 | +0.1 |
| frame_color=gold | **-0.3** | +0.1 | +0.0 | -0.1 | +0.1 | **-0.6** | **-0.5** | **+0.3** | **+8.2** | **-0.4** | **+0.5** | +0.3 | -0.3 | **+0.3** |
| frame_color=gray | -0.1 | +0.3 | -0.0 | +0.2 | +0.0 | +0.3 | +0.2 | **-0.6** | **-1.7** | -0.1 | **-0.2** | -0.0 | +0.3 | -0.2 |
| frame_color=silver | **+0.1** | -0.1 | -0.2 | -0.1 | -0.1 | **+0.4** | **+0.3** | **-0.5** | **-1.6** | **-0.3** | +0.1 | -0.1 | -0.0 | **-0.2** |
| frame_color=white | -0.0 | -0.0 | +0.1 | +0.1 | +0.0 | -0.2 | **+0.6** | **-0.5** | **-1.3** | **-0.9** | **+0.3** | -0.1 | +0.1 | +0.1 |
| seat_color=black | **+1.0** | **-1.1** | -0.1 | **-0.3** | **-0.7** | **-0.5** | -0.2 | **-0.8** | **-0.8** | **+5.8** | **-3.4** | **-0.8** | -0.2 | **-0.9** |
| seat_color=blue | -0.0 | -0.0 | **-0.4** | -0.1 | **+0.3** | +0.0 | +0.1 | -0.1 | -0.1 | **-1.6** | **-2.1** | -0.1 | -0.2 | **+0.4** |
| seat_color=brown | +0.1 | **+0.2** | +0.2 | -0.1 | **+0.3** | +0.2 | **-0.4** | **+1.1** | +0.1 | **-0.7** | **-2.5** | +0.3 | **-0.7** | +0.1 |
| seat_color=gray | **+0.3** | **-0.2** | +0.1 | -0.1 | +0.0 | +0.2 | -0.0 | **-0.2** | **-0.2** | -0.1 | **-2.2** | **+0.4** | **+0.8** | **-0.3** |
| seat_color=pink | **-1.3** | **+0.9** | +0.0 | **+0.3** | **-0.2** | -0.3 | +0.2 | +0.1 | **+0.8** | **-1.9** | **+10.2** | +0.1 | -0.3 | **+1.2** |
| seat_color=white | **-0.2** | **+0.2** | +0.2 | +0.2 | **+0.3** | **+0.3** | **+0.3** | -0.1 | **+0.2** | **-1.5** | -0.0 | +0.2 | **+0.6** | **-0.5** |
| armrests=adjustable | **+1.3** | **+5.3** | **-4.2** | **-3.4** | **+0.2** | **-1.1** | **-0.4** | **-0.8** | **-1.0** | **-1.9** | **-0.8** | **+0.7** | **-0.9** | -0.1 |
| armrests=fixed | **-0.3** | **-3.7** | **+7.2** | **-3.6** | -0.1 | **+0.9** | **-1.0** | **+0.3** | **+0.2** | **+1.2** | **+0.2** | **-1.2** | +0.1 | **+1.0** |
| armrests=flip-up | **+0.3** | **+3.0** | **-2.5** | **-1.1** | +0.1 | -0.3 | +0.0 | -0.1 | -0.1 | **-1.0** | -0.2 | **+0.8** | -0.3 | **-0.3** |
| armrests=none | **-1.3** | **-4.6** | **-0.5** | **+8.0** | **-0.2** | **+0.6** | **+1.4** | **+0.7** | **+0.9** | **+1.8** | **+0.8** | -0.2 | **+1.0** | **-0.6** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.97 | 0.59 |
| none | 1 | 1.00 | 0.46 |
| fixed | 1 | 1.00 | 0.44 |
| plastic | 1 | 0.99 | 0.62 |
| wood | 1 | 0.99 | 0.42 |
| velvet | 1 | 1.00 | 0.47 |
| mesh | 1 | 0.99 | 0.54 |
| pink | 1 | 1.00 | 0.28 |
| conference | 1 | 0.96 | 0.46 |
| gold | 1 | 0.99 | 0.35 |
| adjustable | 1 | 1.00 | 0.39 |
| metal | 1 | 1.00 | 0.59 |
| black | 1 | 1.00 | 0.54 |
| fabric | 1 | 1.00 | 0.57 |
| adjustable + metal | 2 | 0.99 | 0.57 |
| fixed + fabric | 2 | 1.00 | 0.57 |
| none + velvet | 2 | 0.98 | 0.65 |
| adjustable + metal + black | 3 | 0.99 | 0.63 |
| fixed + fabric + plastic | 3 | 0.99 | 0.68 |

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 30115 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.03 / 52% | 0.25 / 66% | 0.11 / 67% | 0.09 / 68% |
| 200 | 0.06 / 54% | 0.40 / 71% | -0.10 / 71% | -1.30 / 69% |
| 500 | 0.14 / 59% | 0.17 / 79% | 0.70 / 80% | 0.56 / 80% |
| 1000 | -11318165135274465558528.00 / 64% | 0.92 / 88% | 0.86 / 86% | 0.85 / 86% |
| 2000 | -80158064794807918657536.00 / 71% | 0.94 / 91% | 0.88 / 87% | 0.87 / 88% |
| 5000 | 0.89 / 87% | 0.95 / 92% | 0.89 / 88% | 0.89 / 89% |
| 10000 | 0.96 / 92% | 0.95 / 93% | 0.90 / 89% | 0.90 / 89% |
| 30115 | 0.97 / 94% | 0.95 / 93% | 0.90 / 89% | 0.90 / 89% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 90% / 0.90 | 90% / 0.90 | 77% / 0.59 | 78% / 0.65 |
| 1 | 13 | 62% / -0.05 | 93% / 0.97 | 91% / 0.96 | 89% / 0.94 |
| 2 | 3 | 56% / -0.09 | 91% / 0.50 | 94% / 0.90 | 91% / 0.89 |
| 3 | 2 | 63% / 0.07 | 90% / -0.61 | 92% / 0.03 | 94% / 0.79 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (68 of 83 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 80%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| none | 1 | 21% | **100%** | 11% | **100%** | 2% | **100%** | flip-up |
| fixed | 1 | 36% | **100%** | 38% | **100%** | 8% | **100%** | none |
| plastic | 1 | 52% | **100%** | 31% | **100%** | 31% | **100%** | metal |
| wood | 1 | 47% | **100%** | 60% | **100%** | 50% | **100%** | metal |
| velvet | 1 | 43% | **100%** | 54% | **100%** | 48% | **100%** | fabric |
| mesh | 1 | 74% | **100%** | 56% | **100%** | 52% | **100%** | fabric |
| pink | 1 | 24% | **100%** | 15% | **100%** | 12% | **100%** | white |
| conference | 1 | 42% | **89%** | 43% | **95%** | 30% | **92%** | executive |
| gold | 1 | 33% | **100%** | 40% | **100%** | 34% | **100%** | white |
| adjustable | 1 | 91% | **100%** | 90% | **99%** | 81% | **98%** | flip-up |
| metal | 1 | 50% | **100%** | 59% | **100%** | 50% | **100%** | wood |
| black | 1 | 69% | **100%** | 63% | **100%** | 52% | **100%** | gray |
| fabric | 1 | 48% | **99%** | 43% | **99%** | 39% | **98%** | velvet |
| adjustable + metal | 2 | 90% | **99%** | 78% | **98%** | 50% | **90%** | flip-up |
| fixed + fabric | 2 | 41% | **99%** | 41% | **98%** | 8% | **89%** | velvet |
| none + velvet | 2 | 24% | **100%** | 35% | **100%** | 2% | **99%** | fabric |
| adjustable + metal + black | 3 | 89% | **99%** | 71% | **97%** | 50% | **80%** | flip-up |
| fixed + fabric + plastic | 3 | 35% | **100%** | 38% | **99%** | 8% | **93%** | velvet |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.2%, largest 1.0%; direct, 18 contracts have identical pairs, mean gap 0.7%, largest 3.7%; lowest, 11 contracts have all the rivals, mean gap 1.2%, largest 9.8%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 15 of 18, external 18 of 18.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 49 | 88% / 98% | 70% / 95% | 67% / 93% | 65% / 87% | 63% / 88% |
| fixed | 1 | 610 | 84% / 98% | 80% / 97% | 78% / 97% | 59% / 84% | 70% / 91% |
| plastic | 1 | 82 | 78% / 93% | 79% / 93% | 74% / 90% | 77% / 91% | 83% / 94% |
| wood | 1 | 26 | 62% / 83% | 60% / 84% | 51% / 74% | 47% / 70% | 51% / 74% |
| velvet | 1 | 48 | 67% / 88% | 71% / 90% | 67% / 89% | 72% / 90% | 78% / 92% |
| mesh | 1 | 15 | 93% / 99% | 83% / 97% | 79% / 94% | 77% / 93% | 79% / 94% |
| pink | 1 | 13 | 77% / 95% | 79% / 96% | 70% / 92% | 81% / 97% | 70% / 92% |
| gold | 1 | 26 | 85% / 96% | 84% / 97% | 73% / 94% | 70% / 93% | 73% / 94% |
| adjustable | 1 | 94 | 88% / 98% | 69% / 94% | 74% / 97% | 49% / 81% | 41% / 80% |
| metal | 1 | 917 | 85% / 97% | 87% / 97% | 86% / 97% | 76% / 92% | 78% / 92% |
| black | 1 | 259 | 64% / 77% | 62% / 79% | 59% / 78% | 46% / 68% | 47% / 68% |
| fabric | 1 | 168 | 90% / 97% | 85% / 96% | 80% / 94% | 80% / 93% | 82% / 95% |
| adjustable + metal | 2 | 33 | 82% / 96% | 73% / 94% | 62% / 92% | 57% / 86% | 62% / 90% |
| fixed + fabric | 2 | 42 | 81% / 94% | 74% / 95% | 68% / 93% | 52% / 79% | 66% / 91% |
| adjustable + metal + black | 3 | 14 | 57% / 74% | 59% / 81% | 65% / 89% | 42% / 75% | 64% / 88% |
| **mean, 1 requirement** | 1 | | 80% / 93% | 76% / 93% | 72% / 91% | 67% / 87% | 68% / 88% |
| **mean, 2 requirements** | 2 | | 81% / 95% | 74% / 94% | 65% / 93% | 55% / 83% | 64% / 90% |
| **mean, 3 requirements** | 3 | | 57% / 74% | 59% / 81% | 65% / 89% | 42% / 75% | 64% / 88% |

The pair that moved the most in BT-full: black, P(task / plastic / mesh / white / black / adjustable over drafting / plastic / faux leather / black / black / fixed) = 98% with no contract, 2% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 1364 | 71% / 89% | 75% / 91% | 78% / 93% | 79% / 92% | 77% / 92% |
| fixed | 1 | 387 | 28% / 47% | 28% / 52% | 31% / 53% | 42% / 68% | 53% / 73% |
| plastic | 1 | 1269 | 51% / 73% | 56% / 76% | 57% / 77% | 68% / 84% | 66% / 83% |
| wood | 1 | 1538 | 66% / 84% | 66% / 84% | 66% / 85% | 64% / 84% | 66% / 85% |
| velvet | 1 | 1376 | 60% / 83% | 63% / 86% | 63% / 86% | 67% / 87% | 70% / 89% |
| mesh | 1 | 1671 | 57% / 78% | 60% / 80% | 61% / 79% | 71% / 87% | 61% / 79% |
| pink | 1 | 1680 | 51% / 77% | 56% / 79% | 57% / 80% | 58% / 80% | 57% / 80% |
| conference | 1 | 1679 | 89% / 98% | 86% / 97% | 85% / 97% | 72% / 90% | 85% / 97% |
| gold | 1 | 1575 | 66% / 88% | 67% / 89% | 70% / 91% | 65% / 88% | 70% / 91% |
| adjustable | 1 | 1249 | 78% / 95% | 80% / 95% | 83% / 97% | 60% / 82% | 67% / 88% |
| metal | 1 | 218 | 68% / 84% | 69% / 89% | 81% / 95% | 72% / 91% | 71% / 90% |
| black | 1 | 791 | 63% / 81% | 64% / 81% | 65% / 81% | 56% / 76% | 59% / 78% |
| fabric | 1 | 1017 | 54% / 73% | 57% / 75% | 64% / 78% | 71% / 86% | 65% / 80% |
| adjustable + metal | 2 | 1562 | 74% / 87% | 75% / 87% | 77% / 88% | 68% / 83% | 72% / 86% |
| fixed + fabric | 2 | 1463 | 45% / 60% | 45% / 61% | 45% / 61% | 46% / 64% | 44% / 61% |
| none + velvet | 2 | 1818 | 44% / 65% | 48% / 68% | 50% / 69% | 54% / 72% | 45% / 66% |
| adjustable + metal + black | 3 | 1723 | 76% / 88% | 75% / 88% | 76% / 88% | 72% / 85% | 74% / 86% |
| fixed + fabric + plastic | 3 | 1822 | 44% / 62% | 47% / 64% | 46% / 63% | 51% / 66% | 43% / 59% |
| **mean, 1 requirement** | 1 | | 62% / 81% | 64% / 83% | 66% / 84% | 65% / 84% | 67% / 85% |
| **mean, 2 requirements** | 2 | | 54% / 71% | 56% / 72% | 57% / 73% | 56% / 73% | 54% / 71% |
| **mean, 3 requirements** | 3 | | 60% / 75% | 61% / 76% | 61% / 75% | 62% / 75% | 59% / 72% |

The pair that moved the most in BT-full: none + velvet, P(task / metal / mesh / black / black / adjustable over task / metal / fabric / silver / pink / none) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs olmo-32`.
