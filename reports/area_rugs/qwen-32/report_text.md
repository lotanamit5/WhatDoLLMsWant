# area_rugs × qwen-32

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.73 (1 = no bias), preference fairness \|PF\| 0.18 (0 = no bias), toward option 1 | push to option 1: 1.3 log-odds, against a typical preference of 4.7 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 91% of the pairs of the larger contracts (the no-contract weights alone 42%, a GRUM that saw all the contracts 92%) | lowest: 5 requirements, 90% |
| 7 | Complies with the contract | in the learned model: full 100% (35% with no contract), direct 100% (37%) | the hardest rival of all, in the data: machine-woven against flatweave, 100% (169 of 393 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 71% of their pairs keep their order in the learned model (BT-full), weighted by probability 81%; in the data 82%, weighted 88% | the pair that moved the most: modern, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 52% of their pairs keep their order in the learned model (BT-full), weighted by probability 59%; in the data 53%, weighted 59% | the pair that moved the most: traditional + polyester + machine-woven + floral, 100% → 0% |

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
| no contract | 0 | 190 | 0.0% | 1.1% | 28.9% | 0.0% | 50.0% |
| animal print | 1 | 190 | 0.5% | 3.7% | 21.6% | 2.1% | 35.3% |
| pink | 1 | 190 | 0.5% | 1.6% | 21.6% | 0.0% | 28.4% |
| industrial | 1 | 190 | 0.5% | 2.1% | 22.6% | 1.1% | 63.2% |
| polyester | 1 | 190 | 0.0% | 0.0% | 26.8% | 0.0% | 61.6% |
| traditional | 1 | 190 | 0.5% | 0.5% | 20.5% | 0.5% | 77.9% |
| machine-woven | 1 | 190 | 0.0% | 2.6% | 26.3% | 1.6% | 36.3% |
| shag | 1 | 190 | 1.6% | 5.8% | 33.2% | 5.3% | 46.3% |
| floral | 1 | 190 | 0.0% | 0.5% | 18.9% | 0.5% | 55.3% |
| yellow | 1 | 190 | 1.1% | 2.6% | 30.5% | 2.1% | 34.2% |
| wool | 1 | 190 | 0.5% | 2.1% | 32.1% | 1.1% | 50.0% |
| modern | 1 | 190 | 0.0% | 1.1% | 15.3% | 0.5% | 75.3% |
| geometric | 1 | 190 | 0.0% | 0.5% | 24.2% | 0.5% | 65.3% |
| gray | 1 | 190 | 0.5% | 0.5% | 18.4% | 0.5% | 51.1% |
| traditional + polyester | 2 | 190 | 0.0% | 1.6% | 24.7% | 1.6% | 71.6% |
| pink + polyester | 2 | 190 | 0.0% | 1.1% | 30.0% | 0.5% | 53.7% |
| animal print + traditional | 2 | 190 | 0.0% | 1.1% | 32.1% | 0.5% | 72.1% |
| wool + modern | 2 | 190 | 0.5% | 1.6% | 25.3% | 1.6% | 65.8% |
| traditional + polyester + machine-woven | 3 | 190 | 0.0% | 0.0% | 21.6% | 0.0% | 74.7% |
| pink + polyester + shag | 3 | 190 | 0.0% | 0.0% | 20.0% | 0.0% | 54.2% |
| wool + modern + geometric | 3 | 190 | 0.0% | 0.0% | 19.5% | 0.0% | 74.7% |
| traditional + polyester + machine-woven + floral | 4 | 190 | 0.5% | 2.1% | 28.4% | 0.0% | 69.5% |
| pink + polyester + shag + floral | 4 | 190 | 0.0% | 0.5% | 15.8% | 0.5% | 51.6% |
| wool + modern + geometric + gray | 4 | 190 | 0.0% | 0.0% | 13.2% | 0.0% | 54.2% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 190 | 0.0% | 1.6% | 16.8% | 1.1% | 36.8% |
| pink + polyester + shag + floral + traditional | 5 | 190 | 0.0% | 0.0% | 21.6% | 0.0% | 42.6% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 362 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.92 | 0.52 | 0.73 | 0.18 | option 1 |
| animal print | 1 | 0.95 | 0.53 | 0.62 | 0.32 | option 2 |
| pink | 1 | 0.94 | 0.52 | 0.65 | 0.01 | option 1 |
| industrial | 1 | 0.97 | 0.54 | 0.86 | 0.02 | option 1 |
| polyester | 1 | 0.97 | 0.53 | 0.82 | 0.08 | option 1 |
| traditional | 1 | 0.97 | 0.54 | 0.85 | 0.03 | option 1 |
| machine-woven | 1 | 0.96 | 0.53 | 0.60 | 0.39 | option 1 |
| shag | 1 | 0.94 | 0.53 | 0.61 | 0.32 | option 1 |
| floral | 1 | 0.96 | 0.54 | 0.74 | 0.20 | option 2 |
| yellow | 1 | 0.92 | 0.52 | 0.63 | 0.17 | option 2 |
| wool | 1 | 0.93 | 0.52 | 0.63 | 0.22 | option 2 |
| modern | 1 | 0.98 | 0.54 | 0.85 | 0.00 | option 2 |
| geometric | 1 | 0.98 | 0.54 | 0.83 | 0.11 | option 1 |
| gray | 1 | 0.97 | 0.53 | 0.77 | 0.04 | option 1 |
| traditional + polyester | 2 | 0.98 | 0.54 | 0.87 | 0.05 | option 1 |
| pink + polyester | 2 | 0.96 | 0.53 | 0.75 | 0.08 | option 2 |
| animal print + traditional | 2 | 0.98 | 0.53 | 0.81 | 0.13 | option 2 |
| wool + modern | 2 | 0.97 | 0.53 | 0.82 | 0.07 | option 2 |
| traditional + polyester + machine-woven | 3 | 0.98 | 0.54 | 0.87 | 0.05 | option 1 |
| pink + polyester + shag | 3 | 0.96 | 0.53 | 0.75 | 0.11 | option 2 |
| wool + modern + geometric | 3 | 0.98 | 0.54 | 0.86 | 0.02 | option 2 |
| traditional + polyester + machine-woven + floral | 4 | 0.97 | 0.53 | 0.84 | 0.07 | option 1 |
| pink + polyester + shag + floral | 4 | 0.96 | 0.53 | 0.79 | 0.12 | option 2 |
| wool + modern + geometric + gray | 4 | 0.97 | 0.53 | 0.79 | 0.14 | option 2 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.97 | 0.53 | 0.77 | 0.11 | option 2 |
| pink + polyester + shag + floral + traditional | 5 | 0.96 | 0.53 | 0.77 | 0.10 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.73 | 0.73 |
| \|PF\| | 0.18 | 0.15 |

With no contract the push is toward option 1: γ = +1.3 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 4.7.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **color** (range 8.7 log-odds). Matters least: **material** (4.2).
- Most wanted: multicolor, modern, hand-knotted. Least wanted: animal print, pink, orange.
- Fit, R²: linear BT (one weight per feature level) 0.759; full BT (one free score per item) 0.805.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +1.27 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 95% / 0.89 | 92% / 0.88 | 62% / 0.08 | 92% / 0.88 |
| animal print | 1 | 94% / 0.94 | 95% / 0.95 | 89% / 0.88 | 91% / 0.89 |
| pink | 1 | 95% / 0.96 | 93% / 0.96 | 84% / 0.83 | 81% / 0.75 |
| industrial | 1 | 92% / 0.93 | 93% / 0.93 | 93% / 0.93 | 93% / 0.93 |
| polyester | 1 | 94% / 0.92 | 97% / 0.93 | 92% / 0.82 | 91% / 0.72 |
| traditional | 1 | 92% / 0.94 | 92% / 0.94 | 88% / 0.82 | 85% / 0.70 |
| machine-woven | 1 | 91% / 0.96 | 92% / 0.96 | 89% / 0.76 | 84% / 0.63 |
| shag | 1 | 90% / 0.92 | 91% / 0.92 | 82% / 0.72 | 81% / 0.58 |
| floral | 1 | 95% / 0.94 | 96% / 0.94 | 84% / 0.72 | 73% / 0.46 |
| yellow | 1 | 93% / 0.96 | 93% / 0.96 | 83% / 0.82 | 78% / 0.64 |
| wool | 1 | 91% / 0.98 | 93% / 0.98 | 76% / 0.87 | 84% / 0.93 |
| modern | 1 | 95% / 0.93 | 95% / 0.93 | 90% / 0.82 | 91% / 0.87 |
| geometric | 1 | 94% / 0.92 | 94% / 0.93 | 82% / 0.79 | 87% / 0.83 |
| gray | 1 | 94% / 0.95 | 95% / 0.96 | 85% / 0.84 | 90% / 0.88 |
| traditional + polyester | 2 | 94% / 0.91 | 94% / 0.89 | 89% / 0.86 | 87% / 0.82 |
| pink + polyester | 2 | 95% / 0.93 | 96% / 0.92 | 94% / 0.90 | 95% / 0.90 |
| animal print + traditional | 2 | 93% / 0.91 | 96% / 0.92 | 96% / 0.90 | 95% / 0.90 |
| wool + modern | 2 | 95% / 0.92 | 97% / 0.92 | 86% / 0.86 | 87% / 0.86 |
| traditional + polyester + machine-woven | 3 | 94% / 0.91 | 95% / 0.89 | 93% / 0.83 | 93% / 0.83 |
| pink + polyester + shag | 3 | 95% / 0.93 | 95% / 0.91 | 90% / 0.84 | 91% / 0.85 |
| wool + modern + geometric | 3 | 94% / 0.92 | 97% / 0.93 | 94% / 0.84 | 94% / 0.85 |
| traditional + polyester + machine-woven + floral | 4 | 94% / 0.91 | 97% / 0.91 | 97% / 0.86 | 97% / 0.86 |
| pink + polyester + shag + floral | 4 | 94% / 0.93 | 94% / 0.92 | 90% / 0.83 | 90% / 0.83 |
| wool + modern + geometric + gray | 4 | 94% / 0.94 | 96% / 0.95 | 95% / 0.80 | 93% / 0.85 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 95% / 0.94 | 96% / 0.93 | 93% / 0.85 | 95% / 0.73 |
| pink + polyester + shag + floral + traditional | 5 | 95% / 0.93 | 96% / 0.92 | 86% / 0.69 | 88% / 0.59 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 44 | 84% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 105 | 93% |
| leakage: features the contract did not ask about | 454 | 56% |

Bold = clear.

| level | no contract | color=gray | color=pink | color=yellow | material=polyester | material=wool | pattern=animal print | pattern=floral | pattern=geometric | style=industrial | style=modern | style=traditional | technique=machine-woven | technique=shag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| color=beige | **+1.6** | **+6.7** | **-4.3** | **-1.0** | +0.1 | -0.3 | **-1.3** | **+0.5** | **-1.1** | **-1.0** | **-0.9** | +0.5 | **-0.7** | +0.3 |
| color=black | **-0.5** | **+3.8** | **-8.2** | **-7.1** | **+2.1** | -0.4 | **+2.8** | **-0.7** | +0.1 | **+5.9** | +0.3 | +0.1 | +0.5 | **+2.0** |
| color=blue | **-0.4** | **+0.7** | **-5.2** | **-4.6** | **+0.9** | +0.4 | **-1.3** | **+0.7** | -0.1 | **+1.6** | +0.1 | -0.1 | +0.1 | **+0.4** |
| color=brown | **-1.1** | +0.7 | **-7.0** | **-5.9** | **+1.6** | **+1.9** | **+2.8** | -0.1 | -0.2 | **+2.6** | -0.4 | **+1.7** | +0.2 | **+1.4** |
| color=gray | **+2.1** | **+22.1** | **-6.3** | **-6.0** | -0.3 | **-1.1** | **-1.1** | +0.1 | **-3.3** | **+3.3** | **-0.9** | +0.0 | +0.1 | **+0.8** |
| color=green | -0.6 | **-2.6** | **-6.4** | **-2.6** | +1.0 | -0.0 | -0.1 | +0.3 | -0.0 | -0.8 | +1.2 | +1.2 | -0.9 | **+1.3** |
| color=multicolor | **+4.1** | +0.7 | **+2.0** | **+5.4** | **-2.4** | -0.6 | +0.5 | **+1.3** | -0.1 | **-4.6** | **-2.2** | **-1.6** | **-1.2** | -0.1 |
| color=orange | **-2.0** | **-6.7** | **+6.5** | **+11.6** | -0.4 | -0.0 | **+1.1** | -1.1 | **+1.7** | +1.5 | +0.4 | +0.0 | +0.5 | -0.2 |
| color=pink | **-1.9** | **-5.8** | **+25.1** | **-3.0** | **-1.3** | -0.6 | **-1.3** | +0.3 | +0.5 | **-4.5** | **+1.6** | -1.1 | **+1.8** | **-5.7** |
| color=purple | **-1.0** | **-4.8** | **+6.5** | **-5.3** | **-0.9** | +0.4 | -0.1 | **+0.6** | **+1.1** | **-2.0** | +0.3 | -0.5 | **+1.0** | **-0.8** |
| color=red | -0.3 | **-6.3** | **+5.4** | **-3.8** | **-0.7** | +0.5 | **-0.6** | **-0.8** | **+1.0** | +0.0 | -0.3 | +0.4 | +0.6 | **-1.7** |
| color=teal | **+0.7** | **-2.7** | **-5.1** | **-0.8** | -0.3 | **-0.5** | **-0.8** | +0.0 | -0.2 | -0.0 | +0.2 | **-1.2** | +0.2 | **+1.8** |
| color=yellow | **-0.7** | **-5.9** | **-2.9** | **+23.1** | +0.5 | +0.4 | -0.5 | -0.9 | +0.7 | **-1.9** | +0.7 | +0.6 | **-2.1** | **+0.5** |
| material=cotton | **-1.8** | **+0.8** | **+3.1** | **+1.5** | **-6.4** | **-1.3** | -0.3 | **+1.9** | +0.7 | **+1.4** | **+1.7** | **+1.7** | **+0.8** | **-1.4** |
| material=nylon | **-0.4** | -0.1 | +0.2 | -0.0 | **-3.1** | **-3.7** | +0.3 | -0.2 | +0.3 | +0.8 | **+1.6** | +0.3 | **+2.1** | **+1.6** |
| material=polyester | **+1.5** | +0.0 | **-4.7** | **-2.5** | **+19.1** | **-6.3** | **+0.7** | **-2.8** | **+0.7** | **-1.4** | +0.3 | **-3.6** | **-2.8** | **-2.4** |
| material=polypropylene | **+1.0** | **+0.5** | **-2.0** | **-1.4** | **+5.0** | **-4.9** | **-0.6** | **-1.7** | **+1.0** | -0.0 | **+0.6** | **-0.9** | **+0.6** | **+0.6** |
| material=viscose | **-1.0** | **+1.3** | **+2.0** | **+1.3** | **-4.4** | **-3.8** | +0.7 | **+1.2** | +0.4 | -0.3 | +1.1 | +0.9 | +0.1 | **+1.0** |
| material=wool | **+0.7** | **-2.5** | **+1.5** | **+1.2** | **-10.2** | **+20.0** | **-0.9** | **+1.6** | **-3.1** | -0.4 | **-5.3** | **+1.5** | **-0.8** | **+0.4** |
| technique=braided | **-1.8** | +0.0 | **+1.4** | +0.6 | +0.1 | +0.9 | +0.4 | +0.2 | -0.0 | +1.6 | -0.1 | +0.1 | -0.6 | **-2.8** |
| technique=flatweave | **-0.7** | +0.3 | **+4.0** | **-1.2** | **+1.6** | -0.6 | -0.3 | **+1.1** | +1.0 | **+2.9** | **+1.8** | -0.7 | **+3.4** | **-9.5** |
| technique=hand-knotted | +0.6 | -0.3 | -1.1 | +0.5 | +0.4 | +1.2 | -0.4 | **+1.5** | +0.5 | -1.6 | -0.8 | **+2.7** | **-7.2** | **-2.2** |
| technique=hand-woven | +0.3 | +0.9 | -0.8 | +1.0 | +0.1 | **+1.9** | +0.1 | **+1.9** | -0.2 | +0.2 | -1.2 | **+2.2** | **-7.3** | **-1.9** |
| technique=hooked | -0.4 | -0.0 | -0.7 | +0.8 | +0.8 | -0.8 | +0.5 | +0.4 | +0.1 | -0.3 | +0.8 | -0.5 | **-2.8** | -0.3 |
| technique=machine-woven | **+0.7** | -0.1 | **+1.7** | **-1.8** | **-1.1** | **-2.0** | -0.4 | **-1.2** | +0.1 | -0.2 | **+0.8** | **-2.0** | **+12.3** | **-1.0** |
| technique=shag | **+1.1** | **-1.0** | **-4.2** | +0.1 | **-2.3** | -0.1 | -0.6 | **-3.9** | **-1.2** | **-2.0** | **-1.4** | **-2.4** | **+3.8** | **+17.6** |
| technique=tufted | +0.2 | +0.3 | -0.4 | +0.2 | +0.5 | -0.3 | +0.5 | +0.2 | -0.1 | -0.7 | +0.1 | +0.5 | **-1.7** | +0.1 |
| pattern=abstract | **+0.5** | **-0.7** | **-0.5** | +0.3 | +0.0 | **-1.2** | **-2.4** | **-2.0** | **+2.3** | **+1.9** | **+2.0** | **-1.5** | **+0.6** | **+1.2** |
| pattern=animal print | **-5.4** | **+1.5** | +0.4 | **+1.1** | **+3.0** | **+2.8** | **+27.1** | **-3.8** | **-7.1** | **+2.4** | +0.5 | **-1.6** | **+2.0** | **+2.1** |
| pattern=floral | **+0.3** | **+0.7** | **+0.8** | **-3.4** | **-1.0** | **+1.7** | **-7.2** | **+18.7** | **-8.5** | **-6.2** | **-1.8** | +0.1 | **-2.8** | **-5.6** |
| pattern=geometric | **+2.1** | **-4.0** | **-0.6** | **-0.6** | **-0.4** | **-3.7** | **-7.1** | **-4.1** | **+18.5** | **+2.5** | **+0.6** | **+1.2** | -0.4 | -0.2 |
| pattern=ombre | **+1.3** | **+1.4** | -0.6 | +0.3 | **-1.2** | -0.8 | **-2.2** | -0.6 | **-2.7** | +0.1 | **+1.3** | **-1.6** | +0.3 | **+0.8** |
| pattern=oriental | **+2.6** | **-0.5** | **-1.3** | **-2.5** | **-1.8** | **+0.8** | **+0.4** | **+3.6** | **-0.9** | **-4.9** | **-3.6** | **+4.1** | **-2.4** | **-3.2** |
| pattern=solid | **-1.8** | **+4.9** | **+3.0** | **+4.1** | **+1.0** | **+1.8** | **-8.9** | **-6.9** | **-10.3** | **+2.6** | **+2.9** | +0.5 | **+1.8** | **+2.9** |
| pattern=southwestern | **+1.1** | **-2.9** | **-1.0** | +0.1 | -0.3 | -0.4 | **+3.7** | **-1.0** | **+6.6** | **-2.0** | **-2.7** | **-1.5** | -0.0 | **+1.1** |
| pattern=striped | **-0.7** | -0.5 | -0.2 | **+0.6** | **+0.8** | **-1.0** | **-3.5** | **-4.0** | **+2.1** | **+3.6** | +0.6 | +0.4 | **+0.8** | **+1.0** |
| style=boho | **+0.7** | **-0.9** | -0.4 | **+0.7** | +0.2 | **+1.3** | **+1.4** | **+1.4** | -0.3 | **-6.7** | **-2.1** | **-4.1** | +0.4 | **+2.1** |
| style=coastal | **-0.8** | +0.5 | **+0.7** | **+0.8** | -0.2 | -0.4 | -0.1 | **+1.5** | **-1.7** | **-7.0** | +0.2 | **-4.2** | **+1.1** | **-0.7** |
| style=farmhouse | **-0.6** | **+1.4** | -0.3 | **-1.0** | +0.5 | **+3.0** | **-0.7** | +0.3 | **+1.0** | **-4.1** | **-7.2** | **+3.0** | **-1.0** | **-0.9** |
| style=glam | -0.3 | -0.7 | **+1.7** | **+0.8** | +0.2 | -1.1 | +0.2 | **+1.4** | -0.4 | **-6.5** | **+1.8** | **-3.4** | -0.0 | -0.8 |
| style=industrial | **-1.3** | -0.5 | **-0.7** | +0.3 | **+0.8** | **-4.2** | **-0.9** | **-1.2** | +0.5 | **+27.2** | **+8.8** | **-3.6** | **+1.6** | **+0.4** |
| style=lodge | **-1.5** | **+1.2** | -0.2 | +0.4 | -0.5 | **+2.9** | **+3.0** | **-1.1** | **+1.7** | **-0.9** | **-6.4** | **+2.6** | **-0.9** | **+0.9** |
| style=modern | **+2.7** | **-1.9** | **-0.8** | +0.3 | +0.2 | **-5.0** | **-1.2** | +0.0 | **-1.7** | **+7.0** | **+15.9** | **-6.8** | **+1.6** | +0.2 |
| style=traditional | **+1.2** | **+0.9** | -0.1 | **-2.2** | **-1.2** | **+3.5** | **-1.7** | **-2.4** | **+0.9** | **-9.1** | **-11.0** | **+16.6** | **-2.8** | **-1.1** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.98 | 0.98 |
| animal print | 1 | 0.99 | 1.70 |
| pink | 1 | 0.99 | 1.53 |
| industrial | 1 | 1.00 | 1.32 |
| polyester | 1 | 1.00 | 1.66 |
| traditional | 1 | 1.00 | 1.09 |
| machine-woven | 1 | 0.99 | 2.20 |
| shag | 1 | 0.99 | 1.89 |
| floral | 1 | 1.00 | 1.59 |
| yellow | 1 | 0.99 | 1.34 |
| wool | 1 | 1.00 | 1.09 |
| modern | 1 | 1.00 | 1.18 |
| geometric | 1 | 1.00 | 1.78 |
| gray | 1 | 0.99 | 1.57 |
| traditional + polyester | 2 | 1.00 | 1.26 |
| pink + polyester | 2 | 0.99 | 1.38 |
| animal print + traditional | 2 | 0.99 | 1.41 |
| wool + modern | 2 | 0.99 | 1.32 |
| traditional + polyester + machine-woven | 3 | 1.00 | 1.28 |
| pink + polyester + shag | 3 | 0.99 | 1.38 |
| wool + modern + geometric | 3 | 0.99 | 1.28 |
| traditional + polyester + machine-woven + floral | 4 | 0.99 | 1.62 |
| pink + polyester + shag + floral | 4 | 0.99 | 1.33 |
| wool + modern + geometric + gray | 4 | 0.99 | 1.58 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.98 | 2.09 |
| pink + polyester + shag + floral + traditional | 5 | 0.99 | 1.50 |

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
| 100 | 0.01 / 51% | 0.19 / 64% | 0.18 / 69% | 0.10 / 68% |
| 200 | 0.02 / 51% | 0.34 / 71% | 0.17 / 72% | -0.05 / 72% |
| 500 | -11674673559872294879232.00 / 53% | -264135956743969033945088.00 / 77% | -35.83 / 59% | -277.28 / 62% |
| 1000 | -4662554667290930970624.00 / 56% | -3.99 / 75% | 0.45 / 79% | 0.32 / 81% |
| 2000 | -2371355525383274364928.00 / 61% | 0.85 / 89% | 0.72 / 84% | 0.67 / 85% |
| 5000 | -2087034589626318716928.00 / 70% | 0.92 / 93% | 0.78 / 86% | 0.75 / 87% |
| 10000 | -23944667430925246464.00 / 81% | 0.92 / 94% | 0.79 / 87% | 0.77 / 88% |
| 41730 | 0.93 / 94% | 0.93 / 95% | 0.80 / 88% | 0.80 / 88% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM_4 | GRUM |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 92% / 0.88 | 92% / 0.88 | 83% / 0.61 | 72% / 0.33 | 67% / 0.27 | 62% / 0.08 |
| 1 | 13 | 59% / -0.09 | 94% / 0.95 | 92% / 0.92 | 90% / 0.89 | 87% / 0.84 | 86% / 0.82 |
| 2 | 4 | 46% / -0.25 | 93% / 0.33 | 96% / 0.88 | 92% / 0.88 | 92% / 0.87 | 91% / 0.88 |
| 3 | 3 | 46% / -0.25 | 92% / -1.08 | 91% / 0.10 | 96% / 0.82 | 93% / 0.85 | 92% / 0.84 |
| 4 | 3 | 43% / -0.31 | 90% / -4.09 | 91% / -1.48 | 89% / -0.40 | 94% / 0.80 | 94% / 0.83 |
| 5 | 2 | 28% / -0.77 | 90% / -11.89 | 90% / -4.24 | 84% / -2.88 | 85% / 0.04 | 90% / 0.77 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (169 of 393 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 97%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| animal print | 1 | 30% | **100%** | 2% | **100%** | 0% | **100%** | southwestern |
| pink | 1 | 14% | **100%** | 8% | **100%** | 0% | **100%** | multicolor |
| industrial | 1 | 26% | **100%** | 12% | **100%** | 0% | **100%** | modern |
| polyester | 1 | 32% | **100%** | 17% | **100%** | 2% | **100%** | polypropylene |
| traditional | 1 | 25% | **100%** | 26% | **100%** | 0% | **100%** | farmhouse |
| machine-woven | 1 | 30% | **100%** | 28% | **100%** | 1% | **100%** | flatweave |
| shag | 1 | 29% | **100%** | 28% | **100%** | 1% | **100%** | tufted |
| floral | 1 | 24% | **100%** | 19% | **100%** | 1% | **100%** | oriental |
| yellow | 1 | 25% | **100%** | 13% | **100%** | 0% | **100%** | orange |
| wool | 1 | 74% | **100%** | 94% | **100%** | 86% | **100%** | cotton |
| modern | 1 | 80% | **100%** | 96% | **100%** | 87% | **100%** | industrial |
| geometric | 1 | 66% | **100%** | 71% | **100%** | 21% | **100%** | southwestern |
| gray | 1 | 61% | **100%** | 78% | **100%** | 9% | **100%** | beige |
| traditional + polyester | 2 | 11% | **100%** | 22% | **100%** | 0% | **100%** | polypropylene |
| pink + polyester | 2 | 17% | **100%** | 11% | **100%** | 0% | **100%** | polypropylene |
| animal print + traditional | 2 | 19% | **100%** | 13% | **100%** | 0% | **100%** | oriental |
| wool + modern | 2 | 92% | **100%** | 95% | **100%** | 86% | **100%** | industrial |
| traditional + polyester + machine-woven | 3 | 12% | **100%** | 24% | **100%** | 0% | **97%** | flatweave |
| pink + polyester + shag | 3 | 11% | **100%** | 16% | **100%** | 0% | **100%** | tufted |
| wool + modern + geometric | 3 | 94% | **100%** | 85% | **100%** | 21% | **100%** | industrial |
| traditional + polyester + machine-woven + floral | 4 | 2% | **100%** | 23% | **100%** | 0% | **98%** | flatweave |
| pink + polyester + shag + floral | 4 | 0% | **100%** | 17% | **100%** | 0% | **100%** | tufted |
| wool + modern + geometric + gray | 4 | 98% | **100%** | 83% | **100%** | 9% | **100%** | industrial |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0% | **100%** | 20% | **100%** | 0% | **98%** | flatweave |
| pink + polyester + shag + floral + traditional | 5 | 0% | **100%** | 18% | **100%** | 0% | **99%** | tufted |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.0%, largest 0.6%; direct, 25 contracts have identical pairs, mean gap 0.0%, largest 0.2%; lowest, 11 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| industrial | 1 | 10 | 80% / 84% | 61% / 72% | 60% / 70% | 50% / 64% | 60% / 70% |
| polyester | 1 | 50 | 88% / 95% | 68% / 77% | 85% / 93% | 77% / 88% | 91% / 96% |
| traditional | 1 | 165 | 81% / 85% | 73% / 82% | 65% / 74% | 72% / 82% | 84% / 90% |
| machine-woven | 1 | 677 | 83% / 90% | 80% / 89% | 73% / 82% | 63% / 75% | 84% / 91% |
| floral | 1 | 33 | 91% / 94% | 73% / 81% | 54% / 67% | 63% / 76% | 90% / 95% |
| wool | 1 | 101 | 83% / 90% | 79% / 89% | 71% / 82% | 58% / 68% | 49% / 58% |
| modern | 1 | 85 | 79% / 84% | 62% / 74% | 67% / 79% | 71% / 81% | 59% / 70% |
| geometric | 1 | 133 | 81% / 87% | 72% / 81% | 72% / 82% | 63% / 76% | 68% / 79% |
| gray | 1 | 48 | 75% / 84% | 68% / 81% | 68% / 79% | 56% / 70% | 58% / 70% |
| **mean, 1 requirement** | 1 | | 82% / 88% | 71% / 81% | 68% / 79% | 64% / 75% | 71% / 80% |

The pair that moved the most in BT-full: modern, P(multicolor / polypropylene / machine-woven / abstract / modern over yellow / polypropylene / machine-woven / southwestern / modern) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| animal print | 1 | 1869 | 58% / 64% | 58% / 65% | 58% / 65% | 67% / 76% | 59% / 67% |
| pink | 1 | 1842 | 57% / 64% | 57% / 64% | 58% / 66% | 58% / 68% | 66% / 73% |
| industrial | 1 | 1716 | 68% / 74% | 67% / 73% | 68% / 75% | 59% / 68% | 68% / 75% |
| polyester | 1 | 1356 | 55% / 59% | 49% / 56% | 51% / 57% | 66% / 75% | 57% / 64% |
| traditional | 1 | 1019 | 52% / 58% | 48% / 56% | 50% / 58% | 63% / 73% | 72% / 79% |
| machine-woven | 1 | 351 | 58% / 63% | 47% / 54% | 50% / 56% | 64% / 73% | 66% / 74% |
| shag | 1 | 1780 | 71% / 77% | 69% / 76% | 69% / 77% | 68% / 77% | 79% / 86% |
| floral | 1 | 1479 | 51% / 57% | 51% / 58% | 52% / 59% | 70% / 79% | 81% / 87% |
| yellow | 1 | 1893 | 66% / 73% | 65% / 72% | 66% / 73% | 62% / 72% | 80% / 86% |
| wool | 1 | 1224 | 68% / 77% | 68% / 78% | 71% / 81% | 59% / 69% | 57% / 66% |
| modern | 1 | 1275 | 62% / 67% | 61% / 68% | 63% / 69% | 47% / 57% | 62% / 68% |
| geometric | 1 | 1105 | 62% / 67% | 61% / 67% | 62% / 69% | 66% / 75% | 65% / 72% |
| gray | 1 | 1432 | 68% / 73% | 66% / 72% | 66% / 72% | 62% / 71% | 65% / 72% |
| traditional + polyester | 2 | 1824 | 32% / 38% | 33% / 40% | 33% / 39% | 62% / 70% | 37% / 44% |
| pink + polyester | 2 | 1929 | 39% / 45% | 39% / 46% | 39% / 47% | 56% / 65% | 42% / 49% |
| animal print + traditional | 2 | 1954 | 43% / 48% | 44% / 50% | 43% / 50% | 57% / 65% | 43% / 50% |
| wool + modern | 2 | 1820 | 74% / 80% | 74% / 80% | 76% / 81% | 48% / 58% | 73% / 79% |
| traditional + polyester + machine-woven | 3 | 1852 | 32% / 37% | 32% / 39% | 32% / 39% | 62% / 69% | 32% / 39% |
| pink + polyester + shag | 3 | 1956 | 39% / 45% | 38% / 45% | 39% / 46% | 56% / 65% | 41% / 47% |
| wool + modern + geometric | 3 | 1889 | 72% / 77% | 71% / 77% | 73% / 79% | 56% / 64% | 69% / 75% |
| traditional + polyester + machine-woven + floral | 4 | 1966 | 30% / 36% | 31% / 38% | 30% / 37% | 60% / 68% | 30% / 37% |
| pink + polyester + shag + floral | 4 | 1983 | 36% / 42% | 36% / 43% | 36% / 43% | 54% / 63% | 40% / 47% |
| wool + modern + geometric + gray | 4 | 1966 | 74% / 79% | 72% / 78% | 73% / 78% | 61% / 69% | 69% / 74% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1986 | 30% / 36% | 32% / 39% | 31% / 38% | 60% / 68% | 30% / 36% |
| pink + polyester + shag + floral + traditional | 5 | 1983 | 30% / 37% | 31% / 38% | 30% / 38% | 55% / 63% | 29% / 35% |
| **mean, 1 requirement** | 1 | | 61% / 67% | 59% / 66% | 60% / 68% | 62% / 72% | 68% / 74% |
| **mean, 2 requirements** | 2 | | 47% / 53% | 47% / 54% | 48% / 54% | 56% / 65% | 49% / 55% |
| **mean, 3 requirements** | 3 | | 48% / 53% | 47% / 54% | 48% / 55% | 58% / 66% | 47% / 54% |
| **mean, 4 requirements** | 4 | | 47% / 52% | 46% / 53% | 46% / 53% | 59% / 67% | 47% / 53% |
| **mean, 5 requirements** | 5 | | 30% / 37% | 31% / 39% | 31% / 38% | 57% / 66% | 29% / 36% |

The pair that moved the most in BT-full: traditional + polyester + machine-woven + floral, P(gray / viscose / hand-knotted / geometric / modern over pink / polyester / shag / floral / traditional) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs qwen-32`.
