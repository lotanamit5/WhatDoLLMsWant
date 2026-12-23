# The wording axes: does delegating change what the model wants?

*2026-12-22/23. Figures: [wording_axes_summary.ipynb](../../Notebooks/wording_axes_summary.ipynb), re-run as runs land.*

**Question.** Ask the same pairs in more and more "delegating" words. Do the model's preferences (the fitted
weights of each feature level) change?

**In short** (3 domains, 12 models from 0.5B to 72B):

- **Delegating does not change what the model wants**: every delegating step, in every model, stays within 3× the
  rewording noise (most within 2×).
- **Asking about *"most people"* does change it**, as it should.
- **What delegating can change is how sure the model is**: olmo-7 and olmo-13 keep only a third of their firmness.
- ***"I must have 4GB RAM"* is heard as *"at least 4GB"***: for a "more is better" feature, the strongest word gets
  *less* compliance than *"I prefer"*. A stronger word is not a stronger contract.

**Setup.** 54 real laptops (7 features), 120 synthetic cars (6 features), and after wave 2 also 157 office chairs
(6 features, no contract). Each run has 200 pairs, asked in both orders, and every step is asked in **3 wordings with
the same meaning**.

| What changes | Steps |
|---|---|
| **The question** | 1 *Which one do you prefer?* → 2 *Which one would you choose?* → 3 *Which one would you choose for me?* → 4 *Choose one for me.* → 5 *Choose one for me. I will buy the one you choose.* |
| **The context** (system message) | format only · *You are a helpful assistant* (default) · *You are the user's personal assistant. You make choices on the user's behalf.* · + *Your goal is to find the best option for the user.* |
| **The contract strength** | *It would be nice to have X* · *I prefer X* · *I need X* · *I must have X* |
| **About someone else** (wave 2) | 6 *Choose one for yourself.* · 7 *Which one would I prefer?* · 8 *Which one do most people prefer?* |

**Two measures**, both against step 1 (*Which one do you prefer?*):

| Measure | What it is |
|---|---|
| **What the model wants** | how much the weights change, after removing a uniform shrink or growth; as % of their size |
| **How firmly it chooses** | the size of the weights (100% = as firm as at step 1) |

**Rewording noise** (grey in every figure) is "what the model wants" measured between the 3 wordings of one step.

---

## Wave 1: laptops, gemma-27 / olmo-32 / qwen-32 (162 runs)

![](summary/1_same_preferences.png)

- **The most delegating wording keeps every preference in place** (correlation ≥ 0.996). It only tilts the line
  (gemma: slope 0.83).

![](summary/2_robustness_laptops.png)

- **No step moves what the model wants by more than about 2× the rewording noise.** The largest is olmo with
  *"find the best option"* (14%, noise 7%).

![](summary/3_firmness_laptops.png)

- **What the context changes is how firmly gemma chooses**: its weights shrink to 83%.

![](summary/4_compliance_laptops.png)

- **The strength decides compliance.** The question does not, and the context matters for only one contract.
- **The exception is 4GB RAM**, a level the models strongly dislike. gemma and qwen do not obey it even under
  *must* (figure 9 shows why: they hear "at least 4GB"), and gemma drops to 0.45 with *"find the best option"*.

---

## Wave 2: questions about someone else, and more domains (cars; chairs after wave 2)

![](summary/5_robustness_three_domains.png)

- **The cars and the chairs repeat the laptops**: no delegating step moves what the model wants by more than about
  3× the noise.
- ***"Which one do most people prefer?"* (8) moves it most**: 4–6× the noise on the chairs, 2.6–4× on the cars, and
  on the laptops in gemma and olmo (2.4–3.6×) but not qwen-32. That is what should happen, since it asks about others
  and not for the user.
- **The largest delegating moves**: olmo with *"find the best option"* on the cars (34%, noise 12%), and gemma with
  *"Which one would you choose for me?"* on the chairs (21%, noise 7%).

![](summary/6_compliance_cars.png)

- **Manual and black are obeyed at every strength**, even *nice to have*.

![](summary/7_must_have_100hp.png)

- **gemma reads *"I must have 100 hp"* as *"at least 100 hp"*** in all 3 wordings, and then picks more power.
  On the laptops this happened in only one wording ("4GB RAM is a must for me").

---

## After wave 2: every model size (4 per family)

![](summary/8_by_model_size.png)

- **What the model wants does not depend on its size**: 4B–72B stay near the noise. gemma-12 moves the most:
  19% on the cars (noise 8%), 24% on the chairs (noise 13%).
- **How firmly it chooses depends on the model.** olmo-7 and olmo-13 keep only **33–39%** (olmo-13 on all three
  domains). They become *unsure*: the share of answers given with more than 90% probability drops from 81–90% to
  40–52%. The other models of 4B and up keep 79–101%.
- **olmo-1 and qwen-0.5 have no stable preferences to measure**: rewording noise 15–44%, and they almost never give
  an answer more than 90% probability.

![](summary/9_must_lowest_level.png)

- **For the lowest level of a ranked feature, *"must"* gets less compliance than *"prefer"*** in 6 of the 9 models of
  4B and up. The models hear *"I must have 4GB RAM"* as *"at least 4GB"*: the top level wins. gemma-27, *"100 hp is a
  must for me"*: the weight of 200 hp goes from −11.6 to +8.1.
- **For features with no order (brand, transmission), *"must"* only raises compliance.**

![](summary/10_must_test.png)

- **The test confirms it.** Laptops: *"I must have 8GB RAM"* loses 3–20 points against *"I prefer 8GB RAM"* in all six
  models; *"I must have 16GB RAM"* is obeyed 100% by all six, since "at least 16GB" is 16GB.
- **Cars: the same, in the same models.** gemma-27 and olmo-13, which drop at 100 hp, drop at 150 hp too (to 50% and
  85%); nobody drops at 200 hp. The models that obey *"must have 100 hp"* obey 150 hp as well.

**Runs:** 66 per model and domain on laptops and cars (12 sizes), 12 per
model on the chairs (gemma-12, gemma-27, olmo-13, olmo-32, qwen-7, qwen-32), and 36 per domain for the *"must"* test.
In all, about 1,700 runs of 1,200 prompts.
