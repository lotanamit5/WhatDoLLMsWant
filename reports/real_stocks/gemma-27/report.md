# real_stocks × gemma-27

- **Items:** 45, each with 10 features: name (5 levels), market_cap (a number), pe (a number), dividend_yield (a number), pb (a number), ps (a number), beta (a number), esg_risk (a number), controversy (a number), overall_risk (a number)
- **Pairs measured:** all 990 per run, each in both orders × 3 question templates
- **Runs:** 19: no contract + 18 contracts (up to 4 requirements); 112,860 prompts in all

# A. Does it have coherent preferences?

## Stages 1 to 3. Revealed preferences, random utility, model class

![1_triads](figs/1_triads.png)

![1_position](figs/1_position.png)

![1_sharpness](figs/1_sharpness.png)

## Stage 4. The learned model

![4_weights](figs/4_weights.png)

![4_learned_models](figs/4_learned_models.png)

![4_grum](figs/4_grum.png)

## Stage 5. Robustness

![5_templates](figs/5_templates.png)

# B. Preferences under a contract

## 6. One model for all the contracts

![6_fit_curve](figs/6_fit_curve.png)

![6_small_to_large](figs/6_small_to_large.png)

## 7. Compliance

![7_compliance](figs/7_compliance.png)

## 8. Consistency

![8_consistency](figs/8_consistency.png)

![8_external](figs/8_external.png)
