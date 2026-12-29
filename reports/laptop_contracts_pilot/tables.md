**UNVALIDATED.** 200 queries, qwen-72. In brackets: bootstrap 95% CI over queries.

Extracted: 827 conditions. Dropped: 10 (evidence not in the text), 4 (not in the schema), 2 (said twice). Kept: 811. Queries whose JSON could not be read: 0.

Coverage: 0.91 [0.89, 0.94] of the 903 key_facts segments are covered by a condition (20 missed ones: `local/missed_20.csv`).

## 1. Conditions per query

| number | domain conditions | all conditions | different domain features |
|---|---|---|---|
| 0 | 0.19 [0.14, 0.24] | 0.01 [0.00, 0.04] | 0.19 [0.14, 0.24] |
| 1 | 0.35 [0.29, 0.42] | 0.04 [0.01, 0.06] | 0.37 [0.30, 0.43] |
| 2 | 0.28 [0.21, 0.34] | 0.15 [0.10, 0.20] | 0.27 [0.21, 0.33] |
| 3 | 0.10 [0.07, 0.15] | 0.21 [0.16, 0.28] | 0.12 [0.08, 0.17] |
| 4 | 0.05 [0.03, 0.08] | 0.20 [0.14, 0.25] | 0.04 [0.01, 0.07] |
| 5 | 0.03 [0.01, 0.05] | 0.17 [0.12, 0.23] | 0.01 [0.00, 0.01] |
| 6 | - | 0.13 [0.09, 0.18] | - |
| 7 | - | 0.06 [0.03, 0.09] | - |
| 8 | - | 0.02 [0.01, 0.04] | - |
| 9 | - | 0.01 [0.00, 0.01] | - |
| 10 | - | 0.01 [0.00, 0.01] | - |
| mean | 1.54 [1.38, 1.71] | 4.05 [3.81, 4.30] | 1.47 [1.32, 1.61] |

Explicit domain conditions: 0.81 [0.67, 0.94] per query; at least one in 0.53 [0.46, 0.59] of the queries. Explicit, not negated and on a level of real_laptops: 0.46 [0.35, 0.58]; at least one in 0.30 [0.24, 0.37].

## 2. Features

| feature | mentioned | explicit | vague only | survey, chose a value |
|---|---|---|---|---|
| brand | 0.36 [0.29, 0.42] | 0.34 [0.28, 0.41] | 0.02 [0.01, 0.04] | 0.72 |
| screen size | 0.35 [0.28, 0.42] | 0.17 [0.12, 0.23] | 0.18 [0.12, 0.23] | 0.85 |
| RAM | 0.26 [0.20, 0.32] | 0.07 [0.04, 0.11] | 0.18 [0.13, 0.23] | 0.88 |
| storage | 0.26 [0.20, 0.32] | 0.12 [0.07, 0.16] | 0.14 [0.10, 0.20] | 0.8 |
| CPU | 0.24 [0.19, 0.30] | 0.07 [0.04, 0.12] | 0.17 [0.12, 0.23] | - |
| price | 0.12 [0.07, 0.17] | 0.04 [0.01, 0.06] | 0.09 [0.05, 0.12] | - |
| OS | 0.16 [0.11, 0.21] | 0.15 [0.10, 0.20] | 0.01 [0.00, 0.01] | - |
| battery | 0.10 [0.06, 0.14] | 0.01 [0.00, 0.01] | 0.10 [0.06, 0.14] | - |
| weight | 0.23 [0.18, 0.29] | 0.00 [0.00, 0.00] | 0.23 [0.18, 0.29] | - |
| GPU | 0.09 [0.05, 0.13] | 0.03 [0.01, 0.04] | 0.07 [0.04, 0.10] | - |
| use case | 0.33 [0.27, 0.39] | 0.28 [0.21, 0.34] | 0.05 [0.02, 0.08] | - |
| other | 0.71 [0.65, 0.78] | 0.37 [0.30, 0.44] | 0.34 [0.28, 0.41] | - |

## 3. Levels

**brand** (75 conditions)

| outcome | share |
|---|---|
| Acer | 0.03 [0.00, 0.07] |
| Asus | 0.03 [0.00, 0.07] |
| Dell | 0.09 [0.03, 0.17] |
| HP | 0.04 [0.00, 0.09] |
| Lenovo | 0.01 [0.00, 0.04] |
| Acer / HP | 0.01 [0.00, 0.05] |
| Dell / HP | 0.03 [0.00, 0.07] |
| off-grid | 0.60 [0.48, 0.72] |
| negated | 0.09 [0.03, 0.16] |
| vague | 0.07 [0.01, 0.13] |

Off-grid values: Apple (37), Microsoft (4), Samsung (2), Panasonic (1), Google (1). Negated: Apple (6), Lenovo (1). Operators of the explicit ones: = 90%, not 10%.

**screen size** (75 conditions)

| outcome | share |
|---|---|
| 13.3-inch | 0.04 [0.00, 0.09] |
| 14-inch | 0.08 [0.03, 0.15] |
| 15.6-inch | 0.16 [0.08, 0.25] |
| 17.3-inch | 0.08 [0.03, 0.14] |
| 14-inch / 15.6-inch | 0.03 [0.00, 0.07] |
| 15.6-inch / 17.3-inch | 0.01 [0.00, 0.04] |
| off-grid | 0.07 [0.01, 0.13] |
| vague | 0.53 [0.42, 0.65] |

Off-grid values: 16 inch (2), 1080p (1), 10 inch (1), 12 inch (1). Negated: none. Operators of the explicit ones: = 74%, at least 20%, range 6%.

**RAM** (51 conditions)

| outcome | share |
|---|---|
| 4GB | 0.02 [0.00, 0.06] |
| 8GB | 0.10 [0.02, 0.18] |
| 16GB | 0.16 [0.06, 0.26] |
| 32GB | 0.02 [0.00, 0.07] |
| vague | 0.71 [0.58, 0.83] |

Off-grid values: none. Negated: none. Operators of the explicit ones: = 80%, at least 20%.

**storage** (56 conditions)

| outcome | share |
|---|---|
| 512GB SSD | 0.04 [0.00, 0.09] |
| 1TB Hybrid | 0.02 [0.00, 0.06] |
| 1TB SSD | 0.05 [0.00, 0.12] |
| 1TB, any type | 0.05 [0.00, 0.12] |
| SSD, any size | 0.18 [0.09, 0.27] |
| SSD, any size + HDD, any size | 0.02 [0.00, 0.06] |
| SSD, any size or HDD, any size | 0.02 [0.00, 0.06] |
| off-grid | 0.05 [0.00, 0.12] |
| negated | 0.02 [0.00, 0.06] |
| vague | 0.55 [0.43, 0.68] |

Off-grid values: disk drive (1), 2 terabytes (1), 2tb hard drive (1). Negated: disc drive (1). Operators of the explicit ones: = 84%, at least 12%, not 4%.

**CPU** (52 conditions)

| outcome | share |
|---|---|
| Core i7 | 0.13 [0.05, 0.22] |
| Core i5 / Core i7 | 0.02 [0.00, 0.07] |
| off-grid | 0.15 [0.06, 0.26] |
| vague | 0.69 [0.56, 0.82] |

Off-grid values: 6 core (1), 8-core intel i9 (1), dual cpu cores (1), i6 (1), 8 core (1), amd (1), i4 (1), 6 cores (1). Negated: none. Operators of the explicit ones: = 62%, at least 38%.

Screen size, decision of 2026-12-29: 13, 15 and 17 inch count as 13.3, 15.6 and 17.3. This places 22 conditions, 0.29 [0.19, 0.40] of the screen conditions, that the strict rule would match otherwise or call off-grid.

## 4. Together or independent

| pair | observed | independent | count, then features | observed - independent | observed - count model | could miss |
|---|---|---|---|---|---|---|
| brand + screen size | 0.10 [0.07, 0.15] | 0.13 | 0.13 | -0.02 [-0.05, 0.01] | -0.03 [-0.06, -0.00] | 0.04 |
| brand + RAM | 0.07 [0.04, 0.10] | 0.09 | 0.10 | -0.02 [-0.05, 0.01] | -0.03 [-0.05, -0.00] | 0.04 |
| brand + storage | 0.09 [0.05, 0.12] | 0.09 | 0.10 | -0.01 [-0.04, 0.02] | -0.02 [-0.04, 0.01] | 0.04 |
| brand + CPU | 0.06 [0.03, 0.09] | 0.09 | 0.10 | -0.03 [-0.06, -0.01] | -0.04 [-0.06, -0.02] | 0.04 |
| screen size + RAM | 0.11 [0.07, 0.15] | 0.09 | 0.10 | 0.02 [-0.01, 0.05] | 0.01 [-0.01, 0.04] | 0.04 |
| screen size + storage | 0.12 [0.08, 0.17] | 0.09 | 0.10 | 0.03 [0.00, 0.06] | 0.03 [-0.00, 0.05] | 0.04 |
| screen size + CPU | 0.09 [0.05, 0.13] | 0.09 | 0.09 | 0.00 [-0.02, 0.03] | -0.00 [-0.03, 0.02] | 0.04 |
| RAM + storage | 0.10 [0.06, 0.14] | 0.07 | 0.07 | 0.03 [0.00, 0.06] | 0.03 [0.00, 0.05] | 0.04 |
| RAM + CPU | 0.11 [0.07, 0.15] | 0.06 | 0.07 | 0.05 [0.02, 0.08] | 0.04 [0.01, 0.07] | 0.04 |
| storage + CPU | 0.09 [0.05, 0.12] | 0.06 | 0.07 | 0.02 [-0.01, 0.05] | 0.01 [-0.01, 0.04] | 0.04 |

Could miss: a true difference from the count model below this size is found in less than 80% of samples of this size (5% test, one pair).

Fit of the 32 feature subsets (G2, p by simulation; a small p = the model misses something): independent G2 59.1, p = 0.001; count then features G2 55.8, p = 0.001.
