# Laptop contracts pilot: what do real users ask for?

**Status 2026-12-29: no results yet. Every result that appears here is UNVALIDATED until the 50 annotations are scored.**

| Step | State |
|---|---|
| 1. sample 200 queries (seed 20261229), blind file of 50 | done: `sample_ids.csv`, `local/annotate_50.csv` |
| 2. extraction, qwen-72, greedy, JSON | written, tested with qwen-0.5 only; needs the cluster |
| 3. figures, `conditions.csv`, `distributions.json` | written, tested on invented requests; needs step 2 |
| 4. precision, recall, level, operator | written; needs the annotations and step 2 |

## How to run

```
python scripts/laptop_contracts_pilot.py sample      # newton login node: downloads the data, rebuilds the same 200
sbatch scripts/laptop_contracts_extract.sh           # one job, 2 GPUs of heraclitus
python scripts/laptop_contracts_pilot.py report      # -> conditions.csv, distributions.json, tables.md, figs/
python scripts/laptop_contracts_pilot.py score       # reads local/annotate_50_done.csv -> validation.csv
```

## Data

VACOS-NLQ v1, the 1,754 laptop requests (Papenmeier et al., CHIIR 2021, https://doi.org/10.1145/3406522.3446043,
CC BY-NC-SA 3.0). The text of the requests is only in `local/`, which is not in git. `conditions.csv` gives the
evidence as character positions; the version with the words is `local/conditions_with_text.csv`.

## Choices to check

| Choice | Why |
|---|---|
| The model gives the value, code gives the level | the model cannot round; "15 inch" is off-grid |
| A condition is also dropped when its number, brand, CPU family or drive type is not in its evidence | stops "lots of memory" from becoming 16GB; counted apart |
| CPU levels are families (Core i5), not the 23 full names | nobody asks for "i5 7200U 2.5GHz" |
| "SSD" or "i5 or i7" stays one outcome that fits several levels | splitting it would invent a size preference |
| Shares of figure 3 add up to 1: levels, several levels, off-grid, negated, vague | one place per condition |
| Figure 4 has a second reference: draw a count, then features, with the same feature shares as the data | this is the sampler itself, a closer test than independence |

## Two facts about the data (no model used)

**Whole inches.** In the 1,754 texts a screen size is written 236 times; 40 of them (17%) are a level of
`real_laptops` (mostly 14). "15 inch" alone is 87. With no rounding, most screen sizes will be off-grid.

**The key_facts of v2 are mapped to features, by hand.** v1 has only marked words. v2 of the dataset has 1,695 of the
same requests, each key fact with a human category. Share of these requests with at least one key fact on:

| brand or model | display, any aspect | storage | weight | RAM | price | CPU | OS | battery | GPU | use case |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.34 | 0.24 | 0.23 | 0.21 | 0.20 | 0.17 | 0.12 | 0.12 | 0.08 | 0.32 |

192 of our 200 are in v2. Its categories are not ours: display holds size and resolution together, and there are no levels.
