# Laptop contracts pilot: what do real users ask for?

**Status 2026-12-30: extracted, checked by hand, and scored against labels that Claude wrote. No human has labelled the 50 requests,
so every number here stays UNVALIDATED.**

| Step | State |
|---|---|
| 1. sample 200 queries (seed 20261229), blind file of 50 | done: `sample_ids.csv`, `local/annotate_50.csv` |
| 2. extraction, qwen-72, greedy, JSON | done: job 1769130 on heraclitus, 2 h 44 min, 200 of 200 outputs readable, none cut |
| 3. figures, `conditions.csv`, `distributions.json`, `tables.md` | done, matcher fixed after a hand check (below) |
| 4. precision, recall, level, operator | done with Claude's labels: `validation_claude.csv`. **Lotan's own labels: later, if the pilot is worth it** |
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

- **Apple is half of the brand conditions (37 of 75), and `real_laptops` has no Apple** (our other laptop sets do, see below). Other brands off-grid: Microsoft 4, Samsung 2, Google 1, Panasonic 1.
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

**It looks so for the five laptop features and their levels; not for use case and "other".** This rests on Claude's labels, so it is a reason
to go on, not a validation. The table is in the next section. The other check, against the human labels of version 2 (which have no levels):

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

## The distribution, and a sampler (2026-12-30)

**We can draw contracts now: `sample(n)` in `scripts/laptop_request_model.py`.** It is learned from 1,695 requests, not from the 200, and without an LLM:
version 2 of the dataset has the words of every condition marked by a human, with a category. Code reads the value in the marked words
(`scripts/laptop_requests.py`). Ten features, all of them columns of the Kaggle laptop table. Status: UNVALIDATED (the reader is checked against Claude's labels and qwen-72 only).

**The reader.** Against Claude's labels (49 of the 50 are in version 2): precision 1.00 on nine features and 0.93 on storage; the value is the same in 60 of 62.
Recall 0.88 to 1.00 for brand, screen, storage, price, GPU, touch; lower for RAM (0.79), weight (0.80), CPU (0.69), OS (0.64): mostly words that the human
annotators did not mark, so **the shares of these four are probably too low**. Table: `requests_check.csv`.

**The model: three kinds of users.** A kind is drawn first, then each feature on its own. Held-out fit, 10 folds, gain per request over independent features:

| model | gain [95% CI] |
|---|---|
| draw a count, then features (the pilot's first idea) | +0.005 [-0.002, +0.014] |
| **three kinds of users** | **+0.260 [+0.220, +0.302]** |
| six kinds | +0.270 [+0.226, +0.313] |
| all pairs of features (log-linear, the best of four) | +0.274 [+0.234, +0.316] |

The richer models are not clearly better than three kinds (+0.015 [-0.006, +0.035] for the best), so the simple one is used.

| kind of user | share | asks for |
|---|---|---|
| everyday words | 59% | light (30%), "a lot of" RAM / storage, "fast" (12 to 15% each), cheap (13%) |
| Apple | 24% | Apple (71%), little else |
| spec sheet | 17% | named storage (55%), RAM in GB (47%), a named CPU (37%), inches (36%), GPU (28%) |

**The fit.** Conditions per request 1.91 in both; the largest gap over the 45 pairs of features is 0.015. Weak spot: "small and light" is 2.6% of the real
requests and 1.4% of the drawn ones. Values inside a kind are drawn apart; only RAM + CPU hints at a link (0.34, p = 0.014, one of six tests, 55 requests).
37% of the drawn contracts are in no real request, which is what a model gives over drawing real requests. 10% ask nothing (none of the ten features).

## Which laptops can test these requests

A set can test a request when at least 3 of its laptops meet all of it and at least 3 do not. Scored on the real requests; 87% of them have a condition that can be checked.

| set | can test | requests for Apple only | Apple laptops |
|---|---|---|---|
| `real_laptops` (60) | 0.52 | 0.00 | 0 |
| `real_laptops_54` | 0.66 | 0.62 | 6 |
| `real_laptops_45` | 0.71 | 0.72 | 9 |
| **draft made for the requests (60)** | **0.81** | 0.79 | 7 |
| all 1,303 laptops of the Kaggle table | 0.87 | 0.81 | 21 |

- **"Apple is off-grid" above is a fact about `real_laptops` only.** `synthetic_laptops`, `real_laptops_45`, `real_laptops_54` and the Kaggle table have Apple.
- The draft (`draft_items_60.csv`) is chosen on drawn contracts; every brand, screen size and RAM size is on 3 laptops or more. Not frozen, not in `data/`.
- Every set is judged on the full Kaggle row. A set that shows fewer columns (45, 54) can test less than the table says.
- **First rules, not decisions** (`meets` in `scripts/laptop_request_items.py`): big = 15 inch or more, small = under 14, a lot of RAM = 16GB or more, a lot of storage =
  500GB or more, fast = i7, light = 1.5 kg or less, cheap or any budget = 700 euro or less. "Decent" and "enough" ask nothing that can be checked.
- The table is from 2017-2018: no 16-inch, no i9, no cheap Apple.

## Scored against Claude's labels of the 50 requests

Lotan asked Claude to label them for the pilot (2026-12-30). The labels were written from the text and `annotation_guide.md` only, and the file was
closed before any model answer on these requests was opened. They are not changed after the scoring.

| feature | labels | model | precision | recall |
|---|---|---|---|---|
| brand | 16 | 16 | 0.94 [0.79, 1.00] | 0.94 [0.80, 1.00] |
| screen size | 15 | 18 | 0.83 [0.68, 1.00] | 1.00 |
| RAM | 14 | 13 | 1.00 | 0.93 [0.77, 1.00] |
| storage | 16 | 14 | 0.93 [0.80, 1.00] | 0.81 [0.62, 1.00] |
| CPU | 13 | 13 | 0.92 [0.78, 1.00] | 0.92 [0.75, 1.00] |
| **the five together** | 74 | 74 | **0.92 [0.87, 0.97]** | **0.92 [0.84, 0.98]** |
| OS, battery, GPU | 20 | 20 | 1.00 | 1.00 |
| weight | 15 | 13 | 1.00 | 0.87 [0.69, 1.00] |
| price | 5 | 3 | 1.00 | 0.60 (5 only) |
| use case | 29 | 20 | 0.85 [0.63, 1.00] | 0.59 [0.39, 0.78] |
| other | 92 | 70 | 0.93 [0.87, 0.98] | 0.71 [0.62, 0.80] |

- **Levels: 36 of 36 right** (true rate at least 0.90, with 95% confidence). Operator 0.97 and type 1.00 on the five features.
- **Counts:** the five features have the same mean in both, 1.48 per request; the same set of features in 44 of 50 requests. Over all features the
  labels have 4.70 per request and the model 4.00, so **the 4.05 above is probably too low**: the model often joins two wishes into one.
- An interval that is only "1.00" means no mistake was seen, not that there is none. With 3 to 16 conditions per feature a rate of 0.80 can hide there.
- For use case and "other" a pair is any two conditions of the same request, so their real agreement is lower than the table.

Where the 73 disagreements come from (list with the text: `local/disagreements_claude.csv`):

| cause | five features | price, OS, weight | use case | other |
|---|---|---|---|---|
| the evidence check of the code dropped a right answer | 5 | 0 | 0 | 0 |
| the model | 4 | 2 | 15 | 18 |
| the guide does not decide | 5 | 4 | 2 | 17 |
| the label | 0 | 0 | 0 | 1 |

**5 of the 6 misses on the five features are ours, not the model's:** the model found them, but copied the words not exactly (it skipped words between, or
fixed a typo). A softer check (the words of the evidence are in the request, in order, with gaps allowed), tried on a copy and **not applied**:

| | now | softer check |
|---|---|---|
| recall, five features | 0.92 [0.84, 0.98] | 0.99 [0.96, 1.00] |
| precision, five features | 0.92 [0.87, 0.97] | 0.92 [0.88, 0.97] |
| conditions kept, 200 requests | 811 | 820 |
| mean of the five features, 200 requests | 1.54 | 1.58 |

One of the 9 that come back is wrong (a user who has not decided yet). The check was designed after seeing these 50, so its gain is optimistic.

**How far to trust this.** Before labelling, Claude had read the model's answers on the other 150 requests and fixed the matcher, and knew one rule question
(RAM in MB) from the count-only check of the 50. One language model may also share the blind spots of another. The level of a screen size, and of "SSD" alone, is computed by the same code on both sides.

**Coverage.** 0.91 [0.89, 0.94] of the 903 key_facts segments of version 1 are inside a condition. Of 20 missed ones, 12 are outside the 50 and were read:
1 is an empty segment, 1 is about a laptop feature (CPU, vague), 10 are soft wishes or reasons. The other 8 are not shown, to keep the 50 blind for Lotan.

### Questions for the guide, before a human labels

1. Is the softer evidence check allowed?
2. One feature said both vaguely and exactly in the same phrase: one condition or two?
3. RAM typed in MB where only GB makes sense: read it as GB? Claude's labels did.
4. "Portable": weight or other? Size of the laptop with no word on the screen: screen size or other?
5. A brand named only to say why another one was chosen: a negated brand or nothing?
6. Two wishes joined by "and" under "other": one condition or two?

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
python scripts/laptop_contracts_pilot.py score reports/laptop_contracts_pilot/local/annotate_50_claude.csv   # -> validation_claude.csv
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
| 2026-12-30 | For the pilot Claude labels the 50; Lotan labels them himself if there is good potential | Lotan | `local/annotate_50_claude.csv`, `validation_claude.csv`; the marks UNVALIDATED stay, and the 50 stay out of `conditions.csv` |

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
