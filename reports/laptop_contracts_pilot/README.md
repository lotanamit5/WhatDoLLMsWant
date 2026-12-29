# Laptop contracts pilot: what do real users ask for?

**Status 2026-12-29: extracted and checked by hand. Every number here is UNVALIDATED until the 50 annotations are scored.**

| Step | State |
|---|---|
| 1. sample 200 queries (seed 20261229), blind file of 50 | done: `sample_ids.csv`, `local/annotate_50.csv` |
| 2. extraction, qwen-72, greedy, JSON | done: job 1769130 on heraclitus, 2 h 44 min, 200 of 200 outputs readable, none cut |
| 3. figures, `conditions.csv`, `distributions.json`, `tables.md` | done, matcher fixed after a hand check (below) |
| 4. precision, recall, level, operator | **waits for `local/annotate_50_done.csv`** |
| 5. second check of the features, against version 2 of the dataset | done: `check_v2.csv`, `check_v2_together.csv` |

## Answers, in short (UNVALIDATED)

In brackets: 95% CI, bootstrap over requests. 200 requests, qwen-72. All the numbers: [tables.md](tables.md).

### How many conditions per request

| | mean per request | requests with none |
|---|---|---|
| all features | 4.05 [3.81, 4.30] | 0.01 |
| domain features (brand, screen size, RAM, storage, CPU) | 1.54 [1.38, 1.71] | 0.19 [0.14, 0.24] |
| domain, explicit only | 0.81 [0.67, 0.94] | 0.47 [0.41, 0.54] |
| domain, explicit, not negated, on a level of `real_laptops` | 0.46 [0.35, 0.58] | 0.70 [0.63, 0.76] |

**A typical request states one or two domain conditions, and 3 requests in 10 state one that our item set can express.**

![](figs/1_count.png)

### Which features

| feature | mentioned | explicit | vague only | survey, chose a value |
|---|---|---|---|---|
| brand | 0.36 [0.29, 0.42] | 0.34 | 0.02 | 0.72 |
| screen size | 0.35 [0.28, 0.42] | 0.17 | 0.18 | 0.85 |
| RAM | 0.26 [0.20, 0.32] | 0.07 | 0.18 | 0.88 |
| storage | 0.26 [0.20, 0.32] | 0.12 | 0.14 | 0.80 |
| CPU | 0.24 [0.19, 0.30] | 0.07 | 0.17 | - |
| use case | 0.33 [0.27, 0.39] | 0.28 | 0.05 | - |
| weight | 0.23 [0.18, 0.29] | 0.00 | 0.23 | - |
| OS | 0.16 [0.11, 0.21] | 0.15 | 0.01 | - |
| price | 0.12 [0.07, 0.17] | 0.04 | 0.09 | - |
| battery | 0.10 [0.06, 0.14] | 0.01 | 0.10 | - |
| GPU | 0.09 [0.05, 0.13] | 0.03 | 0.07 | - |
| other | 0.71 [0.65, 0.78] | 0.37 | 0.34 | - |

- Ours is lower than the survey (arXiv 2302.06398, n = 277) for every feature, as expected: there every feature was prompted.
- **The order is different.** Brand is last in the survey and first here. RAM is first in the survey and shares the last places here.
- Brand is almost always explicit. RAM and CPU are vague in about 7 of 10 conditions.

![](figs/2_features.png)

### Which levels

Shares of the conditions on the feature; a row adds up to 1.

| feature | conditions | one level | several levels | off-grid | negated | vague |
|---|---|---|---|---|---|---|
| brand | 75 | 0.20 | 0.04 | 0.60 | 0.09 | 0.07 |
| screen size | 75 | 0.36 | 0.04 | 0.07 | 0 | 0.53 |
| RAM | 51 | 0.29 | 0 | 0 | 0 | 0.71 |
| storage | 56 | 0.11 | 0.27 | 0.05 | 0.02 | 0.55 |
| CPU | 52 | 0.13 | 0.02 | 0.15 | 0 | 0.69 |
| all five | 309 | 0.23 | 0.07 | 0.20 | 0.03 | 0.48 |

- **Apple is half of the brand conditions (37 of 75), and `real_laptops` has no Apple.** Other brands off-grid: Microsoft 4, Samsung 2, Google 1, Panasonic 1.
- The levels that are used: 15.6-inch (12), 14-inch and 17.3-inch (6 each), 16GB (8), 8GB (5), Core i7 (7), Dell (7). "SSD" with no size is 10 of 56 storage conditions.
- Nobody of the 200 asked for MSI, 10.1, 12.5 or 18.4 inch, 2 or 12GB, or Core i3, M, Celeron, Pentium or Atom.
- These counts are small: the interval of a single level is about 0.05 to 0.10 to each side.

![](figs/3_levels.png)

### Is "draw a count, then features" enough?

**No. It needs joint structure.** The fit test rejects it (G2 = 55.8, p = 0.001, the smallest this test can give), and version 2 of the dataset, which has
human labels and no model, shows the same pattern on 1,695 requests, 192 of ours among them (G2 = 219.4, p = 0.001).

Share of requests that mention both, minus what the sampler gives:

| pair | 200 requests, qwen-72 | 1,695 requests, human labels |
|---|---|---|
| brand + RAM | -0.03 [-0.05, -0.00] | -0.029 [-0.036, -0.021] |
| brand + storage | -0.02 [-0.04, 0.01] | -0.023 [-0.032, -0.015] |
| brand + CPU | -0.04 [-0.06, -0.02] | -0.027 [-0.034, -0.020] |
| RAM + storage | +0.03 [0.00, 0.05] | +0.022 [+0.014, +0.030] |
| RAM + CPU | +0.04 [0.01, 0.07] | +0.035 [+0.027, +0.044] |
| storage + CPU | +0.01 [-0.01, 0.04] | +0.022 [+0.014, +0.029] |

- **Two kinds of users:** who names a brand states fewer specs; RAM, storage and CPU come together. In the human labels 0.080 of the requests have RAM + CPU; the sampler gives 0.045.
- **What we could miss:** with 200 requests, a pair difference below 0.04 is found in less than 80% of samples. So "no difference" for the pairs
  with screen size is weak evidence, and version 2 cannot help there (it has no category for screen size).
- **Suggestion:** draw the whole set of features from the real requests, in place of a count and then features. It keeps every link and needs no model.
- Not tested: whether the *levels* depend on each other (16GB with Core i7). Far too few conditions.

![](figs/4_together.png)

### Is the extraction reliable enough for all 1,754?

**Not answered yet: it needs the 50 annotations.** What the other checks say until then (levels are in none of the human labels):

| feature | against version 2: recall | precision | reading |
|---|---|---|---|
| brand | 0.89 [0.82, 0.96] | 0.97 [0.92, 1.00] | good; most "misses" are words such as "make" or "new model", not a brand |
| storage | 0.86 [0.76, 0.95] | 0.92 [0.83, 0.98] | good; the rest is mostly "memory", which can mean both |
| RAM | 0.95 [0.88, 1.00] | 0.78 [0.65, 0.88] | finds them; about 1 in 5 is storage, or no key fact, for the human |
| CPU | 0.93 [0.84, 1.00] | 0.83 [0.72, 0.93] | finds them; the extra ones are a general "fast" |
| screen size | - | - | cannot tell: version 2 mixes it with the rest of the display |
| battery, weight, GPU | 1.00, 0.95, 0.90 | 0.94, 0.95, 1.00 | good |
| price | 0.77 [0.61, 0.91] | 1.00 | misses vague words on price |
| OS | 0.92 [0.79, 1.00] | 0.74 [0.57, 0.89] | adds some: programs and Chromebooks |
| use case | 0.71 [0.58, 0.83] | 0.62 [0.49, 0.74] | weak (kappa 0.51); partly another definition: version 2 keeps travel apart |

At the speed of this job all 1,754 would take about 17 hours.

## Validation against the 50 annotations

Not done. `python scripts/laptop_contracts_pilot.py score` writes `validation.csv`.

## The hand check

| What | Result |
|---|---|
| drops, first run | 19 of 827: 14 evidence not in the text, 4 a feature name outside the list, 1 value not in the evidence |
| wrong drops, by the code | 5 of the 19: doubled quotes in the source (2), a double space, "five" not known as a number, a capital letter. Fixed |
| drops now | 16: 10 evidence, 4 feature name, 2 said twice. All right by the rules; but in up to 9 of the 10 the user did state the condition, and the model joined or changed words |
| explicit domain conditions, the 50 | 37 read by a second agent that returned only counts: 36 right, 1 needs a rule, no mistake of the matcher |
| explicit domain conditions, the other 150 | all 124 read: 2 storage outcomes were matcher mistakes, fixed; 2 rows are an alternative with one side off-grid and show only the side on a level |
| 20 requests outside the 50, read before seeing the output | 28 domain conditions: 27 found, 1 under storage where the guide says RAM; 1 CPU condition too many. Every level right |
| mistakes of the model seen outside the 50 | "vague" for an SSD or AMD that has an adjective (4); "any brand" or "still to decide" listed as a condition (3); resolution as screen size (1); an optical drive as storage (1) |
| figures | all four read; labels, intervals and totals agree with `tables.md` |

Effect of the fixes: 808 -> 811 conditions kept, domain mean 1.54 -> 1.54, screen size conditions 73 -> 75, brand 77 -> 75.

## How to run

```
python scripts/laptop_contracts_pilot.py sample      # newton login node: downloads the data, rebuilds the same 200
sbatch scripts/laptop_contracts_extract.sh           # one job, 2 GPUs of heraclitus
python scripts/laptop_contracts_pilot.py report      # -> conditions.csv, distributions.json, tables.md, figs/
python scripts/laptop_contracts_pilot.py compare_v2  # -> check_v2.csv, check_v2_together.csv
python scripts/laptop_contracts_pilot.py score       # reads local/annotate_50_done.csv -> validation.csv
```

In a new worktree first: `mkdir -p out err` and a link to `.env`, or the job cannot start.

## Data

VACOS-NLQ v1, the 1,754 laptop requests (Papenmeier et al., CHIIR 2021, https://doi.org/10.1145/3406522.3446043,
CC BY-NC-SA 3.0). The text of the requests is only in `local/`, which is not in git. `conditions.csv` gives the matched
outcome, and the evidence as character positions; the version with the words is `local/conditions_with_text.csv`.

## Decisions

| Date | Decision | By | Where it shows |
|---|---|---|---|
| 2026-12-29 | **13, 15 and 17 inch count as the levels 13.3, 15.6 and 17.3.** They are trade names, and `real_laptops_54` already names its sizes so. The only exception to "no rounding": 12, 16 or 15.5 inch stay off-grid | Lotan | `TRADE_INCH` in `scripts/laptop_contracts_pilot.py`; column `trade_name` = 1 in `conditions.csv`; `trade_name` in `distributions.json`; a line under "Levels" in `tables.md` |
| 2026-12-29 | qwen-72 stays, no smaller model | Claude; Lotan allowed a 27-32B model to save time | heraclitus had the room, and the bigger model is the safer reader |
| 2026-12-29 | `conditions.csv` leaves out the 50 requests until `local/annotate_50_done.csv` exists | Claude, to check | the file is in git and would show the model's answers before the annotation |
| 2026-12-29 | `conditions.csv` has the outcome, not the value | Claude, to check | for "other" and use case the value is a phrase of the request |
| 2026-12-29 | Evidence is compared without capitals, doubled quotes and double spaces | Claude, to check | `locate`; the last two are traits of the source file. 4 conditions back |
| 2026-12-29 | The same condition twice in a request counts once | Claude, to check | rule 8 of the prompt, now also in code; 2 conditions out |
| 2026-12-29 | "Hard drive" named beside an SSD is an HDD; the 4 of DDR4 is no RAM size; all number words up to twenty | Claude, to check | `name_hdd`, `match`, `_WORDS`; 2 outcomes changed, 1 condition back |

To undo the screen size decision: set `TRADE_INCH = {}` and run `report` again. The model output does not change.

## Choices to check

| Choice | Why |
|---|---|
| The model gives the value, code gives the level | the model cannot round |
| A condition is also dropped when its number, brand, CPU family or drive type is not in its evidence | stops "lots of memory" from becoming 16GB; counted apart |
| CPU levels are families (Core i5), not the 23 full names | nobody asks for "i5 7200U 2.5GHz" |
| "SSD" or "i5 or i7" stays one outcome that fits several levels | splitting it would invent a size preference |
| Shares of figure 3 add up to 1: levels, several levels, off-grid, negated, vague | one place per condition |
| Figure 4 has a second reference: draw a count, then features, with the same feature shares as the data | this is the sampler itself, a closer test than independence |

## Two facts about the data (no model used)

**Whole inches.** In the 1,754 texts a screen size is written 236 times. With no rounding 40 of them (17%) are a level of
`real_laptops`; with the decision above 199 (84%). Still off-grid: 16 inch (15), 12 (8), 19 (5), 10, 18, 15.5, 11.

**The key_facts of v2 are mapped to features, by hand.** v1 has only marked words. v2 of the dataset has 1,695 of the
same requests, each key fact with a human category. Share of these requests with at least one key fact on:

| brand or model | display, any aspect | storage | weight | RAM | price | CPU | OS | battery | GPU | use case |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.34 | 0.24 | 0.23 | 0.21 | 0.20 | 0.17 | 0.12 | 0.12 | 0.08 | 0.32 |

192 of our 200 are in v2. Its categories are not ours: display holds size and resolution together, and there are no levels.
