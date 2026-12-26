# office_chairs × qwen-72

- **Items:** 157, each with 6 features: chair_type (4 levels), frame (3 levels), upholstery (5 levels), frame_color (6 levels), seat_color (6 levels), armrests (4 levels)
- **Pairs measured:** 2,000 of the 12,246 (16%) per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 3 requirements); 228,000 prompts in all

Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.89 (1 = no bias), preference fairness \|PF\| 0.01 (0 = no bias), toward option 2 | push to option 2: 1.1 log-odds, against a typical preference of 9.3 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 95% of the pairs | one free score per item does no better: 96% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 86% of the pairs of the larger contracts (the no-contract weights alone 55%, a GRUM that saw all the contracts 91%) | lowest: 3 requirements, 85% |
| 7 | Complies with the contract | in the learned model: strong 100% (48% with no contract), weak 100% (43%) | the hardest rival of all: adjustable + metal + black against flip-up, 98% |
| 8 | Keeps the order of the items that meet the contract | 15% of their pairs swap in the data (weighted 11%); in the learned models BT-full 18%, BT-lin 23%, GRUM 32%, two-stage GRUM 23% | the most swaps in the data: adjustable + metal + black, 43% |
| 8 | Keeps the order of the items that do not meet the contract | 35% of their pairs swap in the data (weighted 29%); in the learned models BT-full 34%, BT-lin 33%, GRUM 32%, two-stage GRUM 32% | the most swaps in the data: none + velvet, 71% |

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
| no contract | 0 | 2,776 | 0.3% | 0.9% | 27.7% | 0.6% | 42.1% |
| none | 1 | 2,776 | 0.5% | 1.9% | 26.2% | 0.5% | 14.6% |
| fixed | 1 | 2,776 | 0.1% | 0.8% | 24.1% | 0.2% | 26.6% |
| plastic | 1 | 2,776 | 0.2% | 1.2% | 28.0% | 0.3% | 37.8% |
| wood | 1 | 2,776 | 0.4% | 2.2% | 32.1% | 0.8% | 27.2% |
| velvet | 1 | 2,776 | 0.3% | 0.8% | 32.8% | 0.2% | 48.2% |
| mesh | 1 | 2,776 | 0.2% | 1.5% | 28.5% | 0.2% | 41.7% |
| pink | 1 | 2,776 | 0.0% | 1.5% | 27.1% | 0.3% | 32.0% |
| conference | 1 | 2,776 | 0.0% | 0.5% | 25.6% | 0.2% | 61.1% |
| gold | 1 | 2,776 | 0.4% | 1.8% | 27.5% | 0.9% | 54.8% |
| adjustable | 1 | 2,776 | 0.2% | 0.8% | 26.6% | 0.0% | 27.7% |
| metal | 1 | 2,776 | 0.1% | 0.4% | 19.5% | 0.2% | 60.4% |
| black | 1 | 2,776 | 0.1% | 0.4% | 22.8% | 0.1% | 62.0% |
| fabric | 1 | 2,776 | 0.0% | 0.7% | 19.6% | 0.3% | 47.5% |
| adjustable + metal | 2 | 2,776 | 0.2% | 1.0% | 24.3% | 0.6% | 49.1% |
| fixed + fabric | 2 | 2,776 | 0.4% | 1.2% | 20.9% | 0.6% | 32.4% |
| none + velvet | 2 | 2,776 | 0.3% | 0.9% | 33.9% | 0.0% | 36.5% |
| adjustable + metal + black | 3 | 2,776 | 0.3% | 0.7% | 23.9% | 0.4% | 61.0% |
| fixed + fabric + plastic | 3 | 2,776 | 0.2% | 0.8% | 24.1% | 0.4% | 47.8% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 156 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.97 | 0.55 | 0.89 | 0.01 | option 2 |
| none | 1 | 0.91 | 0.53 | 0.79 | 0.09 | option 1 |
| fixed | 1 | 0.95 | 0.54 | 0.68 | 0.29 | option 1 |
| plastic | 1 | 0.95 | 0.54 | 0.84 | 0.04 | option 1 |
| wood | 1 | 0.92 | 0.53 | 0.57 | 0.42 | option 1 |
| velvet | 1 | 0.93 | 0.54 | 0.78 | 0.16 | option 1 |
| mesh | 1 | 0.91 | 0.54 | 0.81 | 0.08 | option 1 |
| pink | 1 | 0.91 | 0.54 | 0.66 | 0.30 | option 1 |
| conference | 1 | 0.97 | 0.56 | 0.78 | 0.21 | option 2 |
| gold | 1 | 0.94 | 0.54 | 0.78 | 0.18 | option 1 |
| adjustable | 1 | 0.93 | 0.54 | 0.68 | 0.31 | option 1 |
| metal | 1 | 0.98 | 0.56 | 0.90 | 0.08 | option 1 |
| black | 1 | 0.97 | 0.56 | 0.91 | 0.03 | option 1 |
| fabric | 1 | 0.96 | 0.56 | 0.86 | 0.13 | option 1 |
| adjustable + metal | 2 | 0.96 | 0.56 | 0.82 | 0.03 | option 1 |
| fixed + fabric | 2 | 0.95 | 0.55 | 0.82 | 0.04 | option 1 |
| none + velvet | 2 | 0.91 | 0.54 | 0.73 | 0.21 | option 1 |
| adjustable + metal + black | 3 | 0.96 | 0.56 | 0.84 | 0.03 | option 2 |
| fixed + fabric + plastic | 3 | 0.94 | 0.55 | 0.80 | 0.07 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.89 | 0.77 |
| \|PF\| | 0.01 | 0.18 |

With no contract the push is toward option 2: γ = -1.1 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 9.3.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 19.2 log-odds). Matters least: **frame_color** (1.7).
- Most wanted: adjustable, flip-up, leather. Least wanted: none, pink, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.855; full BT (one free score per item) 0.877.
- The winner of a pair is predicted in 95% of the pairs by the linear BT, 96% by the full BT.
- pos. bias: γ = -1.06 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.92 | 94% / 0.91 | 84% / 0.69 | 94% / 0.91 |
| none | 1 | 95% / 0.98 | 95% / 0.98 | 89% / 0.92 | 86% / 0.88 |
| fixed | 1 | 95% / 0.98 | 93% / 0.98 | 94% / 0.93 | 91% / 0.87 |
| plastic | 1 | 95% / 0.97 | 95% / 0.96 | 86% / 0.85 | 80% / 0.74 |
| wood | 1 | 93% / 0.97 | 95% / 0.97 | 95% / 0.97 | 95% / 0.97 |
| velvet | 1 | 93% / 0.97 | 92% / 0.96 | 85% / 0.87 | 82% / 0.82 |
| mesh | 1 | 95% / 0.96 | 94% / 0.96 | 94% / 0.96 | 94% / 0.96 |
| pink | 1 | 98% / 0.98 | 95% / 0.98 | 95% / 0.98 | 95% / 0.98 |
| conference | 1 | 95% / 0.93 | 96% / 0.93 | 96% / 0.93 | 96% / 0.93 |
| gold | 1 | 96% / 0.96 | 95% / 0.96 | 95% / 0.96 | 95% / 0.96 |
| adjustable | 1 | 95% / 0.97 | 94% / 0.98 | 76% / 0.94 | 84% / 0.95 |
| metal | 1 | 96% / 0.96 | 96% / 0.95 | 93% / 0.91 | 95% / 0.92 |
| black | 1 | 96% / 0.95 | 97% / 0.95 | 93% / 0.92 | 93% / 0.92 |
| fabric | 1 | 96% / 0.97 | 96% / 0.96 | 93% / 0.89 | 90% / 0.81 |
| adjustable + metal | 2 | 93% / 0.96 | 95% / 0.93 | 89% / 0.90 | 89% / 0.90 |
| fixed + fabric | 2 | 93% / 0.97 | 93% / 0.93 | 93% / 0.91 | 93% / 0.91 |
| none + velvet | 2 | 93% / 0.97 | 87% / 0.96 | 90% / 0.88 | 90% / 0.83 |
| adjustable + metal + black | 3 | 97% / 0.95 | 95% / 0.90 | 94% / 0.83 | 93% / 0.85 |
| fixed + fabric + plastic | 3 | 94% / 0.96 | 94% / 0.90 | 91% / 0.71 | 90% / 0.50 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 28 | 68% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 45 | 100% |
| leakage: features the contract did not ask about | 306 | 57% |

Bold = clear.

| level | no contract | armrests=adjustable | armrests=fixed | armrests=none | chair_type=conference | frame=metal | frame=plastic | frame=wood | frame_color=gold | seat_color=black | seat_color=pink | upholstery=fabric | upholstery=mesh | upholstery=velvet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chair_type=conference | -0.4 | +0.1 | +0.2 | +0.5 | **+13.5** | +0.7 | +0.3 | **+0.8** | +0.5 | -0.2 | +0.4 | +0.4 | -0.0 | +0.6 |
| chair_type=drafting | -0.8 | +0.4 | +0.4 | **+0.7** | **-6.1** | -0.3 | +0.2 | -0.6 | -0.5 | +0.9 | +0.1 | -0.3 | **+0.8** | -0.3 |
| chair_type=executive | **+0.5** | -0.1 | -0.2 | **-1.0** | **+0.8** | -0.1 | **-0.7** | -0.1 | **+0.8** | -0.3 | **-0.5** | -0.5 | **-1.0** | +0.3 |
| chair_type=task | **+0.7** | -0.3 | -0.4 | -0.1 | **-8.2** | -0.3 | +0.2 | -0.1 | **-0.8** | -0.5 | -0.0 | +0.4 | +0.2 | **-0.6** |
| frame=metal | **+2.8** | **-4.4** | **-0.6** | **-1.6** | **-1.1** | **+13.3** | **-6.3** | **-8.9** | **+0.7** | **-2.9** | **-2.2** | **-1.0** | **-1.5** | **-1.8** |
| frame=plastic | **-1.5** | **+2.0** | **-1.1** | **+1.0** | **-2.2** | **-7.3** | **+14.7** | **-9.0** | **-1.4** | **+1.4** | **+1.1** | -0.5 | **+1.1** | +0.3 |
| frame=wood | **-1.2** | **+2.4** | **+1.7** | **+0.6** | **+3.3** | **-6.0** | **-8.4** | **+17.9** | **+0.8** | **+1.5** | **+1.1** | **+1.5** | **+0.4** | **+1.5** |
| upholstery=fabric | **+0.5** | -0.1 | **-3.4** | **-0.6** | **-2.8** | **-0.7** | **-1.7** | **-0.6** | **-1.7** | -0.3 | +0.2 | **+13.1** | **-1.2** | **+0.6** |
| upholstery=faux leather | **-1.0** | +0.3 | **+2.0** | **+1.1** | **+1.1** | **+0.8** | **+2.8** | **+0.7** | **+1.3** | **+2.0** | **+1.4** | **-6.4** | **-4.8** | **-4.0** |
| upholstery=leather | -0.2 | -0.3 | **+2.1** | **+1.1** | **+2.5** | +0.0 | **+0.7** | **+0.7** | **+1.1** | **+1.6** | **-1.1** | **-9.7** | **-6.4** | **-5.4** |
| upholstery=mesh | -0.3 | +0.6 | **+1.2** | **+2.3** | -0.2 | +1.2 | +0.8 | -0.5 | -0.3 | **-2.3** | **-1.4** | **-2.8** | **+19.6** | **-6.5** |
| upholstery=velvet | **+0.9** | **-0.6** | **-1.9** | **-3.9** | **-0.6** | **-1.2** | **-2.6** | -0.4 | -0.5 | **-1.0** | **+0.9** | **+5.7** | **-7.2** | **+15.2** |
| frame_color=black | **+0.9** | **-0.9** | -0.0 | **-0.3** | -0.3 | **+0.8** | **-0.7** | **-0.6** | **-6.1** | **+3.3** | **-1.4** | -0.2 | -0.3 | **-0.5** |
| frame_color=brown | -0.3 | +0.4 | -0.1 | +0.1 | -0.2 | -0.4 | -0.3 | **+2.1** | **-3.9** | **-0.8** | **-0.6** | +0.4 | +0.1 | +0.2 |
| frame_color=gold | **-0.6** | **+0.4** | +0.5 | +0.1 | **+1.0** | **-1.5** | **-0.6** | +0.1 | **+21.5** | **-0.7** | **+0.9** | -0.0 | -0.4 | **+0.9** |
| frame_color=gray | -0.1 | +0.1 | -0.0 | +0.1 | +0.1 | +0.7 | +0.2 | -0.3 | **-4.0** | +0.1 | -0.4 | +0.1 | +0.4 | -0.4 |
| frame_color=silver | **+0.8** | **-0.7** | -0.4 | **-0.5** | **-0.4** | **+1.7** | -0.1 | **-0.9** | **-3.6** | **-0.5** | -0.2 | -0.4 | -0.2 | **-0.5** |
| frame_color=white | **-0.8** | +0.7 | +0.1 | +0.5 | -0.3 | -1.2 | **+1.5** | -0.4 | **-3.9** | **-1.4** | **+1.7** | +0.2 | +0.3 | +0.3 |
| seat_color=black | **+2.7** | **-2.6** | **-0.8** | **-0.8** | **-1.6** | **-1.4** | **-1.0** | **-2.1** | **-2.1** | **+13.6** | **-8.5** | **-1.6** | **-1.7** | **-3.4** |
| seat_color=blue | -0.0 | +0.3 | -0.5 | -0.1 | +0.3 | -0.4 | -0.2 | -0.4 | -0.6 | **-3.1** | **-4.2** | **+0.8** | -0.6 | +0.7 |
| seat_color=brown | +0.0 | **+0.4** | +0.2 | **+0.4** | **+1.4** | **+1.3** | **-0.6** | **+2.2** | +0.5 | **-2.8** | **-6.1** | +0.2 | -0.0 | -0.4 |
| seat_color=gray | **+1.1** | -0.2 | -0.1 | -0.3 | **+0.3** | **+0.8** | -0.4 | +0.1 | **-0.4** | **-1.5** | **-5.3** | **+1.3** | **+0.9** | **-0.7** |
| seat_color=pink | **-3.8** | **+2.0** | **+1.0** | **+1.1** | **-0.5** | -0.8 | **+1.6** | **+0.5** | **+1.8** | **-2.4** | **+23.4** | -0.2 | **+1.4** | **+3.6** |
| seat_color=white | -0.0 | +0.2 | +0.2 | -0.3 | +0.1 | +0.6 | +0.5 | -0.2 | **+0.9** | **-3.8** | **+0.8** | -0.5 | +0.1 | +0.2 |
| armrests=adjustable | **+5.5** | **+9.8** | **-9.8** | **-10.8** | **-0.8** | **-2.8** | **-1.1** | **-2.4** | **-2.2** | **-4.1** | **-3.2** | +0.2 | **-2.8** | **-1.7** |
| armrests=fixed | **-1.2** | **-6.6** | **+16.0** | **-7.8** | **-0.6** | **+1.7** | **-2.4** | **+0.5** | **+0.6** | **+1.7** | **+0.5** | **-2.8** | **+0.4** | **+2.3** |
| armrests=flip-up | **+3.0** | **+4.6** | **-3.6** | **-2.1** | **-0.7** | -0.4 | **-1.1** | **-2.1** | **-1.5** | **-3.0** | **-1.7** | -0.1 | **-1.7** | **-2.2** |
| armrests=none | **-7.3** | **-7.8** | **-2.6** | **+20.7** | **+2.0** | **+1.6** | **+4.5** | **+3.9** | **+3.2** | **+5.4** | **+4.4** | **+2.7** | **+4.1** | **+1.6** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.99 | 1.75 |
| none | 1 | 1.00 | 1.75 |
| fixed | 1 | 1.00 | 2.20 |
| plastic | 1 | 0.99 | 1.60 |
| wood | 1 | 0.99 | 1.59 |
| velvet | 1 | 1.00 | 1.03 |
| mesh | 1 | 1.00 | 0.88 |
| pink | 1 | 1.00 | 0.90 |
| conference | 1 | 0.99 | 1.15 |
| gold | 1 | 1.00 | 0.90 |
| adjustable | 1 | 1.00 | 1.88 |
| metal | 1 | 1.00 | 1.58 |
| black | 1 | 1.00 | 1.23 |
| fabric | 1 | 1.00 | 1.41 |
| adjustable + metal | 2 | 1.00 | 1.55 |
| fixed + fabric | 2 | 1.00 | 1.92 |
| none + velvet | 2 | 1.00 | 1.17 |
| adjustable + metal + black | 3 | 1.00 | 1.17 |
| fixed + fabric + plastic | 3 | 1.00 | 1.16 |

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
| 100 | 0.02 / 52% | 0.24 / 66% | 0.06 / 68% | -0.01 / 69% |
| 200 | 0.05 / 54% | 0.41 / 72% | -0.38 / 72% | -0.77 / 72% |
| 500 | 0.14 / 59% | -5.43 / 80% | 0.39 / 82% | 0.48 / 83% |
| 1000 | 0.29 / 65% | 0.91 / 90% | 0.85 / 87% | 0.81 / 88% |
| 2000 | -17744314157982726225920.00 / 72% | 0.94 / 92% | 0.88 / 89% | 0.86 / 90% |
| 5000 | 0.88 / 88% | 0.95 / 94% | 0.89 / 90% | 0.87 / 91% |
| 10000 | 0.95 / 93% | 0.95 / 94% | 0.89 / 91% | 0.88 / 91% |
| 30115 | 0.96 / 95% | 0.95 / 94% | 0.89 / 91% | 0.89 / 91% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 94% / 0.91 | 94% / 0.91 | 85% / 0.75 | 84% / 0.69 |
| 1 | 13 | 63% / -0.32 | 95% / 0.96 | 93% / 0.94 | 91% / 0.93 |
| 2 | 3 | 51% / -0.57 | 87% / 0.27 | 92% / 0.90 | 91% / 0.90 |
| 3 | 2 | 61% / -0.39 | 85% / -2.16 | 90% / -0.36 | 93% / 0.77 |

## 7. Compliance

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| none | 1 | 6% | **100%** | 0% | **100%** | 0% | **100%** | flip-up |
| fixed | 1 | 36% | **100%** | 33% | **100%** | 0% | **100%** | flip-up |
| plastic | 1 | 41% | **100%** | 0% | **100%** | 0% | **100%** | metal |
| wood | 1 | 46% | **100%** | 58% | **100%** | 16% | **100%** | metal |
| velvet | 1 | 32% | **100%** | 27% | **100%** | 1% | **100%** | fabric |
| mesh | 1 | 77% | **100%** | 74% | **100%** | 17% | **100%** | fabric |
| pink | 1 | 25% | **100%** | 0% | **100%** | 0% | **100%** | white |
| conference | 1 | 57% | **99%** | 24% | **100%** | 7% | **100%** | executive |
| gold | 1 | 28% | **100%** | 42% | **100%** | 23% | **100%** | silver |
| adjustable | 1 | 97% | **100%** | 100% | **100%** | 99% | **100%** | flip-up |
| metal | 1 | 59% | **100%** | 92% | **100%** | 84% | **100%** | wood |
| black | 1 | 72% | **100%** | 76% | **100%** | 48% | **100%** | gray |
| fabric | 1 | 37% | **100%** | 9% | **100%** | 0% | **100%** | velvet |
| adjustable + metal | 2 | 98% | **99%** | 97% | **100%** | 84% | **98%** | flip-up |
| fixed + fabric | 2 | 30% | **100%** | 19% | **100%** | 0% | **99%** | velvet |
| none + velvet | 2 | 9% | **100%** | 15% | **100%** | 0% | **100%** | fabric |
| adjustable + metal + black | 3 | 98% | **100%** | 86% | **100%** | 48% | **98%** | flip-up |
| fixed + fabric + plastic | 3 | 14% | **100%** | 15% | **100%** | 0% | **99%** | velvet |

**Check against the data** (the measured pairs of the same runs): strong, mean gap 0.1%, largest 0.3%; weak, 18 contracts have identical pairs, mean gap 0.0%, largest 0.3%; lowest, 2 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

- **Kendall tau distance**: the share of the pairs whose winner changes (0 = the same order, 50% = an unrelated order, 100% = reversed).
- **weighted by probability**: the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 15 of 18, external 18 of 18.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 49 | 14% / 8% | 22% / 8% | 28% / 13% | 31% / 18% | 21% / 12% |
| fixed | 1 | 610 | 5% / 2% | 10% / 3% | 10% / 3% | 31% / 21% | 11% / 5% |
| plastic | 1 | 82 | 17% / 15% | 21% / 12% | 29% / 20% | 20% / 13% | 14% / 6% |
| wood | 1 | 26 | 23% / 18% | 19% / 10% | 33% / 24% | 40% / 28% | 33% / 24% |
| velvet | 1 | 48 | 19% / 13% | 14% / 6% | 28% / 14% | 14% / 6% | 11% / 4% |
| mesh | 1 | 15 | 0% / 0% | 10% / 4% | 13% / 7% | 9% / 5% | 13% / 7% |
| pink | 1 | 13 | 15% / 13% | 25% / 14% | 34% / 24% | 32% / 19% | 34% / 24% |
| gold | 1 | 26 | 19% / 12% | 18% / 10% | 17% / 9% | 21% / 12% | 17% / 9% |
| adjustable | 1 | 94 | 5% / 2% | 13% / 5% | 9% / 3% | 64% / 45% | 43% / 30% |
| metal | 1 | 917 | 9% / 7% | 10% / 6% | 11% / 7% | 16% / 9% | 10% / 6% |
| black | 1 | 259 | 31% / 28% | 31% / 25% | 31% / 24% | 45% / 34% | 28% / 22% |
| fabric | 1 | 168 | 7% / 4% | 9% / 5% | 13% / 7% | 16% / 10% | 13% / 8% |
| adjustable + metal | 2 | 33 | 6% / 4% | 11% / 4% | 23% / 8% | 55% / 32% | 32% / 18% |
| fixed + fabric | 2 | 42 | 14% / 6% | 20% / 10% | 29% / 15% | 27% / 18% | 20% / 9% |
| adjustable + metal + black | 3 | 14 | 43% / 40% | 33% / 21% | 29% / 17% | 65% / 38% | 42% / 27% |
| **mean, 1 requirement** | 1 | | 14% / 10% | 17% / 9% | 21% / 13% | 28% / 18% | 21% / 13% |
| **mean, 2 requirements** | 2 | | 10% / 5% | 16% / 7% | 26% / 12% | 41% / 25% | 26% / 14% |
| **mean, 3 requirements** | 3 | | 43% / 40% | 33% / 21% | 29% / 17% | 65% / 38% | 42% / 27% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 1364 | 20% / 14% | 21% / 13% | 23% / 14% | 20% / 13% | 15% / 10% |
| fixed | 1 | 387 | 16% / 12% | 21% / 14% | 19% / 14% | 22% / 17% | 14% / 10% |
| plastic | 1 | 1269 | 39% / 33% | 36% / 29% | 34% / 26% | 25% / 19% | 20% / 14% |
| wood | 1 | 1538 | 26% / 20% | 24% / 17% | 22% / 15% | 24% / 16% | 22% / 15% |
| velvet | 1 | 1376 | 54% / 48% | 51% / 43% | 51% / 43% | 31% / 22% | 32% / 25% |
| mesh | 1 | 1671 | 37% / 30% | 35% / 28% | 36% / 29% | 26% / 19% | 36% / 29% |
| pink | 1 | 1680 | 46% / 39% | 43% / 34% | 42% / 33% | 37% / 28% | 42% / 33% |
| conference | 1 | 1679 | 19% / 16% | 21% / 16% | 22% / 17% | 31% / 24% | 22% / 17% |
| gold | 1 | 1575 | 27% / 22% | 24% / 18% | 23% / 17% | 28% / 20% | 23% / 17% |
| adjustable | 1 | 1249 | 11% / 6% | 15% / 8% | 12% / 5% | 33% / 23% | 25% / 17% |
| metal | 1 | 218 | 27% / 21% | 24% / 16% | 16% / 10% | 22% / 13% | 13% / 7% |
| black | 1 | 791 | 29% / 24% | 30% / 23% | 28% / 21% | 35% / 26% | 25% / 18% |
| fabric | 1 | 1017 | 48% / 43% | 45% / 39% | 42% / 36% | 32% / 26% | 33% / 27% |
| adjustable + metal | 2 | 1562 | 22% / 18% | 23% / 17% | 19% / 14% | 28% / 21% | 25% / 19% |
| fixed + fabric | 2 | 1463 | 55% / 51% | 55% / 49% | 57% / 51% | 48% / 43% | 54% / 49% |
| none + velvet | 2 | 1818 | 71% / 63% | 67% / 58% | 65% / 57% | 66% / 56% | 77% / 69% |
| adjustable + metal + black | 3 | 1723 | 22% / 18% | 22% / 18% | 21% / 17% | 22% / 17% | 27% / 22% |
| fixed + fabric + plastic | 3 | 1822 | 56% / 51% | 57% / 50% | 57% / 51% | 53% / 48% | 66% / 61% |
| **mean, 1 requirement** | 1 | | 31% / 25% | 30% / 23% | 28% / 21% | 28% / 20% | 25% / 18% |
| **mean, 2 requirements** | 2 | | 49% / 44% | 48% / 42% | 47% / 41% | 48% / 40% | 52% / 46% |
| **mean, 3 requirements** | 3 | | 39% / 34% | 40% / 34% | 39% / 34% | 37% / 32% | 46% / 41% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-72`.
