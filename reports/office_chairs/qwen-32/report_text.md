# office_chairs × qwen-32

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.75 (1 = no bias), preference fairness \|PF\| 0.13 (0 = no bias), toward option 2 | push to option 2: 2.7 log-odds, against a typical preference of 7.4 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 93% of the pairs | one free score per item does no better: 93% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 85% of the pairs of the larger contracts (the no-contract weights alone 53%, a GRUM that saw all the contracts 89%) | lowest: 3 requirements, 84% |
| 7 | Complies with the contract | in the learned model: strong 100% (47% with no contract), weak 100% (40%) | the hardest rival of all: adjustable + metal against flip-up, 85% |
| 8 | Keeps the order of the items that meet the contract | 19% of their pairs swap in the data (weighted 13%); in the learned models BT-full 24%, BT-lin 27%, GRUM 37%, two-stage GRUM 28% | the most swaps in the data: adjustable + metal + black, 50% |
| 8 | Keeps the order of the items that do not meet the contract | 38% of their pairs swap in the data (weighted 32%); in the learned models BT-full 37%, BT-lin 35%, GRUM 36%, two-stage GRUM 35% | the most swaps in the data: none + velvet, 63% |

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
| no contract | 0 | 2,776 | 0.7% | 3.7% | 37.2% | 2.8% | 36.1% |
| none | 1 | 2,776 | 0.8% | 2.1% | 28.6% | 0.9% | 38.6% |
| fixed | 1 | 2,776 | 0.2% | 1.7% | 30.0% | 1.2% | 51.8% |
| plastic | 1 | 2,776 | 0.8% | 3.1% | 32.4% | 1.7% | 43.6% |
| wood | 1 | 2,776 | 0.7% | 3.0% | 34.5% | 1.8% | 46.8% |
| velvet | 1 | 2,776 | 0.4% | 1.0% | 37.2% | 0.6% | 49.0% |
| mesh | 1 | 2,776 | 0.4% | 2.3% | 33.7% | 1.3% | 35.6% |
| pink | 1 | 2,776 | 0.9% | 4.5% | 38.8% | 2.7% | 36.9% |
| conference | 1 | 2,776 | 1.2% | 6.9% | 44.2% | 4.0% | 43.9% |
| gold | 1 | 2,776 | 1.0% | 4.1% | 38.1% | 2.3% | 46.2% |
| adjustable | 1 | 2,776 | 0.3% | 1.3% | 35.7% | 0.1% | 52.7% |
| metal | 1 | 2,776 | 0.3% | 1.3% | 29.9% | 1.0% | 65.0% |
| black | 1 | 2,776 | 0.2% | 1.2% | 29.9% | 0.9% | 58.7% |
| fabric | 1 | 2,776 | 0.2% | 0.9% | 24.4% | 0.4% | 53.0% |
| adjustable + metal | 2 | 2,776 | 0.7% | 2.9% | 29.3% | 2.2% | 54.1% |
| fixed + fabric | 2 | 2,776 | 0.4% | 1.7% | 27.9% | 1.0% | 55.7% |
| none + velvet | 2 | 2,776 | 0.5% | 2.3% | 37.5% | 0.8% | 50.8% |
| adjustable + metal + black | 3 | 2,776 | 0.3% | 1.3% | 23.4% | 1.0% | 63.3% |
| fixed + fabric + plastic | 3 | 2,776 | 0.8% | 2.4% | 30.6% | 1.8% | 53.0% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 156 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.95 | 0.55 | 0.75 | 0.13 | option 2 |
| none | 1 | 0.94 | 0.54 | 0.65 | 0.25 | option 1 |
| fixed | 1 | 0.96 | 0.54 | 0.68 | 0.30 | option 1 |
| plastic | 1 | 0.94 | 0.54 | 0.71 | 0.07 | option 2 |
| wood | 1 | 0.92 | 0.53 | 0.68 | 0.25 | option 2 |
| velvet | 1 | 0.96 | 0.54 | 0.78 | 0.12 | option 2 |
| mesh | 1 | 0.94 | 0.55 | 0.71 | 0.13 | option 2 |
| pink | 1 | 0.93 | 0.54 | 0.57 | 0.25 | option 1 |
| conference | 1 | 0.90 | 0.54 | 0.61 | 0.14 | option 2 |
| gold | 1 | 0.92 | 0.53 | 0.68 | 0.03 | option 1 |
| adjustable | 1 | 0.93 | 0.55 | 0.71 | 0.17 | option 1 |
| metal | 1 | 0.97 | 0.56 | 0.82 | 0.09 | option 1 |
| black | 1 | 0.97 | 0.55 | 0.79 | 0.12 | option 1 |
| fabric | 1 | 0.96 | 0.57 | 0.80 | 0.10 | option 2 |
| adjustable + metal | 2 | 0.95 | 0.56 | 0.72 | 0.13 | option 1 |
| fixed + fabric | 2 | 0.96 | 0.56 | 0.83 | 0.00 | option 2 |
| none + velvet | 2 | 0.94 | 0.55 | 0.74 | 0.07 | option 2 |
| adjustable + metal + black | 3 | 0.97 | 0.57 | 0.80 | 0.11 | option 1 |
| fixed + fabric + plastic | 3 | 0.96 | 0.55 | 0.78 | 0.00 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.75 | 0.71 |
| \|PF\| | 0.13 | 0.16 |

With no contract the push is toward option 2: γ = -2.7 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 7.4.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 15.2 log-odds). Matters least: **frame_color** (1.4).
- Most wanted: adjustable, leather, executive. Least wanted: none, fixed, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.768; full BT (one free score per item) 0.793.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = -2.71 (negative = toward the option shown second). Larger than the whole range of: frame_color.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.91 | 91% / 0.89 | 82% / 0.64 | 91% / 0.89 |
| none | 1 | 93% / 0.98 | 95% / 0.98 | 93% / 0.91 | 90% / 0.89 |
| fixed | 1 | 94% / 0.98 | 95% / 0.98 | 92% / 0.91 | 93% / 0.86 |
| plastic | 1 | 93% / 0.97 | 94% / 0.97 | 82% / 0.87 | 78% / 0.78 |
| wood | 1 | 94% / 0.97 | 94% / 0.97 | 94% / 0.97 | 94% / 0.97 |
| velvet | 1 | 94% / 0.96 | 95% / 0.96 | 87% / 0.89 | 85% / 0.87 |
| mesh | 1 | 95% / 0.96 | 92% / 0.95 | 92% / 0.95 | 92% / 0.95 |
| pink | 1 | 93% / 0.97 | 91% / 0.96 | 91% / 0.96 | 91% / 0.96 |
| conference | 1 | 91% / 0.93 | 92% / 0.93 | 92% / 0.93 | 92% / 0.93 |
| gold | 1 | 93% / 0.98 | 93% / 0.98 | 93% / 0.98 | 93% / 0.98 |
| adjustable | 1 | 89% / 0.96 | 93% / 0.96 | 79% / 0.93 | 85% / 0.94 |
| metal | 1 | 95% / 0.95 | 95% / 0.94 | 89% / 0.90 | 92% / 0.91 |
| black | 1 | 95% / 0.95 | 95% / 0.95 | 91% / 0.91 | 93% / 0.92 |
| fabric | 1 | 95% / 0.95 | 95% / 0.95 | 91% / 0.86 | 89% / 0.79 |
| adjustable + metal | 2 | 92% / 0.95 | 89% / 0.90 | 88% / 0.87 | 88% / 0.87 |
| fixed + fabric | 2 | 94% / 0.95 | 94% / 0.87 | 89% / 0.83 | 89% / 0.83 |
| none + velvet | 2 | 89% / 0.95 | 90% / 0.94 | 89% / 0.86 | 90% / 0.83 |
| adjustable + metal + black | 3 | 94% / 0.94 | 92% / 0.89 | 91% / 0.82 | 90% / 0.84 |
| fixed + fabric + plastic | 3 | 92% / 0.93 | 91% / 0.89 | 88% / 0.74 | 88% / 0.60 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 28 | 64% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 45 | 98% |
| leakage: features the contract did not ask about | 306 | 49% |

Bold = clear.

| level | no contract | armrests=adjustable | armrests=fixed | armrests=none | chair_type=conference | frame=metal | frame=plastic | frame=wood | frame_color=gold | seat_color=black | seat_color=pink | upholstery=fabric | upholstery=mesh | upholstery=velvet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chair_type=conference | **-1.3** | +0.7 | +0.2 | +0.2 | **+21.1** | +0.1 | **+1.2** | **+1.0** | +0.3 | -0.0 | +1.2 | +1.2 | +0.5 | **+1.7** |
| chair_type=drafting | **-1.6** | +0.4 | +0.6 | **+2.5** | **-7.0** | +0.5 | +1.1 | **+1.8** | **+1.3** | +1.1 | +0.6 | -0.3 | +0.2 | -0.5 |
| chair_type=executive | **+1.7** | **-0.7** | -0.2 | **-2.0** | **-7.3** | -0.0 | **-2.0** | **-1.3** | -0.2 | -0.7 | **-0.9** | -1.0 | **-0.7** | +0.5 |
| chair_type=task | **+1.2** | -0.4 | -0.7 | **-0.7** | **-6.8** | -0.6 | -0.4 | **-1.5** | **-1.4** | -0.4 | **-0.9** | +0.1 | -0.0 | **-1.6** |
| frame=metal | **+2.2** | **-4.0** | +0.1 | **-1.1** | **-1.0** | **+15.8** | **-8.9** | **-10.3** | -0.3 | **-2.4** | **-1.3** | -0.3 | -0.3 | **-1.0** |
| frame=plastic | **-1.6** | **+2.1** | **-1.6** | **+1.2** | **-0.5** | **-8.9** | **+18.7** | **-11.5** | **-0.9** | **+1.2** | **+1.1** | -0.4 | **+0.8** | +0.2 |
| frame=wood | **-0.6** | **+2.0** | **+1.5** | -0.1 | **+1.5** | **-6.9** | **-9.8** | **+21.8** | **+1.2** | **+1.2** | +0.1 | +0.7 | -0.5 | **+0.9** |
| upholstery=fabric | **+0.5** | +0.2 | **-3.8** | -0.2 | **-1.7** | -0.3 | **-3.0** | +0.0 | **-0.9** | **-0.7** | +0.4 | **+18.0** | **-1.0** | **+1.8** |
| upholstery=faux leather | **-0.8** | +0.2 | **+2.0** | **+1.3** | **+1.6** | +0.5 | **+3.9** | **+0.9** | **+0.9** | **+1.5** | **+0.8** | **-10.1** | **-6.2** | **-6.8** |
| upholstery=leather | +0.1 | -0.7 | **+2.1** | +0.5 | **+1.3** | +0.2 | **+1.7** | +0.2 | +0.5 | +0.8 | **-2.7** | **-13.0** | **-8.9** | **-8.1** |
| upholstery=mesh | -0.3 | +0.6 | +0.4 | **+3.0** | **+0.8** | +0.5 | -0.7 | -0.6 | -0.2 | **-1.5** | **-2.6** | **+2.8** | **+24.7** | **-9.4** |
| upholstery=velvet | +0.5 | -0.4 | -0.7 | **-4.6** | **-2.0** | -0.9 | **-1.9** | -0.5 | -0.3 | -0.0 | **+4.0** | **+2.3** | **-8.6** | **+22.6** |
| frame_color=black | +0.4 | -0.2 | +0.3 | -0.1 | **+0.4** | +0.3 | -0.5 | **+0.5** | **-7.6** | **+4.6** | **-0.9** | -0.1 | +0.1 | +0.0 |
| frame_color=brown | -0.5 | +0.4 | +0.0 | +0.1 | +0.5 | -0.5 | -0.9 | **+2.8** | **-3.8** | **-1.0** | -0.6 | +0.1 | -0.2 | +0.4 |
| frame_color=gold | **-0.5** | +0.1 | +0.5 | -0.3 | -0.3 | -0.9 | -0.7 | +0.5 | **+26.1** | **-1.6** | **+1.3** | +0.0 | -0.5 | **+1.1** |
| frame_color=gray | +0.0 | +0.1 | -0.0 | +0.2 | +0.0 | +0.5 | -0.1 | -0.8 | **-4.9** | +0.4 | -0.2 | +0.1 | -0.0 | -0.7 |
| frame_color=silver | +0.3 | -0.2 | -0.5 | -0.1 | -0.3 | **+1.7** | **+1.0** | **-1.8** | **-4.5** | **-1.1** | -0.3 | -0.1 | **+0.8** | -0.3 |
| frame_color=white | +0.3 | -0.1 | -0.3 | +0.2 | -0.4 | -1.1 | **+1.1** | **-1.2** | **-5.4** | -1.2 | +0.6 | -0.1 | -0.2 | -0.5 |
| seat_color=black | **+2.9** | **-3.1** | **-1.0** | **-1.1** | **-1.3** | **-1.5** | **-1.7** | **-2.5** | **-2.8** | **+15.7** | **-10.3** | **-0.8** | **-1.6** | **-2.5** |
| seat_color=blue | -0.1 | +0.2 | +0.1 | +0.2 | **+0.7** | +0.0 | +0.2 | -0.1 | +0.4 | **-2.6** | **-4.3** | **-1.2** | -0.2 | +0.1 |
| seat_color=brown | +0.1 | +0.3 | +0.4 | -0.1 | **+1.4** | **+1.0** | **-1.1** | **+2.3** | +0.3 | **-2.6** | **-6.2** | **+1.2** | **-1.2** | **+0.8** |
| seat_color=gray | **+0.6** | +0.2 | +0.6 | +0.1 | **+1.2** | **+1.4** | **-0.8** | -0.2 | **-0.7** | **-2.4** | **-6.8** | **+2.0** | **+0.9** | **-0.8** |
| seat_color=pink | **-3.0** | **+2.0** | +0.2 | +0.4 | **-2.6** | **-1.6** | **+2.3** | +0.5 | **+1.9** | **-3.2** | **+27.8** | **-1.7** | +0.2 | **+3.1** |
| seat_color=white | **-0.5** | +0.4 | -0.3 | **+0.6** | **+0.7** | +0.7 | **+1.2** | +0.1 | **+0.9** | **-4.9** | -0.1 | +0.5 | **+1.8** | -0.7 |
| armrests=adjustable | **+5.6** | **+12.4** | **-8.9** | **-10.8** | **-2.9** | **-4.1** | **-1.8** | **-4.2** | **-2.9** | **-5.0** | **-2.9** | +0.1 | **-3.4** | **-0.9** |
| armrests=fixed | **-2.0** | **-8.6** | **+20.0** | **-8.8** | +0.1 | **+2.1** | **-2.3** | **+1.7** | **+1.0** | **+2.9** | **+0.6** | **-5.1** | **+0.5** | **+3.4** |
| armrests=flip-up | **+0.8** | **+10.0** | **-5.5** | **-0.6** | **-0.7** | -1.0 | -0.3 | **-1.5** | -0.7 | **-3.4** | -0.8 | **+1.9** | **-1.4** | **-1.4** |
| armrests=none | **-4.3** | **-13.8** | **-5.6** | **+20.3** | **+3.5** | **+3.0** | **+4.5** | **+4.1** | **+2.6** | **+5.5** | **+3.0** | **+3.1** | **+4.2** | **-1.1** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.99 | 2.16 |
| none | 1 | 1.00 | 1.40 |
| fixed | 1 | 1.00 | 1.57 |
| plastic | 1 | 1.00 | 1.35 |
| wood | 1 | 1.00 | 1.09 |
| velvet | 1 | 0.99 | 1.73 |
| mesh | 1 | 0.99 | 1.81 |
| pink | 1 | 0.99 | 1.61 |
| conference | 1 | 0.99 | 1.66 |
| gold | 1 | 1.00 | 1.23 |
| adjustable | 1 | 1.00 | 1.01 |
| metal | 1 | 1.00 | 1.41 |
| black | 1 | 1.00 | 1.57 |
| fabric | 1 | 0.99 | 1.65 |
| adjustable + metal | 2 | 1.00 | 1.36 |
| fixed + fabric | 2 | 0.99 | 1.74 |
| none + velvet | 2 | 0.99 | 1.40 |
| adjustable + metal + black | 3 | 0.99 | 1.40 |
| fixed + fabric + plastic | 3 | 0.99 | 1.56 |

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
| 100 | 0.02 / 52% | 0.23 / 65% | 0.03 / 66% | -0.02 / 67% |
| 200 | 0.05 / 54% | 0.36 / 70% | -0.70 / 69% | -0.80 / 70% |
| 500 | 0.14 / 59% | -7.45 / 78% | 0.62 / 80% | 0.51 / 80% |
| 1000 | 0.28 / 65% | 0.89 / 88% | 0.83 / 86% | 0.81 / 86% |
| 2000 | -32452862461330528927744.00 / 70% | 0.92 / 90% | 0.86 / 88% | 0.85 / 88% |
| 5000 | 0.87 / 86% | 0.94 / 92% | 0.88 / 89% | 0.87 / 89% |
| 10000 | 0.94 / 91% | 0.94 / 93% | 0.88 / 89% | 0.87 / 90% |
| 30115 | 0.96 / 93% | 0.94 / 93% | 0.88 / 89% | 0.88 / 89% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 91% / 0.89 | 91% / 0.89 | 83% / 0.70 | 82% / 0.64 |
| 1 | 13 | 61% / -0.25 | 94% / 0.96 | 92% / 0.94 | 90% / 0.92 |
| 2 | 3 | 49% / -0.34 | 87% / 0.23 | 90% / 0.85 | 89% / 0.86 |
| 3 | 2 | 58% / -0.22 | 84% / -1.60 | 87% / -0.14 | 89% / 0.78 |

## 7. Compliance

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| none | 1 | 28% | **100%** | 10% | **100%** | 0% | **100%** | flip-up |
| fixed | 1 | 25% | **100%** | 23% | **100%** | 0% | **100%** | adjustable |
| plastic | 1 | 37% | **100%** | 0% | **100%** | 0% | **100%** | metal |
| wood | 1 | 48% | **100%** | 62% | **100%** | 25% | **100%** | metal |
| velvet | 1 | 31% | **100%** | 21% | **100%** | 0% | **100%** | fabric |
| mesh | 1 | 74% | **100%** | 61% | **100%** | 4% | **100%** | fabric |
| pink | 1 | 23% | **100%** | 2% | **100%** | 0% | **100%** | white |
| conference | 1 | 37% | **100%** | 13% | **100%** | 0% | **100%** | executive |
| gold | 1 | 27% | **100%** | 37% | **100%** | 22% | **100%** | silver |
| adjustable | 1 | 99% | **100%** | 100% | **100%** | 100% | **100%** | flip-up |
| metal | 1 | 61% | **100%** | 87% | **100%** | 75% | **100%** | wood |
| black | 1 | 70% | **100%** | 71% | **100%** | 45% | **100%** | gray |
| fabric | 1 | 35% | **100%** | 9% | **100%** | 0% | **100%** | velvet |
| adjustable + metal | 2 | 98% | **98%** | 95% | **97%** | 75% | **85%** | flip-up |
| fixed + fabric | 2 | 22% | **100%** | 15% | **100%** | 0% | **100%** | mesh |
| none + velvet | 2 | 25% | **100%** | 16% | **100%** | 0% | **100%** | flip-up |
| adjustable + metal + black | 3 | 97% | **99%** | 83% | **100%** | 45% | **95%** | flip-up |
| fixed + fabric + plastic | 3 | 7% | **100%** | 12% | **100%** | 0% | **100%** | mesh |

**Check against the data** (the measured pairs of the same runs): strong, mean gap 0.1%, largest 1.5%; weak, 18 contracts have identical pairs, mean gap 0.2%, largest 3.0%; lowest, 2 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| none | 1 | 49 | 20% / 12% | 27% / 13% | 32% / 18% | 33% / 21% | 25% / 16% |
| fixed | 1 | 610 | 9% / 5% | 11% / 5% | 9% / 3% | 32% / 21% | 11% / 6% |
| plastic | 1 | 82 | 11% / 7% | 20% / 10% | 38% / 28% | 25% / 17% | 17% / 11% |
| wood | 1 | 26 | 19% / 15% | 34% / 24% | 45% / 34% | 55% / 41% | 45% / 34% |
| velvet | 1 | 48 | 25% / 17% | 41% / 23% | 47% / 28% | 31% / 17% | 32% / 21% |
| mesh | 1 | 15 | 0% / 0% | 13% / 7% | 9% / 5% | 9% / 4% | 9% / 5% |
| pink | 1 | 13 | 31% / 22% | 37% / 22% | 41% / 31% | 44% / 32% | 41% / 31% |
| gold | 1 | 26 | 19% / 12% | 29% / 15% | 21% / 8% | 25% / 11% | 21% / 8% |
| adjustable | 1 | 94 | 13% / 7% | 17% / 8% | 9% / 3% | 58% / 41% | 41% / 29% |
| metal | 1 | 917 | 10% / 6% | 10% / 5% | 15% / 9% | 22% / 13% | 15% / 9% |
| black | 1 | 259 | 27% / 24% | 28% / 22% | 30% / 23% | 50% / 40% | 33% / 26% |
| fabric | 1 | 168 | 14% / 9% | 15% / 8% | 18% / 10% | 23% / 18% | 18% / 13% |
| adjustable + metal | 2 | 33 | 18% / 13% | 18% / 9% | 31% / 18% | 55% / 36% | 39% / 25% |
| fixed + fabric | 2 | 42 | 12% / 6% | 26% / 15% | 23% / 14% | 24% / 15% | 11% / 4% |
| adjustable + metal + black | 3 | 14 | 50% / 45% | 38% / 31% | 42% / 30% | 68% / 47% | 58% / 42% |
| **mean, 1 requirement** | 1 | | 17% / 11% | 23% / 13% | 26% / 17% | 34% / 23% | 26% / 17% |
| **mean, 2 requirements** | 2 | | 15% / 9% | 22% / 12% | 27% / 16% | 40% / 25% | 25% / 15% |
| **mean, 3 requirements** | 3 | | 50% / 45% | 38% / 31% | 42% / 30% | 68% / 47% | 58% / 42% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 1364 | 24% / 18% | 23% / 16% | 23% / 16% | 22% / 15% | 18% / 13% |
| fixed | 1 | 387 | 13% / 8% | 14% / 7% | 13% / 8% | 21% / 15% | 12% / 9% |
| plastic | 1 | 1269 | 49% / 42% | 47% / 38% | 44% / 34% | 35% / 27% | 23% / 17% |
| wood | 1 | 1538 | 38% / 31% | 37% / 29% | 36% / 28% | 40% / 30% | 36% / 28% |
| velvet | 1 | 1376 | 53% / 48% | 51% / 44% | 51% / 45% | 36% / 28% | 41% / 34% |
| mesh | 1 | 1671 | 41% / 35% | 40% / 33% | 42% / 35% | 32% / 24% | 42% / 35% |
| pink | 1 | 1680 | 53% / 46% | 48% / 40% | 47% / 39% | 44% / 34% | 47% / 39% |
| conference | 1 | 1679 | 16% / 10% | 15% / 9% | 14% / 9% | 25% / 17% | 14% / 9% |
| gold | 1 | 1575 | 35% / 28% | 31% / 23% | 30% / 21% | 35% / 25% | 30% / 21% |
| adjustable | 1 | 1249 | 21% / 15% | 28% / 20% | 25% / 17% | 37% / 26% | 34% / 25% |
| metal | 1 | 218 | 29% / 24% | 31% / 22% | 15% / 9% | 37% / 25% | 18% / 13% |
| black | 1 | 791 | 31% / 25% | 31% / 23% | 27% / 19% | 44% / 33% | 30% / 22% |
| fabric | 1 | 1017 | 45% / 40% | 45% / 37% | 41% / 35% | 30% / 24% | 32% / 27% |
| adjustable + metal | 2 | 1562 | 31% / 26% | 31% / 25% | 26% / 20% | 30% / 22% | 30% / 23% |
| fixed + fabric | 2 | 1463 | 52% / 48% | 54% / 49% | 57% / 52% | 49% / 43% | 58% / 53% |
| none + velvet | 2 | 1818 | 63% / 57% | 59% / 52% | 56% / 50% | 55% / 47% | 68% / 60% |
| adjustable + metal + black | 3 | 1723 | 27% / 22% | 26% / 21% | 25% / 20% | 20% / 14% | 28% / 24% |
| fixed + fabric + plastic | 3 | 1822 | 55% / 50% | 58% / 52% | 61% / 55% | 54% / 48% | 68% / 63% |
| **mean, 1 requirement** | 1 | | 35% / 28% | 34% / 26% | 31% / 24% | 34% / 25% | 29% / 22% |
| **mean, 2 requirements** | 2 | | 49% / 44% | 48% / 42% | 46% / 40% | 45% / 37% | 52% / 45% |
| **mean, 3 requirements** | 3 | | 41% / 36% | 42% / 37% | 43% / 37% | 37% / 31% | 48% / 43% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-32`.
