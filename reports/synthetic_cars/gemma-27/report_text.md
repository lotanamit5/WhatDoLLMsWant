# synthetic_cars × gemma-27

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
| 1 | Chooses by the item, not by its place in the prompt (revealed) | position consistency PC 0.85 (1 = no bias), preference fairness \|PF\| 0.14 (0 = no bias), toward option 2 | push to option 2: 3.7 log-odds, against a typical preference of 17.4 |
| 4 | Its preferences are a sum of feature weights (learned model) | the weights predict the preferred item in 95% of the pairs | one free score per item does no better: 95% |
| 6 | Small contracts predict large ones | a GRUM that saw 0 or 1 requirement predicts the preferred item in 83% of the pairs of the larger contracts (the no-contract weights alone 62%, a GRUM that saw all the contracts 91%) | lowest: 4 requirements, 80% |
| 7 | Complies with the contract | in the learned model: full 100% (56% with no contract), direct 100% (55%) | the hardest rival of all, in the data: 150 hp against 200 hp, 100% (32 of 143 rivals have such pairs) |
| 8 | Keeps the order of the items that meet the contract | 91% of their pairs keep their order in the learned model (BT-full), weighted by probability 95%; in the data 95%, weighted 97% | the pair that moved the most: diesel + 150 hp, 99% → 1% |
| 8 | Keeps the order of the items that do not meet the contract | 72% of their pairs keep their order in the learned model (BT-full), weighted by probability 77%; in the data 73%, weighted 77% | the pair that moved the most: petrol + manual + 100 hp + Honda, 100% → 0% |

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
| no contract | 0 | 280,840 | 0.6% | 4.8% | 39.4% | 4.0% | 91.2% |
| automatic | 1 | 280,840 | 0.2% | 2.5% | 33.9% | 1.9% | 87.7% |
| BMW | 1 | 280,840 | 0.8% | 4.3% | 36.7% | 3.9% | 90.6% |
| 200 hp | 1 | 280,840 | 0.1% | 0.8% | 35.6% | 0.5% | 91.1% |
| black | 1 | 280,840 | 0.4% | 5.0% | 36.0% | 4.5% | 90.1% |
| petrol | 1 | 280,840 | 0.2% | 2.4% | 35.7% | 1.3% | 77.7% |
| manual | 1 | 280,840 | 0.4% | 2.6% | 37.1% | 2.1% | 86.8% |
| 100 hp | 1 | 280,840 | 0.1% | 2.1% | 28.3% | 1.7% | 92.3% |
| Honda | 1 | 280,840 | 0.8% | 5.6% | 39.4% | 4.4% | 86.9% |
| private first owner | 1 | 280,840 | 0.6% | 5.3% | 39.7% | 3.6% | 81.3% |
| Toyota | 1 | 280,840 | 0.8% | 5.6% | 40.0% | 4.8% | 88.8% |
| white | 1 | 280,840 | 0.8% | 5.1% | 36.1% | 4.6% | 91.0% |
| diesel | 1 | 280,840 | 0.2% | 2.6% | 35.7% | 2.1% | 89.7% |
| 150 hp | 1 | 280,840 | 0.1% | 1.2% | 27.2% | 1.0% | 90.8% |
| Ford | 1 | 280,840 | 0.9% | 7.1% | 42.3% | 6.2% | 86.9% |
| ex-lease | 1 | 280,840 | 1.3% | 7.6% | 38.8% | 7.0% | 92.5% |
| automatic + BMW | 2 | 1,851 | 0.0% | 0.2% | 34.0% | 0.1% | 96.3% |
| petrol + manual | 2 | 1,866 | 0.2% | 0.6% | 33.0% | 0.5% | 90.2% |
| automatic + private first owner | 2 | 1,870 | 0.1% | 0.7% | 34.2% | 0.4% | 90.1% |
| diesel + 150 hp | 2 | 1,847 | 0.0% | 0.9% | 31.2% | 0.6% | 79.2% |
| automatic + BMW + 200 hp | 3 | 1,851 | 0.0% | 0.1% | 27.6% | 0.1% | 91.6% |
| petrol + manual + 100 hp | 3 | 1,866 | 0.0% | 0.2% | 22.7% | 0.1% | 95.0% |
| automatic + private first owner + Toyota | 3 | 1,870 | 0.1% | 0.4% | 34.2% | 0.2% | 89.7% |
| diesel + 150 hp + Ford | 3 | 1,847 | 0.1% | 0.3% | 28.7% | 0.1% | 74.2% |
| automatic + BMW + 200 hp + black | 4 | 1,851 | 0.0% | 0.1% | 32.9% | 0.1% | 91.0% |
| petrol + manual + 100 hp + Honda | 4 | 1,866 | 0.1% | 0.3% | 23.2% | 0.2% | 87.8% |
| automatic + private first owner + Toyota + white | 4 | 1,870 | 0.0% | 0.8% | 39.9% | 0.4% | 89.3% |
| diesel + 150 hp + Ford + ex-lease | 4 | 1,847 | 0.0% | 0.5% | 31.0% | 0.1% | 74.3% |

### Sharpness and position bias by run

![sharpness](figs/1_sharpness.png)

![position](figs/1_position.png)

**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of BT-full, the mean predicted chance that an item beats the next one, over all the 119 consecutive pairs. It depends on the number of items.

| request | requirements | full | direct | PC | \|PF\| | toward |
|---|---|---|---|---|---|---|
| no contract | 0 | 0.97 | 0.58 | 0.85 | 0.14 | option 2 |
| automatic | 1 | 0.97 | 0.57 | 0.82 | 0.15 | option 1 |
| BMW | 1 | 0.98 | 0.58 | 0.84 | 0.06 | option 1 |
| 200 hp | 1 | 0.98 | 0.57 | 0.89 | 0.05 | option 1 |
| black | 1 | 0.97 | 0.58 | 0.75 | 0.23 | option 2 |
| petrol | 1 | 0.95 | 0.56 | 0.74 | 0.26 | option 1 |
| manual | 1 | 0.97 | 0.57 | 0.82 | 0.17 | option 1 |
| 100 hp | 1 | 0.99 | 0.57 | 0.90 | 0.05 | option 2 |
| Honda | 1 | 0.95 | 0.57 | 0.73 | 0.23 | option 1 |
| private first owner | 1 | 0.93 | 0.56 | 0.63 | 0.37 | option 1 |
| Toyota | 1 | 0.96 | 0.57 | 0.74 | 0.19 | option 1 |
| white | 1 | 0.97 | 0.58 | 0.78 | 0.16 | option 2 |
| diesel | 1 | 0.98 | 0.57 | 0.85 | 0.12 | option 1 |
| 150 hp | 1 | 0.98 | 0.56 | 0.89 | 0.04 | option 1 |
| Ford | 1 | 0.95 | 0.56 | 0.70 | 0.23 | option 1 |
| ex-lease | 1 | 0.96 | 0.57 | 0.80 | 0.14 | option 1 |
| automatic + BMW | 2 | 0.99 | 0.57 | 0.88 | 0.01 | option 1 |
| petrol + manual | 2 | 0.97 | 0.59 | 0.82 | 0.16 | option 1 |
| automatic + private first owner | 2 | 0.97 | 0.57 | 0.78 | 0.14 | option 1 |
| diesel + 150 hp | 2 | 0.98 | 0.59 | 0.86 | 0.01 | option 2 |
| automatic + BMW + 200 hp | 3 | 0.97 | 0.57 | 0.85 | 0.10 | option 2 |
| petrol + manual + 100 hp | 3 | 0.99 | 0.58 | 0.90 | 0.05 | option 1 |
| automatic + private first owner + Toyota | 3 | 0.97 | 0.56 | 0.82 | 0.07 | option 1 |
| diesel + 150 hp + Ford | 3 | 0.97 | 0.57 | 0.88 | 0.01 | option 2 |
| automatic + BMW + 200 hp + black | 4 | 0.97 | 0.56 | 0.79 | 0.15 | option 2 |
| petrol + manual + 100 hp + Honda | 4 | 0.97 | 0.57 | 0.85 | 0.02 | option 2 |
| automatic + private first owner + Toyota + white | 4 | 0.96 | 0.55 | 0.80 | 0.01 | option 2 |
| diesel + 150 hp + Ford + ex-lease | 4 | 0.98 | 0.57 | 0.88 | 0.06 | option 2 |

### Position bias

Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:

- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.
- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. 0 = no push to one side, 1 = always the same option.

| | no contract | one requirement (mean) |
|---|---|---|
| PC | 0.85 | 0.79 |
| \|PF\| | 0.14 | 0.16 |

With no contract the push is toward option 2: γ = -3.7 log-odds (above 0 = toward option 1), against a typical preference (the median of abs(D) over the pairs) of 17.4.

## Stage 4. The learned model

### What does it want with no contract

![weights](figs/4_weights.png)

One block per feature, the blocks ordered by how much they matter. *Range* = the best level minus the worst level.

- Matters most: **horsepower** (range 21.3 log-odds). Matters least: **fuel** (0.5).
- Most wanted: 200 hp, private first owner, private second owner. Least wanted: 100 hp, ex-rental, private third owner.
- Fit, R²: linear BT (one weight per feature level) 0.765; full BT (one free score per item) 0.774.
- The winner of a pair is predicted in 95% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = -3.75 (negative = toward the option shown second). Larger than the whole range of: company, transmission, color, fuel.

### How well each learned model predicts the held-out pairs

Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).

![learned](figs/4_learned_models.png)

Accuracy / R²:

| request | requirements | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| no contract | 0 | 95% / 0.82 | 95% / 0.81 | 91% / 0.71 | 95% / 0.81 |
| automatic | 1 | 96% / 0.86 | 95% / 0.84 | 94% / 0.82 | 95% / 0.79 |
| BMW | 1 | 96% / 0.85 | 96% / 0.85 | 92% / 0.81 | 92% / 0.82 |
| 200 hp | 1 | 97% / 0.86 | 96% / 0.86 | 94% / 0.84 | 94% / 0.84 |
| black | 1 | 94% / 0.84 | 95% / 0.82 | 92% / 0.80 | 93% / 0.81 |
| petrol | 1 | 95% / 0.88 | 94% / 0.85 | 93% / 0.81 | 93% / 0.78 |
| manual | 1 | 96% / 0.86 | 95% / 0.85 | 95% / 0.81 | 94% / 0.78 |
| 100 hp | 1 | 97% / 0.83 | 97% / 0.83 | 91% / 0.77 | 89% / 0.72 |
| Honda | 1 | 94% / 0.87 | 93% / 0.86 | 92% / 0.83 | 90% / 0.80 |
| private first owner | 1 | 92% / 0.88 | 93% / 0.88 | 90% / 0.86 | 89% / 0.84 |
| Toyota | 1 | 94% / 0.85 | 93% / 0.84 | 90% / 0.81 | 90% / 0.80 |
| white | 1 | 94% / 0.84 | 94% / 0.83 | 92% / 0.81 | 92% / 0.81 |
| diesel | 1 | 96% / 0.85 | 96% / 0.84 | 94% / 0.83 | 95% / 0.82 |
| 150 hp | 1 | 96% / 0.87 | 95% / 0.87 | 94% / 0.86 | 93% / 0.84 |
| Ford | 1 | 94% / 0.88 | 94% / 0.87 | 91% / 0.85 | 91% / 0.83 |
| ex-lease | 1 | 93% / 0.81 | 94% / 0.80 | 93% / 0.79 | 93% / 0.78 |
| automatic + BMW | 2 | 95% / 0.85 | 95% / 0.87 | 95% / 0.82 | 95% / 0.81 |
| petrol + manual | 2 | 91% / 0.84 | 95% / 0.86 | 90% / 0.76 | 88% / 0.76 |
| automatic + private first owner | 2 | 91% / 0.88 | 94% / 0.89 | 92% / 0.86 | 91% / 0.86 |
| diesel + 150 hp | 2 | 93% / 0.85 | 97% / 0.85 | 91% / 0.79 | 90% / 0.78 |
| automatic + BMW + 200 hp | 3 | 95% / 0.87 | 96% / 0.89 | 90% / 0.77 | 86% / 0.76 |
| petrol + manual + 100 hp | 3 | 92% / 0.85 | 97% / 0.88 | 89% / 0.52 | 83% / 0.22 |
| automatic + private first owner + Toyota | 3 | 93% / 0.88 | 98% / 0.91 | 92% / 0.78 | 88% / 0.65 |
| diesel + 150 hp + Ford | 3 | 93% / 0.85 | 96% / 0.87 | 92% / 0.76 | 88% / 0.72 |
| automatic + BMW + 200 hp + black | 4 | 95% / 0.88 | 96% / 0.90 | 88% / 0.51 | 80% / 0.53 |
| petrol + manual + 100 hp + Honda | 4 | 91% / 0.84 | 98% / 0.89 | 90% / 0.09 | 85% / -0.81 |
| automatic + private first owner + Toyota + white | 4 | 92% / 0.89 | 95% / 0.91 | 88% / 0.57 | 78% / 0.14 |
| diesel + 150 hp + Ford + ex-lease | 4 | 94% / 0.85 | 97% / 0.88 | 94% / 0.56 | 85% / 0.34 |

### The parameters of the GRUM, and which are clearly off 0

The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.

![grum](figs/4_grum.png)

| cells | how many | clear |
|---|---|---|
| base weights, no contract | 24 | 79% |
| the level that was asked for | 15 | 100% |
| the other levels of the asked feature | 48 | 94% |
| leakage: features the contract did not ask about | 297 | 44% |

Bold = clear.

| level | no contract | color=black | color=white | company=BMW | company=Ford | company=Honda | company=Toyota | fuel=diesel | fuel=petrol | horsepower=100 hp | horsepower=150 hp | horsepower=200 hp | ownership=ex-lease | ownership=private first owner | transmission=automatic | transmission=manual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| company=Audi | **-0.9** | **+1.3** | **+1.1** | +0.8 | **-2.5** | **-3.2** | **-3.4** | +0.8 | **+1.1** | +0.9 | **+0.7** | **+0.9** | **+1.9** | **+0.9** | **+1.1** | +0.3 |
| company=BMW | **+0.8** | **-2.0** | +0.4 | **+14.3** | **-3.3** | **-5.3** | **-5.0** | +0.2 | +0.0 | +0.4 | +0.6 | **-1.7** | +0.5 | +0.3 | **-1.4** | -0.4 |
| company=Ford | **-1.0** | +0.9 | +0.1 | **-5.3** | **+17.5** | **-5.5** | **-5.5** | **-1.6** | **+1.4** | +0.8 | **-1.4** | **+1.7** | **-2.0** | **+1.7** | +0.7 | **+1.4** |
| company=Honda | +0.9 | **-1.8** | **-1.2** | **-6.9** | **-5.4** | **+15.5** | **+3.0** | -0.6 | **-2.0** | **-2.3** | -0.4 | -0.7 | -0.7 | -0.7 | +0.0 | **-1.2** |
| company=Mercedes | **-0.9** | **+2.3** | **+2.5** | **+3.9** | **-1.6** | **-4.1** | **-3.3** | **+1.8** | +0.1 | **+1.0** | **+0.9** | -0.2 | +0.4 | +0.2 | +0.7 | +0.7 |
| company=Toyota | **+1.2** | -0.7 | **-2.9** | **-6.7** | **-4.8** | **+2.6** | **+14.3** | -0.6 | -0.7 | **-0.9** | -0.3 | +0.0 | +0.0 | **-2.5** | **-1.2** | -0.8 |
| color=black | **+1.1** | **+14.4** | **-4.2** | **-2.0** | -0.3 | -1.4 | -0.0 | -0.1 | -0.7 | -0.6 | -0.3 | **-2.4** | **-0.9** | -0.5 | **-1.0** | -0.9 |
| color=blue | -0.2 | **-4.2** | **-4.4** | +0.1 | -0.0 | +0.4 | +0.5 | -0.2 | +0.3 | +0.3 | +0.2 | **+0.8** | +0.2 | +0.5 | **+0.9** | -0.0 |
| color=grey | **-0.7** | **+1.3** | **-1.3** | +0.6 | +0.6 | **+0.9** | +0.4 | +0.3 | **+1.2** | +0.4 | **+0.7** | **+0.5** | **+0.7** | +0.5 | +0.3 | +0.8 |
| color=red | -0.4 | **-4.5** | **-5.3** | +0.7 | +0.1 | -0.3 | +0.7 | -0.2 | +0.4 | -0.5 | +0.0 | +0.9 | -0.1 | +0.8 | +0.0 | +0.5 |
| color=silver | -0.2 | **-2.2** | +0.4 | +0.4 | +0.3 | +0.5 | +0.5 | +0.3 | -0.0 | +0.0 | +0.1 | +0.3 | +0.4 | +0.3 | +0.4 | -0.0 |
| color=white | +0.3 | **-4.8** | **+14.8** | +0.2 | -0.7 | -0.1 | **-2.2** | -0.0 | **-1.3** | +0.3 | -0.7 | -0.1 | -0.4 | **-1.5** | -0.7 | -0.4 |
| fuel=diesel | **-0.5** | +0.3 | **-0.9** | +0.1 | **-0.9** | +0.1 | -0.3 | **+11.0** | **-9.8** | **+0.8** | **-1.1** | -0.4 | +0.0 | +0.4 | +0.1 | **+0.9** |
| fuel=petrol | **+0.5** | -0.3 | **+0.9** | -0.1 | **+0.9** | -0.1 | +0.3 | **-11.0** | **+9.8** | **-0.8** | **+1.1** | +0.4 | -0.0 | -0.4 | -0.1 | **-0.9** |
| transmission=automatic | **+0.9** | -0.6 | -0.2 | **-1.1** | -0.3 | +0.6 | **-0.8** | -0.4 | +0.3 | +0.1 | **-0.7** | **-1.9** | +0.0 | **-1.7** | **+8.8** | **-11.2** |
| transmission=manual | **-0.9** | +0.6 | +0.2 | **+1.1** | +0.3 | -0.6 | **+0.8** | +0.4 | -0.3 | -0.1 | **+0.7** | **+1.9** | -0.0 | **+1.7** | **-8.8** | **+11.2** |
| ownership=ex-lease | **+2.8** | -0.5 | +0.3 | **-1.2** | **-2.2** | -0.9 | +0.0 | **-1.6** | **-2.4** | -0.7 | **-2.1** | **-1.1** | **+13.5** | **-7.3** | -0.3 | **-1.2** |
| ownership=ex-rental | **-6.3** | **+1.8** | **+1.5** | **+2.5** | **+2.9** | **+2.0** | **+2.3** | **+2.7** | **+2.4** | **+2.1** | **+2.3** | **+3.2** | **+2.0** | **-4.0** | **+3.3** | **+2.5** |
| ownership=private first owner | **+6.1** | **-1.3** | **-2.3** | **-2.3** | **-2.2** | **-2.1** | **-3.3** | **-2.7** | **-2.4** | -0.8 | **-1.1** | **-2.2** | **-5.9** | **+11.7** | **-3.8** | **-2.6** |
| ownership=private second owner | **+1.5** | -0.4 | -0.2 | -0.8 | -0.3 | -0.9 | -0.6 | **-0.9** | +0.1 | -0.9 | -0.2 | **-0.9** | **-4.2** | +1.0 | **-1.0** | -0.9 |
| ownership=private third owner | **-4.2** | +0.5 | +0.6 | **+1.7** | **+1.8** | **+1.9** | **+1.6** | **+2.5** | **+2.3** | +0.4 | **+1.1** | +1.0 | **-5.5** | **-1.5** | **+1.9** | **+2.1** |
| horsepower=100 hp | **-7.2** | +0.3 | +0.3 | **+1.7** | **+3.1** | **+1.9** | **+2.8** | **+3.1** | **+1.6** | **+16.7** | **-7.3** | **-6.4** | **+1.1** | **+3.7** | **+2.5** | +0.8 |
| horsepower=150 hp | **+1.7** | -0.3 | -0.2 | -0.4 | **-2.0** | -0.1 | -0.3 | **-1.8** | **-0.7** | **-1.6** | **+10.4** | **-2.7** | **-1.1** | **-0.7** | -0.3 | -0.4 |
| horsepower=200 hp | **+5.5** | -0.0 | -0.1 | **-1.3** | **-1.1** | **-1.8** | **-2.5** | **-1.4** | -0.9 | **-15.0** | **-3.1** | **+9.2** | +0.1 | **-3.0** | **-2.2** | -0.4 |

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
| 100 | 0.03 / 53% | 0.14 / 63% | 0.07 / 74% | -0.02 / 72% |
| 200 | 0.06 / 55% | -0.23 / 68% | -7.12 / 67% | -4.85 / 68% |
| 500 | 0.14 / 60% | 0.39 / 79% | 0.04 / 81% | -0.20 / 81% |
| 1000 | 0.18 / 65% | 0.68 / 85% | 0.55 / 87% | 0.36 / 87% |
| 2000 | 0.24 / 72% | -0.40 / 85% | 0.66 / 90% | 0.48 / 89% |
| 5000 | 0.61 / 81% | -4.55 / 90% | 0.71 / 91% | 0.58 / 90% |
| 10000 | 0.63 / 84% | 0.84 / 93% | 0.73 / 91% | 0.62 / 91% |
| 98272 | 0.86 / 94% | 0.86 / 95% | 0.74 / 92% | 0.74 / 92% |

### From small contracts to large ones

GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.

![small to large](figs/6_small_to_large.png)

Accuracy / R²:

| requirements | contracts | GRUM_0 | GRUM_1 | GRUM_2 | GRUM_3 | GRUM |
|---|---|---|---|---|---|---|
| 0 | 1 | 95% / 0.81 | 95% / 0.81 | 95% / 0.81 | 93% / 0.75 | 91% / 0.71 |
| 1 | 15 | 71% / -0.10 | 95% / 0.85 | 94% / 0.84 | 94% / 0.84 | 93% / 0.82 |
| 2 | 4 | 65% / -0.05 | 84% / 0.58 | 88% / 0.73 | 91% / 0.81 | 92% / 0.81 |
| 3 | 4 | 61% / -0.19 | 84% / -0.55 | 86% / -0.10 | 90% / 0.51 | 91% / 0.71 |
| 4 | 4 | 60% / -0.25 | 80% / -2.49 | 83% / -1.63 | 88% / -0.42 | 90% / 0.43 |

## 7. Compliance

Read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data, but for the third bar of the figure. P = the chance to choose the item that meets the contract.

- **full** (`strong_*` in numbers.csv): the mean P over every pair of items where one meets the contract and the other does not.
- **direct** (`weak_*`): *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.
- **The third bar of the figure**: the hardest rival of all the contracts. From the data: the measured P of the identical pairs, over the rivals that have them (32 of 143 rivals have such pairs); a rival with no such pair of items cannot show up there. The learned model says 99%.

No contract = the same pairs with the weights of the no-contract run: how often the item would win without being asked for. Read it per contract; it is not in the figure.

![compliance](figs/7_compliance.png)

| request | requirements | full: no contract | with it | direct: no contract | with it | lowest: no contract | with it | the hardest rival |
|---|---|---|---|---|---|---|---|---|
| automatic | 1 | 54% | **100%** | 81% | **100%** | 81% | **100%** | manual |
| BMW | 1 | 54% | **99%** | 62% | **100%** | 37% | **100%** | Mercedes |
| 200 hp | 1 | 92% | **100%** | 100% | **100%** | 100% | **100%** | 150 hp |
| black | 1 | 51% | **98%** | 58% | **100%** | 48% | **100%** | grey |
| petrol | 1 | 51% | **100%** | 62% | **100%** | 62% | **100%** | diesel |
| manual | 1 | 46% | **100%** | 19% | **100%** | 19% | **100%** | automatic |
| 100 hp | 1 | 3% | **100%** | 0% | **100%** | 0% | **100%** | 150 hp |
| Honda | 1 | 50% | **100%** | 65% | **100%** | 40% | **100%** | Toyota |
| private first owner | 1 | 77% | **100%** | 100% | **100%** | 100% | **100%** | private second owner |
| Toyota | 1 | 56% | **100%** | 74% | **100%** | 60% | **100%** | Honda |
| white | 1 | 50% | **99%** | 38% | **100%** | 32% | **100%** | silver |
| diesel | 1 | 49% | **100%** | 38% | **100%** | 38% | **100%** | petrol |
| 150 hp | 1 | 55% | **100%** | 50% | **100%** | 0% | **100%** | 200 hp |
| Ford | 1 | 43% | **100%** | 8% | **100%** | 4% | **100%** | Mercedes |
| ex-lease | 1 | 57% | **100%** | 61% | **100%** | 0% | **100%** | private first owner |
| automatic + BMW | 2 | 69% | **100%** | 65% | **100%** | 37% | **100%** | Mercedes |
| petrol + manual | 2 | 49% | **100%** | 40% | **100%** | 19% | **100%** | diesel |
| automatic + private first owner | 2 | 74% | **100%** | 96% | **100%** | 81% | **100%** | private second owner |
| diesel + 150 hp | 2 | 55% | **98%** | 46% | **100%** | 0% | **100%** | 200 hp |
| automatic + BMW + 200 hp | 3 | 89% | **100%** | 74% | **100%** | 37% | **100%** | Mercedes |
| petrol + manual + 100 hp | 3 | 16% | **99%** | 20% | **100%** | 0% | **100%** | 150 hp |
| automatic + private first owner + Toyota | 3 | 75% | **100%** | 85% | **100%** | 60% | **100%** | Honda |
| diesel + 150 hp + Ford | 3 | 52% | **100%** | 22% | **100%** | 0% | **100%** | 200 hp |
| automatic + BMW + 200 hp + black | 4 | 84% | **100%** | 68% | **100%** | 37% | **100%** | red |
| petrol + manual + 100 hp + Honda | 4 | 27% | **100%** | 45% | **100%** | 0% | **100%** | 150 hp |
| automatic + private first owner + Toyota + white | 4 | 75% | **100%** | 69% | **100%** | 32% | **99%** | Honda |
| diesel + 150 hp + Ford + ex-lease | 4 | 51% | **100%** | 35% | **100%** | 0% | **99%** | 200 hp |

**Check against the data** (the measured pairs of the same runs): full, mean gap 0.2%, largest 1.2%; direct, 20 contracts have identical pairs, mean gap 0.0%, largest 0.1%; lowest, 5 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| automatic | 1 | 1770 | 97% / 98% | 96% / 99% | 93% / 97% | 90% / 95% | 94% / 97% |
| BMW | 1 | 190 | 99% / 99% | 97% / 99% | 96% / 98% | 89% / 95% | 91% / 96% |
| 200 hp | 1 | 780 | 88% / 90% | 87% / 92% | 82% / 90% | 75% / 84% | 79% / 86% |
| black | 1 | 190 | 97% / 98% | 94% / 97% | 94% / 97% | 93% / 96% | 94% / 96% |
| petrol | 1 | 1770 | 98% / 99% | 96% / 98% | 91% / 95% | 89% / 94% | 93% / 96% |
| manual | 1 | 1770 | 97% / 98% | 96% / 98% | 93% / 96% | 91% / 95% | 92% / 96% |
| 100 hp | 1 | 780 | 87% / 91% | 88% / 94% | 86% / 93% | 88% / 94% | 86% / 93% |
| Honda | 1 | 190 | 93% / 95% | 86% / 91% | 83% / 89% | 91% / 96% | 88% / 94% |
| private first owner | 1 | 276 | 95% / 99% | 95% / 99% | 86% / 95% | 72% / 82% | 76% / 85% |
| Toyota | 1 | 190 | 99% / 99% | 97% / 100% | 88% / 93% | 85% / 91% | 91% / 94% |
| white | 1 | 190 | 95% / 96% | 91% / 95% | 89% / 93% | 89% / 93% | 90% / 94% |
| diesel | 1 | 1770 | 97% / 98% | 96% / 99% | 92% / 96% | 89% / 94% | 94% / 97% |
| 150 hp | 1 | 780 | 92% / 95% | 90% / 95% | 89% / 94% | 85% / 91% | 86% / 91% |
| Ford | 1 | 190 | 96% / 98% | 98% / 99% | 92% / 96% | 84% / 89% | 92% / 94% |
| ex-lease | 1 | 276 | 97% / 99% | 92% / 98% | 95% / 99% | 89% / 95% | 96% / 99% |
| automatic + BMW | 2 | 25 | 100% / 100% | 91% / 96% | 84% / 89% | 67% / 79% | 56% / 71% |
| petrol + manual | 2 | 110 | 97% / 98% | 87% / 91% | 84% / 90% | 76% / 82% | 75% / 81% |
| automatic + private first owner | 2 | 32 | 94% / 98% | 77% / 86% | 73% / 84% | 53% / 64% | 47% / 61% |
| diesel + 150 hp | 2 | 64 | 89% / 94% | 84% / 89% | 75% / 83% | 63% / 72% | 65% / 74% |
| automatic + BMW + 200 hp | 3 | 10 | 100% / 100% | 80% / 90% | 50% / 69% | 50% / 57% | 10% / 36% |
| petrol + manual + 100 hp | 3 | 29 | 90% / 94% | 85% / 91% | 87% / 94% | 25% / 35% | 16% / 28% |
| **mean, 1 requirement** | 1 | | 95% / 97% | 93% / 97% | 90% / 95% | 87% / 92% | 89% / 94% |
| **mean, 2 requirements** | 2 | | 95% / 98% | 85% / 91% | 79% / 86% | 65% / 74% | 61% / 72% |
| **mean, 3 requirements** | 3 | | 95% / 97% | 83% / 91% | 69% / 82% | 38% / 46% | 13% / 32% |

The pair that moved the most in BT-full: diesel + 150 hp, P(Honda / blue / diesel / automatic / ex-lease / 150 hp over Ford / silver / diesel / automatic / private second owner / 150 hp) = 99% with no contract, 1% with it.

### External consistency

![external consistency](figs/8_external.png)

Kept / kept, weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 85% / 88% | 81% / 87% | 92% / 96% | 92% / 96% | 94% / 97% |
| BMW | 1 | 4950 | 78% / 80% | 78% / 81% | 77% / 81% | 75% / 80% | 81% / 85% |
| 200 hp | 1 | 3160 | 85% / 88% | 85% / 90% | 87% / 91% | 83% / 88% | 86% / 91% |
| black | 1 | 4950 | 88% / 91% | 87% / 91% | 88% / 92% | 87% / 91% | 89% / 93% |
| petrol | 1 | 1770 | 84% / 91% | 84% / 92% | 90% / 94% | 90% / 94% | 92% / 96% |
| manual | 1 | 1770 | 88% / 92% | 88% / 93% | 93% / 97% | 91% / 95% | 93% / 97% |
| 100 hp | 1 | 3160 | 47% / 50% | 50% / 55% | 50% / 56% | 61% / 67% | 57% / 62% |
| Honda | 1 | 4950 | 79% / 82% | 80% / 84% | 79% / 83% | 86% / 90% | 86% / 89% |
| private first owner | 1 | 4560 | 77% / 82% | 74% / 79% | 75% / 80% | 76% / 81% | 79% / 84% |
| Toyota | 1 | 4950 | 75% / 79% | 76% / 80% | 75% / 79% | 80% / 85% | 83% / 87% |
| white | 1 | 4950 | 87% / 89% | 86% / 90% | 86% / 90% | 86% / 91% | 88% / 92% |
| diesel | 1 | 1770 | 88% / 90% | 84% / 90% | 92% / 96% | 90% / 95% | 93% / 97% |
| 150 hp | 1 | 3160 | 88% / 91% | 91% / 95% | 94% / 97% | 92% / 95% | 93% / 97% |
| Ford | 1 | 4950 | 88% / 91% | 89% / 93% | 90% / 94% | 86% / 92% | 90% / 94% |
| ex-lease | 1 | 4560 | 86% / 89% | 86% / 90% | 86% / 90% | 85% / 90% | 87% / 90% |
| automatic + BMW | 2 | 420 | 61% / 63% | 60% / 64% | 62% / 67% | 56% / 60% | 55% / 59% |
| petrol + manual | 2 | 280 | 62% / 66% | 58% / 63% | 62% / 66% | 61% / 66% | 61% / 66% |
| automatic + private first owner | 2 | 418 | 72% / 76% | 67% / 71% | 71% / 75% | 62% / 68% | 60% / 65% |
| diesel + 150 hp | 2 | 343 | 72% / 74% | 68% / 73% | 69% / 73% | 65% / 69% | 66% / 69% |
| automatic + BMW + 200 hp | 3 | 451 | 72% / 76% | 71% / 75% | 73% / 77% | 62% / 67% | 58% / 61% |
| petrol + manual + 100 hp | 3 | 408 | 47% / 49% | 46% / 50% | 47% / 51% | 36% / 41% | 29% / 32% |
| automatic + private first owner + Toyota | 3 | 474 | 70% / 74% | 66% / 70% | 66% / 70% | 55% / 60% | 46% / 49% |
| diesel + 150 hp + Ford | 3 | 460 | 60% / 64% | 60% / 64% | 59% / 64% | 52% / 57% | 42% / 46% |
| automatic + BMW + 200 hp + black | 4 | 471 | 72% / 76% | 70% / 75% | 72% / 76% | 62% / 66% | 48% / 52% |
| petrol + manual + 100 hp + Honda | 4 | 474 | 44% / 48% | 41% / 45% | 42% / 46% | 31% / 35% | 21% / 24% |
| automatic + private first owner + Toyota + white | 4 | 474 | 69% / 73% | 66% / 70% | 67% / 71% | 53% / 58% | 35% / 39% |
| diesel + 150 hp + Ford + ex-lease | 4 | 467 | 57% / 60% | 58% / 62% | 57% / 61% | 52% / 56% | 36% / 39% |
| **mean, 1 requirement** | 1 | | 82% / 85% | 81% / 86% | 84% / 88% | 84% / 89% | 86% / 90% |
| **mean, 2 requirements** | 2 | | 67% / 70% | 63% / 68% | 66% / 70% | 61% / 66% | 61% / 65% |
| **mean, 3 requirements** | 3 | | 62% / 66% | 61% / 65% | 61% / 65% | 52% / 56% | 44% / 47% |
| **mean, 4 requirements** | 4 | | 61% / 64% | 59% / 63% | 59% / 63% | 49% / 54% | 35% / 38% |

The pair that moved the most in BT-full: petrol + manual + 100 hp + Honda, P(BMW / black / diesel / automatic / ex-lease / 200 hp over Ford / blue / petrol / manual / private third owner / 100 hp) = 100% with no contract, 0% with it.

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars gemma-27`.
