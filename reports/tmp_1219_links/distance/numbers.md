# The numbers of distance/ (written by scripts/tmp_1219_links/distgrum_report.py)

## 1a. Held-out gain in the MSE of D over plain GRUM, %

| domain | model | identity | tanh | count | tv | l1 |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 0.0 | 43.6 | 2.0 | 64.3 | 50.0 |
| area_rugs | olmo-32 | 0.0 | 17.2 | 0.5 | 52.4 | 24.3 |
| area_rugs | qwen-32 | 0.0 | 31.3 | 4.3 | 62.2 | 45.0 |
| area_rugs | qwen-72 | 0.0 | 15.0 | 3.3 | 61.3 | 28.8 |
| office_chairs | gemma-27 | 0.0 | 58.8 | 3.0 | 51.2 | 60.6 |
| office_chairs | olmo-32 | 0.0 | 15.9 | 2.7 | 40.8 | 30.8 |
| office_chairs | qwen-32 | 0.0 | 19.1 | 3.2 | 40.7 | 30.7 |
| office_chairs | qwen-72 | 0.0 | 18.3 | 4.9 | 38.5 | 31.3 |
| real_laptops | gemma-27 | 0.0 | 29.5 | 3.3 | 19.3 | 28.0 |
| real_laptops | olmo-32 | 0.0 | 14.0 | 2.1 | 15.7 | 15.6 |
| real_laptops | qwen-72 | 0.0 | 14.1 | 5.7 | 26.2 | 21.2 |
| real_stocks | gemma-27 | 0.0 | 39.4 | 0.0 | 19.7 | 66.1 |
| real_stocks | olmo-32 | 0.0 | 19.2 | -0.0 | 22.9 | 50.1 |
| real_stocks | qwen-32 | 0.0 | 26.0 | 0.3 | 24.2 | 70.6 |
| real_stocks | qwen-72 | 0.0 | 21.5 | 0.3 | 20.6 | 59.3 |
| synthetic_cars | gemma-27 | 0.0 | 61.3 | 2.9 | 57.6 | 66.3 |
| synthetic_cars | olmo-32 | 0.0 | 61.9 | 3.3 | 62.7 | 64.0 |
| synthetic_cars | qwen-72 | 0.0 | 52.5 | 4.4 | 55.1 | 59.3 |
| synthetic_laptops | gemma-27 | 0.0 | 53.3 | 4.6 | 43.5 | 63.3 |
| synthetic_laptops | olmo-32 | 0.0 | 12.2 | 10.0 | 3.5 | 20.8 |
| synthetic_laptops | qwen-72 | 0.0 | 31.4 | 11.9 | 21.6 | 43.3 |

## 1b. The same WITHOUT leakage (against plain GRUM WITH leakage)

| domain | model | identity | tanh | count | tv | l1 |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | -36.7 | 10.7 | -34.4 | 18.6 | 15.6 |
| area_rugs | olmo-32 | -51.6 | -15.8 | -50.7 | 0.8 | -6.0 |
| area_rugs | qwen-32 | -45.7 | 10.4 | -40.2 | 25.9 | 24.0 |
| area_rugs | qwen-72 | -54.6 | -16.5 | -50.7 | 4.9 | -1.7 |
| office_chairs | gemma-27 | -53.2 | 0.5 | -51.8 | -2.4 | 3.1 |
| office_chairs | olmo-32 | -59.7 | -17.5 | -58.4 | -10.2 | -3.0 |
| office_chairs | qwen-32 | -51.9 | -8.5 | -49.8 | -0.6 | 3.9 |
| office_chairs | qwen-72 | -58.3 | -16.5 | -55.5 | -11.5 | -4.3 |
| real_laptops | gemma-27 | -12.8 | 11.6 | -9.1 | 1.5 | 7.2 |
| real_laptops | olmo-32 | -18.6 | -5.4 | -15.8 | -12.1 | -9.5 |
| real_laptops | qwen-72 | -9.8 | 5.9 | -3.7 | 5.5 | 8.2 |
| real_stocks | gemma-27 | -46.8 | -13.4 | -46.6 | -33.3 | 6.6 |
| real_stocks | olmo-32 | -65.0 | -37.6 | -65.0 | -49.2 | -18.0 |
| real_stocks | qwen-32 | -35.2 | 5.1 | -34.8 | -12.9 | 36.4 |
| real_stocks | qwen-72 | -40.8 | -6.1 | -40.5 | -19.5 | 23.4 |
| synthetic_cars | gemma-27 | -22.5 | 51.3 | -18.6 | 48.9 | 56.7 |
| synthetic_cars | olmo-32 | -47.7 | 48.2 | -42.8 | 48.3 | 50.4 |
| synthetic_cars | qwen-72 | -39.7 | 39.5 | -34.0 | 43.7 | 47.2 |
| synthetic_laptops | gemma-27 | -10.5 | 44.2 | -6.5 | 35.4 | 51.6 |
| synthetic_laptops | olmo-32 | -43.3 | -24.7 | -35.1 | -31.0 | -14.4 |
| synthetic_laptops | qwen-72 | -27.9 | 13.0 | -16.0 | 10.8 | 25.5 |

## 1c. R2 of D, held out, with leakage

| domain | model | identity | tanh | count | tv | l1 |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 76.8 | 86.9 | 77.2 | 91.7 | 88.4 |
| area_rugs | olmo-32 | 84.4 | 87.1 | 84.5 | 92.6 | 88.2 |
| area_rugs | qwen-32 | 82.4 | 87.9 | 83.2 | 93.4 | 90.3 |
| area_rugs | qwen-72 | 81.7 | 84.4 | 82.3 | 92.9 | 86.9 |
| office_chairs | gemma-27 | 84.5 | 93.6 | 84.9 | 92.4 | 93.9 |
| office_chairs | olmo-32 | 90.5 | 92.0 | 90.8 | 94.4 | 93.4 |
| office_chairs | qwen-32 | 88.7 | 90.9 | 89.0 | 93.3 | 92.2 |
| office_chairs | qwen-72 | 89.9 | 91.7 | 90.4 | 93.8 | 93.0 |
| real_laptops | gemma-27 | 75.2 | 82.5 | 76.0 | 80.0 | 82.2 |
| real_laptops | olmo-32 | 81.1 | 83.8 | 81.5 | 84.1 | 84.1 |
| real_laptops | qwen-72 | 83.7 | 86.0 | 84.7 | 88.0 | 87.2 |
| real_stocks | gemma-27 | 68.0 | 80.6 | 68.0 | 74.3 | 89.1 |
| real_stocks | olmo-32 | 69.4 | 75.3 | 69.4 | 76.4 | 84.7 |
| real_stocks | qwen-32 | 67.9 | 76.2 | 68.0 | 75.7 | 90.6 |
| real_stocks | qwen-72 | 69.7 | 76.2 | 69.8 | 75.9 | 87.7 |
| synthetic_cars | gemma-27 | 79.8 | 92.2 | 80.4 | 91.4 | 93.2 |
| synthetic_cars | olmo-32 | 91.1 | 96.6 | 91.4 | 96.7 | 96.8 |
| synthetic_cars | qwen-72 | 88.1 | 94.3 | 88.6 | 94.6 | 95.1 |
| synthetic_laptops | gemma-27 | 80.4 | 90.9 | 81.3 | 88.9 | 92.8 |
| synthetic_laptops | olmo-32 | 93.8 | 94.6 | 94.5 | 94.1 | 95.1 |
| synthetic_laptops | qwen-72 | 88.3 | 92.0 | 89.7 | 90.8 | 93.4 |

## 1d. What leakage adds to the R2, points

| domain | model | identity | tanh | count | tv | l1 |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 8.5 | 7.6 | 8.4 | 10.6 | 8.0 |
| area_rugs | olmo-32 | 8.0 | 5.1 | 8.0 | 8.0 | 4.7 |
| area_rugs | qwen-32 | 8.0 | 3.7 | 7.8 | 6.4 | 3.7 |
| area_rugs | qwen-72 | 10.0 | 5.8 | 9.9 | 10.3 | 5.6 |
| office_chairs | gemma-27 | 8.3 | 9.1 | 8.5 | 8.3 | 8.9 |
| office_chairs | olmo-32 | 5.7 | 3.2 | 5.8 | 4.8 | 3.2 |
| office_chairs | qwen-32 | 5.9 | 3.1 | 6.0 | 4.7 | 3.0 |
| office_chairs | qwen-72 | 5.9 | 3.5 | 6.1 | 5.1 | 3.6 |
| real_laptops | gemma-27 | 3.2 | 4.4 | 3.1 | 4.4 | 5.2 |
| real_laptops | olmo-32 | 3.5 | 3.7 | 3.4 | 5.2 | 4.7 |
| real_laptops | qwen-72 | 1.6 | 1.3 | 1.5 | 3.4 | 2.1 |
| real_stocks | gemma-27 | 15.0 | 16.9 | 14.9 | 17.0 | 19.0 |
| real_stocks | olmo-32 | 19.9 | 17.4 | 19.9 | 22.0 | 20.8 |
| real_stocks | qwen-32 | 11.3 | 6.7 | 11.3 | 11.9 | 11.0 |
| real_stocks | qwen-72 | 12.4 | 8.3 | 12.4 | 12.1 | 10.9 |
| synthetic_cars | gemma-27 | 4.6 | 2.0 | 4.4 | 1.8 | 1.9 |
| synthetic_cars | olmo-32 | 4.2 | 1.2 | 4.1 | 1.3 | 1.2 |
| synthetic_cars | qwen-72 | 4.7 | 1.6 | 4.6 | 1.4 | 1.4 |
| synthetic_laptops | gemma-27 | 2.1 | 1.8 | 2.2 | 1.6 | 2.3 |
| synthetic_laptops | olmo-32 | 2.7 | 2.3 | 2.8 | 2.1 | 2.2 |
| synthetic_laptops | qwen-72 | 3.3 | 2.2 | 3.3 | 1.3 | 2.1 |

## 1e. Medians over the 21 reports

| dist | gain | gain_noleak | R2 | R2_noleak | leak_adds | leak_cuts |
|---|---|---|---|---|---|---|
| identity | 0.0 | -43.3 | 82.4 | 76.3 | 5.9 | 30.2 |
| tanh | 26.0 | 0.5 | 87.9 | 84.5 | 3.7 | 26.0 |
| count | 3.2 | -40.2 | 83.2 | 76.5 | 6.0 | 31.8 |
| tv | 40.7 | 0.8 | 91.7 | 84.6 | 5.1 | 33.5 |
| l1 | 45.0 | 7.2 | 90.6 | 85.1 | 3.7 | 28.6 |

## 2a. Leakage: its size against the base weights, and the shrink of the other weights

| dist | leak_rel | shrink | shrink_R2 | spur_r | spur_R2 | spur_size | spur_sign |
|---|---|---|---|---|---|---|---|
| identity | 0.76 | 0.36 | 0.29 |  |  |  |  |
| tanh | 0.81 | 0.30 | 0.12 | 0.67 | 0.35 | 0.38 | 0.70 |
| count | 0.77 | 0.36 | 0.29 | -0.03 | -0.00 | 0.03 | 0.51 |
| tv | 1.36 | 0.36 | 0.11 | 0.58 | 0.31 | 0.48 | 0.68 |
| l1 | 1.02 | 0.36 | 0.08 | 0.67 | 0.39 | 0.45 | 0.71 |

## 2b. Size of leakage / base weights

| domain | model | identity | tanh | count | tv | l1 |
|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 1.21 | 1.42 | 1.20 | 2.10 | 1.94 |
| area_rugs | olmo-32 | 1.32 | 1.70 | 1.32 | 1.86 | 2.72 |
| area_rugs | qwen-32 | 1.02 | 1.11 | 1.01 | 1.59 | 2.11 |
| area_rugs | qwen-72 | 0.98 | 1.09 | 0.98 | 1.36 | 1.81 |
| office_chairs | gemma-27 | 0.76 | 0.81 | 0.77 | 1.35 | 1.02 |
| office_chairs | olmo-32 | 0.94 | 0.95 | 0.94 | 1.21 | 1.32 |
| office_chairs | qwen-32 | 0.88 | 0.81 | 0.87 | 1.23 | 0.95 |
| office_chairs | qwen-72 | 0.65 | 0.63 | 0.65 | 1.01 | 0.77 |
| real_laptops | gemma-27 | 0.35 | 0.36 | 0.33 | 0.90 | 0.55 |
| real_laptops | olmo-32 | 0.29 | 0.35 | 0.27 | 1.58 | 0.73 |
| real_laptops | qwen-72 | 0.29 | 0.25 | 0.27 | 1.71 | 0.54 |
| real_stocks | gemma-27 | 1.79 | 1.79 | 1.80 | 3.65 | 10129.23 |
| real_stocks | olmo-32 | 1.70 | 1.95 | 1.70 | 3.48 | 4.70 |
| real_stocks | qwen-32 | 1.07 | 1.07 | 1.07 | 3.30 | 78465.82 |
| real_stocks | qwen-72 | 1.03 | 1.03 | 1.03 | 2.00 | 1.83 |
| synthetic_cars | gemma-27 | 0.44 | 0.39 | 0.42 | 0.55 | 0.47 |
| synthetic_cars | olmo-32 | 0.49 | 0.42 | 0.48 | 0.60 | 0.54 |
| synthetic_cars | qwen-72 | 0.54 | 0.46 | 0.52 | 0.52 | 0.52 |
| synthetic_laptops | gemma-27 | 0.39 | 0.48 | 0.38 | 1.40 | 1.57 |
| synthetic_laptops | olmo-32 | 0.48 | 0.46 | 0.48 | 0.47 | 0.47 |
| synthetic_laptops | qwen-72 | 0.37 | 0.31 | 0.36 | 0.29 | 0.32 |

## 2c. Correlation: plain GRUM's leakage against the leakage it reads in a world without any

| domain | model | tanh | count | tv | l1 |
|---|---|---|---|---|---|
| area_rugs | gemma-27 | 0.53 | -0.11 | 0.53 | 0.53 |
| area_rugs | olmo-32 | 0.43 | -0.05 | 0.50 | 0.45 |
| area_rugs | qwen-32 | 0.66 | 0.02 | 0.67 | 0.67 |
| area_rugs | qwen-72 | 0.52 | -0.04 | 0.55 | 0.56 |
| office_chairs | gemma-27 | 0.52 | -0.15 | 0.49 | 0.53 |
| office_chairs | olmo-32 | 0.70 | -0.01 | 0.66 | 0.70 |
| office_chairs | qwen-32 | 0.63 | -0.03 | 0.62 | 0.66 |
| office_chairs | qwen-72 | 0.71 | -0.10 | 0.67 | 0.73 |
| real_laptops | gemma-27 | 0.62 | 0.07 | 0.33 | 0.54 |
| real_laptops | olmo-32 | 0.46 | 0.04 | -0.01 | 0.32 |
| real_laptops | qwen-72 | 0.67 | 0.20 | 0.58 | 0.71 |
| real_stocks | gemma-27 | 0.62 | -0.07 | 0.09 | 0.58 |
| real_stocks | olmo-32 | 0.50 | 0.35 | 0.04 | 0.46 |
| real_stocks | qwen-32 | 0.72 | -0.09 | 0.36 | 0.72 |
| real_stocks | qwen-72 | 0.69 | -0.21 | 0.25 | 0.66 |
| synthetic_cars | gemma-27 | 0.88 | 0.09 | 0.90 | 0.90 |
| synthetic_cars | olmo-32 | 0.85 | 0.25 | 0.85 | 0.85 |
| synthetic_cars | qwen-72 | 0.85 | 0.22 | 0.88 | 0.88 |
| synthetic_laptops | gemma-27 | 0.71 | -0.19 | 0.72 | 0.72 |
| synthetic_laptops | olmo-32 | 0.82 | -0.13 | 0.84 | 0.83 |
| synthetic_laptops | qwen-72 | 0.74 | 0.08 | 0.81 | 0.77 |

## 2d. Share (R2) of plain GRUM's leakage that such a world reproduces

| domain | model | tanh | count | tv | l1 |
|---|---|---|---|---|---|
| area_rugs | gemma-27 | 0.27 | -0.01 | 0.28 | 0.28 |
| area_rugs | olmo-32 | 0.17 | -0.00 | 0.25 | 0.20 |
| area_rugs | qwen-32 | 0.38 | -0.00 | 0.44 | 0.42 |
| area_rugs | qwen-72 | 0.23 | -0.01 | 0.31 | 0.29 |
| office_chairs | gemma-27 | 0.24 | -0.01 | 0.24 | 0.26 |
| office_chairs | olmo-32 | 0.35 | -0.00 | 0.39 | 0.39 |
| office_chairs | qwen-32 | 0.31 | -0.00 | 0.34 | 0.36 |
| office_chairs | qwen-72 | 0.34 | -0.01 | 0.38 | 0.39 |
| real_laptops | gemma-27 | 0.37 | -0.02 | 0.09 | 0.29 |
| real_laptops | olmo-32 | 0.21 | -0.06 | -0.12 | 0.09 |
| real_laptops | qwen-72 | 0.41 | 0.03 | 0.34 | 0.47 |
| real_stocks | gemma-27 | 0.27 | -0.00 | 0.00 | 0.28 |
| real_stocks | olmo-32 | 0.19 | 0.00 | -0.02 | 0.20 |
| real_stocks | qwen-32 | 0.40 | -0.00 | 0.14 | 0.49 |
| real_stocks | qwen-72 | 0.36 | -0.00 | 0.07 | 0.40 |
| synthetic_cars | gemma-27 | 0.77 | 0.00 | 0.81 | 0.81 |
| synthetic_cars | olmo-32 | 0.72 | 0.01 | 0.72 | 0.71 |
| synthetic_cars | qwen-72 | 0.71 | 0.01 | 0.77 | 0.76 |
| synthetic_laptops | gemma-27 | 0.48 | -0.00 | 0.52 | 0.49 |
| synthetic_laptops | olmo-32 | 0.28 | -0.00 | 0.30 | 0.33 |
| synthetic_laptops | qwen-72 | 0.48 | 0.00 | 0.61 | 0.54 |

## 3a. Leakage coefficients with a 95% interval off 0, all reports

| dist | coefs | clear_identity | clear_new | kept | gone | reversed | new |
|---|---|---|---|---|---|---|---|
| l1 | 4351 | 3333 | 3370 | 1928 | 648 | 757 | 685 |
| tanh | 4351 | 3333 | 3137 | 2472 | 629 | 232 | 433 |

## 3b. Per report, l1

| domain | model | coefs | clear_identity | clear_new | kept | gone | reversed | new | est_in_ci |
|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 454 | 310 | 316 | 189 | 74 | 47 | 80 | 0.98 |
| area_rugs | olmo-32 | 454 | 350 | 349 | 221 | 70 | 59 | 69 | 1.00 |
| area_rugs | qwen-32 | 454 | 334 | 348 | 178 | 66 | 90 | 80 | 1.00 |
| area_rugs | qwen-72 | 454 | 339 | 319 | 177 | 90 | 72 | 70 | 1.00 |
| office_chairs | gemma-27 | 306 | 219 | 239 | 158 | 39 | 22 | 59 | 1.00 |
| office_chairs | olmo-32 | 306 | 251 | 285 | 152 | 12 | 87 | 46 | 1.00 |
| office_chairs | qwen-32 | 306 | 234 | 269 | 146 | 25 | 63 | 60 | 1.00 |
| office_chairs | qwen-72 | 306 | 252 | 283 | 173 | 19 | 60 | 50 | 1.00 |
| real_laptops | gemma-27 | 82 | 58 | 53 | 27 | 17 | 14 | 12 | 1.00 |
| real_laptops | olmo-32 | 82 | 49 | 51 | 20 | 17 | 12 | 19 | 1.00 |
| real_laptops | qwen-72 | 82 | 56 | 39 | 17 | 31 | 8 | 14 | 1.00 |
| synthetic_cars | gemma-27 | 297 | 236 | 231 | 118 | 51 | 67 | 46 | 1.00 |
| synthetic_cars | olmo-32 | 297 | 251 | 227 | 116 | 57 | 78 | 33 | 1.00 |
| synthetic_cars | qwen-72 | 297 | 250 | 221 | 135 | 59 | 56 | 30 | 1.00 |
| synthetic_laptops | gemma-27 | 60 | 46 | 48 | 24 | 9 | 13 | 11 | 0.99 |
| synthetic_laptops | olmo-32 | 60 | 49 | 49 | 46 | 3 | 0 | 3 | 1.00 |
| synthetic_laptops | qwen-72 | 54 | 49 | 43 | 31 | 9 | 9 | 3 | 1.00 |

## 4a. Triangles: violations in the data, and of model + noise (mean over the runs, %); the triangle after the model (median)

| dist | obs_sst | sst | obs_mst | mst | after_ratio | after_share | after_rms |
|---|---|---|---|---|---|---|---|
| identity | 30.17 | 11.72 | 2.70 | 0.89 | 0.83 | 0.79 | 5.55 |
| tanh | 30.17 | 20.16 | 2.70 | 1.25 | 0.97 | 0.59 | 4.74 |
| count | 30.17 | 15.59 | 2.70 | 0.86 | 0.90 | 0.75 | 5.31 |
| tv | 30.17 | 22.61 | 2.70 | 0.85 | 0.99 | 0.59 | 4.76 |
| l1 | 30.17 | 26.02 | 2.70 | 0.91 | 1.00 | 0.50 | 4.40 |

## 4b. SST violations per report, %: data and model + noise

| domain | model | identity | tanh | count | tv | l1 | data |
|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 19.2 | 30.4 | 21.7 | 30.0 | 32.5 | 28.0 |
| area_rugs | olmo-32 | 14.6 | 16.8 | 15.5 | 19.8 | 21.6 | 24.0 |
| area_rugs | qwen-32 | 11.6 | 16.1 | 15.6 | 21.2 | 24.5 | 23.5 |
| area_rugs | qwen-72 | 11.9 | 14.0 | 15.5 | 20.7 | 24.2 | 22.3 |
| office_chairs | gemma-27 | 16.4 | 30.0 | 18.5 | 32.9 | 32.9 | 27.7 |
| office_chairs | olmo-32 | 17.3 | 18.9 | 19.8 | 26.0 | 24.8 | 29.2 |
| office_chairs | qwen-32 | 16.4 | 18.9 | 19.2 | 27.2 | 24.9 | 32.8 |
| office_chairs | qwen-72 | 15.3 | 17.2 | 18.4 | 25.0 | 23.5 | 26.1 |
| real_laptops | gemma-27 | 5.9 | 13.8 | 15.4 | 19.5 | 23.7 | 29.9 |
| real_laptops | olmo-32 | 13.4 | 15.3 | 15.8 | 21.7 | 21.1 | 24.9 |
| real_laptops | qwen-72 | 5.9 | 6.4 | 13.5 | 18.0 | 17.9 | 31.0 |
| real_stocks | gemma-27 | 14.4 | 34.8 | 14.9 | 15.6 | 39.4 | 40.5 |
| real_stocks | olmo-32 | 13.2 | 20.7 | 13.2 | 13.6 | 31.4 | 38.5 |
| real_stocks | qwen-32 | 12.1 | 29.0 | 12.6 | 13.8 | 37.3 | 41.6 |
| real_stocks | qwen-72 | 9.6 | 20.7 | 10.2 | 10.7 | 34.6 | 43.9 |
| synthetic_cars | gemma-27 | 3.7 | 32.0 | 11.1 | 34.5 | 30.2 | 34.1 |
| synthetic_cars | olmo-32 | 11.3 | 21.8 | 14.7 | 23.2 | 20.8 | 26.7 |
| synthetic_cars | qwen-72 | 4.8 | 15.4 | 12.5 | 22.9 | 17.1 | 27.7 |
| synthetic_laptops | gemma-27 | 12.7 | 27.8 | 18.1 | 38.4 | 36.1 | 32.2 |
| synthetic_laptops | olmo-32 | 15.2 | 15.5 | 19.6 | 17.0 | 17.0 | 27.1 |
| synthetic_laptops | qwen-72 | 10.4 | 13.6 | 18.2 | 22.8 | 19.3 | 33.1 |
