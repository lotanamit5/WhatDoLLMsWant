# Is leakage real, or is it the distance between the items? (2026-12-20, exploratory)

For Lotan and Nir. New fits of existing data on all 21 reports; no model was queried.

**The question.** Plain GRUM says that a request also changes the weights of features nobody asked about (leakage). But suppose that
items that are further apart are simply harder to compare. A strong request then pushes many pairs far apart, every other feature counts
for less in those pairs, and plain GRUM would read that as leakage, even if no preference changed.

**The answer: partly.** In a simulated world without any leakage, plain GRUM still finds 39% (median) of the leakage it finds in the
real data. But leakage does not go away: inside the best new model it still lowers the held-out error by 29%, and about 6 in 10 of the
clear leakage coefficients keep their sign and stay clear.

## The models

The log-odds between two items x and y, with t = u_x − u_y the utility gap:

| name | log-odds D | distance d |
|---|---|---|
| plain GRUM | t | none |
| cap | c·tanh(t / c) | none |
| count | t / (1 + κ·d) | the number of features that differ |
| Tversky | t / (1 + κ·d) | over the features that differ: the weight of x's level + the weight of y's level (the worst level of a feature = 0) |
| Shubatt & Yang | t / (1 + κ·d) | the sum over the features of the absolute gap in utility |

All but plain GRUM have one extra parameter. The last three are Moderate Utility Models (Halff 1976; He & Natenzon 2024): each pair has its own
"temperature" 1 + κ·d. Two things are ours and not from the papers:

- **The "1 +".** Shubatt & Yang (2024) use only the ratio t / d.
- **The Tversky row takes only his distance.** It is the one implied by elimination by aspects, put into our log-odds formula. His full
  model was worse than BT in a first try on single runs (not in this folder).

Each model is fitted with leakage (the full B) and without (a request may change only the weights of its own feature). γ, the slot push,
stays outside, so everything here is about D alone. The gains are therefore not comparable with the ones in [../README.md](../README.md), which count both orders.

## 1. Which model predicts best?

Held-out pairs, the same 20% as before; medians over the 21 reports.

| model | error below plain GRUM | R² of D | best in |
|---|---|---|---|
| plain GRUM | 0% | 82% | 0 reports |
| count | 3% | 83% | 0 |
| cap | 26% | 88% | 1 |
| Tversky | 41% | 92% | 9 |
| Shubatt & Yang | 45% | 91% | 11 |

- Shubatt & Yang beats the cap in 20 of 21 reports, with the same number of parameters. So the size of the gap is not the whole story.
- Tversky is best in all the rugs and in most of the chairs, where every feature is an unordered category. Shubatt & Yang is best in
  the stocks, where most features are numbers, and in the cars.
- In the stocks of gemma and qwen-32 the "1 +" vanishes (κ·d is huge): the data choose the original ratio t / d.

**Against BT-full** (a free score per item, one fit per run), with the metrics of the reports: the mean over the runs, then over the 21 reports.

![the models against BT-full](models_vs_btfull.png)

| | plain GRUM | Tversky | Shubatt & Yang | BT-full |
|---|---|---|---|---|
| accuracy | 89.6% | 91.7% | 92.5% | 93.7% |
| R² of D | 80.3% | 87.6% | 89.1% | 90.8% |

BT-full is the ceiling of plain GRUM, but not of a distance: it still assumes that D is the difference of two scores. Shubatt & Yang passes it in 7
of 21 reports (both metrics). In the real laptops the distances hardly help the accuracy.

## 2. Is leakage real?

![with and without leakage](with_without_leakage.png)

**It is partly the wrong model.** Shubatt & Yang *without* leakage beats plain GRUM *with* leakage in 14 of 21 reports, with far fewer
parameters.

**It is not only that.** Allowing leakage inside Shubatt & Yang still lowers the held-out error by 29% (median), against 30% inside plain GRUM.
In points of R² it adds 3.7, against 5.9.

![leakage in a world without leakage](leakage_without_leakage.png)

The direct test: take Shubatt & Yang fitted without leakage, let it produce the data, and fit plain GRUM to them. Everything off the
diagonal of B is then false. It reproduces this share of the real B's leakage (R²):

| domain | share, over the LLMs |
|---|---|
| cars | 71–81% |
| synthetic laptops | 33–54% |
| stocks | 20–49% |
| rugs | 20–42% |
| chairs | 26–39% |
| real laptops | 9–47% |

The cap does nearly the same (median 35%, against 39%). So the false leakage comes mostly from the squeezing of large gaps, and
not especially from trade-offs between features.

## 3. Which leakage coefficients survive?

Take the leakage coefficients that are clear in plain GRUM (95% interval off 0), in the 17 reports without the stocks: 3,341 of 4,351.
With 95% intervals for the new models too (pair bootstrap, 200 draws, the same draws in all models):

| in the new model | Shubatt & Yang | Shubatt & Yang, beyond a common factor | cap |
|---|---|---|---|
| clear, the same sign | 58% | 63% | 74% |
| no longer clear | 19% | 19% | 19% |
| clear, the **opposite** sign | 23% | 18% | 7% |

**The common factor.** Under a distance, a request can multiply all the utilities by one number at almost no cost in fit, and that number
then enters every coefficient. Example, synthetic laptops, gemma, request "13-inch": the weight of 4GB falls by 350, only because everything grew. So in the
middle column one common factor per request is taken out of the features nobody asked about, in both models. It explains about half of the opposite signs (412 of 757).

| domain | keep their sign and stay clear | opposite sign |
|---|---|---|
| chairs | 73% | 14% |
| synthetic laptops | 68% | 9% |
| rugs | 65% | 16% |
| cars | 50% | 30% |
| real laptops | 45% | 23% |

(Shubatt & Yang, beyond the common factor.)

- The number of clear leakage coefficients does not fall (3,349, against 3,235 in plain GRUM). So there is leakage in both models, but for almost 4 in 10 of
  the clear ones the two models do not agree on what it is.
- Example of an opposite sign that stays, rugs, qwen-32, request "shag": in plain GRUM pink loses 6.2 beyond the common factor, under Shubatt & Yang it gains 1.7.
- **"A request makes the other features count less" stays.** The common factor is −37% in plain GRUM and −40% under Shubatt & Yang (median of 190 requests); it is clearly below 0 in
  169 and in 146 of them.
- No requested coefficient changes sign (0 of 190).

## 4. The triangles

![SST violations](sst_violations.png)

| | data | plain GRUM | cap | Shubatt & Yang |
|---|---|---|---|---|
| SST violated, % of the triads (model + noise) | 30 | 12 | 20 | 26 |
| MST violated, % | 2.7 | 0.9 | 1.2 | 0.9 |
| long / (two short) after the model, median run (1 = no compression) | – | 0.83 | 0.97 | 1.00 |

The compression is gone, and most of the SST violations are explained. A bent link alone can break SST only through noise; a
distance can break it by itself.

## What to keep in mind

- **The size of B in the stocks means nothing** under Shubatt & Yang: when only the ratio matters, the scale of the utilities is free. The
  predictions are fine, so the stocks are in sections 1, 2 and 4 but not in section 3.
- **"Survives" is relative to this model.** Leakage that is left could still be something else that the model misses.
- **Do not read the size of one coefficient** under Shubatt & Yang, only signs and ratios: the scale of the utilities is loosely pinned down for strong requests.
- The noise of the real laptops and the cars (one template) is the assumed 0.35 of the earlier checks; it matters only for section 4.

## Files

| file | what |
|---|---|
| [numbers.md](numbers.md) | every table, per report |
| heldout.csv | held-out error of every model, with and without leakage |
| leakage_size.csv | size of the leakage, and how much of it a world without leakage reproduces |
| B_with_intervals.csv, leakage_intervals.csv | B of plain GRUM, cap and Shubatt & Yang with 95% intervals |
| scale_free.csv, common_factor.csv, [numbers_scale.md](numbers_scale.md) | the same beyond a common factor per request, and the factors |
| models_vs_btfull.csv | accuracy and R² of the three GRUMs and BT-full, per run |
| triangles_all_runs.csv | SST, MST and the compression, per run |

Code: `scripts/tmp_1219_links/distgrum.py` (fits), `distgrum_report.py` (tables), `distgrum_scale.py` (the common factor), `distgrum_figs.py` (figures), `models_vs_btfull.py` (against BT-full).

Papers: [He & Natenzon, Moderate Utility](https://www.aeaweb.org/doi/10.1257/aeri.20230085) ·
[Shubatt & Yang, Tradeoffs and Comparison Complexity](https://arxiv.org/abs/2401.17578)
