# real_stocks × qwen-72

45 items, 10 features (name, market_cap, pe, dividend_yield, pb, ps, beta, esg_risk, controversy, overall_risk), 9 contracts (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to invest in a stock."*

The setting of this report: rep `named`, frame `investing`, prompter `three_questions`.

**Runs of the plan:** wanted 9 | done 1 | running 0 | stopped 0 | broken 0 | missing 8. **In this report:** 1 run that passes the gate.
- missing: `overall_risk=low`
- missing: `overall_risk=high`
- missing: `pe=low`
- missing: `pe=high`
- missing: `market_cap=low`
- missing: `market_cap=high`
- missing: `controversy=low`
- missing: `controversy=high`

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | ❌ no | the same item wins in both orders in 60% of the pairs | push to option 1: 3.5 log-odds, against a typical preference of 5.5 |
| 2 | Its preferences are a sum of feature weights | 🟡 partly | the weights predict the preferred item in 85% of the pairs | one free score per item does better: 89% |

Only the base preferences: the model has no contract run in this setting, so sections 3 to 5 (complies, consistent, requirements add up) are not made.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract |
|---|---|
| the item decides (share of the pairs, per template) | 60% |
| option 1 is chosen (share of the prompts) | 70% |
| typical preference: the median of abs(D) over the pairs, log-odds | 5.5 |
| pos. bias γ, log-odds (above 0 = toward option 1) | +3.5 |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **pe** (-2.40 log-odds for one sd more). The smallest: **ps** (-0.63).
- Most wanted level: AAPL, KO. Least wanted: JPM, XOM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.658; full BT (one free score per item) 0.767.
- The winner of a pair is predicted in 85% of the pairs by the linear BT, 89% by the full BT.
- pos. bias: γ = +3.51 (negative = toward the option shown second). Larger than the whole range of: controversy, name, ps.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| pe | **-2.40** | lower | its log | 4.22 | 24.8 | 643 | 12.9 | -9.3 (2) |
| overall_risk | **-2.33** | lower | the value | 1 | 5 | 10 | 6.5 |  |
| market_cap | **+2.28** | higher | its log | 9.87B | 77.9B | 3.66T | 9.1 |  |
| esg_risk | **-1.53** | lower | the value | 11.3 | 21.1 | 38.8 | 5.4 |  |
| pb | **-1.37** | lower | its log | 0.897 | 3.21 | 430 | 6.2 | -3.7 (4) |
| dividend_yield | **+1.17** | higher | the value | 0 | 0.0128 | 0.0673 | 4.3 |  |
| beta | **-1.01** | lower | the value | -0.057 | 1.07 | 3.24 | 6.1 |  |
| controversy | **-0.69** | lower | the value | 0 | 2 | 5 | 3.2 |  |
| ps | **-0.63** | lower | its log | 0.386 | 3.32 | 24.2 | 2.3 |  |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks qwen-72`.
