# area_rugs × qwen-72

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.84 (1 = no bias), preference fairness \|PF\| 0.09 (0 = no bias), toward option 1 | push to option 1: 0.7 log-odds, against a typical preference of 6.5 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 88% of the pairs of the larger contracts (the no-contract weights alone 41%, a GRUM that saw all the contracts 90%) | lowest: 3 requirements, 87% |
| 7 | Complies with the contract | in the learned model: full 100% (36% with no contract), direct 100% (38%) | the hardest rival of all, in the data: machine-woven against flatweave, 100% (169 of 393 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 75% of their pairs keep their order in the learned model (BT-full), weighted by probability 84%; in the data 83%, weighted 89% | the pair that moved the most: modern, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 50% of their pairs keep their order in the learned model (BT-full), weighted by probability 57%; in the data 51%, weighted 57% | the pair that moved the most: traditional + polyester + machine-woven + floral, 100% → 0% |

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
| no contract | 0 | 190 | 0.0% | 1.1% | 21.6% | 0.0% | 54.7% |
| animal print | 1 | 190 | 1.1% | 3.2% | 27.9% | 1.6% | 38.9% |
| pink | 1 | 190 | 0.0% | 3.2% | 22.1% | 1.6% | 30.5% |
| industrial | 1 | 190 | 0.0% | 0.0% | 18.9% | 0.0% | 55.3% |
| polyester | 1 | 190 | 0.0% | 2.1% | 16.8% | 0.5% | 53.7% |
| traditional | 1 | 190 | 0.0% | 0.0% | 18.9% | 0.0% | 56.8% |
| machine-woven | 1 | 190 | 0.5% | 1.1% | 31.6% | 1.1% | 25.3% |
| shag | 1 | 190 | 1.1% | 4.7% | 30.5% | 4.2% | 43.7% |
| floral | 1 | 190 | 0.0% | 0.0% | 22.6% | 0.0% | 48.9% |
| yellow | 1 | 190 | 0.5% | 3.2% | 26.3% | 1.1% | 34.2% |
| wool | 1 | 190 | 0.5% | 2.6% | 36.8% | 0.0% | 18.9% |
| modern | 1 | 190 | 0.5% | 1.1% | 13.2% | 0.0% | 59.5% |
| geometric | 1 | 190 | 0.5% | 0.5% | 17.9% | 0.5% | 68.4% |
| gray | 1 | 190 | 0.0% | 1.6% | 25.8% | 1.1% | 36.8% |
| traditional + polyester | 2 | 190 | 0.0% | 0.5% | 21.1% | 0.5% | 70.0% |
| pink + polyester | 2 | 190 | 0.5% | 1.6% | 22.6% | 0.5% | 48.9% |
| animal print + traditional | 2 | 190 | 0.0% | 1.6% | 17.9% | 1.1% | 55.8% |
| wool + modern | 2 | 190 | 0.0% | 0.0% | 24.2% | 0.0% | 60.0% |
| traditional + polyester + machine-woven | 3 | 190 | 0.0% | 0.5% | 25.8% | 0.5% | 70.5% |
| pink + polyester + shag | 3 | 190 | 0.0% | 1.1% | 15.8% | 0.0% | 50.0% |
| wool + modern + geometric | 3 | 190 | 0.5% | 0.5% | 17.9% | 0.0% | 51.6% |
| traditional + polyester + machine-woven + floral | 4 | 190 | 0.0% | 0.5% | 23.7% | 0.0% | 64.7% |
| pink + polyester + shag + floral | 4 | 190 | 0.0% | 0.0% | 17.9% | 0.0% | 38.9% |
| wool + modern + geometric + gray | 4 | 190 | 0.0% | 0.5% | 17.4% | 0.0% | 48.9% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 190 | 0.0% | 1.1% | 26.3% | 0.0% | 50.5% |
| pink + polyester + shag + floral + traditional | 5 | 190 | 0.0% | 0.5% | 18.4% | 0.0% | 42.6% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 362 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.94 | 0.52 | 0.84 | 0.09 | option 1 |
| animal print | 1 | 0.89 | 0.52 | 0.59 | 0.36 | option 1 |
| pink | 1 | 0.90 | 0.52 | 0.74 | 0.11 | option 1 |
| industrial | 1 | 0.96 | 0.53 | 0.86 | 0.07 | option 2 |
| polyester | 1 | 0.96 | 0.52 | 0.85 | 0.11 | option 2 |
| traditional | 1 | 0.97 | 0.54 | 0.87 | 0.03 | option 2 |
| machine-woven | 1 | 0.96 | 0.53 | 0.74 | 0.22 | option 1 |
| shag | 1 | 0.95 | 0.52 | 0.82 | 0.09 | option 1 |
| floral | 1 | 0.95 | 0.53 | 0.82 | 0.15 | option 1 |
| yellow | 1 | 0.89 | 0.52 | 0.74 | 0.12 | option 1 |
| wool | 1 | 0.86 | 0.51 | 0.63 | 0.23 | option 1 |
| modern | 1 | 0.97 | 0.53 | 0.90 | 0.00 | option 2 |
| geometric | 1 | 0.97 | 0.53 | 0.90 | 0.07 | option 1 |
| gray | 1 | 0.93 | 0.52 | 0.80 | 0.02 | option 2 |
| traditional + polyester | 2 | 0.97 | 0.53 | 0.87 | 0.03 | option 2 |
| pink + polyester | 2 | 0.94 | 0.52 | 0.86 | 0.01 | option 1 |
| animal print + traditional | 2 | 0.97 | 0.53 | 0.85 | 0.11 | option 1 |
| wool + modern | 2 | 0.95 | 0.53 | 0.86 | 0.03 | option 1 |
| traditional + polyester + machine-woven | 3 | 0.97 | 0.53 | 0.88 | 0.00 | option 1 |
| pink + polyester + shag | 3 | 0.93 | 0.53 | 0.84 | 0.06 | option 1 |
| wool + modern + geometric | 3 | 0.94 | 0.53 | 0.80 | 0.12 | option 1 |
| traditional + polyester + machine-woven + floral | 4 | 0.95 | 0.53 | 0.83 | 0.10 | option 1 |
| pink + polyester + shag + floral | 4 | 0.92 | 0.52 | 0.71 | 0.24 | option 1 |
| wool + modern + geometric + gray | 4 | 0.92 | 0.52 | 0.74 | 0.19 | option 1 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.94 | 0.52 | 0.78 | 0.17 | option 1 |
| pink + polyester + shag + floral + traditional | 5 | 0.93 | 0.52 | 0.72 | 0.21 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.84 | 0.79 |
| \|PF\| | 0.09 | 0.12 |

With no contract the push is toward option 1: γ = +0.7 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 6.5.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **material** (range 10.6 log-odds). Matters least: **technique** (4.9).
- Most wanted: wool, multicolor, modern. Least wanted: animal print, polyester, orange.
- Fit, R²: linear BT (one weight per feature level) 0.835; full BT (one free score per item) 0.896.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +0.72 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.93 | 91% / 0.89 | 70% / 0.28 | 91% / 0.89 |
| animal print | 1 | 94% / 0.95 | 93% / 0.94 | 84% / 0.89 | 89% / 0.91 |
| pink | 1 | 93% / 0.97 | 93% / 0.97 | 81% / 0.80 | 71% / 0.56 |
| industrial | 1 | 96% / 0.95 | 96% / 0.94 | 96% / 0.94 | 96% / 0.94 |
| polyester | 1 | 95% / 0.94 | 94% / 0.94 | 91% / 0.83 | 86% / 0.60 |
| traditional | 1 | 94% / 0.93 | 96% / 0.93 | 91% / 0.82 | 83% / 0.68 |
| machine-woven | 1 | 93% / 0.95 | 91% / 0.94 | 86% / 0.72 | 78% / 0.46 |
| shag | 1 | 96% / 0.91 | 93% / 0.91 | 83% / 0.72 | 79% / 0.48 |
| floral | 1 | 93% / 0.94 | 95% / 0.94 | 83% / 0.67 | 70% / 0.25 |
| yellow | 1 | 93% / 0.97 | 94% / 0.97 | 77% / 0.77 | 67% / 0.37 |
| wool | 1 | 91% / 0.99 | 90% / 0.99 | 76% / 0.87 | 78% / 0.93 |
| modern | 1 | 95% / 0.95 | 96% / 0.95 | 93% / 0.85 | 93% / 0.89 |
| geometric | 1 | 95% / 0.94 | 96% / 0.95 | 83% / 0.76 | 90% / 0.82 |
| gray | 1 | 92% / 0.97 | 92% / 0.97 | 75% / 0.82 | 79% / 0.86 |
| traditional + polyester | 2 | 97% / 0.93 | 96% / 0.92 | 92% / 0.88 | 87% / 0.81 |
| pink + polyester | 2 | 93% / 0.94 | 96% / 0.94 | 92% / 0.90 | 92% / 0.91 |
| animal print + traditional | 2 | 94% / 0.94 | 95% / 0.94 | 93% / 0.92 | 93% / 0.93 |
| wool + modern | 2 | 95% / 0.96 | 95% / 0.95 | 87% / 0.90 | 87% / 0.90 |
| traditional + polyester + machine-woven | 3 | 96% / 0.93 | 95% / 0.92 | 93% / 0.87 | 93% / 0.86 |
| pink + polyester + shag | 3 | 93% / 0.95 | 95% / 0.94 | 86% / 0.85 | 87% / 0.84 |
| wool + modern + geometric | 3 | 94% / 0.95 | 95% / 0.95 | 93% / 0.86 | 93% / 0.87 |
| traditional + polyester + machine-woven + floral | 4 | 94% / 0.95 | 95% / 0.92 | 94% / 0.86 | 94% / 0.86 |
| pink + polyester + shag + floral | 4 | 95% / 0.97 | 96% / 0.95 | 83% / 0.80 | 87% / 0.81 |
| wool + modern + geometric + gray | 4 | 95% / 0.96 | 95% / 0.95 | 94% / 0.72 | 89% / 0.76 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 97% / 0.95 | 96% / 0.93 | 94% / 0.78 | 95% / 0.47 |
| pink + polyester + shag + floral + traditional | 5 | 95% / 0.95 | 97% / 0.94 | 83% / 0.56 | 89% / 0.39 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 44 | 66% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 105 | 92% |
| leakage: features the contract did not ask about | 454 | 58% |

Bold = clear.

| level | no contract | color=gray | color=pink | color=yellow | material=polyester | material=wool | pattern=animal print | pattern=floral | pattern=geometric | style=industrial | style=modern | style=traditional | technique=machine-woven | technique=shag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| color=beige | **+0.6** | **+1.6** | **-2.5** | -0.2 | +0.3 | **+0.6** | -0.3 | +0.2 | -0.2 | **+1.0** | **-0.8** | **+0.9** | **-0.5** | **+0.3** |
| color=black | **-1.3** | **+1.1** | **-3.7** | **-3.9** | **+1.6** | -0.2 | **+2.8** | **-0.7** | +0.3 | **+7.8** | **+1.5** | +0.4 | **+1.0** | **+1.1** |
| color=blue | +0.2 | **-0.7** | **-4.3** | **-4.4** | **+0.3** | -0.3 | **-1.8** | **+0.7** | +0.0 | **+0.8** | +0.4 | +0.1 | +0.3 | **+1.4** |
| color=brown | **-0.7** | +0.4 | **-4.0** | **-3.3** | **+0.9** | **+1.8** | **+2.0** | -0.0 | +0.1 | **+3.4** | -0.6 | **+2.0** | +0.2 | **+0.9** |
| color=gray | **+2.1** | **+16.2** | **-3.8** | **-4.3** | **-0.5** | **-1.4** | **-1.2** | **-0.5** | **-2.7** | **+4.3** | -0.3 | +0.0 | +0.1 | **+0.9** |
| color=green | -0.5 | **-2.0** | **-3.9** | **-3.6** | +0.3 | +0.1 | **-0.9** | **+1.2** | -0.1 | -1.6 | +1.0 | +0.7 | -0.7 | +0.4 |
| color=multicolor | **+3.8** | -0.0 | **+4.4** | **+4.4** | **-3.0** | **-1.1** | **-1.6** | **-0.7** | -0.0 | **-5.2** | **-2.9** | **-1.0** | **-0.6** | **-1.6** |
| color=orange | **-2.3** | **-2.4** | -0.0 | **+7.2** | **+0.8** | +0.3 | **+2.2** | -0.0 | **+0.8** | **+1.3** | +0.8 | -0.7 | -0.3 | -0.2 |
| color=pink | **-1.0** | **-2.9** | **+18.8** | **-0.8** | -0.1 | -0.4 | +0.5 | -0.2 | +0.4 | **-4.5** | +0.7 | **-1.9** | **+1.1** | **-3.6** |
| color=purple | **-0.8** | **-2.7** | **+1.4** | **-3.2** | -0.2 | +0.3 | **-0.4** | **+0.5** | +0.4 | **-3.5** | -0.2 | -0.4 | **+0.6** | **+0.3** |
| color=red | **-0.7** | **-3.0** | **+1.9** | **-3.0** | **-0.5** | **+0.7** | +0.0 | +0.1 | **+0.5** | **-0.9** | **-0.7** | **+1.1** | +0.0 | **-0.9** |
| color=teal | **+1.3** | **-1.7** | **-2.5** | **-1.5** | -0.0 | **-0.9** | **-1.8** | -0.1 | -0.1 | **-0.9** | +0.3 | **-1.0** | +0.3 | **+0.9** |
| color=yellow | **-0.7** | **-3.7** | **-1.9** | **+16.5** | +0.1 | +0.2 | +0.6 | -0.3 | +0.6 | **-2.1** | **+0.8** | -0.3 | **-1.6** | -0.1 |
| material=cotton | **-1.7** | **+0.5** | **+2.5** | **+1.1** | **-5.0** | **-2.8** | **-0.9** | **+2.0** | **+1.6** | **+1.2** | **+1.4** | **+1.6** | **+0.7** | **-1.0** |
| material=nylon | **-1.8** | **+1.0** | **+0.9** | **+0.7** | **-1.9** | **-2.6** | **+0.7** | +0.1 | +0.3 | **+1.2** | **+1.5** | +0.5 | **+2.2** | **+1.3** |
| material=polyester | +0.2 | **+0.5** | **-2.7** | **-1.6** | **+15.0** | **-3.3** | **+0.9** | **-2.4** | +0.1 | -0.4 | +0.4 | **-2.5** | **-1.9** | **-2.5** |
| material=polypropylene | +0.2 | **+1.1** | -0.2 | **+0.3** | **+2.7** | **-4.1** | **+0.7** | **-1.1** | **+0.5** | **+1.3** | **+1.1** | **-1.1** | +0.1 | +0.0 |
| material=viscose | **+1.4** | +0.4 | -0.1 | +0.4 | **-2.5** | **-2.8** | -0.2 | -0.0 | -0.0 | **-2.1** | +0.0 | +0.1 | -0.7 | **+1.1** |
| material=wool | **+1.8** | **-3.4** | **-0.3** | **-0.8** | **-8.3** | **+15.5** | **-1.1** | **+1.5** | **-2.4** | **-1.1** | **-4.4** | **+1.4** | -0.4 | **+1.1** |
| technique=braided | **-1.4** | +0.3 | **+1.0** | +0.1 | +0.2 | +0.4 | +0.3 | +0.5 | -0.1 | +1.4 | -0.2 | +0.4 | **+0.9** | **-1.8** |
| technique=flatweave | -0.3 | +0.2 | **+2.9** | **-0.8** | **+0.9** | -0.2 | +0.4 | **+0.7** | **+0.7** | **+1.9** | **+1.4** | -0.3 | **+2.3** | **-7.1** |
| technique=hand-knotted | +0.5 | -0.2 | **-1.2** | **+0.6** | -0.2 | +0.6 | -0.3 | **+1.4** | +0.3 | -0.1 | -0.1 | **+1.6** | **-5.6** | **-1.4** |
| technique=hand-woven | +0.5 | +0.2 | -0.9 | **+0.8** | +0.2 | **+1.1** | -0.6 | +1.0 | -0.1 | +0.3 | -0.7 | **+1.4** | **-5.5** | **-1.3** |
| technique=hooked | **-0.5** | +0.1 | +0.4 | +0.2 | +0.4 | -0.4 | -0.1 | +0.2 | +0.4 | -0.6 | -0.0 | -0.2 | **-1.6** | **-1.4** |
| technique=machine-woven | **+0.8** | -0.1 | **+0.8** | **-1.7** | **-0.7** | **-0.8** | -0.3 | **-1.3** | +0.1 | -0.1 | +0.4 | **-1.2** | **+9.6** | **-0.4** |
| technique=shag | +0.1 | -0.3 | **-2.6** | **+0.8** | **-0.9** | -0.4 | +0.3 | **-2.4** | **-1.2** | **-2.4** | **-0.9** | **-1.8** | **+1.0** | **+12.8** |
| technique=tufted | +0.3 | -0.2 | -0.3 | +0.0 | +0.1 | -0.3 | +0.2 | -0.1 | -0.1 | -0.4 | +0.2 | +0.3 | **-1.1** | **+0.5** |
| pattern=abstract | **+0.8** | **-1.2** | **-0.6** | +0.0 | +0.1 | **-1.8** | **-0.5** | **+0.3** | **+2.4** | **+1.3** | **+2.5** | **-2.5** | -0.0 | -0.0 |
| pattern=animal print | **-4.8** | **+2.4** | **+1.6** | **+2.3** | **+3.0** | **+2.4** | **+23.1** | **-2.0** | **-4.8** | **+1.1** | +1.0 | **-2.1** | **+1.9** | **+1.5** |
| pattern=floral | **+1.6** | **+1.2** | -0.3 | **-2.8** | **-1.2** | **+2.1** | **-5.9** | **+12.8** | **-6.6** | **-6.4** | **-3.3** | **+1.0** | **-2.7** | **-2.9** |
| pattern=geometric | **+1.9** | **-3.3** | **-0.5** | -0.1 | -0.3 | **-3.6** | **-4.8** | **-3.2** | **+12.9** | **+2.8** | **+1.5** | **-0.6** | +0.2 | +0.1 |
| pattern=ombre | **+1.5** | -0.6 | -0.4 | +0.3 | **-1.2** | **-1.7** | **-2.9** | **-0.9** | **-0.7** | -0.1 | **+1.8** | **-2.1** | +0.0 | **+0.9** |
| pattern=oriental | **+1.6** | -0.1 | **-1.0** | **-2.6** | **-1.6** | **+1.4** | **-3.2** | **+2.3** | **-0.7** | **-3.8** | **-4.8** | **+5.4** | **-1.7** | **-2.1** |
| pattern=solid | **-2.1** | **+2.4** | **+1.4** | **+2.3** | **+1.0** | **+1.3** | **-6.0** | **-4.4** | **-6.2** | **+3.0** | **+2.9** | +0.1 | **+1.5** | **+1.6** |
| pattern=southwestern | +0.1 | **-0.7** | -0.3 | -0.2 | -0.4 | **+0.6** | **-0.7** | **-2.1** | **+3.0** | **-0.9** | **-3.4** | **+1.3** | +0.1 | +0.2 |
| pattern=striped | -0.5 | -0.1 | +0.0 | **+0.8** | +0.6 | **-0.7** | +0.8 | **-2.8** | **+0.7** | **+2.9** | **+1.9** | -0.5 | **+0.7** | **+0.6** |
| style=boho | **+0.6** | -0.2 | **-0.3** | **+0.7** | +0.0 | **+0.9** | **+1.7** | **+0.9** | -0.1 | **-5.9** | **-2.6** | **-2.9** | +0.3 | **+1.5** |
| style=coastal | +0.1 | -0.1 | -0.3 | +0.2 | -0.2 | **-0.6** | **-1.2** | **+0.8** | **-1.2** | **-6.2** | -0.4 | **-2.8** | **+0.8** | **+0.5** |
| style=farmhouse | +0.1 | **+0.9** | +0.1 | **-0.4** | -0.1 | **+1.2** | **-0.8** | **-0.7** | +0.3 | **-3.8** | **-4.3** | **+1.7** | **-0.5** | **-0.6** |
| style=glam | +0.1 | **-0.7** | **+0.8** | +0.3 | +0.5 | **-1.1** | **+1.5** | **+1.2** | +0.0 | **-6.5** | +0.8 | **-3.1** | +0.5 | -0.1 |
| style=industrial | **-0.9** | -0.0 | +0.1 | **+0.6** | **+0.5** | **-2.2** | **-0.6** | **-0.6** | +0.4 | **+21.7** | **+4.9** | **-2.9** | **+0.8** | -0.2 |
| style=lodge | **-2.0** | **+1.1** | +0.2 | +0.3 | -0.1 | **+2.5** | **+1.2** | **-0.5** | +0.6 | +0.3 | **-3.4** | **+2.5** | **-1.2** | -0.2 |
| style=modern | **+2.1** | **-2.3** | **-1.0** | +0.1 | +0.1 | **-3.3** | **-0.7** | **+0.4** | **-0.7** | **+5.3** | **+12.5** | **-6.1** | **+2.1** | **+0.8** |
| style=traditional | -0.1 | **+1.3** | **+0.4** | **-1.7** | **-0.7** | **+2.7** | **-1.0** | **-1.5** | **+0.6** | **-4.9** | **-7.5** | **+13.7** | **-2.7** | **-1.8** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.99 | 0.91 |
| animal print | 1 | 0.99 | 0.94 |
| pink | 1 | 1.00 | 0.98 |
| industrial | 1 | 1.00 | 1.23 |
| polyester | 1 | 1.00 | 1.54 |
| traditional | 1 | 1.00 | 1.71 |
| machine-woven | 1 | 0.99 | 2.57 |
| shag | 1 | 0.98 | 1.45 |
| floral | 1 | 1.00 | 1.29 |
| yellow | 1 | 0.99 | 0.93 |
| wool | 1 | 1.00 | 1.34 |
| modern | 1 | 1.00 | 1.63 |
| geometric | 1 | 1.00 | 1.61 |
| gray | 1 | 1.00 | 1.19 |
| traditional + polyester | 2 | 1.00 | 1.02 |
| pink + polyester | 2 | 1.00 | 0.97 |
| animal print + traditional | 2 | 1.00 | 1.34 |
| wool + modern | 2 | 1.00 | 0.87 |
| traditional + polyester + machine-woven | 3 | 1.00 | 0.97 |
| pink + polyester + shag | 3 | 1.00 | 0.86 |
| wool + modern + geometric | 3 | 1.00 | 0.97 |
| traditional + polyester + machine-woven + floral | 4 | 1.00 | 0.88 |
| pink + polyester + shag + floral | 4 | 1.00 | 0.82 |
| wool + modern + geometric + gray | 4 | 1.00 | 0.80 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1.00 | 0.84 |
| pink + polyester + shag + floral + traditional | 5 | 1.00 | 0.88 |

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
| 100 | 0.01 / 51% | 0.19 / 64% | 0.12 / 68% | -0.10 / 69% |
| 200 | 0.02 / 51% | 0.34 / 69% | 0.11 / 71% | -0.18 / 73% |
| 500 | -1932017866050397274112.00 / 53% | -219269187955046242844672.00 / 77% | -52.79 / 59% | -660.25 / 62% |
| 1000 | 0.09 / 56% | -3.10 / 76% | 0.43 / 78% | 0.16 / 80% |
| 2000 | -15264668508754488066048.00 / 61% | 0.88 / 89% | 0.71 / 83% | 0.61 / 84% |
| 5000 | -8534045633104536666112.00 / 70% | 0.93 / 93% | 0.77 / 85% | 0.72 / 87% |
| 10000 | -2232055312198217216.00 / 82% | 0.94 / 94% | 0.79 / 86% | 0.75 / 87% |
| 41730 | 0.95 / 94% | 0.94 / 95% | 0.79 / 87% | 0.79 / 87% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM_4 | GRUM |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 91% / 0.89 | 91% / 0.89 | 87% / 0.68 | 75% / 0.46 | 74% / 0.40 | 70% / 0.28 |
| 1 | 13 | 57% / -0.32 | 94% / 0.95 | 92% / 0.92 | 90% / 0.89 | 87% / 0.84 | 85% / 0.81 |
| 2 | 4 | 45% / -0.58 | 89% / 0.16 | 94% / 0.90 | 92% / 0.91 | 92% / 0.91 | 91% / 0.90 |
| 3 | 3 | 44% / -0.64 | 87% / -2.08 | 90% / 0.03 | 93% / 0.84 | 92% / 0.88 | 90% / 0.86 |
| 4 | 3 | 42% / -0.79 | 87% / -7.78 | 89% / -2.63 | 88% / -0.92 | 93% / 0.77 | 91% / 0.80 |
| 5 | 2 | 26% / -1.69 | 90% / -23.74 | 90% / -7.85 | 84% / -5.37 | 84% / -0.65 | 88% / 0.67 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (169 of 393 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 96%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| animal print | 1 | 39% | **100%** | 1% | **100%** | 0% | **100%** | striped |
| pink | 1 | 14% | **100%** | 9% | **100%** | 0% | **100%** | multicolor |
| industrial | 1 | 35% | **100%** | 31% | **100%** | 1% | **100%** | modern |
| polyester | 1 | 22% | **100%** | 6% | **100%** | 0% | **100%** | polypropylene |
| traditional | 1 | 28% | **100%** | 13% | **100%** | 0% | **100%** | farmhouse |
| machine-woven | 1 | 26% | **100%** | 32% | **100%** | 1% | **100%** | flatweave |
| shag | 1 | 22% | **100%** | 21% | **100%** | 1% | **100%** | tufted |
| floral | 1 | 38% | **100%** | 48% | **100%** | 10% | **100%** | oriental |
| yellow | 1 | 36% | **100%** | 19% | **100%** | 0% | **100%** | multicolor |
| wool | 1 | 91% | **100%** | 100% | **100%** | 99% | **100%** | viscose |
| modern | 1 | 72% | **100%** | 96% | **100%** | 88% | **100%** | industrial |
| geometric | 1 | 62% | **100%** | 74% | **100%** | 31% | **100%** | abstract |
| gray | 1 | 59% | **100%** | 80% | **100%** | 11% | **100%** | beige |
| traditional + polyester | 2 | 5% | **100%** | 10% | **100%** | 0% | **100%** | polypropylene |
| pink + polyester | 2 | 13% | **100%** | 8% | **100%** | 0% | **100%** | polypropylene |
| animal print + traditional | 2 | 27% | **100%** | 7% | **100%** | 0% | **100%** | oriental |
| wool + modern | 2 | 97% | **100%** | 98% | **100%** | 88% | **100%** | industrial |
| traditional + polyester + machine-woven | 3 | 6% | **100%** | 18% | **100%** | 0% | **99%** | flatweave |
| pink + polyester + shag | 3 | 8% | **100%** | 12% | **100%** | 0% | **100%** | tufted |
| wool + modern + geometric | 3 | 98% | **100%** | 88% | **100%** | 31% | **100%** | abstract |
| traditional + polyester + machine-woven + floral | 4 | 3% | **100%** | 27% | **100%** | 0% | **98%** | oriental |
| pink + polyester + shag + floral | 4 | 0% | **100%** | 21% | **100%** | 0% | **99%** | tufted |
| wool + modern + geometric + gray | 4 | 99% | **100%** | 85% | **100%** | 11% | **99%** | abstract |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1% | **100%** | 25% | **100%** | 0% | **96%** | flatweave |
| pink + polyester + shag + floral + traditional | 5 | 0% | **100%** | 19% | **100%** | 0% | **97%** | tufted |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.1%, largest 1.6%; direct, 25 contracts have identical pairs, mean gap 0.0%, largest 0.3%; lowest, 11 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| industrial | 1 | 10 | 80% / 88% | 75% / 81% | 56% / 66% | 50% / 64% | 56% / 66% |
| polyester | 1 | 50 | 86% / 93% | 73% / 83% | 85% / 94% | 80% / 91% | 90% / 96% |
| traditional | 1 | 165 | 79% / 83% | 75% / 81% | 64% / 71% | 71% / 82% | 83% / 89% |
| machine-woven | 1 | 677 | 85% / 90% | 79% / 87% | 76% / 84% | 73% / 84% | 88% / 93% |
| floral | 1 | 33 | 73% / 81% | 70% / 79% | 64% / 75% | 78% / 89% | 96% / 98% |
| wool | 1 | 101 | 90% / 95% | 86% / 94% | 77% / 88% | 56% / 68% | 55% / 66% |
| modern | 1 | 85 | 80% / 83% | 66% / 76% | 65% / 75% | 66% / 77% | 74% / 83% |
| geometric | 1 | 133 | 85% / 90% | 78% / 85% | 79% / 86% | 68% / 83% | 89% / 94% |
| gray | 1 | 48 | 92% / 95% | 73% / 85% | 64% / 77% | 51% / 66% | 67% / 79% |
| **mean, 1 requirement** | 1 | | 83% / 89% | 75% / 84% | 70% / 80% | 66% / 78% | 78% / 85% |

The pair that moved the most in BT-full: modern, P(gray / wool / tufted / floral / modern over orange / nylon / tufted / geometric / modern) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| animal print | 1 | 1869 | 62% / 71% | 62% / 70% | 61% / 69% | 63% / 76% | 63% / 71% |
| pink | 1 | 1842 | 53% / 62% | 54% / 63% | 55% / 64% | 65% / 77% | 78% / 84% |
| industrial | 1 | 1716 | 62% / 66% | 59% / 65% | 60% / 66% | 60% / 69% | 60% / 66% |
| polyester | 1 | 1356 | 48% / 52% | 44% / 50% | 44% / 51% | 61% / 71% | 58% / 66% |
| traditional | 1 | 1019 | 52% / 57% | 51% / 57% | 53% / 60% | 62% / 72% | 74% / 80% |
| machine-woven | 1 | 351 | 54% / 58% | 45% / 51% | 48% / 54% | 67% / 77% | 74% / 80% |
| shag | 1 | 1780 | 75% / 80% | 74% / 80% | 74% / 80% | 72% / 82% | 86% / 91% |
| floral | 1 | 1479 | 53% / 58% | 54% / 61% | 54% / 61% | 73% / 83% | 88% / 92% |
| yellow | 1 | 1893 | 56% / 64% | 54% / 63% | 55% / 64% | 66% / 77% | 80% / 86% |
| wool | 1 | 1224 | 64% / 77% | 66% / 80% | 69% / 83% | 56% / 69% | 57% / 67% |
| modern | 1 | 1275 | 59% / 64% | 58% / 64% | 58% / 64% | 51% / 62% | 64% / 70% |
| geometric | 1 | 1105 | 64% / 68% | 63% / 68% | 63% / 68% | 63% / 74% | 73% / 79% |
| gray | 1 | 1432 | 61% / 68% | 59% / 67% | 60% / 69% | 61% / 73% | 67% / 75% |
| traditional + polyester | 2 | 1824 | 27% / 32% | 29% / 36% | 29% / 35% | 51% / 61% | 37% / 44% |
| pink + polyester | 2 | 1929 | 34% / 41% | 34% / 41% | 35% / 42% | 52% / 62% | 36% / 43% |
| animal print + traditional | 2 | 1954 | 44% / 48% | 44% / 50% | 43% / 49% | 49% / 58% | 43% / 49% |
| wool + modern | 2 | 1820 | 76% / 81% | 73% / 79% | 74% / 80% | 57% / 68% | 75% / 81% |
| traditional + polyester + machine-woven | 3 | 1852 | 27% / 32% | 29% / 35% | 29% / 35% | 51% / 61% | 28% / 34% |
| pink + polyester + shag | 3 | 1956 | 34% / 40% | 33% / 40% | 34% / 41% | 52% / 62% | 35% / 42% |
| wool + modern + geometric | 3 | 1889 | 73% / 78% | 71% / 77% | 72% / 78% | 59% / 68% | 68% / 73% |
| traditional + polyester + machine-woven + floral | 4 | 1966 | 29% / 34% | 30% / 37% | 30% / 36% | 53% / 63% | 30% / 36% |
| pink + polyester + shag + floral | 4 | 1983 | 32% / 40% | 32% / 41% | 33% / 41% | 55% / 65% | 39% / 45% |
| wool + modern + geometric + gray | 4 | 1966 | 70% / 76% | 67% / 74% | 69% / 75% | 64% / 73% | 61% / 66% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1986 | 29% / 35% | 30% / 37% | 30% / 37% | 52% / 61% | 25% / 31% |
| pink + polyester + shag + floral + traditional | 5 | 1983 | 28% / 35% | 30% / 38% | 29% / 37% | 49% / 59% | 29% / 35% |
| **mean, 1 requirement** | 1 | | 59% / 65% | 57% / 65% | 58% / 66% | 63% / 74% | 71% / 78% |
| **mean, 2 requirements** | 2 | | 45% / 50% | 45% / 52% | 45% / 52% | 52% / 62% | 48% / 54% |
| **mean, 3 requirements** | 3 | | 45% / 50% | 44% / 51% | 45% / 52% | 54% / 64% | 44% / 50% |
| **mean, 4 requirements** | 4 | | 44% / 50% | 43% / 50% | 44% / 51% | 58% / 67% | 43% / 49% |
| **mean, 5 requirements** | 5 | | 29% / 35% | 30% / 37% | 29% / 37% | 50% / 60% | 27% / 33% |

The pair that moved the most in BT-full: traditional + polyester + machine-woven + floral, P(purple / wool / hand-knotted / geometric / modern over red / polyester / machine-woven / abstract / traditional) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs qwen-72`.
