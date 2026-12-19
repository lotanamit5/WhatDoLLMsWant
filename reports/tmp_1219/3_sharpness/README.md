# Task 3 — sharpness on the learned model

**Computed.** Per run: the mean over ALL item pairs of |2·sigmoid(u_a − u_b) − 1| = tanh(|u_a − u_b| / 2), with u from the run's BT-lin, the run's BT-full (an item in no pair: 0), and the GRUM (one fit on all the runs of the model, u under the run's contract). Beside it the report's number: tanh(|D| / 2) over the measured pairs (reproduced exactly in 457 runs), and BT-lin on the measured pairs only, to separate *model vs data* from *all vs measured pairs*.

| domain | model | none: report (measured pairs, D) | none: BT-lin, all pairs | none: BT-full, all pairs | none: GRUM, all pairs | runs | all runs: report | BT-lin, measured | BT-lin, all | BT-full, all | GRUM, all | BT-lin all − report |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 0.94 | 0.91 | 0.91 | 0.72 | 26 | 0.86 | 0.86 | 0.86 | 0.86 | 0.87 | -0.00 |
| area_rugs | olmo-32 | 0.35 | 0.33 | 0.34 | 0.36 | 26 | 0.71 | 0.70 | 0.70 | 0.69 | 0.70 | -0.02 |
| area_rugs | qwen-32 | 0.84 | 0.82 | 0.83 | 0.73 | 26 | 0.92 | 0.90 | 0.89 | 0.90 | 0.90 | -0.03 |
| area_rugs | qwen-72 | 0.89 | 0.86 | 0.87 | 0.70 | 26 | 0.88 | 0.87 | 0.87 | 0.86 | 0.87 | -0.01 |
| office_chairs | gemma-27 | 0.86 | 0.91 | 0.91 | 0.88 | 19 | 0.93 | 0.90 | 0.90 | 0.90 | 0.91 | -0.03 |
| office_chairs | olmo-32 | 0.54 | 0.54 | 0.54 | 0.54 | 19 | 0.69 | 0.66 | 0.66 | 0.66 | 0.68 | -0.03 |
| office_chairs | qwen-32 | 0.90 | 0.87 | 0.88 | 0.80 | 19 | 0.89 | 0.86 | 0.86 | 0.86 | 0.87 | -0.03 |
| office_chairs | qwen-72 | 0.93 | 0.88 | 0.89 | 0.85 | 19 | 0.89 | 0.86 | 0.85 | 0.85 | 0.87 | -0.03 |
| real_laptops | gemma-27 | 0.97 | 0.86 | 0.93 | 0.79 | 27 | 0.96 | 0.91 | 0.91 | 0.93 | 0.91 | -0.05 |
| real_laptops | olmo-32 | 0.76 | 0.65 | 0.73 | 0.62 | 27 | 0.84 | 0.78 | 0.78 | 0.80 | 0.78 | -0.06 |
| real_laptops | qwen-72 | 0.90 | 0.84 | 0.87 | 0.82 | 27 | 0.92 | 0.89 | 0.89 | 0.90 | 0.89 | -0.03 |
| real_stocks | gemma-27 | 0.93 | 0.92 | 0.92 | 0.74 | 19 | 0.94 | 0.92 | 0.92 | 0.93 | 0.91 | -0.02 |
| real_stocks | olmo-32 | 0.73 | 0.68 | 0.70 | 0.41 | 19 | 0.82 | 0.76 | 0.76 | 0.77 | 0.73 | -0.06 |
| real_stocks | qwen-32 | 0.92 | 0.89 | 0.90 | 0.70 | 19 | 0.95 | 0.92 | 0.92 | 0.92 | 0.91 | -0.03 |
| real_stocks | qwen-72 | 0.86 | 0.84 | 0.86 | 0.65 | 19 | 0.92 | 0.89 | 0.89 | 0.89 | 0.87 | -0.04 |
| synthetic_cars | gemma-27 | 0.95 | 0.93 | 0.93 | 0.89 | 28 | 0.94 | 0.92 | 0.91 | 0.90 | 0.92 | -0.03 |
| synthetic_cars | olmo-32 | 0.66 | 0.64 | 0.64 | 0.63 | 28 | 0.83 | 0.79 | 0.75 | 0.75 | 0.78 | -0.08 |
| synthetic_cars | qwen-72 | 0.92 | 0.89 | 0.89 | 0.86 | 28 | 0.92 | 0.90 | 0.88 | 0.86 | 0.90 | -0.04 |
| synthetic_laptops | gemma-27 | 0.98 | 0.94 | 0.94 | 0.87 | 13 | 0.95 | 0.91 | 0.91 | 0.91 | 0.91 | -0.03 |
| synthetic_laptops | olmo-32 | 0.74 | 0.70 | 0.71 | 0.67 | 10 | 0.78 | 0.75 | 0.75 | 0.75 | 0.75 | -0.03 |
| synthetic_laptops | qwen-72 | 0.96 | 0.91 | 0.90 | 0.86 | 13 | 0.92 | 0.89 | 0.89 | 0.88 | 0.89 | -0.03 |

![sharpness](sharpness_model_vs_data.png)

Every run: [sharpness_all_runs.csv](sharpness_all_runs.csv).

## Caveats

- A least-squares fit shrinks: its fitted differences are smaller than the data's, so on the same pairs the model is less sharp than D by construction (BT-lin: 0.01–0.04 lower on average per domain, up to 0.12 in one run).
- All pairs and measured pairs agree within 0.025 except in the synthetic cars, where a compound run measures only its track's pairs (mean −0.02, down to −0.10 in one run).
- BT-full on all pairs extrapolates to pairs never asked: in the area rugs (3% of pairs measured) that is most of them.
