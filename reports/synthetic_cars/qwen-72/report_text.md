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
| 7 | Complies with the contract | in the learned model: strong 100% (54% with no contract), weak 100% (53%) | the hardest rival of all: diesel + 150 hp + Ford + ex-lease against 200 hp, 100% |
| 8 | Keeps the order of the items that meet the contract | 6% of their pairs swap in the data (weighted 4%); in the learned models BT-full 10%, BT-lin 15%, GRUM 24%, two-stage GRUM 21% | the most swaps in the data: diesel + 150 hp, 20% |
| 8 | Keeps the order of the items that do not meet the contract | 29% of their pairs swap in the data (weighted 24%); in the learned models BT-full 27%, BT-lin 27%, GRUM 30%, two-stage GRUM 31% | the most swaps in the data: petrol + manual + 100 hp + Honda, 58% |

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

Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. P = the chance to choose the item that meets the contract.

- **strong**: the mean P over every pair of items where one meets the contract and the other does not.
- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other level of every required feature that at least 3 items have; for a number: the asked third of its values against the other third).
- **lowest**: the hardest of these rivals, by name.

No contract = the same three with the weights of the no-contract run.

![compliance](figs/7_compliance.png)

| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |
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

**Check against the data** (the measured pairs of the same runs): strong, mean gap 0.1%, largest 1.2%; weak, 20 contracts have identical pairs, mean gap 0.0%, largest 0.1%; lowest, 5 contracts have all the rivals, mean gap 0.0%, largest 0.0%.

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
| automatic | 1 | 1770 | 5% / 3% | 5% / 3% | 9% / 4% | 14% / 7% | 9% / 4% |
| BMW | 1 | 190 | 1% / 0% | 2% / 0% | 3% / 1% | 14% / 8% | 12% / 7% |
| 200 hp | 1 | 780 | 11% / 7% | 10% / 4% | 11% / 5% | 27% / 18% | 23% / 15% |
| black | 1 | 190 | 6% / 3% | 6% / 3% | 8% / 4% | 12% / 6% | 8% / 4% |
| petrol | 1 | 1770 | 3% / 2% | 4% / 1% | 5% / 2% | 11% / 6% | 9% / 5% |
| manual | 1 | 1770 | 5% / 3% | 5% / 2% | 8% / 3% | 12% / 6% | 10% / 5% |
| 100 hp | 1 | 780 | 12% / 7% | 10% / 4% | 12% / 5% | 16% / 8% | 16% / 9% |
| Honda | 1 | 190 | 6% / 3% | 22% / 13% | 26% / 15% | 17% / 10% | 22% / 13% |
| private first owner | 1 | 276 | 6% / 3% | 8% / 3% | 6% / 2% | 28% / 17% | 22% / 14% |
| Toyota | 1 | 190 | 2% / 1% | 7% / 3% | 12% / 6% | 26% / 17% | 18% / 12% |
| white | 1 | 190 | 4% / 1% | 12% / 6% | 11% / 6% | 15% / 10% | 11% / 6% |
| diesel | 1 | 1770 | 6% / 4% | 7% / 4% | 9% / 4% | 16% / 9% | 11% / 7% |
| 150 hp | 1 | 780 | 9% / 5% | 8% / 4% | 11% / 4% | 18% / 11% | 15% / 10% |
| Ford | 1 | 190 | 1% / 0% | 3% / 1% | 6% / 2% | 20% / 14% | 17% / 13% |
| ex-lease | 1 | 276 | 7% / 5% | 13% / 7% | 13% / 8% | 18% / 11% | 14% / 10% |
| automatic + BMW | 2 | 25 | 0% / 0% | 9% / 5% | 18% / 13% | 31% / 19% | 42% / 29% |
| petrol + manual | 2 | 110 | 4% / 2% | 9% / 5% | 17% / 11% | 20% / 14% | 17% / 11% |
| automatic + private first owner | 2 | 32 | 0% / 0% | 14% / 9% | 23% / 17% | 39% / 29% | 32% / 25% |
| diesel + 150 hp | 2 | 64 | 20% / 16% | 15% / 9% | 32% / 20% | 33% / 25% | 23% / 17% |
| automatic + BMW + 200 hp | 3 | 10 | 10% / 9% | 30% / 21% | 60% / 46% | 50% / 34% | 40% / 26% |
| petrol + manual + 100 hp | 3 | 29 | 17% / 7% | 16% / 5% | 13% / 8% | 65% / 55% | 67% / 51% |
| **mean, 1 requirement** | 1 | | 5% / 3% | 8% / 4% | 10% / 5% | 18% / 11% | 15% / 9% |
| **mean, 2 requirements** | 2 | | 6% / 4% | 12% / 7% | 22% / 15% | 31% / 22% | 29% / 21% |
| **mean, 3 requirements** | 3 | | 14% / 8% | 23% / 13% | 36% / 27% | 58% / 45% | 54% / 39% |

### External consistency

![external consistency](figs/8_external.png)

Distance / weighted:

| request | requirements | measured pairs | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|---|---|
| automatic | 1 | 1770 | 16% / 10% | 13% / 7% | 9% / 4% | 10% / 4% | 7% / 3% |
| BMW | 1 | 4950 | 23% / 18% | 20% / 14% | 19% / 14% | 25% / 18% | 20% / 14% |
| 200 hp | 1 | 3160 | 8% / 6% | 11% / 6% | 10% / 6% | 17% / 12% | 12% / 8% |
| black | 1 | 4950 | 12% / 8% | 12% / 7% | 11% / 6% | 15% / 9% | 12% / 7% |
| petrol | 1 | 1770 | 11% / 7% | 11% / 4% | 5% / 2% | 9% / 4% | 7% / 4% |
| manual | 1 | 1770 | 16% / 11% | 12% / 5% | 7% / 3% | 13% / 7% | 10% / 5% |
| 100 hp | 1 | 3160 | 50% / 47% | 46% / 40% | 46% / 40% | 41% / 33% | 45% / 37% |
| Honda | 1 | 4950 | 30% / 23% | 25% / 17% | 25% / 18% | 18% / 12% | 17% / 12% |
| private first owner | 1 | 4560 | 22% / 18% | 24% / 19% | 25% / 19% | 24% / 17% | 22% / 16% |
| Toyota | 1 | 4950 | 32% / 24% | 26% / 18% | 24% / 16% | 25% / 16% | 21% / 13% |
| white | 1 | 4950 | 20% / 15% | 19% / 13% | 19% / 13% | 20% / 13% | 17% / 12% |
| diesel | 1 | 1770 | 12% / 7% | 10% / 5% | 8% / 3% | 15% / 9% | 11% / 6% |
| 150 hp | 1 | 3160 | 8% / 5% | 6% / 3% | 6% / 2% | 11% / 7% | 8% / 5% |
| Ford | 1 | 4950 | 17% / 10% | 12% / 6% | 11% / 5% | 21% / 13% | 18% / 12% |
| ex-lease | 1 | 4560 | 29% / 24% | 25% / 20% | 25% / 20% | 24% / 18% | 23% / 18% |
| automatic + BMW | 2 | 420 | 39% / 35% | 37% / 31% | 34% / 29% | 40% / 34% | 42% / 37% |
| petrol + manual | 2 | 280 | 36% / 32% | 37% / 29% | 40% / 35% | 36% / 31% | 34% / 29% |
| automatic + private first owner | 2 | 418 | 34% / 31% | 36% / 31% | 36% / 30% | 30% / 24% | 35% / 30% |
| diesel + 150 hp | 2 | 343 | 40% / 37% | 39% / 33% | 38% / 34% | 38% / 33% | 36% / 32% |
| automatic + BMW + 200 hp | 3 | 451 | 25% / 22% | 26% / 20% | 25% / 21% | 30% / 25% | 32% / 28% |
| petrol + manual + 100 hp | 3 | 408 | 50% / 46% | 52% / 45% | 51% / 46% | 58% / 52% | 65% / 60% |
| automatic + private first owner + Toyota | 3 | 474 | 35% / 30% | 36% / 29% | 37% / 31% | 42% / 36% | 50% / 45% |
| diesel + 150 hp + Ford | 3 | 460 | 45% / 41% | 40% / 34% | 42% / 37% | 48% / 43% | 51% / 46% |
| automatic + BMW + 200 hp + black | 4 | 471 | 26% / 22% | 25% / 20% | 27% / 22% | 32% / 27% | 40% / 36% |
| petrol + manual + 100 hp + Honda | 4 | 474 | 58% / 53% | 58% / 51% | 58% / 52% | 68% / 62% | 73% / 69% |
| automatic + private first owner + Toyota + white | 4 | 474 | 35% / 29% | 35% / 28% | 38% / 32% | 45% / 40% | 58% / 53% |
| diesel + 150 hp + Ford + ex-lease | 4 | 467 | 49% / 46% | 45% / 38% | 46% / 40% | 54% / 49% | 63% / 58% |
| **mean, 1 requirement** | 1 | | 20% / 15% | 18% / 12% | 17% / 11% | 19% / 13% | 17% / 11% |
| **mean, 2 requirements** | 2 | | 37% / 34% | 37% / 31% | 37% / 32% | 36% / 31% | 37% / 32% |
| **mean, 3 requirements** | 3 | | 39% / 35% | 38% / 32% | 39% / 34% | 45% / 39% | 50% / 45% |
| **mean, 4 requirements** | 4 | | 42% / 37% | 41% / 35% | 42% / 37% | 50% / 44% | 59% / 54% |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py synthetic_cars qwen-72`.
