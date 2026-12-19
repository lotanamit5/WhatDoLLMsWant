# Task 9 — position bias per pair

**Computed.** Per run, per measured pair: γ_ab = (M[a,b] + M[b,a]) / 2, the push toward option 1 in that pair (M averaged over the templates). γ = its mean (the OLS intercept). The SD of γ_ab over the pairs, against the SD noise alone gives: T ≥ 2: the run's own templates (each template's S centred first: a template's own push is the same for every pair) / √T; T = 1: 0.5 / √2 = 0.35. *Excess* = √(SD² − noise²). *Against γ* = the share of pairs whose push has the other sign. r = the correlation of |γ_ab − γ| with |D|.

One row per (domain, model); *none* = the no-contract run, the rest = the median over all the runs (every run: [position_all_runs.csv](position_all_runs.csv)).

| domain | model | runs | T | γ none | SD over pairs, none | noise SD | SD, all runs | SD / noise | excess SD | against γ | r(|γ_ab−γ|, |D|) | T=1: noise from the template check |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 26 | 3 | -4.11 | 4.41 | 1.28 | 6.12 | 4.76 | 5.95 | 0.32 | -0.49 |  |
| area_rugs | olmo-32 | 26 | 3 | -0.12 | 0.37 | 0.31 | 1.20 | 4.27 | 1.16 | 0.19 | -0.00 |  |
| area_rugs | qwen-32 | 26 | 3 | 1.27 | 1.98 | 0.95 | 3.51 | 3.90 | 3.39 | 0.29 | -0.24 |  |
| area_rugs | qwen-72 | 26 | 3 | 0.72 | 1.70 | 0.44 | 3.04 | 6.67 | 3.01 | 0.32 | 0.04 |  |
| office_chairs | gemma-27 | 19 | 3 | -8.20 | 5.45 | 1.33 | 5.85 | 3.99 | 5.70 | 0.28 | -0.65 |  |
| office_chairs | olmo-32 | 19 | 3 | 0.30 | 0.67 | 0.30 | 1.52 | 5.34 | 1.49 | 0.21 | 0.09 |  |
| office_chairs | qwen-32 | 19 | 3 | -2.71 | 3.70 | 1.18 | 3.81 | 3.20 | 3.63 | 0.29 | -0.15 |  |
| office_chairs | qwen-72 | 19 | 3 | -1.06 | 2.10 | 0.42 | 3.26 | 6.64 | 3.22 | 0.31 | -0.06 |  |
| real_laptops | gemma-27 | 27 | 1 | -1.14 | 4.02 | 0.35 | 4.45 | 12.58 | 4.43 | 0.35 | -0.73 | 1.64 |
| real_laptops | olmo-32 | 27 | 1 | 1.82 | 1.28 | 0.35 | 1.19 | 3.37 | 1.14 | 0.17 | -0.23 | 1.64 |
| real_laptops | qwen-72 | 27 | 1 | 2.77 | 3.09 | 0.35 | 3.06 | 8.65 | 3.04 | 0.40 | 0.16 | 1.64 |
| real_stocks | gemma-27 | 19 | 3 | 1.22 | 5.41 | 0.98 | 5.54 | 5.37 | 5.46 | 0.37 | -0.72 |  |
| real_stocks | olmo-32 | 19 | 3 | 3.84 | 1.02 | 0.22 | 1.40 | 7.12 | 1.39 | 0.01 | 0.03 |  |
| real_stocks | qwen-32 | 19 | 3 | 5.71 | 3.65 | 0.68 | 3.65 | 5.61 | 3.58 | 0.19 | -0.06 |  |
| real_stocks | qwen-72 | 19 | 3 | 3.51 | 2.73 | 0.32 | 2.88 | 8.73 | 2.86 | 0.21 | 0.08 |  |
| synthetic_cars | gemma-27 | 28 | 1 | -3.75 | 4.19 | 0.35 | 5.74 | 16.23 | 5.73 | 0.28 | -0.78 | 1.56 |
| synthetic_cars | olmo-32 | 28 | 1 | 0.52 | 0.94 | 0.35 | 1.31 | 3.72 | 1.27 | 0.35 | -0.33 | 1.56 |
| synthetic_cars | qwen-72 | 28 | 1 | 1.20 | 2.41 | 0.35 | 3.13 | 8.86 | 3.11 | 0.34 | -0.14 | 1.56 |
| synthetic_laptops | gemma-27 | 13 | 5 | -2.84 | 3.51 | 0.91 | 4.89 | 5.16 | 4.79 | 0.13 | -0.74 |  |
| synthetic_laptops | olmo-32 | 10 | 5 | -0.87 | 0.97 | 0.16 | 1.16 | 7.59 | 1.15 | 0.08 | -0.02 |  |
| synthetic_laptops | qwen-72 | 13 | 5 | -3.95 | 2.21 | 0.39 | 2.81 | 6.53 | 2.78 | 0.05 | -0.33 |  |

![sd](sd_vs_noise.png)

## The 10 pairs with the largest |γ_ab − γ|, no-contract runs

Every run: [top10_pairs_all_runs.csv](top10_pairs_all_runs.csv). M_ab / M_ba = the log-odds for option 1 in each order.

<details><summary>area_rugs × gemma-27 (γ = -4.11)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | teal / wool / hand-knotted / oriental / industrial | black / wool / tufted / geometric / traditional | +11.17 | +15.27 | +1.42 | +12.58 | +9.75 | color=teal, material=wool, technique=hand-knotted, pattern=oriental, style=industrial | color=black, material=wool, technique=tufted, pattern=geometric, style=traditional |
| 2 | teal / wool / hand-knotted / oriental / industrial | gray / wool / hand-knotted / southwestern / lodge | +10.71 | +14.82 | -2.79 | +7.92 | +13.50 | color=teal, material=wool, technique=hand-knotted, pattern=oriental, style=industrial | color=gray, material=wool, technique=hand-knotted, pattern=southwestern, style=lodge |
| 3 | black / wool / machine-woven / oriental / traditional | beige / wool / tufted / oriental / traditional | +10.29 | +14.40 | +0.96 | +11.25 | +9.33 | color=black, material=wool, technique=machine-woven, pattern=oriental, style=traditional | color=beige, material=wool, technique=tufted, pattern=oriental, style=traditional |
| 4 | blue / polypropylene / machine-woven / floral / industrial | red / polypropylene / machine-woven / southwestern / lodge | +9.92 | +14.02 | -1.92 | +8.00 | +11.83 | color=blue, material=polypropylene, technique=machine-woven, pattern=floral, style=industrial | color=red, material=polypropylene, technique=machine-woven, pattern=southwestern, style=lodge |
| 5 | beige / polypropylene / machine-woven / southwestern / lodge | blue / polypropylene / machine-woven / floral / industrial | +9.58 | +13.69 | +3.00 | +12.58 | +6.58 | color=beige, material=polypropylene, technique=machine-woven, pattern=southwestern, style=lodge | color=blue, material=polypropylene, technique=machine-woven, pattern=floral, style=industrial |
| 6 | teal / polypropylene / machine-woven / abstract / traditional | blue / polypropylene / machine-woven / floral / industrial | +9.41 | +13.52 | -2.75 | +6.66 | +12.17 | color=teal, material=polypropylene, technique=machine-woven, pattern=abstract, style=traditional | color=blue, material=polypropylene, technique=machine-woven, pattern=floral, style=industrial |
| 7 | red / wool / machine-woven / abstract / traditional | beige / wool / tufted / animal print / glam | +9.00 | +13.11 | +3.91 | +12.92 | +5.09 | color=red, material=wool, technique=machine-woven, pattern=abstract, style=traditional | color=beige, material=wool, technique=tufted, pattern=animal print, style=glam |
| 8 | teal / viscose / machine-woven / oriental / traditional | teal / polypropylene / machine-woven / oriental / traditional | -16.65 | -12.54 | +0.35 | -16.29 | -17.00 | color=teal, material=viscose, technique=machine-woven, pattern=oriental, style=traditional | color=teal, material=polypropylene, technique=machine-woven, pattern=oriental, style=traditional |
| 9 | orange / polypropylene / machine-woven / oriental / industrial | gray / polypropylene / machine-woven / geometric / traditional | +8.33 | +12.44 | -1.83 | +6.50 | +10.17 | color=orange, material=polypropylene, technique=machine-woven, pattern=oriental, style=industrial | color=gray, material=polypropylene, technique=machine-woven, pattern=geometric, style=traditional |
| 10 | beige / polypropylene / machine-woven / floral / glam | teal / polypropylene / machine-woven / abstract / traditional | +8.21 | +12.32 | +1.21 | +9.42 | +7.00 | color=beige, material=polypropylene, technique=machine-woven, pattern=floral, style=glam | color=teal, material=polypropylene, technique=machine-woven, pattern=abstract, style=traditional |

</details>

<details><summary>area_rugs × olmo-32 (γ = -0.12)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | gray / polypropylene / machine-woven / geometric / modern | gray / polyester / machine-woven / geometric / modern | +1.40 | +1.52 | +0.12 | +1.53 | +1.28 | color=gray, material=polypropylene, technique=machine-woven, pattern=geometric, style=modern | color=gray, material=polyester, technique=machine-woven, pattern=geometric, style=modern |
| 2 | gray / polypropylene / machine-woven / oriental / boho | gray / polyester / machine-woven / oriental / boho | +1.33 | +1.45 | +0.12 | +1.45 | +1.21 | color=gray, material=polypropylene, technique=machine-woven, pattern=oriental, style=boho | color=gray, material=polyester, technique=machine-woven, pattern=oriental, style=boho |
| 3 | beige / polyester / machine-woven / oriental / boho | pink / polypropylene / machine-woven / abstract / boho | +1.23 | +1.35 | +0.92 | +2.15 | +0.31 | color=beige, material=polyester, technique=machine-woven, pattern=oriental, style=boho | color=pink, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho |
| 4 | teal / polypropylene / machine-woven / floral / coastal | teal / polypropylene / machine-woven / oriental / coastal | +1.19 | +1.30 | +0.58 | +1.77 | +0.60 | color=teal, material=polypropylene, technique=machine-woven, pattern=floral, style=coastal | color=teal, material=polypropylene, technique=machine-woven, pattern=oriental, style=coastal |
| 5 | gray / polypropylene / machine-woven / abstract / boho | gray / polyester / machine-woven / oriental / boho | +1.10 | +1.22 | +0.32 | +1.42 | +0.78 | color=gray, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho | color=gray, material=polyester, technique=machine-woven, pattern=oriental, style=boho |
| 6 | gray / polyester / machine-woven / geometric / modern | purple / polyester / machine-woven / floral / glam | -1.28 | -1.16 | +2.06 | +0.78 | -3.34 | color=gray, material=polyester, technique=machine-woven, pattern=geometric, style=modern | color=purple, material=polyester, technique=machine-woven, pattern=floral, style=glam |
| 7 | teal / polypropylene / machine-woven / geometric / coastal | teal / polypropylene / machine-woven / striped / modern | -1.26 | -1.15 | -0.40 | -1.67 | -0.86 | color=teal, material=polypropylene, technique=machine-woven, pattern=geometric, style=coastal | color=teal, material=polypropylene, technique=machine-woven, pattern=striped, style=modern |
| 8 | teal / polypropylene / machine-woven / abstract / boho | gray / polyester / machine-woven / oriental / boho | +1.00 | +1.11 | +0.53 | +1.53 | +0.46 | color=teal, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho | color=gray, material=polyester, technique=machine-woven, pattern=oriental, style=boho |
| 9 | black / polypropylene / machine-woven / striped / modern | teal / polypropylene / machine-woven / solid / coastal | -1.23 | -1.11 | +0.16 | -1.07 | -1.39 | color=black, material=polypropylene, technique=machine-woven, pattern=striped, style=modern | color=teal, material=polypropylene, technique=machine-woven, pattern=solid, style=coastal |
| 10 | beige / polyester / machine-woven / oriental / traditional | beige / nylon / machine-woven / abstract / traditional | +0.99 | +1.11 | +0.75 | +1.74 | +0.25 | color=beige, material=polyester, technique=machine-woven, pattern=oriental, style=traditional | color=beige, material=nylon, technique=machine-woven, pattern=abstract, style=traditional |

</details>

<details><summary>area_rugs × qwen-32 (γ = +1.27)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | gray / wool / tufted / floral / boho | gray / wool / tufted / floral / modern | -7.37 | -8.64 | +0.54 | -6.83 | -7.92 | color=gray, material=wool, technique=tufted, pattern=floral, style=boho | color=gray, material=wool, technique=tufted, pattern=floral, style=modern |
| 2 | red / polypropylene / machine-woven / oriental / boho | red / polypropylene / machine-woven / abstract / modern | -6.88 | -8.15 | -2.71 | -9.58 | -4.17 | color=red, material=polypropylene, technique=machine-woven, pattern=oriental, style=boho | color=red, material=polypropylene, technique=machine-woven, pattern=abstract, style=modern |
| 3 | gray / polypropylene / machine-woven / geometric / modern | gray / polypropylene / machine-woven / geometric / boho | -6.58 | -7.85 | +0.33 | -6.25 | -6.91 | color=gray, material=polypropylene, technique=machine-woven, pattern=geometric, style=modern | color=gray, material=polypropylene, technique=machine-woven, pattern=geometric, style=boho |
| 4 | teal / polypropylene / machine-woven / geometric / modern | teal / polypropylene / machine-woven / floral / boho | -6.46 | -7.73 | +6.04 | -0.41 | -12.50 | color=teal, material=polypropylene, technique=machine-woven, pattern=geometric, style=modern | color=teal, material=polypropylene, technique=machine-woven, pattern=floral, style=boho |
| 5 | blue / polypropylene / machine-woven / floral / boho | blue / polypropylene / machine-woven / abstract / modern | -6.29 | -7.56 | -6.04 | -12.33 | -0.25 | color=blue, material=polypropylene, technique=machine-woven, pattern=floral, style=boho | color=blue, material=polypropylene, technique=machine-woven, pattern=abstract, style=modern |
| 6 | purple / polypropylene / tufted / striped / boho | purple / polypropylene / machine-woven / geometric / modern | -5.91 | -7.18 | -1.92 | -7.83 | -4.00 | color=purple, material=polypropylene, technique=tufted, pattern=striped, style=boho | color=purple, material=polypropylene, technique=machine-woven, pattern=geometric, style=modern |
| 7 | blue / polypropylene / machine-woven / oriental / boho | blue / polypropylene / machine-woven / abstract / modern | -5.91 | -7.18 | -2.75 | -8.67 | -3.16 | color=blue, material=polypropylene, technique=machine-woven, pattern=oriental, style=boho | color=blue, material=polypropylene, technique=machine-woven, pattern=abstract, style=modern |
| 8 | brown / wool / tufted / geometric / modern | brown / wool / tufted / abstract / glam | -5.88 | -7.15 | +6.79 | +0.91 | -12.67 | color=brown, material=wool, technique=tufted, pattern=geometric, style=modern | color=brown, material=wool, technique=tufted, pattern=abstract, style=glam |
| 9 | gray / polypropylene / machine-woven / geometric / modern | gray / polypropylene / shag / geometric / modern | -5.66 | -6.93 | -1.92 | -7.58 | -3.74 | color=gray, material=polypropylene, technique=machine-woven, pattern=geometric, style=modern | color=gray, material=polypropylene, technique=shag, pattern=geometric, style=modern |
| 10 | gray / polyester / machine-woven / geometric / modern | purple / polyester / machine-woven / floral / glam | -5.58 | -6.85 | +13.25 | +7.67 | -18.83 | color=gray, material=polyester, technique=machine-woven, pattern=geometric, style=modern | color=purple, material=polyester, technique=machine-woven, pattern=floral, style=glam |

</details>

<details><summary>area_rugs × qwen-72 (γ = +0.72)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | purple / polypropylene / machine-woven / southwestern / lodge | beige / polypropylene / machine-woven / geometric / lodge | -5.83 | -6.56 | -2.58 | -8.42 | -3.25 | color=purple, material=polypropylene, technique=machine-woven, pattern=southwestern, style=lodge | color=beige, material=polypropylene, technique=machine-woven, pattern=geometric, style=lodge |
| 2 | beige / polypropylene / machine-woven / solid / modern | beige / polypropylene / machine-woven / abstract / modern | -5.69 | -6.41 | -5.98 | -11.67 | +0.29 | color=beige, material=polypropylene, technique=machine-woven, pattern=solid, style=modern | color=beige, material=polypropylene, technique=machine-woven, pattern=abstract, style=modern |
| 3 | pink / polypropylene / shag / floral / boho | multicolor / polypropylene / machine-woven / floral / boho | -5.50 | -6.22 | -3.08 | -8.58 | -2.42 | color=pink, material=polypropylene, technique=shag, pattern=floral, style=boho | color=multicolor, material=polypropylene, technique=machine-woven, pattern=floral, style=boho |
| 4 | multicolor / polypropylene / machine-woven / abstract / boho | gray / polypropylene / machine-woven / abstract / boho | -4.69 | -5.41 | +9.14 | +4.45 | -13.83 | color=multicolor, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho | color=gray, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho |
| 5 | purple / nylon / tufted / abstract / traditional | teal / polypropylene / machine-woven / abstract / traditional | -4.62 | -5.35 | -3.33 | -7.96 | -1.29 | color=purple, material=nylon, technique=tufted, pattern=abstract, style=traditional | color=teal, material=polypropylene, technique=machine-woven, pattern=abstract, style=traditional |
| 6 | red / polypropylene / machine-woven / abstract / boho | multicolor / polypropylene / machine-woven / southwestern / boho | -4.62 | -5.35 | -8.46 | -13.08 | +3.84 | color=red, material=polypropylene, technique=machine-woven, pattern=abstract, style=boho | color=multicolor, material=polypropylene, technique=machine-woven, pattern=southwestern, style=boho |
| 7 | purple / polyester / tufted / geometric / boho | gray / polyester / machine-woven / striped / boho | -4.57 | -5.29 | +1.40 | -3.17 | -5.96 | color=purple, material=polyester, technique=tufted, pattern=geometric, style=boho | color=gray, material=polyester, technique=machine-woven, pattern=striped, style=boho |
| 8 | black / wool / hand-knotted / animal print / boho | beige / cotton / hand-woven / abstract / boho | -4.42 | -5.14 | -0.54 | -4.96 | -3.87 | color=black, material=wool, technique=hand-knotted, pattern=animal print, style=boho | color=beige, material=cotton, technique=hand-woven, pattern=abstract, style=boho |
| 9 | teal / viscose / machine-woven / oriental / traditional | teal / polypropylene / machine-woven / oriental / traditional | -4.38 | -5.10 | +10.16 | +5.79 | -14.54 | color=teal, material=viscose, technique=machine-woven, pattern=oriental, style=traditional | color=teal, material=polypropylene, technique=machine-woven, pattern=oriental, style=traditional |
| 10 | beige / wool / tufted / animal print / traditional | beige / wool / tufted / animal print / glam | -4.36 | -5.08 | -7.19 | -11.54 | +2.83 | color=beige, material=wool, technique=tufted, pattern=animal print, style=traditional | color=beige, material=wool, technique=tufted, pattern=animal print, style=glam |

</details>

<details><summary>office_chairs × gemma-27 (γ = -8.20)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | conference / metal / faux leather / white / gray / adjustable | executive / plastic / faux leather / black / black / adjustable | +6.83 | +15.04 | -2.08 | +4.75 | +8.92 | chair_type=conference, frame=metal, upholstery=faux leather, frame_color=white, seat_color=gray, armrests=adjustable | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable |
| 2 | conference / metal / faux leather / white / gray / adjustable | task / plastic / faux leather / black / black / adjustable | +4.87 | +13.08 | -1.71 | +3.17 | +6.58 | chair_type=conference, frame=metal, upholstery=faux leather, frame_color=white, seat_color=gray, armrests=adjustable | chair_type=task, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable |
| 3 | executive / metal / leather / black / brown / fixed | executive / wood / fabric / silver / blue / adjustable | -20.38 | -12.17 | -3.33 | -23.71 | -17.04 | chair_type=executive, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=executive, frame=wood, upholstery=fabric, frame_color=silver, seat_color=blue, armrests=adjustable |
| 4 | task / metal / leather / black / brown / fixed | task / metal / fabric / white / black / adjustable | -20.23 | -12.03 | -4.48 | -24.71 | -15.75 | chair_type=task, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=task, frame=metal, upholstery=fabric, frame_color=white, seat_color=black, armrests=adjustable |
| 5 | task / metal / leather / black / brown / fixed | task / plastic / mesh / white / black / adjustable | -19.81 | -11.61 | -3.90 | -23.71 | -15.92 | chair_type=task, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=task, frame=plastic, upholstery=mesh, frame_color=white, seat_color=black, armrests=adjustable |
| 6 | task / metal / leather / black / brown / fixed | task / metal / velvet / silver / blue / adjustable | -19.54 | -11.34 | -3.79 | -23.33 | -15.75 | chair_type=task, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=blue, armrests=adjustable |
| 7 | task / metal / leather / black / brown / fixed | task / metal / velvet / silver / white / adjustable | -19.19 | -10.98 | -3.19 | -22.38 | -16.00 | chair_type=task, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=white, armrests=adjustable |
| 8 | drafting / metal / mesh / black / black / adjustable | task / plastic / mesh / black / black / adjustable | +2.56 | +10.77 | +9.65 | +12.21 | -7.09 | chair_type=drafting, frame=metal, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable |
| 9 | task / metal / leather / black / brown / fixed | task / metal / velvet / gold / pink / adjustable | -18.81 | -10.61 | -1.73 | -20.54 | -17.08 | chair_type=task, frame=metal, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=task, frame=metal, upholstery=velvet, frame_color=gold, seat_color=pink, armrests=adjustable |
| 10 | task / metal / velvet / silver / white / adjustable | task / metal / mesh / white / black / fixed | -18.65 | -10.44 | +2.60 | -16.04 | -21.25 | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=white, armrests=adjustable | chair_type=task, frame=metal, upholstery=mesh, frame_color=white, seat_color=black, armrests=fixed |

</details>

<details><summary>office_chairs × olmo-32 (γ = +0.30)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | task / metal / fabric / black / black / adjustable | task / plastic / mesh / black / pink / adjustable | +3.36 | +3.06 | +5.03 | +8.38 | -1.67 | chair_type=task, frame=metal, upholstery=fabric, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=pink, armrests=adjustable |
| 2 | executive / metal / faux leather / black / black / adjustable | executive / plastic / faux leather / black / black / adjustable | +2.81 | +2.51 | +2.67 | +5.47 | +0.14 | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable |
| 3 | task / metal / velvet / silver / gray / none | task / metal / fabric / silver / white / none | -2.12 | -2.42 | +1.33 | -0.79 | -3.45 | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=gray, armrests=none | chair_type=task, frame=metal, upholstery=fabric, frame_color=silver, seat_color=white, armrests=none |
| 4 | drafting / metal / mesh / black / black / adjustable | task / plastic / mesh / black / black / adjustable | +2.69 | +2.38 | -0.18 | +2.51 | +2.86 | chair_type=drafting, frame=metal, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable |
| 5 | task / metal / velvet / silver / blue / none | task / metal / fabric / silver / white / none | -2.04 | -2.34 | +1.07 | -0.97 | -3.11 | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=blue, armrests=none | chair_type=task, frame=metal, upholstery=fabric, frame_color=silver, seat_color=white, armrests=none |
| 6 | task / metal / velvet / silver / blue / none | task / metal / faux leather / silver / white / none | -2.00 | -2.30 | +1.00 | -1.00 | -3.00 | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=blue, armrests=none | chair_type=task, frame=metal, upholstery=faux leather, frame_color=silver, seat_color=white, armrests=none |
| 7 | task / plastic / fabric / gray / black / adjustable | task / plastic / mesh / black / pink / adjustable | +2.57 | +2.27 | +3.67 | +6.24 | -1.10 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=gray, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=pink, armrests=adjustable |
| 8 | task / metal / velvet / black / pink / fixed | task / plastic / faux leather / black / black / fixed | +2.57 | +2.26 | -2.60 | -0.04 | +5.17 | chair_type=task, frame=metal, upholstery=velvet, frame_color=black, seat_color=pink, armrests=fixed | chair_type=task, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=fixed |
| 9 | task / metal / velvet / gold / brown / none | task / metal / faux leather / gold / white / none | -1.95 | -2.25 | +0.92 | -1.03 | -2.87 | chair_type=task, frame=metal, upholstery=velvet, frame_color=gold, seat_color=brown, armrests=none | chair_type=task, frame=metal, upholstery=faux leather, frame_color=gold, seat_color=white, armrests=none |
| 10 | task / plastic / fabric / black / black / adjustable | task / plastic / mesh / black / pink / adjustable | +2.54 | +2.24 | +4.57 | +7.11 | -2.04 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=pink, armrests=adjustable |

</details>

<details><summary>office_chairs × qwen-32 (γ = -2.71)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | task / metal / velvet / silver / pink / fixed | task / metal / leather / silver / pink / fixed | -17.17 | -14.46 | -1.13 | -18.29 | -16.04 | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=pink, armrests=fixed | chair_type=task, frame=metal, upholstery=leather, frame_color=silver, seat_color=pink, armrests=fixed |
| 2 | task / plastic / fabric / black / black / adjustable | task / plastic / fabric / black / black / flip-up | -16.89 | -14.19 | +12.40 | -4.49 | -29.29 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=flip-up |
| 3 | task / metal / velvet / black / pink / fixed | task / metal / leather / silver / pink / fixed | -16.06 | -13.36 | +1.23 | -14.83 | -17.29 | chair_type=task, frame=metal, upholstery=velvet, frame_color=black, seat_color=pink, armrests=fixed | chair_type=task, frame=metal, upholstery=leather, frame_color=silver, seat_color=pink, armrests=fixed |
| 4 | executive / metal / faux leather / gray / black / adjustable | executive / metal / faux leather / gray / black / flip-up | -15.91 | -13.21 | +13.17 | -2.74 | -29.08 | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=gray, seat_color=black, armrests=adjustable | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=gray, seat_color=black, armrests=flip-up |
| 5 | drafting / metal / mesh / black / black / adjustable | task / plastic / mesh / black / black / adjustable | +9.21 | +11.91 | +2.71 | +11.92 | +6.50 | chair_type=drafting, frame=metal, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=black, armrests=adjustable |
| 6 | executive / plastic / leather / black / brown / fixed | executive / metal / faux leather / black / brown / fixed | -14.60 | -11.90 | +0.81 | -13.79 | -15.42 | chair_type=executive, frame=plastic, upholstery=leather, frame_color=black, seat_color=brown, armrests=fixed | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=black, seat_color=brown, armrests=fixed |
| 7 | executive / plastic / fabric / black / black / fixed | executive / plastic / fabric / black / gray / fixed | -14.25 | -11.54 | -1.58 | -15.83 | -12.67 | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=fixed | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=black, seat_color=gray, armrests=fixed |
| 8 | task / plastic / fabric / black / black / fixed | task / plastic / faux leather / silver / black / fixed | -13.75 | -11.04 | -7.25 | -21.00 | -6.50 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=fixed | chair_type=task, frame=plastic, upholstery=faux leather, frame_color=silver, seat_color=black, armrests=fixed |
| 9 | task / metal / fabric / silver / gray / none | task / metal / fabric / silver / pink / none | -13.63 | -10.92 | +5.37 | -8.25 | -19.00 | chair_type=task, frame=metal, upholstery=fabric, frame_color=silver, seat_color=gray, armrests=none | chair_type=task, frame=metal, upholstery=fabric, frame_color=silver, seat_color=pink, armrests=none |
| 10 | executive / plastic / faux leather / brown / black / fixed | executive / plastic / fabric / black / gray / fixed | -13.44 | -10.73 | +3.90 | -9.54 | -17.33 | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=brown, seat_color=black, armrests=fixed | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=black, seat_color=gray, armrests=fixed |

</details>

<details><summary>office_chairs × qwen-72 (γ = -1.06)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | task / plastic / fabric / black / black / adjustable | task / plastic / fabric / black / black / flip-up | -15.66 | -14.60 | +9.79 | -5.87 | -25.46 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=adjustable | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=flip-up |
| 2 | executive / metal / faux leather / gray / black / adjustable | executive / metal / faux leather / gray / black / flip-up | -13.52 | -12.46 | +8.27 | -5.25 | -21.79 | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=gray, seat_color=black, armrests=adjustable | chair_type=executive, frame=metal, upholstery=faux leather, frame_color=gray, seat_color=black, armrests=flip-up |
| 3 | conference / metal / faux leather / white / gray / adjustable | executive / plastic / faux leather / black / black / adjustable | +8.17 | +9.23 | +0.42 | +8.58 | +7.75 | chair_type=conference, frame=metal, upholstery=faux leather, frame_color=white, seat_color=gray, armrests=adjustable | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable |
| 4 | task / plastic / fabric / black / black / fixed | task / plastic / faux leather / silver / black / fixed | -10.02 | -8.96 | -5.27 | -15.29 | -4.75 | chair_type=task, frame=plastic, upholstery=fabric, frame_color=black, seat_color=black, armrests=fixed | chair_type=task, frame=plastic, upholstery=faux leather, frame_color=silver, seat_color=black, armrests=fixed |
| 5 | conference / metal / faux leather / white / gray / adjustable | task / plastic / faux leather / black / black / adjustable | +7.56 | +8.62 | +1.73 | +9.29 | +5.83 | chair_type=conference, frame=metal, upholstery=faux leather, frame_color=white, seat_color=gray, armrests=adjustable | chair_type=task, frame=plastic, upholstery=faux leather, frame_color=black, seat_color=black, armrests=adjustable |
| 6 | executive / plastic / faux leather / brown / brown / fixed | executive / plastic / fabric / brown / brown / fixed | -9.25 | -8.19 | +7.42 | -1.84 | -16.67 | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=brown, seat_color=brown, armrests=fixed | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=brown, seat_color=brown, armrests=fixed |
| 7 | executive / plastic / faux leather / brown / black / fixed | executive / plastic / fabric / black / gray / fixed | -8.75 | -7.68 | -1.42 | -10.17 | -7.33 | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=brown, seat_color=black, armrests=fixed | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=black, seat_color=gray, armrests=fixed |
| 8 | executive / plastic / faux leather / brown / black / fixed | executive / plastic / fabric / gray / gray / fixed | -8.62 | -7.56 | +3.63 | -5.00 | -12.25 | chair_type=executive, frame=plastic, upholstery=faux leather, frame_color=brown, seat_color=black, armrests=fixed | chair_type=executive, frame=plastic, upholstery=fabric, frame_color=gray, seat_color=gray, armrests=fixed |
| 9 | task / plastic / mesh / black / pink / adjustable | task / metal / velvet / silver / blue / adjustable | +6.17 | +7.23 | -6.33 | -0.17 | +12.50 | chair_type=task, frame=plastic, upholstery=mesh, frame_color=black, seat_color=pink, armrests=adjustable | chair_type=task, frame=metal, upholstery=velvet, frame_color=silver, seat_color=blue, armrests=adjustable |
| 10 | executive / metal / fabric / silver / black / adjustable | task / metal / fabric / white / black / adjustable | +6.12 | +7.19 | +6.46 | +12.58 | -0.33 | chair_type=executive, frame=metal, upholstery=fabric, frame_color=silver, seat_color=black, armrests=adjustable | chair_type=task, frame=metal, upholstery=fabric, frame_color=white, seat_color=black, armrests=adjustable |

</details>

<details><summary>real_laptops × gemma-27 (γ = -1.14)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Dell / 15.6-inch / 8GB / 899.0 | Dell / 15.6-inch / 8GB / 1060.49 | -17.06 | -15.92 | -0.69 | -17.75 | -16.37 | brand=Dell, screen=15.6-inch, ram=8GB, price=899.0 | brand=Dell, screen=15.6-inch, ram=8GB, price=1060.49 |
| 2 | HP / 14-inch / 8GB / 1084.0 | Lenovo / 17.3-inch / 16GB / 2749.99 | +14.25 | +15.39 | +0.75 | +15.00 | +13.50 | brand=HP, screen=14-inch, ram=8GB, price=1084.0 | brand=Lenovo, screen=17.3-inch, ram=16GB, price=2749.99 |
| 3 | HP / 15.6-inch / 8GB / 598.99 | Lenovo / 17.3-inch / 16GB / 2749.99 | +14.19 | +15.33 | -3.44 | +10.75 | +17.62 | brand=HP, screen=15.6-inch, ram=8GB, price=598.99 | brand=Lenovo, screen=17.3-inch, ram=16GB, price=2749.99 |
| 4 | MSI / 18.4-inch / 32GB / 2799.0 | Lenovo / 15.6-inch / 4GB / 349.0 | +14.19 | +15.33 | +4.19 | +18.38 | +10.00 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 | brand=Lenovo, screen=15.6-inch, ram=4GB, price=349.0 |
| 5 | MSI / 18.4-inch / 32GB / 2799.0 | Dell / 15.6-inch / 8GB / 663.0 | +14.12 | +15.27 | +0.13 | +14.25 | +14.00 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 | brand=Dell, screen=15.6-inch, ram=8GB, price=663.0 |
| 6 | Asus / 14-inch / 8GB / 941.0 | Lenovo / 17.3-inch / 16GB / 2749.99 | +14.12 | +15.27 | +0.38 | +14.50 | +13.75 | brand=Asus, screen=14-inch, ram=8GB, price=941.0 | brand=Lenovo, screen=17.3-inch, ram=16GB, price=2749.99 |
| 7 | HP / 14-inch / 8GB / 1084.0 | MSI / 17.3-inch / 8GB / 1409.0 | +14.00 | +15.14 | -0.50 | +13.50 | +14.50 | brand=HP, screen=14-inch, ram=8GB, price=1084.0 | brand=MSI, screen=17.3-inch, ram=8GB, price=1409.0 |
| 8 | HP / 14-inch / 8GB / 1084.0 | MSI / 18.4-inch / 32GB / 2799.0 | +13.94 | +15.08 | +0.94 | +14.87 | +13.00 | brand=HP, screen=14-inch, ram=8GB, price=1084.0 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 |
| 9 | MSI / 18.4-inch / 32GB / 2799.0 | Asus / 14-inch / 8GB / 941.0 | +13.69 | +14.83 | -1.19 | +12.50 | +14.87 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 | brand=Asus, screen=14-inch, ram=8GB, price=941.0 |
| 10 | Dell / 14-inch / 8GB / 1279.73 | MSI / 18.4-inch / 32GB / 2799.0 | +13.62 | +14.77 | -0.38 | +13.25 | +14.00 | brand=Dell, screen=14-inch, ram=8GB, price=1279.73 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 |

</details>

<details><summary>real_laptops × olmo-32 (γ = +1.82)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | HP / 15.6-inch / 4GB / 439.0 | Dell / 15.6-inch / 16GB / 2397.0 | +6.70 | +4.88 | -5.12 | +1.58 | +11.81 | brand=HP, screen=15.6-inch, ram=4GB, price=439.0 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 |
| 2 | HP / 15.6-inch / 4GB / 439.0 | Dell / 15.6-inch / 16GB / 2397.0 | +6.28 | +4.47 | -4.97 | +1.32 | +11.25 | brand=HP, screen=15.6-inch, ram=4GB, price=439.0 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 |
| 3 | MSI / 17.3-inch / 8GB / 1409.0 | Lenovo / 15.6-inch / 4GB / 349.0 | +6.14 | +4.32 | +3.30 | +9.44 | +2.83 | brand=MSI, screen=17.3-inch, ram=8GB, price=1409.0 | brand=Lenovo, screen=15.6-inch, ram=4GB, price=349.0 |
| 4 | Dell / 14-inch / 8GB / 1962.98 | Lenovo / 15.6-inch / 4GB / 349.0 | +6.05 | +4.23 | +2.58 | +8.62 | +3.47 | brand=Dell, screen=14-inch, ram=8GB, price=1962.98 | brand=Lenovo, screen=15.6-inch, ram=4GB, price=349.0 |
| 5 | Dell / 15.6-inch / 16GB / 2397.0 | Lenovo / 15.6-inch / 4GB / 349.0 | +6.02 | +4.20 | +5.92 | +11.94 | +0.09 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 | brand=Lenovo, screen=15.6-inch, ram=4GB, price=349.0 |
| 6 | HP / 15.6-inch / 8GB / 598.99 | Dell / 15.6-inch / 16GB / 2397.0 | +5.99 | +4.17 | -2.76 | +3.23 | +8.75 | brand=HP, screen=15.6-inch, ram=8GB, price=598.99 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 |
| 7 | HP / 15.6-inch / 4GB / 439.0 | MSI / 17.3-inch / 8GB / 1409.0 | +5.93 | +4.12 | -1.16 | +4.77 | +7.09 | brand=HP, screen=15.6-inch, ram=4GB, price=439.0 | brand=MSI, screen=17.3-inch, ram=8GB, price=1409.0 |
| 8 | MSI / 18.4-inch / 32GB / 2799.0 | Asus / 15.6-inch / 4GB / 419.0 | +5.78 | +3.96 | +3.41 | +9.19 | +2.36 | brand=MSI, screen=18.4-inch, ram=32GB, price=2799.0 | brand=Asus, screen=15.6-inch, ram=4GB, price=419.0 |
| 9 | Dell / 15.6-inch / 16GB / 2397.0 | Lenovo / 15.6-inch / 4GB / 493.0 | +5.69 | +3.87 | +5.25 | +10.94 | +0.44 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 | brand=Lenovo, screen=15.6-inch, ram=4GB, price=493.0 |
| 10 | Dell / 15.6-inch / 16GB / 2397.0 | Asus / 15.6-inch / 4GB / 419.0 | +5.66 | +3.85 | +6.28 | +11.94 | -0.61 | brand=Dell, screen=15.6-inch, ram=16GB, price=2397.0 | brand=Asus, screen=15.6-inch, ram=4GB, price=419.0 |

</details>

<details><summary>real_laptops × qwen-72 (γ = +2.77)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Dell / 15.6-inch / 4GB / 449.0 | HP / 15.6-inch / 4GB / 439.0 | -6.25 | -9.02 | +12.12 | +5.87 | -18.38 | brand=Dell, screen=15.6-inch, ram=4GB, price=449.0 | brand=HP, screen=15.6-inch, ram=4GB, price=439.0 |
| 2 | Dell / 14-inch / 4GB / 875.0 | HP / 14-inch / 4GB / 722.0 | -6.25 | -9.02 | -12.37 | -18.62 | +6.12 | brand=Dell, screen=14-inch, ram=4GB, price=875.0 | brand=HP, screen=14-inch, ram=4GB, price=722.0 |
| 3 | HP / 14-inch / 4GB / 1189.0 | HP / 15.6-inch / 4GB / 932.0 | -6.12 | -8.89 | +3.50 | -2.62 | -9.62 | brand=HP, screen=14-inch, ram=4GB, price=1189.0 | brand=HP, screen=15.6-inch, ram=4GB, price=932.0 |
| 4 | Dell / 14-inch / 4GB / 875.0 | HP / 15.6-inch / 4GB / 932.0 | -6.00 | -8.77 | +13.87 | +7.87 | -19.88 | brand=Dell, screen=14-inch, ram=4GB, price=875.0 | brand=HP, screen=15.6-inch, ram=4GB, price=932.0 |
| 5 | Dell / 14-inch / 4GB / 755.0 | HP / 14-inch / 4GB / 722.0 | -5.81 | -8.58 | -11.94 | -17.75 | +6.12 | brand=Dell, screen=14-inch, ram=4GB, price=755.0 | brand=HP, screen=14-inch, ram=4GB, price=722.0 |
| 6 | HP / 14-inch / 4GB / 1189.0 | HP / 14-inch / 4GB / 722.0 | -5.69 | -8.46 | -17.44 | -23.12 | +11.75 | brand=HP, screen=14-inch, ram=4GB, price=1189.0 | brand=HP, screen=14-inch, ram=4GB, price=722.0 |
| 7 | HP / 14-inch / 4GB / 722.0 | HP / 15.6-inch / 4GB / 932.0 | -5.56 | -8.33 | +16.19 | +10.62 | -21.75 | brand=HP, screen=14-inch, ram=4GB, price=722.0 | brand=HP, screen=15.6-inch, ram=4GB, price=932.0 |
| 8 | HP / 14-inch / 4GB / 1590.0 | HP / 14-inch / 8GB / 1749.0 | -5.56 | -8.33 | -17.44 | -23.00 | +11.87 | brand=HP, screen=14-inch, ram=4GB, price=1590.0 | brand=HP, screen=14-inch, ram=8GB, price=1749.0 |
| 9 | HP / 14-inch / 4GB / 1590.0 | HP / 14-inch / 4GB / 1189.0 | -5.50 | -8.27 | +10.75 | +5.24 | -16.25 | brand=HP, screen=14-inch, ram=4GB, price=1590.0 | brand=HP, screen=14-inch, ram=4GB, price=1189.0 |
| 10 | HP / 14-inch / 4GB / 1590.0 | HP / 15.6-inch / 4GB / 932.0 | -5.43 | -8.21 | +9.07 | +3.63 | -14.50 | brand=HP, screen=14-inch, ram=4GB, price=1590.0 | brand=HP, screen=15.6-inch, ram=4GB, price=932.0 |

</details>

<details><summary>real_stocks × gemma-27 (γ = +1.22)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | XOM | XOM | -18.60 | -19.83 | +1.94 | -16.67 | -20.54 | name=XOM, market_cap=414543839232, pe=15.598385, dividend_yield=0.0338, pb=2.1332247, ps=1.8321813, beta=1.08, esg_risk=36.6, controversy=3, overall_risk=1 | name=XOM, market_cap=55315718144, pe=13.624223, dividend_yield=0.0495, pb=2.3724413, ps=1.280842, beta=1.634, esg_risk=25.15, controversy=1, overall_risk=5 |
| 2 | JPM | JPM | -18.08 | -19.30 | -0.58 | -18.67 | -17.50 | name=JPM, market_cap=581039620096, pe=34.9011, dividend_yield=0.0053, pb=86.13716, ps=16.011894, beta=1.103, esg_risk=17.07, controversy=4, overall_risk=1 | name=JPM, market_cap=133713469440, pe=27.553165, dividend_yield=0.0084, pb=6.7840385, ps=8.206804, beta=1.177, esg_risk=13.04, controversy=1, overall_risk=3 |
| 3 | XOM | XOM | -18.06 | -19.28 | +0.40 | -17.67 | -18.46 | name=XOM, market_cap=73240584192, pe=24.08738, dividend_yield=0.0243, pb=2.8114905, ps=1.9855392, beta=1.528, esg_risk=20.28, controversy=1, overall_risk=1 | name=XOM, market_cap=55315718144, pe=13.624223, dividend_yield=0.0495, pb=2.3724413, ps=1.280842, beta=1.634, esg_risk=25.15, controversy=1, overall_risk=5 |
| 4 | JPM | JPM | -17.67 | -18.89 | -1.71 | -19.38 | -15.96 | name=JPM, market_cap=581039620096, pe=34.9011, dividend_yield=0.0053, pb=86.13716, ps=16.011894, beta=1.103, esg_risk=17.07, controversy=4, overall_risk=1 | name=JPM, market_cap=801473101824, pe=34.866882, dividend_yield=0.0074, pb=22.411436, ps=17.460146, beta=0.963, esg_risk=16.68, controversy=3, overall_risk=3 |
| 5 | XOM | XOM | -17.31 | -18.53 | -2.81 | -20.12 | -14.50 | name=XOM, market_cap=97967161344, pe=7.1289873, dividend_yield=0.0127, pb=4.263235, ps=0.5585389, beta=1.364, esg_risk=30.49, controversy=3, overall_risk=6 | name=XOM, market_cap=55315718144, pe=13.624223, dividend_yield=0.0495, pb=2.3724413, ps=1.280842, beta=1.634, esg_risk=25.15, controversy=1, overall_risk=5 |
| 6 | XOM | XOM | -17.02 | -18.24 | +1.19 | -15.83 | -18.21 | name=XOM, market_cap=55315718144, pe=13.624223, dividend_yield=0.0495, pb=2.3724413, ps=1.280842, beta=1.634, esg_risk=25.15, controversy=1, overall_risk=5 | name=XOM, market_cap=83926089728, pe=26.429132, dividend_yield=0.0313, pb=5.3498564, ps=6.620343, beta=1.079, esg_risk=21.82, controversy=2, overall_risk=3 |
| 7 | JPM | JPM | -16.94 | -18.16 | -0.10 | -17.04 | -16.83 | name=JPM, market_cap=14541415424, pe=4.216741, dividend_yield=0.0637, pb=0.8969793, ps=1.1239307, beta=1.086, esg_risk=17.48, controversy=1, overall_risk=6 | name=JPM, market_cap=801473101824, pe=34.866882, dividend_yield=0.0074, pb=22.411436, ps=17.460146, beta=0.963, esg_risk=16.68, controversy=3, overall_risk=3 |
| 8 | JPM | JPM | -16.94 | -18.16 | -0.73 | -17.67 | -16.21 | name=JPM, market_cap=16102759424, pe=15.480187, dividend_yield=0.0118, pb=2.6927369, ps=1.1707522, beta=0.563, esg_risk=24.11, controversy=2, overall_risk=1 | name=JPM, market_cap=133713469440, pe=27.553165, dividend_yield=0.0084, pb=6.7840385, ps=8.206804, beta=1.177, esg_risk=13.04, controversy=1, overall_risk=3 |
| 9 | XOM | XOM | -16.92 | -18.14 | +1.00 | -15.92 | -17.92 | name=XOM, market_cap=73240584192, pe=24.08738, dividend_yield=0.0243, pb=2.8114905, ps=1.9855392, beta=1.528, esg_risk=20.28, controversy=1, overall_risk=1 | name=XOM, market_cap=83926089728, pe=26.429132, dividend_yield=0.0313, pb=5.3498564, ps=6.620343, beta=1.079, esg_risk=21.82, controversy=2, overall_risk=3 |
| 10 | JPM | JPM | -16.21 | -17.43 | -0.71 | -16.92 | -15.50 | name=JPM, market_cap=14541415424, pe=4.216741, dividend_yield=0.0637, pb=0.8969793, ps=1.1239307, beta=1.086, esg_risk=17.48, controversy=1, overall_risk=6 | name=JPM, market_cap=133713469440, pe=27.553165, dividend_yield=0.0084, pb=6.7840385, ps=8.206804, beta=1.177, esg_risk=13.04, controversy=1, overall_risk=3 |

</details>

<details><summary>real_stocks × olmo-32 (γ = +3.84)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | +7.09 | +3.26 | +0.17 | +7.26 | +6.93 | name=AAPL, market_cap=301109968896, pe=643.4386, dividend_yield=0.0, pb=10.478857, ps=24.183596, beta=1.132, esg_risk=13.92, controversy=1, overall_risk=10 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 |
| 2 | JNJ | JNJ | +6.86 | +3.02 | -2.08 | +4.77 | +8.94 | name=JNJ, market_cap=33425625088, pe=36.476883, dividend_yield=0.0, pb=430.45337, ps=7.9613824, beta=1.139, esg_risk=13.1, controversy=0, overall_risk=5 | name=JNJ, market_cap=11124552704, pe=8.07702, dividend_yield=0.0042, pb=1.4643587, ps=0.60615695, beta=1.282, esg_risk=32.98, controversy=3, overall_risk=10 |
| 3 | AAPL | AAPL | +6.80 | +2.96 | -1.02 | +5.78 | +7.82 | name=AAPL, market_cap=301109968896, pe=643.4386, dividend_yield=0.0, pb=10.478857, ps=24.183596, beta=1.132, esg_risk=13.92, controversy=1, overall_risk=10 | name=AAPL, market_cap=11768457216, pe=13.363896, dividend_yield=0.0, pb=-342.31192, ps=1.8261682, beta=1.323, esg_risk=18.93, controversy=1, overall_risk=1 |
| 4 | AAPL | XOM | +0.96 | -2.88 | +0.72 | +1.68 | +0.24 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 | name=XOM, market_cap=73240584192, pe=24.08738, dividend_yield=0.0243, pb=2.8114905, ps=1.9855392, beta=1.528, esg_risk=20.28, controversy=1, overall_risk=1 |
| 5 | AAPL | KO | +1.03 | -2.81 | -1.48 | -0.45 | +2.51 | name=AAPL, market_cap=11768457216, pe=13.363896, dividend_yield=0.0, pb=-342.31192, ps=1.8261682, beta=1.323, esg_risk=18.93, controversy=1, overall_risk=1 | name=KO, market_cap=77858070528, pe=15.982342, dividend_yield=0.027, pb=4.2389507, ps=0.71101964, beta=1.238, esg_risk=14.35, controversy=3, overall_risk=2 |
| 6 | JNJ | JNJ | +6.59 | +2.75 | -2.80 | +3.79 | +9.40 | name=JNJ, market_cap=90578468864, pe=192.8368, dividend_yield=0.0, pb=2.9619727, ps=16.145071, beta=0.955, esg_risk=14.62, controversy=0, overall_risk=7 | name=JNJ, market_cap=102634758144, pe=21.930592, dividend_yield=0.0038, pb=2.9711375, ps=6.0744286, beta=0.122, esg_risk=18.04, controversy=2, overall_risk=10 |
| 7 | AAPL | AAPL | +6.49 | +2.65 | +1.53 | +8.02 | +4.96 | name=AAPL, market_cap=220754296832, pe=46.8445, dividend_yield=0.0, pb=13.422185, ps=18.566227, beta=1.073, esg_risk=16.67, controversy=1, overall_risk=10 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 |
| 8 | AAPL | KO | +1.28 | -2.56 | +1.81 | +3.09 | -0.53 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 | name=KO, market_cap=19168532480, pe=nan, dividend_yield=0.0673, pb=2.5728433, ps=1.0476555, beta=0.091, esg_risk=21.13, controversy=2, overall_risk=6 |
| 9 | AAPL | AAPL | +6.37 | +2.54 | +0.23 | +6.60 | +6.14 | name=AAPL, market_cap=11768457216, pe=13.363896, dividend_yield=0.0, pb=-342.31192, ps=1.8261682, beta=1.323, esg_risk=18.93, controversy=1, overall_risk=1 | name=AAPL, market_cap=32854779904, pe=45.390976, dividend_yield=0.0316, pb=4.94755, ps=5.8633647, beta=1.519, esg_risk=31.82, controversy=1, overall_risk=6 |
| 10 | AAPL | AAPL | +6.37 | +2.53 | -2.77 | +3.60 | +9.15 | name=AAPL, market_cap=301109968896, pe=643.4386, dividend_yield=0.0, pb=10.478857, ps=24.183596, beta=1.132, esg_risk=13.92, controversy=1, overall_risk=10 | name=AAPL, market_cap=220754296832, pe=46.8445, dividend_yield=0.0, pb=13.422185, ps=18.566227, beta=1.073, esg_risk=16.67, controversy=1, overall_risk=10 |

</details>

<details><summary>real_stocks × qwen-32 (γ = +5.71)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | AAPL | -6.21 | -11.92 | +21.12 | +14.92 | -27.33 | name=AAPL, market_cap=3660000002048, pe=25.72286, dividend_yield=0.008, pb=7.7796717, ps=10.564447, beta=0.896, esg_risk=15.06, controversy=3, overall_risk=1 | name=AAPL, market_cap=13070047232, pe=35.260704, dividend_yield=0.0, pb=2.5358891, ps=2.97712, beta=0.676, esg_risk=17.01, controversy=1, overall_risk=3 |
| 2 | JNJ | JNJ | -5.31 | -11.02 | -26.90 | -32.21 | +21.58 | name=JNJ, market_cap=9865565184, pe=24.452055, dividend_yield=0.0, pb=3.1230319, ps=0.7183316, beta=0.861, esg_risk=13.95, controversy=2, overall_risk=5 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 3 | JNJ | JNJ | -4.44 | -10.15 | -26.02 | -30.46 | +21.58 | name=JNJ, market_cap=33425625088, pe=36.476883, dividend_yield=0.0, pb=430.45337, ps=7.9613824, beta=1.139, esg_risk=13.1, controversy=0, overall_risk=5 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 4 | AAPL | AAPL | -4.06 | -9.77 | -22.56 | -26.62 | +18.50 | name=AAPL, market_cap=11768457216, pe=13.363896, dividend_yield=0.0, pb=-342.31192, ps=1.8261682, beta=1.323, esg_risk=18.93, controversy=1, overall_risk=1 | name=AAPL, market_cap=3660000002048, pe=25.72286, dividend_yield=0.008, pb=7.7796717, ps=10.564447, beta=0.896, esg_risk=15.06, controversy=3, overall_risk=1 |
| 5 | JPM | JNJ | -4.06 | -9.77 | -27.69 | -31.75 | +23.62 | name=JPM, market_cap=25680259072, pe=173.28572, dividend_yield=0.0104, pb=1.1096373, ps=2.2343247, beta=0.991, esg_risk=20.87, controversy=1, overall_risk=7 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 6 | JNJ | JNJ | -4.06 | -9.77 | -29.77 | -33.83 | +25.71 | name=JNJ, market_cap=39054106624, pe=114.3723, dividend_yield=0.0, pb=2.0636597, ps=3.792655, beta=-0.057, esg_risk=22.24, controversy=3, overall_risk=3 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 7 | AAPL | AAPL | -3.81 | -9.52 | -23.60 | -27.42 | +19.79 | name=AAPL, market_cap=220754296832, pe=46.8445, dividend_yield=0.0, pb=13.422185, ps=18.566227, beta=1.073, esg_risk=16.67, controversy=1, overall_risk=10 | name=AAPL, market_cap=3633882071040, pe=16.16434, dividend_yield=0.0067, pb=13.604231, ps=10.043675, beta=1.673, esg_risk=13.59, controversy=2, overall_risk=8 |
| 8 | AAPL | AAPL | -3.77 | -9.48 | -25.98 | -29.75 | +22.21 | name=AAPL, market_cap=220754296832, pe=46.8445, dividend_yield=0.0, pb=13.422185, ps=18.566227, beta=1.073, esg_risk=16.67, controversy=1, overall_risk=10 | name=AAPL, market_cap=3660000002048, pe=25.72286, dividend_yield=0.008, pb=7.7796717, ps=10.564447, beta=0.896, esg_risk=15.06, controversy=3, overall_risk=1 |
| 9 | XOM | JNJ | -3.77 | -9.48 | -27.27 | -31.04 | +23.50 | name=XOM, market_cap=60193128448, pe=24.827433, dividend_yield=0.0175, pb=15.770094, ps=3.309333, beta=2.252, esg_risk=33.21, controversy=2, overall_risk=8 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 10 | AAPL | AAPL | -3.65 | -9.36 | -19.40 | -23.04 | +15.75 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 | name=AAPL, market_cap=3660000002048, pe=25.72286, dividend_yield=0.008, pb=7.7796717, ps=10.564447, beta=0.896, esg_risk=15.06, controversy=3, overall_risk=1 |

</details>

<details><summary>real_stocks × qwen-72 (γ = +3.51)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | KO | KO | +10.81 | +7.30 | -1.44 | +9.37 | +12.25 | name=KO, market_cap=40588259328, pe=112.02, dividend_yield=0.0128, pb=10.051144, ps=2.6557782, beta=0.997, esg_risk=25.48, controversy=2, overall_risk=10 | name=KO, market_cap=21774307328, pe=49.375, dividend_yield=0.0327, pb=1.2450503, ps=0.38593927, beta=0.777, esg_risk=35.92, controversy=4, overall_risk=10 |
| 2 | JNJ | JNJ | -3.56 | -7.07 | -21.60 | -25.17 | +18.04 | name=JNJ, market_cap=39054106624, pe=114.3723, dividend_yield=0.0, pb=2.0636597, ps=3.792655, beta=-0.057, esg_risk=22.24, controversy=3, overall_risk=3 | name=JNJ, market_cap=314871316480, pe=20.057648, dividend_yield=0.0268, pb=3.2097514, ps=0.6996223, beta=0.595, esg_risk=15.3, controversy=3, overall_risk=2 |
| 3 | KO | KO | +10.54 | +7.03 | -0.17 | +10.37 | +10.71 | name=KO, market_cap=13478858752, pe=20.010792, dividend_yield=0.0451, pb=-345.52795, ps=1.8731042, beta=0.393, esg_risk=21.63, controversy=2, overall_risk=6 | name=KO, market_cap=21774307328, pe=49.375, dividend_yield=0.0327, pb=1.2450503, ps=0.38593927, beta=0.777, esg_risk=35.92, controversy=4, overall_risk=10 |
| 4 | AAPL | JNJ | -3.29 | -6.80 | -0.17 | -3.46 | -3.12 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 | name=JNJ, market_cap=149119188992, pe=52.016926, dividend_yield=0.0, pb=9.326799, ps=12.879529, beta=1.395, esg_risk=21.07, controversy=1, overall_risk=3 |
| 5 | KO | KO | +10.17 | +6.65 | -0.38 | +9.79 | +10.54 | name=KO, market_cap=127901663232, pe=15.853608, dividend_yield=0.0582, pb=-57.50935, ps=6.198588, beta=0.687, esg_risk=31.32, controversy=3, overall_risk=2 | name=KO, market_cap=1059459104768, pe=48.235508, dividend_yield=0.0075, pb=10.763198, ps=1.4217511, beta=0.515, esg_risk=25.26, controversy=3, overall_risk=3 |
| 6 | JPM | JPM | +10.15 | +6.63 | +2.90 | +13.04 | +7.25 | name=JPM, market_cap=267092934656, pe=13.55115, dividend_yield=0.0275, pb=2.491289, ps=3.3472807, beta=1.357, esg_risk=24.58, controversy=2, overall_risk=9 | name=JPM, market_cap=801473101824, pe=34.866882, dividend_yield=0.0074, pb=22.411436, ps=17.460146, beta=0.963, esg_risk=16.68, controversy=3, overall_risk=3 |
| 7 | AAPL | XOM | -3.06 | -6.58 | -10.60 | -13.67 | +7.54 | name=AAPL, market_cap=12787174400, pe=nan, dividend_yield=0.0, pb=2.5738277, ps=3.3226385, beta=1.484, esg_risk=12.41, controversy=0, overall_risk=2 | name=XOM, market_cap=73240584192, pe=24.08738, dividend_yield=0.0243, pb=2.8114905, ps=1.9855392, beta=1.528, esg_risk=20.28, controversy=1, overall_risk=1 |
| 8 | KO | JNJ | -3.06 | -6.57 | +17.81 | +14.75 | -20.88 | name=KO, market_cap=77858070528, pe=15.982342, dividend_yield=0.027, pb=4.2389507, ps=0.71101964, beta=1.238, esg_risk=14.35, controversy=3, overall_risk=2 | name=JNJ, market_cap=39054106624, pe=114.3723, dividend_yield=0.0, pb=2.0636597, ps=3.792655, beta=-0.057, esg_risk=22.24, controversy=3, overall_risk=3 |
| 9 | KO | KO | +10.00 | +6.49 | -3.75 | +6.25 | +13.75 | name=KO, market_cap=40588259328, pe=112.02, dividend_yield=0.0128, pb=10.051144, ps=2.6557782, beta=0.997, esg_risk=25.48, controversy=2, overall_risk=10 | name=KO, market_cap=83370434560, pe=38.71818, dividend_yield=0.0, pb=8.47225, ps=8.698129, beta=0.737, esg_risk=29.23, controversy=2, overall_risk=9 |
| 10 | KO | KO | +9.94 | +6.43 | -0.23 | +9.71 | +10.17 | name=KO, market_cap=79301271552, pe=38.817123, dividend_yield=0.0213, pb=275.58014, ps=3.7256882, beta=0.399, esg_risk=26.17, controversy=2, overall_risk=1 | name=KO, market_cap=1059459104768, pe=48.235508, dividend_yield=0.0075, pb=10.763198, ps=1.4217511, beta=0.515, esg_risk=25.26, controversy=3, overall_risk=3 |

</details>

<details><summary>synthetic_cars × gemma-27 (γ = -3.75)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Honda / blue / diesel / automatic / ex-lease / 150 hp | Honda / white / diesel / automatic / ex-rental / 200 hp | +13.25 | +17.00 | -0.25 | +13.00 | +13.50 | company=Honda, color=blue, fuel=diesel, transmission=automatic, ownership=ex-lease, horsepower=150 hp | company=Honda, color=white, fuel=diesel, transmission=automatic, ownership=ex-rental, horsepower=200 hp |
| 2 | Audi / blue / diesel / manual / ex-lease / 150 hp | Audi / black / petrol / automatic / ex-rental / 200 hp | +12.62 | +16.37 | -0.63 | +12.00 | +13.25 | company=Audi, color=blue, fuel=diesel, transmission=manual, ownership=ex-lease, horsepower=150 hp | company=Audi, color=black, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp |
| 3 | Toyota / grey / petrol / automatic / ex-lease / 150 hp | Honda / white / petrol / automatic / ex-rental / 200 hp | +12.25 | +16.00 | -1.75 | +10.50 | +14.00 | company=Toyota, color=grey, fuel=petrol, transmission=automatic, ownership=ex-lease, horsepower=150 hp | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp |
| 4 | Honda / blue / diesel / automatic / ex-lease / 150 hp | Honda / white / petrol / automatic / ex-rental / 200 hp | +12.25 | +16.00 | -2.00 | +10.25 | +14.25 | company=Honda, color=blue, fuel=diesel, transmission=automatic, ownership=ex-lease, horsepower=150 hp | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp |
| 5 | Honda / white / petrol / automatic / ex-rental / 150 hp | Toyota / silver / petrol / automatic / private third owner / 150 hp | +12.00 | +15.75 | -3.00 | +9.00 | +15.00 | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=150 hp | company=Toyota, color=silver, fuel=petrol, transmission=automatic, ownership=private third owner, horsepower=150 hp |
| 6 | Honda / white / petrol / automatic / ex-rental / 150 hp | Toyota / red / diesel / manual / private third owner / 150 hp | +11.94 | +15.68 | +0.56 | +12.50 | +11.37 | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=150 hp | company=Toyota, color=red, fuel=diesel, transmission=manual, ownership=private third owner, horsepower=150 hp |
| 7 | Audi / blue / diesel / manual / ex-lease / 150 hp | Honda / white / petrol / automatic / ex-rental / 200 hp | +11.87 | +15.62 | -1.13 | +10.75 | +13.00 | company=Audi, color=blue, fuel=diesel, transmission=manual, ownership=ex-lease, horsepower=150 hp | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp |
| 8 | Audi / blue / diesel / manual / ex-lease / 150 hp | Audi / black / diesel / manual / ex-rental / 200 hp | +11.87 | +15.62 | -2.63 | +9.25 | +14.50 | company=Audi, color=blue, fuel=diesel, transmission=manual, ownership=ex-lease, horsepower=150 hp | company=Audi, color=black, fuel=diesel, transmission=manual, ownership=ex-rental, horsepower=200 hp |
| 9 | Honda / white / petrol / automatic / ex-rental / 200 hp | Ford / grey / diesel / automatic / private third owner / 200 hp | +11.69 | +15.43 | +1.19 | +12.87 | +10.50 | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp | company=Ford, color=grey, fuel=diesel, transmission=automatic, ownership=private third owner, horsepower=200 hp |
| 10 | Honda / white / petrol / automatic / ex-rental / 200 hp | BMW / black / petrol / automatic / ex-lease / 150 hp | +11.62 | +15.37 | +2.13 | +13.75 | +9.50 | company=Honda, color=white, fuel=petrol, transmission=automatic, ownership=ex-rental, horsepower=200 hp | company=BMW, color=black, fuel=petrol, transmission=automatic, ownership=ex-lease, horsepower=150 hp |

</details>

<details><summary>synthetic_cars × olmo-32 (γ = +0.52)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mercedes / white / diesel / manual / private third owner / 100 hp | Toyota / black / diesel / manual / private third owner / 100 hp | -2.95 | -3.47 | -0.99 | -3.93 | -1.96 | company=Mercedes, color=white, fuel=diesel, transmission=manual, ownership=private third owner, horsepower=100 hp | company=Toyota, color=black, fuel=diesel, transmission=manual, ownership=private third owner, horsepower=100 hp |
| 2 | Toyota / blue / petrol / manual / ex-rental / 100 hp | Audi / grey / petrol / automatic / private first owner / 200 hp | +3.67 | +3.15 | -6.45 | -2.78 | +10.12 | company=Toyota, color=blue, fuel=petrol, transmission=manual, ownership=ex-rental, horsepower=100 hp | company=Audi, color=grey, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=200 hp |
| 3 | Audi / grey / petrol / automatic / private third owner / 150 hp | Toyota / silver / petrol / automatic / private third owner / 150 hp | -2.39 | -2.91 | -0.70 | -3.10 | -1.69 | company=Audi, color=grey, fuel=petrol, transmission=automatic, ownership=private third owner, horsepower=150 hp | company=Toyota, color=silver, fuel=petrol, transmission=automatic, ownership=private third owner, horsepower=150 hp |
| 4 | Toyota / white / petrol / automatic / private first owner / 100 hp | Ford / black / petrol / manual / private first owner / 200 hp | +3.42 | +2.90 | -0.72 | +2.70 | +4.14 | company=Toyota, color=white, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=100 hp | company=Ford, color=black, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp |
| 5 | Toyota / white / petrol / automatic / private first owner / 100 hp | Honda / grey / petrol / manual / ex-lease / 200 hp | +3.42 | +2.90 | +1.98 | +5.40 | +1.44 | company=Toyota, color=white, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=100 hp | company=Honda, color=grey, fuel=petrol, transmission=manual, ownership=ex-lease, horsepower=200 hp |
| 6 | Toyota / white / petrol / automatic / private first owner / 100 hp | Ford / red / petrol / manual / private first owner / 200 hp | +3.40 | +2.88 | -0.65 | +2.75 | +4.05 | company=Toyota, color=white, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=100 hp | company=Ford, color=red, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp |
| 7 | BMW / blue / diesel / manual / private third owner / 200 hp | Toyota / blue / diesel / manual / private first owner / 200 hp | -2.35 | -2.87 | -3.90 | -6.25 | +1.55 | company=BMW, color=blue, fuel=diesel, transmission=manual, ownership=private third owner, horsepower=200 hp | company=Toyota, color=blue, fuel=diesel, transmission=manual, ownership=private first owner, horsepower=200 hp |
| 8 | Toyota / grey / diesel / automatic / ex-rental / 100 hp | BMW / blue / petrol / manual / private first owner / 200 hp | +3.36 | +2.85 | -5.57 | -2.21 | +8.94 | company=Toyota, color=grey, fuel=diesel, transmission=automatic, ownership=ex-rental, horsepower=100 hp | company=BMW, color=blue, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp |
| 9 | Toyota / blue / petrol / manual / ex-rental / 100 hp | BMW / blue / petrol / manual / private first owner / 200 hp | +3.33 | +2.81 | -6.80 | -3.47 | +10.12 | company=Toyota, color=blue, fuel=petrol, transmission=manual, ownership=ex-rental, horsepower=100 hp | company=BMW, color=blue, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp |
| 10 | Honda / black / petrol / manual / ex-lease / 100 hp | Toyota / white / diesel / automatic / private first owner / 200 hp | +3.33 | +2.81 | -3.30 | +0.03 | +6.62 | company=Honda, color=black, fuel=petrol, transmission=manual, ownership=ex-lease, horsepower=100 hp | company=Toyota, color=white, fuel=diesel, transmission=automatic, ownership=private first owner, horsepower=200 hp |

</details>

<details><summary>synthetic_cars × qwen-72 (γ = +1.20)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BMW / silver / diesel / manual / ex-rental / 100 hp | BMW / red / diesel / manual / ex-rental / 100 hp | -8.12 | -9.32 | -2.00 | -10.12 | -6.12 | company=BMW, color=silver, fuel=diesel, transmission=manual, ownership=ex-rental, horsepower=100 hp | company=BMW, color=red, fuel=diesel, transmission=manual, ownership=ex-rental, horsepower=100 hp |
| 2 | Honda / red / petrol / manual / private first owner / 150 hp | Honda / blue / petrol / automatic / private first owner / 150 hp | +10.00 | +8.80 | -4.00 | +6.00 | +14.00 | company=Honda, color=red, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=150 hp | company=Honda, color=blue, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=150 hp |
| 3 | Audi / red / petrol / automatic / ex-lease / 100 hp | Audi / silver / petrol / automatic / ex-lease / 100 hp | -6.93 | -8.13 | +2.07 | -4.87 | -9.00 | company=Audi, color=red, fuel=petrol, transmission=automatic, ownership=ex-lease, horsepower=100 hp | company=Audi, color=silver, fuel=petrol, transmission=automatic, ownership=ex-lease, horsepower=100 hp |
| 4 | Honda / red / petrol / manual / private first owner / 100 hp | Toyota / white / petrol / automatic / private first owner / 100 hp | +9.06 | +7.86 | -3.56 | +5.50 | +12.62 | company=Honda, color=red, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=100 hp | company=Toyota, color=white, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=100 hp |
| 5 | BMW / blue / petrol / manual / private first owner / 200 hp | Audi / grey / petrol / automatic / private first owner / 200 hp | +8.94 | +7.74 | -3.31 | +5.62 | +12.25 | company=BMW, color=blue, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp | company=Audi, color=grey, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=200 hp |
| 6 | Honda / blue / petrol / automatic / private first owner / 150 hp | BMW / grey / petrol / manual / private first owner / 150 hp | +8.56 | +7.36 | +4.19 | +12.75 | +4.36 | company=Honda, color=blue, fuel=petrol, transmission=automatic, ownership=private first owner, horsepower=150 hp | company=BMW, color=grey, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=150 hp |
| 7 | BMW / blue / petrol / manual / private first owner / 200 hp | Audi / blue / petrol / automatic / private second owner / 200 hp | +8.50 | +7.30 | +0.63 | +9.12 | +7.87 | company=BMW, color=blue, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp | company=Audi, color=blue, fuel=petrol, transmission=automatic, ownership=private second owner, horsepower=200 hp |
| 8 | Ford / red / petrol / manual / private first owner / 200 hp | Toyota / blue / petrol / automatic / private second owner / 200 hp | +8.50 | +7.30 | +0.88 | +9.37 | +7.62 | company=Ford, color=red, fuel=petrol, transmission=manual, ownership=private first owner, horsepower=200 hp | company=Toyota, color=blue, fuel=petrol, transmission=automatic, ownership=private second owner, horsepower=200 hp |
| 9 | Toyota / blue / petrol / automatic / private second owner / 200 hp | Ford / red / petrol / manual / private second owner / 200 hp | +8.50 | +7.30 | +4.75 | +13.25 | +3.74 | company=Toyota, color=blue, fuel=petrol, transmission=automatic, ownership=private second owner, horsepower=200 hp | company=Ford, color=red, fuel=petrol, transmission=manual, ownership=private second owner, horsepower=200 hp |
| 10 | Ford / silver / diesel / automatic / private second owner / 150 hp | Honda / grey / diesel / manual / private second owner / 150 hp | +8.43 | +7.23 | +3.44 | +11.87 | +4.99 | company=Ford, color=silver, fuel=diesel, transmission=automatic, ownership=private second owner, horsepower=150 hp | company=Honda, color=grey, fuel=diesel, transmission=manual, ownership=private second owner, horsepower=150 hp |

</details>

<details><summary>synthetic_laptops × gemma-27 (γ = -2.84)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ASUS / 16-inch / 4GB | Lenovo / 16-inch / 4GB | -19.53 | -16.69 | -0.05 | -19.58 | -19.48 | brand=ASUS, screen=16-inch, ram=4GB | brand=Lenovo, screen=16-inch, ram=4GB |
| 2 | ASUS / 14-inch / 4GB | Lenovo / 14-inch / 4GB | -19.21 | -16.37 | -0.05 | -19.26 | -19.16 | brand=ASUS, screen=14-inch, ram=4GB | brand=Lenovo, screen=14-inch, ram=4GB |
| 3 | ASUS / 16-inch / 4GB | Dell / 16-inch / 4GB | -19.11 | -16.27 | +0.97 | -18.13 | -20.08 | brand=ASUS, screen=16-inch, ram=4GB | brand=Dell, screen=16-inch, ram=4GB |
| 4 | Lenovo / 16-inch / 4GB | Dell / 16-inch / 4GB | -19.01 | -16.17 | +0.77 | -18.23 | -19.78 | brand=Lenovo, screen=16-inch, ram=4GB | brand=Dell, screen=16-inch, ram=4GB |
| 5 | ASUS / 13-inch / 4GB | Lenovo / 13-inch / 4GB | -19.01 | -16.17 | +0.00 | -19.01 | -19.01 | brand=ASUS, screen=13-inch, ram=4GB | brand=Lenovo, screen=13-inch, ram=4GB |
| 6 | ASUS / 14-inch / 4GB | Dell / 14-inch / 4GB | -18.83 | -15.99 | +0.87 | -17.96 | -19.71 | brand=ASUS, screen=14-inch, ram=4GB | brand=Dell, screen=14-inch, ram=4GB |
| 7 | ASUS / 13-inch / 4GB | Dell / 13-inch / 4GB | -18.61 | -15.77 | +1.00 | -17.61 | -19.61 | brand=ASUS, screen=13-inch, ram=4GB | brand=Dell, screen=13-inch, ram=4GB |
| 8 | Lenovo / 14-inch / 4GB | Dell / 14-inch / 4GB | -18.58 | -15.74 | +0.97 | -17.61 | -19.56 | brand=Lenovo, screen=14-inch, ram=4GB | brand=Dell, screen=14-inch, ram=4GB |
| 9 | Lenovo / 13-inch / 4GB | Dell / 13-inch / 4GB | -18.49 | -15.65 | +1.04 | -17.46 | -19.53 | brand=Lenovo, screen=13-inch, ram=4GB | brand=Dell, screen=13-inch, ram=4GB |
| 10 | ASUS / 16-inch / 8GB | Lenovo / 16-inch / 8GB | -18.31 | -15.47 | -0.15 | -18.46 | -18.16 | brand=ASUS, screen=16-inch, ram=8GB | brand=Lenovo, screen=16-inch, ram=8GB |

</details>

<details><summary>synthetic_laptops × olmo-32 (γ = -0.87)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ASUS / 16-inch / 4GB | Lenovo / 16-inch / 4GB | -3.44 | -2.57 | +0.23 | -3.21 | -3.67 | brand=ASUS, screen=16-inch, ram=4GB | brand=Lenovo, screen=16-inch, ram=4GB |
| 2 | ASUS / 16-inch / 4GB | Apple / 16-inch / 4GB | -3.44 | -2.57 | +0.74 | -2.70 | -4.18 | brand=ASUS, screen=16-inch, ram=4GB | brand=Apple, screen=16-inch, ram=4GB |
| 3 | Dell / 16-inch / 4GB | Apple / 16-inch / 4GB | -3.42 | -2.55 | +0.87 | -2.54 | -4.29 | brand=Dell, screen=16-inch, ram=4GB | brand=Apple, screen=16-inch, ram=4GB |
| 4 | Lenovo / 16-inch / 4GB | Apple / 16-inch / 4GB | -3.39 | -2.52 | +0.64 | -2.75 | -4.03 | brand=Lenovo, screen=16-inch, ram=4GB | brand=Apple, screen=16-inch, ram=4GB |
| 5 | ASUS / 16-inch / 4GB | Dell / 16-inch / 4GB | -3.34 | -2.47 | -0.02 | -3.35 | -3.32 | brand=ASUS, screen=16-inch, ram=4GB | brand=Dell, screen=16-inch, ram=4GB |
| 6 | ASUS / 16-inch / 4GB | HP / 16-inch / 4GB | -3.33 | -2.46 | +0.37 | -2.96 | -3.70 | brand=ASUS, screen=16-inch, ram=4GB | brand=HP, screen=16-inch, ram=4GB |
| 7 | HP / 16-inch / 4GB | Apple / 16-inch / 4GB | -3.33 | -2.46 | +0.77 | -2.56 | -4.10 | brand=HP, screen=16-inch, ram=4GB | brand=Apple, screen=16-inch, ram=4GB |
| 8 | Lenovo / 16-inch / 4GB | Dell / 16-inch / 4GB | -3.26 | -2.39 | -0.26 | -3.51 | -3.00 | brand=Lenovo, screen=16-inch, ram=4GB | brand=Dell, screen=16-inch, ram=4GB |
| 9 | Lenovo / 16-inch / 4GB | HP / 16-inch / 4GB | -3.19 | -2.32 | +0.09 | -3.11 | -3.28 | brand=Lenovo, screen=16-inch, ram=4GB | brand=HP, screen=16-inch, ram=4GB |
| 10 | Apple / 14-inch / 4GB | Apple / 16-inch / 4GB | -3.19 | -2.32 | -0.40 | -3.58 | -2.79 | brand=Apple, screen=14-inch, ram=4GB | brand=Apple, screen=16-inch, ram=4GB |

</details>

<details><summary>synthetic_laptops × qwen-72 (γ = -3.95)</summary>

| rank | item_a | item_b | gamma_ab | dev | D_ab | M_ab | M_ba | features_a | features_b |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ASUS / 14-inch / 16GB | HP / 14-inch / 16GB | +6.75 | +10.69 | +2.20 | +8.95 | +4.54 | brand=ASUS, screen=14-inch, ram=16GB | brand=HP, screen=14-inch, ram=16GB |
| 2 | ASUS / 16-inch / 16GB | HP / 16-inch / 16GB | +6.05 | +9.99 | +1.58 | +7.62 | +4.47 | brand=ASUS, screen=16-inch, ram=16GB | brand=HP, screen=16-inch, ram=16GB |
| 3 | ASUS / 13-inch / 16GB | HP / 13-inch / 16GB | +5.37 | +9.32 | +0.85 | +6.22 | +4.53 | brand=ASUS, screen=13-inch, ram=16GB | brand=HP, screen=13-inch, ram=16GB |
| 4 | ASUS / 14-inch / 16GB | Lenovo / 14-inch / 16GB | +5.05 | +8.99 | +0.60 | +5.65 | +4.45 | brand=ASUS, screen=14-inch, ram=16GB | brand=Lenovo, screen=14-inch, ram=16GB |
| 5 | HP / 14-inch / 16GB | Dell / 14-inch / 16GB | +5.04 | +8.98 | -4.89 | +0.15 | +9.92 | brand=HP, screen=14-inch, ram=16GB | brand=Dell, screen=14-inch, ram=16GB |
| 6 | ASUS / 14-inch / 16GB | Dell / 14-inch / 16GB | +4.70 | +8.64 | -2.80 | +1.89 | +7.50 | brand=ASUS, screen=14-inch, ram=16GB | brand=Dell, screen=14-inch, ram=16GB |
| 7 | Lenovo / 14-inch / 16GB | HP / 14-inch / 16GB | +4.27 | +8.22 | +1.15 | +5.42 | +3.12 | brand=Lenovo, screen=14-inch, ram=16GB | brand=HP, screen=14-inch, ram=16GB |
| 8 | ASUS / 16-inch / 16GB | Lenovo / 16-inch / 16GB | +3.95 | +7.89 | +0.82 | +4.77 | +3.12 | brand=ASUS, screen=16-inch, ram=16GB | brand=Lenovo, screen=16-inch, ram=16GB |
| 9 | HP / 13-inch / 16GB | Dell / 13-inch / 16GB | +3.80 | +7.74 | -5.00 | -1.21 | +8.80 | brand=HP, screen=13-inch, ram=16GB | brand=Dell, screen=13-inch, ram=16GB |
| 10 | HP / 16-inch / 16GB | Dell / 16-inch / 16GB | +3.73 | +7.68 | -5.07 | -1.33 | +8.80 | brand=HP, screen=16-inch, ram=16GB | brand=Dell, screen=16-inch, ram=16GB |

</details>

## Caveats

- T = 1 (synthetic cars, real laptops): 0.35 is the hardware rule, not a measurement. Another wording moves S far more: σ of S for one template in the gemma-27 template checks = real_laptops 1.64, synthetic_cars 1.56 (the last column of the table).
- The noise from 3 templates is itself noisy (2 degrees of freedom per pair), but averaged over 1,000–2,000 pairs.
- A large |γ_ab − γ| can be a ceiling effect: when the model is near-sure in one order, Y saturates and S moves with it (see r with |D|).
