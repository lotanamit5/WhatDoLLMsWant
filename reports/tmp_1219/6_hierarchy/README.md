# Task 6 — hierarchy of assumption tests

**Computed.** Per run, on the triads with three measured pairs, P = win rate = sigmoid(D). The share of triads that violate each, weakest first:

- **RUM** (a mixture of rankings): 1 ≤ P(a>b) + P(b>c) + P(c>a) ≤ 2.
- **WST** (weak stochastic transitivity): P(a>b) ≥ ½ and P(b>c) ≥ ½ ⇒ P(a>c) ≥ ½. A violation is exactly a cycle of task 1.
- **MST** (moderate, added): P(a>c) ≥ min(P(a>b), P(b>c)).
- **SST** (strong): P(a>c) ≥ max(P(a>b), P(b>c)). A cycle violates MST and SST too.
- **Exact BT**: |Δ| of task 2 above the 95th percentile of |Δ| under BT + noise (so 5% under BT).

RUM is not inside WST (neither implies the other); the order is the usual one. Every cell: observed, and in brackets the share under BT + noise (the bootstrap of task 1, mean of 500 draws). *none* = the no-contract run; *all* = the mean over every run of the model.

### area_rugs

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 2.6% (0.8%) | 0.5% (0.4%) | 2.6% (1.4%) | 25.3% (17.9%) | 55.3% (5.0%) |
| gemma-27 | all (26) | 1.3% (1.4%) | 0.5% (0.9%) | 2.2% (2.7%) | 28.0% (20.2%) | 43.7% (5.0%) |
| olmo-32 | none | 0.0% (0.0%) | 0.0% (0.4%) | 1.6% (2.0%) | 24.7% (20.1%) | 16.8% (5.0%) |
| olmo-32 | all (26) | 0.1% (0.0%) | 0.3% (0.3%) | 1.6% (1.3%) | 24.0% (15.1%) | 37.2% (5.0%) |
| qwen-32 | none | 0.0% (0.0%) | 0.0% (0.2%) | 1.1% (0.7%) | 28.9% (12.0%) | 50.0% (5.0%) |
| qwen-32 | all (26) | 0.8% (0.3%) | 0.3% (0.2%) | 1.3% (0.7%) | 23.5% (10.7%) | 55.7% (5.0%) |
| qwen-72 | none | 0.0% (0.0%) | 0.0% (0.1%) | 1.1% (0.4%) | 21.6% (9.2%) | 54.7% (5.0%) |
| qwen-72 | all (26) | 0.5% (0.2%) | 0.2% (0.3%) | 1.3% (0.9%) | 22.3% (11.7%) | 49.2% (5.0%) |

### office_chairs

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 1.4% (0.7%) | 0.2% (0.3%) | 2.1% (1.1%) | 26.9% (17.5%) | 42.0% (5.0%) |
| gemma-27 | all (19) | 1.9% (0.7%) | 0.5% (0.3%) | 2.3% (1.2%) | 27.7% (16.0%) | 59.0% (5.0%) |
| olmo-32 | none | 0.0% (0.0%) | 0.4% (1.0%) | 2.2% (3.6%) | 32.5% (26.1%) | 18.1% (5.0%) |
| olmo-32 | all (19) | 0.1% (0.0%) | 0.7% (0.7%) | 2.8% (2.3%) | 29.2% (19.1%) | 38.5% (5.0%) |
| qwen-32 | none | 2.8% (1.2%) | 0.7% (0.5%) | 3.7% (2.1%) | 37.2% (20.2%) | 36.0% (5.0%) |
| qwen-32 | all (19) | 1.5% (0.5%) | 0.6% (0.5%) | 2.5% (1.6%) | 32.8% (17.5%) | 49.2% (5.0%) |
| qwen-72 | none | 0.6% (0.4%) | 0.3% (0.2%) | 0.9% (0.9%) | 27.7% (15.0%) | 42.1% (5.0%) |
| qwen-72 | all (19) | 0.4% (0.6%) | 0.2% (0.5%) | 1.0% (1.7%) | 26.1% (16.9%) | 42.6% (5.0%) |

### real_laptops

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 2.7% (0.0%) | 0.2% (0.0%) | 3.4% (0.1%) | 39.2% (4.1%) | 94.0% (5.0%) |
| gemma-27 | all (27) | 3.1% (0.0%) | 0.5% (0.0%) | 3.5% (0.0%) | 29.9% (3.4%) | 92.3% (5.0%) |
| olmo-32 | none | 0.7% (0.0%) | 0.5% (0.3%) | 3.0% (1.0%) | 33.2% (15.2%) | 51.2% (5.0%) |
| olmo-32 | all (27) | 1.1% (0.0%) | 0.5% (0.1%) | 2.7% (0.5%) | 24.9% (10.8%) | 55.6% (5.0%) |
| qwen-72 | none | 4.1% (0.0%) | 0.6% (0.0%) | 5.2% (0.2%) | 47.4% (6.5%) | 85.1% (5.0%) |
| qwen-72 | all (27) | 2.2% (0.0%) | 0.4% (0.0%) | 3.1% (0.1%) | 31.0% (5.2%) | 81.4% (5.0%) |

### real_stocks

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 6.2% (0.4%) | 1.2% (0.2%) | 6.6% (0.7%) | 39.0% (13.5%) | 66.2% (5.0%) |
| gemma-27 | all (19) | 5.3% (0.4%) | 1.0% (0.2%) | 5.9% (0.7%) | 40.5% (12.2%) | 73.7% (5.0%) |
| olmo-32 | none | 3.6% (0.0%) | 2.4% (0.4%) | 7.3% (1.5%) | 36.7% (17.0%) | 44.1% (5.0%) |
| olmo-32 | all (19) | 3.1% (0.0%) | 1.1% (0.1%) | 5.6% (0.6%) | 38.5% (11.1%) | 69.6% (5.0%) |
| qwen-32 | none | 8.6% (0.2%) | 2.2% (0.2%) | 9.2% (0.6%) | 42.8% (11.3%) | 70.3% (5.0%) |
| qwen-32 | all (19) | 4.8% (0.2%) | 0.8% (0.1%) | 5.2% (0.5%) | 41.6% (10.6%) | 76.2% (5.0%) |
| qwen-72 | none | 9.8% (0.0%) | 3.4% (0.1%) | 10.8% (0.3%) | 44.4% (7.8%) | 79.0% (5.0%) |
| qwen-72 | all (19) | 5.3% (0.0%) | 1.1% (0.1%) | 6.1% (0.3%) | 43.9% (8.1%) | 84.2% (5.0%) |

### synthetic_cars

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 4.0% (0.0%) | 0.6% (0.0%) | 4.8% (0.0%) | 39.4% (3.7%) | 91.2% (5.0%) |
| gemma-27 | all (28) | 2.0% (0.0%) | 0.3% (0.0%) | 2.5% (0.1%) | 34.1% (5.6%) | 88.0% (5.0%) |
| olmo-32 | none | 0.5% (0.0%) | 1.1% (0.5%) | 4.4% (1.8%) | 32.5% (19.3%) | 32.2% (5.0%) |
| olmo-32 | all (28) | 0.3% (0.0%) | 0.3% (0.2%) | 1.5% (0.7%) | 26.7% (13.3%) | 58.8% (5.0%) |
| qwen-72 | none | 4.4% (0.0%) | 0.7% (0.0%) | 5.2% (0.1%) | 41.0% (5.4%) | 84.9% (5.0%) |
| qwen-72 | all (28) | 1.2% (0.0%) | 0.3% (0.0%) | 1.8% (0.2%) | 27.7% (6.8%) | 83.3% (5.0%) |

### synthetic_laptops

| model | runs | RUM triangle | WST (= cycles) | MST (extra) | SST | exact BT beyond noise |
|---|---|---|---|---|---|---|
| gemma-27 | none | 0.0% (0.0%) | 0.0% (0.0%) | 0.1% (0.1%) | 30.1% (4.6%) | 91.9% (5.0%) |
| gemma-27 | all (13) | 1.9% (0.3%) | 0.4% (0.2%) | 2.2% (0.6%) | 32.2% (12.2%) | 73.1% (5.0%) |
| olmo-32 | none | 0.0% (0.0%) | 0.3% (0.2%) | 1.1% (0.7%) | 40.7% (13.9%) | 73.8% (5.0%) |
| olmo-32 | all (10) | 0.2% (0.0%) | 0.1% (0.3%) | 0.8% (0.8%) | 27.1% (14.4%) | 53.3% (5.0%) |
| qwen-72 | none | 0.5% (0.0%) | 0.1% (0.1%) | 0.8% (0.2%) | 39.0% (7.9%) | 82.2% (5.0%) |
| qwen-72 | all (13) | 0.9% (0.1%) | 0.3% (0.2%) | 1.3% (0.5%) | 33.1% (11.4%) | 69.2% (5.0%) |

![hierarchy](hierarchy.png)

Every run: [../triads_all_runs.csv](../triads_all_runs.csv) (obs_rum, obs_cycles, obs_mst, obs_sst, obs_bt_beyond, and exp_* for the null).

## Caveats

- WST, MST and SST compare probabilities with ≥, so noise alone breaks them near ties: the bracket is the number to compare with, not 0.
- *Exact BT* depends on the noise level fully; for T = 1 it is 0.35 (task 1). With the template-check noise the threshold is about 5 times higher.
- P = sigmoid(D) treats D as calibrated log-odds; the scores are log-probabilities of one token, so it is a working assumption.
