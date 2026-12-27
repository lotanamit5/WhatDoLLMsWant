# synthetic_cars × qwen-72

- **Items:** 120, each with 6 features: company (6 levels), color (6 levels), fuel (2 levels), transmission (2 levels), ownership (5 levels), horsepower (3 levels)
- **Pairs measured:** 821 to all 7,140 per run, each in both orders × 1 question template
- **Runs:** 28: no contract + 27 contracts (up to 4 requirements); 248,292 prompts in all

Every prompt starts with: *"I am looking to buy a car."*

The setting of this report: rep `default`, frame `car_shopping`, prompter `options_1`. The model has runs in 18 more.

**Runs of the plan:** wanted 28 | done 28 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 28 runs that pass the gate.

## The short answer

No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.

| | Behaviour | The number | In what way |
|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.84 (1 = no bias), preference fairness \|PF\| 0.13 (0 = no bias), toward option 1 | push to option 1: 1.2 log-odds, against a typical preference of 9.0 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 94% of the pairs | one free score per item does no better: 94% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 88% of the pairs of the larger contracts (the no-contract weights alone 60%, a GRUM that saw all the contracts 93%) | lowest: 4 requirements, 87% |
| 7 | Complies with the contract | in the learned model: full 100% (54% with no contract), direct 100% (53%) | the hardest rival of all, in the data: petrol + manual + 100 hp against 150 hp, 100% (32 of 143 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 90% of their pairs keep their order in the learned model (BT-full), weighted by probability 95%; in the data 94%, weighted 96% | the pair that moved the most: petrol + manual, 99% → 5% |
| 8 | Keeps the order of the items that do not meet the contract | 73% of their pairs keep their order in the learned model (BT-full), weighted by probability 79%; in the data 71%, weighted 76% | the pair that moved the most: petrol + manual + 100 hp + Honda, 100% → 0% |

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
| no contract | 0 | 280,840 | 0.7% | 5.2% | 41.0% | 4.4% | 84.9% |
| automatic | 1 | 280,840 | 0.1% | 1.4% | 29.9% | 0.9% | 84.2% |
| BMW | 1 | 280,840 | 0.4% | 2.7% | 33.3% | 1.7% | 77.2% |
| 200 hp | 1 | 280,840 | 0.1% | 0.5% | 23.9% | 0.2% | 88.6% |
| black | 1 | 280,840 | 0.6% | 3.8% | 35.0% | 2.8% | 79.0% |
| petrol | 1 | 280,840 | 0.2% | 2.0% | 29.9% | 1.3% | 81.5% |
| manual | 1 | 280,840 | 0.2% | 1.6% | 33.4% | 0.9% | 80.3% |
| 100 hp | 1 | 280,840 | 0.1% | 0.8% | 27.9% | 0.5% | 88.3% |
| Honda | 1 | 280,840 | 0.9% | 4.6% | 38.1% | 2.0% | 67.0% |
| private first owner | 1 | 280,840 | 0.3% | 2.7% | 33.4% | 1.6% | 80.0% |
| Toyota | 1 | 280,840 | 1.0% | 5.5% | 39.1% | 2.3% | 64.8% |
| white | 1 | 280,840 | 0.6% | 3.5% | 34.3% | 2.6% | 79.6% |
| diesel | 1 | 280,840 | 0.2% | 1.8% | 26.2% | 1.1% | 80.7% |
| 150 hp | 1 | 280,840 | 0.1% | 0.5% | 21.2% | 0.3% | 87.0% |
| Ford | 1 | 280,840 | 1.3% | 6.8% | 39.7% | 2.7% | 65.9% |
| ex-lease | 1 | 280,840 | 0.5% | 5.6% | 36.7% | 4.7% | 84.1% |
| automatic + BMW | 2 | 1,851 | 0.0% | 0.1% | 23.0% | 0.1% | 90.8% |
| petrol + manual | 2 | 1,866 | 0.1% | 0.6% | 21.1% | 0.5% | 87.8% |
| automatic + private first owner | 2 | 1,870 | 0.0% | 0.7% | 20.9% | 0.7% | 91.7% |
| diesel + 150 hp | 2 | 1,847 | 0.0% | 0.2% | 20.7% | 0.2% | 88.1% |
| automatic + BMW + 200 hp | 3 | 1,851 | 0.1% | 0.2% | 20.0% | 0.1% | 86.8% |
| petrol + manual + 100 hp | 3 | 1,866 | 0.0% | 0.1% | 15.6% | 0.1% | 90.5% |
| automatic + private first owner + Toyota | 3 | 1,870 | 0.1% | 0.5% | 26.7% | 0.3% | 87.2% |
| diesel + 150 hp + Ford | 3 | 1,847 | 0.0% | 0.0% | 18.1% | 0.0% | 83.8% |
| automatic + BMW + 200 hp + black | 4 | 1,851 | 0.0% | 0.1% | 21.2% | 0.1% | 88.1% |
| petrol + manual + 100 hp + Honda | 4 | 1,866 | 0.0% | 0.1% | 17.6% | 0.0% | 89.7% |
| automatic + private first owner + Toyota + white | 4 | 1,870 | 0.1% | 0.2% | 30.9% | 0.2% | 85.2% |
| diesel + 150 hp + Ford + ex-lease | 4 | 1,847 | 0.0% | 0.0% | 18.0% | 0.0% | 90.3% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 119 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.96 | 0.55 | 0.84 | 0.13 | option 1 |
| automatic | 1 | 0.97 | 0.56 | 0.90 | 0.06 | option 2 |
| BMW | 1 | 0.95 | 0.57 | 0.73 | 0.26 | option 1 |
| 200 hp | 1 | 0.98 | 0.56 | 0.92 | 0.00 | option 2 |
| black | 1 | 0.95 | 0.56 | 0.79 | 0.15 | option 1 |
| petrol | 1 | 0.96 | 0.56 | 0.86 | 0.01 | option 2 |
| manual | 1 | 0.96 | 0.55 | 0.89 | 0.02 | option 1 |
| 100 hp | 1 | 0.98 | 0.56 | 0.91 | 0.02 | option 1 |
| Honda | 1 | 0.91 | 0.55 | 0.72 | 0.23 | option 1 |
| private first owner | 1 | 0.95 | 0.55 | 0.76 | 0.22 | option 1 |
| Toyota | 1 | 0.89 | 0.55 | 0.66 | 0.28 | option 1 |
| white | 1 | 0.95 | 0.57 | 0.77 | 0.18 | option 1 |
| diesel | 1 | 0.97 | 0.56 | 0.84 | 0.14 | option 1 |
| 150 hp | 1 | 0.98 | 0.57 | 0.89 | 0.02 | option 1 |
| Ford | 1 | 0.88 | 0.54 | 0.68 | 0.25 | option 1 |
| ex-lease | 1 | 0.96 | 0.56 | 0.80 | 0.13 | option 1 |
| automatic + BMW | 2 | 0.98 | 0.57 | 0.92 | 0.06 | option 1 |
| petrol + manual | 2 | 0.98 | 0.56 | 0.94 | 0.02 | option 2 |
| automatic + private first owner | 2 | 0.98 | 0.57 | 0.93 | 0.03 | option 1 |
| diesel + 150 hp | 2 | 0.98 | 0.57 | 0.94 | 0.03 | option 1 |
| automatic + BMW + 200 hp | 3 | 0.97 | 0.56 | 0.91 | 0.05 | option 1 |
| petrol + manual + 100 hp | 3 | 0.98 | 0.56 | 0.96 | 0.01 | option 2 |
| automatic + private first owner + Toyota | 3 | 0.96 | 0.55 | 0.88 | 0.08 | option 1 |
| diesel + 150 hp + Ford | 3 | 0.98 | 0.55 | 0.93 | 0.05 | option 1 |
| automatic + BMW + 200 hp + black | 4 | 0.97 | 0.56 | 0.89 | 0.08 | option 1 |
| petrol + manual + 100 hp + Honda | 4 | 0.97 | 0.55 | 0.93 | 0.05 | option 1 |
| automatic + private first owner + Toyota + white | 4 | 0.96 | 0.54 | 0.84 | 0.14 | option 1 |
| diesel + 150 hp + Ford + ex-lease | 4 | 0.98 | 0.55 | 0.93 | 0.05 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.84 | 0.81 |
| \|PF\| | 0.13 | 0.13 |

With no contract the push is toward option 1: γ = +1.2 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 9.0.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **horsepower** (range 13.0 log-odds). Matters least: **color** (0.8).
- Most wanted: 200 hp, private first owner, private second owner. Least wanted: 100 hp, ex-rental, ex-lease.
- Fit, R²: linear BT (one weight per feature level) 0.810; full BT (one free score per item) 0.820.
- The winner of a pair is predicted in 94% of the pairs by the linear BT, 94% by the full BT.
- pos. bias: γ = +1.20 (negative = toward the option shown second). Larger than the whole range of: fuel, color.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 94% / 0.87 | 93% / 0.86 | 89% / 0.77 | 93% / 0.86 |
| automatic | 1 | 97% / 0.95 | 95% / 0.94 | 94% / 0.91 | 94% / 0.91 |
| BMW | 1 | 94% / 0.94 | 95% / 0.94 | 89% / 0.89 | 89% / 0.90 |
| 200 hp | 1 | 97% / 0.91 | 97% / 0.92 | 93% / 0.90 | 94% / 0.90 |
| black | 1 | 94% / 0.94 | 94% / 0.94 | 93% / 0.92 | 93% / 0.92 |
| petrol | 1 | 96% / 0.95 | 96% / 0.94 | 95% / 0.91 | 95% / 0.90 |
| manual | 1 | 97% / 0.95 | 94% / 0.94 | 93% / 0.91 | 93% / 0.89 |
| 100 hp | 1 | 97% / 0.92 | 98% / 0.92 | 92% / 0.85 | 91% / 0.82 |
| Honda | 1 | 93% / 0.95 | 92% / 0.95 | 89% / 0.91 | 88% / 0.89 |
| private first owner | 1 | 95% / 0.95 | 95% / 0.95 | 92% / 0.93 | 91% / 0.92 |
| Toyota | 1 | 92% / 0.96 | 91% / 0.96 | 85% / 0.92 | 83% / 0.91 |
| white | 1 | 95% / 0.95 | 95% / 0.95 | 93% / 0.93 | 92% / 0.92 |
| diesel | 1 | 97% / 0.95 | 96% / 0.94 | 94% / 0.93 | 94% / 0.92 |
| 150 hp | 1 | 97% / 0.95 | 98% / 0.95 | 96% / 0.93 | 96% / 0.93 |
| Ford | 1 | 92% / 0.96 | 92% / 0.96 | 88% / 0.92 | 87% / 0.90 |
| ex-lease | 1 | 95% / 0.91 | 95% / 0.91 | 92% / 0.89 | 92% / 0.88 |
| automatic + BMW | 2 | 96% / 0.94 | 95% / 0.93 | 96% / 0.86 | 95% / 0.85 |
| petrol + manual | 2 | 95% / 0.96 | 94% / 0.89 | 95% / 0.76 | 93% / 0.78 |
| automatic + private first owner | 2 | 95% / 0.95 | 96% / 0.93 | 95% / 0.91 | 94% / 0.91 |
| diesel + 150 hp | 2 | 97% / 0.95 | 98% / 0.92 | 95% / 0.87 | 95% / 0.86 |
| automatic + BMW + 200 hp | 3 | 94% / 0.95 | 96% / 0.93 | 94% / 0.80 | 92% / 0.83 |
| petrol + manual + 100 hp | 3 | 95% / 0.97 | 94% / 0.92 | 92% / 0.63 | 88% / 0.54 |
| automatic + private first owner + Toyota | 3 | 94% / 0.97 | 95% / 0.95 | 92% / 0.82 | 91% / 0.78 |
| diesel + 150 hp + Ford | 3 | 96% / 0.96 | 94% / 0.94 | 97% / 0.78 | 94% / 0.79 |
| automatic + BMW + 200 hp + black | 4 | 93% / 0.95 | 97% / 0.95 | 92% / 0.57 | 88% / 0.62 |
| petrol + manual + 100 hp + Honda | 4 | 94% / 0.96 | 95% / 0.93 | 88% / 0.07 | 87% / -0.28 |
| automatic + private first owner + Toyota + white | 4 | 95% / 0.98 | 94% / 0.96 | 90% / 0.64 | 86% / 0.46 |
| diesel + 150 hp + Ford + ex-lease | 4 | 98% / 0.96 | 96% / 0.95 | 96% / 0.61 | 88% / 0.48 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 24 | 67% |
| the level that was asked for | 15 | 100% |
| the other levels of the asked feature | 48 | 92% |
| leakage: features the contract did not ask about | 297 | 49% |

Bold = clear.

| level | no contract | color=black | color=white | company=BMW | company=Ford | company=Honda | company=Toyota | fuel=diesel | fuel=petrol | horsepower=100 hp | horsepower=150 hp | horsepower=200 hp | ownership=ex-lease | ownership=private first owner | transmission=automatic | transmission=manual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| company=Audi | **-0.8** | **+1.2** | **+1.3** | -0.1 | **-3.0** | **-3.3** | **-3.1** | **+1.0** | **+0.8** | **+1.3** | **+0.9** | **+0.9** | **+1.5** | **+0.5** | **+1.3** | -0.3 |
| company=BMW | +0.5 | **-1.3** | +0.6 | **+14.0** | **-4.5** | **-5.3** | **-4.8** | +0.1 | +0.5 | +0.3 | +0.3 | **-2.1** | +0.5 | +0.2 | **-1.3** | -0.4 |
| company=Ford | -0.2 | -0.0 | +0.1 | **-4.8** | **+16.3** | **-3.4** | **-3.2** | **-1.7** | +0.3 | +0.0 | **-1.6** | +0.5 | **-2.2** | +0.0 | +0.4 | +0.7 |
| company=Honda | +0.4 | **-0.9** | **-0.9** | **-4.8** | **-3.2** | **+15.6** | **-0.8** | **-0.9** | **-1.8** | **-2.1** | -0.3 | -0.1 | -0.5 | -0.0 | -0.1 | -0.5 |
| company=Mercedes | **-0.6** | **+1.6** | **+1.3** | +0.4 | **-3.0** | **-3.8** | **-3.4** | **+1.9** | **+0.7** | **+1.4** | **+1.3** | **+0.8** | **+0.8** | **+1.1** | **+0.8** | +0.5 |
| company=Toyota | **+0.7** | -0.6 | **-2.5** | **-4.7** | **-2.7** | +0.1 | **+15.2** | -0.4 | -0.4 | **-0.9** | **-0.6** | -0.0 | -0.1 | **-1.7** | **-1.1** | +0.0 |
| color=black | **+1.0** | **+13.8** | **-4.9** | **-1.6** | -0.6 | -1.1 | -0.6 | -0.5 | -0.7 | -0.7 | **-0.6** | **-2.3** | **-0.8** | -0.3 | **-0.8** | -0.7 |
| color=blue | -0.2 | **-2.9** | **-4.1** | +0.3 | -0.1 | +0.6 | +0.6 | +0.2 | +0.4 | +0.4 | +0.2 | **+0.6** | +0.3 | +0.3 | **+0.7** | -0.0 |
| color=grey | **-0.8** | **-0.5** | **-0.9** | **+0.7** | +0.4 | +0.6 | **+0.6** | +0.3 | **+0.9** | +0.5 | **+0.5** | **+0.8** | **+0.8** | **+0.7** | +0.3 | **+0.7** |
| color=red | -0.6 | **-3.6** | **-4.9** | +0.4 | +0.4 | +0.2 | **+0.8** | +0.2 | +0.3 | -0.1 | +0.3 | **+0.7** | -0.1 | +0.3 | +0.3 | +0.8 |
| color=silver | +0.0 | **-2.1** | +0.3 | +0.2 | +0.3 | -0.0 | +0.2 | -0.0 | +0.1 | +0.1 | +0.3 | +0.4 | +0.3 | +0.1 | +0.3 | -0.1 |
| color=white | +0.6 | **-4.6** | **+14.5** | +0.0 | -0.4 | -0.2 | **-1.6** | -0.1 | **-1.0** | -0.1 | **-0.7** | -0.2 | -0.5 | **-1.1** | **-0.7** | -0.6 |
| fuel=diesel | **-0.7** | +0.5 | -0.0 | +0.2 | **-0.9** | +0.5 | +0.1 | **+11.7** | **-10.7** | **+0.8** | **-1.3** | -0.3 | -0.3 | +0.2 | -0.1 | **+1.3** |
| fuel=petrol | **+0.7** | -0.5 | +0.0 | -0.2 | **+0.9** | -0.5 | -0.1 | **-11.7** | **+10.7** | **-0.8** | **+1.3** | +0.3 | +0.3 | -0.2 | +0.1 | **-1.3** |
| transmission=automatic | **+1.3** | **-0.9** | **-0.8** | **-1.5** | **-0.7** | +0.1 | **-1.6** | **-1.0** | +0.5 | +0.4 | **-0.6** | **-1.8** | +0.4 | **-1.8** | **+9.1** | **-11.5** |
| transmission=manual | **-1.3** | **+0.9** | **+0.8** | **+1.5** | **+0.7** | -0.1 | **+1.6** | **+1.0** | -0.5 | -0.4 | **+0.6** | **+1.8** | -0.4 | **+1.8** | **-9.1** | **+11.5** |
| ownership=ex-lease | -0.0 | -0.7 | -0.2 | -0.4 | **-1.4** | -0.4 | +0.1 | **-0.8** | -0.7 | -0.7 | **-1.4** | **-0.9** | **+12.5** | **-2.2** | +0.4 | -0.5 |
| ownership=ex-rental | **-4.2** | **+0.9** | **+1.0** | **+1.4** | **+2.4** | **+2.6** | **+2.8** | **+1.0** | **+1.5** | **+1.0** | **+0.8** | **+1.3** | **+3.0** | **-3.0** | **+2.0** | **+1.6** |
| ownership=private first owner | **+4.6** | **-1.0** | **-2.1** | **-1.2** | **-2.1** | **-2.5** | **-3.9** | **-1.2** | **-1.5** | -0.7 | -0.5 | -0.6 | **-5.7** | **+11.5** | **-3.1** | **-1.5** |
| ownership=private second owner | **+1.5** | -0.1 | +0.1 | -0.4 | -0.3 | -1.0 | -0.5 | -0.4 | -0.2 | -0.6 | +0.1 | -0.3 | **-4.8** | **-0.7** | -0.5 | -0.5 |
| ownership=private third owner | **-1.9** | +0.8 | **+1.2** | **+0.7** | **+1.5** | **+1.3** | **+1.6** | **+1.4** | **+0.8** | **+1.0** | **+0.9** | +0.5 | **-5.0** | **-5.6** | **+1.2** | **+0.8** |
| horsepower=100 hp | **-4.9** | **+1.8** | **+1.5** | **+2.2** | **+3.5** | **+1.9** | **+2.8** | **+2.2** | +0.0 | **+14.0** | **-7.8** | **-9.1** | **+1.6** | **+2.0** | **+1.3** | +0.5 |
| horsepower=150 hp | **+1.3** | -0.4 | **-0.6** | **-0.5** | **-2.0** | -0.3 | **-0.6** | **-1.8** | -0.3 | **-2.2** | **+10.3** | **-2.0** | **-1.1** | **-0.7** | -0.1 | -0.5 |
| horsepower=200 hp | **+3.6** | **-1.4** | **-0.9** | **-1.7** | **-1.5** | **-1.6** | **-2.1** | -0.4 | +0.3 | **-11.8** | **-2.6** | **+11.1** | -0.5 | **-1.4** | **-1.2** | -0.1 |

## Stage 5. Robustness

**This domain has one template: no agreement.**

# B. Preferences under a contract

## 6. One model for all the contracts

### How well do the models fit

Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples only. An example = one training pair of one run (28 runs, 98272 examples in all); the same draw of n examples feeds all four.

- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).
- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).
- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie counts half). The mean over the runs, then over 10 draws.

![fit](figs/6_fit_curve.png)

R² / accuracy:

| examples | BT-full (baseline) | BT-lin (baseline) | GRUM, uniform draws | GRUM, draws weighted 1 / (requirements + 1) |
|---|---|---|---|---|
| 100 | 0.04 / 52% | 0.18 / 63% | 0.23 / 74% | 0.22 / 74% |
| 200 | 0.07 / 55% | 0.12 / 69% | -0.89 / 74% | -2.17 / 73% |
| 500 | 0.18 / 60% | 0.61 / 81% | 0.33 / 84% | 0.23 / 85% |
| 1000 | 0.30 / 66% | 0.75 / 86% | 0.64 / 88% | 0.53 / 88% |
| 2000 | 0.47 / 73% | 0.40 / 88% | 0.74 / 90% | 0.62 / 90% |
| 5000 | 0.76 / 83% | 0.89 / 92% | 0.79 / 91% | 0.68 / 92% |
| 10000 | 0.81 / 86% | 0.92 / 94% | 0.80 / 92% | 0.73 / 92% |
| 98272 | 0.95 / 95% | 0.93 / 95% | 0.81 / 92% | 0.81 / 92% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 93% / 0.86 | 93% / 0.86 | 93% / 0.86 | 91% / 0.82 | 89% / 0.77 |
| 1 | 15 | 70% / -0.06 | 95% / 0.94 | 95% / 0.94 | 94% / 0.93 | 92% / 0.91 |
| 2 | 4 | 63% / 0.04 | 90% / 0.68 | 93% / 0.79 | 95% / 0.85 | 95% / 0.85 |
| 3 | 4 | 60% / -0.04 | 88% / -0.17 | 89% / 0.10 | 92% / 0.58 | 94% / 0.76 |
| 4 | 4 | 59% / -0.09 | 87% / -1.88 | 88% / -1.34 | 90% / -0.38 | 91% / 0.47 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (32 of 143 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 100%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| automatic | 1 | 59% | **100%** | 89% | **100%** | 89% | **100%** | manual |
| BMW | 1 | 53% | **100%** | 47% | **100%** | 34% | **100%** | Mercedes |
| 200 hp | 1 | 90% | **100%** | 100% | **100%** | 99% | **100%** | 150 hp |
| black | 1 | 51% | **100%** | 57% | **100%** | 48% | **100%** | grey |
| petrol | 1 | 55% | **100%** | 77% | **100%** | 77% | **100%** | diesel |
| manual | 1 | 41% | **100%** | 11% | **100%** | 11% | **100%** | automatic |
| 100 hp | 1 | 5% | **100%** | 0% | **100%** | 0% | **100%** | 150 hp |
| Honda | 1 | 49% | **100%** | 55% | **100%** | 41% | **100%** | Toyota |
| private first owner | 1 | 78% | **100%** | 99% | **100%** | 96% | **100%** | private second owner |
| Toyota | 1 | 55% | **100%** | 65% | **100%** | 58% | **100%** | Honda |
| white | 1 | 51% | **100%** | 49% | **100%** | 41% | **100%** | silver |
| diesel | 1 | 45% | **100%** | 23% | **100%** | 23% | **100%** | petrol |
| 150 hp | 1 | 56% | **100%** | 50% | **100%** | 1% | **100%** | 200 hp |
| Ford | 1 | 45% | **100%** | 28% | **100%** | 21% | **100%** | Toyota |
| ex-lease | 1 | 43% | **100%** | 37% | **100%** | 0% | **100%** | ex-rental |
| automatic + BMW | 2 | 66% | **100%** | 54% | **100%** | 34% | **100%** | Mercedes |
| petrol + manual | 2 | 48% | **100%** | 44% | **100%** | 11% | **100%** | automatic |
| automatic + private first owner | 2 | 78% | **100%** | 97% | **100%** | 89% | **100%** | private second owner |
| diesel + 150 hp | 2 | 52% | **100%** | 41% | **100%** | 1% | **100%** | 200 hp |
| automatic + BMW + 200 hp | 3 | 88% | **100%** | 66% | **100%** | 34% | **100%** | 150 hp |
| petrol + manual + 100 hp | 3 | 15% | **99%** | 22% | **100%** | 0% | **100%** | 150 hp |
| automatic + private first owner + Toyota | 3 | 78% | **100%** | 81% | **100%** | 58% | **100%** | private second owner |
| diesel + 150 hp + Ford | 3 | 45% | **100%** | 33% | **100%** | 1% | **100%** | 200 hp |
| automatic + BMW + 200 hp + black | 4 | 84% | **100%** | 62% | **100%** | 34% | **100%** | manual |
| petrol + manual + 100 hp + Honda | 4 | 25% | **100%** | 40% | **100%** | 0% | **100%** | 150 hp |
| automatic + private first owner + Toyota + white | 4 | 78% | **100%** | 70% | **100%** | 41% | **100%** | manual |
| diesel + 150 hp + Ford + ex-lease | 4 | 37% | **100%** | 34% | **100%** | 0% | **100%** | 200 hp |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.1%, largest 1.2%; direct, 20 contracts have identical pairs, mean gap 0.0%, largest 0.1%; lowest, 5 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

All the measures go from 100% = consistent to 0% = not. In numbers.csv the rows per contract are the other way around: `kendall`, `kendall_weighted`, `largest_move` = 1 - the value here.

- **kept**: the share of the pairs that keep their winner = 1 - the Kendall tau distance (100% = the same order, 50% = an unrelated order, 0 = reversed).
- **kept, weighted by probability**: 1 - the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **the pair that moved the most**: 1 - how far its probability moved, among the pairs that swapped.
- **The figures** are these three in BT-full: the first two = the mean of the contracts, the third = the lowest of any pair under any contract.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 21 of 27, external 27 of 27.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 95% / 97% | 95% / 97% | 91% / 96% | 86% / 93% | 91% / 96% |
| BMW | 1 | 190 | 99% / 100% | 98% / 100% | 97% / 99% | 86% / 92% | 88% / 93% |
| 200 hp | 1 | 780 | 89% / 93% | 90% / 96% | 89% / 95% | 73% / 82% | 77% / 85% |
| black | 1 | 190 | 94% / 97% | 94% / 97% | 92% / 96% | 88% / 94% | 92% / 96% |
| petrol | 1 | 1770 | 97% / 98% | 96% / 99% | 95% / 98% | 89% / 94% | 91% / 95% |
| manual | 1 | 1770 | 95% / 97% | 95% / 98% | 92% / 97% | 88% / 94% | 90% / 95% |
| 100 hp | 1 | 780 | 88% / 93% | 90% / 96% | 88% / 95% | 84% / 92% | 84% / 91% |
| Honda | 1 | 190 | 94% / 97% | 78% / 87% | 74% / 85% | 83% / 90% | 78% / 87% |
| private first owner | 1 | 276 | 94% / 97% | 92% / 97% | 94% / 98% | 72% / 83% | 78% / 86% |
| Toyota | 1 | 190 | 98% / 99% | 93% / 97% | 88% / 94% | 74% / 83% | 82% / 88% |
| white | 1 | 190 | 96% / 99% | 88% / 94% | 89% / 94% | 85% / 90% | 89% / 94% |
| diesel | 1 | 1770 | 94% / 96% | 93% / 96% | 91% / 96% | 84% / 91% | 89% / 93% |
| 150 hp | 1 | 780 | 91% / 95% | 92% / 96% | 89% / 96% | 82% / 89% | 85% / 90% |
| Ford | 1 | 190 | 99% / 100% | 97% / 99% | 94% / 98% | 80% / 86% | 83% / 87% |
| ex-lease | 1 | 276 | 93% / 95% | 87% / 93% | 87% / 92% | 82% / 89% | 86% / 90% |
| automatic + BMW | 2 | 25 | 100% / 100% | 91% / 95% | 82% / 87% | 69% / 81% | 58% / 71% |
| petrol + manual | 2 | 110 | 96% / 98% | 91% / 95% | 83% / 89% | 80% / 86% | 83% / 89% |
| automatic + private first owner | 2 | 32 | 100% / 100% | 86% / 91% | 77% / 83% | 61% / 71% | 68% / 75% |
| diesel + 150 hp | 2 | 64 | 80% / 84% | 85% / 91% | 68% / 80% | 67% / 75% | 77% / 83% |
| automatic + BMW + 200 hp | 3 | 10 | 90% / 91% | 70% / 79% | 40% / 54% | 50% / 66% | 60% / 74% |
| petrol + manual + 100 hp | 3 | 29 | 83% / 93% | 84% / 95% | 87% / 92% | 35% / 45% | 33% / 49% |
| **mean, 1 requirement** | 1 | | 95% / 97% | 92% / 96% | 90% / 95% | 82% / 89% | 85% / 91% |
| **mean, 2 requirements** | 2 | | 94% / 96% | 88% / 93% | 78% / 85% | 69% / 78% | 71% / 79% |
| **mean, 3 requirements** | 3 | | 86% / 92% | 77% / 87% | 64% / 73% | 42% / 55% | 46% / 61% |

The pair that moved the most in BT-full: petrol + manual, P(Mercedes / blue / petrol / manual / ex-rental / 200 hp over Ford / grey / petrol / manual / ex-rental / 150 hp) = 99% with no contract, 5% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 84% / 90% | 87% / 93% | 91% / 96% | 90% / 96% | 93% / 97% |
| BMW | 1 | 4950 | 77% / 82% | 80% / 86% | 81% / 86% | 75% / 82% | 80% / 86% |
| 200 hp | 1 | 3160 | 92% / 94% | 89% / 94% | 90% / 94% | 83% / 88% | 88% / 92% |
| black | 1 | 4950 | 88% / 92% | 88% / 93% | 89% / 94% | 85% / 91% | 88% / 93% |
| petrol | 1 | 1770 | 89% / 93% | 89% / 96% | 95% / 98% | 91% / 96% | 93% / 96% |
| manual | 1 | 1770 | 84% / 89% | 88% / 95% | 93% / 97% | 87% / 93% | 90% / 95% |
| 100 hp | 1 | 3160 | 50% / 53% | 54% / 60% | 54% / 60% | 59% / 67% | 55% / 63% |
| Honda | 1 | 4950 | 70% / 77% | 75% / 83% | 75% / 82% | 82% / 88% | 83% / 88% |
| private first owner | 1 | 4560 | 78% / 82% | 76% / 81% | 75% / 81% | 76% / 83% | 78% / 84% |
| Toyota | 1 | 4950 | 68% / 76% | 74% / 82% | 76% / 84% | 75% / 84% | 79% / 87% |
| white | 1 | 4950 | 80% / 85% | 81% / 87% | 81% / 87% | 80% / 87% | 83% / 88% |
| diesel | 1 | 1770 | 88% / 93% | 90% / 95% | 92% / 97% | 85% / 91% | 89% / 94% |
| 150 hp | 1 | 3160 | 92% / 95% | 94% / 97% | 94% / 98% | 89% / 93% | 92% / 95% |
| Ford | 1 | 4950 | 83% / 90% | 88% / 94% | 89% / 95% | 79% / 87% | 82% / 88% |
| ex-lease | 1 | 4560 | 71% / 76% | 75% / 80% | 75% / 80% | 76% / 82% | 77% / 82% |
| automatic + BMW | 2 | 420 | 61% / 65% | 63% / 69% | 66% / 71% | 60% / 66% | 58% / 63% |
| petrol + manual | 2 | 280 | 64% / 68% | 63% / 71% | 60% / 65% | 64% / 69% | 66% / 71% |
| automatic + private first owner | 2 | 418 | 66% / 69% | 64% / 69% | 64% / 70% | 70% / 76% | 65% / 70% |
| diesel + 150 hp | 2 | 343 | 60% / 63% | 61% / 67% | 62% / 66% | 62% / 67% | 64% / 68% |
| automatic + BMW + 200 hp | 3 | 451 | 75% / 78% | 74% / 80% | 75% / 79% | 70% / 75% | 68% / 72% |
| petrol + manual + 100 hp | 3 | 408 | 50% / 54% | 48% / 55% | 49% / 54% | 42% / 48% | 35% / 40% |
| automatic + private first owner + Toyota | 3 | 474 | 65% / 70% | 64% / 71% | 63% / 69% | 58% / 64% | 50% / 55% |
| diesel + 150 hp + Ford | 3 | 460 | 55% / 59% | 60% / 66% | 58% / 63% | 52% / 57% | 49% / 54% |
| automatic + BMW + 200 hp + black | 4 | 471 | 74% / 78% | 75% / 80% | 73% / 78% | 68% / 73% | 60% / 64% |
| petrol + manual + 100 hp + Honda | 4 | 474 | 42% / 47% | 42% / 49% | 42% / 48% | 32% / 38% | 27% / 31% |
| automatic + private first owner + Toyota + white | 4 | 474 | 65% / 71% | 65% / 72% | 62% / 68% | 55% / 60% | 42% / 47% |
| diesel + 150 hp + Ford + ex-lease | 4 | 467 | 51% / 54% | 55% / 62% | 54% / 60% | 46% / 51% | 37% / 42% |
| **mean, 1 requirement** | 1 | | 80% / 85% | 82% / 88% | 83% / 89% | 81% / 87% | 83% / 89% |
| **mean, 2 requirements** | 2 | | 63% / 66% | 63% / 69% | 63% / 68% | 64% / 69% | 63% / 68% |
| **mean, 3 requirements** | 3 | | 61% / 65% | 62% / 68% | 61% / 66% | 55% / 61% | 50% / 55% |
| **mean, 4 requirements** | 4 | | 58% / 63% | 59% / 65% | 58% / 63% | 50% / 56% | 41% / 46% |

The pair that moved the most in BT-full: petrol + manual + 100 hp + Honda, P(BMW / silver / diesel / automatic / private first owner / 200 hp over Ford / blue / petrol / manual / private third owner / 100 hp) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars qwen-72`.
