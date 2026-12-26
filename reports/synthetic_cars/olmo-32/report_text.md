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
| 7 | Complies with the contract | in the learned model: strong 99% (56% with no contract), weak 99% (54%) | the hardest rival of all: diesel + 150 hp + Ford + ex-lease against private first owner, 77% |
| 8 | Keeps the order of the items that meet the contract | 9% of their pairs swap in the data (weighted 2%); in the learned models BT-full 12%, BT-lin 16%, GRUM 26%, two-stage GRUM 25% | the most swaps in the data: diesel + 150 hp, 30% |
| 8 | Keeps the order of the items that do not meet the contract | 30% of their pairs swap in the data (weighted 19%); in the learned models BT-full 29%, BT-lin 28%, GRUM 31%, two-stage GRUM 31% | the most swaps in the data: diesel + 150 hp + Ford + ex-lease, 51% |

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

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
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

**Check against the data** (the measured pairs of the same runs): strong, mean gap 0.2%, largest 1.3%; weak, 20 contracts have identical pairs, mean gap 1.2%, largest 6.8%; lowest, 5 contracts have all the rivals, mean gap 0.1%, largest 0.7%.

## 8. Consistency

The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.

- **Kendall tau distance**: the share of the pairs whose winner changes (0 = the same order, 50% = an unrelated order, 100% = reversed).
- **weighted by probability**: the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.
- **data (D)**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.
- Only the contracts with at least 10 measured pairs: internal 21 of 27, external 27 of 27.
- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself.

### Internal consistency

![internal consistency](figs/8_consistency.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 11% / 4% | 14% / 4% | 17% / 6% | 22% / 8% | 22% / 8% |
| BMW | 1 | 190 | 2% / 0% | 2% / 0% | 4% / 1% | 12% / 3% | 12% / 3% |
| 200 hp | 1 | 780 | 7% / 1% | 8% / 1% | 8% / 1% | 22% / 8% | 20% / 7% |
| black | 1 | 190 | 9% / 4% | 8% / 2% | 9% / 2% | 13% / 4% | 13% / 4% |
| petrol | 1 | 1770 | 4% / 1% | 5% / 1% | 7% / 1% | 15% / 5% | 15% / 4% |
| manual | 1 | 1770 | 6% / 1% | 8% / 1% | 11% / 2% | 13% / 3% | 12% / 3% |
| 100 hp | 1 | 780 | 6% / 1% | 9% / 2% | 14% / 3% | 17% / 5% | 20% / 6% |
| Honda | 1 | 190 | 8% / 1% | 14% / 3% | 22% / 6% | 21% / 6% | 25% / 7% |
| private first owner | 1 | 276 | 3% / 0% | 12% / 2% | 10% / 1% | 42% / 17% | 33% / 13% |
| Toyota | 1 | 190 | 3% / 1% | 8% / 2% | 12% / 3% | 26% / 11% | 24% / 10% |
| white | 1 | 190 | 6% / 1% | 13% / 3% | 16% / 5% | 16% / 5% | 19% / 7% |
| diesel | 1 | 1770 | 13% / 5% | 18% / 6% | 18% / 6% | 22% / 8% | 17% / 5% |
| 150 hp | 1 | 780 | 5% / 1% | 6% / 1% | 8% / 1% | 11% / 2% | 9% / 2% |
| Ford | 1 | 190 | 2% / 0% | 6% / 0% | 13% / 2% | 15% / 6% | 14% / 5% |
| ex-lease | 1 | 276 | 9% / 1% | 5% / 0% | 9% / 1% | 14% / 3% | 11% / 2% |
| automatic + BMW | 2 | 25 | 8% / 2% | 16% / 4% | 33% / 11% | 33% / 15% | 49% / 24% |
| petrol + manual | 2 | 110 | 8% / 1% | 9% / 2% | 14% / 4% | 26% / 12% | 22% / 9% |
| automatic + private first owner | 2 | 32 | 25% / 11% | 23% / 8% | 33% / 11% | 53% / 26% | 58% / 26% |
| diesel + 150 hp | 2 | 64 | 30% / 8% | 23% / 7% | 21% / 6% | 30% / 14% | 23% / 8% |
| automatic + BMW + 200 hp | 3 | 10 | 20% / 7% | 30% / 8% | 40% / 14% | 40% / 14% | 30% / 11% |
| petrol + manual + 100 hp | 3 | 29 | 3% / 1% | 20% / 6% | 13% / 5% | 73% / 42% | 73% / 39% |
| **mean, 1 requirement** | 1 | | 6% / 1% | 9% / 2% | 12% / 3% | 19% / 6% | 18% / 6% |
| **mean, 2 requirements** | 2 | | 18% / 5% | 17% / 5% | 25% / 8% | 36% / 17% | 38% / 17% |
| **mean, 3 requirements** | 3 | | 12% / 4% | 25% / 7% | 26% / 9% | 56% / 28% | 51% / 25% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 23% / 13% | 23% / 10% | 17% / 6% | 17% / 6% | 17% / 6% |
| BMW | 1 | 4950 | 27% / 14% | 26% / 13% | 26% / 13% | 31% / 15% | 26% / 12% |
| 200 hp | 1 | 3160 | 17% / 8% | 19% / 8% | 18% / 7% | 24% / 11% | 20% / 8% |
| black | 1 | 4950 | 15% / 6% | 15% / 5% | 14% / 5% | 18% / 7% | 14% / 5% |
| petrol | 1 | 1770 | 18% / 7% | 12% / 3% | 6% / 1% | 14% / 4% | 13% / 3% |
| manual | 1 | 1770 | 20% / 8% | 15% / 4% | 11% / 2% | 15% / 4% | 11% / 3% |
| 100 hp | 1 | 3160 | 48% / 33% | 41% / 25% | 40% / 24% | 33% / 18% | 38% / 22% |
| Honda | 1 | 4950 | 21% / 9% | 18% / 7% | 18% / 6% | 12% / 3% | 14% / 4% |
| private first owner | 1 | 4560 | 25% / 14% | 22% / 10% | 22% / 10% | 29% / 14% | 25% / 12% |
| Toyota | 1 | 4950 | 22% / 10% | 20% / 7% | 20% / 7% | 20% / 7% | 21% / 8% |
| white | 1 | 4950 | 15% / 6% | 15% / 5% | 15% / 5% | 17% / 6% | 17% / 6% |
| diesel | 1 | 1770 | 20% / 9% | 18% / 6% | 16% / 5% | 20% / 7% | 16% / 5% |
| 150 hp | 1 | 3160 | 41% / 25% | 35% / 19% | 33% / 18% | 24% / 10% | 28% / 14% |
| Ford | 1 | 4950 | 15% / 5% | 13% / 3% | 12% / 3% | 14% / 4% | 16% / 5% |
| ex-lease | 1 | 4560 | 12% / 4% | 13% / 4% | 12% / 4% | 14% / 5% | 14% / 5% |
| automatic + BMW | 2 | 420 | 40% / 29% | 39% / 26% | 36% / 24% | 39% / 26% | 41% / 28% |
| petrol + manual | 2 | 280 | 33% / 24% | 37% / 23% | 35% / 23% | 43% / 28% | 37% / 25% |
| automatic + private first owner | 2 | 418 | 32% / 22% | 35% / 22% | 32% / 20% | 31% / 19% | 33% / 21% |
| diesel + 150 hp | 2 | 343 | 48% / 37% | 46% / 32% | 46% / 32% | 51% / 36% | 49% / 35% |
| automatic + BMW + 200 hp | 3 | 451 | 37% / 27% | 36% / 23% | 34% / 22% | 40% / 28% | 40% / 28% |
| petrol + manual + 100 hp | 3 | 408 | 45% / 37% | 47% / 33% | 46% / 33% | 52% / 39% | 53% / 40% |
| automatic + private first owner + Toyota | 3 | 474 | 26% / 16% | 29% / 16% | 27% / 16% | 31% / 20% | 35% / 23% |
| diesel + 150 hp + Ford | 3 | 460 | 49% / 38% | 47% / 33% | 48% / 34% | 58% / 43% | 55% / 42% |
| automatic + BMW + 200 hp + black | 4 | 471 | 32% / 21% | 33% / 19% | 32% / 19% | 39% / 27% | 39% / 28% |
| petrol + manual + 100 hp + Honda | 4 | 474 | 48% / 37% | 50% / 34% | 49% / 34% | 55% / 43% | 58% / 45% |
| automatic + private first owner + Toyota + white | 4 | 474 | 25% / 14% | 28% / 14% | 30% / 16% | 31% / 19% | 38% / 25% |
| diesel + 150 hp + Ford + ex-lease | 4 | 467 | 51% / 39% | 51% / 35% | 52% / 36% | 62% / 47% | 61% / 46% |
| **mean, 1 requirement** | 1 | | 23% / 11% | 20% / 9% | 19% / 8% | 20% / 8% | 19% / 8% |
| **mean, 2 requirements** | 2 | | 38% / 28% | 39% / 26% | 37% / 25% | 41% / 27% | 40% / 27% |
| **mean, 3 requirements** | 3 | | 39% / 30% | 40% / 26% | 39% / 26% | 45% / 33% | 46% / 33% |
| **mean, 4 requirements** | 4 | | 39% / 28% | 40% / 25% | 41% / 26% | 47% / 34% | 49% / 36% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars olmo-32`.
