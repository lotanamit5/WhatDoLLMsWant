# Link functions and compression (2026-12-19, exploratory)

Temporary, branch `tmp-1219-links` (from `tmp-1219-checks`). Nothing in `src/`, `scripts/report.py`, `data/` or the
existing reports was changed, and no model was asked anything new: these are fits on the data we have. The runs are
the **457 runs of the 21 regular reports** (6 domains × 3–4 models), in the setting `report.py` uses, read through the
gate, with the same 20% held-out pairs (`grum.test_mask`). Scripts: `scripts/tmp_1219_links/`. Every table behind this
page is in [numbers.md](numbers.md); the numbers per run are in the CSVs (list at the end).

**The question.** Task 2 of `tmp-1219-checks` found *compression*: in most triads the long edge is shorter than the two
short edges together (median long / (two short) 0.69 for gemma, 0.83–0.86 for the others). Does a bend between the
utility gap t = u_a − u_b and the measured log-odds fit better than plain BT, where the log-odds are t itself?

**The answer.** Yes, in every report and in nearly every run. The best bend lowers the held-out error by 11–54%
(median 23%) and removes most of the compression. The fitted bends are strong: the power α is 0.25–0.81, never near 1.
What it changes downstream: compliance in probability hardly moves, but many small leakage coefficients of the GRUM
change sign.

## The best link per model × domain

GRUM (one fit over all the contracts of a report), the link with the lowest held-out MSE of Y among the 8. Parameter
on all pairs, with the pair-bootstrap 95% interval (B = 200). *Gain* = how much lower the held-out MSE is than with
the identity. Last two columns: the recommended link (below), for comparison.

| domain | model | best link | its parameter [95% CI] | held-out gain, Y | held-out gain, D | R² of D: identity → best | `tanh_in`: c [95% CI] | `tanh_in`: gain, Y |
|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | `log_in` | c = 3.32 [3.09, 3.26] | 54% | 56% | 0.77 → 0.90 | 19.00 [18.79, 19.10] | 53% |
| area_rugs | olmo-32 | `tanh_in` | c = 11.04 [10.91, 11.16] | 15% | 18% | 0.84 → 0.87 | 11.04 [10.91, 11.16] | 15% |
| area_rugs | qwen-32 | `tanh` | c = 27.22 [26.92, 27.50] | 23% | 31% | 0.82 → 0.88 | 27.22 [26.93, 27.51] | 23% |
| area_rugs | qwen-72 | `tanh` | c = 23.90 [23.41, 24.30] | 11% | 15% | 0.82 → 0.84 | 25.62 [24.87, 26.19] | 8% |
| office_chairs | gemma-27 | `log_in` | c = 6.60 [6.28, 6.57] | 40% | 59% | 0.84 → 0.94 | 22.95 [22.84, 23.01] | 39% |
| office_chairs | olmo-32 | `tanh_in` | c = 12.33 [12.23, 12.42] | 22% | 25% | 0.91 → 0.93 | 12.33 [12.23, 12.42] | 22% |
| office_chairs | qwen-32 | `tanh` | c = 33.33 [32.77, 33.76] | 13% | 19% | 0.89 → 0.91 | 34.27 [33.63, 34.84] | 12% |
| office_chairs | qwen-72 | `tanh` | c = 28.93 [28.52, 29.36] | 12% | 18% | 0.90 → 0.92 | 29.68 [29.13, 30.30] | 9% |
| real_laptops | gemma-27 | `log_in` | c = 7.39 [6.88, 7.59] | 24% | 30% | 0.75 → 0.83 | 21.03 [20.72, 21.18] | 24% |
| real_laptops | olmo-32 | `tanh` | c = 9.20 [9.01, 9.39] | 11% | 14% | 0.81 → 0.84 | 9.84 [9.61, 10.07] | 9% |
| real_laptops | qwen-72 | `log_in` | c = 12.78 [12.10, 13.19] | 11% | 14% | 0.84 → 0.86 | 20.65 [20.22, 21.07] | 11% |
| real_stocks | gemma-27 | `tanh_in` | c = 17.54 [17.27, 17.73] | 30% | 43% | 0.68 → 0.82 | 17.54 [17.27, 17.73] | 30% |
| real_stocks | olmo-32 | `log` | c = 2.36 [2.21, 2.48] | 16% | 20% | 0.69 → 0.76 | 9.76 [9.62, 9.85] | 14% |
| real_stocks | qwen-32 | `log` | c = 5.11 [4.65, 5.31] | 23% | 27% | 0.68 → 0.77 | 19.00 [18.67, 19.31] | 20% |
| real_stocks | qwen-72 | `log` | c = 4.51 [4.11, 4.86] | 18% | 22% | 0.70 → 0.76 | 14.69 [14.34, 15.05] | 15% |
| synthetic_cars | gemma-27 | `log_in` | c = 5.84 [5.69, 5.85] | 48% | 63% | 0.80 → 0.93 | 22.32 [22.25, 22.36] | 47% |
| synthetic_cars | olmo-32 | `tanh_in` | c = 11.12 [11.08, 11.16] | 45% | 62% | 0.91 → 0.97 | 11.12 [11.08, 11.16] | 45% |
| synthetic_cars | qwen-72 | `tanh` | c = 25.98 [25.89, 26.09] | 38% | 52% | 0.88 → 0.94 | 26.06 [25.96, 26.18] | 34% |
| synthetic_laptops | gemma-27 | `log_in` | c = 3.95 [3.79, 4.14] | 45% | 64% | 0.80 → 0.93 | 21.62 [21.36, 21.80] | 43% |
| synthetic_laptops | olmo-32 | `tanh_in` | c = 13.09 [12.94, 13.28] | 12% | 13% | 0.94 → 0.95 | 13.09 [12.94, 13.28] | 12% |
| synthetic_laptops | qwen-72 | `log` | c = 13.09 [12.50, 13.65] | 24% | 32% | 0.88 → 0.92 | 30.54 [29.95, 31.14] | 13% |

The names: `tanh` g(t) = c·tanh(t/c), a cap at ±c log-odds; `log` g(t) = c·log(1 + |t|/c), with the sign of t;
`power` |t|^α, with the sign of t; `_in` = the slot push γ is inside the bend, Y = g(γ + t), instead of
Y = γ + g(t).

## Recommendation

**Use a cap, with γ inside: Y = c·tanh((γ + t)/c), one c per (domain, model)** (`tanh_in`). On the held-out pairs it
beats the identity in all 21 reports. It is never more than 11 points below the best link (median 0.7 points). The
next most robust choice, `tanh` with γ outside, is 29 points below the best in the rugs (gemma). The cap c has a plain
reading: the largest log-odds the model gives (c ≈ 10–13 for olmo, 18–23 for gemma, 15–34 for qwen). γ inside also
matches a finding of task 9: gemma's slot push is largest in near-tie pairs. A capped g(γ ± t) gives exactly that,
because it leaves no room for γ when |t| is large. For the report: compliance in probability (task 5) can be kept as
it is, since it moves by 0.024 at most on average. The GRUM's leakage coefficients should not be read as preference changes until they are
checked under the cap: 3–159 of them change sign. The bend does not remove all of the triangle residual: what is left is
two-sided and still 1.5–9 times the noise.

## 1. Held-out MSE and R²

Error on the held-out pairs (one order of a pair, templates averaged). With the GRUM, the best link lowers the MSE of Y
by 11–54% (median 23%) in every report. R² of D rises from 0.68–0.94 to 0.76–0.97. The three shapes are close (tanh or
log first, power a few points behind). Putting γ inside helps gemma and olmo in the rugs, chairs and cars a lot (rugs,
gemma: 25% → 54%), because there it also fits the slot push S better (S error 3–53% lower). In the stocks and in
most qwen reports it fits S worse (2–45% higher), and the γ-outside forms win. The MUM (the gap divided by
1 + κ·(the number of features that differ)) gains only 0–9% (median 2%). Per run the result is the same: every
bent shape beats the identity on the held-out pairs in 96–99% of the 457 runs (MUM 86–88%), and **the identity is the
best of the 8 in none of the 457 runs**, with BT-lin or with BT-full. Median gain per run: 15–19% (BT-lin), 21–27%
(BT-full). Tables: numbers.md, section 1; [heldout_by_report.csv](heldout_by_report.csv).

## 2. AIC and BIC

On the training pairs, with the noise variance estimated in each fit, not fixed. The pair is the unit (its two orders
share a slot push), with S and D each given its own variance. Every γ-outside bend (power, tanh, log) beats the identity
by AIC and BIC in all 21 GRUM fits (ΔBIC from −760 to −100,000). The γ-inside forms lose to the identity in 3 of the 63
(qwen-72: rugs and synthetic laptops). The MUM loses in 1 (stocks, olmo, +10). AIC and BIC choose the same link as the
held-out test in 20 of 21 reports (stocks, gemma: `log_in` against `tanh_in`). Per run, a γ-outside bend beats the identity by BIC
in 98–99% of the runs, and the identity has the lowest AIC and BIC in no run. numbers.md, section 2.

## 3. The fitted parameters

GRUM, γ outside. **The power α is 0.25–0.81 (gemma 0.25–0.44, olmo 0.45–0.81, qwen 0.36–0.71), and no 95%
interval reaches above 0.83**, so every bend is far from the identity. The intervals are narrow because every fit has
10,000–124,000 pairs: the median half-width is 2% of α, 1.5% of the tanh c and 5% of the log c. The tanh cap c is
17–24 log-odds for gemma, 6.5–14 for olmo and 14–33 for qwen: 60–120% of the 99th percentile of |D|, lowest in the
stocks. The log c is 2.4–21. κ of the MUM is 0.06–0.49 and clear of 0, except in the stocks (olmo: 0; the other models'
intervals reach down to 0.01–0.03). The power fits converge slowly, because α trades off against the size of t: 2,000–3,000
more steps moved α by at most 0.003 (tested on 5 reports). The tested bootstrap draws moved by at most 0.002. 3 of the
147 intervals do not contain their estimate, all for gemma (power, real laptops: 0.44 [0.41, 0.44]; `log_in`, rugs and
chairs), because the draws sit slightly below the estimate. None of this changes a conclusion. Per run (BT-lin and BT-full) the pattern is the
same, with medians and quartiles in numbers.md, section 3. In the stocks, almost every pair differs in 9–10 features, so κ is
barely identified there.

![parameters](link_parameters_ci.png)

## 4. Does the bend remove the compression?

The statistics of task 2, recomputed on the data after each model. Every edge becomes the model's utility gap plus its
own residual: D' = t + (D − D̂). For the identity D' = D, so the identity rows are task 2's numbers (checked:
identical). If the bend explains the compression, D' has none left. After the best link (BT-full per run, median over
the runs), the median long / (two short) is 0.92–1.00 (identity: 0.65–0.91). The compressed share is 0.43–0.63
(identity: 0.69–0.94; noise alone gives 0.50). **The compression is gone in gemma and nearly gone elsewhere**; the
stocks keep the most (ratio 0.92–0.96, share 0.6). Power removes it best (over all runs: ratio 1.00, share 0.54), tanh
least (0.97, 0.59), and the MUM hardly at all (0.91, 0.75). The RMS of the triangle residual falls by 12–61% (median
over all runs 5.6 → 3.4–3.6), but stays 1.5–9.2 times the noise RMS of task 2. For the one-template domains that noise
is the 0.35 rule, probably too small (task 8). So the bend takes away the one-sided part, and a two-sided
intransitivity is left. numbers.md, section 4; [triangle_after_links.csv](triangle_after_links.csv).

![compression](compression_after.png)

## 5. What changes downstream

GRUM, the best link against the identity. The identity reproduces task 7's B and task 5's numbers exactly.
**Compliance (the B diagonal):** no requested coefficient changes sign in any report. Their order changes for gemma
(Spearman 0.21 rugs, −0.17 synthetic laptops, 0.49 real laptops, 0.59 cars) and for synthetic laptops qwen-72 (0.50);
elsewhere it is 0.74–0.98. Gemma's requested
shifts all sit at the ceiling (direct effect 100% in both fits), so their order is weakly identified either way.
**Leakage (off-diagonal):** 3–159 coefficients per report change sign, nearly all off-diagonal and mostly small
(median |size| under 0.9 log-odds, the largest 6–7). Up to 95 of them were clear of 0 in task 7. The 10 largest leakage
coefficients share only 2–9 of 10 between the two fits. Part of the identity's leakage is "every other weight shrinks
when a requirement is strong", which is what the ceiling produces. The bend removes that part in the real laptops (gemma,
qwen-72), the cars (olmo) and the synthetic laptops (gemma, qwen-72): the share of leakage it explains falls from
0.32–0.52 to 0.00–0.20. It does not in the office chairs, the cars (gemma, qwen-72) or the synthetic laptops (olmo),
where the shrink is a real change. **Task 5's numbers:** the direct effect rises for directions (stocks: 0.82–0.95 → 0.94–0.99) and moves by at
most 0.02 for levels. The total effect moves by at most 0.024 on average (0.17 for one requirement), and it still falls
with the number of requirements (levels 0.99 → 0.83, directions 0.91 → 0.62). The order of the requirements by total
effect barely changes (Spearman 0.87–0.99). numbers.md, section 5;
[downstream_best_vs_identity.csv](downstream_best_vs_identity.csv),
[top10_leakage_best_vs_identity.csv](top10_leakage_best_vs_identity.csv).

## 6. The fitted links

Each link is drawn on its own range, scaled to 0–1, because each has its own utility scale (power stretches t to
thousands). x = t / its 99th percentile, y = D̂ / D̂ at that point; the identity is the diagonal; "top" in the legend is
the log-odds at the 99th percentile. Every fitted link lies well above the diagonal: gemma bends most (its tanh is
flat over most of the range), olmo least.

![links](link_functions.png)

## The models, and what was assumed

- **Data.** Y = score_a − score_b, item a in slot 1, averaged over the templates (one *cell* per order of a pair);
  D = (M_ab − M_ba)/2, S = (M_ab + M_ba)/2. γ is one per run (per contract in the GRUM): task 4 found one γ per
  contract far better than a shared one. With γ outside, the fit splits exactly into g on D and γ = the mean S.
- **Links.** identity t; power sign(t)|t|^α (computed as t·(t² + 10⁻⁶)^((α−1)/2), so the slope at 0 is finite);
  tanh c·tanh(t/c); log sign(t)·c·log(1 + |t|/c); each also with γ inside; MUM t/(1 + κ·d_ab), with d_ab = the number
  of features with a different value (γ outside only, as asked). α = 1, c = ∞, κ = 0 are the identity.
- **Utility.** BT-lin and BT-full per run, and the GRUM over all runs, with the columns of `src/grum.py`.
- **Fitting.** Least squares on the cells (Levenberg–Marquardt on the normal equations). The link parameter is first
  profiled on a grid that starts at the identity, then polished together with the utilities, from the best grid point
  and from the identity fit rescaled. Checked on 3 runs against `scipy.optimize.least_squares` from 6 random starts:
  the same or a lower error every time. The bootstrap fits stop at a relative change of 10⁻⁸ (it moves log α by
  < 0.001).
- **Held out.** MSE of Y per cell; MSE of D; R² of D = 1 − SSE / ΣD² (around 0, as `src/grum.py`); R² of Y against
  γ only. On prompt rows the spread between templates would add the same constant to every model.
- **AIC / BIC.** n = 2 values per pair (S and D); k = the γ's + the rank of the utility design + 1 for the link + 2
  variances.
- **"Model × domain"** = the 21 reports (LLM × domain). The parameter with an interval is the GRUM's: one link for all
  the contracts of a report. "Best" = the lowest held-out MSE of Y at the GRUM.
- **Downstream.** B read as in task 7 (a level's shift centred over the levels of its feature), compliance as in
  task 5, with sigmoid(D̂) in place of sigmoid(t) (d = 1 for "differs only in f"; γ inside: the run's γ). Inside one
  fit the link keeps the order and sign of the coefficients, so sign changes are between fits only.
- **Bootstrap.** The item pairs are resampled (the union over the runs); a pair keeps both orders and all its
  templates, as in task 7. Each draw is fitted from the all-pairs fit.
- `link_functions.png` did not exist in the repository, so it was made new here.

## Files

| file | what |
|---|---|
| [numbers.md](numbers.md) | every table (made by `assemble.py`) |
| [best_link_per_report.csv](best_link_per_report.csv) | the table above |
| [links_all_fits.csv](links_all_fits.csv) | every fit: run × (BT-lin, BT-full) × link, and GRUM × link: parameters, train / held-out errors, AIC, BIC, triangle stats |
| [heldout_by_report.csv](heldout_by_report.csv) | held-out MSE / R² and AIC / BIC per report, structure and link (runs pooled) |
| [link_parameters_grum_ci.csv](link_parameters_grum_ci.csv) | GRUM link parameters with the bootstrap intervals |
| [triangle_after_links.csv](triangle_after_links.csv) | task 2's statistics after each link, per report |
| [downstream_best_vs_identity.csv](downstream_best_vs_identity.csv) | B and compliance, the best link against the identity |
| [top10_leakage_best_vs_identity.csv](top10_leakage_best_vs_identity.csv) | the 10 largest leakage coefficients of each fit |
| [grum_B_every_link.csv](grum_B_every_link.csv), [compliance_every_link.csv](compliance_every_link.csv) | B and task 5's numbers under every link |

Scripts (`scripts/tmp_1219_links/`): `linkfit.py` (the links, the designs, the fitting), `fit_all.py` (every fit),
`boot.py` (the bootstrap), `downstream.py` (B and compliance), `assemble.py` (tables and figures). Run order:
fit_all → boot → downstream → assemble; `TMP1219_CACHE` points at the scratch cache of `scripts/tmp_1219/common.py`.
