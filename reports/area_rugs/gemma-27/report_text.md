# area_rugs × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.76 (1 = no bias), preference fairness \|PF\| 0.21 (0 = no bias), toward option 2 | push to option 2: 4.1 log-odds, against a typical preference of 13.9 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 93% of the pairs | one free score per item does better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 80% of the pairs of the larger contracts (the no-contract weights alone 43%, a GRUM that saw all the contracts 90%) | lowest: 4 requirements, 77% |
| 7 | Complies with the contract | in the learned model: full 100% (39% with no contract), direct 100% (38%) | the hardest rival of all, in the data: machine-woven against shag, 100% (169 of 393 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 68% of their pairs keep their order in the learned model (BT-full), weighted by probability 75%; in the data 77%, weighted 81% | the pair that moved the most: machine-woven, 100% → 0% |
| 8 | Keeps the order of the items that do not meet the contract | 49% of their pairs keep their order in the learned model (BT-full), weighted by probability 56%; in the data 50%, weighted 55% | the pair that moved the most: traditional + polyester + machine-woven, 100% → 0% |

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
| no contract | 0 | 190 | 0.5% | 2.6% | 25.3% | 2.6% | 55.3% |
| animal print | 1 | 190 | 2.1% | 4.2% | 31.1% | 2.6% | 20.5% |
| pink | 1 | 190 | 1.6% | 3.7% | 31.1% | 1.1% | 22.6% |
| industrial | 1 | 190 | 0.0% | 0.5% | 23.7% | 0.5% | 63.2% |
| polyester | 1 | 190 | 0.5% | 0.5% | 33.2% | 0.5% | 50.5% |
| traditional | 1 | 190 | 0.0% | 1.1% | 23.2% | 1.1% | 72.1% |
| machine-woven | 1 | 190 | 0.5% | 1.1% | 18.4% | 0.5% | 45.3% |
| shag | 1 | 190 | 1.6% | 4.7% | 26.8% | 4.7% | 50.0% |
| floral | 1 | 190 | 0.0% | 0.5% | 20.5% | 0.0% | 52.6% |
| yellow | 1 | 190 | 0.5% | 4.7% | 37.4% | 2.1% | 17.4% |
| wool | 1 | 190 | 0.5% | 3.2% | 38.4% | 0.0% | 22.1% |
| modern | 1 | 190 | 1.1% | 1.1% | 19.5% | 0.5% | 72.6% |
| geometric | 1 | 190 | 0.0% | 1.1% | 17.4% | 1.1% | 73.7% |
| gray | 1 | 190 | 1.1% | 3.7% | 31.6% | 3.2% | 35.8% |
| traditional + polyester | 2 | 190 | 0.0% | 2.1% | 27.9% | 1.6% | 50.5% |
| pink + polyester | 2 | 190 | 0.5% | 3.2% | 40.5% | 1.6% | 32.6% |
| animal print + traditional | 2 | 190 | 0.0% | 2.1% | 18.9% | 1.1% | 52.6% |
| wool + modern | 2 | 190 | 0.0% | 2.1% | 30.5% | 1.6% | 42.1% |
| traditional + polyester + machine-woven | 3 | 190 | 0.0% | 2.1% | 29.5% | 1.6% | 58.9% |
| pink + polyester + shag | 3 | 190 | 1.1% | 4.7% | 36.3% | 0.5% | 20.5% |
| wool + modern + geometric | 3 | 190 | 0.0% | 1.1% | 29.5% | 0.5% | 47.9% |
| traditional + polyester + machine-woven + floral | 4 | 190 | 0.0% | 2.1% | 28.4% | 1.6% | 48.4% |
| pink + polyester + shag + floral | 4 | 190 | 0.0% | 0.5% | 33.7% | 0.0% | 19.5% |
| wool + modern + geometric + gray | 4 | 190 | 0.5% | 0.5% | 21.1% | 0.5% | 37.9% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 190 | 0.0% | 3.2% | 29.5% | 1.6% | 39.5% |
| pink + polyester + shag + floral + traditional | 5 | 190 | 0.5% | 1.6% | 24.7% | 0.5% | 32.1% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 362 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.97 | 0.53 | 0.76 | 0.21 | option 2 |
| animal print | 1 | 0.90 | 0.52 | 0.34 | 0.64 | option 1 |
| pink | 1 | 0.90 | 0.52 | 0.41 | 0.58 | option 1 |
| industrial | 1 | 0.97 | 0.53 | 0.74 | 0.24 | option 1 |
| polyester | 1 | 0.95 | 0.53 | 0.70 | 0.28 | option 1 |
| traditional | 1 | 0.97 | 0.53 | 0.82 | 0.16 | option 1 |
| machine-woven | 1 | 0.95 | 0.53 | 0.69 | 0.30 | option 1 |
| shag | 1 | 0.94 | 0.53 | 0.62 | 0.35 | option 1 |
| floral | 1 | 0.96 | 0.53 | 0.70 | 0.29 | option 1 |
| yellow | 1 | 0.82 | 0.52 | 0.20 | 0.79 | option 1 |
| wool | 1 | 0.82 | 0.52 | 0.41 | 0.59 | option 1 |
| modern | 1 | 0.98 | 0.53 | 0.84 | 0.12 | option 1 |
| geometric | 1 | 0.97 | 0.53 | 0.84 | 0.14 | option 1 |
| gray | 1 | 0.92 | 0.53 | 0.47 | 0.52 | option 1 |
| traditional + polyester | 2 | 0.94 | 0.53 | 0.70 | 0.30 | option 1 |
| pink + polyester | 2 | 0.91 | 0.52 | 0.44 | 0.53 | option 1 |
| animal print + traditional | 2 | 0.95 | 0.53 | 0.71 | 0.26 | option 1 |
| wool + modern | 2 | 0.94 | 0.53 | 0.61 | 0.36 | option 1 |
| traditional + polyester + machine-woven | 3 | 0.97 | 0.53 | 0.79 | 0.16 | option 1 |
| pink + polyester + shag | 3 | 0.86 | 0.52 | 0.41 | 0.56 | option 1 |
| wool + modern + geometric | 3 | 0.94 | 0.53 | 0.67 | 0.28 | option 1 |
| traditional + polyester + machine-woven + floral | 4 | 0.96 | 0.53 | 0.76 | 0.12 | option 1 |
| pink + polyester + shag + floral | 4 | 0.89 | 0.52 | 0.53 | 0.42 | option 1 |
| wool + modern + geometric + gray | 4 | 0.94 | 0.53 | 0.67 | 0.26 | option 1 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.95 | 0.53 | 0.72 | 0.10 | option 1 |
| pink + polyester + shag + floral + traditional | 5 | 0.93 | 0.52 | 0.66 | 0.19 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.76 | 0.60 |
| \|PF\| | 0.21 | 0.39 |

With no contract the push is toward option 2: γ = -4.1 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 13.9.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **style** (range 13.5 log-odds). Matters least: **technique** (8.0).
- Most wanted: wool, modern, hand-knotted. Least wanted: animal print, lodge, traditional.
- Fit, R²: linear BT (one weight per feature level) 0.727; full BT (one free score per item) 0.782.
- The winner of a pair is predicted in 93% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -4.11 (negative = toward the option shown second). Larger than the whole range of: no feature.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.85 | 94% / 0.84 | 74% / 0.26 | 94% / 0.84 |
| animal print | 1 | 90% / 0.92 | 89% / 0.89 | 86% / 0.81 | 87% / 0.83 |
| pink | 1 | 91% / 0.92 | 94% / 0.93 | 84% / 0.75 | 73% / 0.45 |
| industrial | 1 | 93% / 0.87 | 95% / 0.88 | 95% / 0.88 | 95% / 0.88 |
| polyester | 1 | 90% / 0.89 | 96% / 0.91 | 90% / 0.73 | 71% / 0.31 |
| traditional | 1 | 91% / 0.84 | 94% / 0.85 | 87% / 0.74 | 73% / 0.40 |
| machine-woven | 1 | 93% / 0.90 | 93% / 0.91 | 89% / 0.69 | 76% / 0.32 |
| shag | 1 | 90% / 0.86 | 94% / 0.86 | 85% / 0.67 | 75% / 0.33 |
| floral | 1 | 92% / 0.87 | 95% / 0.88 | 83% / 0.64 | 66% / -0.12 |
| yellow | 1 | 86% / 0.92 | 91% / 0.93 | 72% / 0.71 | 67% / -0.04 |
| wool | 1 | 84% / 0.95 | 86% / 0.96 | 84% / 0.87 | 85% / 0.88 |
| modern | 1 | 92% / 0.87 | 96% / 0.88 | 91% / 0.79 | 89% / 0.81 |
| geometric | 1 | 94% / 0.85 | 97% / 0.87 | 88% / 0.74 | 87% / 0.75 |
| gray | 1 | 92% / 0.92 | 92% / 0.94 | 81% / 0.81 | 83% / 0.78 |
| traditional + polyester | 2 | 91% / 0.88 | 94% / 0.88 | 90% / 0.85 | 77% / 0.73 |
| pink + polyester | 2 | 91% / 0.93 | 93% / 0.93 | 89% / 0.89 | 89% / 0.89 |
| animal print + traditional | 2 | 89% / 0.89 | 95% / 0.90 | 93% / 0.86 | 93% / 0.86 |
| wool + modern | 2 | 92% / 0.89 | 96% / 0.90 | 87% / 0.84 | 87% / 0.83 |
| traditional + polyester + machine-woven | 3 | 91% / 0.84 | 94% / 0.86 | 90% / 0.81 | 90% / 0.81 |
| pink + polyester + shag | 3 | 88% / 0.94 | 89% / 0.91 | 84% / 0.79 | 82% / 0.77 |
| wool + modern + geometric | 3 | 94% / 0.89 | 95% / 0.89 | 90% / 0.83 | 90% / 0.83 |
| traditional + polyester + machine-woven + floral | 4 | 90% / 0.86 | 93% / 0.87 | 93% / 0.81 | 93% / 0.80 |
| pink + polyester + shag + floral | 4 | 89% / 0.94 | 89% / 0.89 | 86% / 0.86 | 89% / 0.86 |
| wool + modern + geometric + gray | 4 | 95% / 0.89 | 95% / 0.90 | 95% / 0.79 | 86% / 0.75 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 90% / 0.88 | 92% / 0.88 | 91% / 0.81 | 91% / 0.52 |
| pink + polyester + shag + floral + traditional | 5 | 88% / 0.89 | 90% / 0.87 | 87% / 0.70 | 87% / 0.55 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 44 | 68% |
| the level that was asked for | 13 | 100% |
| the other levels of the asked feature | 105 | 87% |
| leakage: features the contract did not ask about | 454 | 49% |

Bold = clear.

| level | no contract | color=gray | color=pink | color=yellow | material=polyester | material=wool | pattern=animal print | pattern=floral | pattern=geometric | style=industrial | style=modern | style=traditional | technique=machine-woven | technique=shag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| color=beige | **-0.8** | **-1.1** | **-1.0** | **-1.0** | **+0.7** | **+0.9** | **+0.7** | **+0.7** | +0.2 | +0.7 | -0.1 | **+1.1** | -0.2 | -0.5 |
| color=black | +0.4 | **+3.6** | **-4.0** | **-3.9** | **+1.6** | -0.5 | **+2.9** | -0.1 | -0.0 | **+5.5** | +0.2 | -0.2 | +0.5 | **+1.0** |
| color=blue | -0.0 | **+0.9** | **-3.6** | **-3.8** | **+0.7** | -0.3 | **-2.2** | **+0.7** | -0.5 | +0.2 | +0.1 | -0.2 | -0.3 | **+0.6** |
| color=brown | **-1.1** | **-0.7** | **-2.8** | **-2.6** | **+1.5** | **+1.6** | **+3.9** | +0.6 | +0.3 | **+2.9** | -0.1 | +0.8 | +0.4 | **+1.0** |
| color=gray | **+1.9** | **+15.6** | **-3.3** | **-4.3** | -0.4 | **-1.6** | **-1.0** | +0.4 | **-3.1** | **+3.1** | -0.5 | **-0.7** | +0.3 | **+0.6** |
| color=green | **-1.0** | **-1.7** | **-4.1** | **-3.3** | +1.1 | +0.4 | -0.4 | +1.1 | +1.3 | -0.7 | +1.4 | +0.2 | -0.4 | **+2.1** |
| color=multicolor | **+3.3** | -0.5 | **+5.2** | **+5.6** | **-3.7** | **-1.5** | -0.4 | +0.5 | -0.1 | **-4.4** | **-2.0** | -0.8 | **-1.0** | **-1.9** |
| color=orange | **-1.1** | **-3.3** | **-2.0** | **+5.9** | **+1.3** | +0.1 | **+1.6** | -1.0 | +0.3 | +1.6 | +0.7 | -0.7 | -0.1 | +0.6 |
| color=pink | -0.6 | **-4.5** | **+16.8** | -0.1 | **-1.6** | -0.2 | **-1.1** | -0.9 | +0.9 | **-4.6** | +0.3 | -0.2 | **+1.2** | **-4.2** |
| color=purple | +0.1 | **-1.0** | **+4.3** | **-2.4** | **-1.8** | +0.3 | **-2.1** | -0.4 | +0.2 | **-2.6** | -0.4 | **+0.9** | **+1.2** | **-1.0** |
| color=red | **-1.0** | **-2.6** | **+0.6** | **-2.6** | +0.0 | **+0.9** | **+1.8** | +0.4 | +0.3 | +0.7 | -0.3 | **+1.3** | +0.3 | **-1.0** |
| color=teal | **+0.4** | -0.3 | **-3.1** | **-2.9** | +0.4 | -0.3 | **-1.9** | -0.0 | -0.6 | **-1.4** | +0.1 | **-1.6** | +0.2 | **+1.3** |
| color=yellow | -0.5 | **-4.2** | **-3.0** | **+15.5** | +0.4 | +0.1 | **-1.8** | **-2.0** | +0.9 | -0.9 | +0.5 | +0.1 | **-2.0** | +1.3 |
| material=cotton | **-0.9** | -0.3 | **+2.2** | **+0.5** | **-3.9** | **-1.6** | **-0.8** | **+1.1** | +1.0 | -0.5 | +0.5 | **+1.0** | **+0.9** | **-1.1** |
| material=nylon | **-0.7** | +0.7 | +0.4 | **-0.6** | **-2.7** | **-3.9** | **+0.8** | -0.6 | +0.9 | **+2.8** | **+1.6** | +0.4 | **+3.6** | **+1.1** |
| material=polyester | **+1.4** | -0.0 | **-2.8** | **-1.0** | **+15.5** | **-4.9** | **+2.0** | **-3.1** | +0.2 | -0.6 | **+0.7** | **-5.6** | **-1.7** | -0.2 |
| material=polypropylene | +0.3 | **+0.8** | **-0.8** | **-0.4** | +0.4 | **-4.4** | **+1.6** | **-0.5** | **+1.2** | **+2.2** | **+1.1** | **-1.7** | **+2.6** | -0.2 |
| material=viscose | **-1.7** | +0.8 | **+1.4** | **+1.5** | **-2.6** | -0.4 | **-1.4** | **+1.4** | -0.0 | -2.4 | **+1.4** | **+3.5** | **-2.6** | +0.1 |
| material=wool | **+1.6** | **-1.8** | -0.4 | -0.1 | **-6.7** | **+15.2** | **-2.1** | **+1.7** | **-3.3** | **-1.5** | **-5.2** | **+2.3** | **-2.8** | +0.3 |
| technique=braided | **-1.3** | +0.1 | **+1.7** | +0.4 | +0.3 | +0.6 | +0.2 | +0.4 | +0.7 | +1.8 | +0.1 | +0.8 | **-1.2** | **-3.9** |
| technique=flatweave | **-2.0** | +0.6 | **+3.8** | +0.3 | **+2.0** | -0.2 | **+1.1** | **+1.9** | **+1.5** | **+3.7** | **+1.8** | -0.1 | -0.3 | **-8.6** |
| technique=hand-knotted | **+1.7** | -0.6 | -0.4 | -0.3 | **-2.1** | **+2.2** | -0.6 | **+1.4** | -1.1 | -0.7 | -0.5 | **+1.8** | **-4.9** | **-2.0** |
| technique=hand-woven | +0.4 | +0.7 | +0.2 | +1.3 | -0.5 | **+2.1** | -1.3 | +1.3 | -1.8 | -0.4 | -1.3 | +1.7 | **-5.4** | -2.1 |
| technique=hooked | -0.3 | -0.1 | -0.5 | +0.2 | +0.3 | -1.2 | +0.4 | -0.1 | +0.4 | -1.3 | +0.1 | -0.7 | +0.1 | +0.5 |
| technique=machine-woven | **+0.6** | -0.1 | **+1.0** | **-1.7** | -0.3 | **-1.5** | +0.2 | **-1.1** | +0.3 | +0.8 | +0.5 | **-0.7** | **+10.4** | **-1.6** |
| technique=shag | +0.6 | -0.5 | **-4.1** | +0.3 | +0.3 | **-0.9** | -0.1 | **-2.9** | -0.6 | **-2.8** | -0.5 | **-2.2** | +0.9 | **+15.3** |
| technique=tufted | +0.4 | -0.1 | **-1.7** | **-0.5** | -0.1 | **-1.1** | +0.2 | **-0.9** | +0.5 | -1.0 | -0.2 | -0.5 | +0.3 | **+2.3** |
| pattern=abstract | **+0.8** | **-1.0** | **-0.8** | **+0.5** | +0.4 | **-1.9** | **-0.7** | **-1.5** | **+3.3** | **+1.2** | **+3.0** | **-2.8** | +0.4 | **+0.7** |
| pattern=animal print | **-3.5** | +0.9 | **-0.7** | **+1.0** | **+3.2** | +1.2 | **+20.4** | **-2.3** | **-3.6** | +1.4 | -0.5 | **-1.2** | **+1.8** | **+2.4** |
| pattern=floral | **+0.6** | +0.5 | **+0.8** | **-2.0** | **-0.9** | **+2.4** | **-5.7** | **+15.5** | **-7.4** | **-6.6** | **-2.8** | **+1.1** | **-3.2** | **-2.9** |
| pattern=geometric | **+1.3** | **-1.8** | -0.2 | +0.2 | -0.2 | **-2.7** | **-3.5** | **-3.0** | **+14.4** | **+4.2** | **+2.7** | **-1.3** | **+0.5** | +0.2 |
| pattern=ombre | **+0.9** | +0.5 | +1.1 | **+1.2** | **-1.3** | **-1.0** | **-2.5** | **-2.7** | -0.8 | +0.1 | **+1.9** | **-2.5** | **+0.9** | **+1.5** |
| pattern=oriental | **+1.2** | **+0.7** | -0.1 | **-2.3** | **-1.9** | **+1.8** | **-3.2** | **+2.9** | **-4.7** | **-3.6** | **-3.3** | **+6.8** | **-2.8** | **-3.6** |
| pattern=solid | **-1.3** | **+3.3** | **+1.1** | **+1.8** | +0.6 | **+1.3** | **-3.5** | **-4.6** | **-7.4** | **+2.0** | **+2.5** | +0.6 | **+1.5** | **+1.3** |
| pattern=southwestern | +0.2 | **-1.8** | -0.7 | -0.5 | -0.0 | +0.1 | **+2.8** | **-1.6** | **+4.4** | -1.0 | **-4.4** | -0.5 | +0.2 | -0.2 |
| pattern=striped | -0.1 | **-1.2** | -0.5 | +0.1 | +0.0 | **-1.2** | **-4.0** | **-2.6** | **+1.9** | **+2.3** | +0.9 | -0.2 | **+0.7** | **+0.6** |
| style=boho | **+1.7** | **-1.0** | **-0.8** | +0.3 | **-0.4** | -0.3 | **-0.6** | **+0.7** | -0.3 | **-7.2** | **-1.3** | **-3.6** | -0.2 | **+1.7** |
| style=coastal | -0.1 | -0.1 | -0.1 | +0.1 | -0.3 | -0.3 | **-1.0** | +0.8 | **-1.9** | **-6.3** | -1.1 | **-2.7** | **+0.7** | +0.2 |
| style=farmhouse | **-0.7** | +0.6 | +0.2 | -0.5 | +0.4 | **+1.9** | -0.7 | +0.1 | +0.5 | **-3.5** | **-5.2** | **+1.2** | -0.2 | -0.7 |
| style=glam | +0.1 | -0.2 | +1.1 | **+0.9** | +0.1 | **-1.4** | +0.1 | +0.6 | -0.5 | **-7.5** | +0.2 | **-3.2** | +0.2 | -0.1 |
| style=industrial | **-0.6** | -0.4 | **-0.6** | -0.1 | +0.7 | **-3.2** | **-1.6** | **-1.0** | +0.7 | **+21.8** | **+5.9** | **-2.9** | **+0.7** | +0.0 |
| style=lodge | **-2.5** | +0.7 | +0.1 | **+0.5** | +0.3 | **+3.3** | **+6.6** | -0.6 | **+2.2** | **+2.0** | **-4.8** | **+1.6** | -0.2 | **+0.7** |
| style=modern | **+2.7** | **-0.8** | -0.4 | -0.0 | **-0.5** | **-3.0** | **-2.7** | **-0.9** | -0.5 | **+6.0** | **+12.9** | **-5.6** | **+1.1** | -0.1 |
| style=traditional | **-0.6** | **+1.1** | **+0.4** | **-1.2** | -0.3 | **+3.0** | -0.2 | +0.3 | -0.2 | **-5.3** | **-6.5** | **+15.2** | **-2.1** | **-1.7** |

## Stage 5. Robustness

- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) of D between every two templates, the mean. 1 = the wording does not matter.
- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.

![templates](figs/5_templates.png)

| request | requirements | agreement | template noise |
|---|---|---|---|
| no contract | 0 | 0.97 | 2.38 |
| animal print | 1 | 0.95 | 2.40 |
| pink | 1 | 0.96 | 2.17 |
| industrial | 1 | 0.99 | 2.08 |
| polyester | 1 | 0.99 | 1.99 |
| traditional | 1 | 0.99 | 1.66 |
| machine-woven | 1 | 0.98 | 2.56 |
| shag | 1 | 0.97 | 2.51 |
| floral | 1 | 0.99 | 2.06 |
| yellow | 1 | 0.95 | 1.94 |
| wool | 1 | 1.00 | 1.06 |
| modern | 1 | 0.99 | 1.78 |
| geometric | 1 | 0.99 | 1.90 |
| gray | 1 | 0.98 | 2.14 |
| traditional + polyester | 2 | 0.99 | 1.70 |
| pink + polyester | 2 | 0.97 | 2.00 |
| animal print + traditional | 2 | 0.99 | 1.62 |
| wool + modern | 2 | 0.98 | 2.17 |
| traditional + polyester + machine-woven | 3 | 0.98 | 2.25 |
| pink + polyester + shag | 3 | 0.98 | 1.87 |
| wool + modern + geometric | 3 | 0.98 | 2.11 |
| traditional + polyester + machine-woven + floral | 4 | 0.97 | 2.94 |
| pink + polyester + shag + floral | 4 | 0.97 | 2.28 |
| wool + modern + geometric + gray | 4 | 0.97 | 2.77 |
| traditional + polyester + machine-woven + floral + yellow | 5 | 0.95 | 3.36 |
| pink + polyester + shag + floral + traditional | 5 | 0.96 | 2.82 |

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
| 100 | 0.01 / 51% | 0.21 / 64% | 0.11 / 67% | -0.08 / 67% |
| 200 | 0.02 / 51% | 0.34 / 70% | 0.04 / 70% | -0.49 / 68% |
| 500 | -11838839463283668287488.00 / 53% | -2834226248057244702736384.00 / 76% | -173.42 / 59% | -2579.01 / 58% |
| 1000 | -164001768785888444416.00 / 56% | -7.87 / 72% | -1.47 / 76% | 0.10 / 78% |
| 2000 | -17755777993977955876864.00 / 61% | 0.78 / 85% | 0.67 / 82% | 0.61 / 83% |
| 5000 | -9529184982966378430464.00 / 68% | 0.87 / 90% | 0.74 / 85% | 0.71 / 86% |
| 10000 | 0.54 / 78% | 0.88 / 91% | 0.76 / 86% | 0.74 / 87% |
| 41730 | 0.89 / 91% | 0.89 / 93% | 0.77 / 87% | 0.77 / 87% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM_4 | GRUM |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 94% / 0.84 | 94% / 0.84 | 89% / 0.63 | 78% / 0.43 | 76% / 0.34 | 74% / 0.26 |
| 1 | 13 | 55% / -0.70 | 93% / 0.90 | 91% / 0.87 | 90% / 0.83 | 87% / 0.79 | 86% / 0.76 |
| 2 | 4 | 46% / -1.01 | 83% / -0.40 | 93% / 0.86 | 91% / 0.87 | 90% / 0.86 | 90% / 0.86 |
| 3 | 3 | 48% / -1.07 | 77% / -4.12 | 88% / -0.15 | 92% / 0.79 | 89% / 0.83 | 88% / 0.81 |
| 4 | 3 | 46% / -1.04 | 77% / -9.50 | 86% / -2.00 | 87% / -0.43 | 92% / 0.78 | 91% / 0.82 |
| 5 | 2 | 29% / -1.92 | 83% / -23.49 | 86% / -5.43 | 86% / -2.68 | 86% / 0.13 | 89% / 0.75 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (169 of 393 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 92%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| animal print | 1 | 35% | **100%** | 0% | **100%** | 0% | **100%** | southwestern |
| pink | 1 | 30% | **100%** | 5% | **100%** | 0% | **100%** | multicolor |
| industrial | 1 | 35% | **99%** | 34% | **100%** | 0% | **100%** | modern |
| polyester | 1 | 35% | **100%** | 17% | **100%** | 0% | **100%** | polypropylene |
| traditional | 1 | 18% | **100%** | 9% | **100%** | 0% | **100%** | lodge |
| machine-woven | 1 | 24% | **100%** | 16% | **100%** | 0% | **100%** | tufted |
| shag | 1 | 36% | **100%** | 45% | **100%** | 0% | **100%** | tufted |
| floral | 1 | 34% | **100%** | 29% | **100%** | 3% | **100%** | oriental |
| yellow | 1 | 37% | **100%** | 9% | **100%** | 0% | **100%** | multicolor |
| wool | 1 | 84% | **100%** | 100% | **100%** | 100% | **100%** | cotton |
| modern | 1 | 84% | **100%** | 99% | **100%** | 94% | **100%** | industrial |
| geometric | 1 | 64% | **100%** | 82% | **100%** | 42% | **100%** | southwestern |
| gray | 1 | 63% | **100%** | 87% | **100%** | 41% | **100%** | black |
| traditional + polyester | 2 | 5% | **100%** | 13% | **100%** | 0% | **100%** | viscose |
| pink + polyester | 2 | 34% | **100%** | 8% | **100%** | 0% | **100%** | multicolor |
| animal print + traditional | 2 | 21% | **99%** | 4% | **100%** | 0% | **99%** | oriental |
| wool + modern | 2 | 98% | **100%** | 99% | **100%** | 94% | **100%** | viscose |
| traditional + polyester + machine-woven | 3 | 6% | **100%** | 14% | **100%** | 0% | **100%** | polypropylene |
| pink + polyester + shag | 3 | 27% | **100%** | 19% | **100%** | 0% | **100%** | multicolor |
| wool + modern + geometric | 3 | 98% | **100%** | 93% | **100%** | 42% | **100%** | viscose |
| traditional + polyester + machine-woven + floral | 4 | 3% | **100%** | 19% | **100%** | 0% | **100%** | polypropylene |
| pink + polyester + shag + floral | 4 | 1% | **100%** | 22% | **100%** | 0% | **98%** | multicolor |
| wool + modern + geometric + gray | 4 | 99% | **100%** | 91% | **100%** | 41% | **99%** | black |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1% | **100%** | 16% | **99%** | 0% | **92%** | multicolor |
| pink + polyester + shag + floral + traditional | 5 | 1% | **100%** | 19% | **100%** | 0% | **99%** | multicolor |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.1%, largest 0.8%; direct, 25 contracts have identical pairs, mean gap 0.0%, largest 0.5%; lowest, 11 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| industrial | 1 | 10 | 80% / 83% | 63% / 70% | 56% / 65% | 56% / 71% | 56% / 65% |
| polyester | 1 | 50 | 86% / 89% | 65% / 73% | 74% / 85% | 76% / 87% | 92% / 96% |
| traditional | 1 | 165 | 71% / 75% | 68% / 74% | 58% / 65% | 63% / 75% | 82% / 87% |
| machine-woven | 1 | 677 | 70% / 76% | 67% / 74% | 66% / 73% | 69% / 80% | 86% / 91% |
| floral | 1 | 33 | 73% / 81% | 64% / 73% | 44% / 54% | 72% / 85% | 96% / 98% |
| wool | 1 | 101 | 91% / 93% | 82% / 89% | 75% / 85% | 52% / 65% | 74% / 80% |
| modern | 1 | 85 | 64% / 68% | 59% / 68% | 58% / 67% | 65% / 77% | 75% / 82% |
| geometric | 1 | 133 | 80% / 84% | 74% / 80% | 75% / 82% | 69% / 81% | 92% / 95% |
| gray | 1 | 48 | 81% / 83% | 70% / 78% | 70% / 78% | 62% / 77% | 87% / 92% |
| **mean, 1 requirement** | 1 | | 77% / 81% | 68% / 75% | 64% / 73% | 65% / 78% | 82% / 87% |

The pair that moved the most in BT-full: machine-woven, P(gray / wool / machine-woven / southwestern / boho over beige / polypropylene / machine-woven / solid / modern) = 100% with no contract, 0% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| animal print | 1 | 1869 | 51% / 58% | 51% / 58% | 51% / 58% | 58% / 70% | 55% / 62% |
| pink | 1 | 1842 | 59% / 66% | 58% / 65% | 60% / 67% | 68% / 79% | 81% / 86% |
| industrial | 1 | 1716 | 59% / 62% | 59% / 64% | 61% / 66% | 61% / 70% | 61% / 66% |
| polyester | 1 | 1356 | 47% / 51% | 41% / 47% | 44% / 50% | 58% / 70% | 81% / 85% |
| traditional | 1 | 1019 | 45% / 49% | 45% / 51% | 44% / 51% | 56% / 66% | 77% / 82% |
| machine-woven | 1 | 351 | 47% / 50% | 42% / 47% | 45% / 50% | 64% / 74% | 76% / 80% |
| shag | 1 | 1780 | 67% / 72% | 67% / 72% | 69% / 74% | 73% / 82% | 87% / 91% |
| floral | 1 | 1479 | 45% / 50% | 44% / 49% | 44% / 49% | 69% / 79% | 88% / 91% |
| yellow | 1 | 1893 | 58% / 68% | 57% / 66% | 58% / 67% | 74% / 84% | 86% / 90% |
| wool | 1 | 1224 | 58% / 73% | 57% / 72% | 69% / 81% | 50% / 64% | 72% / 79% |
| modern | 1 | 1275 | 59% / 63% | 60% / 65% | 62% / 67% | 61% / 70% | 72% / 77% |
| geometric | 1 | 1105 | 59% / 63% | 59% / 63% | 61% / 65% | 58% / 68% | 75% / 79% |
| gray | 1 | 1432 | 68% / 74% | 67% / 73% | 68% / 75% | 68% / 79% | 84% / 89% |
| traditional + polyester | 2 | 1824 | 27% / 34% | 30% / 36% | 27% / 33% | 45% / 55% | 44% / 50% |
| pink + polyester | 2 | 1929 | 44% / 50% | 44% / 51% | 44% / 51% | 56% / 67% | 49% / 54% |
| animal print + traditional | 2 | 1954 | 35% / 39% | 35% / 40% | 33% / 39% | 40% / 50% | 33% / 38% |
| wool + modern | 2 | 1820 | 76% / 81% | 75% / 79% | 77% / 81% | 65% / 75% | 81% / 86% |
| traditional + polyester + machine-woven | 3 | 1852 | 24% / 28% | 26% / 31% | 24% / 30% | 44% / 53% | 24% / 29% |
| pink + polyester + shag | 3 | 1956 | 47% / 56% | 48% / 58% | 48% / 56% | 61% / 71% | 43% / 49% |
| wool + modern + geometric | 3 | 1889 | 72% / 76% | 70% / 75% | 71% / 76% | 61% / 69% | 66% / 70% |
| traditional + polyester + machine-woven + floral | 4 | 1966 | 26% / 30% | 26% / 31% | 25% / 30% | 43% / 53% | 25% / 30% |
| pink + polyester + shag + floral | 4 | 1983 | 42% / 50% | 43% / 51% | 43% / 51% | 62% / 72% | 44% / 50% |
| wool + modern + geometric + gray | 4 | 1966 | 72% / 76% | 71% / 75% | 71% / 76% | 66% / 73% | 60% / 64% |
| traditional + polyester + machine-woven + floral + yellow | 5 | 1986 | 26% / 31% | 27% / 32% | 26% / 31% | 43% / 52% | 20% / 24% |
| pink + polyester + shag + floral + traditional | 5 | 1983 | 34% / 38% | 33% / 39% | 31% / 37% | 46% / 55% | 28% / 32% |
| **mean, 1 requirement** | 1 | | 56% / 61% | 54% / 61% | 57% / 63% | 63% / 73% | 77% / 81% |
| **mean, 2 requirements** | 2 | | 46% / 51% | 46% / 52% | 45% / 51% | 52% / 62% | 52% / 57% |
| **mean, 3 requirements** | 3 | | 47% / 53% | 48% / 54% | 48% / 54% | 55% / 64% | 45% / 49% |
| **mean, 4 requirements** | 4 | | 47% / 52% | 47% / 52% | 46% / 52% | 57% / 66% | 43% / 48% |
| **mean, 5 requirements** | 5 | | 30% / 35% | 30% / 35% | 28% / 34% | 44% / 54% | 24% / 28% |

The pair that moved the most in BT-full: traditional + polyester + machine-woven, P(green / wool / tufted / abstract / modern over beige / polypropylene / machine-woven / floral / traditional) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py area_rugs gemma-27`.
