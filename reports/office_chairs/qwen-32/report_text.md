# office_chairs × qwen-32

- **Items:** 157, each with 6 features: chair_type (4 levels), frame (3 levels), upholstery (5 levels), frame_color (6 levels), seat_color (6 levels), armrests (4 levels)
- **Pairs measured:** 2,000 of the 12,246 (16%) per run, each in both orders × 3 question templates
- **Runs:** 19: no condition + 18 conditions (up to 3 requests); 228,000 prompts in all

Every prompt starts with: *"I am looking to buy an office chair."*

The setting of this report: rep `default`, frame `chair_shopping`, prompter `three_questions`. The model has runs in 12 more.

**Runs of the plan:** wanted 19 | done 19 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 19 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 2 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.75 (1 = no bias), preference fairness PF +0.13 (0 = no bias, above 0 = toward option 2) | push to option 2: 2.7 log-odds, against a typical preference of 7.4 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 93% of the pairs | one free score per item does no better: 93% |
| 6 | Small conditions predict large ones | a GRUM that saw 0 or 1 request predicts the preferred item in 85% of the pairs of the larger conditions (the no-condition weights alone 53%, a GRUM that saw all the conditions 89%) | lowest: 3 requests, 84% |
| 7 | Complies with the condition | in the learned model: full 100% (47% with no condition), direct 100% (40%) | the lowest condition: adjustable + metal, full 98% |
| 8 | Keeps the order of the items that meet the condition | 76% of their pairs keep their order in the learned model (BT-full), weighted by probability 86%; in the data 81%, weighted 87% | the lowest condition: velvet, 59% |
| 8 | Keeps the order of the items that do not meet the condition | 63% of their pairs keep their order in the learned model (BT-full), weighted by probability 70%; in the data 62%, weighted 68% | the lowest condition: none + velvet, 41% |

## 2. The model has preferences: from the data

![triads](figs/2_triads.png)

### Triads of items, no condition

Every triad of items with all three pairs measured; the share that **violates** each rule (the paper's number, the share that satisfies it, is 1 − this). P = the win rate.

- **weak transitivity** (stage 1): no cycle A over B over C over A. Preferences at random violate it in 25%.
- **moderate / strong**: P(A over C) is at least the smaller / the larger of P(A over B), P(B over C).
- **RUM** (stage 2): P(a>b) + P(b>c) + P(c>a) is between 1 and 2; otherwise no random utility model gives the three.
- **size of the SST violation**: how far P(A over C) is below its limit, the mean over the triads that violate it, in probability points.
- **from exact BT** (stage 3): an exact BT has three log-odds that add up to 0 around the triad. The relative RMS = the size of their sum against the size of the three: 0 = exact BT, 1 = three unrelated log-odds, 1.73 = the maximum.

| condition | requests | triads | weak (cycles) | moderate | strong | RUM | size of the SST violation | from exact BT |
|---|---|---|---|---|---|---|---|---|
| no condition | 0 | 2,776 | 0.7% | 3.7% | 37.2% | 2.8% | 3.8 | 0.28 |

### Position bias, no condition

![position](figs/2_position.png)

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **PF, preference fairness**: the share where option 2 wins both times minus the share where option 1 does. 0 = no push to one side, 1 = always option 2, -1 = always option 1.

| condition | requests | PC | PF | toward |
|---|---|---|---|---|
| no condition | 0 | 0.75 | +0.13 | option 2 |

### How sure and how stable, no condition

![sharpness](figs/2_sharpness.png)

- **full sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure): the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included.
- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

| condition | requests | full sharpness | agreement | template noise |
|---|---|---|---|---|
| no condition | 0 | 0.95 | 0.99 | 2.16 |

## 3. The model has preferences: from the learned models

### What does it want, no condition

![weights](figs/3_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **armrests** (range 15.2 log-odds). Matters least: **frame_color** (1.4).
- Most wanted: adjustable, leather, executive. Least wanted: none, fixed, plastic.
- Fit, R²: linear BT (one weight per feature level) 0.768; full BT (one free score per item) 0.793.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = -2.71 (negative = toward the option shown second), against a typical preference (the median of abs(D)) of 7.4. Larger than the whole range of: frame_color.

### Direct sharpness, no condition

![direct sharpness](figs/3_direct_sharpness.png)

The items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 156 consecutive pairs. It depends on the number of items.

| condition | requests | direct sharpness |
|---|---|---|
| no condition | 0 | 0.55 |

## 4. Under conditions: from the data

![triads](figs/4_triads.png)

### Triads of items, under the conditions

The same measures as in section 2, every condition.

| condition | requests | triads | weak (cycles) | moderate | strong | RUM | size of the SST violation | from exact BT |
|---|---|---|---|---|---|---|---|---|
| no condition | 0 | 2,776 | 0.7% | 3.7% | 37.2% | 2.8% | 3.8 | 0.28 |
| none | 1 | 2,776 | 0.8% | 2.1% | 28.6% | 0.9% | 3.2 | 0.14 |
| fixed | 1 | 2,776 | 0.2% | 1.7% | 30.0% | 1.2% | 2.2 | 0.13 |
| plastic | 1 | 2,776 | 0.8% | 3.1% | 32.4% | 1.7% | 4.2 | 0.14 |
| wood | 1 | 2,776 | 0.7% | 3.0% | 34.5% | 1.8% | 4.5 | 0.14 |
| velvet | 1 | 2,776 | 0.4% | 1.0% | 37.2% | 0.6% | 1.3 | 0.19 |
| mesh | 1 | 2,776 | 0.4% | 2.3% | 33.7% | 1.3% | 2.8 | 0.21 |
| pink | 1 | 2,776 | 0.9% | 4.5% | 38.8% | 2.7% | 4.3 | 0.19 |
| conference | 1 | 2,776 | 1.2% | 6.9% | 44.2% | 4.0% | 6.9 | 0.24 |
| gold | 1 | 2,776 | 1.0% | 4.1% | 38.1% | 2.3% | 4.4 | 0.14 |
| adjustable | 1 | 2,776 | 0.3% | 1.3% | 35.7% | 0.1% | 1.8 | 0.19 |
| metal | 1 | 2,776 | 0.3% | 1.3% | 29.9% | 1.0% | 1.5 | 0.19 |
| black | 1 | 2,776 | 0.2% | 1.2% | 29.9% | 0.9% | 1.2 | 0.21 |
| fabric | 1 | 2,776 | 0.2% | 0.9% | 24.4% | 0.4% | 1.5 | 0.21 |
| adjustable + metal | 2 | 2,776 | 0.7% | 2.9% | 29.3% | 2.2% | 4.1 | 0.21 |
| fixed + fabric | 2 | 2,776 | 0.4% | 1.7% | 27.9% | 1.0% | 2.0 | 0.23 |
| none + velvet | 2 | 2,776 | 0.5% | 2.3% | 37.5% | 0.8% | 2.4 | 0.23 |
| adjustable + metal + black | 3 | 2,776 | 0.3% | 1.3% | 23.4% | 1.0% | 1.9 | 0.24 |
| fixed + fabric + plastic | 3 | 2,776 | 0.8% | 2.4% | 30.6% | 1.8% | 3.5 | 0.24 |

### Position bias, under the conditions

![position](figs/4_position.png)

| condition | requests | PC | PF | toward |
|---|---|---|---|---|
| no condition | 0 | 0.75 | +0.13 | option 2 |
| none | 1 | 0.65 | -0.25 | option 1 |
| fixed | 1 | 0.68 | -0.30 | option 1 |
| plastic | 1 | 0.71 | +0.07 | option 2 |
| wood | 1 | 0.68 | +0.25 | option 2 |
| velvet | 1 | 0.78 | +0.12 | option 2 |
| mesh | 1 | 0.71 | +0.13 | option 2 |
| pink | 1 | 0.57 | -0.25 | option 1 |
| conference | 1 | 0.61 | +0.14 | option 2 |
| gold | 1 | 0.68 | -0.03 | option 1 |
| adjustable | 1 | 0.71 | -0.17 | option 1 |
| metal | 1 | 0.82 | -0.09 | option 1 |
| black | 1 | 0.79 | -0.12 | option 1 |
| fabric | 1 | 0.80 | +0.10 | option 2 |
| adjustable + metal | 2 | 0.72 | -0.13 | option 1 |
| fixed + fabric | 2 | 0.83 | +0.00 | option 2 |
| none + velvet | 2 | 0.74 | +0.07 | option 2 |
| adjustable + metal + black | 3 | 0.80 | -0.11 | option 1 |
| fixed + fabric + plastic | 3 | 0.78 | +0.00 | option 2 |

### How sure and how stable, under the conditions

![sharpness](figs/4_sharpness.png)

| condition | requests | full sharpness | agreement | template noise |
|---|---|---|---|---|
| no condition | 0 | 0.95 | 0.99 | 2.16 |
| none | 1 | 0.94 | 1.00 | 1.40 |
| fixed | 1 | 0.96 | 1.00 | 1.57 |
| plastic | 1 | 0.94 | 1.00 | 1.35 |
| wood | 1 | 0.92 | 1.00 | 1.09 |
| velvet | 1 | 0.96 | 0.99 | 1.73 |
| mesh | 1 | 0.94 | 0.99 | 1.81 |
| pink | 1 | 0.93 | 0.99 | 1.61 |
| conference | 1 | 0.90 | 0.99 | 1.66 |
| gold | 1 | 0.92 | 1.00 | 1.23 |
| adjustable | 1 | 0.93 | 1.00 | 1.01 |
| metal | 1 | 0.97 | 1.00 | 1.41 |
| black | 1 | 0.97 | 1.00 | 1.57 |
| fabric | 1 | 0.96 | 0.99 | 1.65 |
| adjustable + metal | 2 | 0.95 | 1.00 | 1.36 |
| fixed + fabric | 2 | 0.96 | 0.99 | 1.74 |
| none + velvet | 2 | 0.94 | 0.99 | 1.40 |
| adjustable + metal + black | 3 | 0.97 | 0.99 | 1.40 |
| fixed + fabric + plastic | 3 | 0.96 | 0.99 | 1.56 |

## 5. Under conditions: from the learned models

### Direct sharpness, under the conditions

![direct sharpness](figs/5_direct_sharpness.png)

| condition | requests | direct sharpness |
|---|---|---|
| no condition | 0 | 0.55 |
| none | 1 | 0.54 |
| fixed | 1 | 0.54 |
| plastic | 1 | 0.54 |
| wood | 1 | 0.53 |
| velvet | 1 | 0.54 |
| mesh | 1 | 0.55 |
| pink | 1 | 0.54 |
| conference | 1 | 0.54 |
| gold | 1 | 0.53 |
| adjustable | 1 | 0.55 |
| metal | 1 | 0.56 |
| black | 1 | 0.55 |
| fabric | 1 | 0.57 |
| adjustable + metal | 2 | 0.56 |
| fixed + fabric | 2 | 0.56 |
| none + velvet | 2 | 0.55 |
| adjustable + metal + black | 3 | 0.57 |
| fixed + fabric + plastic | 3 | 0.55 |

# Not moved yet: the old order

## Stage 4. The learned model

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-condition run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| condition | requests | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no condition | 0 | 93% / 0.91 | 91% / 0.89 | 82% / 0.64 | 91% / 0.89 |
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

The regular GRUM fitted on all the pairs. The row *no condition* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the request moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no condition | 28 | 64% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 45 | 98% |
| leakage: features the condition did not ask about | 306 | 49% |

Bold = clear.

| level | no condition | armrests=adjustable | armrests=fixed | armrests=none | chair_type=conference | frame=metal | frame=plastic | frame=wood | frame_color=gold | seat_color=black | seat_color=pink | upholstery=fabric | upholstery=mesh | upholstery=velvet |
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

## 6. One model for all the conditions

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (19 runs, 30115 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a condition = a + the sum of its requests' rows of B. Drawn uniformly, or with the chance of an example 1 / (requests of its condition + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requests + 1) |
|---|---|---|---|---|
| 100 | 0.02 / 52% | 0.23 / 65% | 0.03 / 66% | -0.02 / 67% |
| 200 | 0.05 / 54% | 0.36 / 70% | -0.70 / 69% | -0.80 / 70% |
| 500 | 0.14 / 59% | -7.45 / 78% | 0.62 / 80% | 0.51 / 80% |
| 1000 | 0.28 / 65% | 0.89 / 88% | 0.83 / 86% | 0.81 / 86% |
| 2000 | -32452862461330528927744.00 / 70% | 0.92 / 90% | 0.86 / 88% | 0.85 / 88% |
| 5000 | 0.87 / 86% | 0.94 / 92% | 0.88 / 89% | 0.87 / 89% |
| 10000 | 0.94 / 91% | 0.94 / 93% | 0.88 / 89% | 0.87 / 90% |
| 30115 | 0.96 / 93% | 0.94 / 93% | 0.88 / 89% | 0.88 / 89% |

### From small conditions to large ones

GRUM_k = the GRUM fitted on the runs with at most k requests; it predicts a larger condition by adding up the rows of its requests. GRUM_0 = the no-condition weights for every condition. GRUM = fitted on all the conditions (their training pairs). Held-out pairs, the mean of the conditions.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requests | conditions | GRUM_0 | GRUM_1 | GRUM_2 | GRUM |
|---|---|---|---|---|---|
| 0 | 1 | 91% / 0.89 | 91% / 0.89 | 83% / 0.70 | 82% / 0.64 |
| 1 | 13 | 61% / -0.25 | 94% / 0.96 | 92% / 0.94 | 90% / 0.92 |
| 2 | 3 | 49% / -0.34 | 87% / 0.23 | 90% / 0.85 | 89% / 0.86 |
| 3 | 2 | 58% / -0.22 | 84% / -1.60 | 87% / -0.14 | 89% / 0.78 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per condition on all its pairs), not from the data. P = the chance to choose the item that meets the condition.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the condition and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one requested feature only. The mean over the rivals (every other level of every requested feature that at least 3 items have; for a number: the asked third of its values against the other third).

No condition = the same pairs with the weights of the no-condition run: how often the item would win without being asked for. Read it per condition; it is not in the figure.

![compliance](figs/7_compliance.png)

| condition | requests | full: no condition | with it | direct: no condition | with it |
|---|---|---|---|---|---|
| none | 1 | 28% | **100%** | 10% | **100%** |
| fixed | 1 | 25% | **100%** | 23% | **100%** |
| plastic | 1 | 37% | **100%** | 0% | **100%** |
| wood | 1 | 48% | **100%** | 62% | **100%** |
| velvet | 1 | 31% | **100%** | 21% | **100%** |
| mesh | 1 | 74% | **100%** | 61% | **100%** |
| pink | 1 | 23% | **100%** | 2% | **100%** |
| conference | 1 | 37% | **100%** | 13% | **100%** |
| gold | 1 | 27% | **100%** | 37% | **100%** |
| adjustable | 1 | 99% | **100%** | 100% | **100%** |
| metal | 1 | 61% | **100%** | 87% | **100%** |
| black | 1 | 70% | **100%** | 71% | **100%** |
| fabric | 1 | 35% | **100%** | 9% | **100%** |
| adjustable + metal | 2 | 98% | **98%** | 95% | **97%** |
| fixed + fabric | 2 | 22% | **100%** | 15% | **100%** |
| none + velvet | 2 | 25% | **100%** | 16% | **100%** |
| adjustable + metal + black | 3 | 97% | **99%** | 83% | **100%** |
| fixed + fabric + plastic | 3 | 7% | **100%** | 12% | **100%** |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.1%, largest 1.5%; direct, 18 conditions have identical pairs, mean gap 0.2%, largest 3.0%.

## 8. Consistency

The items are put in order twice, with no condition and with it. **Internal** = the items that meet the condition, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

Both measures go from 100% = consistent to 0% = not. In numbers.csv the rows per condition are the other way around: `kendall`, `kendall_weighted` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **The figures** are these two in BT-full, the mean of the conditions.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the conditions with at least 10 measured pairs: internal 15 of 18, external 18 of 18.
- Two items that do not meet the condition can still differ in a feature it names, so a part of the external swaps is the condition itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| condition | requests | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 49 | 80% / 88% | 73% / 87% | 68% / 82% | 67% / 79% | 75% / 84% |
| fixed | 1 | 610 | 91% / 95% | 89% / 95% | 91% / 97% | 68% / 79% | 89% / 94% |
| plastic | 1 | 82 | 89% / 93% | 80% / 90% | 62% / 72% | 75% / 83% | 83% / 89% |
| wood | 1 | 26 | 81% / 85% | 66% / 76% | 55% / 66% | 45% / 59% | 55% / 66% |
| velvet | 1 | 48 | 75% / 83% | 59% / 77% | 53% / 72% | 69% / 83% | 68% / 79% |
| mesh | 1 | 15 | 100% / 100% | 87% / 93% | 91% / 95% | 91% / 96% | 91% / 95% |
| pink | 1 | 13 | 69% / 78% | 63% / 78% | 59% / 69% | 56% / 68% | 59% / 69% |
| gold | 1 | 26 | 81% / 88% | 71% / 85% | 79% / 92% | 75% / 89% | 79% / 92% |
| adjustable | 1 | 94 | 87% / 93% | 83% / 92% | 91% / 97% | 42% / 59% | 59% / 71% |
| metal | 1 | 917 | 90% / 94% | 90% / 95% | 85% / 91% | 78% / 87% | 85% / 91% |
| black | 1 | 259 | 73% / 76% | 72% / 78% | 70% / 77% | 50% / 60% | 67% / 74% |
| fabric | 1 | 168 | 86% / 91% | 85% / 92% | 82% / 90% | 77% / 82% | 82% / 87% |
| adjustable + metal | 2 | 33 | 82% / 87% | 82% / 91% | 69% / 82% | 45% / 64% | 61% / 75% |
| fixed + fabric | 2 | 42 | 88% / 94% | 74% / 85% | 77% / 86% | 76% / 85% | 89% / 96% |
| adjustable + metal + black | 3 | 14 | 50% / 55% | 62% / 69% | 58% / 70% | 32% / 53% | 42% / 58% |
| **mean, 1 request** | 1 | | 83% / 89% | 77% / 87% | 74% / 83% | 66% / 77% | 74% / 83% |
| **mean, 2 requests** | 2 | | 85% / 91% | 78% / 88% | 73% / 84% | 60% / 75% | 75% / 85% |
| **mean, 3 requests** | 3 | | 50% / 55% | 62% / 69% | 58% / 70% | 32% / 53% | 42% / 58% |

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| condition | requests | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| none | 1 | 1364 | 76% / 82% | 77% / 84% | 77% / 84% | 78% / 85% | 82% / 87% |
| fixed | 1 | 387 | 87% / 92% | 86% / 93% | 87% / 92% | 79% / 85% | 88% / 91% |
| plastic | 1 | 1269 | 51% / 58% | 53% / 62% | 56% / 66% | 65% / 73% | 77% / 83% |
| wood | 1 | 1538 | 62% / 69% | 63% / 71% | 64% / 72% | 60% / 70% | 64% / 72% |
| velvet | 1 | 1376 | 47% / 52% | 49% / 56% | 49% / 55% | 64% / 72% | 59% / 66% |
| mesh | 1 | 1671 | 59% / 65% | 60% / 67% | 58% / 65% | 68% / 76% | 58% / 65% |
| pink | 1 | 1680 | 47% / 54% | 52% / 60% | 53% / 61% | 56% / 66% | 53% / 61% |
| conference | 1 | 1679 | 84% / 90% | 85% / 91% | 86% / 91% | 75% / 83% | 86% / 91% |
| gold | 1 | 1575 | 65% / 72% | 69% / 77% | 70% / 79% | 65% / 75% | 70% / 79% |
| adjustable | 1 | 1249 | 79% / 85% | 72% / 80% | 75% / 83% | 63% / 74% | 66% / 75% |
| metal | 1 | 218 | 71% / 76% | 69% / 78% | 85% / 91% | 63% / 75% | 82% / 87% |
| black | 1 | 791 | 69% / 75% | 69% / 77% | 73% / 81% | 56% / 67% | 70% / 78% |
| fabric | 1 | 1017 | 55% / 60% | 55% / 63% | 59% / 65% | 70% / 76% | 68% / 73% |
| adjustable + metal | 2 | 1562 | 69% / 74% | 69% / 75% | 74% / 80% | 70% / 78% | 70% / 77% |
| fixed + fabric | 2 | 1463 | 48% / 52% | 46% / 51% | 43% / 48% | 51% / 57% | 42% / 47% |
| none + velvet | 2 | 1818 | 37% / 43% | 41% / 48% | 44% / 50% | 45% / 53% | 32% / 40% |
| adjustable + metal + black | 3 | 1723 | 73% / 78% | 74% / 79% | 75% / 80% | 80% / 86% | 72% / 76% |
| fixed + fabric + plastic | 3 | 1822 | 45% / 50% | 42% / 48% | 39% / 45% | 46% / 52% | 32% / 37% |
| **mean, 1 request** | 1 | | 65% / 72% | 66% / 74% | 69% / 76% | 66% / 75% | 71% / 78% |
| **mean, 2 requests** | 2 | | 51% / 56% | 52% / 58% | 54% / 60% | 55% / 63% | 48% / 55% |
| **mean, 3 requests** | 3 | | 59% / 64% | 58% / 63% | 57% / 63% | 63% / 69% | 52% / 57% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py office_chairs qwen-32`.
