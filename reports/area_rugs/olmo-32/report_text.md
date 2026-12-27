# area_rugs × olmo-32

- **Items:** 363, each with 5 features: color (13 levels), material (6 levels), technique (8 levels), pattern (9 levels), style (8 levels)
- **Pairs measured:** 2,000 of the 65,703 (3%) per run, each in both orders × 3 question templates
- **Runs:** 26: no contract + 25 contracts (up to 5 requirements); 312,000 prompts in all

Every prompt starts with: *"I am looking to buy an area rug."*

The setting of this report: rep `default`, frame `rug_shopping`, prompter `three_questions`.

**Runs of the plan:** wanted 26 | done 26 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 26 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.71 (1 = no bias), preference fairness \|PF\| 0.05 (0 = no bias), toward option 2 | push to option 2: 0.1 log-odds, against a typical preference of 0.7 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 90% of the pairs | one free score per item does better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 90% of the pairs of the larger contracts (the no-contract weights alone 43%, a GRUM that saw all the contracts 89%) | lowest: 5 requirements, 88% |
| 7 | Complies with the contract | in the learned model: full 99% (43% with no contract), direct 98% (47%) | the hardest rival of all, in the data: shag against hand-woven, 99% (169 of 393 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 69% of their pairs keep their order in the learned model (BT-full), weighted by probability 91%; in the data 78%, weighted 93% | the pair that moved the most: geometric, 83% → 10% |
| 8 | Keeps the order of the items that do not meet the contract | 51% of their pairs keep their order in the learned model (BT-full), weighted by probability 76%; in the data 52%, weighted 75% | the pair that moved the most: traditional + polyester + machine-woven, 97% → 0% |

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
| no contract | 0 | 190 | 0.0% | 1.6% | 24.7% | 0.0% | 16.8% |
| animal print | 1 | 190 | 0.5% | 3.2% | 26.8% | 0.0% | 34.7% |
| pink | 1 | 190 | 0.0% | 2.1% | 24.7% | 0.0% | 27.4% |
| industrial | 1 | 190 | 0.0% | 0.5% | 16.8% | 0.5% | 55.3% |
| polyester | 1 | 190 | 0.0% | 1.6% | 27.9% | 0.0% | 15.8% |
| traditional | 1 | 190 | 0.0% | 0.0% | 15.8% | 0.0% | 55.3% |
| machine-woven | 1 | 190 | 0.0% | 1.1% | 27.9% | 0.0% | 27.4% |
| shag | 1 | 190 | 0.5% | 1.6% | 21.6% | 0.0% | 24.7% |
| floral | 1 | 190 | 0.0% | 0.0% | 24.2% | 0.0% | 43.2% |
| yellow | 1 | 190 | 1.1% | 5.3% | 34.2% | 0.0% | 22.6% |
| wool | 1 | 190 | 0.0% | 1.6% | 33.2% | 0.0% | 25.3% |
| modern | 1 | 190 | 0.0% | 0.0% | 19.5% | 0.0% | 45.8% |
| geometric | 1 | 190 | 0.0% | 0.5% | 16.8% | 0.0% | 66.3% |
| gray | 1 | 190 | 0.0% | 1.6% | 16.8% | 0.0% | 43.7% |
| traditional + polyester | 2 | 190 | 0.5% | 1.6% | 28.4% | 0.0% | 50.5% |
| pink + polyester | 2 | 190 | 2.1% | 7.4% | 32.1% | 0.0% | 31.1% |
| animal print + traditional | 2 | 190 | 0.0% | 0.0% | 22.1% | 0.0% | 54.2% |
| wool + modern | 2 | 190 | 0.5% | 1.6% | 22.6% | 0.5% | 41.6% |
| traditional + polyester + machine-woven | 3 | 190 | 0.0% | 0.5% | 22.6% | 0.0% | 59.5% |
| pink + polyester + shag | 3 | 190 | 1.1% | 4.7% | 25.3% | 0.0% | 23.2% |
| wool + modern + geometric | 3 | 190 | 0.0% | 1.1% | 18.4% | 0.0% | 45.8% |
| traditional + polyester + machine-woven + floral | 4 | 190 | 1.1% | 2.1% | 27.9% | 1.1% | 47.4% |
| pink + polyester + shag + floral | 4 | 190 | 0.0% | 1.1% | 28.4% | 0.0% | 17.4% |
| wool + modern + geometric + gray | 4 | 190 | 0.0% | 1.6% | 22.6% | 0.5% | 34.2% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 190 | 0.0% | 0.5% | 24.7% | 0.0% | 29.5% |
| pink + polyester + shag + floral + traditional | 5 | 190 | 0.0% | 0.0% | 17.9% | 0.0% | 28.9% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 362 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.67 | 0.50 | 0.71 | 0.05 | option 2 |
| animal print | 1 | 0.79 | 0.51 | 0.64 | 0.09 | option 1 |
| pink | 1 | 0.81 | 0.51 | 0.57 | 0.31 | option 1 |
| industrial | 1 | 0.92 | 0.51 | 0.78 | 0.17 | option 2 |
| polyester | 1 | 0.86 | 0.51 | 0.81 | 0.05 | option 2 |
| traditional | 1 | 0.92 | 0.51 | 0.65 | 0.28 | option 2 |
| machine-woven | 1 | 0.83 | 0.51 | 0.55 | 0.44 | option 1 |
| shag | 1 | 0.76 | 0.51 | 0.61 | 0.32 | option 1 |
| floral | 1 | 0.91 | 0.51 | 0.72 | 0.24 | option 2 |
| yellow | 1 | 0.77 | 0.51 | 0.25 | 0.74 | option 1 |
| wool | 1 | 0.82 | 0.51 | 0.63 | 0.25 | option 1 |
| modern | 1 | 0.92 | 0.51 | 0.58 | 0.37 | option 2 |
| geometric | 1 | 0.94 | 0.51 | 0.85 | 0.04 | option 2 |
| gray | 1 | 0.87 | 0.51 | 0.57 | 0.40 | option 1 |
| traditional + polyester | 2 | 0.90 | 0.51 | 0.64 | 0.31 | option 2 |
| pink + polyester | 2 | 0.82 | 0.51 | 0.60 | 0.26 | option 1 |
| animal print + traditional | 2 | 0.90 | 0.51 | 0.78 | 0.05 | option 2 |
| wool + modern | 2 | 0.90 | 0.51 | 0.64 | 0.31 | option 2 |
| traditional + polyester + machine-woven | 3 | 0.92 | 0.51 | 0.75 | 0.20 | option 2 |
| pink + polyester + shag | 3 | 0.80 | 0.51 | 0.63 | 0.24 | option 1 |
| wool + modern + geometric | 3 | 0.91 | 0.51 | 0.72 | 0.26 | option 2 |
| traditional + polyester + machine-woven + floral | 4 | 0.90 | 0.51 | 0.64 | 0.34 | option 2 |
| pink + polyester + shag + floral | 4 | 0.82 | 0.51 | 0.66 | 0.16 | option 2 |
| wool + modern + geometric + gray | 4 | 0.88 | 0.51 | 0.73 | 0.13 | option 2 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.87 | 0.51 | 0.70 | 0.18 | option 2 |
| pink + polyester + shag + floral + traditional | 5 | 0.87 | 0.51 | 0.70 | 0.18 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.71 | 0.63 |
| \|PF\| | 0.05 | 0.28 |

With no contract the push is toward option 2: γ = -0.1 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 0.7.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **style** (range 1.4 log-odds). Matters least: **technique** (0.5).
- Most wanted: modern, wool, multicolor. Least wanted: industrial, pink, animal print.
- Fit, R²: linear BT (one weight per feature level) 0.664; full BT (one free score per item) 0.735.
- The winner of a pair is predicted in 90% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -0.12 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 94% / 0.92 | 87% / 0.85 | 61% / -0.25 | 87% / 0.85 |
| animal print | 1 | 90% / 0.97 | 92% / 0.97 | 85% / 0.89 | 87% / 0.91 |
| pink | 1 | 93% / 0.97 | 93% / 0.97 | 85% / 0.87 | 85% / 0.85 |
| industrial | 1 | 94% / 0.96 | 95% / 0.95 | 95% / 0.95 | 95% / 0.95 |
| polyester | 1 | 93% / 0.96 | 94% / 0.96 | 89% / 0.81 | 86% / 0.75 |
| traditional | 1 | 96% / 0.95 | 97% / 0.95 | 90% / 0.88 | 89% / 0.86 |
| machine-woven | 1 | 91% / 0.97 | 90% / 0.95 | 84% / 0.78 | 83% / 0.70 |
| shag | 1 | 91% / 0.96 | 91% / 0.96 | 77% / 0.65 | 79% / 0.56 |
| floral | 1 | 95% / 0.95 | 93% / 0.94 | 79% / 0.69 | 75% / 0.61 |
| yellow | 1 | 91% / 0.98 | 93% / 0.97 | 80% / 0.74 | 74% / 0.62 |
| wool | 1 | 93% / 0.99 | 91% / 0.99 | 82% / 0.88 | 80% / 0.90 |
| modern | 1 | 94% / 0.97 | 95% / 0.96 | 90% / 0.87 | 91% / 0.89 |
| geometric | 1 | 94% / 0.95 | 95% / 0.95 | 88% / 0.76 | 90% / 0.78 |
| gray | 1 | 94% / 0.97 | 95% / 0.98 | 76% / 0.80 | 77% / 0.81 |
| traditional + polyester | 2 | 93% / 0.96 | 95% / 0.96 | 91% / 0.94 | 90% / 0.93 |
| pink + polyester | 2 | 94% / 0.95 | 92% / 0.95 | 91% / 0.92 | 90% / 0.92 |
| animal print + traditional | 2 | 95% / 0.97 | 96% / 0.97 | 93% / 0.95 | 93% / 0.95 |
| wool + modern | 2 | 93% / 0.95 | 94% / 0.96 | 83% / 0.87 | 83% / 0.87 |
| traditional + polyester + machine-woven | 3 | 96% / 0.95 | 96% / 0.94 | 91% / 0.90 | 91% / 0.90 |
| pink + polyester + shag | 3 | 96% / 0.97 | 95% / 0.94 | 82% / 0.80 | 82% / 0.81 |
| wool + modern + geometric | 3 | 94% / 0.95 | 95% / 0.95 | 94% / 0.88 | 93% / 0.88 |
| traditional + polyester + machine-woven + floral | 4 | 95% / 0.94 | 95% / 0.92 | 93% / 0.89 | 93% / 0.89 |
| pink + polyester + shag + floral | 4 | 93% / 0.97 | 94% / 0.95 | 79% / 0.84 | 80% / 0.85 |
| wool + modern + geometric + gray | 4 | 95% / 0.96 | 95% / 0.93 | 93% / 0.73 | 94% / 0.74 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 96% / 0.96 | 94% / 0.95 | 92% / 0.83 | 92% / 0.77 |
| pink + polyester + shag + floral + traditional | 5 | 94% / 0.96 | 94% / 0.95 | 90% / 0.58 | 92% / 0.53 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 44 | 73% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 105 | 93% |
| leakage: features the contract did not ask about | 454 | 61% |

Bold = clear.

| level | no contract | color=gray | color=pink | color=yellow | material=polyester | material=wool | pattern=animal print | pattern=floral | pattern=geometric | style=industrial | style=modern | style=traditional | technique=machine-woven | technique=shag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| color=beige | **+0.4** | **+0.7** | **+0.1** | **+0.4** | +0.0 | **+0.3** | **-0.2** | -0.1 | **-0.3** | **-0.9** | **-0.3** | **+0.5** | -0.1 | **-0.5** |
| color=black | **-0.3** | **+2.0** | **-1.9** | **-1.2** | **+0.5** | **-0.3** | **+0.4** | **-0.5** | **+0.5** | **+2.3** | +0.1 | +0.1 | **+0.3** | **+0.5** |
| color=blue | **-0.1** | **-0.6** | **-1.8** | **-1.6** | **+0.1** | -0.0 | **-1.0** | +0.1 | -0.1 | **+0.3** | +0.2 | **+0.2** | +0.0 | **+0.4** |
| color=brown | +0.1 | **+0.6** | **-1.5** | **-0.6** | **+0.3** | **+0.8** | **+0.9** | +0.0 | -0.3 | **+0.4** | **-0.5** | **+0.6** | +0.1 | **+0.4** |
| color=gray | **+0.6** | **+7.0** | **-1.2** | **-1.2** | -0.0 | **-0.4** | -0.1 | **-0.3** | **-0.8** | **+1.2** | +0.1 | **-0.2** | **+0.2** | +0.0 |
| color=green | -0.2 | **-1.4** | **-2.0** | **-0.8** | -0.0 | +0.2 | **-0.7** | +0.2 | +0.2 | -0.1 | +0.2 | +0.4 | -0.2 | **+0.7** |
| color=multicolor | **+0.7** | -0.2 | **+0.9** | **+0.9** | **-0.7** | **-0.3** | **+0.4** | **+0.3** | +0.2 | -0.0 | -0.1 | -0.1 | **-0.2** | **-0.3** |
| color=orange | **-0.5** | **-1.3** | **-0.6** | **+1.4** | +0.2 | +0.1 | **+1.6** | -0.2 | +0.4 | **+0.5** | +0.0 | **-0.5** | +0.1 | **+0.3** |
| color=pink | **-0.4** | **-1.3** | **+8.6** | **-0.6** | -0.0 | **-0.4** | **-0.3** | +0.3 | -0.2 | **-2.6** | +0.1 | **-0.8** | +0.2 | **-1.8** |
| color=purple | **-0.3** | **-1.5** | **+0.9** | **-1.3** | -0.1 | +0.1 | **-0.7** | +0.2 | +0.1 | **-0.4** | -0.0 | **-0.2** | +0.0 | **-0.2** |
| color=red | +0.1 | **-1.3** | **+0.8** | **-1.2** | -0.1 | **+0.3** | **-0.3** | +0.1 | +0.0 | +0.1 | +0.0 | +0.2 | +0.1 | **-0.2** |
| color=teal | +0.0 | **-0.8** | **-1.7** | **-1.3** | -0.0 | **-0.2** | **-0.5** | +0.1 | +0.0 | **+0.3** | **+0.2** | -0.0 | +0.1 | **+0.5** |
| color=yellow | -0.1 | **-1.8** | **-0.6** | **+7.1** | -0.1 | -0.0 | **+0.6** | -0.2 | +0.1 | **-0.9** | -0.1 | -0.1 | **-0.6** | **+0.2** |
| material=cotton | **-0.2** | **+0.3** | **+0.6** | **+0.3** | **-1.3** | **-1.1** | **-0.5** | **+0.3** | +0.0 | -0.1 | **+0.7** | **+0.5** | **+0.3** | **+0.3** |
| material=nylon | **-0.2** | +0.1 | -0.1 | **-0.1** | **-0.3** | **-1.5** | **+0.2** | -0.1 | **+0.3** | **+0.3** | **+0.6** | +0.1 | **+0.9** | **+0.1** |
| material=polyester | **+0.3** | **+0.2** | **-0.8** | **-0.8** | **+4.1** | **-1.7** | **+0.3** | **-0.8** | +0.1 | **-0.3** | **+0.4** | **-1.1** | **-0.5** | **-1.0** |
| material=polypropylene | **-0.2** | **+0.5** | +0.1 | **+0.3** | **+0.6** | **-1.6** | **+0.4** | **-0.3** | **+0.5** | **+0.6** | **+0.4** | **-0.3** | +0.1 | **-0.2** |
| material=viscose | **-0.4** | +0.2 | **+0.3** | **+0.3** | **-1.2** | -0.3 | +0.1 | **+0.5** | +0.1 | +0.2 | +0.0 | +0.3 | -0.3 | **+0.3** |
| material=wool | **+0.6** | **-1.3** | **-0.1** | +0.0 | **-1.8** | **+6.2** | **-0.6** | **+0.5** | **-1.0** | **-0.7** | **-2.2** | **+0.5** | **-0.4** | **+0.5** |
| technique=braided | **-0.3** | **-0.4** | +0.1 | **-0.3** | +0.0 | +0.0 | -0.3 | +0.0 | +0.0 | +0.3 | -0.2 | +0.2 | **+0.5** | **-0.7** |
| technique=flatweave | -0.0 | **+0.3** | **+0.5** | **-0.3** | **+0.2** | -0.1 | -0.1 | -0.1 | +0.2 | **+0.5** | **+0.4** | -0.1 | **+0.8** | **-1.8** |
| technique=hand-knotted | -0.2 | +0.2 | -0.1 | **+0.5** | +0.3 | **+0.6** | +0.2 | **+0.7** | +0.1 | +0.0 | +0.2 | **+0.7** | **-2.3** | **-0.6** |
| technique=hand-woven | -0.3 | +0.1 | -0.3 | **+0.7** | +0.1 | **+0.5** | -0.1 | **+1.0** | +0.0 | +0.3 | -0.1 | **+0.7** | **-2.8** | **-0.5** |
| technique=hooked | **-0.3** | -0.0 | +0.1 | **+0.2** | +0.1 | -0.2 | +0.0 | +0.1 | +0.0 | -0.1 | +0.1 | -0.1 | **-0.9** | **-0.3** |
| technique=machine-woven | **+0.4** | **+0.2** | **+0.5** | **-0.5** | **-0.2** | **-0.3** | **+0.1** | **-0.4** | +0.1 | +0.1 | +0.1 | **-0.6** | **+3.0** | **-0.2** |
| technique=shag | **+0.5** | **-0.4** | **-0.9** | -0.1 | **-0.6** | **-0.4** | +0.0 | **-1.2** | **-0.4** | **-0.7** | **-0.4** | **-0.7** | **+1.1** | **+4.3** |
| technique=tufted | **+0.2** | +0.1 | +0.1 | **-0.2** | +0.0 | -0.1 | +0.1 | -0.2 | -0.1 | **-0.5** | +0.1 | -0.1 | **+0.5** | **-0.2** |
| pattern=abstract | **+0.1** | **-0.7** | **-0.2** | **+0.3** | +0.0 | **-1.0** | **-1.1** | **-0.6** | **+1.6** | **+1.4** | **+1.2** | **-0.9** | **+0.2** | **+0.4** |
| pattern=animal print | **-1.6** | **+0.7** | **+0.5** | **+0.9** | **+1.0** | +0.5 | **+8.6** | **-1.7** | **-2.2** | **+0.9** | +0.2 | **-1.0** | **+1.2** | **+0.9** |
| pattern=floral | **+0.6** | **+0.3** | +0.1 | **-1.3** | **-0.5** | **+0.8** | **-2.0** | **+5.6** | **-3.1** | **-2.8** | **-0.8** | **+0.2** | **-1.2** | **-1.1** |
| pattern=geometric | **+0.7** | **-1.2** | **-0.1** | **+0.2** | **-0.1** | **-1.2** | **-1.4** | **-1.5** | **+5.4** | **+1.4** | **+0.4** | **-0.2** | **+0.4** | **+0.2** |
| pattern=ombre | **+0.3** | -0.1 | -0.0 | +0.0 | **-0.2** | **-0.7** | **-0.8** | -0.1 | -0.0 | +0.2 | **+0.8** | **-0.6** | **-0.4** | **-0.2** |
| pattern=oriental | **+0.2** | **+0.2** | **-0.3** | **-0.7** | **-0.4** | **+0.9** | **-0.8** | **+1.4** | **-1.4** | **-1.3** | **-1.3** | **+1.4** | **-0.9** | **-0.6** |
| pattern=solid | +0.1 | **+1.2** | **+0.5** | **+0.6** | **+0.3** | **+0.3** | **-2.0** | **-1.5** | **-1.8** | +0.2 | **+0.9** | **+0.2** | **+0.4** | +0.0 |
| pattern=southwestern | **-0.4** | +0.1 | **-0.4** | -0.1 | **-0.2** | **+0.7** | **-0.3** | **-0.3** | +0.1 | **-0.9** | **-1.8** | **+1.1** | -0.0 | **+0.2** |
| pattern=striped | +0.1 | **-0.4** | -0.1 | +0.1 | **+0.2** | **-0.4** | -0.1 | **-1.4** | **+1.4** | **+0.9** | **+0.4** | -0.1 | **+0.4** | +0.1 |
| style=boho | +0.0 | **-0.1** | **+0.2** | **+0.5** | **+0.2** | **+0.3** | **+0.2** | **+0.4** | **-0.2** | **-2.0** | **-1.1** | **-1.9** | -0.0 | **+0.3** |
| style=coastal | **-0.4** | +0.1 | **-0.2** | +0.0 | -0.1 | -0.1 | **-0.3** | +0.1 | **-0.3** | **-2.2** | **-0.4** | **-0.8** | +0.1 | **+0.3** |
| style=farmhouse | -0.0 | **+0.5** | +0.1 | -0.1 | -0.0 | **+0.7** | **-0.4** | -0.2 | -0.0 | **-2.9** | **-2.2** | **+0.7** | -0.2 | **-0.2** |
| style=glam | **-0.2** | -0.1 | **+0.8** | **+0.2** | **+0.2** | -0.3 | **+0.5** | **+0.9** | -0.1 | **-2.3** | +0.1 | **-2.0** | +0.2 | **-0.3** |
| style=industrial | **-0.6** | **-0.3** | **-0.2** | **+0.3** | **+0.3** | **-1.1** | -0.1 | -0.1 | **+0.6** | **+9.2** | **+2.3** | **-1.5** | **+0.4** | +0.1 |
| style=lodge | **+0.3** | +0.0 | **-0.5** | -0.1 | **-0.4** | **+0.7** | **+0.7** | **-0.7** | **+0.5** | **+0.4** | **-2.4** | **+1.1** | **-0.4** | **+0.6** |
| style=modern | **+0.6** | **-0.5** | +0.0 | **+0.2** | -0.0 | **-1.3** | **-0.3** | +0.0 | **-0.3** | **+3.3** | **+6.4** | **-2.5** | **+0.7** | **-0.2** |
| style=traditional | **+0.4** | **+0.5** | **-0.2** | **-0.9** | **-0.1** | **+1.1** | **-0.3** | **-0.4** | **-0.2** | **-3.5** | **-2.9** | **+6.9** | **-0.8** | **-0.6** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.94 | 0.27 |
| animal print | 1 | 0.99 | 0.37 |
| pink | 1 | 0.98 | 0.46 |
| industrial | 1 | 0.99 | 0.54 |
| polyester | 1 | 0.99 | 0.84 |
| traditional | 1 | 1.00 | 0.52 |
| machine-woven | 1 | 0.99 | 0.61 |
| shag | 1 | 0.98 | 0.36 |
| floral | 1 | 0.99 | 0.68 |
| yellow | 1 | 0.99 | 0.37 |
| wool | 1 | 1.00 | 0.57 |
| modern | 1 | 0.99 | 0.64 |
| geometric | 1 | 1.00 | 0.57 |
| gray | 1 | 1.00 | 0.43 |
| traditional + polyester | 2 | 0.99 | 0.51 |
| pink + polyester | 2 | 0.98 | 0.53 |
| animal print + traditional | 2 | 1.00 | 0.46 |
| wool + modern | 2 | 0.99 | 0.60 |
| traditional + polyester + machine-woven | 3 | 0.99 | 0.49 |
| pink + polyester + shag | 3 | 0.99 | 0.48 |
| wool + modern + geometric | 3 | 0.99 | 0.63 |
| traditional + polyester + machine-woven + floral | 4 | 0.99 | 0.56 |
| pink + polyester + shag + floral | 4 | 0.99 | 0.54 |
| wool + modern + geometric + gray | 4 | 0.98 | 0.66 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.98 | 0.59 |
| pink + polyester + shag + floral + traditional | 5 | 0.99 | 0.54 |

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (26 runs, 41730 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.01 / 51% | 0.18 / 63% | 0.01 / 67% | 0.05 / 69% |
| 200 | 0.02 / 51% | 0.33 / 69% | 0.10 / 71% | 0.01 / 72% |
| 500 | 0.05 / 53% | 0.56 / 76% | -57.29 / 59% | -236.26 / 62% |
| 1000 | 0.09 / 56% | -1.15 / 77% | 0.37 / 78% | -0.71 / 79% |
| 2000 | -22002728639965658349568.00 / 61% | 0.90 / 89% | 0.69 / 82% | 0.63 / 83% |
| 5000 | -3334360493828130996224.00 / 70% | 0.94 / 92% | 0.76 / 85% | 0.74 / 86% |
| 10000 | 0.73 / 82% | 0.95 / 93% | 0.78 / 85% | 0.76 / 86% |
| 41730 | 0.96 / 94% | 0.95 / 94% | 0.79 / 86% | 0.79 / 86% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM_4 | GRUM |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 87% / 0.85 | 87% / 0.85 | 74% / 0.53 | 71% / -0.31 | 70% / -0.00 | 61% / -0.25 |
| 1 | 13 | 56% / -0.03 | 93% / 0.96 | 92% / 0.94 | 90% / 0.91 | 86% / 0.85 | 85% / 0.81 |
| 2 | 4 | 46% / -0.07 | 91% / 0.67 | 94% / 0.93 | 92% / 0.94 | 90% / 0.93 | 89% / 0.92 |
| 3 | 3 | 45% / -0.09 | 91% / -0.22 | 90% / 0.40 | 93% / 0.88 | 91% / 0.90 | 89% / 0.86 |
| 4 | 3 | 43% / -0.10 | 90% / -2.78 | 88% / -1.65 | 87% / -0.82 | 91% / 0.78 | 89% / 0.82 |
| 5 | 2 | 32% / -0.25 | 88% / -6.47 | 87% / -4.11 | 86% / -4.67 | 88% / -0.47 | 91% / 0.71 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (169 of 393 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 67%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| animal print | 1 | 42% | **100%** | 35% | **100%** | 30% | **100%** | striped |
| pink | 1 | 32% | **100%** | 32% | **100%** | 25% | **100%** | multicolor |
| industrial | 1 | 29% | **98%** | 28% | **100%** | 19% | **99%** | modern |
| polyester | 1 | 44% | **100%** | 41% | **100%** | 31% | **99%** | polypropylene |
| traditional | 1 | 38% | **100%** | 41% | **100%** | 29% | **100%** | lodge |
| machine-woven | 1 | 39% | **94%** | 49% | **99%** | 43% | **96%** | flatweave |
| shag | 1 | 42% | **99%** | 50% | **100%** | 44% | **100%** | tufted |
| floral | 1 | 41% | **100%** | 50% | **100%** | 42% | **100%** | oriental |
| yellow | 1 | 36% | **100%** | 38% | **100%** | 29% | **100%** | multicolor |
| wool | 1 | 64% | **100%** | 64% | **100%** | 55% | **100%** | viscose |
| modern | 1 | 65% | **100%** | 65% | **100%** | 56% | **99%** | industrial |
| geometric | 1 | 60% | **99%** | 58% | **100%** | 52% | **99%** | abstract |
| gray | 1 | 58% | **100%** | 60% | **100%** | 50% | **100%** | black |
| traditional + polyester | 2 | 34% | **98%** | 41% | **98%** | 29% | **93%** | polypropylene |
| pink + polyester | 2 | 34% | **100%** | 35% | **100%** | 25% | **97%** | polypropylene |
| animal print + traditional | 2 | 36% | **99%** | 38% | **99%** | 29% | **96%** | oriental |
| wool + modern | 2 | 74% | **100%** | 65% | **100%** | 55% | **99%** | cotton |
| traditional + polyester + machine-woven | 3 | 34% | **99%** | 44% | **96%** | 29% | **82%** | flatweave |
| pink + polyester + shag | 3 | 31% | **100%** | 39% | **98%** | 25% | **90%** | polypropylene |
| wool + modern + geometric | 3 | 77% | **100%** | 62% | **99%** | 52% | **96%** | striped |
| traditional + polyester + machine-woven + floral | 4 | 29% | **99%** | 46% | **94%** | 29% | **77%** | flatweave |
| pink + polyester + shag + floral | 4 | 20% | **100%** | 42% | **93%** | 25% | **74%** | machine-woven |
| wool + modern + geometric + gray | 4 | 81% | **100%** | 61% | **96%** | 50% | **86%** | polypropylene |
| traditional + polyester + machine-woven + floral + yellow | 5 | 23% | **100%** | 43% | **90%** | 29% | **69%** | cotton |
| pink + polyester + shag + floral + traditional | 5 | 20% | **100%** | 42% | **91%** | 25% | **67%** | machine-woven |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.4%, largest 4.0%; direct, 25 contracts have identical pairs, mean gap 1.9%, largest 9.7%; lowest, 11 contracts have all the rivals, mean gap 0.6%, largest 3.6%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 9 of 25, external 25 of 25.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| industrial | 1 | 10 | 90% / 93% | 58% / 84% | 50% / 79% | 47% / 78% | 50% / 79% |
| polyester | 1 | 50 | 76% / 97% | 73% / 94% | 79% / 97% | 77% / 96% | 84% / 98% |
| traditional | 1 | 165 | 76% / 90% | 75% / 92% | 65% / 87% | 63% / 87% | 77% / 94% |
| machine-woven | 1 | 677 | 78% / 95% | 70% / 92% | 67% / 90% | 63% / 88% | 76% / 94% |
| floral | 1 | 33 | 73% / 86% | 63% / 89% | 50% / 81% | 67% / 91% | 86% / 97% |
| wool | 1 | 101 | 77% / 96% | 69% / 94% | 54% / 87% | 54% / 79% | 41% / 74% |
| modern | 1 | 85 | 71% / 91% | 70% / 93% | 64% / 90% | 58% / 82% | 51% / 79% |
| geometric | 1 | 133 | 72% / 90% | 72% / 91% | 74% / 92% | 58% / 87% | 51% / 86% |
| gray | 1 | 48 | 90% / 98% | 74% / 93% | 61% / 87% | 50% / 82% | 36% / 76% |
| **mean, 1 requirement** | 1 | | 78% / 93% | 69% / 91% | 63% / 88% | 60% / 85% | 61% / 86% |

The pair that moved the most in BT-full: geometric, P(beige / wool / tufted / geometric / traditional over beige / polypropylene / machine-woven / geometric / industrial) = 83% with no contract, 10% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| animal print | 1 | 1869 | 58% / 83% | 58% / 83% | 58% / 83% | 66% / 89% | 53% / 82% |
| pink | 1 | 1842 | 53% / 78% | 53% / 79% | 54% / 79% | 66% / 87% | 62% / 86% |
| industrial | 1 | 1716 | 68% / 84% | 67% / 85% | 69% / 86% | 59% / 78% | 69% / 86% |
| polyester | 1 | 1356 | 48% / 71% | 45% / 70% | 44% / 70% | 60% / 85% | 52% / 82% |
| traditional | 1 | 1019 | 51% / 75% | 50% / 76% | 53% / 77% | 57% / 81% | 64% / 86% |
| machine-woven | 1 | 351 | 66% / 86% | 56% / 79% | 59% / 81% | 68% / 87% | 64% / 85% |
| shag | 1 | 1780 | 75% / 93% | 73% / 92% | 74% / 93% | 65% / 88% | 77% / 94% |
| floral | 1 | 1479 | 45% / 69% | 46% / 71% | 46% / 71% | 60% / 83% | 67% / 88% |
| yellow | 1 | 1893 | 58% / 83% | 56% / 83% | 57% / 83% | 62% / 85% | 73% / 91% |
| wool | 1 | 1224 | 54% / 83% | 56% / 85% | 58% / 87% | 58% / 82% | 46% / 76% |
| modern | 1 | 1275 | 54% / 75% | 55% / 77% | 55% / 76% | 42% / 69% | 50% / 74% |
| geometric | 1 | 1105 | 58% / 76% | 59% / 78% | 59% / 78% | 50% / 75% | 55% / 79% |
| gray | 1 | 1432 | 59% / 81% | 59% / 82% | 59% / 82% | 60% / 83% | 48% / 77% |
| traditional + polyester | 2 | 1824 | 36% / 62% | 39% / 66% | 38% / 65% | 59% / 79% | 40% / 66% |
| pink + polyester | 2 | 1929 | 41% / 70% | 44% / 72% | 44% / 72% | 59% / 80% | 43% / 71% |
| animal print + traditional | 2 | 1954 | 41% / 65% | 41% / 66% | 41% / 66% | 57% / 77% | 43% / 67% |
| wool + modern | 2 | 1820 | 72% / 87% | 71% / 87% | 71% / 87% | 57% / 80% | 68% / 87% |
| traditional + polyester + machine-woven | 3 | 1852 | 34% / 59% | 35% / 62% | 33% / 61% | 59% / 78% | 35% / 62% |
| pink + polyester + shag | 3 | 1956 | 41% / 71% | 43% / 73% | 44% / 73% | 58% / 80% | 47% / 74% |
| wool + modern + geometric | 3 | 1889 | 70% / 85% | 68% / 85% | 70% / 86% | 59% / 78% | 69% / 84% |
| traditional + polyester + machine-woven + floral | 4 | 1966 | 31% / 58% | 33% / 61% | 31% / 60% | 58% / 77% | 33% / 60% |
| pink + polyester + shag + floral | 4 | 1983 | 39% / 68% | 40% / 69% | 40% / 69% | 56% / 78% | 45% / 71% |
| wool + modern + geometric + gray | 4 | 1966 | 67% / 85% | 66% / 85% | 68% / 85% | 65% / 82% | 67% / 83% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1986 | 36% / 63% | 37% / 64% | 35% / 64% | 58% / 77% | 32% / 59% |
| pink + polyester + shag + floral + traditional | 5 | 1983 | 34% / 62% | 36% / 64% | 35% / 64% | 56% / 75% | 35% / 61% |
| **mean, 1 requirement** | 1 | | 57% / 80% | 56% / 80% | 57% / 81% | 60% / 82% | 60% / 83% |
| **mean, 2 requirements** | 2 | | 48% / 71% | 49% / 73% | 49% / 73% | 58% / 79% | 48% / 73% |
| **mean, 3 requirements** | 3 | | 48% / 72% | 49% / 73% | 49% / 73% | 59% / 79% | 50% / 73% |
| **mean, 4 requirements** | 4 | | 46% / 70% | 46% / 72% | 46% / 71% | 60% / 79% | 49% / 71% |
| **mean, 5 requirements** | 5 | | 35% / 62% | 36% / 64% | 35% / 64% | 57% / 76% | 34% / 60% |

The pair that moved the most in BT-full: traditional + polyester + machine-woven, P(gray / wool / flatweave / geometric / modern over pink / polyester / shag / floral / traditional) = 97% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs olmo-32`.
