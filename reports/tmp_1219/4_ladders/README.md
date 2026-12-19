# Task 4 — likelihood fit ladders

**Computed.** Gaussian likelihood of the prompt rows Y with a **fixed** noise variance: T ≥ 2 = the run's own variance of Y inside a cell (over its templates); T = 1 = σ_Y² of the domain's template check (gemma-27, task 8: 2.57² real laptops, 2.44² synthetic cars). With both orders and T templates per pair, RSS of the rows = W + 2T [Σ(S − γ)² + Σ(D − f)²] (W = the spread between templates; S, D = the two halves of a pair), so every fit is OLS on D and S; BT-lin and BT-full reproduce the report's accuracies exactly (283 runs).

- **base**: γ only. **M1**: γ + BT-lin. **M2**: γ + BT-full. **M3**: a free mean per ordered pair (RSS = W).
- **share** = (logL_M − logL_base) / (logL_M3 − logL_base). With a fixed variance it does not depend on σ. *Slot part* = the share of the gap that is the slot push varying between pairs (no BT model can take it). *D only* = the same share on the preference part alone.
- **held out**: fitted on the pairs outside `grum.TEST`, scored on the rows of the TEST pairs; the ceiling there is the true cell mean (RSS = W).

## Per run (mean over the runs of the model)

| domain | model | noise SD of Y | from | runs | slot part of the gap | share M1 (BT-lin) | share M2 (BT-full) | D only: M1 | D only: M2 | held out: M1 | held out: M2 | best by AIC | best by BIC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 3.30 | own templates | 26 | 0.16 | 0.75 | 0.78 | 0.90 | 0.93 | 0.74 | 0.74 | M3 26 | M3 23, M2 2, M1 1 |
| area_rugs | olmo-32 | 0.89 | own templates | 26 | 0.07 | 0.89 | 0.91 | 0.95 | 0.97 | 0.88 | 0.89 | M3 26 | M3 11, M1 9, M2 6 |
| area_rugs | qwen-32 | 3.08 | own templates | 26 | 0.06 | 0.88 | 0.90 | 0.93 | 0.96 | 0.87 | 0.88 | M3 26 | M2 11, M3 11, M1 4 |
| area_rugs | qwen-72 | 1.83 | own templates | 26 | 0.06 | 0.89 | 0.91 | 0.95 | 0.97 | 0.88 | 0.89 | M3 26 | M3 20, M2 6 |
| office_chairs | gemma-27 | 3.43 | own templates | 19 | 0.11 | 0.78 | 0.81 | 0.88 | 0.90 | 0.79 | 0.79 | M3 19 | M3 16, M2 3 |
| office_chairs | olmo-32 | 0.85 | own templates | 19 | 0.07 | 0.89 | 0.90 | 0.95 | 0.97 | 0.89 | 0.90 | M3 19 | M3 11, M2 6, M1 2 |
| office_chairs | qwen-32 | 3.08 | own templates | 19 | 0.05 | 0.89 | 0.91 | 0.94 | 0.96 | 0.89 | 0.91 | M3 19 | M3 10, M2 8, M1 1 |
| office_chairs | qwen-72 | 1.68 | own templates | 19 | 0.05 | 0.90 | 0.92 | 0.95 | 0.97 | 0.90 | 0.91 | M3 19 | M3 18, M2 1 |
| real_laptops | gemma-27 | 2.57 | template check (gemma-27) | 27 | 0.07 | 0.75 | 0.81 | 0.81 | 0.87 | 0.76 | 0.79 | M3 27 | M3 27 |
| real_laptops | olmo-32 | 2.57 | template check (gemma-27) | 27 | 0.05 | 0.83 | 0.91 | 0.87 | 0.95 | 0.81 | 0.89 | M2 27 | M2 20, M1 7 |
| real_laptops | qwen-72 | 2.57 | template check (gemma-27) | 27 | 0.07 | 0.83 | 0.88 | 0.89 | 0.94 | 0.82 | 0.86 | M3 27 | M2 27 |
| real_stocks | gemma-27 | 2.69 | own templates | 19 | 0.13 | 0.68 | 0.72 | 0.78 | 0.83 | 0.67 | 0.70 | M3 19 | M3 19 |
| real_stocks | olmo-32 | 0.78 | own templates | 19 | 0.09 | 0.75 | 0.81 | 0.83 | 0.89 | 0.75 | 0.80 | M3 19 | M3 18, M2 1 |
| real_stocks | qwen-32 | 2.11 | own templates | 19 | 0.06 | 0.76 | 0.81 | 0.81 | 0.87 | 0.75 | 0.79 | M3 19 | M3 19 |
| real_stocks | qwen-72 | 1.13 | own templates | 19 | 0.07 | 0.74 | 0.80 | 0.79 | 0.86 | 0.73 | 0.79 | M3 19 | M3 19 |
| synthetic_cars | gemma-27 | 2.44 | template check (gemma-27) | 28 | 0.09 | 0.78 | 0.80 | 0.86 | 0.88 | 0.78 | 0.78 | M3 28 | M3 27, M2 1 |
| synthetic_cars | olmo-32 | 2.44 | template check (gemma-27) | 28 | 0.05 | 0.90 | 0.91 | 0.95 | 0.96 | 0.90 | 0.90 | M2 17, M1 11 | M1 28 |
| synthetic_cars | qwen-72 | 2.44 | template check (gemma-27) | 28 | 0.04 | 0.89 | 0.91 | 0.93 | 0.95 | 0.90 | 0.91 | M3 28 | M2 26, M1 2 |
| synthetic_laptops | gemma-27 | 3.22 | own templates | 13 | 0.08 | 0.78 | 0.79 | 0.86 | 0.87 | 0.78 | 0.77 | M3 13 | M3 13 |
| synthetic_laptops | olmo-32 | 0.73 | own templates | 10 | 0.05 | 0.90 | 0.91 | 0.94 | 0.96 | 0.89 | 0.91 | M3 10 | M3 10 |
| synthetic_laptops | qwen-72 | 1.78 | own templates | 13 | 0.04 | 0.88 | 0.89 | 0.92 | 0.93 | 0.87 | 0.88 | M3 13 | M3 13 |

## The no-contract run: log-likelihood, k, BIC

ΔlogL and ΔBIC against base (BIC below 0 = better than base). Every run, with AIC: [ladder_per_run.csv](ladder_per_run.csv).

| domain | model | rows | logL base | ΔlogL M1 | ΔlogL M2 | ΔlogL M3 | k M1 | k M2 | k M3 | ΔBIC M1 | ΔBIC M2 | ΔBIC M3 | held-out logL per row: base / M1 / M2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 12000 | -132,537 | 77,844 | 83,807 | 103,106 | 40 | 363 | 4000 | -155,322 | -164,214 | -168,652 | -11.17 / -4.57 / -4.47 |
| area_rugs | olmo-32 | 12000 | -36,265 | 22,814 | 25,250 | 30,355 | 40 | 363 | 4000 | -45,261 | -47,099 | -23,148 | -3.09 / -1.16 / -1.00 |
| area_rugs | qwen-32 | 12000 | -89,034 | 52,608 | 55,784 | 65,326 | 40 | 363 | 4000 | -104,849 | -108,169 | -93,090 | -7.77 / -3.05 / -2.98 |
| area_rugs | qwen-72 | 12000 | -251,569 | 198,111 | 212,519 | 233,169 | 40 | 363 | 4000 | -395,856 | -421,639 | -428,776 | -21.92 / -4.59 / -3.72 |
| office_chairs | gemma-27 | 12000 | -141,431 | 85,794 | 88,502 | 111,626 | 23 | 157 | 4000 | -171,381 | -175,538 | -185,691 | -11.79 / -4.59 / -4.53 |
| office_chairs | olmo-32 | 12000 | -68,747 | 47,710 | 48,993 | 58,081 | 23 | 157 | 4000 | -95,213 | -96,520 | -78,601 | -5.77 / -1.87 / -1.79 |
| office_chairs | qwen-32 | 12000 | -143,267 | 93,176 | 96,223 | 117,400 | 23 | 157 | 4000 | -186,145 | -190,982 | -197,240 | -12.29 / -4.40 / -4.26 |
| office_chairs | qwen-72 | 12000 | -157,078 | 116,244 | 119,211 | 131,963 | 23 | 157 | 4000 | -232,281 | -236,956 | -226,364 | -12.99 / -3.48 / -3.39 |
| real_laptops | gemma-27 | 3540 | -87,192 | 51,147 | 62,611 | 80,598 | 17 | 60 | 3540 | -102,164 | -124,739 | -132,276 | -24.12 / -10.56 / -7.12 |
| real_laptops | olmo-32 | 3540 | -11,184 | 3,111 | 3,845 | 4,590 | 17 | 60 | 3540 | -6,092 | -7,208 | 19,740 | -3.16 / -2.29 / -2.09 |
| real_laptops | qwen-72 | 3540 | -33,096 | 16,854 | 20,425 | 26,502 | 17 | 60 | 3540 | -33,577 | -40,368 | -24,084 | -9.16 / -4.67 / -3.75 |
| real_stocks | gemma-27 | 5940 | -95,153 | 57,882 | 59,431 | 81,884 | 16 | 45 | 1980 | -115,635 | -118,480 | -146,572 | -15.35 / -6.10 / -5.91 |
| real_stocks | olmo-32 | 5940 | -58,170 | 39,986 | 43,343 | 51,701 | 16 | 45 | 1980 | -79,841 | -86,304 | -86,205 | -8.86 / -2.79 / -2.27 |
| real_stocks | qwen-32 | 5940 | -129,409 | 86,183 | 94,230 | 118,324 | 16 | 45 | 1980 | -172,236 | -188,078 | -219,451 | -19.48 / -7.44 / -5.93 |
| real_stocks | qwen-72 | 5940 | -274,888 | 177,813 | 207,369 | 268,248 | 16 | 45 | 1980 | -355,496 | -414,356 | -519,300 | -42.34 / -15.77 / -10.24 |
| synthetic_cars | gemma-27 | 14280 | -377,552 | 268,928 | 272,168 | 351,672 | 19 | 120 | 14280 | -537,684 | -543,198 | -566,741 | -26.71 / -7.62 / -7.52 |
| synthetic_cars | olmo-32 | 14280 | -35,660 | 8,027 | 8,118 | 9,780 | 19 | 120 | 14280 | -15,882 | -15,098 | 117,042 | -2.50 / -1.93 / -1.93 |
| synthetic_cars | qwen-72 | 14280 | -154,681 | 104,310 | 105,567 | 128,800 | 19 | 120 | 14280 | -208,449 | -209,996 | -120,999 | -10.90 / -3.46 / -3.41 |
| synthetic_laptops | gemma-27 | 9900 | -735,792 | 572,692 | 573,842 | 717,289 | 9 | 45 | 1980 | -1,145,310 | -1,147,279 | -1,416,371 | -75.38 / -17.43 / -18.54 |
| synthetic_laptops | olmo-32 | 9900 | -429,192 | 385,861 | 387,195 | 421,675 | 9 | 45 | 1980 | -771,648 | -773,986 | -825,143 | -44.92 / -4.60 / -4.61 |
| synthetic_laptops | qwen-72 | 9900 | -377,274 | 310,053 | 311,283 | 357,801 | 9 | 45 | 1980 | -620,032 | -622,161 | -697,394 | -38.72 / -7.22 / -7.37 |

## Across contracts: the GRUM ladder (one per model, all runs)

Fitted on D of every measured pair of every run. **BT** = one weight vector for every run; **diag** = + for each requirement "f = v" a shift of f's own weights only (the diagonal blocks of B, compliance); **full** = + every column (leakage); **per-run** = a separate BT-lin per contract (the ceiling). Shares are of the contract gap, BT → per-run.

| domain | model | runs | requirements | BT ignoring the contract (of base → per-run BT-lin) | diag (compliance) | full GRUM (+ leakage) | held out: diag | held out: full | held-out R²: BT / diag / full / per-run | ΔBIC full − diag | ΔBIC per-run − full |
|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 26 | 13 | 0.08 | 0.75 | 0.85 | 0.75 | 0.85 | 0.06 / 0.68 / 0.77 / 0.89 | -480443.51 | -720434.57 |
| area_rugs | olmo-32 | 26 | 13 | 0.10 | 0.79 | 0.88 | 0.78 | 0.87 | 0.08 / 0.76 / 0.84 / 0.95 | -723137.29 | -995804.33 |
| area_rugs | qwen-32 | 26 | 13 | 0.08 | 0.78 | 0.88 | 0.78 | 0.88 | 0.06 / 0.74 / 0.82 / 0.93 | -674337.94 | -899484.16 |
| area_rugs | qwen-72 | 26 | 13 | 0.07 | 0.75 | 0.86 | 0.74 | 0.86 | 0.06 / 0.72 / 0.82 / 0.94 | -1472868.56 | -1909524.76 |
| office_chairs | gemma-27 | 19 | 13 | 0.10 | 0.85 | 0.96 | 0.85 | 0.96 | 0.09 / 0.76 / 0.84 / 0.88 | -427911.50 | -166243.73 |
| office_chairs | olmo-32 | 19 | 13 | 0.06 | 0.88 | 0.94 | 0.88 | 0.94 | 0.06 / 0.85 / 0.91 / 0.96 | -671794.71 | -569499.27 |
| office_chairs | qwen-32 | 19 | 13 | 0.06 | 0.87 | 0.94 | 0.87 | 0.94 | 0.06 / 0.83 / 0.89 / 0.94 | -414264.89 | -386273.60 |
| office_chairs | qwen-72 | 19 | 13 | 0.08 | 0.87 | 0.94 | 0.87 | 0.94 | 0.07 / 0.84 / 0.90 / 0.95 | -898290.26 | -807054.36 |
| real_laptops | gemma-27 | 27 | 6 | 0.32 | 0.86 | 0.92 | 0.88 | 0.93 | 0.23 / 0.72 / 0.75 / 0.79 | -58781.92 | -72126.47 |
| real_laptops | olmo-32 | 27 | 6 | 0.42 | 0.84 | 0.91 | 0.85 | 0.92 | 0.33 / 0.78 / 0.81 / 0.85 | -5623.68 | -4473.41 |
| real_laptops | qwen-72 | 27 | 6 | 0.32 | 0.90 | 0.93 | 0.91 | 0.94 | 0.26 / 0.82 / 0.84 / 0.88 | -14757.40 | -33287.92 |
| real_stocks | gemma-27 | 19 | 8 | 0.03 | 0.70 | 0.89 | 0.69 | 0.89 | 0.02 / 0.53 / 0.68 / 0.76 | -489866.16 | -292017.27 |
| real_stocks | olmo-32 | 19 | 8 | 0.04 | 0.60 | 0.84 | 0.59 | 0.85 | 0.03 / 0.50 / 0.69 / 0.82 | -834021.00 | -536941.54 |
| real_stocks | qwen-32 | 19 | 8 | 0.03 | 0.72 | 0.85 | 0.71 | 0.86 | 0.02 / 0.57 / 0.68 / 0.79 | -630924.35 | -669078.57 |
| real_stocks | qwen-72 | 19 | 8 | 0.04 | 0.72 | 0.88 | 0.72 | 0.89 | 0.03 / 0.57 / 0.70 / 0.78 | -1248929.10 | -916698.87 |
| synthetic_cars | gemma-27 | 28 | 15 | 0.23 | 0.86 | 0.93 | 0.85 | 0.92 | 0.20 / 0.75 / 0.80 / 0.85 | -564879.86 | -607082.03 |
| synthetic_cars | olmo-32 | 28 | 15 | 0.15 | 0.89 | 0.94 | 0.89 | 0.94 | 0.14 / 0.87 / 0.91 / 0.96 | -57525.32 | -66006.08 |
| synthetic_cars | qwen-72 | 28 | 15 | 0.13 | 0.88 | 0.93 | 0.87 | 0.93 | 0.13 / 0.83 / 0.88 / 0.94 | -432714.29 | -511286.69 |
| synthetic_laptops | gemma-27 | 13 | 8 | 0.29 | 0.89 | 0.92 | 0.89 | 0.93 | 0.25 / 0.78 / 0.80 / 0.85 | -85801.34 | -173750.83 |
| synthetic_laptops | olmo-32 | 10 | 8 | 0.29 | 0.95 | 0.99 | 0.95 | 0.99 | 0.29 / 0.91 / 0.94 / 0.94 | -152232.41 | -30159.75 |
| synthetic_laptops | qwen-72 | 13 | 7 | 0.37 | 0.89 | 0.95 | 0.89 | 0.95 | 0.35 / 0.85 / 0.88 / 0.91 | -299840.89 | -269361.76 |

### One shared γ against a γ per contract

| domain | model | shared γ | γ per run: min | max | SD | ΔlogL (per run − shared) | Δk | ΔAIC | ΔBIC |
|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 4.45 | -4.11 | 11.88 | 3.17 | 131274.26 | 25 | -262498.52 | -262232.25 |
| area_rugs | olmo-32 | -0.38 | -2.44 | 2.50 | 1.31 | 273251.96 | 25 | -546453.92 | -546187.65 |
| area_rugs | qwen-32 | -1.04 | -4.63 | 4.06 | 1.96 | 57739.81 | 25 | -115429.61 | -115163.34 |
| area_rugs | qwen-72 | -1.28 | -3.65 | 1.39 | 1.45 | 94764.52 | 25 | -189479.03 | -189212.76 |
| office_chairs | gemma-27 | -1.25 | -8.20 | 4.71 | 2.72 | 65690.45 | 18 | -131344.91 | -131158.84 |
| office_chairs | olmo-32 | -1.28 | -3.30 | 1.11 | 1.17 | 207379.18 | 18 | -414722.35 | -414536.29 |
| office_chairs | qwen-32 | -1.49 | -4.98 | 1.62 | 1.89 | 40161.57 | 18 | -80287.13 | -80101.06 |
| office_chairs | qwen-72 | -1.37 | -4.86 | 1.73 | 1.38 | 67088.04 | 18 | -134140.09 | -133954.02 |
| real_laptops | gemma-27 | -0.17 | -3.48 | 2.91 | 1.50 | 8392.00 | 26 | -16732.00 | -16505.55 |
| real_laptops | olmo-32 | 1.14 | 0.35 | 1.82 | 0.38 | 486.60 | 26 | -921.20 | -694.75 |
| real_laptops | qwen-72 | 0.55 | -1.41 | 2.77 | 0.95 | 3719.37 | 26 | -7386.74 | -7160.29 |
| real_stocks | gemma-27 | -0.45 | -9.17 | 3.53 | 3.06 | 68496.21 | 18 | -136956.41 | -136783.00 |
| real_stocks | olmo-32 | 1.03 | -4.30 | 5.58 | 3.55 | 1079361.21 | 18 | -2158686.41 | -2158513.00 |
| real_stocks | qwen-32 | 0.18 | -5.70 | 6.18 | 3.86 | 176576.66 | 18 | -353117.33 | -352943.92 |
| real_stocks | qwen-72 | -0.35 | -4.75 | 3.54 | 2.68 | 287472.95 | 18 | -574909.90 | -574736.49 |
| synthetic_cars | gemma-27 | 0.03 | -6.21 | 5.73 | 2.66 | 188335.41 | 27 | -376616.82 | -376335.41 |
| synthetic_cars | olmo-32 | 0.16 | -1.33 | 1.76 | 0.81 | 18210.48 | 27 | -36366.96 | -36085.55 |
| synthetic_cars | qwen-72 | -0.90 | -3.23 | 1.20 | 1.18 | 32503.22 | 27 | -64952.44 | -64671.04 |
| synthetic_laptops | gemma-27 | -2.06 | -6.14 | 4.02 | 2.63 | 42670.72 | 12 | -85317.44 | -85200.26 |
| synthetic_laptops | olmo-32 | -1.53 | -2.11 | -0.87 | 0.40 | 15189.93 | 9 | -30361.87 | -30276.34 |
| synthetic_laptops | qwen-72 | -4.32 | -5.88 | -2.42 | 0.95 | 18929.85 | 12 | -37835.70 | -37718.51 |

Every number, with logL, k, AIC, BIC of every step: [grum_ladder.csv](grum_ladder.csv).

![ladders](ladders.png)

## Caveats

- At the measured noise almost every misfit is significant: AIC prefers the saturated model in 402 of 457 runs, BIC in 285 (M2 in 118, M1 in 54). The shares are the readable number; logL / AIC / BIC mostly say the misfit is above noise.
- T = 1: σ_Y is gemma-27's, used for olmo and qwen too (their own is not measured; olmo's D are small, so its BIC picks a smaller model). With σ_Y = 0.5 instead, BIC picks M3 in 158 of 165 such runs.
- γ per contract: its range comes from the slot push changing with the contract sentence (a near-sure model also gives large S, task 9); the likelihood says it is real, not why.
