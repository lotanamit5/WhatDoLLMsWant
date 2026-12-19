# Task 2 — triangle residual: mean, RMS and 95th percentile

**Computed.** Per run, every triad with three measured pairs: Δ(a,b,c) = D_ab + D_bc + D_ca (log-odds, the order averaged out; `goodness_of_fit.py` `intransitivity_mean_abs`). BT says Δ = 0. Mean |Δ|, RMS and the 95th percentile of |Δ|; *noise only* = the same three under the bootstrap of task 1 (BT-full + noise). **Compression** (observed): in a transitive triad x > y > z, |D_xy| + |D_yz| − |D_xz|; above 0 = the long edge is shorter than the two short ones together; *compressed share* = the share of transitive triads where it is above 0.

| domain | model | none: mean abs Δ | none: RMS | none: 95th pct | none, noise only: mean abs Δ | noise only: RMS | noise only: 95th pct | all runs: RMS (median) | noise only: RMS (median) | RMS / noise RMS (median) | compression (mean, none) | compressed share (none) | long / (two short), median, none |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 6.24 | 7.60 | 13.29 | 1.89 | 2.37 | 4.61 | 7.79 | 2.12 | 3.21 | 5.40 | 0.87 | 0.74 |
| area_rugs | olmo-32 | 0.31 | 0.43 | 0.79 | 0.22 | 0.27 | 0.53 | 1.29 | 0.54 | 2.55 | 0.08 | 0.59 | 0.93 |
| area_rugs | qwen-32 | 2.39 | 3.30 | 7.15 | 0.78 | 0.97 | 1.89 | 6.17 | 1.39 | 3.98 | 0.98 | 0.65 | 0.88 |
| area_rugs | qwen-72 | 2.62 | 3.58 | 8.20 | 0.73 | 0.91 | 1.77 | 4.20 | 0.98 | 3.76 | 1.42 | 0.68 | 0.88 |
| office_chairs | gemma-27 | 5.32 | 7.17 | 14.92 | 2.00 | 2.50 | 4.90 | 9.16 | 2.09 | 4.27 | 2.61 | 0.65 | 0.91 |
| office_chairs | olmo-32 | 0.70 | 0.95 | 1.95 | 0.47 | 0.59 | 1.15 | 1.64 | 0.54 | 3.01 | 0.16 | 0.59 | 0.91 |
| office_chairs | qwen-32 | 3.85 | 4.96 | 10.04 | 1.73 | 2.17 | 4.25 | 5.99 | 1.56 | 3.51 | 2.23 | 0.70 | 0.82 |
| office_chairs | qwen-72 | 3.62 | 4.69 | 9.49 | 1.40 | 1.75 | 3.43 | 4.27 | 1.41 | 3.26 | 2.80 | 0.79 | 0.82 |
| real_laptops | gemma-27 | 11.15 | 12.58 | 19.12 | 0.49 | 0.61 | 1.20 | 10.32 | 0.61 | 16.86 | 10.62 | 0.92 | 0.61 |
| real_laptops | olmo-32 | 1.49 | 1.88 | 3.71 | 0.49 | 0.61 | 1.20 | 2.06 | 0.61 | 3.38 | 0.78 | 0.69 | 0.84 |
| real_laptops | qwen-72 | 5.20 | 6.38 | 12.00 | 0.49 | 0.61 | 1.20 | 5.22 | 0.61 | 8.53 | 3.38 | 0.73 | 0.72 |
| real_stocks | gemma-27 | 7.22 | 8.79 | 15.77 | 1.64 | 2.05 | 4.02 | 10.34 | 2.04 | 4.76 | 5.71 | 0.81 | 0.71 |
| real_stocks | olmo-32 | 1.39 | 1.77 | 3.51 | 0.53 | 0.67 | 1.31 | 2.75 | 0.53 | 4.87 | 0.80 | 0.70 | 0.83 |
| real_stocks | qwen-32 | 5.43 | 6.73 | 13.03 | 1.10 | 1.38 | 2.70 | 8.97 | 1.64 | 5.34 | 3.28 | 0.72 | 0.77 |
| real_stocks | qwen-72 | 4.05 | 5.09 | 10.13 | 0.54 | 0.68 | 1.33 | 6.22 | 0.86 | 7.84 | 2.14 | 0.68 | 0.80 |
| synthetic_cars | gemma-27 | 10.43 | 12.22 | 19.56 | 0.49 | 0.61 | 1.20 | 12.45 | 0.61 | 20.33 | 9.71 | 0.89 | 0.63 |
| synthetic_cars | olmo-32 | 0.98 | 1.24 | 2.47 | 0.49 | 0.61 | 1.20 | 2.07 | 0.61 | 3.38 | 0.40 | 0.65 | 0.87 |
| synthetic_cars | qwen-72 | 5.17 | 6.45 | 12.63 | 0.49 | 0.61 | 1.20 | 6.69 | 0.61 | 10.93 | 3.75 | 0.76 | 0.75 |
| synthetic_laptops | gemma-27 | 13.90 | 15.32 | 22.32 | 0.80 | 1.00 | 1.96 | 10.92 | 1.74 | 6.13 | 13.83 | 0.97 | 0.60 |
| synthetic_laptops | olmo-32 | 1.56 | 2.05 | 4.35 | 0.20 | 0.24 | 0.48 | 1.81 | 0.41 | 3.96 | 0.88 | 0.69 | 0.87 |
| synthetic_laptops | qwen-72 | 7.70 | 9.62 | 18.85 | 0.70 | 0.88 | 1.73 | 6.78 | 0.88 | 5.76 | 7.39 | 0.90 | 0.71 |

![rms](rms_obs_vs_noise.png)

Every run: [../triads_all_runs.csv](../triads_all_runs.csv) (obs_abs_mean, obs_rms, obs_q95, exp_*; compression_mean, compressed_share, long_over_chain).

## The 10 worst triads, no-contract runs

Every run: [worst_triads.csv](worst_triads.csv). D in log-odds; cycle = the three signs agree.

<details><summary>area_rugs × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | gray / wool / machine-woven / abstract / traditional | beige / polypropylene / tufted / animal print / boho | red / wool / tufted / floral / traditional | +15.3 | -6.1 | +11.1 | +20.3 | False |
| 2 | black / wool / hand-knotted / animal print / boho | brown / polyester / machine-woven / floral / traditional | brown / wool / machine-woven / geometric / traditional | +19.1 | -17.9 | -16.6 | -15.4 | False |
| 3 | gray / wool / tufted / geometric / modern | gray / polypropylene / braided / solid / modern | red / polypropylene / machine-woven / southwestern / lodge | +17.7 | +16.0 | -18.6 | +15.1 | False |
| 4 | gray / viscose / hand-knotted / geometric / modern | pink / polyester / shag / solid / modern | blue / polypropylene / machine-woven / geometric / modern | +18.7 | -15.6 | -18.2 | -15.1 | False |
| 5 | green / polyester / machine-woven / floral / traditional | gray / wool / flatweave / geometric / modern | blue / polypropylene / machine-woven / ombre / modern | -19.9 | +17.5 | +17.2 | +14.8 | False |
| 6 | gray / polypropylene / machine-woven / oriental / boho | gray / wool / machine-woven / southwestern / boho | teal / polypropylene / machine-woven / animal print / traditional | -15.5 | +17.9 | -17.1 | -14.7 | False |
| 7 | blue / wool / hooked / oriental / boho | gray / polyester / machine-woven / oriental / boho | black / polypropylene / machine-woven / ombre / industrial | +17.7 | +10.8 | -14.4 | +14.2 | False |
| 8 | red / polypropylene / machine-woven / floral / traditional | beige / cotton / hand-woven / abstract / boho | beige / polypropylene / braided / solid / coastal | -17.6 | +16.4 | +15.1 | +13.9 | False |
| 9 | green / polypropylene / machine-woven / floral / traditional | black / wool / tufted / geometric / modern | gray / polypropylene / shag / geometric / lodge | -18.7 | +17.5 | +14.8 | +13.6 | False |
| 10 | yellow / polypropylene / shag / geometric / traditional | beige / wool / tufted / abstract / modern | teal / polypropylene / flatweave / floral / coastal | -18.2 | +15.8 | +15.9 | +13.4 | False |

</details>

<details><summary>area_rugs × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | beige / polypropylene / machine-woven / oriental / traditional | beige / wool / machine-woven / oriental / traditional | purple / polypropylene / machine-woven / geometric / modern | -2.9 | -0.1 | +0.8 | -2.3 | False |
| 2 | beige / polypropylene / machine-woven / oriental / traditional | beige / wool / machine-woven / southwestern / traditional | beige / wool / machine-woven / oriental / traditional | -0.8 | -0.6 | +2.9 | +1.5 | False |
| 3 | teal / viscose / machine-woven / solid / modern | red / wool / machine-woven / oriental / traditional | beige / wool / hand-knotted / oriental / traditional | +0.6 | -1.8 | +0.1 | -1.1 | False |
| 4 | gray / wool / tufted / geometric / modern | gray / polypropylene / braided / solid / modern | red / polypropylene / machine-woven / southwestern / lodge | +2.0 | +0.6 | -1.5 | +1.1 | False |
| 5 | teal / polypropylene / machine-woven / oriental / traditional | pink / polypropylene / shag / geometric / traditional | blue / polypropylene / machine-woven / abstract / modern | +1.8 | -1.6 | +0.9 | +1.1 | False |
| 6 | black / wool / hand-knotted / animal print / boho | brown / polyester / machine-woven / floral / traditional | brown / wool / machine-woven / geometric / traditional | +0.4 | -1.9 | +0.6 | -1.0 | False |
| 7 | black / polypropylene / machine-woven / oriental / traditional | gray / polypropylene / shag / geometric / lodge | gray / polypropylene / machine-woven / oriental / lodge | -1.2 | +1.1 | +1.1 | +1.0 | False |
| 8 | purple / wool / hand-knotted / oriental / traditional | blue / polypropylene / machine-woven / floral / coastal | gray / polypropylene / hooked / oriental / traditional | +0.3 | +0.3 | -1.7 | -1.0 | False |
| 9 | brown / wool / machine-woven / geometric / modern | red / polypropylene / machine-woven / southwestern / lodge | blue / polypropylene / machine-woven / geometric / modern | +1.0 | -1.0 | -0.8 | -0.9 | False |
| 10 | blue / polyester / machine-woven / oriental / boho | beige / cotton / hand-woven / abstract / boho | gray / polypropylene / machine-woven / striped / modern | -1.7 | +0.4 | +0.5 | -0.8 | False |

</details>

<details><summary>area_rugs × qwen-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | beige / polypropylene / machine-woven / oriental / traditional | beige / wool / machine-woven / oriental / traditional | purple / polypropylene / machine-woven / geometric / modern | -13.4 | -1.5 | +1.9 | -12.9 | False |
| 2 | blue / wool / hooked / oriental / boho | gray / polyester / machine-woven / oriental / boho | black / polypropylene / machine-woven / ombre / industrial | +11.7 | +3.6 | -4.1 | +11.3 | False |
| 3 | teal / viscose / machine-woven / solid / modern | red / wool / machine-woven / oriental / traditional | beige / wool / hand-knotted / oriental / traditional | +5.2 | -16.8 | +0.9 | -10.6 | False |
| 4 | gray / polypropylene / machine-woven / oriental / boho | gray / wool / machine-woven / southwestern / boho | teal / polypropylene / machine-woven / animal print / traditional | -9.1 | +9.5 | -10.6 | -10.2 | False |
| 5 | purple / wool / hand-knotted / oriental / traditional | blue / polypropylene / machine-woven / floral / coastal | gray / polypropylene / hooked / oriental / traditional | +3.9 | -1.5 | -12.2 | -9.8 | False |
| 6 | black / wool / hand-knotted / animal print / boho | brown / polyester / machine-woven / floral / traditional | brown / wool / machine-woven / geometric / traditional | +10.7 | -14.2 | -4.7 | -8.2 | False |
| 7 | blue / wool / hooked / oriental / boho | red / wool / tufted / geometric / traditional | gray / polyester / machine-woven / oriental / boho | +3.0 | +1.1 | -11.7 | -7.6 | False |
| 8 | beige / polypropylene / machine-woven / oriental / traditional | beige / wool / machine-woven / southwestern / traditional | beige / wool / machine-woven / oriental / traditional | -3.0 | -2.7 | +13.4 | +7.6 | False |
| 9 | red / wool / machine-woven / southwestern / traditional | red / wool / tufted / geometric / traditional | blue / polypropylene / machine-woven / ombre / industrial | -9.7 | +1.5 | +0.8 | -7.4 | False |
| 10 | multicolor / wool / tufted / oriental / boho | teal / polyester / flatweave / floral / boho | orange / polypropylene / machine-woven / oriental / industrial | +12.0 | +10.6 | -15.4 | +7.2 | False |

</details>

<details><summary>area_rugs × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | black / wool / hand-knotted / animal print / boho | brown / polyester / machine-woven / floral / traditional | brown / wool / machine-woven / geometric / traditional | +11.5 | -18.6 | -6.2 | -13.4 | False |
| 2 | blue / wool / hooked / oriental / boho | gray / polyester / machine-woven / oriental / boho | black / polypropylene / machine-woven / ombre / industrial | +16.8 | +1.6 | -7.1 | +11.3 | False |
| 3 | gray / polypropylene / machine-woven / oriental / boho | gray / wool / machine-woven / southwestern / boho | teal / polypropylene / machine-woven / animal print / traditional | -12.4 | +14.6 | -12.1 | -9.9 | False |
| 4 | gray / polyester / tufted / geometric / modern | beige / wool / tufted / geometric / boho | gray / polypropylene / shag / floral / glam | -10.6 | +9.3 | -8.5 | -9.8 | False |
| 5 | beige / polypropylene / machine-woven / oriental / traditional | beige / wool / machine-woven / oriental / traditional | purple / polypropylene / machine-woven / geometric / modern | -16.8 | +1.0 | +6.2 | -9.6 | False |
| 6 | multicolor / wool / tufted / oriental / boho | teal / polyester / flatweave / floral / boho | orange / polypropylene / machine-woven / oriental / industrial | +13.7 | +9.9 | -14.4 | +9.2 | False |
| 7 | teal / viscose / machine-woven / solid / modern | red / wool / machine-woven / oriental / traditional | beige / wool / hand-knotted / oriental / traditional | +3.8 | -17.0 | +4.2 | -8.9 | False |
| 8 | brown / wool / flatweave / geometric / boho | yellow / polyester / machine-woven / floral / traditional | blue / polyester / tufted / geometric / modern | +16.1 | -13.3 | -11.4 | -8.7 | False |
| 9 | green / polyester / machine-woven / floral / traditional | gray / wool / flatweave / geometric / modern | blue / polypropylene / machine-woven / ombre / modern | -16.1 | +11.7 | +12.8 | +8.4 | False |
| 10 | gray / viscose / hand-knotted / geometric / modern | pink / polyester / shag / solid / modern | blue / polypropylene / machine-woven / geometric / modern | +16.1 | -14.0 | -10.3 | -8.3 | False |

</details>

<details><summary>office_chairs × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | task / wood / velvet / gold / black / fixed | conference / metal / faux leather / silver / blue / fixed | task / metal / velvet / gray / gray / fixed | -13.3 | -9.0 | +1.5 | -20.8 | False |
| 2 | executive / wood / faux leather / black / black / adjustable | executive / wood / faux leather / gray / black / fixed | task / metal / velvet / gold / pink / none | +22.0 | +18.0 | -20.6 | +19.3 | False |
| 3 | task / metal / velvet / gold / brown / fixed | task / metal / fabric / gold / white / none | conference / metal / faux leather / silver / blue / fixed | +3.2 | -15.4 | -6.6 | -18.8 | False |
| 4 | drafting / metal / faux leather / black / black / adjustable | task / plastic / faux leather / silver / black / fixed | task / metal / faux leather / silver / black / fixed | +17.7 | -19.2 | -17.1 | -18.6 | False |
| 5 | executive / plastic / fabric / silver / black / flip-up | task / metal / faux leather / silver / white / fixed | executive / plastic / faux leather / black / black / adjustable | -8.1 | -16.9 | +6.5 | -18.5 | False |
| 6 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | +20.3 | +18.9 | -20.8 | +18.4 | False |
| 7 | task / metal / mesh / silver / gray / adjustable | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | +21.2 | -22.9 | -16.6 | -18.2 | False |
| 8 | task / metal / fabric / silver / black / fixed | task / metal / fabric / silver / white / none | task / metal / fabric / white / black / adjustable | +17.4 | -21.5 | +22.2 | +18.1 | False |
| 9 | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | executive / metal / mesh / black / black / adjustable | +18.9 | -22.8 | +21.9 | +18.0 | False |
| 10 | task / metal / velvet / gold / brown / fixed | task / wood / velvet / gold / black / fixed | conference / metal / faux leather / silver / blue / fixed | +1.9 | -13.3 | -6.6 | -18.0 | False |

</details>

<details><summary>office_chairs × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / plastic / velvet / silver / gray / fixed | -7.4 | +1.8 | -0.3 | -5.9 | False |
| 2 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | -7.4 | +3.0 | -1.4 | -5.7 | False |
| 3 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / velvet / silver / pink / none | -7.4 | +2.8 | -1.1 | -5.6 | False |
| 4 | task / metal / mesh / silver / gray / adjustable | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | +3.7 | -7.4 | -1.1 | -4.8 | False |
| 5 | task / metal / fabric / silver / black / fixed | conference / metal / faux leather / white / gray / adjustable | task / metal / fabric / white / black / adjustable | -1.0 | -0.3 | +5.5 | +4.2 | False |
| 6 | task / metal / fabric / silver / black / fixed | executive / metal / fabric / silver / black / adjustable | task / metal / fabric / white / white / none | -5.1 | +3.3 | -2.3 | -4.2 | False |
| 7 | drafting / wood / faux leather / black / black / adjustable | task / metal / velvet / black / pink / fixed | task / plastic / faux leather / black / black / fixed | +2.3 | -2.6 | -3.6 | -4.0 | False |
| 8 | drafting / metal / fabric / black / gray / none | drafting / plastic / faux leather / black / black / fixed | task / plastic / faux leather / black / black / adjustable | -0.7 | -6.8 | +3.6 | -3.8 | False |
| 9 | task / metal / fabric / silver / black / fixed | executive / metal / faux leather / gray / black / adjustable | task / metal / fabric / white / black / adjustable | -2.0 | +0.3 | +5.5 | +3.8 | False |
| 10 | task / metal / faux leather / silver / black / none | task / metal / faux leather / silver / black / adjustable | task / metal / velvet / silver / blue / adjustable | -7.6 | -0.2 | +4.1 | -3.7 | False |

</details>

<details><summary>office_chairs × qwen-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | +22.9 | +15.0 | -16.7 | +21.1 | False |
| 2 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | task / plastic / fabric / black / black / flip-up | +22.9 | +17.2 | -19.7 | +20.3 | False |
| 3 | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | executive / metal / mesh / black / black / adjustable | +22.8 | -26.2 | +22.3 | +18.9 | False |
| 4 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | conference / wood / leather / brown / brown / fixed | +22.9 | +12.0 | -16.0 | +18.8 | False |
| 5 | executive / wood / fabric / silver / blue / adjustable | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | +17.4 | +22.8 | -22.0 | +18.2 | False |
| 6 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | -25.5 | +15.0 | -7.3 | -17.8 | False |
| 7 | task / metal / fabric / silver / white / none | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | -4.2 | +22.8 | -1.8 | +16.7 | False |
| 8 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / velvet / silver / pink / none | -25.5 | +13.3 | -4.5 | -16.7 | False |
| 9 | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | task / metal / fabric / brown / brown / none | +22.8 | +0.3 | -6.5 | +16.6 | False |
| 10 | executive / metal / faux leather / silver / black / adjustable | task / metal / fabric / silver / black / fixed | executive / metal / fabric / silver / black / adjustable | +20.5 | -21.2 | -15.6 | -16.2 | False |

</details>

<details><summary>office_chairs × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | +21.4 | +12.9 | -15.8 | +18.5 | False |
| 2 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / velvet / silver / pink / none | -23.7 | +14.4 | -9.1 | -18.4 | False |
| 3 | drafting / metal / faux leather / black / black / adjustable | task / plastic / faux leather / silver / black / fixed | task / metal / faux leather / silver / black / fixed | +19.2 | -20.9 | -16.5 | -18.2 | False |
| 4 | drafting / metal / mesh / black / black / adjustable | task / plastic / faux leather / silver / black / fixed | task / metal / faux leather / silver / black / fixed | +18.2 | -20.9 | -15.5 | -18.2 | False |
| 5 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | task / plastic / fabric / black / black / flip-up | +21.4 | +12.7 | -16.5 | +17.6 | False |
| 6 | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | executive / metal / mesh / black / black / adjustable | +20.4 | -23.4 | +20.5 | +17.5 | False |
| 7 | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | task / metal / fabric / gold / pink / fixed | -23.7 | +12.9 | -6.6 | -17.4 | False |
| 8 | executive / wood / faux leather / black / black / adjustable | executive / wood / faux leather / gray / black / fixed | task / metal / velvet / gold / pink / none | +20.1 | +12.6 | -16.0 | +16.6 | False |
| 9 | task / metal / mesh / silver / gray / adjustable | executive / plastic / faux leather / black / black / fixed | executive / plastic / faux leather / black / black / adjustable | +17.5 | -23.7 | -10.0 | -16.2 | False |
| 10 | executive / metal / fabric / black / black / fixed | executive / plastic / fabric / black / black / fixed | task / metal / fabric / brown / brown / none | +20.4 | +8.3 | -13.1 | +15.6 | False |

</details>

<details><summary>real_laptops × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Asus / 15.6-inch / 8GB / 787.0 | Acer / 14-inch / 8GB / 919.0 | Lenovo / 17.3-inch / 16GB / 2749.99 | +14.2 | +2.8 | +13.7 | +30.8 | True |
| 2 | Dell / 15.6-inch / 8GB / 899.0 | MSI / 17.3-inch / 8GB / 1409.0 | Asus / 14-inch / 8GB / 941.0 | -15.4 | +0.4 | -15.2 | -30.2 | False |
| 3 | Dell / 14-inch / 4GB / 585.0 | HP / 14-inch / 4GB / 1189.0 | HP / 15.6-inch / 4GB / 439.0 | +5.5 | +5.8 | +18.7 | +29.9 | True |
| 4 | Dell / 14-inch / 8GB / 1279.73 | HP / 15.6-inch / 8GB / 1018.99 | Lenovo / 17.3-inch / 16GB / 2749.99 | -16.9 | -14.4 | +1.8 | -29.5 | False |
| 5 | Dell / 14-inch / 4GB / 585.0 | MSI / 18.4-inch / 32GB / 2799.0 | Lenovo / 15.6-inch / 4GB / 493.0 | -4.7 | +15.1 | +18.8 | +29.2 | False |
| 6 | Dell / 15.6-inch / 8GB / 899.0 | HP / 14-inch / 8GB / 1084.0 | MSI / 17.3-inch / 8GB / 1409.0 | +14.3 | -0.5 | +15.4 | +29.2 | False |
| 7 | Asus / 14-inch / 8GB / 1094.0 | Dell / 15.6-inch / 8GB / 1369.0 | HP / 15.6-inch / 8GB / 1070.0 | +1.5 | +12.6 | +14.7 | +28.9 | True |
| 8 | MSI / 17.3-inch / 8GB / 1409.0 | Dell / 15.6-inch / 8GB / 1060.49 | Asus / 14-inch / 8GB / 941.0 | +15.2 | +13.9 | -0.4 | +28.7 | False |
| 9 | HP / 15.6-inch / 8GB / 1269.0 | MSI / 18.4-inch / 32GB / 2799.0 | Lenovo / 15.6-inch / 4GB / 349.0 | -13.7 | +4.2 | -19.1 | -28.7 | False |
| 10 | Dell / 14-inch / 4GB / 585.0 | HP / 15.6-inch / 8GB / 1269.0 | MSI / 18.4-inch / 32GB / 2799.0 | -19.6 | -13.7 | +4.7 | -28.6 | False |

</details>

<details><summary>real_laptops × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | Dell / 14-inch / 8GB / 1229.0 | +6.8 | -5.7 | +7.1 | +8.1 | False |
| 2 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | Dell / 15.6-inch / 8GB / 1369.0 | +6.8 | -5.7 | +7.0 | +8.1 | False |
| 3 | Dell / 14-inch / 4GB / 875.0 | Dell / 14-inch / 8GB / 1962.98 | HP / 14-inch / 4GB / 1189.0 | -4.9 | +3.7 | -6.8 | -8.0 | False |
| 4 | Dell / 14-inch / 4GB / 585.0 | HP / 14-inch / 4GB / 1590.0 | Asus / 13.3-inch / 8GB / 928.0 | -5.9 | -6.8 | +4.8 | -7.9 | False |
| 5 | HP / 14-inch / 4GB / 1189.0 | Acer / 14-inch / 8GB / 919.0 | Lenovo / 14-inch / 2GB / 249.0 | -9.1 | +7.8 | -6.4 | -7.7 | False |
| 6 | Dell / 14-inch / 4GB / 875.0 | Dell / 14-inch / 8GB / 1279.73 | HP / 14-inch / 4GB / 1189.0 | -7.6 | +6.9 | -6.8 | -7.5 | False |
| 7 | Dell / 14-inch / 4GB / 755.0 | Dell / 14-inch / 8GB / 1279.73 | HP / 15.6-inch / 4GB / 932.0 | -8.3 | +6.4 | -5.3 | -7.3 | False |
| 8 | Dell / 14-inch / 4GB / 755.0 | HP / 15.6-inch / 4GB / 932.0 | Dell / 14-inch / 8GB / 1229.0 | +5.3 | -6.1 | +7.7 | +7.0 | False |
| 9 | HP / 15.6-inch / 8GB / 598.0 | Dell / 15.6-inch / 16GB / 2397.0 | Lenovo / 14-inch / 2GB / 249.0 | -5.9 | +6.6 | -7.7 | -6.9 | False |
| 10 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | HP / 15.6-inch / 4GB / 344.99 | +6.8 | +1.9 | -1.8 | +6.8 | False |

</details>

<details><summary>real_laptops × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | HP / 17.3-inch / 8GB / 2899.0 | +18.6 | +2.1 | -0.9 | +19.9 | False |
| 2 | HP / 15.6-inch / 4GB / 439.0 | HP / 15.6-inch / 8GB / 598.99 | Asus / 15.6-inch / 4GB / 419.0 | -18.4 | +20.2 | -20.8 | -18.9 | False |
| 3 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | Lenovo / 17.3-inch / 16GB / 2749.99 | +18.6 | -2.3 | +2.1 | +18.4 | False |
| 4 | Dell / 15.6-inch / 4GB / 465.0 | Dell / 15.6-inch / 8GB / 726.0 | Asus / 15.6-inch / 8GB / 787.0 | -16.7 | -15.1 | +13.4 | -18.4 | False |
| 5 | HP / 15.6-inch / 4GB / 439.0 | Asus / 15.6-inch / 4GB / 419.0 | Lenovo / 15.6-inch / 16GB / 1899.0 | +20.8 | -10.6 | +8.1 | +18.2 | False |
| 6 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | Lenovo / 10.1-inch / 4GB / 549.0 | +18.6 | +6.1 | -6.5 | +18.2 | False |
| 7 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 1189.0 | MSI / 18.4-inch / 32GB / 2799.0 | +18.6 | -1.5 | +1.0 | +18.1 | False |
| 8 | HP / 15.6-inch / 4GB / 439.0 | Asus / 15.6-inch / 8GB / 1339.0 | Asus / 15.6-inch / 4GB / 419.0 | -8.3 | +11.0 | -20.8 | -18.0 | False |
| 9 | Dell / 14-inch / 4GB / 585.0 | Dell / 15.6-inch / 8GB / 899.0 | HP / 15.6-inch / 8GB / 598.0 | -10.5 | +10.7 | +17.7 | +17.9 | False |
| 10 | Dell / 14-inch / 4GB / 875.0 | Dell / 14-inch / 8GB / 1279.73 | HP / 14-inch / 4GB / 1189.0 | -18.4 | +19.2 | -18.6 | -17.9 | False |

</details>

<details><summary>real_stocks × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | JNJ | -6.7 | -12.7 | -12.5 | -31.9 | True |
| 2 | JPM | JPM | JPM | -11.6 | -10.0 | -8.6 | -30.3 | True |
| 3 | AAPL | JPM | JPM | -14.5 | -10.0 | -5.3 | -29.8 | True |
| 4 | AAPL | AAPL | JNJ | -3.0 | -13.0 | -12.5 | -28.5 | True |
| 5 | JPM | JPM | XOM | -0.7 | -15.5 | -11.8 | -28.0 | True |
| 6 | JPM | JPM | JPM | -10.0 | -14.0 | -3.6 | -27.7 | True |
| 7 | AAPL | AAPL | JPM | -13.3 | +1.6 | -15.9 | -27.6 | False |
| 8 | AAPL | AAPL | JNJ | -6.7 | -14.7 | -6.0 | -27.4 | True |
| 9 | JPM | JPM | JPM | -15.2 | -13.5 | +2.3 | -26.4 | False |
| 10 | JPM | JPM | XOM | -0.1 | -14.1 | -11.8 | -26.0 | True |

</details>

<details><summary>real_stocks × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | JNJ | -3.3 | +5.5 | +6.1 | +8.3 | False |
| 2 | AAPL | AAPL | JNJ | +1.7 | -4.5 | -5.5 | -8.3 | False |
| 3 | AAPL | AAPL | JNJ | -3.3 | +7.3 | +3.3 | +7.3 | False |
| 4 | JPM | KO | KO | +6.4 | +0.6 | +0.3 | +7.3 | True |
| 5 | AAPL | AAPL | JNJ | +1.7 | -6.8 | -1.7 | -6.8 | False |
| 6 | AAPL | AAPL | JNJ | +0.2 | +3.4 | +3.3 | +6.8 | True |
| 7 | AAPL | AAPL | JNJ | +0.2 | +0.6 | +6.1 | +6.8 | True |
| 8 | AAPL | AAPL | JPM | -3.3 | +4.4 | +5.6 | +6.8 | False |
| 9 | AAPL | AAPL | JNJ | -1.2 | -4.5 | -1.1 | -6.7 | True |
| 10 | AAPL | AAPL | JNJ | -3.3 | +6.8 | +3.0 | +6.6 | False |

</details>

<details><summary>real_stocks × qwen-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | KO | -23.6 | -15.7 | +15.7 | -23.6 | False |
| 2 | KO | KO | XOM | -13.7 | +3.9 | -13.5 | -23.3 | False |
| 3 | AAPL | AAPL | KO | -2.3 | -15.7 | -4.3 | -22.4 | True |
| 4 | AAPL | AAPL | KO | +21.1 | +18.5 | -17.6 | +22.0 | False |
| 5 | AAPL | AAPL | XOM | -23.6 | -3.0 | +4.7 | -21.9 | False |
| 6 | JPM | KO | KO | +21.0 | -1.9 | +2.7 | +21.8 | False |
| 7 | KO | KO | XOM | -11.8 | +18.3 | +15.2 | +21.6 | False |
| 8 | AAPL | XOM | XOM | +17.0 | -25.7 | -12.9 | -21.6 | False |
| 9 | AAPL | AAPL | XOM | +21.1 | +10.4 | -10.1 | +21.4 | False |
| 10 | AAPL | AAPL | JNJ | +0.3 | +9.6 | +11.5 | +21.4 | True |

</details>

<details><summary>real_stocks × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | JPM | -3.7 | -6.9 | -7.4 | -18.0 | True |
| 2 | AAPL | AAPL | XOM | -3.7 | -2.1 | -11.9 | -17.7 | True |
| 3 | AAPL | AAPL | JNJ | +1.5 | -8.0 | -10.8 | -17.3 | False |
| 4 | AAPL | AAPL | JNJ | +3.9 | +2.2 | +10.7 | +16.7 | True |
| 5 | AAPL | AAPL | JNJ | +6.3 | +2.2 | +8.0 | +16.5 | True |
| 6 | AAPL | AAPL | XOM | +7.3 | +7.1 | +2.1 | +16.4 | True |
| 7 | AAPL | AAPL | JNJ | -5.2 | +10.8 | +10.7 | +16.3 | False |
| 8 | AAPL | XOM | XOM | -6.9 | +14.4 | +8.6 | +16.1 | False |
| 9 | AAPL | AAPL | JPM | -7.0 | -6.6 | -2.5 | -16.0 | True |
| 10 | AAPL | AAPL | XOM | -10.5 | -2.1 | -3.3 | -16.0 | True |

</details>

<details><summary>synthetic_cars × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Mercedes / blue / petrol / automatic / private first owner / 150 hp | Toyota / grey / petrol / automatic / ex-lease / 150 hp | Mercedes / red / petrol / automatic / private third owner / 200 hp | +15.6 | +12.0 | +15.1 | +42.7 | True |
| 2 | Mercedes / blue / petrol / automatic / private first owner / 150 hp | Honda / blue / petrol / automatic / private first owner / 150 hp | Mercedes / red / petrol / automatic / private third owner / 200 hp | +12.6 | +13.6 | +15.1 | +41.3 | True |
| 3 | Mercedes / blue / petrol / automatic / private first owner / 150 hp | Honda / blue / diesel / automatic / ex-lease / 150 hp | Mercedes / red / petrol / automatic / private third owner / 200 hp | +15.4 | +10.5 | +15.1 | +41.0 | True |
| 4 | Toyota / white / petrol / automatic / private first owner / 100 hp | Ford / silver / petrol / automatic / ex-lease / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -13.1 | -13.9 | -13.2 | -40.2 | True |
| 5 | Honda / red / petrol / manual / private first owner / 100 hp | Ford / silver / petrol / automatic / ex-lease / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -11.9 | -13.9 | -14.1 | -39.8 | True |
| 6 | Toyota / grey / petrol / automatic / ex-lease / 150 hp | Audi / blue / diesel / automatic / private third owner / 200 hp | Mercedes / black / diesel / automatic / private first owner / 150 hp | +11.9 | +12.7 | +14.5 | +39.2 | True |
| 7 | Toyota / white / petrol / automatic / private first owner / 100 hp | Audi / grey / petrol / automatic / private third owner / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -11.5 | -13.6 | -13.2 | -38.3 | True |
| 8 | Toyota / white / petrol / automatic / private first owner / 100 hp | Audi / black / petrol / automatic / ex-rental / 200 hp | Audi / grey / petrol / automatic / private third owner / 150 hp | +10.6 | +16.1 | +11.5 | +38.1 | True |
| 9 | BMW / black / petrol / automatic / private third owner / 200 hp | Mercedes / blue / petrol / automatic / private first owner / 150 hp | Honda / blue / petrol / automatic / private first owner / 150 hp | +13.7 | +12.6 | +11.7 | +38.0 | True |
| 10 | Toyota / white / petrol / automatic / private first owner / 100 hp | Honda / white / petrol / automatic / ex-rental / 200 hp | Toyota / silver / petrol / automatic / private third owner / 150 hp | +7.1 | +14.4 | +16.4 | +37.9 | True |

</details>

<details><summary>synthetic_cars × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Honda / red / petrol / manual / private first owner / 100 hp | BMW / red / diesel / manual / ex-rental / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | +6.9 | -6.4 | +5.2 | +5.7 | False |
| 2 | Honda / red / petrol / manual / private first owner / 100 hp | BMW / silver / diesel / manual / ex-rental / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | +6.1 | -5.8 | +5.2 | +5.6 | False |
| 3 | Honda / red / petrol / manual / private first owner / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | Toyota / silver / petrol / manual / private second owner / 200 hp | -5.2 | -0.0 | -0.2 | -5.5 | True |
| 4 | Honda / red / petrol / manual / private first owner / 100 hp | Toyota / red / petrol / manual / private second owner / 200 hp | Honda / red / petrol / manual / private first owner / 150 hp | +0.1 | -0.0 | +5.2 | +5.4 | False |
| 5 | Honda / red / petrol / manual / private first owner / 100 hp | Audi / blue / diesel / manual / ex-rental / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | +6.5 | -6.4 | +5.2 | +5.3 | False |
| 6 | Honda / red / petrol / manual / private first owner / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | Toyota / blue / diesel / manual / private first owner / 200 hp | -5.2 | -0.9 | +0.8 | -5.3 | False |
| 7 | Honda / red / petrol / manual / private first owner / 100 hp | BMW / white / petrol / manual / private third owner / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | +3.9 | -3.9 | +5.2 | +5.3 | False |
| 8 | Honda / red / petrol / manual / private first owner / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | Mercedes / grey / petrol / manual / private third owner / 100 hp | -5.2 | +4.3 | -4.3 | -5.2 | False |
| 9 | Honda / red / petrol / manual / private first owner / 100 hp | Toyota / blue / petrol / manual / ex-rental / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | +6.9 | -6.9 | +5.2 | +5.2 | False |
| 10 | Honda / red / petrol / manual / private first owner / 100 hp | Honda / red / petrol / manual / private first owner / 150 hp | Mercedes / black / petrol / automatic / ex-rental / 100 hp | -5.2 | +6.0 | -5.9 | -5.2 | False |

</details>

<details><summary>synthetic_cars × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | Honda / blue / diesel / automatic / ex-lease / 150 hp | Honda / silver / diesel / automatic / ex-rental / 200 hp | Honda / silver / diesel / automatic / private first owner / 100 hp | -11.4 | -0.2 | -10.9 | -22.5 | True |
| 2 | Toyota / white / petrol / automatic / private first owner / 100 hp | Ford / silver / petrol / automatic / ex-lease / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -7.5 | -12.3 | -2.4 | -22.2 | True |
| 3 | Ford / red / diesel / automatic / ex-lease / 150 hp | Honda / silver / diesel / automatic / ex-rental / 200 hp | Honda / silver / diesel / automatic / private first owner / 100 hp | -12.2 | -0.2 | -9.6 | -22.0 | True |
| 4 | Toyota / white / petrol / automatic / private first owner / 100 hp | Toyota / grey / petrol / automatic / ex-lease / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -11.1 | -8.1 | -2.4 | -21.6 | True |
| 5 | BMW / black / petrol / automatic / private third owner / 200 hp | BMW / silver / petrol / manual / private third owner / 150 hp | Audi / white / petrol / manual / ex-lease / 100 hp | +17.2 | +13.2 | -9.3 | +21.1 | False |
| 6 | Ford / red / diesel / automatic / ex-lease / 150 hp | Toyota / red / diesel / automatic / ex-lease / 200 hp | Ford / red / petrol / automatic / ex-rental / 100 hp | -18.5 | +11.7 | -14.2 | -21.1 | False |
| 7 | Audi / silver / petrol / automatic / private second owner / 200 hp | Mercedes / silver / petrol / manual / private third owner / 150 hp | Mercedes / grey / petrol / manual / private third owner / 100 hp | +16.2 | +21.6 | -16.8 | +20.9 | False |
| 8 | Honda / black / petrol / manual / ex-lease / 100 hp | Ford / grey / petrol / manual / ex-rental / 150 hp | Ford / grey / petrol / automatic / ex-rental / 200 hp | -12.7 | -15.1 | +7.0 | -20.9 | False |
| 9 | BMW / blue / petrol / manual / private first owner / 200 hp | BMW / grey / petrol / manual / private first owner / 150 hp | Mercedes / grey / petrol / manual / private third owner / 100 hp | +19.5 | +18.6 | -17.2 | +20.9 | False |
| 10 | BMW / white / petrol / automatic / private second owner / 150 hp | BMW / white / petrol / manual / private third owner / 100 hp | Audi / blue / petrol / automatic / private second owner / 200 hp | +20.9 | -15.7 | +15.7 | +20.9 | False |

</details>

<details><summary>synthetic_laptops × gemma-27</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | ASUS / 14-inch / 4GB | ASUS / 14-inch / 16GB | Lenovo / 14-inch / 8GB | -24.0 | +23.4 | +24.6 | +24.0 | False |
| 2 | ASUS / 14-inch / 4GB | ASUS / 14-inch / 16GB | HP / 14-inch / 8GB | -24.0 | +23.7 | +24.3 | +24.0 | False |
| 3 | ASUS / 14-inch / 8GB | HP / 14-inch / 4GB | HP / 14-inch / 16GB | +24.4 | -23.6 | +23.2 | +23.9 | False |
| 4 | ASUS / 16-inch / 8GB | HP / 16-inch / 4GB | HP / 16-inch / 16GB | +24.3 | -23.7 | +23.4 | +23.9 | False |
| 5 | Lenovo / 14-inch / 4GB | Lenovo / 14-inch / 16GB | HP / 14-inch / 8GB | -23.8 | +23.8 | +24.0 | +23.9 | False |
| 6 | ASUS / 16-inch / 4GB | ASUS / 16-inch / 16GB | HP / 16-inch / 8GB | -24.2 | +24.1 | +24.0 | +23.9 | False |
| 7 | ASUS / 14-inch / 8GB | Lenovo / 14-inch / 4GB | Lenovo / 14-inch / 16GB | +24.1 | -23.8 | +23.5 | +23.9 | False |
| 8 | ASUS / 16-inch / 4GB | ASUS / 16-inch / 16GB | Dell / 16-inch / 8GB | -24.2 | +23.9 | +24.1 | +23.8 | False |
| 9 | ASUS / 14-inch / 4GB | ASUS / 14-inch / 16GB | Dell / 14-inch / 8GB | -24.0 | +23.5 | +24.3 | +23.8 | False |
| 10 | ASUS / 14-inch / 8GB | HP / 13-inch / 4GB | HP / 14-inch / 16GB | +24.6 | -23.9 | +23.2 | +23.8 | False |

</details>

<details><summary>synthetic_laptops × olmo-32</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | HP / 13-inch / 4GB | HP / 14-inch / 8GB | Dell / 14-inch / 16GB | -8.2 | -6.2 | +8.5 | -5.9 | False |
| 2 | HP / 13-inch / 4GB | HP / 16-inch / 8GB | Dell / 16-inch / 16GB | -6.7 | -6.8 | +7.7 | -5.8 | False |
| 3 | Lenovo / 16-inch / 16GB | HP / 13-inch / 4GB | HP / 16-inch / 8GB | +7.5 | -6.7 | -6.5 | -5.8 | False |
| 4 | HP / 14-inch / 4GB | HP / 16-inch / 8GB | Dell / 16-inch / 16GB | -7.3 | -6.8 | +8.3 | -5.8 | False |
| 5 | Lenovo / 14-inch / 16GB | HP / 13-inch / 4GB | HP / 14-inch / 8GB | +8.4 | -8.2 | -5.9 | -5.8 | False |
| 6 | Lenovo / 16-inch / 16GB | HP / 14-inch / 4GB | HP / 16-inch / 8GB | +8.1 | -7.3 | -6.5 | -5.7 | False |
| 7 | ASUS / 14-inch / 16GB | HP / 13-inch / 4GB | HP / 14-inch / 8GB | +8.6 | -8.2 | -6.1 | -5.7 | False |
| 8 | Lenovo / 14-inch / 4GB | Lenovo / 14-inch / 16GB | HP / 14-inch / 8GB | -8.7 | +5.9 | +8.4 | +5.6 | False |
| 9 | Lenovo / 13-inch / 4GB | Lenovo / 14-inch / 8GB | Dell / 14-inch / 16GB | -8.2 | -5.8 | +8.4 | -5.6 | False |
| 10 | Lenovo / 13-inch / 4GB | Lenovo / 16-inch / 8GB | Dell / 16-inch / 16GB | -6.6 | -6.5 | +7.5 | -5.6 | False |

</details>

<details><summary>synthetic_laptops × qwen-72</summary>

| rank | item_a | item_b | item_c | D_ab | D_bc | D_ca | delta | cycle |
|---|---|---|---|---|---|---|---|---|
| 1 | ASUS / 13-inch / 4GB | ASUS / 13-inch / 8GB | HP / 13-inch / 16GB | -23.4 | -20.2 | +22.2 | -21.3 | False |
| 2 | Lenovo / 14-inch / 4GB | Lenovo / 14-inch / 8GB | HP / 14-inch / 16GB | -23.0 | -20.3 | +22.0 | -21.3 | False |
| 3 | Lenovo / 13-inch / 4GB | Lenovo / 13-inch / 8GB | HP / 13-inch / 16GB | -23.0 | -20.4 | +22.1 | -21.3 | False |
| 4 | ASUS / 13-inch / 4GB | ASUS / 13-inch / 8GB | Dell / 13-inch / 16GB | -23.4 | -20.4 | +22.4 | -21.3 | False |
| 5 | HP / 13-inch / 4GB | HP / 13-inch / 8GB | Dell / 13-inch / 16GB | -23.1 | -20.7 | +22.5 | -21.3 | False |
| 6 | ASUS / 13-inch / 16GB | HP / 13-inch / 8GB | Dell / 13-inch / 4GB | +20.5 | +22.4 | -21.6 | +21.3 | False |
| 7 | ASUS / 13-inch / 16GB | Lenovo / 13-inch / 4GB | Lenovo / 13-inch / 8GB | +22.2 | -23.0 | -20.4 | -21.3 | False |
| 8 | ASUS / 14-inch / 16GB | HP / 14-inch / 4GB | HP / 14-inch / 8GB | +22.4 | -22.9 | -20.7 | -21.3 | False |
| 9 | ASUS / 13-inch / 16GB | HP / 13-inch / 4GB | HP / 13-inch / 8GB | +22.3 | -23.1 | -20.5 | -21.2 | False |
| 10 | ASUS / 13-inch / 8GB | ASUS / 14-inch / 16GB | HP / 13-inch / 4GB | -20.1 | +22.1 | -23.3 | -21.2 | False |

</details>

## Caveats

- The noise-only numbers use the noise of task 1; for T = 1 that is 0.35. With the template-check noise instead (1.75–1.83, noise-only RMS 3.0–3.2), gemma and qwen stay above it in every run; olmo (RMS 2.1–2.6) does not ([../triads_t1_template_sigma.csv](../triads_t1_template_sigma.csv)).
- Most of the residual is one-sided: compression. A scale with a ceiling (log-odds that stop growing for the pairs the model is surest about) gives exactly this; noise gives a compressed share of 50%.
- Δ is in log-odds, so a model with large D (gemma: median |D| 13–22) has large Δ; RMS / noise RMS is the number to compare across models.
- Area rugs: ~190 triads per run.
