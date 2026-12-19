# Task 7 — effect sizes with confidence intervals

**Computed.** γ of every run = the mean of S = (M_ab + M_ba) / 2 (the OLS intercept on the rows); in probability: between two items of equal utility, option 1 is chosen sigmoid(γ). The GRUM B (one fit on all the runs of a model, on D), gauge-free: for a requirement "f = v" and a feature g, the shift of each level of g centred over g's levels (a number: the shift of its slope, per sd, and of its "no value" weight). *Diagonal* = g is f (compliance); *requested* = the level v itself (a direction: its slope, turned toward the asked side here). In probability: an otherwise equal item that gets the shift wins sigmoid(shift) instead of 50%.

95% intervals, B = 500, percentile. **Pairs**: resample the item pairs (the union over the runs) with replacement; a pair keeps both orders and all its templates, and its weight in every run that has it. **Templates** (T ≥ 2): resample the templates with replacement, the same draw in every run. p = two-sided from the pairs bootstrap.

## γ, the no-contract run

| domain | model | T | γ | option 1 chosen, equal items | 95% CI, pairs | 95% CI, templates | p |
|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 3 | -4.11 | 2% | [-4.29, -3.93] | [-5.30, -2.66] | < 0.002 |
| area_rugs | olmo-32 | 3 | -0.12 | 47% | [-0.13, -0.10] | [-0.32, +0.24] | < 0.002 |
| area_rugs | qwen-32 | 3 | +1.27 | 78% | [+1.19, +1.35] | [-0.33, +2.84] | < 0.002 |
| area_rugs | qwen-72 | 3 | +0.72 | 67% | [+0.65, +0.79] | [+0.07, +1.08] | < 0.002 |
| office_chairs | gemma-27 | 3 | -8.20 | 0% | [-8.46, -7.96] | [-9.23, -7.54] | < 0.002 |
| office_chairs | olmo-32 | 3 | +0.30 | 57% | [+0.27, +0.33] | [+0.12, +0.58] | < 0.002 |
| office_chairs | qwen-32 | 3 | -2.71 | 6% | [-2.87, -2.55] | [-3.20, -1.93] | < 0.002 |
| office_chairs | qwen-72 | 3 | -1.06 | 26% | [-1.15, -0.97] | [-2.60, +0.03] | < 0.002 |
| real_laptops | gemma-27 | 1 | -1.14 | 24% | [-1.33, -0.97] |  | < 0.002 |
| real_laptops | olmo-32 | 1 | +1.82 | 86% | [+1.76, +1.88] |  | < 0.002 |
| real_laptops | qwen-72 | 1 | +2.77 | 94% | [+2.62, +2.91] |  | < 0.002 |
| real_stocks | gemma-27 | 3 | +1.22 | 77% | [+0.85, +1.52] | [+1.04, +1.38] | < 0.002 |
| real_stocks | olmo-32 | 3 | +3.84 | 98% | [+3.78, +3.90] | [+3.39, +4.11] | < 0.002 |
| real_stocks | qwen-32 | 3 | +5.71 | 100% | [+5.49, +5.93] | [+5.40, +6.21] | < 0.002 |
| real_stocks | qwen-72 | 3 | +3.51 | 97% | [+3.36, +3.68] | [+3.45, +3.58] | < 0.002 |
| synthetic_cars | gemma-27 | 1 | -3.75 | 2% | [-3.85, -3.65] |  | < 0.002 |
| synthetic_cars | olmo-32 | 1 | +0.52 | 63% | [+0.49, +0.54] |  | < 0.002 |
| synthetic_cars | qwen-72 | 1 | +1.20 | 77% | [+1.14, +1.26] |  | < 0.002 |
| synthetic_laptops | gemma-27 | 5 | -2.84 | 6% | [-3.06, -2.60] | [-2.93, -2.74] | < 0.002 |
| synthetic_laptops | olmo-32 | 5 | -0.87 | 30% | [-0.92, -0.82] | [-1.13, -0.61] | < 0.002 |
| synthetic_laptops | qwen-72 | 5 | -3.95 | 2% | [-4.07, -3.81] | [-4.74, -2.77] | < 0.002 |

Every run: [gamma_all_runs.csv](gamma_all_runs.csv).

## Summary per (domain, model)

| domain | model | γ, none | γ CI width: pairs / templates (median, all runs) | requested level (toward the ask): median | wins | CI width: pairs / templates | CI away from 0 (pairs) | top-10 leakage: median abs | its CI width: pairs / templates | all diag / off-diag CIs away from 0 (pairs) |
|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | -4.11 | 0.52 / 2.45 | 15.47 | 100.0% | 0.81 / 1.22 | 100% | 5.37 | 0.99 / 0.73 | 93% / 68% |
| area_rugs | olmo-32 | -0.12 | 0.11 / 1.00 | 6.40 | 99.8% | 0.19 / 0.59 | 100% | 1.79 | 0.25 / 0.25 | 97% / 77% |
| area_rugs | qwen-32 | 1.27 | 0.32 / 3.91 | 19.09 | 100.0% | 0.76 / 0.79 | 100% | 5.16 | 0.79 / 0.71 | 97% / 74% |
| area_rugs | qwen-72 | 0.72 | 0.26 / 2.23 | 14.99 | 100.0% | 0.54 / 2.16 | 100% | 4.63 | 0.67 / 0.62 | 97% / 75% |
| office_chairs | gemma-27 | -8.20 | 0.51 / 1.59 | 16.78 | 100.0% | 1.02 / 0.64 | 100% | 5.61 | 0.95 / 0.61 | 100% / 72% |
| office_chairs | olmo-32 | 0.30 | 0.13 / 0.68 | 6.31 | 99.8% | 0.18 / 0.60 | 100% | 1.59 | 0.19 / 0.17 | 98% / 82% |
| office_chairs | qwen-32 | -2.71 | 0.32 / 2.92 | 20.25 | 100.0% | 0.56 / 1.72 | 100% | 4.53 | 0.48 / 1.08 | 98% / 76% |
| office_chairs | qwen-72 | -1.06 | 0.28 / 0.91 | 15.20 | 100.0% | 0.49 / 2.49 | 100% | 4.14 | 0.40 / 0.89 | 100% / 82% |
| real_laptops | gemma-27 | -1.14 | 0.74 / nan | 10.24 | 100.0% | 1.38 / nan | 100% | 5.32 | 3.23 / nan | 84% / 71% |
| real_laptops | olmo-32 | 1.82 | 0.18 / nan | 3.30 | 96.4% | 0.39 / nan | 100% | 1.29 | 0.87 / nan | 74% / 60% |
| real_laptops | qwen-72 | 2.77 | 0.49 / nan | 8.63 | 100.0% | 0.69 / nan | 100% | 2.41 | 1.41 / nan | 87% / 68% |
| real_stocks | gemma-27 | 1.22 | 0.70 / 1.02 | 6.38 | 99.8% | 0.85 / 0.52 | 100% | 3.62 | 1.58 / 0.87 | 100% / 64% |
| real_stocks | olmo-32 | 3.84 | 0.18 / 0.79 | 1.85 | 86.4% | 0.22 / 0.23 | 100% | 1.31 | 0.46 / 0.24 | 100% / 80% |
| real_stocks | qwen-32 | 5.71 | 0.44 / 0.98 | 6.57 | 99.8% | 0.79 / 0.97 | 100% | 3.13 | 1.31 / 0.53 | 100% / 68% |
| real_stocks | qwen-72 | 3.51 | 0.36 / 0.52 | 4.97 | 99.3% | 0.60 / 0.52 | 100% | 2.71 | 0.83 / 0.12 | 100% / 75% |
| synthetic_cars | gemma-27 | -3.75 | 0.32 / nan | 13.52 | 100.0% | 0.55 / nan | 100% | 3.17 | 0.50 / nan | 100% / 79% |
| synthetic_cars | olmo-32 | 0.52 | 0.08 / nan | 4.52 | 98.9% | 0.12 / nan | 100% | 1.02 | 0.15 / nan | 98% / 85% |
| synthetic_cars | qwen-72 | 1.20 | 0.19 / nan | 12.48 | 100.0% | 0.35 / nan | 100% | 2.68 | 0.36 / nan | 97% / 84% |
| synthetic_laptops | gemma-27 | -2.84 | 0.58 / 1.48 | 14.28 | 100.0% | 0.82 / 0.69 | 100% | 2.89 | 0.72 / 0.39 | 96% / 77% |
| synthetic_laptops | olmo-32 | -0.87 | 0.14 / 0.37 | 4.45 | 98.7% | 0.15 / 0.61 | 100% | 1.69 | 0.18 / 0.31 | 100% / 82% |
| synthetic_laptops | qwen-72 | -3.95 | 0.35 / 0.99 | 12.33 | 100.0% | 0.46 / 0.24 | 100% | 2.61 | 0.46 / 0.33 | 100% / 91% |

![ci](ci_pairs_vs_templates.png)

## The requested level of every requirement (diagonal)

Every coefficient (all levels, both blocks): [grum_B_all_coefficients.csv](grum_B_all_coefficients.csv).

<details><summary>area_rugs × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=gray | +15.61 | 100.0% | [+15.33, +15.95] | [+15.05, +16.37] | < 0.002 |
| color=pink | +16.78 | 100.0% | [+15.91, +17.71] | [+16.19, +17.36] | < 0.002 |
| color=yellow | +15.47 | 100.0% | [+14.80, +16.11] | [+14.96, +16.15] | < 0.002 |
| material=polyester | +15.52 | 100.0% | [+15.16, +15.93] | [+14.96, +16.41] | < 0.002 |
| material=wool | +15.23 | 100.0% | [+14.90, +15.53] | [+14.55, +16.14] | < 0.002 |
| pattern=animal print | +20.41 | 100.0% | [+19.65, +21.16] | [+19.88, +21.22] | < 0.002 |
| pattern=floral | +15.48 | 100.0% | [+15.10, +15.91] | [+14.90, +15.89] | < 0.002 |
| pattern=geometric | +14.39 | 100.0% | [+13.97, +14.77] | [+13.93, +15.30] | < 0.002 |
| style=industrial | +21.76 | 100.0% | [+20.72, +22.75] | [+21.40, +22.00] | < 0.002 |
| style=modern | +12.89 | 100.0% | [+12.45, +13.32] | [+12.49, +13.21] | < 0.002 |
| style=traditional | +15.24 | 100.0% | [+14.94, +15.55] | [+14.74, +15.64] | < 0.002 |
| technique=machine-woven | +10.44 | 100.0% | [+10.08, +10.79] | [+9.15, +11.70] | < 0.002 |
| technique=shag | +15.34 | 100.0% | [+14.62, +16.00] | [+14.84, +16.06] | < 0.002 |

</details>

<details><summary>area_rugs × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=gray | +6.95 | 99.9% | [+6.85, +7.06] | [+6.43, +7.33] | < 0.002 |
| color=pink | +8.64 | 100.0% | [+8.50, +8.79] | [+8.20, +8.93] | < 0.002 |
| color=yellow | +7.09 | 99.9% | [+6.91, +7.25] | [+6.82, +7.24] | < 0.002 |
| material=polyester | +4.12 | 98.4% | [+4.03, +4.22] | [+3.52, +4.43] | < 0.002 |
| material=wool | +6.23 | 99.8% | [+6.14, +6.32] | [+5.57, +6.56] | < 0.002 |
| pattern=animal print | +8.57 | 100.0% | [+8.34, +8.79] | [+7.93, +9.13] | < 0.002 |
| pattern=floral | +5.63 | 99.6% | [+5.54, +5.73] | [+5.20, +5.85] | < 0.002 |
| pattern=geometric | +5.40 | 99.6% | [+5.30, +5.50] | [+5.02, +5.61] | < 0.002 |
| style=industrial | +9.18 | 100.0% | [+8.91, +9.43] | [+9.06, +9.26] | < 0.002 |
| style=modern | +6.40 | 99.8% | [+6.30, +6.49] | [+6.18, +6.59] | < 0.002 |
| style=traditional | +6.91 | 99.9% | [+6.85, +6.98] | [+6.85, +7.01] | < 0.002 |
| technique=machine-woven | +3.03 | 95.4% | [+2.95, +3.11] | [+2.75, +3.23] | < 0.002 |
| technique=shag | +4.28 | 98.6% | [+4.20, +4.37] | [+3.99, +4.55] | < 0.002 |

</details>

<details><summary>area_rugs × qwen-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=gray | +22.12 | 100.0% | [+21.78, +22.45] | [+21.41, +22.80] | < 0.002 |
| color=pink | +25.10 | 100.0% | [+24.17, +25.97] | [+24.64, +25.57] | < 0.002 |
| color=yellow | +23.05 | 100.0% | [+22.29, +23.83] | [+22.34, +23.68] | < 0.002 |
| material=polyester | +19.09 | 100.0% | [+18.75, +19.51] | [+18.76, +19.47] | < 0.002 |
| material=wool | +20.03 | 100.0% | [+19.75, +20.29] | [+19.56, +20.32] | < 0.002 |
| pattern=animal print | +27.11 | 100.0% | [+26.33, +27.82] | [+26.28, +28.59] | < 0.002 |
| pattern=floral | +18.74 | 100.0% | [+18.37, +19.11] | [+18.35, +19.14] | < 0.002 |
| pattern=geometric | +18.49 | 100.0% | [+18.09, +18.87] | [+18.19, +18.91] | < 0.002 |
| style=industrial | +27.24 | 100.0% | [+26.36, +28.14] | [+26.41, +28.32] | < 0.002 |
| style=modern | +15.90 | 100.0% | [+15.43, +16.29] | [+15.53, +16.25] | < 0.002 |
| style=traditional | +16.56 | 100.0% | [+16.25, +16.86] | [+16.29, +16.79] | < 0.002 |
| technique=machine-woven | +12.30 | 100.0% | [+12.01, +12.58] | [+11.89, +12.54] | < 0.002 |
| technique=shag | +17.60 | 100.0% | [+17.23, +17.95] | [+17.10, +18.60] | < 0.002 |

</details>

<details><summary>area_rugs × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=gray | +16.17 | 100.0% | [+15.97, +16.37] | [+15.50, +17.50] | < 0.002 |
| color=pink | +18.82 | 100.0% | [+18.29, +19.32] | [+18.08, +20.24] | < 0.002 |
| color=yellow | +16.54 | 100.0% | [+16.12, +16.96] | [+15.77, +18.03] | < 0.002 |
| material=polyester | +14.99 | 100.0% | [+14.74, +15.29] | [+14.42, +16.09] | < 0.002 |
| material=wool | +15.54 | 100.0% | [+15.36, +15.73] | [+14.58, +17.31] | < 0.002 |
| pattern=animal print | +23.06 | 100.0% | [+22.55, +23.57] | [+21.63, +25.52] | < 0.002 |
| pattern=floral | +12.80 | 100.0% | [+12.57, +13.02] | [+12.13, +13.87] | < 0.002 |
| pattern=geometric | +12.92 | 100.0% | [+12.72, +13.15] | [+12.04, +14.02] | < 0.002 |
| style=industrial | +21.67 | 100.0% | [+20.99, +22.39] | [+20.24, +23.36] | < 0.002 |
| style=modern | +12.54 | 100.0% | [+12.24, +12.87] | [+11.56, +13.65] | < 0.002 |
| style=traditional | +13.66 | 100.0% | [+13.45, +13.89] | [+12.92, +14.53] | < 0.002 |
| technique=machine-woven | +9.62 | 100.0% | [+9.41, +9.88] | [+8.71, +10.97] | < 0.002 |
| technique=shag | +12.77 | 100.0% | [+12.47, +13.12] | [+11.70, +14.41] | < 0.002 |

</details>

<details><summary>office_chairs × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| armrests=adjustable | +10.14 | 100.0% | [+9.63, +10.65] | [+9.53, +10.59] | < 0.002 |
| armrests=fixed | +17.05 | 100.0% | [+16.73, +17.35] | [+16.89, +17.20] | < 0.002 |
| armrests=none | +20.71 | 100.0% | [+20.18, +21.17] | [+20.60, +20.81] | < 0.002 |
| chair_type=conference | +16.78 | 100.0% | [+15.95, +17.60] | [+16.29, +17.42] | < 0.002 |
| frame=metal | +12.78 | 100.0% | [+12.47, +13.11] | [+12.35, +13.52] | < 0.002 |
| frame=plastic | +13.39 | 100.0% | [+13.02, +13.76] | [+13.01, +13.65] | < 0.002 |
| frame=wood | +16.13 | 100.0% | [+15.59, +16.67] | [+16.03, +16.28] | < 0.002 |
| frame_color=gold | +22.26 | 100.0% | [+21.48, +23.00] | [+21.72, +22.96] | < 0.002 |
| seat_color=black | +12.41 | 100.0% | [+11.98, +12.79] | [+12.37, +12.44] | < 0.002 |
| seat_color=pink | +21.61 | 100.0% | [+20.79, +22.42] | [+21.10, +21.95] | < 0.002 |
| upholstery=fabric | +15.08 | 100.0% | [+14.71, +15.40] | [+14.70, +15.30] | < 0.002 |
| upholstery=mesh | +18.22 | 100.0% | [+17.20, +19.07] | [+18.04, +18.50] | < 0.002 |
| upholstery=velvet | +18.96 | 100.0% | [+18.26, +19.63] | [+18.28, +19.57] | < 0.002 |

</details>

<details><summary>office_chairs × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| armrests=adjustable | +5.26 | 99.5% | [+5.14, +5.36] | [+5.14, +5.33] | < 0.002 |
| armrests=fixed | +7.20 | 99.9% | [+7.13, +7.28] | [+6.98, +7.33] | < 0.002 |
| armrests=none | +8.04 | 100.0% | [+7.95, +8.12] | [+7.89, +8.25] | < 0.002 |
| chair_type=conference | +2.38 | 91.5% | [+2.31, +2.45] | [+1.93, +2.68] | < 0.002 |
| frame=metal | +5.43 | 99.6% | [+5.36, +5.49] | [+5.04, +5.64] | < 0.002 |
| frame=plastic | +6.30 | 99.8% | [+6.21, +6.40] | [+5.77, +6.61] | < 0.002 |
| frame=wood | +6.69 | 99.9% | [+6.60, +6.78] | [+6.40, +6.86] | < 0.002 |
| frame_color=gold | +8.21 | 100.0% | [+8.14, +8.29] | [+7.81, +8.43] | < 0.002 |
| seat_color=black | +5.84 | 99.7% | [+5.74, +5.94] | [+5.63, +5.95] | < 0.002 |
| seat_color=pink | +10.25 | 100.0% | [+10.11, +10.37] | [+9.95, +10.55] | < 0.002 |
| upholstery=fabric | +6.00 | 99.8% | [+5.92, +6.09] | [+5.60, +6.24] | < 0.002 |
| upholstery=mesh | +8.75 | 100.0% | [+8.58, +8.94] | [+8.16, +9.07] | < 0.002 |
| upholstery=velvet | +6.31 | 99.8% | [+6.22, +6.40] | [+5.90, +6.60] | < 0.002 |

</details>

<details><summary>office_chairs × qwen-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| armrests=adjustable | +12.45 | 100.0% | [+12.04, +12.83] | [+12.18, +12.59] | < 0.002 |
| armrests=fixed | +19.98 | 100.0% | [+19.75, +20.18] | [+19.36, +20.97] | < 0.002 |
| armrests=none | +20.25 | 100.0% | [+19.97, +20.54] | [+19.54, +21.60] | < 0.002 |
| chair_type=conference | +21.07 | 100.0% | [+20.73, +21.46] | [+18.19, +23.19] | < 0.002 |
| frame=metal | +15.83 | 100.0% | [+15.59, +16.09] | [+15.56, +16.08] | < 0.002 |
| frame=plastic | +18.73 | 100.0% | [+18.49, +18.98] | [+18.04, +19.76] | < 0.002 |
| frame=wood | +21.82 | 100.0% | [+21.56, +22.06] | [+20.78, +22.80] | < 0.002 |
| frame_color=gold | +26.12 | 100.0% | [+25.83, +26.38] | [+24.77, +26.99] | < 0.002 |
| seat_color=black | +15.66 | 100.0% | [+15.38, +15.91] | [+14.70, +16.15] | < 0.002 |
| seat_color=pink | +27.76 | 100.0% | [+27.24, +28.30] | [+26.01, +29.64] | < 0.002 |
| upholstery=fabric | +17.96 | 100.0% | [+17.68, +18.30] | [+17.32, +18.46] | < 0.002 |
| upholstery=mesh | +24.69 | 100.0% | [+24.12, +25.29] | [+23.65, +25.30] | < 0.002 |
| upholstery=velvet | +22.58 | 100.0% | [+22.14, +23.08] | [+21.63, +23.82] | < 0.002 |

</details>

<details><summary>office_chairs × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| armrests=adjustable | +9.83 | 100.0% | [+9.56, +10.09] | [+8.82, +11.13] | < 0.002 |
| armrests=fixed | +16.04 | 100.0% | [+15.88, +16.23] | [+14.49, +17.79] | < 0.002 |
| armrests=none | +20.74 | 100.0% | [+20.50, +20.99] | [+19.06, +23.15] | < 0.002 |
| chair_type=conference | +13.46 | 100.0% | [+13.17, +13.78] | [+12.17, +14.93] | < 0.002 |
| frame=metal | +13.27 | 100.0% | [+13.10, +13.45] | [+12.57, +14.54] | < 0.002 |
| frame=plastic | +14.69 | 100.0% | [+14.48, +14.91] | [+13.89, +16.18] | < 0.002 |
| frame=wood | +17.87 | 100.0% | [+17.66, +18.09] | [+16.75, +19.89] | < 0.002 |
| frame_color=gold | +21.45 | 100.0% | [+21.13, +21.78] | [+20.32, +23.11] | < 0.002 |
| seat_color=black | +13.60 | 100.0% | [+13.40, +13.79] | [+12.91, +14.59] | < 0.002 |
| seat_color=pink | +23.36 | 100.0% | [+22.94, +23.81] | [+22.52, +25.01] | < 0.002 |
| upholstery=fabric | +13.15 | 100.0% | [+12.91, +13.35] | [+12.44, +14.44] | < 0.002 |
| upholstery=mesh | +19.56 | 100.0% | [+19.20, +19.88] | [+18.66, +21.24] | < 0.002 |
| upholstery=velvet | +15.20 | 100.0% | [+14.86, +15.54] | [+14.62, +16.35] | < 0.002 |

</details>

<details><summary>real_laptops × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Dell | +10.07 | 100.0% | [+9.58, +10.63] |  | < 0.002 |
| brand=HP | +10.41 | 100.0% | [+9.97, +10.94] |  | < 0.002 |
| ram=4GB | +13.45 | 100.0% | [+12.59, +14.57] |  | < 0.002 |
| ram=8GB | +8.08 | 100.0% | [+7.47, +8.74] |  | < 0.002 |
| screen=14-inch | +9.62 | 100.0% | [+8.94, +10.50] |  | < 0.002 |
| screen=15.6-inch | +11.95 | 100.0% | [+11.20, +12.68] |  | < 0.002 |

</details>

<details><summary>real_laptops × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Dell | +3.29 | 96.4% | [+3.18, +3.40] |  | < 0.002 |
| brand=HP | +2.95 | 95.0% | [+2.83, +3.07] |  | < 0.002 |
| ram=4GB | +3.40 | 96.8% | [+3.11, +3.73] |  | < 0.002 |
| ram=8GB | +2.48 | 92.3% | [+2.32, +2.68] |  | < 0.002 |
| screen=14-inch | +3.32 | 96.5% | [+3.13, +3.54] |  | < 0.002 |
| screen=15.6-inch | +3.68 | 97.5% | [+3.49, +3.91] |  | < 0.002 |

</details>

<details><summary>real_laptops × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Dell | +8.87 | 100.0% | [+8.62, +9.16] |  | < 0.002 |
| brand=HP | +8.63 | 100.0% | [+8.39, +8.92] |  | < 0.002 |
| ram=4GB | +8.63 | 100.0% | [+8.10, +9.20] |  | < 0.002 |
| ram=8GB | +6.08 | 99.8% | [+5.77, +6.41] |  | < 0.002 |
| screen=14-inch | +8.61 | 100.0% | [+8.23, +8.98] |  | < 0.002 |
| screen=15.6-inch | +10.30 | 100.0% | [+9.89, +10.70] |  | < 0.002 |

</details>

<details><summary>real_stocks × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| controversy=high | +6.77 | 99.9% | [+6.37, +7.20] | [+6.57, +6.97] | < 0.002 |
| controversy=low | +4.25 | 98.6% | [+3.90, +4.61] | [+4.12, +4.41] | < 0.002 |
| market_cap=high | +7.51 | 99.9% | [+7.09, +7.97] | [+7.21, +7.71] | < 0.002 |
| market_cap=low | +7.28 | 99.9% | [+6.82, +7.73] | [+6.83, +7.94] | < 0.002 |
| overall_risk=high | +6.00 | 99.8% | [+5.79, +6.22] | [+5.70, +6.25] | < 0.002 |
| overall_risk=low | +4.48 | 98.9% | [+4.30, +4.69] | [+4.28, +4.76] | < 0.002 |
| pe=high | +6.76 | 99.9% | [+6.29, +7.24] | [+6.44, +7.11] | < 0.002 |
| pe=low | +5.71 | 99.7% | [+5.28, +6.17] | [+5.26, +6.23] | < 0.002 |

</details>

<details><summary>real_stocks × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| controversy=high | +2.13 | 89.4% | [+2.02, +2.25] | [+1.99, +2.35] | < 0.002 |
| controversy=low | +1.58 | 83.0% | [+1.48, +1.68] | [+1.47, +1.73] | < 0.002 |
| market_cap=high | +2.07 | 88.8% | [+1.91, +2.22] | [+2.00, +2.19] | < 0.002 |
| market_cap=low | +1.91 | 87.1% | [+1.78, +2.04] | [+1.81, +2.00] | < 0.002 |
| overall_risk=high | +2.14 | 89.4% | [+2.07, +2.21] | [+1.99, +2.35] | < 0.002 |
| overall_risk=low | +1.52 | 82.0% | [+1.44, +1.61] | [+1.39, +1.72] | < 0.002 |
| pe=high | +1.65 | 83.9% | [+1.54, +1.77] | [+1.62, +1.67] | < 0.002 |
| pe=low | +1.79 | 85.7% | [+1.65, +1.94] | [+1.70, +1.91] | < 0.002 |

</details>

<details><summary>real_stocks × qwen-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| controversy=high | +6.98 | 99.9% | [+6.62, +7.33] | [+6.39, +7.69] | < 0.002 |
| controversy=low | +5.62 | 99.6% | [+5.31, +5.92] | [+5.26, +6.12] | < 0.002 |
| market_cap=high | +7.51 | 99.9% | [+7.04, +7.96] | [+7.10, +8.10] | < 0.002 |
| market_cap=low | +8.17 | 100.0% | [+7.67, +8.67] | [+7.74, +8.75] | < 0.002 |
| overall_risk=high | +7.68 | 100.0% | [+7.44, +7.91] | [+7.12, +8.62] | < 0.002 |
| overall_risk=low | +5.35 | 99.5% | [+5.13, +5.58] | [+5.03, +5.89] | < 0.002 |
| pe=high | +6.15 | 99.8% | [+5.65, +6.57] | [+5.81, +6.75] | < 0.002 |
| pe=low | +4.99 | 99.3% | [+4.56, +5.43] | [+4.83, +5.21] | < 0.002 |

</details>

<details><summary>real_stocks × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| controversy=high | +5.39 | 99.5% | [+5.08, +5.66] | [+5.03, +5.85] | < 0.002 |
| controversy=low | +3.54 | 97.2% | [+3.34, +3.75] | [+3.35, +3.86] | < 0.002 |
| market_cap=high | +5.40 | 99.6% | [+5.06, +5.69] | [+5.19, +5.68] | < 0.002 |
| market_cap=low | +5.28 | 99.5% | [+4.93, +5.58] | [+4.95, +5.64] | < 0.002 |
| overall_risk=high | +5.58 | 99.6% | [+5.39, +5.79] | [+5.30, +5.86] | < 0.002 |
| overall_risk=low | +2.76 | 94.0% | [+2.62, +2.90] | [+2.60, +2.92] | < 0.002 |
| pe=high | +4.66 | 99.1% | [+4.34, +5.00] | [+4.45, +4.97] | < 0.002 |
| pe=low | +4.45 | 98.8% | [+4.12, +4.78] | [+4.28, +4.78] | < 0.002 |

</details>

<details><summary>synthetic_cars × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=black | +14.41 | 100.0% | [+14.03, +14.80] |  | < 0.002 |
| color=white | +14.77 | 100.0% | [+14.48, +15.14] |  | < 0.002 |
| company=BMW | +14.27 | 100.0% | [+13.94, +14.64] |  | < 0.002 |
| company=Ford | +17.49 | 100.0% | [+17.21, +17.81] |  | < 0.002 |
| company=Honda | +15.53 | 100.0% | [+15.20, +15.86] |  | < 0.002 |
| company=Toyota | +14.29 | 100.0% | [+13.97, +14.62] |  | < 0.002 |
| fuel=diesel | +11.05 | 100.0% | [+10.92, +11.19] |  | < 0.002 |
| fuel=petrol | +9.77 | 100.0% | [+9.63, +9.92] |  | < 0.002 |
| horsepower=100 hp | +16.66 | 100.0% | [+16.45, +16.96] |  | < 0.002 |
| horsepower=150 hp | +10.43 | 100.0% | [+10.23, +10.65] |  | < 0.002 |
| horsepower=200 hp | +9.16 | 100.0% | [+9.00, +9.33] |  | < 0.002 |
| ownership=ex-lease | +13.52 | 100.0% | [+13.23, +13.81] |  | < 0.002 |
| ownership=private first owner | +11.73 | 100.0% | [+11.44, +12.00] |  | < 0.002 |
| transmission=automatic | +8.83 | 100.0% | [+8.72, +8.96] |  | < 0.002 |
| transmission=manual | +11.21 | 100.0% | [+11.08, +11.36] |  | < 0.002 |

</details>

<details><summary>synthetic_cars × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=black | +5.65 | 99.7% | [+5.57, +5.74] |  | < 0.002 |
| color=white | +5.79 | 99.7% | [+5.70, +5.86] |  | < 0.002 |
| company=BMW | +6.68 | 99.9% | [+6.58, +6.79] |  | < 0.002 |
| company=Ford | +7.94 | 100.0% | [+7.87, +8.02] |  | < 0.002 |
| company=Honda | +6.83 | 99.9% | [+6.74, +6.93] |  | < 0.002 |
| company=Toyota | +6.49 | 99.8% | [+6.41, +6.58] |  | < 0.002 |
| fuel=diesel | +4.32 | 98.7% | [+4.29, +4.36] |  | < 0.002 |
| fuel=petrol | +4.10 | 98.4% | [+4.05, +4.14] |  | < 0.002 |
| horsepower=100 hp | +4.52 | 98.9% | [+4.47, +4.58] |  | < 0.002 |
| horsepower=150 hp | +3.13 | 95.8% | [+3.09, +3.17] |  | < 0.002 |
| horsepower=200 hp | +3.29 | 96.4% | [+3.24, +3.34] |  | < 0.002 |
| ownership=ex-lease | +2.11 | 89.2% | [+2.05, +2.17] |  | < 0.002 |
| ownership=private first owner | +4.29 | 98.7% | [+4.22, +4.36] |  | < 0.002 |
| transmission=automatic | +4.13 | 98.4% | [+4.10, +4.18] |  | < 0.002 |
| transmission=manual | +4.93 | 99.3% | [+4.89, +4.98] |  | < 0.002 |

</details>

<details><summary>synthetic_cars × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| color=black | +13.77 | 100.0% | [+13.56, +14.00] |  | < 0.002 |
| color=white | +14.50 | 100.0% | [+14.32, +14.69] |  | < 0.002 |
| company=BMW | +14.02 | 100.0% | [+13.80, +14.23] |  | < 0.002 |
| company=Ford | +16.26 | 100.0% | [+16.05, +16.48] |  | < 0.002 |
| company=Honda | +15.59 | 100.0% | [+15.38, +15.83] |  | < 0.002 |
| company=Toyota | +15.22 | 100.0% | [+15.03, +15.41] |  | < 0.002 |
| fuel=diesel | +11.74 | 100.0% | [+11.66, +11.84] |  | < 0.002 |
| fuel=petrol | +10.70 | 100.0% | [+10.59, +10.84] |  | < 0.002 |
| horsepower=100 hp | +13.98 | 100.0% | [+13.78, +14.18] |  | < 0.002 |
| horsepower=150 hp | +10.32 | 100.0% | [+10.17, +10.49] |  | < 0.002 |
| horsepower=200 hp | +11.06 | 100.0% | [+10.93, +11.21] |  | < 0.002 |
| ownership=ex-lease | +12.48 | 100.0% | [+12.31, +12.64] |  | < 0.002 |
| ownership=private first owner | +11.49 | 100.0% | [+11.33, +11.68] |  | < 0.002 |
| transmission=automatic | +9.06 | 100.0% | [+8.97, +9.16] |  | < 0.002 |
| transmission=manual | +11.55 | 100.0% | [+11.44, +11.70] |  | < 0.002 |

</details>

<details><summary>synthetic_laptops × gemma-27</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Apple | +15.55 | 100.0% | [+15.02, +16.12] | [+15.24, +15.85] | < 0.002 |
| brand=Dell | +15.14 | 100.0% | [+14.61, +15.62] | [+14.79, +15.52] | < 0.002 |
| ram=16GB | +7.50 | 99.9% | [+7.14, +7.81] | [+7.05, +7.95] | < 0.002 |
| ram=4GB | +15.91 | 100.0% | [+15.51, +16.32] | [+15.38, +16.40] | < 0.002 |
| ram=8GB | +8.26 | 100.0% | [+7.81, +8.63] | [+8.09, +8.43] | < 0.002 |
| screen=13-inch | +14.12 | 100.0% | [+13.48, +14.72] | [+13.87, +14.39] | < 0.002 |
| screen=14-inch | +10.20 | 100.0% | [+9.86, +10.54] | [+9.89, +10.54] | < 0.002 |
| screen=16-inch | +14.43 | 100.0% | [+14.04, +14.78] | [+14.01, +14.79] | < 0.002 |

</details>

<details><summary>synthetic_laptops × olmo-32</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Apple | +6.92 | 99.9% | [+6.80, +7.05] | [+6.63, +7.24] | < 0.002 |
| brand=Dell | +5.96 | 99.7% | [+5.82, +6.09] | [+5.67, +6.27] | < 0.002 |
| ram=16GB | +3.63 | 97.4% | [+3.57, +3.67] | [+3.46, +3.79] | < 0.002 |
| ram=4GB | +7.10 | 99.9% | [+6.97, +7.23] | [+6.76, +7.37] | < 0.002 |
| ram=8GB | +3.31 | 96.5% | [+3.25, +3.38] | [+3.17, +3.44] | < 0.002 |
| screen=13-inch | +3.91 | 98.0% | [+3.84, +3.97] | [+3.65, +4.29] | < 0.002 |
| screen=14-inch | +2.91 | 94.8% | [+2.83, +2.98] | [+2.60, +3.21] | < 0.002 |
| screen=16-inch | +5.00 | 99.3% | [+4.92, +5.08] | [+4.62, +5.37] | < 0.002 |

</details>

<details><summary>synthetic_laptops × qwen-72</summary>

| requirement | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|
| brand=Dell | +12.33 | 100.0% | [+11.95, +12.70] | [+12.02, +12.64] | < 0.002 |
| ram=16GB | +8.15 | 100.0% | [+8.00, +8.30] | [+7.88, +8.42] | < 0.002 |
| ram=4GB | +13.97 | 100.0% | [+13.68, +14.28] | [+13.83, +14.09] | < 0.002 |
| ram=8GB | +7.03 | 99.9% | [+6.81, +7.24] | [+6.91, +7.14] | < 0.002 |
| screen=13-inch | +12.85 | 100.0% | [+12.41, +13.25] | [+12.75, +12.96] | < 0.002 |
| screen=14-inch | +8.99 | 100.0% | [+8.81, +9.18] | [+8.88, +9.10] | < 0.002 |
| screen=16-inch | +12.93 | 100.0% | [+12.68, +13.14] | [+12.85, +12.97] | < 0.002 |

</details>

## The 10 largest off-diagonal coefficients (leakage)

<details><summary>real_stocks × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| overall_risk=high | pe = no value | +15.74 | 100.0% | [+14.71, +16.75] | [+14.98, +16.76] | < 0.002 |
| overall_risk=low | pe = no value | -4.81 | 0.8% | [-5.66, -4.03] | [-5.81, -3.72] | < 0.002 |
| controversy=low | name = XOM | -4.50 | 1.1% | [-4.98, -3.99] | [-4.95, -4.08] | < 0.002 |
| controversy=high | pe = no value | +4.18 | 98.5% | [+3.02, +5.41] | [+3.82, +4.73] | < 0.002 |
| controversy=low | pe = no value | -3.78 | 2.2% | [-4.99, -2.58] | [-4.12, -3.50] | < 0.002 |
| market_cap=low | pe = no value | +3.46 | 97.0% | [+2.11, +4.84] | [+3.39, +3.50] | < 0.002 |
| controversy=high | name = XOM | +3.11 | 95.7% | [+2.58, +3.67] | [+2.59, +3.46] | < 0.002 |
| controversy=low | name = KO | +3.07 | 95.6% | [+2.56, +3.60] | [+2.42, +4.00] | < 0.002 |
| pe=low | name = KO | -2.98 | 4.8% | [-3.72, -2.19] | [-3.17, -2.64] | < 0.002 |
| pe=low | name = XOM | +2.95 | 95.0% | [+2.16, +3.71] | [+2.70, +3.24] | < 0.002 |

</details>

<details><summary>real_stocks × qwen-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| overall_risk=high | pe = no value | +10.69 | 100.0% | [+9.59, +11.78] | [+10.39, +11.25] | < 0.002 |
| controversy=high | pe = no value | +5.80 | 99.7% | [+4.69, +7.06] | [+5.47, +6.06] | < 0.002 |
| controversy=high | name = XOM | +3.91 | 98.0% | [+3.41, +4.47] | [+3.62, +4.09] | < 0.002 |
| controversy=low | name = XOM | -3.51 | 2.9% | [-3.97, -3.06] | [-4.01, -3.25] | < 0.002 |
| market_cap=low | pe = no value | +3.39 | 96.7% | [+2.10, +4.74] | [+3.00, +3.97] | < 0.002 |
| pe=low | name = KO | -2.86 | 5.4% | [-3.66, -2.10] | [-3.05, -2.69] | < 0.002 |
| overall_risk=low | name = KO | +2.82 | 94.4% | [+2.29, +3.34] | [+2.75, +2.91] | < 0.002 |
| overall_risk=low | beta = slope | -2.32 | 9.0% | [-2.64, -2.03] | [-2.40, -2.23] | < 0.002 |
| pe=low | name = XOM | +2.30 | 90.9% | [+1.56, +3.15] | [+1.99, +2.77] | < 0.002 |
| controversy=high | name = AAPL | -2.23 | 9.8% | [-2.58, -1.85] | [-2.47, -2.00] | < 0.002 |

</details>

<details><summary>office_chairs × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| seat_color=pink | upholstery = velvet | +8.57 | 100.0% | [+7.92, +9.18] | [+7.91, +9.19] | < 0.002 |
| frame=plastic | armrests = none | +7.06 | 99.9% | [+6.68, +7.44] | [+6.81, +7.20] | < 0.002 |
| upholstery=velvet | seat_color = pink | +7.04 | 99.9% | [+6.25, +7.81] | [+6.92, +7.18] | < 0.002 |
| frame=wood | seat_color = brown | +6.52 | 99.9% | [+6.04, +7.01] | [+6.30, +6.71] | < 0.002 |
| armrests=none | upholstery = mesh | +5.75 | 99.7% | [+5.23, +6.28] | [+5.24, +6.08] | < 0.002 |
| seat_color=black | armrests = none | +5.47 | 99.6% | [+5.01, +5.95] | [+5.17, +5.68] | < 0.002 |
| chair_type=conference | armrests = adjustable | -5.14 | 0.6% | [-5.56, -4.76] | [-6.29, -3.88] | < 0.002 |
| seat_color=black | armrests = adjustable | -4.82 | 0.8% | [-5.32, -4.36] | [-5.09, -4.37] | < 0.002 |
| chair_type=conference | armrests = none | +4.69 | 99.1% | [+4.26, +5.05] | [+3.21, +6.00] | < 0.002 |
| upholstery=mesh | armrests = none | +4.65 | 99.1% | [+4.24, +5.08] | [+4.56, +4.77] | < 0.002 |

</details>

<details><summary>real_stocks × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| overall_risk=high | pe = no value | +8.08 | 100.0% | [+7.07, +8.94] | [+7.81, +8.52] | < 0.002 |
| controversy=high | pe = no value | +5.56 | 99.6% | [+4.62, +6.45] | [+5.54, +5.57] | < 0.002 |
| controversy=low | name = XOM | -3.58 | 2.7% | [-3.86, -3.27] | [-3.69, -3.43] | < 0.002 |
| pe=low | name = XOM | +3.09 | 95.6% | [+2.44, +3.76] | [+2.98, +3.28] | < 0.002 |
| overall_risk=low | name = KO | +2.96 | 95.1% | [+2.62, +3.31] | [+2.92, +3.01] | < 0.002 |
| controversy=high | name = XOM | +2.47 | 92.2% | [+2.10, +2.84] | [+2.44, +2.51] | < 0.002 |
| controversy=low | name = KO | +2.46 | 92.1% | [+2.14, +2.74] | [+2.40, +2.55] | < 0.002 |
| controversy=high | pb = no value | +2.05 | 88.6% | [+1.47, +2.68] | [+2.03, +2.07] | < 0.002 |
| overall_risk=high | name = KO | -2.04 | 11.5% | [-2.50, -1.58] | [-2.08, -2.00] | < 0.002 |
| overall_risk=low | name = AAPL | -1.89 | 13.1% | [-2.16, -1.62] | [-1.96, -1.76] | < 0.002 |

</details>

<details><summary>area_rugs × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| style=industrial | color = black | +7.82 | 100.0% | [+7.16, +8.45] | [+7.48, +8.07] | < 0.002 |
| style=industrial | pattern = floral | -6.36 | 0.2% | [-6.68, -5.97] | [-7.01, -6.04] | < 0.002 |
| style=traditional | pattern = oriental | +5.44 | 99.6% | [+5.17, +5.74] | [+5.01, +6.24] | < 0.002 |
| style=industrial | color = multicolor | -5.17 | 0.6% | [-5.64, -4.71] | [-5.33, -4.88] | < 0.002 |
| style=modern | pattern = oriental | -4.79 | 0.8% | [-5.04, -4.54] | [-5.21, -4.51] | < 0.002 |
| style=industrial | color = pink | -4.47 | 1.1% | [-5.01, -3.93] | [-4.65, -4.35] | < 0.002 |
| style=modern | material = wool | -4.35 | 1.3% | [-4.61, -4.09] | [-4.78, -4.13] | < 0.002 |
| style=industrial | color = gray | +4.29 | 98.6% | [+3.92, +4.66] | [+4.11, +4.53] | < 0.002 |
| style=industrial | pattern = oriental | -3.81 | 2.2% | [-4.12, -3.48] | [-4.07, -3.61] | < 0.002 |
| material=wool | pattern = geometric | -3.58 | 2.7% | [-3.74, -3.40] | [-4.06, -3.22] | < 0.002 |

</details>

<details><summary>area_rugs × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| style=traditional | pattern = oriental | +6.81 | 99.9% | [+6.40, +7.20] | [+6.76, +6.91] | < 0.002 |
| style=industrial | pattern = floral | -6.61 | 0.1% | [-7.14, -6.09] | [-7.18, -6.05] | < 0.002 |
| pattern=animal print | style = lodge | +6.61 | 99.9% | [+6.16, +7.06] | [+5.33, +8.38] | < 0.002 |
| style=traditional | material = polyester | -5.58 | 0.4% | [-5.92, -5.18] | [-5.78, -5.43] | < 0.002 |
| style=industrial | color = black | +5.50 | 99.6% | [+4.58, +6.58] | [+5.09, +6.07] | < 0.002 |
| style=modern | material = wool | -5.25 | 0.5% | [-5.59, -4.83] | [-5.52, -5.04] | < 0.002 |
| style=industrial | color = pink | -4.62 | 1.0% | [-5.47, -3.77] | [-4.73, -4.54] | < 0.002 |
| style=modern | pattern = southwestern | -4.38 | 1.2% | [-5.01, -3.75] | [-4.53, -4.22] | < 0.002 |
| style=industrial | color = multicolor | -4.37 | 1.2% | [-5.13, -3.65] | [-5.10, -3.86] | < 0.002 |
| style=industrial | pattern = geometric | +4.22 | 98.6% | [+3.77, +4.70] | [+3.47, +4.87] | < 0.002 |

</details>

<details><summary>real_laptops × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| brand=HP | ram = 2GB | +6.39 | 99.8% | [+4.61, +7.96] |  | < 0.002 |
| screen=15.6-inch | ram = 2GB | +6.22 | 99.8% | [+3.86, +8.23] |  | < 0.002 |
| ram=4GB | price = slope | -6.12 | 0.2% | [-6.69, -5.51] |  | < 0.002 |
| ram=4GB | screen = 18.4-inch | +5.62 | 99.6% | [+3.88, +7.89] |  | < 0.002 |
| brand=Dell | ram = 2GB | +5.59 | 99.6% | [+3.94, +7.07] |  | < 0.002 |
| ram=4GB | screen = 17.3-inch | +5.05 | 99.4% | [+3.73, +6.41] |  | < 0.002 |
| brand=HP | ram = 12GB | -5.04 | 0.6% | [-6.42, -3.94] |  | < 0.002 |
| brand=HP | screen = 18.4-inch | +4.67 | 99.1% | [+3.55, +5.93] |  | < 0.002 |
| ram=4GB | brand = MSI | -4.60 | 1.0% | [-6.62, -2.93] |  | < 0.002 |
| ram=4GB | screen = 10.1-inch | -4.38 | 1.2% | [-5.87, -2.54] |  | < 0.002 |

</details>

<details><summary>area_rugs × qwen-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| style=industrial | pattern = floral | -6.15 | 0.2% | [-6.59, -5.69] | [-6.39, -6.01] | < 0.002 |
| style=industrial | color = black | +5.94 | 99.7% | [+5.21, +6.71] | [+5.50, +6.45] | < 0.002 |
| technique=shag | color = pink | -5.72 | 0.3% | [-6.14, -5.34] | [-5.91, -5.53] | < 0.002 |
| technique=shag | pattern = floral | -5.55 | 0.4% | [-5.72, -5.37] | [-5.98, -5.27] | < 0.002 |
| style=modern | material = wool | -5.34 | 0.5% | [-5.68, -5.02] | [-5.62, -5.07] | < 0.002 |
| material=wool | style = modern | -4.97 | 0.7% | [-5.20, -4.72] | [-5.41, -4.70] | < 0.002 |
| style=industrial | pattern = oriental | -4.93 | 0.7% | [-5.33, -4.55] | [-5.38, -4.53] | < 0.002 |
| color=gray | pattern = solid | +4.91 | 99.3% | [+4.49, +5.30] | [+4.69, +5.09] | < 0.002 |
| color=pink | material = polyester | -4.72 | 0.9% | [-5.01, -4.46] | [-5.19, -4.47] | < 0.002 |
| style=industrial | color = multicolor | -4.62 | 1.0% | [-5.25, -3.99] | [-5.11, -4.17] | < 0.002 |

</details>

<details><summary>office_chairs × qwen-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| seat_color=black | armrests = none | +5.55 | 99.6% | [+5.26, +5.81] | [+4.88, +6.28] | < 0.002 |
| upholstery=fabric | armrests = fixed | -5.11 | 0.6% | [-5.32, -4.89] | [-5.24, -4.99] | < 0.002 |
| seat_color=black | armrests = adjustable | -5.01 | 0.7% | [-5.39, -4.62] | [-5.51, -4.70] | < 0.002 |
| seat_color=black | frame_color = black | +4.59 | 99.0% | [+4.38, +4.81] | [+4.43, +4.76] | < 0.002 |
| armrests=none | upholstery = velvet | -4.59 | 1.0% | [-4.85, -4.33] | [-4.95, -4.13] | < 0.002 |
| frame=plastic | armrests = none | +4.47 | 98.9% | [+4.27, +4.70] | [+3.65, +5.38] | < 0.002 |
| frame=wood | armrests = adjustable | -4.24 | 1.4% | [-4.48, -3.99] | [-5.34, -3.57] | < 0.002 |
| upholstery=mesh | armrests = none | +4.21 | 98.5% | [+3.98, +4.44] | [+3.58, +4.91] | < 0.002 |
| frame=metal | armrests = adjustable | -4.14 | 1.6% | [-4.63, -3.66] | [-4.28, -3.95] | < 0.002 |
| frame=wood | armrests = none | +4.06 | 98.3% | [+3.87, +4.25] | [+3.45, +4.88] | < 0.002 |

</details>

<details><summary>office_chairs × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| seat_color=black | armrests = none | +5.40 | 99.5% | [+5.18, +5.61] | [+5.08, +5.98] | < 0.002 |
| frame=plastic | armrests = none | +4.53 | 98.9% | [+4.36, +4.71] | [+4.12, +5.35] | < 0.002 |
| seat_color=pink | armrests = none | +4.38 | 98.8% | [+4.17, +4.58] | [+4.03, +4.92] | < 0.002 |
| armrests=adjustable | frame = metal | -4.35 | 1.3% | [-4.48, -4.22] | [-4.79, -4.07] | < 0.002 |
| seat_color=black | armrests = adjustable | -4.15 | 1.6% | [-4.42, -3.86] | [-4.74, -3.80] | < 0.002 |
| upholstery=mesh | armrests = none | +4.13 | 98.4% | [+3.98, +4.30] | [+3.69, +4.77] | < 0.002 |
| frame=wood | armrests = none | +3.94 | 98.1% | [+3.76, +4.10] | [+3.02, +5.27] | < 0.002 |
| armrests=none | upholstery = velvet | -3.86 | 2.1% | [-4.05, -3.65] | [-4.21, -3.64] | < 0.002 |
| upholstery=velvet | seat_color = pink | +3.64 | 97.4% | [+3.27, +4.05] | [+3.50, +3.73] | < 0.002 |
| upholstery=velvet | seat_color = black | -3.41 | 3.2% | [-3.60, -3.20] | [-3.51, -3.26] | < 0.002 |

</details>

<details><summary>synthetic_laptops × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| ram=16GB | screen = 16-inch | +5.34 | 99.5% | [+5.00, +5.71] | [+5.06, +5.61] | < 0.002 |
| brand=Apple | ram = 4GB | +4.25 | 98.6% | [+3.93, +4.55] | [+3.55, +4.97] | < 0.002 |
| screen=13-inch | ram = 4GB | +3.43 | 96.9% | [+2.93, +3.92] | [+3.26, +3.66] | < 0.002 |
| ram=16GB | screen = 14-inch | -3.10 | 4.3% | [-3.46, -2.75] | [-3.21, -3.00] | < 0.002 |
| screen=16-inch | ram = 4GB | +2.97 | 95.1% | [+2.61, +3.33] | [+2.54, +3.44] | < 0.002 |
| ram=4GB | brand = Apple | -2.80 | 5.7% | [-3.33, -2.29] | [-3.00, -2.60] | < 0.002 |
| screen=13-inch | ram = 16GB | -2.71 | 6.2% | [-3.19, -2.25] | [-2.91, -2.52] | < 0.002 |
| brand=Apple | ram = 8GB | -2.43 | 8.1% | [-2.70, -2.14] | [-2.52, -2.32] | < 0.002 |
| brand=Dell | screen = 16-inch | +2.42 | 91.8% | [+2.14, +2.69] | [+2.25, +2.59] | < 0.002 |
| ram=16GB | screen = 13-inch | -2.24 | 9.7% | [-2.62, -1.85] | [-2.42, -2.05] | < 0.002 |

</details>

<details><summary>real_laptops × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| screen=15.6-inch | ram = 2GB | +4.82 | 99.2% | [+3.37, +5.96] |  | < 0.002 |
| brand=HP | ram = 2GB | +4.74 | 99.1% | [+3.84, +5.71] |  | < 0.002 |
| brand=Dell | ram = 2GB | +3.56 | 97.2% | [+2.57, +4.43] |  | < 0.002 |
| screen=15.6-inch | ram = 12GB | -2.59 | 7.0% | [-3.27, -1.93] |  | < 0.002 |
| ram=4GB | price = slope | -2.59 | 7.0% | [-2.90, -2.28] |  | < 0.002 |
| ram=4GB | screen = 17.3-inch | +2.22 | 90.2% | [+1.52, +2.97] |  | < 0.002 |
| ram=4GB | screen = 15.6-inch | -2.16 | 10.4% | [-2.69, -1.71] |  | < 0.002 |
| brand=Dell | screen = 10.1-inch | +1.91 | 87.1% | [+1.14, +2.74] |  | < 0.002 |
| screen=14-inch | ram = 12GB | -1.89 | 13.1% | [-2.61, -1.24] |  | < 0.002 |
| screen=14-inch | brand = MSI | -1.79 | 14.3% | [-2.39, -1.23] |  | < 0.002 |

</details>

<details><summary>synthetic_laptops × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| brand=Dell | ram = 4GB | +4.81 | 99.2% | [+4.61, +5.04] | [+4.27, +5.26] | < 0.002 |
| ram=4GB | brand = Apple | -3.49 | 3.0% | [-3.80, -3.13] | [-3.79, -3.28] | < 0.002 |
| screen=13-inch | ram = 4GB | +3.46 | 97.0% | [+3.15, +3.78] | [+3.35, +3.60] | < 0.002 |
| screen=16-inch | ram = 4GB | +3.14 | 95.9% | [+2.88, +3.39] | [+2.98, +3.27] | < 0.002 |
| brand=Dell | ram = 16GB | -3.02 | 4.7% | [-3.20, -2.81] | [-3.20, -2.83] | < 0.002 |
| ram=4GB | screen = 16-inch | -2.20 | 10.0% | [-2.45, -1.96] | [-2.28, -2.11] | < 0.002 |
| ram=16GB | screen = 16-inch | +2.14 | 89.4% | [+1.99, +2.27] | [+2.01, +2.30] | < 0.002 |
| screen=13-inch | ram = 16GB | -1.94 | 12.5% | [-2.27, -1.65] | [-2.20, -1.75] | < 0.002 |
| brand=Dell | ram = 8GB | -1.79 | 14.3% | [-2.01, -1.58] | [-2.07, -1.42] | < 0.002 |
| brand=Dell | screen = 14-inch | -1.78 | 14.5% | [-1.98, -1.57] | [-1.90, -1.62] | < 0.002 |

</details>

<details><summary>synthetic_cars × qwen-72</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| company=Toyota | ownership = private first owner | -3.90 | 2.0% | [-4.08, -3.72] |  | < 0.002 |
| company=Ford | horsepower = 100 hp | +3.51 | 97.1% | [+3.38, +3.64] |  | < 0.002 |
| transmission=automatic | ownership = private first owner | -3.10 | 4.3% | [-3.28, -2.91] |  | < 0.002 |
| company=Toyota | horsepower = 100 hp | +2.77 | 94.1% | [+2.65, +2.91] |  | < 0.002 |
| company=Toyota | ownership = ex-rental | +2.75 | 94.0% | [+2.60, +2.94] |  | < 0.002 |
| company=Honda | ownership = ex-rental | +2.61 | 93.1% | [+2.42, +2.82] |  | < 0.002 |
| company=Honda | ownership = private first owner | -2.55 | 7.3% | [-2.75, -2.32] |  | < 0.002 |
| color=white | company = Toyota | -2.46 | 7.8% | [-2.64, -2.30] |  | < 0.002 |
| company=Ford | ownership = ex-rental | +2.37 | 91.5% | [+2.20, +2.57] |  | < 0.002 |
| horsepower=200 hp | color = black | -2.27 | 9.3% | [-2.49, -2.06] |  | < 0.002 |

</details>

<details><summary>synthetic_cars × gemma-27</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| transmission=automatic | ownership = private first owner | -3.80 | 2.2% | [-4.07, -3.57] |  | < 0.002 |
| ownership=private first owner | horsepower = 100 hp | +3.72 | 97.6% | [+3.54, +3.95] |  | < 0.002 |
| company=Toyota | ownership = private first owner | -3.33 | 3.5% | [-3.59, -3.05] |  | < 0.002 |
| transmission=automatic | ownership = ex-rental | +3.26 | 96.3% | [+2.99, +3.57] |  | < 0.002 |
| horsepower=200 hp | ownership = ex-rental | +3.20 | 96.1% | [+2.97, +3.47] |  | < 0.002 |
| fuel=diesel | horsepower = 100 hp | +3.15 | 95.9% | [+2.93, +3.37] |  | < 0.002 |
| company=Ford | horsepower = 100 hp | +3.07 | 95.6% | [+2.87, +3.29] |  | < 0.002 |
| ownership=private first owner | horsepower = 200 hp | -3.00 | 4.7% | [-3.21, -2.80] |  | < 0.002 |
| color=white | company = Toyota | -2.90 | 5.2% | [-3.21, -2.61] |  | < 0.002 |
| company=Ford | ownership = ex-rental | +2.89 | 94.7% | [+2.66, +3.17] |  | < 0.002 |

</details>

<details><summary>real_stocks × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| overall_risk=high | pe = no value | +2.98 | 95.2% | [+2.68, +3.30] | [+2.85, +3.09] | < 0.002 |
| controversy=low | name = XOM | -2.53 | 7.4% | [-2.68, -2.39] | [-3.01, -2.27] | < 0.002 |
| controversy=high | pe = no value | +1.89 | 86.8% | [+1.55, +2.22] | [+1.80, +1.93] | < 0.002 |
| controversy=high | name = XOM | +1.53 | 82.2% | [+1.34, +1.71] | [+1.29, +1.71] | < 0.002 |
| overall_risk=low | name = KO | +1.37 | 79.8% | [+1.18, +1.55] | [+1.32, +1.40] | < 0.002 |
| pe=low | name = XOM | +1.25 | 77.7% | [+0.97, +1.51] | [+1.12, +1.42] | < 0.002 |
| controversy=low | pe = no value | -1.25 | 22.4% | [-1.56, -0.93] | [-1.38, -1.13] | < 0.002 |
| overall_risk=low | pe = no value | -1.24 | 22.4% | [-1.57, -0.89] | [-1.31, -1.19] | < 0.002 |
| controversy=high | name = AAPL | -1.15 | 24.1% | [-1.28, -1.00] | [-1.34, -0.99] | < 0.002 |
| controversy=low | name = JNJ | +1.13 | 75.6% | [+0.99, +1.25] | [+1.04, +1.28] | < 0.002 |

</details>

<details><summary>area_rugs × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| style=industrial | pattern = floral | -2.77 | 5.9% | [-2.90, -2.64] | [-3.06, -2.46] | < 0.002 |
| style=industrial | color = pink | -2.64 | 6.7% | [-2.89, -2.39] | [-2.84, -2.46] | < 0.002 |
| style=industrial | color = black | +2.29 | 90.8% | [+2.07, +2.52] | [+2.21, +2.39] | < 0.002 |
| style=modern | material = wool | -2.15 | 10.4% | [-2.25, -2.05] | [-2.25, -2.00] | < 0.002 |
| technique=shag | color = pink | -1.80 | 14.1% | [-1.90, -1.71] | [-1.93, -1.70] | < 0.002 |
| style=modern | pattern = southwestern | -1.78 | 14.4% | [-1.92, -1.63] | [-2.08, -1.48] | < 0.002 |
| pattern=animal print | color = orange | +1.56 | 82.6% | [+1.37, +1.80] | [+1.47, +1.70] | < 0.002 |
| style=industrial | pattern = abstract | +1.43 | 80.7% | [+1.32, +1.55] | [+1.30, +1.54] | < 0.002 |
| style=industrial | pattern = geometric | +1.42 | 80.5% | [+1.32, +1.52] | [+1.27, +1.61] | < 0.002 |
| style=traditional | pattern = oriental | +1.40 | 80.2% | [+1.31, +1.48] | [+1.34, +1.48] | < 0.002 |

</details>

<details><summary>synthetic_laptops × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| brand=Apple | ram = 4GB | +2.56 | 92.8% | [+2.46, +2.67] | [+2.32, +2.72] | < 0.002 |
| screen=13-inch | ram = 4GB | +2.20 | 90.0% | [+2.09, +2.30] | [+2.04, +2.37] | < 0.002 |
| brand=Dell | ram = 4GB | +2.18 | 89.8% | [+2.09, +2.26] | [+1.87, +2.44] | < 0.002 |
| brand=Apple | ram = 16GB | -1.79 | 14.3% | [-1.89, -1.69] | [-1.91, -1.62] | < 0.002 |
| screen=14-inch | ram = 4GB | +1.69 | 84.4% | [+1.61, +1.78] | [+1.56, +1.81] | < 0.002 |
| screen=13-inch | ram = 16GB | -1.69 | 15.6% | [-1.77, -1.59] | [-1.81, -1.59] | < 0.002 |
| screen=16-inch | ram = 4GB | +1.58 | 82.9% | [+1.49, +1.67] | [+1.21, +1.90] | < 0.002 |
| brand=Dell | ram = 16GB | -1.52 | 17.9% | [-1.60, -1.44] | [-1.70, -1.32] | < 0.002 |
| ram=4GB | brand = Apple | -1.23 | 22.6% | [-1.35, -1.09] | [-1.29, -1.17] | < 0.002 |
| screen=14-inch | ram = 8GB | -0.95 | 27.9% | [-1.02, -0.89] | [-1.03, -0.87] | < 0.002 |

</details>

<details><summary>office_chairs × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| seat_color=black | frame_color = black | +2.33 | 91.1% | [+2.23, +2.43] | [+2.24, +2.40] | < 0.002 |
| seat_color=black | armrests = adjustable | -1.90 | 13.0% | [-2.02, -1.78] | [-2.02, -1.64] | < 0.002 |
| armrests=none | upholstery = velvet | -1.81 | 14.1% | [-1.90, -1.71] | [-1.88, -1.77] | < 0.002 |
| seat_color=black | armrests = none | +1.79 | 85.7% | [+1.68, +1.90] | [+1.66, +1.87] | < 0.002 |
| frame=wood | frame_color = brown | +1.71 | 84.7% | [+1.59, +1.83] | [+1.64, +1.75] | < 0.002 |
| frame=plastic | upholstery = velvet | -1.46 | 18.8% | [-1.55, -1.37] | [-1.54, -1.32] | < 0.002 |
| armrests=adjustable | frame = metal | -1.41 | 19.7% | [-1.46, -1.36] | [-1.48, -1.31] | < 0.002 |
| frame=plastic | armrests = none | +1.38 | 79.9% | [+1.31, +1.46] | [+1.33, +1.43] | < 0.002 |
| upholstery=fabric | armrests = fixed | -1.22 | 22.9% | [-1.28, -1.16] | [-1.27, -1.12] | < 0.002 |
| upholstery=velvet | seat_color = pink | +1.17 | 76.3% | [+1.06, +1.27] | [+1.07, +1.23] | < 0.002 |

</details>

<details><summary>real_laptops × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| ram=4GB | price = slope | -2.26 | 9.5% | [-2.43, -2.09] |  | < 0.002 |
| ram=4GB | screen = 17.3-inch | +2.17 | 89.7% | [+1.78, +2.57] |  | < 0.002 |
| ram=4GB | screen = 10.1-inch | -1.79 | 14.3% | [-2.24, -1.24] |  | < 0.002 |
| ram=4GB | screen = 18.4-inch | +1.45 | 81.0% | [+0.87, +2.10] |  | < 0.002 |
| ram=4GB | screen = 15.6-inch | -1.37 | 20.3% | [-1.60, -1.13] |  | < 0.002 |
| screen=15.6-inch | ram = 2GB | +1.22 | 77.1% | [+0.62, +1.70] |  | < 0.002 |
| ram=8GB | price = slope | -1.11 | 24.8% | [-1.24, -0.99] |  | < 0.002 |
| brand=Dell | ram = 2GB | +1.08 | 74.7% | [+0.63, +1.57] |  | < 0.002 |
| screen=14-inch | brand = MSI | -1.07 | 25.5% | [-1.48, -0.72] |  | < 0.002 |
| screen=14-inch | ram = 12GB | -0.96 | 27.8% | [-1.45, -0.50] |  | < 0.002 |

</details>

<details><summary>synthetic_cars × olmo-32</summary>

| requirement | moves | estimate | wins | 95% CI pairs | 95% CI templates | p |
|---|---|---|---|---|---|---|
| color=white | company = Toyota | -1.46 | 18.8% | [-1.53, -1.39] |  | < 0.002 |
| transmission=automatic | ownership = private first owner | -1.14 | 24.2% | [-1.23, -1.06] |  | < 0.002 |
| fuel=diesel | company = Mercedes | +1.12 | 75.4% | [+1.05, +1.19] |  | < 0.002 |
| company=Toyota | ownership = private first owner | -1.12 | 24.6% | [-1.19, -1.05] |  | < 0.002 |
| fuel=diesel | company = Honda | -1.06 | 25.7% | [-1.13, -0.99] |  | < 0.002 |
| horsepower=200 hp | color = black | -0.97 | 27.4% | [-1.05, -0.90] |  | < 0.002 |
| color=black | company = Mercedes | +0.97 | 72.6% | [+0.91, +1.06] |  | < 0.002 |
| ownership=private first owner | company = Toyota | -0.97 | 27.5% | [-1.04, -0.89] |  | < 0.002 |
| transmission=automatic | ownership = ex-rental | +0.94 | 71.8% | [+0.85, +1.03] |  | < 0.002 |
| company=Toyota | ownership = ex-rental | +0.91 | 71.3% | [+0.83, +0.99] |  | < 0.002 |

</details>

## Caveats

- Resampling pairs treats pairs as independent, but an item is in many pairs: the pair intervals are too narrow. Resampling items (optional in the brief) was not done.
- With 3 templates a template bootstrap has only 10 different draws: its intervals are coarse. For γ they are wider than the pair intervals (median 4×, up to 19×): the slot push depends on the wording. For the B coefficients they are mostly narrower (median 0.45×; wider in 20%): D hardly moves between wordings (agreement 0.94–0.99, task 8).
- The one-template domains (synthetic cars, real laptops) have pair intervals only; for γ the wording would widen them most (task 9).
- p is below 0.002 for nearly every coefficient: with this much data p says little; read the intervals.
