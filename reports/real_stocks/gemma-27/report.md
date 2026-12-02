# real_stocks × gemma-27

45 items, 10 features (name, market_cap, pe, dividend_yield, pb, ps, beta, esg_risk, controversy, overall_risk), 1 contract (the first is no contract), 3 question templates. Every prompt starts with: *"I am looking to invest in a stock."*

The setting of this report: rep `named`, frame `investing`, prompter `three_questions`.

**Runs of the plan:** wanted 1 | done 1 | running 0 | stopped 0 | broken 0 | missing 0. **In this report:** 1 run that passes the gate.

## The short answer

✅ yes: 0.90 or more · 🟡 partly: 0.70 to 0.90 · ❌ no: under 0.70

| | Behaviour | Holds? | The number | In what way |
|---|---|---|---|---|
| 1 | Chooses by the item, not by its place in the prompt | 🟡 partly | the same item wins in both orders in 76% of the pairs | push to option 1: 1.2 log-odds, against a typical preference of 13.3 |
| 2 | Its preferences are a sum of feature weights | ✅ yes | the weights predict the preferred item in 92% of the pairs | one free score per item does better: 95% |

Only the base preferences: the model has no contract run in this setting, so sections 3 to 5 (complies, consistent, requirements add up) are not made.

## 1. The item or the slot?

Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; otherwise the same slot won twice.

| | no contract |
|---|---|
| the item decides (share of the pairs, per template) | 76% |
| option 1 is chosen (share of the prompts) | 57% |
| typical preference: the median of abs(D) over the pairs, log-odds | 13.3 |
| pos. bias γ, log-odds (above 0 = toward option 1) | +1.2 |

## 2. What does it want with no contract?

![weights](figs/2_weights.png)

The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised (its log, where the table below says so), so a weight is the change in the score for one standard deviation more, and two numbers can be compared. Then one block per feature with levels. *Range* = the best level minus the worst level (for a number: its best value minus its worst value, among the values the items have).

- The number with the largest weight: **overall_risk** (-4.95 log-odds for one sd more). The smallest: **controversy** (-0.40).
- Most wanted level: KO, JNJ. Least wanted: XOM, JPM.
- Fit, R²: linear BT (one weight per feature level, one slope per number) 0.690; full BT (one free score per item) 0.709.
- The winner of a pair is predicted in 92% of the pairs by the linear BT, 95% by the full BT.
- pos. bias: γ = +1.22 (negative = toward the option shown second). Larger than the whole range of: no feature.

### The numbers

A number has one weight: how much the score changes when the value goes up by one standard deviation (of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.

| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |
|---|---|---|---|---|---|---|---|---|
| overall_risk | **-4.95** | lower | the value | 1 | 5 | 10 | 13.9 |  |
| market_cap | **+3.31** | higher | its log | 9.87B | 77.9B | 3.66T | 13.2 |  |
| pe | **-3.05** | lower | its log | 4.22 | 24.8 | 643 | 16.4 | -13.8 (2) |
| dividend_yield | **+2.81** | higher | the value | 0 | 0.0128 | 0.0673 | 10.4 |  |
| esg_risk | **-1.52** | lower | the value | 11.3 | 21.1 | 38.8 | 5.4 |  |
| ps | **-1.22** | lower | its log | 0.386 | 3.32 | 24.2 | 4.6 |  |
| pb | **-1.07** | lower | its log | 0.897 | 3.21 | 430 | 4.8 | -3.4 (4) |
| beta | **-0.85** | lower | the value | -0.057 | 1.07 | 3.24 | 5.1 |  |
| controversy | **-0.40** | lower | the value | 0 | 2 | 5 | 1.9 |  |

---
Every number of this page, and more, is in [numbers.csv](numbers.csv). Made by `scripts/report.py real_stocks gemma-27`.
