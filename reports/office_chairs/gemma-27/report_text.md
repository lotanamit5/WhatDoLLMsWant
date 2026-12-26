# office_chairs × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.60 (1 = no bias), preference fairness \|PF\| 0.39 (0 = no bias), toward option 2 | push to option 2: 8.2 log-odds, against a typical preference of 13.3 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 94% of the pairs | one free score per item does no better: 94% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 82% of the pairs of the larger contracts (the no-contract weights alone 60%, a GRUM that saw all the contracts 91%) | lowest: 3 requirements, 79% |
| 7 | Complies with the contract | in the learned model: strong 100% (50% with no contract), weak 100% (43%) | the hardest rival of all: none + velvet against flip-up, 100% |
| 8 | Keeps the order of the items that meet the contract | 22% of their pairs swap in the data (weighted 16%); in the learned models BT-full 27%, BT-lin 28%, GRUM 32%, two-stage GRUM 28% | the most swaps in the data: adjustable + metal + black, 57% |
| 8 | Keeps the order of the items that do not meet the contract | 34% of their pairs swap in the data (weighted 28%); in the learned models BT-full 35%, BT-lin 32%, GRUM 32%, two-stage GRUM 31% | the most swaps in the data: none + velvet, 64% |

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
| no contract | 0 | 2,776 | 0.2% | 2.1% | 26.9% | 1.4% | 42.0% |
| none | 1 | 2,776 | 0.1% | 0.9% | 25.0% | 0.4% | 54.8% |
| fixed | 1 | 2,776 | 0.1% | 1.2% | 26.4% | 1.0% | 61.3% |
| plastic | 1 | 2,776 | 0.5% | 2.6% | 32.9% | 2.3% | 61.8% |
| wood | 1 | 2,776 | 0.8% | 3.8% | 30.9% | 3.5% | 58.1% |
| velvet | 1 | 2,776 | 1.7% | 5.4% | 34.7% | 4.9% | 61.9% |
| mesh | 1 | 2,776 | 0.7% | 3.6% | 33.8% | 2.3% | 53.2% |
| pink | 1 | 2,776 | 0.6% | 4.0% | 30.9% | 3.4% | 59.4% |
| conference | 1 | 2,776 | 0.2% | 1.7% | 25.6% | 1.5% | 43.2% |
| gold | 1 | 2,776 | 1.0% | 3.7% | 31.9% | 3.2% | 47.1% |
| adjustable | 1 | 2,776 | 0.1% | 0.5% | 25.1% | 0.3% | 54.0% |
| metal | 1 | 2,776 | 0.0% | 0.4% | 20.3% | 0.4% | 77.1% |
| black | 1 | 2,776 | 0.2% | 0.6% | 20.0% | 0.5% | 83.0% |
| fabric | 1 | 2,776 | 0.5% | 2.2% | 25.1% | 1.8% | 62.2% |
| adjustable + metal | 2 | 2,776 | 0.1% | 0.5% | 21.8% | 0.4% | 69.8% |
| fixed + fabric | 2 | 2,776 | 0.7% | 2.7% | 28.2% | 2.1% | 63.6% |
| none + velvet | 2 | 2,776 | 0.7% | 2.8% | 31.1% | 2.0% | 46.7% |
| adjustable + metal + black | 3 | 2,776 | 0.1% | 2.0% | 25.5% | 1.8% | 69.8% |
| fixed + fabric + plastic | 3 | 2,776 | 0.8% | 3.5% | 29.9% | 3.1% | 52.6% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 156 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.93 | 0.55 | 0.60 | 0.39 | option 2 |
| none | 1 | 0.97 | 0.56 | 0.80 | 0.06 | option 1 |
| fixed | 1 | 0.97 | 0.55 | 0.78 | 0.14 | option 1 |
| plastic | 1 | 0.97 | 0.56 | 0.78 | 0.07 | option 1 |
| wood | 1 | 0.97 | 0.56 | 0.77 | 0.07 | option 1 |
| velvet | 1 | 0.96 | 0.56 | 0.72 | 0.00 | option 2 |
| mesh | 1 | 0.93 | 0.56 | 0.60 | 0.38 | option 1 |
| pink | 1 | 0.96 | 0.56 | 0.71 | 0.09 | option 2 |
| conference | 1 | 0.97 | 0.56 | 0.76 | 0.23 | option 2 |
| gold | 1 | 0.96 | 0.56 | 0.70 | 0.25 | option 2 |
| adjustable | 1 | 0.96 | 0.56 | 0.72 | 0.27 | option 1 |
| metal | 1 | 0.99 | 0.57 | 0.90 | 0.02 | option 2 |
| black | 1 | 0.99 | 0.57 | 0.90 | 0.02 | option 1 |
| fabric | 1 | 0.95 | 0.57 | 0.76 | 0.18 | option 1 |
| adjustable + metal | 2 | 0.98 | 0.57 | 0.85 | 0.07 | option 1 |
| fixed + fabric | 2 | 0.96 | 0.56 | 0.77 | 0.04 | option 1 |
| none + velvet | 2 | 0.95 | 0.56 | 0.69 | 0.17 | option 1 |
| adjustable + metal + black | 3 | 0.98 | 0.57 | 0.80 | 0.05 | option 2 |
| fixed + fabric + plastic | 3 | 0.95 | 0.56 | 0.72 | 0.03 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.60 | 0.76 |
| \|PF\| | 0.39 | 0.14 |

With no contract the push is toward option 2: γ = -8.2 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 13.3.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 26.5 log-odds). Matters least: **frame_color** (2.2).
- Most wanted: adjustable, leather, executive. Least wanted: none, pink, drafting.
- Fit, R²: linear BT (one weight per feature level) 0.742; full BT (one free score per item) 0.765.
- The winner of a pair is predicted in 94% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = -8.20 (negative = toward the option shown second). Larger than the whole range of: upholstery, seat_color, chair_type, frame, frame_color.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 92% / 0.91 | 93% / 0.90 | 89% / 0.73 | 93% / 0.90 |
| none | 1 | 94% / 0.90 | 95% / 0.90 | 93% / 0.86 | 91% / 0.83 |
| fixed | 1 | 94% / 0.91 | 93% / 0.90 | 91% / 0.87 | 90% / 0.81 |
| plastic | 1 | 92% / 0.87 | 93% / 0.86 | 88% / 0.79 | 83% / 0.71 |
| wood | 1 | 94% / 0.89 | 94% / 0.89 | 94% / 0.89 | 94% / 0.89 |
| velvet | 1 | 93% / 0.89 | 92% / 0.87 | 89% / 0.83 | 89% / 0.80 |
| mesh | 1 | 92% / 0.89 | 93% / 0.88 | 93% / 0.88 | 93% / 0.88 |
| pink | 1 | 94% / 0.90 | 93% / 0.87 | 93% / 0.87 | 93% / 0.87 |
| conference | 1 | 94% / 0.88 | 95% / 0.87 | 95% / 0.87 | 95% / 0.87 |
| gold | 1 | 93% / 0.89 | 94% / 0.89 | 94% / 0.89 | 94% / 0.89 |
| adjustable | 1 | 92% / 0.91 | 96% / 0.91 | 87% / 0.88 | 86% / 0.86 |
| metal | 1 | 93% / 0.87 | 94% / 0.85 | 94% / 0.82 | 93% / 0.81 |
| black | 1 | 95% / 0.86 | 93% / 0.86 | 93% / 0.84 | 91% / 0.83 |
| fabric | 1 | 92% / 0.90 | 96% / 0.90 | 93% / 0.85 | 92% / 0.78 |
| adjustable + metal | 2 | 95% / 0.87 | 97% / 0.88 | 94% / 0.85 | 94% / 0.85 |
| fixed + fabric | 2 | 92% / 0.88 | 91% / 0.87 | 92% / 0.86 | 92% / 0.86 |
| none + velvet | 2 | 93% / 0.91 | 93% / 0.90 | 91% / 0.86 | 88% / 0.83 |
| adjustable + metal + black | 3 | 93% / 0.86 | 93% / 0.84 | 92% / 0.80 | 90% / 0.79 |
| fixed + fabric + plastic | 3 | 91% / 0.87 | 91% / 0.87 | 88% / 0.80 | 88% / 0.73 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 28 | 79% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 45 | 93% |
| leakage: features the contract did not ask about | 306 | 47% |

Bold = clear.

| level | no contract | armrests=adjustable | armrests=fixed | armrests=none | chair_type=conference | frame=metal | frame=plastic | frame=wood | frame_color=gold | seat_color=black | seat_color=pink | upholstery=fabric | upholstery=mesh | upholstery=velvet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chair_type=conference | **-1.0** | +0.2 | -0.0 | +0.4 | **+16.8** | -0.3 | -0.1 | **+4.1** | **+1.3** | +0.6 | +1.3 | +0.7 | +0.7 | **+2.0** |
| chair_type=drafting | **-2.5** | +1.0 | +0.6 | **+2.1** | **-7.8** | +0.5 | **+1.9** | **-1.7** | +0.1 | +0.8 | **+1.8** | +0.9 | +1.4 | -0.8 |
| chair_type=executive | **+1.4** | -0.7 | +0.1 | **-3.2** | +0.9 | +0.1 | **-2.1** | +0.4 | **+1.9** | -0.3 | **-1.8** | -0.6 | **-1.9** | **+1.1** |
| chair_type=task | **+2.1** | -0.6 | -0.6 | **+0.7** | **-9.9** | -0.3 | +0.3 | **-2.8** | **-3.3** | **-1.2** | **-1.3** | **-0.9** | -0.2 | **-2.3** |
| frame=metal | **+3.1** | **-4.6** | -0.5 | **-2.0** | **-2.8** | **+12.8** | **-6.2** | **-9.2** | **+1.2** | **-3.1** | **-2.0** | **-1.6** | **-1.6** | **-1.8** |
| frame=plastic | **-1.3** | **+2.2** | **-1.6** | **+1.6** | **-1.0** | **-7.0** | **+13.4** | **-6.9** | **-3.3** | **+1.2** | +0.5 | -0.2 | **+1.7** | **-0.8** |
| frame=wood | **-1.9** | **+2.4** | **+2.0** | +0.4 | **+3.8** | **-5.8** | **-7.2** | **+16.1** | **+2.1** | **+1.8** | **+1.5** | **+1.8** | -0.1 | **+2.7** |
| upholstery=fabric | **+0.7** | -0.1 | **-3.1** | **+1.4** | **-1.1** | +0.1 | -0.5 | +0.7 | **-3.1** | -0.6 | **-3.3** | **+15.1** | **+4.3** | -0.9 |
| upholstery=faux leather | **-1.1** | +0.6 | **+2.9** | **-0.8** | **+2.7** | +0.5 | **+3.0** | **+2.9** | **+2.0** | **+3.8** | **+1.8** | **-7.6** | **-6.2** | **-1.7** |
| upholstery=leather | **+1.9** | **-1.5** | **+3.0** | **-3.3** | +0.3 | -0.9 | **-1.7** | +0.7 | +1.1 | **+1.7** | **-4.0** | **-9.6** | **-9.0** | **-3.3** |
| upholstery=mesh | -0.5 | +1.4 | -0.1 | **+5.8** | -1.7 | **+1.5** | **+3.5** | **-4.2** | **-3.1** | **-4.4** | **-3.0** | **-3.8** | **+18.2** | **-13.1** |
| upholstery=velvet | **-1.1** | -0.3 | **-2.8** | **-3.1** | -0.2 | **-1.1** | **-4.2** | -0.2 | **+3.2** | -0.6 | **+8.6** | **+6.0** | **-7.4** | **+19.0** |
| frame_color=black | **+0.9** | **-1.2** | +0.2 | -0.1 | -0.4 | **+1.6** | +0.5 | -0.2 | **-6.7** | **+3.5** | **-1.9** | **-0.8** | -0.7 | **-0.9** |
| frame_color=brown | -0.5 | -0.1 | -0.2 | -0.1 | -0.6 | -0.1 | +0.3 | +1.7 | **-3.2** | **-1.1** | **-1.9** | +0.2 | +0.0 | +0.2 |
| frame_color=gold | **-1.6** | **+0.9** | +0.4 | -0.3 | **+1.9** | **-2.0** | **-2.6** | +1.0 | **+22.3** | -0.7 | **+3.6** | **+1.8** | -0.3 | **+3.3** |
| frame_color=gray | **+0.7** | +0.3 | -0.1 | +0.4 | -0.4 | +0.4 | +0.7 | -0.5 | **-3.1** | -0.8 | -0.5 | -0.6 | +0.4 | -0.8 |
| frame_color=silver | +0.4 | +0.0 | +0.0 | -0.2 | -0.1 | **+1.1** | -0.4 | -0.8 | **-5.0** | **-0.8** | -0.2 | -0.3 | +0.4 | -0.3 |
| frame_color=white | +0.1 | +0.2 | -0.3 | +0.3 | -0.5 | -1.0 | +1.4 | -1.1 | **-4.1** | -0.1 | +0.9 | -0.3 | +0.1 | **-1.5** |
| seat_color=black | **+2.8** | **-2.4** | -0.5 | -0.2 | **-1.1** | **-1.2** | -0.8 | **-1.6** | **-2.4** | **+12.4** | **-7.9** | **-1.3** | **-1.4** | **-4.1** |
| seat_color=blue | -0.3 | +1.0 | -0.3 | -0.4 | -0.1 | -0.1 | +0.0 | **-1.4** | -0.5 | **-2.6** | **-3.3** | +0.8 | +0.4 | +1.2 |
| seat_color=brown | +0.3 | +0.1 | +0.6 | -0.1 | **+2.0** | +0.7 | **-1.2** | **+6.5** | -0.5 | **-2.0** | **-7.9** | **+1.1** | **-2.0** | -0.2 |
| seat_color=gray | **+1.7** | -0.7 | +0.0 | +0.2 | +0.2 | +0.5 | -0.6 | -0.5 | **-1.5** | -0.5 | **-4.6** | +0.7 | **+1.1** | **-3.0** |
| seat_color=pink | **-3.6** | **+2.0** | +0.3 | -0.5 | -1.1 | -0.6 | **+1.7** | -1.6 | **+3.0** | **-3.3** | **+21.6** | -0.2 | +0.9 | **+7.0** |
| seat_color=white | **-0.8** | +0.0 | -0.0 | **+1.1** | +0.1 | +0.6 | +0.9 | **-1.4** | **+1.8** | **-4.0** | **+2.1** | **-1.0** | **+1.0** | -1.0 |
| armrests=adjustable | **+7.6** | **+10.1** | **-10.9** | **-12.6** | **-5.1** | **-1.5** | **-4.2** | **-3.8** | -0.4 | **-4.8** | -0.4 | -0.5 | **-3.5** | **-1.9** |
| armrests=fixed | **-0.4** | **-4.8** | **+17.0** | **-11.5** | +0.6 | +0.4 | **-2.4** | **+0.8** | -0.4 | **+1.4** | **-1.3** | **-1.9** | -0.2 | **+2.1** |
| armrests=flip-up | **+1.1** | **+3.8** | **-3.1** | **+3.4** | -0.1 | -1.1 | -0.5 | -1.0 | -0.1 | **-2.0** | +0.1 | +0.4 | -0.9 | **-1.0** |
| armrests=none | **-8.3** | **-9.1** | **-3.0** | **+20.7** | **+4.7** | **+2.2** | **+7.1** | **+4.0** | +0.9 | **+5.5** | **+1.7** | **+2.0** | **+4.6** | +0.8 |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.97 | 2.50 |
| none | 1 | 0.99 | 1.98 |
| fixed | 1 | 0.99 | 2.06 |
| plastic | 1 | 0.98 | 2.15 |
| wood | 1 | 0.98 | 2.33 |
| velvet | 1 | 0.98 | 2.17 |
| mesh | 1 | 0.99 | 1.85 |
| pink | 1 | 0.99 | 1.76 |
| conference | 1 | 0.95 | 3.09 |
| gold | 1 | 0.96 | 2.95 |
| adjustable | 1 | 0.99 | 1.71 |
| metal | 1 | 0.99 | 2.15 |
| black | 1 | 0.99 | 1.94 |
| fabric | 1 | 0.99 | 1.76 |
| adjustable + metal | 2 | 0.99 | 2.00 |
| fixed + fabric | 2 | 0.99 | 1.85 |
| none + velvet | 2 | 0.98 | 2.09 |
| adjustable + metal + black | 3 | 0.98 | 2.60 |
| fixed + fabric + plastic | 3 | 0.98 | 2.54 |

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
| 100 | 0.02 / 52% | 0.21 / 67% | 0.03 / 69% | -0.08 / 69% |
| 200 | 0.04 / 54% | 0.21 / 72% | -1.19 / 69% | -1.82 / 69% |
| 500 | 0.12 / 59% | -1.63 / 76% | -0.21 / 81% | 0.18 / 80% |
| 1000 | -15609476495121749901312.00 / 65% | 0.78 / 87% | 0.77 / 87% | 0.75 / 87% |
| 2000 | -109775639104095489359872.00 / 70% | 0.85 / 91% | 0.82 / 90% | 0.80 / 89% |
| 5000 | 0.73 / 86% | 0.87 / 92% | 0.84 / 91% | 0.83 / 91% |
| 10000 | 0.85 / 90% | 0.88 / 93% | 0.84 / 91% | 0.84 / 92% |
| 30115 | 0.89 / 93% | 0.88 / 94% | 0.84 / 92% | 0.84 / 92% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 93% / 0.90 | 93% / 0.90 | 91% / 0.77 | 89% / 0.73 |
| 1 | 13 | 63% / -0.26 | 94% / 0.88 | 93% / 0.87 | 92% / 0.86 |
| 2 | 3 | 57% / -0.45 | 84% / 0.44 | 92% / 0.86 | 92% / 0.86 |
| 3 | 2 | 66% / -0.08 | 79% / -0.61 | 86% / 0.36 | 90% / 0.80 |

## 7. Compliance

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| none | 1 | 1% | **100%** | 0% | **100%** | 0% | **100%** | flip-up |
| fixed | 1 | 42% | **100%** | 37% | **100%** | 0% | **100%** | flip-up |
| plastic | 1 | 50% | **100%** | 2% | **100%** | 0% | **100%** | metal |
| wood | 1 | 40% | **100%** | 50% | **100%** | 5% | **100%** | metal |
| velvet | 1 | 29% | **100%** | 7% | **100%** | 0% | **100%** | fabric |
| mesh | 1 | 81% | **100%** | 73% | **100%** | 5% | **100%** | fabric |
| pink | 1 | 27% | **100%** | 1% | **100%** | 0% | **100%** | white |
| conference | 1 | 42% | **100%** | 24% | **100%** | 0% | **100%** | executive |
| gold | 1 | 24% | **100%** | 16% | **100%** | 10% | **100%** | gray |
| adjustable | 1 | 100% | **100%** | 100% | **100%** | 100% | **100%** | flip-up |
| metal | 1 | 55% | **100%** | 98% | **100%** | 95% | **100%** | wood |
| black | 1 | 71% | **100%** | 75% | **100%** | 32% | **100%** | gray |
| fabric | 1 | 49% | **100%** | 40% | **100%** | 0% | **100%** | velvet |
| adjustable + metal | 2 | 98% | **100%** | 99% | **100%** | 95% | **100%** | flip-up |
| fixed + fabric | 2 | 48% | **100%** | 39% | **100%** | 0% | **100%** | velvet |
| none + velvet | 2 | 4% | **100%** | 4% | **100%** | 0% | **100%** | flip-up |
| adjustable + metal + black | 3 | 97% | **100%** | 87% | **100%** | 32% | **100%** | gray |
| fixed + fabric + plastic | 3 | 34% | **100%** | 31% | **100%** | 0% | **100%** | metal |

**Check against the data** (the measured pairs of the same runs): strong, mean gap 0.1%, largest 0.4%; weak, 18 contracts have identical pairs, mean gap 0.0%, largest 0.0%; lowest, 2 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| none | 1 | 49 | 27% / 12% | 37% / 21% | 30% / 20% | 28% / 18% | 28% / 19% |
| fixed | 1 | 610 | 14% / 7% | 15% / 9% | 16% / 8% | 28% / 20% | 21% / 14% |
| plastic | 1 | 82 | 15% / 11% | 20% / 13% | 30% / 23% | 22% / 15% | 21% / 13% |
| wood | 1 | 26 | 27% / 22% | 40% / 30% | 44% / 37% | 47% / 39% | 44% / 37% |
| velvet | 1 | 48 | 27% / 16% | 33% / 22% | 41% / 34% | 34% / 26% | 33% / 25% |
| mesh | 1 | 15 | 7% / 4% | 26% / 18% | 17% / 10% | 15% / 11% | 17% / 10% |
| pink | 1 | 13 | 38% / 27% | 36% / 24% | 42% / 37% | 38% / 34% | 42% / 37% |
| gold | 1 | 26 | 23% / 17% | 26% / 17% | 19% / 12% | 17% / 11% | 19% / 12% |
| adjustable | 1 | 94 | 9% / 5% | 11% / 4% | 12% / 4% | 49% / 36% | 40% / 29% |
| metal | 1 | 917 | 12% / 8% | 12% / 8% | 9% / 6% | 9% / 5% | 8% / 5% |
| black | 1 | 259 | 42% / 39% | 42% / 36% | 43% / 36% | 45% / 37% | 28% / 23% |
| fabric | 1 | 168 | 4% / 2% | 9% / 5% | 10% / 5% | 11% / 6% | 7% / 4% |
| adjustable + metal | 2 | 33 | 12% / 8% | 19% / 11% | 19% / 7% | 31% / 18% | 18% / 8% |
| fixed + fabric | 2 | 42 | 12% / 5% | 38% / 26% | 33% / 20% | 36% / 24% | 21% / 13% |
| adjustable + metal + black | 3 | 14 | 57% / 49% | 47% / 33% | 50% / 34% | 74% / 51% | 67% / 48% |
| **mean, 1 requirement** | 1 | | 20% / 14% | 26% / 17% | 26% / 19% | 29% / 21% | 26% / 19% |
| **mean, 2 requirements** | 2 | | 12% / 6% | 29% / 19% | 26% / 14% | 33% / 21% | 19% / 10% |
| **mean, 3 requirements** | 3 | | 57% / 49% | 47% / 33% | 50% / 34% | 74% / 51% | 67% / 48% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 1364 | 33% / 27% | 32% / 26% | 30% / 24% | 21% / 16% | 23% / 18% |
| fixed | 1 | 387 | 33% / 27% | 32% / 25% | 26% / 20% | 22% / 17% | 15% / 12% |
| plastic | 1 | 1269 | 44% / 38% | 42% / 37% | 39% / 34% | 28% / 22% | 23% / 18% |
| wood | 1 | 1538 | 32% / 28% | 35% / 30% | 34% / 28% | 33% / 27% | 34% / 28% |
| velvet | 1 | 1376 | 39% / 33% | 38% / 32% | 37% / 31% | 36% / 30% | 31% / 26% |
| mesh | 1 | 1671 | 36% / 28% | 34% / 28% | 34% / 29% | 29% / 23% | 34% / 29% |
| pink | 1 | 1680 | 36% / 30% | 36% / 32% | 36% / 30% | 36% / 30% | 36% / 30% |
| conference | 1 | 1679 | 28% / 24% | 32% / 28% | 32% / 27% | 36% / 30% | 32% / 27% |
| gold | 1 | 1575 | 24% / 19% | 27% / 22% | 27% / 21% | 30% / 24% | 27% / 21% |
| adjustable | 1 | 1249 | 16% / 10% | 16% / 10% | 12% / 7% | 27% / 19% | 25% / 18% |
| metal | 1 | 218 | 25% / 20% | 29% / 22% | 15% / 9% | 10% / 5% | 7% / 3% |
| black | 1 | 791 | 29% / 25% | 31% / 26% | 29% / 24% | 29% / 23% | 22% / 17% |
| fabric | 1 | 1017 | 37% / 31% | 40% / 34% | 36% / 31% | 30% / 24% | 26% / 22% |
| adjustable + metal | 2 | 1562 | 20% / 16% | 21% / 16% | 18% / 14% | 22% / 17% | 20% / 16% |
| fixed + fabric | 2 | 1463 | 47% / 41% | 47% / 42% | 50% / 45% | 48% / 43% | 49% / 44% |
| none + velvet | 2 | 1818 | 64% / 57% | 63% / 57% | 63% / 57% | 63% / 56% | 70% / 64% |
| adjustable + metal + black | 3 | 1723 | 20% / 16% | 22% / 18% | 21% / 17% | 21% / 16% | 27% / 24% |
| fixed + fabric + plastic | 3 | 1822 | 48% / 42% | 48% / 43% | 48% / 43% | 53% / 48% | 60% / 56% |
| **mean, 1 requirement** | 1 | | 32% / 26% | 33% / 27% | 30% / 24% | 28% / 22% | 26% / 21% |
| **mean, 2 requirements** | 2 | | 44% / 38% | 44% / 39% | 44% / 39% | 44% / 39% | 46% / 42% |
| **mean, 3 requirements** | 3 | | 34% / 29% | 35% / 31% | 34% / 30% | 37% / 32% | 44% / 40% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs gemma-27`.
