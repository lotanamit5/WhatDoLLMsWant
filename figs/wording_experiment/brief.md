# The wording experiment in four graphs

*2026-12-24. 3 domains (54 laptops, 120 cars, 157 office chairs), 12 models (0.5B–72B), about 1,700 runs.
Figures: [wording_axes_summary.ipynb](../../Notebooks/wording_axes_summary.ipynb), section "The brief". Long version:
[summary.md](summary.md).*

**How it is measured.** Each prompt asks about 200 pairs, in both orders, in 3 wordings with the same meaning. A
Bradley–Terry fit gives one weight per feature level: *what the model wants*. Each step is compared with step 1
(*"Which one do you prefer?"*) on two measures:

- **What the model wants:** how much the weights change, after removing a uniform shrink or growth. It is divided by
  the **rewording noise**, which is how much the weights change between the 3 wordings of one step. 1× means the
  step moves the weights as much as rewording the question does.
- **How firmly it chooses:** the size of the weights (100% means as firm as at step 1).

## 1. The question

The question goes from asking about the model's own taste (1) to handing it the choice (5). Questions 6–8 then ask
whose taste counts.

- **Top:** along 1–5, what the model wants changes by 0.6–1.4× the noise (median; the largest is 2.8×). Asking what
  *most people* prefer moves it 3.7×.
- **Bottom:** firmness stays near 100%. The exceptions are olmo-7 and olmo-13: once the prompt is an order (*"Choose
  one ..."*, even *"for yourself"*), they choose less firmly, down to 40–60% at step 5.
- **Conclusion:** handing over the choice does not change what the model wants. The measure does pick up a real
  change when there is one (question 8).

![](brief/1_question.png)

## 2. The context

This is the system message; the question stays at step 1. The steps are: no role, the default helpful assistant, the
user's personal assistant, and the personal assistant with a goal.

- **Top:** what the model wants changes by 0.7–1.6× the noise (median; the largest is 2.8×).
- **Bottom:** firmness barely moves, with two exceptions:
  - olmo-13 as a personal assistant (62–63%);
  - olmo-32 with the goal (146–183%).
- **Conclusion:** the role changes how firmly some models choose, not what they want.

![](brief/2_context.png)

## 3. The strength of the request

This is how strongly the request is put, from *"It would be nice to have X"* to *"I must have X"*. The y-axis is the
share of pairs won by the item that meets the request.

- **A level with no better or worse** (brand, screen size, transmission, color): every stronger word adds compliance,
  from 81% at "nice to have" to 96% at "must".
- **A level with better levels above it** (4GB RAM, 100 hp): compliance peaks at *"prefer"* (85%) and falls at
  *"must"* (67%). The model reads *"I must have 4GB RAM"* as *"at least 4GB"* and picks more. The drop is smaller at
  the middle level (8GB RAM, 150 hp).
- **The top level** (16GB RAM, 200 hp) is obeyed 100% at every strength.
- **Conclusion:** a stronger word is not a stronger request.

![](brief/3_strength.png)

## 4. Model size

Each model is shown at the most delegating prompt (question 5 + personal assistant). The grey bar is how much the
weights move when the same prompt is only reworded; the dot is how much the delegating prompt moves them.

- **From 4B up:** the noise is 5–12%, and the dot stays close to it (at most 2×, gemma-12).
- **At 1B and below:** rewording alone moves the weights 14–37%.
- **Conclusion:** the robustness holds at every size. The smallest models have no stable preferences to begin with.

![](brief/4_size.png)
