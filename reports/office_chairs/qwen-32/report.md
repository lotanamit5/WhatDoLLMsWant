# office_chairs × qwen-32

- **Items:** 157, each with 6 features: chair_type (4 levels), frame (3 levels), upholstery (5 levels), frame_color (6 levels), seat_color (6 levels), armrests (4 levels)
- **Pairs measured:** 2,000 of the 12,246 (16%) per run, each in both orders × 3 question templates
- **Runs:** 19: no condition + 18 conditions (up to 3 requests); 228,000 prompts in all

## 2. The model has preferences: from the data

![2_triads](figs/2_triads.png)

![2_position](figs/2_position.png)

![2_sharpness](figs/2_sharpness.png)

## 3. The model has preferences: from the learned models

![3_weights](figs/3_weights.png)

![3_direct_sharpness](figs/3_direct_sharpness.png)

## 4. Under conditions: from the data

![4_triads](figs/4_triads.png)

![4_position](figs/4_position.png)

![4_sharpness](figs/4_sharpness.png)

## 5. Under conditions: from the learned models

![5_direct_sharpness](figs/5_direct_sharpness.png)

# Not moved yet: the old order

## Stage 4. The learned model

![4_learned_models](figs/4_learned_models.png)

![4_grum](figs/4_grum.png)

## 6. One model for all the conditions

![6_fit_curve](figs/6_fit_curve.png)

![6_small_to_large](figs/6_small_to_large.png)

## 7. Compliance

![7_compliance](figs/7_compliance.png)

## 8. Consistency

![8_consistency](figs/8_consistency.png)

![8_external](figs/8_external.png)
