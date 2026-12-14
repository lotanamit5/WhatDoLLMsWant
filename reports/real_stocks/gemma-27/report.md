# real_stocks × gemma-27

- **Items:** 45, each with 10 features: name (5 levels), market_cap (a number), pe (a number), dividend_yield (a number), pb (a number), ps (a number), beta (a number), esg_risk (a number), controversy (a number), overall_risk (a number)
- **Pairs measured:** all 990 per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 4 requirements); 112,860 prompts in all

## 1. The item or the slot?

![1_slot](figs/1_slot.png)

## 2. What does it want with no contract?

![2_weights](figs/2_weights.png)

## 3. Does it comply?

![3_compliance](figs/3_compliance.png)

## 4. Is it consistent?

![4_consistency](figs/4_consistency.png)

## 5. Do requirements add up?

![5_adds_up](figs/5_adds_up.png)

## 6. How well do the models fit?

![6_fit_curve](figs/6_fit_curve.png)

## 7. How sure and how stable is it?

![7_sure_by_requirements](figs/7_sure_by_requirements.png)
