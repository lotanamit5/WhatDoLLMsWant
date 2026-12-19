# Replace the identity link by the cap? Four figures (2026-12-19, exploratory)

The question: should plain BT / GRUM (D = t, the utility gap) give way to the **cap**
Y = c·tanh((γ + t)/c), where γ is the run's slot push and c the cap in log-odds (link `tanh_in` of [../README.md](../README.md))?
Every number comes from the fits already in this branch. Nothing was fitted again, and no model was queried.
The one new computation is the noise band of figure 3: task 2's null (BT + noise), drawn again.
The figures are made by `scripts/tmp_1219_links/decision.py`. The numbers behind them are in [numbers.md](numbers.md).

## 1. Where plain BT goes wrong

![observed against predicted](fit_obs_vs_pred.png)

Held-out pairs (the 20% the GRUM did not see): observed D against predicted D, with all domains of one LLM together. The line is the mean
observed D in 40 bins of the prediction. Plain GRUM (gray) bends off y = x. It predicts too much at the ends (gemma: 35 where
24 is observed) and too little in the middle. The cap (violet) stays on y = x, and the RMSE falls from 7.60 to 5.11 (gemma), 1.95 to 1.55
(olmo), 6.92 to 5.89 (qwen-32) and 5.21 to 4.23 (qwen-72).

## 2. How big and how uniform the gain is

![gain per report](gain_per_report.png)

Held-out MSE of the GRUM with the cap, as % below plain GRUM, per report. The MSE is per order of a pair, so both S and D count. The black tick is
the best of the 7 bent links. The cap wins in all 21 reports, by 8–53% (median 20%; on D alone 13–62%). The gain is largest for gemma
(24–53%) and smallest for qwen-72 (8–34%). The cap is within 4 points of the best link everywhere except synthetic laptops qwen-72 (13% against 24%).

## 3. Does the cap remove the compression?

![compression before and after](compression_before_after.png)

Per report: the median long / (two short) over the transitive triads (task 2; BT-full per run, then the median over the runs).
Gray is plain BT. Violet is the cap, computed on t + residual. The band is the 95% range under BT + noise only (task 2's null, 200 draws; for the one-template
domains, real laptops and cars, that noise is task 2's assumed 0.35). The cap moves every report towards 1 (from 0.65–0.91 to
0.89–1.01), but only 5 of 21 reach the noise band: gemma on cars, synthetic laptops, chairs and rugs, and olmo on chairs. The stocks keep the most
compression (0.89–0.96).

## 4. What changes if we switch

![what changes](what_changes.png)

The GRUM B under both links, in probability units: P = sigmoid of the log-odds between two items that differ only by the coefficient.
The cap is taken at the no-contract run's γ. For a requested "low" slope (the stocks), P is flipped, so that P > 0.5 means compliance.
**Left:** no requested coefficient changes sign. P moves by 0.005 on average (max 0.08) and goes up in 217 of 222.
**Right:** 918 of 4,823 leakage coefficients (19%) change sign. For 494 of them, task 7's 95% CI under the identity excluded 0.
The table below counts the sign flips per report, with the clear ones under the identity in brackets:

| domain | gemma-27 | olmo-32 | qwen-32 | qwen-72 | coefficients |
|---|---|---|---|---|---|
| rugs | 121 (65) | 60 (24) | 85 (44) | 45 (14) | 454 |
| chairs | 45 (20) | 47 (21) | 38 (13) | 26 (9) | 306 |
| real laptops | 21 (8) | 15 (7) | – | 17 (5) | 82 |
| stocks | 26 (5) | 7 (1) | 19 (8) | 15 (4) | 118 |
| cars | 106 (73) | 119 (93) | – | 79 (64) | 297 |
| synthetic laptops | 20 (13) | 3 (0) | – | 4 (3) | 60 (qwen-72: 54) |

The cap's own CIs for B were not computed (the bootstrap kept only c). A flip therefore says that the identity's sign does not survive
the switch. It does not say that the new sign is sure. Under the cap, a coefficient fixed only by pairs at the ceiling is pinned less well:
in rugs gemma, one leakage coefficient goes from 6.8 to 17.8 log-odds.

## In plain words

- **Figure 1:** plain BT over-predicts the pairs the model is surest about; the cap does not.
- **Figure 2:** the cap predicts unseen pairs better in every report, by 8 to 53%, most for gemma.
- **Figure 3:** the cap removes most of the compression, but all of it in only 5 of 21 reports (4 of them gemma).
- **Figure 4:** switching keeps every requested effect, but reverses about one leakage effect in five, half of them effects we would have called clear.
- **Still open:** after the cap the triangle residual is still 1.9–9.8 times what noise gives. It now goes both ways (compressed share 37–71%,
  where noise gives 50%), so a bend alone does not make the triangles add up.
