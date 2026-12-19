# The numbers behind the four figures (written by scripts/tmp_1219_links/decision.py)

## 1. Held-out D, pooled per LLM (GRUM)

| model | link | pairs | rmse_D | top_bin_pred | top_bin_obs |
|---|---|---|---|---|---|
| gemma-27 | identity | 54748 | 7.60 | 35.06 | 24.02 |
| gemma-27 | tanh_in | 54748 | 5.11 | 22.80 | 23.62 |
| olmo-32 | identity | 54178 | 1.95 | 13.06 | 10.80 |
| olmo-32 | tanh_in | 54178 | 1.55 | 10.76 | 10.72 |
| qwen-32 | identity | 21765 | 6.92 | 36.92 | 29.59 |
| qwen-32 | tanh_in | 21765 | 5.89 | 29.99 | 29.77 |
| qwen-72 | identity | 54748 | 5.21 | 31.92 | 25.41 |
| qwen-72 | tanh_in | 54748 | 4.23 | 25.57 | 25.19 |

## 2. Held-out gain of the cap, % (GRUM; Y = both orders, D = the difference only)

| domain | model | gain_cap | gain_D_cap | gain_best | mse_id | mse_cap |
|---|---|---|---|---|---|---|
| area_rugs | qwen-72 | 7.6 | 14.6 | 11.4 | 39.7 | 36.7 |
| real_laptops | olmo-32 | 8.9 | 12.9 | 10.8 | 6.3 | 5.8 |
| office_chairs | qwen-72 | 9.1 | 18.6 | 12.0 | 32.6 | 29.7 |
| real_laptops | qwen-72 | 10.9 | 13.8 | 11.1 | 31.4 | 28.0 |
| office_chairs | qwen-32 | 11.5 | 19.0 | 13.3 | 50.0 | 44.2 |
| synthetic_laptops | olmo-32 | 12.3 | 12.7 | 12.3 | 3.2 | 2.8 |
| synthetic_laptops | qwen-72 | 12.8 | 26.4 | 24.1 | 34.4 | 30.0 |
| real_stocks | olmo-32 | 13.7 | 23.1 | 15.7 | 9.4 | 8.1 |
| real_stocks | qwen-72 | 14.7 | 21.5 | 17.9 | 45.3 | 38.7 |
| area_rugs | olmo-32 | 15.0 | 18.1 | 15.0 | 6.4 | 5.4 |
| real_stocks | qwen-32 | 20.4 | 29.5 | 22.8 | 89.9 | 71.6 |
| office_chairs | olmo-32 | 22.1 | 25.5 | 22.1 | 6.4 | 5.0 |
| area_rugs | qwen-32 | 22.9 | 31.2 | 23.5 | 64.1 | 49.4 |
| real_laptops | gemma-27 | 23.6 | 29.6 | 23.7 | 87.1 | 66.6 |
| real_stocks | gemma-27 | 30.0 | 42.9 | 30.0 | 102.8 | 71.9 |
| synthetic_cars | qwen-72 | 34.3 | 52.5 | 37.8 | 38.1 | 25.0 |
| office_chairs | gemma-27 | 39.1 | 58.1 | 39.6 | 77.3 | 47.0 |
| synthetic_laptops | gemma-27 | 42.8 | 57.7 | 44.7 | 84.8 | 48.5 |
| synthetic_cars | olmo-32 | 45.0 | 62.0 | 45.0 | 4.9 | 2.7 |
| synthetic_cars | gemma-27 | 47.4 | 61.4 | 47.6 | 93.3 | 49.0 |
| area_rugs | gemma-27 | 53.0 | 52.9 | 53.7 | 89.8 | 42.2 |

## 3. Median long / (two short), BT-full per run, and the noise-only band

| domain | model | ratio_id | ratio_cap | noise_lo | noise_hi | noise_mid |
|---|---|---|---|---|---|---|
| office_chairs | olmo-32 | 0.911 | 0.993 | 0.986 | 0.990 | 0.988 |
| area_rugs | olmo-32 | 0.904 | 0.978 | 0.984 | 0.993 | 0.988 |
| area_rugs | qwen-72 | 0.889 | 0.972 | 0.989 | 0.996 | 0.993 |
| office_chairs | qwen-72 | 0.883 | 0.961 | 0.986 | 0.991 | 0.988 |
| synthetic_laptops | olmo-32 | 0.875 | 0.966 | 0.989 | 0.993 | 0.991 |
| synthetic_cars | olmo-32 | 0.853 | 0.985 | 0.990 | 0.992 | 0.991 |
| office_chairs | qwen-32 | 0.853 | 0.951 | 0.986 | 0.990 | 0.988 |
| area_rugs | qwen-32 | 0.851 | 0.967 | 0.990 | 0.997 | 0.993 |
| real_laptops | olmo-32 | 0.845 | 0.927 | 0.989 | 0.993 | 0.991 |
| synthetic_cars | qwen-72 | 0.839 | 0.975 | 0.998 | 0.998 | 0.998 |
| synthetic_laptops | qwen-72 | 0.838 | 0.921 | 0.993 | 0.996 | 0.994 |
| area_rugs | gemma-27 | 0.835 | 1.005 | 0.973 | 0.986 | 0.980 |
| real_laptops | qwen-72 | 0.826 | 0.950 | 0.997 | 0.999 | 0.998 |
| real_stocks | olmo-32 | 0.799 | 0.893 | 0.988 | 0.993 | 0.991 |
| office_chairs | gemma-27 | 0.763 | 0.993 | 0.983 | 0.988 | 0.985 |
| real_stocks | qwen-32 | 0.762 | 0.908 | 0.990 | 0.994 | 0.992 |
| real_stocks | qwen-72 | 0.760 | 0.904 | 0.994 | 0.997 | 0.995 |
| real_stocks | gemma-27 | 0.688 | 0.965 | 0.984 | 0.989 | 0.987 |
| synthetic_laptops | gemma-27 | 0.680 | 0.995 | 0.989 | 0.994 | 0.992 |
| real_laptops | gemma-27 | 0.666 | 0.985 | 0.998 | 1.000 | 0.999 |
| synthetic_cars | gemma-27 | 0.653 | 1.001 | 0.998 | 0.999 | 0.999 |

## 4. Leakage coefficients that flip sign, per report

| domain | model | coefs | flips | flips_clear | clear | max_abs_dp_flip |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 454 | 121 | 65 | 310 | 0.485 |
| area_rugs | olmo-32 | 454 | 60 | 24 | 350 | 0.181 |
| area_rugs | qwen-32 | 454 | 85 | 44 | 334 | 0.497 |
| area_rugs | qwen-72 | 454 | 45 | 14 | 339 | 0.473 |
| office_chairs | gemma-27 | 306 | 45 | 20 | 219 | 0.455 |
| office_chairs | olmo-32 | 306 | 47 | 21 | 251 | 0.126 |
| office_chairs | qwen-32 | 306 | 38 | 13 | 234 | 0.258 |
| office_chairs | qwen-72 | 306 | 26 | 9 | 252 | 0.180 |
| real_laptops | gemma-27 | 82 | 21 | 8 | 58 | 0.498 |
| real_laptops | olmo-32 | 82 | 15 | 7 | 49 | 0.310 |
| real_laptops | qwen-72 | 82 | 17 | 5 | 56 | 0.226 |
| real_stocks | gemma-27 | 118 | 26 | 5 | 76 | 0.267 |
| real_stocks | olmo-32 | 118 | 7 | 1 | 94 | 0.056 |
| real_stocks | qwen-32 | 118 | 19 | 8 | 80 | 0.337 |
| real_stocks | qwen-72 | 118 | 15 | 4 | 89 | 0.146 |
| synthetic_cars | gemma-27 | 297 | 106 | 73 | 236 | 0.405 |
| synthetic_cars | olmo-32 | 297 | 119 | 93 | 251 | 0.258 |
| synthetic_cars | qwen-72 | 297 | 79 | 64 | 250 | 0.388 |
| synthetic_laptops | gemma-27 | 60 | 20 | 13 | 46 | 0.469 |
| synthetic_laptops | olmo-32 | 60 | 3 | 0 | 49 | 0.010 |
| synthetic_laptops | qwen-72 | 54 | 4 | 3 | 49 | 0.304 |

