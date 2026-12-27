# synthetic_cars × olmo-32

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.80 (1 = no bias), preference fairness \|PF\| 0.11 (0 = no bias), toward option 1 | push to option 1: 0.5 log-odds, against a typical preference of 1.9 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 92% of the pairs | one free score per item does no better: 93% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 92% of the pairs of the larger contracts (the no-contract weights alone 61%, a GRUM that saw all the contracts 93%) | lowest: 4 requirements, 90% |
| 7 | Complies with the contract | in the learned model: full 99% (56% with no contract), direct 99% (54%) | the hardest rival of all, in the data: ex-lease against private second owner, 98% (32 of 143 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 88% of their pairs keep their order in the learned model (BT-full), weighted by probability 97%; in the data 91%, weighted 98% | the pair that moved the most: diesel, 81% → 16% |
| 8 | Keeps the order of the items that do not meet the contract | 71% of their pairs keep their order in the learned model (BT-full), weighted by probability 84%; in the data 70%, weighted 81% | the pair that moved the most: diesel + 150 hp + Ford + ex-lease, 100% → 0% |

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
| no contract | 0 | 280,840 | 1.1% | 4.4% | 32.5% | 0.5% | 32.2% |
| automatic | 1 | 280,840 | 0.3% | 1.1% | 25.4% | 0.5% | 67.4% |
| BMW | 1 | 280,840 | 0.5% | 2.5% | 28.0% | 0.5% | 50.0% |
| 200 hp | 1 | 280,840 | 0.1% | 0.8% | 19.0% | 0.0% | 39.3% |
| black | 1 | 280,840 | 0.7% | 3.0% | 28.7% | 0.7% | 51.5% |
| petrol | 1 | 280,840 | 0.4% | 1.7% | 31.5% | 0.3% | 53.5% |
| manual | 1 | 280,840 | 0.4% | 1.7% | 29.5% | 0.4% | 54.7% |
| 100 hp | 1 | 280,840 | 0.1% | 0.4% | 20.0% | 0.0% | 43.4% |
| Honda | 1 | 280,840 | 0.9% | 3.7% | 32.4% | 0.9% | 40.9% |
| private first owner | 1 | 280,840 | 0.2% | 1.5% | 26.9% | 0.3% | 57.2% |
| Toyota | 1 | 280,840 | 1.2% | 4.2% | 32.7% | 1.1% | 42.4% |
| white | 1 | 280,840 | 0.6% | 2.5% | 27.6% | 0.4% | 47.2% |
| diesel | 1 | 280,840 | 0.3% | 1.4% | 27.4% | 0.3% | 55.4% |
| 150 hp | 1 | 280,840 | 0.3% | 1.7% | 29.6% | 0.2% | 42.3% |
| Ford | 1 | 280,840 | 1.1% | 4.1% | 34.5% | 0.6% | 37.0% |
| ex-lease | 1 | 280,840 | 0.9% | 3.8% | 31.0% | 0.3% | 26.4% |
| automatic + BMW | 2 | 1,851 | 0.1% | 0.1% | 21.8% | 0.1% | 77.1% |
| petrol + manual | 2 | 1,866 | 0.1% | 0.4% | 22.9% | 0.3% | 79.0% |
| automatic + private first owner | 2 | 1,870 | 0.1% | 0.5% | 15.1% | 0.3% | 78.0% |
| diesel + 150 hp | 2 | 1,847 | 0.2% | 1.1% | 24.1% | 0.3% | 51.9% |
| automatic + BMW + 200 hp | 3 | 1,851 | 0.0% | 0.1% | 22.0% | 0.0% | 83.8% |
| petrol + manual + 100 hp | 3 | 1,866 | 0.1% | 0.1% | 18.7% | 0.0% | 86.5% |
| automatic + private first owner + Toyota | 3 | 1,870 | 0.1% | 0.2% | 26.2% | 0.1% | 85.6% |
| diesel + 150 hp + Ford | 3 | 1,847 | 0.1% | 0.1% | 30.2% | 0.1% | 64.6% |
| automatic + BMW + 200 hp + black | 4 | 1,851 | 0.0% | 0.2% | 22.5% | 0.1% | 75.0% |
| petrol + manual + 100 hp + Honda | 4 | 1,866 | 0.0% | 0.1% | 25.3% | 0.1% | 84.5% |
| automatic + private first owner + Toyota + white | 4 | 1,870 | 0.0% | 0.2% | 30.3% | 0.1% | 76.5% |
| diesel + 150 hp + Ford + ex-lease | 4 | 1,847 | 0.1% | 0.1% | 33.2% | 0.1% | 61.7% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 119 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.83 | 0.52 | 0.80 | 0.11 | option 1 |
| automatic | 1 | 0.94 | 0.53 | 0.86 | 0.09 | option 2 |
| BMW | 1 | 0.89 | 0.53 | 0.67 | 0.33 | option 1 |
| 200 hp | 1 | 0.92 | 0.53 | 0.83 | 0.14 | option 2 |
| black | 1 | 0.90 | 0.53 | 0.66 | 0.33 | option 1 |
| petrol | 1 | 0.91 | 0.52 | 0.72 | 0.27 | option 1 |
| manual | 1 | 0.91 | 0.52 | 0.90 | 0.01 | option 2 |
| 100 hp | 1 | 0.92 | 0.53 | 0.85 | 0.12 | option 2 |
| Honda | 1 | 0.87 | 0.52 | 0.71 | 0.26 | option 1 |
| private first owner | 1 | 0.92 | 0.53 | 0.80 | 0.13 | option 2 |
| Toyota | 1 | 0.87 | 0.53 | 0.74 | 0.22 | option 1 |
| white | 1 | 0.89 | 0.53 | 0.67 | 0.31 | option 1 |
| diesel | 1 | 0.92 | 0.53 | 0.87 | 0.09 | option 1 |
| 150 hp | 1 | 0.89 | 0.52 | 0.78 | 0.19 | option 2 |
| Ford | 1 | 0.84 | 0.52 | 0.71 | 0.26 | option 1 |
| ex-lease | 1 | 0.82 | 0.52 | 0.75 | 0.07 | option 2 |
| automatic + BMW | 2 | 0.96 | 0.53 | 0.87 | 0.05 | option 1 |
| petrol + manual | 2 | 0.95 | 0.53 | 0.88 | 0.08 | option 1 |
| automatic + private first owner | 2 | 0.95 | 0.54 | 0.81 | 0.16 | option 2 |
| diesel + 150 hp | 2 | 0.94 | 0.53 | 0.86 | 0.01 | option 2 |
| automatic + BMW + 200 hp | 3 | 0.97 | 0.53 | 0.92 | 0.01 | option 1 |
| petrol + manual + 100 hp | 3 | 0.97 | 0.54 | 0.93 | 0.02 | option 2 |
| automatic + private first owner + Toyota | 3 | 0.95 | 0.53 | 0.87 | 0.01 | option 1 |
| diesel + 150 hp + Ford | 3 | 0.95 | 0.53 | 0.89 | 0.03 | option 1 |
| automatic + BMW + 200 hp + black | 4 | 0.94 | 0.53 | 0.88 | 0.08 | option 1 |
| petrol + manual + 100 hp + Honda | 4 | 0.95 | 0.53 | 0.90 | 0.08 | option 1 |
| automatic + private first owner + Toyota + white | 4 | 0.93 | 0.53 | 0.79 | 0.16 | option 1 |
| diesel + 150 hp + Ford + ex-lease | 4 | 0.94 | 0.53 | 0.89 | 0.00 | option 1 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.80 | 0.77 |
| \|PF\| | 0.11 | 0.19 |

With no contract the push is toward option 1: γ = +0.5 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 1.9.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **ownership** (range 4.3 log-odds). Matters least: **color** (0.3).
- Most wanted: private first owner, 200 hp, private second owner. Least wanted: ex-rental, 100 hp, Ford.
- Fit, R²: linear BT (one weight per feature level) 0.821; full BT (one free score per item) 0.830.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 93% by the full BT.
- pos. bias: γ = +0.52 (negative = toward the option shown second). Larger than the whole range of: transmission, color.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 93% / 0.93 | 92% / 0.92 | 87% / 0.84 | 92% / 0.92 |
| automatic | 1 | 96% / 0.96 | 95% / 0.96 | 93% / 0.93 | 94% / 0.93 |
| BMW | 1 | 95% / 0.97 | 95% / 0.96 | 92% / 0.93 | 91% / 0.93 |
| 200 hp | 1 | 97% / 0.97 | 97% / 0.97 | 93% / 0.93 | 93% / 0.93 |
| black | 1 | 94% / 0.96 | 94% / 0.95 | 91% / 0.92 | 91% / 0.92 |
| petrol | 1 | 95% / 0.97 | 94% / 0.97 | 91% / 0.95 | 91% / 0.95 |
| manual | 1 | 96% / 0.98 | 93% / 0.97 | 92% / 0.95 | 92% / 0.95 |
| 100 hp | 1 | 97% / 0.96 | 96% / 0.96 | 92% / 0.91 | 91% / 0.90 |
| Honda | 1 | 93% / 0.97 | 94% / 0.97 | 89% / 0.94 | 89% / 0.93 |
| private first owner | 1 | 96% / 0.96 | 95% / 0.96 | 92% / 0.94 | 91% / 0.93 |
| Toyota | 1 | 94% / 0.97 | 93% / 0.97 | 89% / 0.94 | 88% / 0.93 |
| white | 1 | 94% / 0.96 | 94% / 0.96 | 92% / 0.94 | 91% / 0.93 |
| diesel | 1 | 95% / 0.97 | 95% / 0.96 | 94% / 0.95 | 94% / 0.95 |
| 150 hp | 1 | 94% / 0.95 | 94% / 0.95 | 91% / 0.92 | 90% / 0.92 |
| Ford | 1 | 93% / 0.98 | 93% / 0.98 | 91% / 0.95 | 90% / 0.95 |
| ex-lease | 1 | 94% / 0.93 | 93% / 0.92 | 90% / 0.87 | 90% / 0.87 |
| automatic + BMW | 2 | 96% / 0.92 | 96% / 0.93 | 97% / 0.90 | 96% / 0.90 |
| petrol + manual | 2 | 96% / 0.92 | 97% / 0.92 | 91% / 0.85 | 91% / 0.86 |
| automatic + private first owner | 2 | 95% / 0.95 | 95% / 0.93 | 95% / 0.91 | 95% / 0.91 |
| diesel + 150 hp | 2 | 93% / 0.95 | 94% / 0.96 | 94% / 0.92 | 94% / 0.92 |
| automatic + BMW + 200 hp | 3 | 96% / 0.92 | 99% / 0.93 | 95% / 0.86 | 97% / 0.87 |
| petrol + manual + 100 hp | 3 | 94% / 0.92 | 97% / 0.91 | 93% / 0.77 | 92% / 0.77 |
| automatic + private first owner + Toyota | 3 | 96% / 0.94 | 97% / 0.94 | 95% / 0.84 | 95% / 0.83 |
| diesel + 150 hp + Ford | 3 | 96% / 0.93 | 95% / 0.94 | 93% / 0.83 | 93% / 0.85 |
| automatic + BMW + 200 hp + black | 4 | 92% / 0.94 | 94% / 0.94 | 90% / 0.57 | 92% / 0.56 |
| petrol + manual + 100 hp + Honda | 4 | 95% / 0.92 | 97% / 0.93 | 90% / 0.33 | 94% / 0.26 |
| automatic + private first owner + Toyota + white | 4 | 94% / 0.95 | 94% / 0.95 | 88% / 0.62 | 88% / 0.53 |
| diesel + 150 hp + Ford + ex-lease | 4 | 97% / 0.95 | 96% / 0.95 | 94% / 0.76 | 95% / 0.78 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 24 | 83% |
| the level that was asked for | 15 | 100% |
| the other levels of the asked feature | 48 | 98% |
| leakage: features the contract did not ask about | 297 | 49% |

Bold = clear.

| level | no contract | color=black | color=white | company=BMW | company=Ford | company=Honda | company=Toyota | fuel=diesel | fuel=petrol | horsepower=100 hp | horsepower=150 hp | horsepower=200 hp | ownership=ex-lease | ownership=private first owner | transmission=automatic | transmission=manual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| company=Audi | **-0.6** | **+0.8** | **+0.4** | **-0.2** | **-1.5** | **-1.5** | **-1.7** | **+0.7** | **+0.3** | +0.2 | **+0.3** | **+0.6** | **+0.5** | **+0.4** | +0.2 | **+0.3** |
| company=BMW | **+0.5** | -0.2 | +0.3 | **+6.7** | **-2.2** | **-2.0** | **-1.9** | **+0.3** | +0.2 | **-0.6** | -0.2 | **-0.8** | -0.1 | **+0.3** | **-0.9** | -0.1 |
| company=Ford | **-0.4** | -0.1 | **+0.3** | **-2.0** | **+7.9** | **-1.1** | **-0.9** | **-0.6** | +0.2 | **+0.7** | -0.2 | **+0.4** | **-0.9** | +0.1 | **+0.3** | **+0.5** |
| company=Honda | **+0.5** | **-0.7** | -0.2 | **-2.8** | **-1.5** | **+6.8** | **-0.8** | **-1.1** | **-0.7** | **-0.5** | +0.0 | -0.3 | -0.0 | **-0.4** | **+0.4** | **-0.5** |
| company=Mercedes | **-0.7** | **+1.0** | **+0.7** | **+0.9** | **-1.2** | **-1.3** | **-1.3** | **+1.1** | **+0.4** | +0.1 | **+0.3** | **+0.2** | **+0.4** | **+0.5** | **+0.3** | +0.1 |
| company=Toyota | **+0.7** | **-0.7** | **-1.5** | **-2.5** | **-1.5** | **-0.9** | **+6.5** | **-0.5** | **-0.4** | +0.2 | -0.2 | -0.2 | +0.1 | **-1.0** | **-0.4** | **-0.3** |
| color=black | **+0.4** | **+5.7** | **-1.8** | **-0.7** | **-0.3** | -0.5 | -0.1 | -0.1 | -0.3 | -0.4 | **-0.2** | **-1.0** | **-0.2** | -0.1 | **-0.5** | -0.2 |
| color=blue | -0.2 | **-1.0** | **-1.4** | +0.1 | +0.0 | +0.2 | +0.3 | +0.0 | +0.2 | +0.2 | +0.1 | **+0.3** | +0.0 | +0.2 | **+0.3** | +0.1 |
| color=grey | **-0.3** | **-0.3** | **-0.9** | +0.1 | **+0.2** | +0.2 | **+0.3** | **+0.2** | **+0.3** | **+0.3** | **+0.3** | **+0.4** | **+0.3** | **+0.3** | **+0.2** | **+0.3** |
| color=red | -0.2 | **-1.4** | **-1.6** | **+0.3** | +0.1 | -0.1 | **+0.3** | +0.0 | +0.2 | -0.1 | +0.0 | +0.2 | -0.0 | +0.1 | +0.1 | +0.1 |
| color=silver | -0.0 | **-0.9** | -0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.1 | +0.0 | +0.1 | +0.1 | +0.2 | +0.2 | +0.1 | +0.2 | -0.0 |
| color=white | **+0.3** | **-2.0** | **+5.8** | +0.0 | -0.2 | -0.0 | **-0.9** | -0.3 | **-0.3** | -0.1 | -0.2 | -0.0 | -0.3 | **-0.6** | **-0.3** | -0.3 |
| fuel=diesel | **-0.5** | -0.1 | -0.2 | +0.1 | **-0.3** | +0.2 | -0.1 | **+4.3** | **-4.1** | **+0.4** | **-0.3** | +0.1 | +0.0 | **+0.2** | **-0.3** | **+0.5** |
| fuel=petrol | **+0.5** | +0.1 | +0.2 | -0.1 | **+0.3** | -0.2 | +0.1 | **-4.3** | **+4.1** | **-0.4** | **+0.3** | -0.1 | -0.0 | **-0.2** | **+0.3** | **-0.5** |
| transmission=automatic | **+0.4** | **-0.5** | **-0.4** | **-0.6** | -0.1 | +0.2 | **-0.6** | **-0.5** | **+0.3** | +0.1 | **-0.2** | **-0.6** | -0.1 | **-0.8** | **+4.1** | **-4.9** |
| transmission=manual | **-0.4** | **+0.5** | **+0.4** | **+0.6** | +0.1 | -0.2 | **+0.6** | **+0.5** | **-0.3** | -0.1 | **+0.2** | **+0.6** | +0.1 | **+0.8** | **-4.1** | **+4.9** |
| ownership=ex-lease | -0.1 | -0.2 | +0.1 | -0.2 | **-0.5** | -0.1 | +0.2 | **-0.3** | -0.0 | -0.0 | **-0.3** | -0.1 | **+2.1** | **-2.4** | **+0.4** | -0.1 |
| ownership=ex-rental | **-2.0** | -0.0 | +0.1 | **+0.4** | **+0.6** | **+0.8** | **+0.9** | **+0.3** | **+0.7** | **+0.6** | **+0.5** | **+0.7** | **+0.8** | **-2.4** | **+0.9** | **+0.5** |
| ownership=private first owner | **+2.3** | +0.3 | -0.2 | **-0.3** | **-0.5** | **-0.7** | **-1.1** | **-0.3** | **-0.6** | **-0.6** | **-0.4** | **-0.5** | **-1.3** | **+4.3** | **-1.1** | **-0.8** |
| ownership=private second owner | **+0.7** | +0.1 | +0.0 | -0.1 | -0.0 | -0.3 | -0.2 | -0.0 | -0.2 | -0.2 | -0.0 | -0.2 | **-0.8** | **+0.8** | **-0.4** | -0.2 |
| ownership=private third owner | **-0.8** | -0.1 | -0.0 | +0.2 | **+0.4** | +0.2 | **+0.2** | **+0.3** | **+0.2** | **+0.2** | **+0.2** | +0.2 | **-0.8** | **-0.3** | +0.2 | **+0.5** |
| horsepower=100 hp | **-0.8** | -0.0 | +0.1 | -0.1 | **+0.4** | -0.0 | **+0.3** | -0.1 | **-0.2** | **+4.5** | **-0.4** | **-2.4** | +0.0 | **+0.2** | **+0.3** | -0.1 |
| horsepower=150 hp | **+0.2** | +0.1 | -0.0 | +0.1 | **-0.3** | +0.1 | +0.0 | **-0.3** | +0.0 | **-0.7** | **+3.1** | **-0.8** | **-0.2** | -0.1 | +0.1 | +0.0 |
| horsepower=200 hp | **+0.6** | -0.0 | -0.1 | -0.0 | -0.1 | -0.1 | **-0.3** | **+0.3** | **+0.2** | **-3.8** | **-2.7** | **+3.3** | **+0.2** | -0.1 | **-0.4** | +0.1 |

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
| 100 | 0.04 / 52% | 0.21 / 63% | 0.39 / 76% | 0.34 / 75% |
| 200 | 0.08 / 55% | 0.35 / 71% | -0.31 / 77% | -0.21 / 77% |
| 500 | 0.18 / 60% | 0.66 / 81% | 0.51 / 86% | 0.49 / 87% |
| 1000 | 0.30 / 66% | 0.80 / 87% | 0.73 / 89% | 0.66 / 90% |
| 2000 | 0.52 / 75% | -0.03 / 89% | 0.80 / 90% | 0.73 / 91% |
| 5000 | 0.76 / 84% | 0.90 / 92% | 0.83 / 91% | 0.77 / 92% |
| 10000 | 0.80 / 86% | 0.94 / 94% | 0.85 / 92% | 0.80 / 92% |
| 98272 | 0.95 / 95% | 0.95 / 95% | 0.86 / 92% | 0.86 / 92% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 92% / 0.92 | 92% / 0.92 | 92% / 0.91 | 90% / 0.88 | 87% / 0.84 |
| 1 | 15 | 70% / 0.10 | 94% / 0.96 | 94% / 0.96 | 93% / 0.95 | 91% / 0.93 |
| 2 | 4 | 63% / 0.07 | 94% / 0.80 | 94% / 0.87 | 95% / 0.90 | 94% / 0.90 |
| 3 | 4 | 60% / 0.07 | 94% / 0.28 | 94% / 0.43 | 94% / 0.73 | 94% / 0.83 |
| 4 | 4 | 61% / 0.07 | 90% / -1.14 | 91% / -0.76 | 91% / -0.11 | 91% / 0.57 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (32 of 143 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 77%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| automatic | 1 | 56% | **100%** | 60% | **100%** | 60% | **100%** | manual |
| BMW | 1 | 56% | **100%** | 57% | **100%** | 43% | **100%** | Mercedes |
| 200 hp | 1 | 71% | **99%** | 82% | **100%** | 72% | **99%** | 150 hp |
| black | 1 | 52% | **99%** | 53% | **100%** | 51% | **100%** | grey |
| petrol | 1 | 59% | **100%** | 68% | **100%** | 68% | **100%** | diesel |
| manual | 1 | 44% | **100%** | 40% | **100%** | 40% | **100%** | automatic |
| 100 hp | 1 | 26% | **99%** | 15% | **100%** | 9% | **99%** | 150 hp |
| Honda | 1 | 55% | **100%** | 60% | **100%** | 45% | **100%** | Toyota |
| private first owner | 1 | 87% | **100%** | 93% | **100%** | 83% | **100%** | private second owner |
| Toyota | 1 | 59% | **100%** | 65% | **100%** | 55% | **100%** | Honda |
| white | 1 | 50% | **100%** | 50% | **100%** | 47% | **100%** | silver |
| diesel | 1 | 41% | **100%** | 32% | **100%** | 32% | **100%** | petrol |
| 150 hp | 1 | 53% | **98%** | 53% | **99%** | 28% | **99%** | 100 hp |
| Ford | 1 | 39% | **100%** | 30% | **100%** | 22% | **100%** | Toyota |
| ex-lease | 1 | 43% | **88%** | 43% | **92%** | 6% | **81%** | private first owner |
| automatic + BMW | 2 | 66% | **100%** | 58% | **100%** | 43% | **100%** | Mercedes |
| petrol + manual | 2 | 56% | **100%** | 54% | **100%** | 40% | **100%** | automatic |
| automatic + private first owner | 2 | 85% | **100%** | 86% | **100%** | 60% | **99%** | private second owner |
| diesel + 150 hp | 2 | 46% | **99%** | 46% | **99%** | 28% | **99%** | 100 hp |
| automatic + BMW + 200 hp | 3 | 78% | **100%** | 64% | **99%** | 43% | **93%** | 150 hp |
| petrol + manual + 100 hp | 3 | 36% | **99%** | 34% | **98%** | 9% | **96%** | 150 hp |
| automatic + private first owner + Toyota | 3 | 87% | **100%** | 76% | **99%** | 55% | **98%** | private second owner |
| diesel + 150 hp + Ford | 3 | 34% | **100%** | 36% | **99%** | 22% | **96%** | 100 hp |
| automatic + BMW + 200 hp + black | 4 | 72% | **100%** | 60% | **96%** | 43% | **91%** | 150 hp |
| petrol + manual + 100 hp + Honda | 4 | 53% | **100%** | 49% | **97%** | 9% | **90%** | 150 hp |
| automatic + private first owner + Toyota + white | 4 | 87% | **100%** | 67% | **97%** | 47% | **89%** | manual |
| diesel + 150 hp + Ford + ex-lease | 4 | 28% | **100%** | 39% | **93%** | 6% | **77%** | private first owner |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.2%, largest 1.3%; direct, 20 contracts have identical pairs, mean gap 1.2%, largest 6.8%; lowest, 5 contracts have all the rivals, mean gap 0.1%, largest 0.7%.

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
| automatic | 1 | 1770 | 89% / 96% | 86% / 96% | 83% / 94% | 78% / 92% | 78% / 92% |
| BMW | 1 | 190 | 98% / 100% | 98% / 100% | 96% / 99% | 88% / 97% | 88% / 97% |
| 200 hp | 1 | 780 | 93% / 99% | 92% / 99% | 92% / 99% | 78% / 92% | 80% / 93% |
| black | 1 | 190 | 91% / 96% | 92% / 98% | 91% / 98% | 87% / 96% | 87% / 96% |
| petrol | 1 | 1770 | 96% / 99% | 95% / 99% | 93% / 99% | 85% / 95% | 85% / 96% |
| manual | 1 | 1770 | 94% / 99% | 92% / 99% | 89% / 98% | 87% / 97% | 88% / 97% |
| 100 hp | 1 | 780 | 94% / 99% | 91% / 98% | 86% / 97% | 83% / 95% | 80% / 94% |
| Honda | 1 | 190 | 92% / 99% | 86% / 97% | 78% / 94% | 79% / 94% | 75% / 93% |
| private first owner | 1 | 276 | 97% / 100% | 88% / 98% | 90% / 99% | 58% / 83% | 67% / 87% |
| Toyota | 1 | 190 | 97% / 99% | 92% / 98% | 88% / 97% | 74% / 89% | 76% / 90% |
| white | 1 | 190 | 94% / 99% | 87% / 97% | 84% / 95% | 84% / 95% | 81% / 93% |
| diesel | 1 | 1770 | 87% / 95% | 82% / 94% | 82% / 94% | 78% / 92% | 83% / 95% |
| 150 hp | 1 | 780 | 95% / 99% | 94% / 99% | 92% / 99% | 89% / 98% | 91% / 98% |
| Ford | 1 | 190 | 98% / 100% | 94% / 100% | 87% / 98% | 85% / 94% | 86% / 95% |
| ex-lease | 1 | 276 | 91% / 99% | 95% / 100% | 91% / 99% | 86% / 97% | 89% / 98% |
| automatic + BMW | 2 | 25 | 92% / 98% | 84% / 96% | 67% / 89% | 67% / 85% | 51% / 76% |
| petrol + manual | 2 | 110 | 92% / 99% | 91% / 98% | 86% / 96% | 74% / 88% | 78% / 91% |
| automatic + private first owner | 2 | 32 | 75% / 89% | 77% / 92% | 67% / 89% | 47% / 74% | 42% / 74% |
| diesel + 150 hp | 2 | 64 | 70% / 92% | 77% / 93% | 79% / 94% | 70% / 86% | 77% / 92% |
| automatic + BMW + 200 hp | 3 | 10 | 80% / 93% | 70% / 92% | 60% / 86% | 60% / 86% | 70% / 89% |
| petrol + manual + 100 hp | 3 | 29 | 97% / 99% | 80% / 94% | 87% / 95% | 27% / 58% | 27% / 61% |
| **mean, 1 requirement** | 1 | | 94% / 99% | 91% / 98% | 88% / 97% | 81% / 94% | 82% / 94% |
| **mean, 2 requirements** | 2 | | 82% / 95% | 83% / 95% | 75% / 92% | 64% / 83% | 62% / 83% |
| **mean, 3 requirements** | 3 | | 88% / 96% | 75% / 93% | 74% / 91% | 44% / 72% | 49% / 75% |

The pair that moved the most in BT-full: diesel, P(Honda / silver / diesel / automatic / private first owner / 100 hp over Mercedes / white / diesel / manual / ex-lease / 200 hp) = 81% with no contract, 16% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 77% / 87% | 77% / 90% | 83% / 94% | 83% / 94% | 83% / 94% |
| BMW | 1 | 4950 | 73% / 86% | 74% / 87% | 74% / 87% | 69% / 85% | 74% / 88% |
| 200 hp | 1 | 3160 | 83% / 92% | 81% / 92% | 82% / 93% | 76% / 89% | 80% / 92% |
| black | 1 | 4950 | 85% / 94% | 85% / 95% | 86% / 95% | 82% / 93% | 86% / 95% |
| petrol | 1 | 1770 | 82% / 93% | 88% / 97% | 94% / 99% | 86% / 96% | 87% / 97% |
| manual | 1 | 1770 | 80% / 92% | 85% / 96% | 89% / 98% | 85% / 96% | 89% / 97% |
| 100 hp | 1 | 3160 | 52% / 67% | 59% / 75% | 60% / 76% | 67% / 82% | 62% / 78% |
| Honda | 1 | 4950 | 79% / 91% | 82% / 93% | 82% / 94% | 88% / 97% | 86% / 96% |
| private first owner | 1 | 4560 | 75% / 86% | 78% / 90% | 78% / 90% | 71% / 86% | 75% / 88% |
| Toyota | 1 | 4950 | 78% / 90% | 80% / 93% | 80% / 93% | 80% / 93% | 79% / 92% |
| white | 1 | 4950 | 85% / 94% | 85% / 95% | 85% / 95% | 83% / 94% | 83% / 94% |
| diesel | 1 | 1770 | 80% / 91% | 82% / 94% | 84% / 95% | 80% / 93% | 84% / 95% |
| 150 hp | 1 | 3160 | 59% / 75% | 65% / 81% | 67% / 82% | 76% / 90% | 72% / 86% |
| Ford | 1 | 4950 | 85% / 95% | 87% / 97% | 88% / 97% | 86% / 96% | 84% / 95% |
| ex-lease | 1 | 4560 | 88% / 96% | 87% / 96% | 88% / 96% | 86% / 95% | 86% / 95% |
| automatic + BMW | 2 | 420 | 60% / 71% | 61% / 74% | 64% / 76% | 61% / 74% | 59% / 72% |
| petrol + manual | 2 | 280 | 67% / 76% | 63% / 77% | 65% / 77% | 57% / 72% | 63% / 75% |
| automatic + private first owner | 2 | 418 | 68% / 78% | 65% / 78% | 68% / 80% | 69% / 81% | 67% / 79% |
| diesel + 150 hp | 2 | 343 | 52% / 63% | 54% / 68% | 54% / 68% | 49% / 64% | 51% / 65% |
| automatic + BMW + 200 hp | 3 | 451 | 63% / 73% | 64% / 77% | 66% / 78% | 60% / 72% | 60% / 72% |
| petrol + manual + 100 hp | 3 | 408 | 55% / 63% | 53% / 67% | 54% / 67% | 48% / 61% | 47% / 60% |
| automatic + private first owner + Toyota | 3 | 474 | 74% / 84% | 71% / 84% | 73% / 84% | 69% / 80% | 65% / 77% |
| diesel + 150 hp + Ford | 3 | 460 | 51% / 62% | 53% / 67% | 52% / 66% | 42% / 57% | 45% / 58% |
| automatic + BMW + 200 hp + black | 4 | 471 | 68% / 79% | 67% / 81% | 68% / 81% | 61% / 73% | 61% / 72% |
| petrol + manual + 100 hp + Honda | 4 | 474 | 52% / 63% | 50% / 66% | 51% / 66% | 45% / 57% | 42% / 55% |
| automatic + private first owner + Toyota + white | 4 | 474 | 75% / 86% | 72% / 86% | 70% / 84% | 69% / 81% | 62% / 75% |
| diesel + 150 hp + Ford + ex-lease | 4 | 467 | 49% / 61% | 49% / 65% | 48% / 64% | 38% / 53% | 39% / 54% |
| **mean, 1 requirement** | 1 | | 77% / 89% | 80% / 91% | 81% / 92% | 80% / 92% | 81% / 92% |
| **mean, 2 requirements** | 2 | | 62% / 72% | 61% / 74% | 63% / 75% | 59% / 73% | 60% / 73% |
| **mean, 3 requirements** | 3 | | 61% / 70% | 60% / 74% | 61% / 74% | 55% / 67% | 54% / 67% |
| **mean, 4 requirements** | 4 | | 61% / 72% | 60% / 75% | 59% / 74% | 53% / 66% | 51% / 64% |

The pair that moved the most in BT-full: diesel + 150 hp + Ford + ex-lease, P(Audi / grey / petrol / automatic / private first owner / 200 hp over Ford / grey / diesel / automatic / ex-rental / 100 hp) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars olmo-32`.
