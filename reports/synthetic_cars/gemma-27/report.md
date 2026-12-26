# synthetic_cars × gemma-27

- **Items:** 120, each with 6 features: company (6 levels), color (6 levels), fuel (2 levels), transmission (2 levels), ownership (5 levels), horsepower (3 levels)
- **Pairs measured:** 821 to all 7,140 per run, each in both orders × 1 question template
- **Runs:** 28: no contract + 27 contracts (up to 4 requirements); 248,292 prompts in all

# A. Does it have coherent preferences?

## Stages 1 to 3. Revealed preferences, random utility, model class

![1_triads](figs/1_triads.png)

![1_position](figs/1_position.png)

![1_sharpness](figs/1_sharpness.png)

## Stage 4. The learned model

![4_weights](figs/4_weights.png)

![4_learned_models](figs/4_learned_models.png)

![4_grum](figs/4_grum.png)

# B. Preferences under a contract

## 6. One model for all the contracts

![6_fit_curve](figs/6_fit_curve.png)

![6_small_to_large](figs/6_small_to_large.png)

## 7. Compliance

![7_compliance](figs/7_compliance.png)

## 8. Consistency

![8_consistency](figs/8_consistency.png)

![8_external](figs/8_external.png)
