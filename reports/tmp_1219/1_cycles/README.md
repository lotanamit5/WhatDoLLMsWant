# Task 1 — cycles against what BT expects

**Computed.** Per run: the share of cyclic triads (A>B>C>A or the reverse) by the sign of D, over every triad with all three pairs measured — `report.py` `cycles()`, reproduced exactly (max difference 1e−16 over 457 runs). Expected: a parametric bootstrap from BT-full (γ + β_a − β_b; γ cancels in D): D = β_a − β_b + noise per pair, the share again, B = 500. Noise SD of D = the run's template noise / √T (T ≥ 2), or 0.5 / √2 = 0.35 when T = 1 (0.5 = the noise of one prompt). Every run of the 21 reports (457).

One row per (domain, model): the no-contract run, then all the runs. Every run: [../triads_all_runs.csv](../triads_all_runs.csv) (columns obs_cycles, exp_cycles, lo_cycles, hi_cycles).

| domain | model | T | triads (median) | noise SD of D | none: observed | none: expected | none: 95% interval | runs | all runs: observed (mean) | all runs: expected (mean) | runs above / below the interval | observed / expected (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 3 | 190.00 | 1.23 | 0.53% | 0.42% | 0.00% – 1.58% | 26 | 0.49% | 0.85% | 2 / 2 | 0.18 |
| area_rugs | olmo-32 | 3 | 190.00 | 0.31 | 0.00% | 0.41% | 0.00% – 1.05% | 26 | 0.28% | 0.33% | 0 / 0 | 0.00 |
| area_rugs | qwen-32 | 3 | 190.00 | 0.81 | 0.00% | 0.20% | 0.00% – 1.05% | 26 | 0.26% | 0.20% | 2 / 0 | 0.00 |
| area_rugs | qwen-72 | 3 | 190.00 | 0.56 | 0.00% | 0.10% | 0.00% – 0.53% | 26 | 0.22% | 0.26% | 1 / 0 | 0.00 |
| office_chairs | gemma-27 | 3 | 2776.00 | 1.21 | 0.22% | 0.30% | 0.11% – 0.54% | 19 | 0.47% | 0.34% | 7 / 2 | 1.13 |
| office_chairs | olmo-32 | 3 | 2776.00 | 0.31 | 0.40% | 0.99% | 0.61% – 1.39% | 19 | 0.73% | 0.67% | 7 / 5 | 1.19 |
| office_chairs | qwen-32 | 3 | 2776.00 | 0.90 | 0.68% | 0.52% | 0.22% – 0.83% | 19 | 0.56% | 0.46% | 6 / 2 | 1.29 |
| office_chairs | qwen-72 | 3 | 2776.00 | 0.81 | 0.25% | 0.23% | 0.07% – 0.43% | 19 | 0.22% | 0.49% | 2 / 8 | 0.52 |
| real_laptops | gemma-27 | 1 | 765.00 | 0.35 | 0.23% | 0.02% | 0.01% – 0.04% | 27 | 0.53% | 0.01% | 26 / 0 | 101.34 |
| real_laptops | olmo-32 | 1 | 765.00 | 0.35 | 0.48% | 0.25% | 0.16% – 0.36% | 27 | 0.54% | 0.14% | 18 / 0 | 3.83 |
| real_laptops | qwen-72 | 1 | 765.00 | 0.35 | 0.62% | 0.04% | 0.01% – 0.08% | 27 | 0.41% | 0.03% | 24 / 0 | 13.94 |
| real_stocks | gemma-27 | 3 | 14190.00 | 1.18 | 1.25% | 0.16% | 0.07% – 0.27% | 19 | 1.00% | 0.18% | 15 / 0 | 5.52 |
| real_stocks | olmo-32 | 3 | 14190.00 | 0.31 | 2.42% | 0.35% | 0.19% – 0.54% | 19 | 1.07% | 0.15% | 19 / 0 | 7.21 |
| real_stocks | qwen-32 | 3 | 14190.00 | 0.95 | 2.21% | 0.16% | 0.06% – 0.26% | 19 | 0.83% | 0.12% | 15 / 2 | 4.97 |
| real_stocks | qwen-72 | 3 | 14190.00 | 0.50 | 3.36% | 0.05% | 0.01% – 0.11% | 19 | 1.10% | 0.07% | 15 / 2 | 20.06 |
| synthetic_cars | gemma-27 | 1 | 280840.00 | 0.35 | 0.64% | 0.01% | 0.01% – 0.02% | 28 | 0.32% | 0.02% | 20 / 0 | 7.20 |
| synthetic_cars | olmo-32 | 1 | 280840.00 | 0.35 | 1.06% | 0.46% | 0.40% – 0.53% | 28 | 0.35% | 0.19% | 12 / 2 | 1.77 |
| synthetic_cars | qwen-72 | 1 | 280840.00 | 0.35 | 0.71% | 0.03% | 0.02% – 0.04% | 28 | 0.28% | 0.04% | 19 / 0 | 4.04 |
| synthetic_laptops | gemma-27 | 5 | 14190.00 | 1.01 | 0.00% | 0.01% | 0.00% – 0.04% | 13 | 0.37% | 0.18% | 7 / 1 | 2.29 |
| synthetic_laptops | olmo-32 | 5 | 14190.00 | 0.24 | 0.34% | 0.20% | 0.09% – 0.32% | 10 | 0.14% | 0.25% | 1 / 6 | 0.39 |
| synthetic_laptops | qwen-72 | 5 | 14190.00 | 0.51 | 0.07% | 0.06% | 0.01% – 0.11% | 13 | 0.27% | 0.15% | 4 / 2 | 1.26 |

![cycles](cycles_obs_vs_exp.png)

## The one-template domains: the expected share with other noise levels

Mean over the runs. *Template check* = the noise of D of one template measured on the gemma-27 template check of the domain (task 8) — what another wording would move; olmo / qwen were not measured, so it is gemma's.

| domain | model | observed (mean) | noise 0.35 | noise 0.5 | noise = template check |
|---|---|---|---|---|---|
| real_laptops | gemma-27 | 0.53% | 0.01% | 0.02% | 0.27% (σ 1.83) |
| real_laptops | olmo-32 | 0.54% | 0.14% | 0.26% | 2.83% (σ 1.83) |
| real_laptops | qwen-72 | 0.41% | 0.03% | 0.06% | 0.76% (σ 1.83) |
| synthetic_cars | gemma-27 | 0.32% | 0.02% | 0.04% | 0.37% (σ 1.75) |
| synthetic_cars | olmo-32 | 0.35% | 0.19% | 0.36% | 2.80% (σ 1.75) |
| synthetic_cars | qwen-72 | 0.28% | 0.04% | 0.09% | 0.88% (σ 1.75) |

## Caveats

- Cycles are rare everywhere (0–3.4%); with expected shares near 0, observed / expected is unstable (a few cycles in 34,000 triads give a ratio of 10+). Read the counts above / below the interval.
- The area rugs have ~190 triads per run (2,000 of 65,703 pairs measured): their intervals are wide.
- For T = 1 the answer depends on the noise level: with 0.35 (or 0.5) most runs have more cycles than BT + noise gives; with the template-check noise (1.75–1.83) BT + noise gives about as many as observed for gemma and more for olmo and qwen (that noise was measured on gemma only, and olmo's D are small).
