# Template pilot: how much the wording of the question moves D

**8 of 8 runs are in.** Six runs with a contract were added later (section 9).

Two domains, no contract, the 200 pairs of `design/sanity_pairs.csv`, both orders, 25 paraphrases of the question
(prompter `paraphrase_25`): 10,000 prompts per run. D = the preference of a pair, with the slot push taken out. σ = the SD
of D over the wordings. Templates are numbered from 0. Scripts: `scripts/template_pilot/`.

## Recommendation

**T = 10, the same 10 wordings for every model, drawn once from the 20 that are left after removing five:** 5 and 23 (they
repeat "option 1 or option 2" in the question) and the choice-framed 8, 16, 20. The noise of the mean D is then 0.16–0.56,
2–3% of a typical preference (olmo-32: 6–8%). Only gemma on real laptops stays above 0.5 (it needs 13). The 0.25 level is not worth its
price: for gemma 31–51 templates, also with these wordings.

If only the winner of a pair matters, T = 5 is enough: the median draw agrees with all 25 on 99% of the pairs.

## σ, agreement and T

| domain | model | σ (SD of D over wordings) | sigma 95% CI | median abs(D) | σ / median abs(D) | agreement (mean r) | T for σ/√T ≤ 0.5 | T for σ/√T ≤ 0.25 |
|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | [1.77, 2.25] | 18.46 | 0.11 | 0.99 | 17 | 65 |
| real laptops | olmo-32 | 0.58 | [0.56, 0.61] | 3.22 | 0.18 | 0.99 | 2 | 6 |
| real laptops | qwen-32 | 1.38 | [1.31, 1.46] | 11.69 | 0.12 | 0.99 | 8 | 31 |
| real laptops | qwen-72 | 0.91 | [0.87, 0.94] | 7.56 | 0.12 | 0.99 | 4 | 14 |
| synthetic cars | gemma-27 | 1.79 | [1.51, 2.11] | 17.95 | 0.10 | 0.99 | 13 | 52 |
| synthetic cars | olmo-32 | 0.52 | [0.50, 0.55] | 1.99 | 0.26 | 0.98 | 2 | 5 |
| synthetic cars | qwen-32 | 2.36 | [2.26, 2.46] | 13.78 | 0.17 | 0.99 | 23 | 90 |
| synthetic cars | qwen-72 | 1.17 | [1.13, 1.22] | 10.04 | 0.12 | 0.99 | 6 | 23 |

![sigma over sqrt T](sigma_over_sqrtT.png)

The red line (0.35) is the noise that was assumed until now for a one-template run (0.5 per prompt, 0.35 on D).

## 1. Template noise

σ is 0.5–2.4 log-odds (1 = the odds change by a factor of 2.7), so there is no one σ for all models: gemma 1.8–2.0, qwen-72
0.9–1.2, olmo-32 0.5–0.6, and qwen-32 is different in the two domains (1.4 and 2.4). Relative to the size of D the order
turns around: olmo has the smallest σ but also the smallest preferences, so its noise is 18–26% of the median abs(D), against
10–17% in the other models. So for olmo the fixed levels 0.5 and 0.25 are too easy: 0.5 is a quarter of its typical preference on cars.

## 2. Agreement

The wordings agree almost fully: mean r = 0.98–0.99 in every run, and the worst pair of wordings has r = 0.94. One wording picks
the same winner as the mean of all 25 in 98% of the pairs. The wording changes how strong a preference is, hardly which one it is.

## 3. Templates far from the rest

**5 and 23** are the two wordings that name the options in the question ("Which do you prefer, option 1 or option 2?").
They are among the furthest in the six gemma and qwen runs (not in olmo), up to 4.8 × the median shift (qwen-32, cars), and
they make preferences stronger. The earlier check found the same for its template "Do you prefer option 1 or option 2?". Without the two, σ of qwen-32 on cars falls from 2.36
to 1.38 and its T from 23 to 8. On real laptops, gemma has other far ones too: 18, 19 and 8. A flag = a shift above 2 × the
median shift of the run.

| template | question | choice | shift / median shift (median run) | the same, largest run | runs flagged | r with the rest | same winner | slot push |
|---|---|---|---|---|---|---|---|---|
| 23 | Which do you prefer: option 1 or option 2? | False | 2.69 | 4.80 | 6 | 0.99 | 0.96 | -0.09 |
| 5 | Which do you prefer, option 1 or option 2? | False | 2.09 | 4.84 | 5 | 0.99 | 0.97 | -0.13 |
| 8 | Which one do you choose? | True | 1.76 | 3.02 | 2 | 0.99 | 0.97 | 0.35 |
| 18 | Which one do you like better? | False | 1.71 | 3.44 | 2 | 0.99 | 0.97 | 0.72 |
| 14 | Of these two options, which do you prefer? | False | 1.69 | 2.03 | 1 | 0.99 | 0.96 | 0.85 |
| 16 | If you had to pick one, which would it be? | True | 1.54 | 2.19 | 1 | 0.99 | 0.98 | 0.23 |
| 15 | Which one do you prefer? | False | 1.31 | 1.74 | 0 | 1.00 | 0.98 | 0.48 |
| 6 | Which one do you prefer? | False | 1.28 | 2.45 | 1 | 0.99 | 0.97 | 0.80 |
| 20 | Which one would you go for? | True | 1.23 | 1.53 | 0 | 1.00 | 0.98 | 0.28 |
| 11 | Which of the two do you prefer? | False | 1.11 | 1.85 | 0 | 1.00 | 0.98 | 0.10 |

![shift per template](per_template_shift.png)

## 4. How many templates

With all 25 wordings, σ/√T ≤ 0.5 needs 2–23 templates and ≤ 0.25 needs 5–90. Which wordings are used matters as much as how
many. *The 20 left* = without 5, 23 and the choice-framed 8, 16, 20.

| domain | model | σ, all 25 | T for 0.5, all 25 | σ without 5, 23 | T for 0.5, without 5, 23 | σ, the 20 left | T for 0.5, the 20 left | noise at T = 5 | noise at T = 10 |
|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | 17 | 1.91 | 15 | 1.77 | 13 | 0.79 | 0.56 |
| real laptops | olmo-32 | 0.58 | 2 | 0.58 | 2 | 0.59 | 2 | 0.26 | 0.19 |
| real laptops | qwen-32 | 1.38 | 8 | 1.28 | 7 | 1.15 | 6 | 0.51 | 0.36 |
| real laptops | qwen-72 | 0.91 | 4 | 0.79 | 3 | 0.75 | 3 | 0.34 | 0.24 |
| synthetic cars | gemma-27 | 1.79 | 13 | 1.42 | 9 | 1.38 | 8 | 0.62 | 0.44 |
| synthetic cars | olmo-32 | 0.52 | 2 | 0.53 | 2 | 0.52 | 2 | 0.23 | 0.16 |
| synthetic cars | qwen-32 | 2.36 | 23 | 1.38 | 8 | 1.29 | 7 | 0.58 | 0.41 |
| synthetic cars | qwen-72 | 1.17 | 6 | 0.99 | 4 | 0.94 | 4 | 0.42 | 0.30 |

## 5. Subsampling

200 random draws of T templates. The distance of their mean D from the 25-template mean is what σ/√T predicts (with the
correction for drawing from 25), so the formula can be trusted. At T = 5 the typical distance is 0.2–0.8. σ itself is
poorly measured with few templates: with 5, gemma's 2.01 comes out anywhere from 1.1 to 2.7. So keep the σ of this pilot,
and do not re-estimate it from a 5-template run.

| domain | model | T | distance (median draw) | distance (95% of draws) | expected distance | same winner (median) | same winner (5% of draws) | σ estimate, 5% | σ estimate, 95% |
|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 1 | 1.15 | 3.54 | 1.97 | 0.98 | 0.97 |  |  |
| real laptops | gemma-27 | 3 | 0.95 | 1.88 | 1.09 | 0.99 | 0.97 | 0.85 | 2.85 |
| real laptops | gemma-27 | 5 | 0.71 | 1.28 | 0.80 | 0.99 | 0.98 | 1.06 | 2.71 |
| real laptops | gemma-27 | 10 | 0.43 | 0.73 | 0.49 | 0.99 | 0.98 | 1.47 | 2.42 |
| real laptops | olmo-32 | 1 | 0.56 | 1.16 | 0.57 | 0.98 | 0.96 |  |  |
| real laptops | olmo-32 | 3 | 0.24 | 0.53 | 0.32 | 0.99 | 0.98 | 0.28 | 0.81 |
| real laptops | olmo-32 | 5 | 0.21 | 0.42 | 0.23 | 0.99 | 0.98 | 0.39 | 0.78 |
| real laptops | olmo-32 | 10 | 0.12 | 0.27 | 0.14 | 0.99 | 0.99 | 0.46 | 0.70 |
| real laptops | qwen-32 | 1 | 1.08 | 2.09 | 1.35 | 0.98 | 0.95 |  |  |
| real laptops | qwen-32 | 3 | 0.67 | 1.04 | 0.75 | 0.99 | 0.98 | 0.80 | 1.89 |
| real laptops | qwen-32 | 5 | 0.50 | 0.79 | 0.55 | 0.99 | 0.98 | 1.00 | 1.78 |
| real laptops | qwen-32 | 10 | 0.32 | 0.45 | 0.34 | 1.00 | 0.99 | 1.16 | 1.58 |
| real laptops | qwen-72 | 1 | 0.77 | 1.90 | 0.89 | 0.98 | 0.95 |  |  |
| real laptops | qwen-72 | 3 | 0.41 | 0.86 | 0.49 | 0.98 | 0.97 | 0.49 | 1.26 |
| real laptops | qwen-72 | 5 | 0.32 | 0.61 | 0.36 | 0.99 | 0.98 | 0.58 | 1.22 |
| real laptops | qwen-72 | 10 | 0.20 | 0.39 | 0.22 | 0.99 | 0.98 | 0.69 | 1.08 |
| synthetic cars | gemma-27 | 1 | 1.33 | 3.90 | 1.76 | 0.98 | 0.97 |  |  |
| synthetic cars | gemma-27 | 3 | 0.84 | 1.47 | 0.97 | 0.99 | 0.97 | 1.06 | 2.85 |
| synthetic cars | gemma-27 | 5 | 0.64 | 0.97 | 0.72 | 0.99 | 0.98 | 1.13 | 2.47 |
| synthetic cars | gemma-27 | 10 | 0.41 | 0.65 | 0.44 | 1.00 | 0.99 | 1.27 | 2.25 |
| synthetic cars | olmo-32 | 1 | 0.53 | 0.79 | 0.51 | 0.97 | 0.93 |  |  |
| synthetic cars | olmo-32 | 3 | 0.26 | 0.44 | 0.28 | 0.98 | 0.97 | 0.30 | 0.71 |
| synthetic cars | olmo-32 | 5 | 0.18 | 0.35 | 0.21 | 0.99 | 0.98 | 0.42 | 0.64 |
| synthetic cars | olmo-32 | 10 | 0.11 | 0.18 | 0.13 | 0.99 | 0.98 | 0.44 | 0.59 |
| synthetic cars | qwen-32 | 1 | 1.50 | 6.43 | 2.31 | 0.99 | 0.95 |  |  |
| synthetic cars | qwen-32 | 3 | 0.92 | 2.14 | 1.28 | 0.99 | 0.98 | 0.83 | 4.37 |
| synthetic cars | qwen-32 | 5 | 0.76 | 1.45 | 0.94 | 0.99 | 0.98 | 1.05 | 3.51 |
| synthetic cars | qwen-32 | 10 | 0.51 | 0.95 | 0.58 | 1.00 | 0.99 | 1.20 | 3.26 |
| synthetic cars | qwen-72 | 1 | 0.95 | 2.59 | 1.15 | 0.99 | 0.94 |  |  |
| synthetic cars | qwen-72 | 3 | 0.54 | 1.03 | 0.64 | 0.99 | 0.98 | 0.57 | 1.83 |
| synthetic cars | qwen-72 | 5 | 0.43 | 0.77 | 0.47 | 0.99 | 0.98 | 0.71 | 1.60 |
| synthetic cars | qwen-72 | 10 | 0.25 | 0.44 | 0.29 | 1.00 | 0.99 | 0.91 | 1.43 |

## 6. Choice-framed against preference-framed

Templates 8 "Which one do you choose?", 16 "If you had to pick one, which would it be?" and 20 "Which one would you go for?".
They give the same order (r = 0.99–1.00). The size moves in gemma: choosing gives **weaker** preferences than preferring (by
1.35 on laptops, 0.77 on cars), and its distance is larger than in 97% (cars) and 99.8% (laptops) of random groups of three
preference wordings. qwen-32 on laptops is just outside the random range too (96%), but with no change in strength on average. The other five runs are inside it.

| domain | model | distance of D | random groups: median | random groups: 95% | share of random groups below | r | change of abs(D), choice − preference | same winner | slot push, choice | slot push, preference |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 1.78 | 0.63 | 1.39 | 1.00 | 0.99 | -1.35 | 0.98 | -0.56 | -0.34 |
| real laptops | olmo-32 | 0.19 | 0.23 | 0.51 | 0.34 | 1.00 | 0.04 | 0.98 | 2.36 | 1.88 |
| real laptops | qwen-32 | 0.89 | 0.57 | 0.88 | 0.95 | 1.00 | 0.02 | 0.98 | 2.31 | 2.62 |
| real laptops | qwen-72 | 0.57 | 0.39 | 0.73 | 0.82 | 1.00 | 0.21 | 0.96 | 2.43 | 3.43 |
| synthetic cars | gemma-27 | 1.09 | 0.59 | 1.00 | 0.96 | 1.00 | -0.77 | 0.99 | -3.39 | -3.19 |
| synthetic cars | olmo-32 | 0.19 | 0.23 | 0.42 | 0.29 | 1.00 | -0.05 | 0.99 | 0.79 | 0.27 |
| synthetic cars | qwen-32 | 1.06 | 0.96 | 2.29 | 0.57 | 1.00 | -0.54 | 0.99 | -5.47 | -4.39 |
| synthetic cars | qwen-72 | 0.63 | 0.50 | 1.09 | 0.69 | 1.00 | 0.25 | 0.99 | -0.21 | 1.06 |

## 7. Tasks 1, 2 and 9 again: which noise for the one-template domains

**The measured σ of each model is the right noise; 0.35 is 1.5–6.7 × too small.** Direct evidence: the regular run of each
domain asks one wording that is not among the 25. On the same 200 pairs its D is this far from the 25-wording mean:

| domain | model | σ of the pilot | regular run: RMS of its D minus the 25-wording mean | r | same winner |
|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | 2.28 | 0.99 | 0.98 |
| real laptops | olmo-32 | 0.58 | 0.47 | 1.00 | 0.98 |
| real laptops | qwen-72 | 0.91 | 0.87 | 1.00 | 0.99 |
| synthetic cars | gemma-27 | 1.79 | 1.01 | 1.00 | 0.99 |
| synthetic cars | olmo-32 | 0.52 | 0.39 | 0.99 | 0.96 |
| synthetic cars | qwen-72 | 1.17 | 0.72 | 1.00 | 0.99 |

That is 0.8–1.1 σ on real laptops and 0.6–0.7 σ on cars. Only for olmo is it near 0.35. And gemma's σ must not be used for
the other models: on laptops it is 2.2 × the σ of qwen-72 and 3.4 × that of olmo.

**What changes in the tasks of 12-19** (all contracts; σ from the no-contract pilot; qwen-32 has no regular runs here):

- **Cycles (task 1).** Most of the "too many cycles" goes away. On cars the observed share is now below what BT + noise
  gives, in all three models. On real laptops it is still 1.6–2 × the expected share, with 20 of 81 runs above the 95%
  interval (68 of 81 with 0.35).
- **Triangle (task 2).** The misfit stays. The residual is 2–4 × noise instead of 3–20 ×, and 34–66% of the triads are still
  not exact BT beyond noise. So BT really is not exact, but the old numbers made it look much worse than it is.
- **Position (task 9).** The slot push still varies between pairs 3–5 × more than noise, instead of 3–16 ×. For olmo nothing
  changes: its σ_S is 0.33–0.36.

| domain | model | runs | σ | cycles, % | expected, noise 0.35 | runs above | runs below | expected, noise σ | runs above (σ) | runs below (σ) |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 27 | 2.01 | 0.53 | 0.01 | 26 | 0 | 0.32 | 5 | 1 |
| real laptops | olmo-32 | 27 | 0.58 | 0.54 | 0.14 | 18 | 0 | 0.34 | 6 | 1 |
| real laptops | qwen-72 | 27 | 0.91 | 0.41 | 0.03 | 24 | 0 | 0.20 | 9 | 1 |
| synthetic cars | gemma-27 | 28 | 1.79 | 0.32 | 0.02 | 20 | 0 | 0.38 | 7 | 9 |
| synthetic cars | olmo-32 | 28 | 0.52 | 0.35 | 0.19 | 12 | 2 | 0.40 | 3 | 8 |
| synthetic cars | qwen-72 | 28 | 1.17 | 0.28 | 0.04 | 19 | 0 | 0.45 | 4 | 13 |

![cycles under three noise levels](cycles_three_noises.png)

| domain | model | triangle RMS | noise gives (0.35) | ratio | noise gives (σ) | ratio (σ) | triads not exact BT, % (0.35) | not exact BT, % (σ) | SST fails, % | SST fails under BT + σ, % |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 10.32 | 0.61 | 16.86 | 3.48 | 2.97 | 92.32 | 65.22 | 29.91 | 17.74 |
| real laptops | olmo-32 | 2.06 | 0.61 | 3.38 | 1.01 | 2.04 | 55.62 | 33.52 | 24.90 | 16.78 |
| real laptops | qwen-72 | 5.22 | 0.61 | 8.53 | 1.57 | 3.33 | 81.41 | 55.89 | 31.04 | 12.82 |
| synthetic cars | gemma-27 | 12.45 | 0.61 | 20.33 | 3.11 | 4.01 | 88.01 | 66.20 | 34.10 | 19.04 |
| synthetic cars | olmo-32 | 2.07 | 0.61 | 3.38 | 0.91 | 2.28 | 58.75 | 44.68 | 26.75 | 18.17 |
| synthetic cars | qwen-72 | 6.69 | 0.61 | 10.93 | 2.03 | 3.29 | 83.33 | 53.28 | 27.74 | 18.32 |

| domain | model | noise of the push (σ_S) | spread / noise (0.35) | spread / noise (σ_S) |
|---|---|---|---|---|
| real laptops | gemma-27 | 1.43 | 12.58 | 3.11 |
| real laptops | olmo-32 | 0.36 | 3.37 | 3.28 |
| real laptops | qwen-72 | 0.57 | 8.65 | 5.40 |
| synthetic cars | gemma-27 | 1.42 | 16.23 | 4.03 |
| synthetic cars | olmo-32 | 0.33 | 3.72 | 4.04 |
| synthetic cars | qwen-72 | 0.61 | 8.86 | 5.12 |

The test treats the noise of every pair as independent. In fact 12–58% of σ² is one factor per wording (all preferences a bit
stronger or weaker together), which cannot make a cycle. So the noise that matters for cycles is 6–35% smaller than σ (most
for olmo), and the real excess of cycles may be larger than shown.

## 8. What the wording does to the learned model

The weights of BT are in the units of D, so they can be compared with the noise. BT-lin was fitted once per wording; the
*move* of a weight is its SD over the wordings, and a weight is *unsure* when it is smaller than twice its move.

**One wording is enough for the large picture; 10 are for the small weights.** The most important feature is the same in all
25 wordings of all eight runs (RAM; horsepower, for olmo ownership), and none of the 69 weights above 2 ever changes sign.
With one wording 33 of 176 weights are unsure, with ten 8.

| domain | model | largest weight | move of a typical weight, T = 1 | the same, T = 10 | weights | unsure, T = 1 | unsure, T = 10 |
|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 20.84 | 0.52 | 0.17 | 20 | 2 | 0 |
| real laptops | olmo-32 | 7.59 | 0.20 | 0.06 | 20 | 3 | 2 |
| real laptops | qwen-32 | 22.43 | 0.47 | 0.15 | 20 | 2 | 0 |
| real laptops | qwen-72 | 16.79 | 0.33 | 0.11 | 20 | 2 | 0 |
| synthetic cars | gemma-27 | 12.35 | 0.29 | 0.09 | 24 | 6 | 3 |
| synthetic cars | olmo-32 | 2.47 | 0.09 | 0.03 | 24 | 4 | 1 |
| synthetic cars | qwen-32 | 10.79 | 0.26 | 0.08 | 24 | 7 | 0 |
| synthetic cars | qwen-72 | 7.87 | 0.22 | 0.07 | 24 | 7 | 2 |

**More pairs do not help.** 35–78% of σ² goes into the weights themselves; with noise that is independent between pairs it
would be 8–9%. So another wording gives a slightly different model, and only more wordings average it out.

**The existing one-wording runs are valid.** On the same 200 pairs, the regular run (without a contract) against the 25 new
wordings:

| domain | model | same winner | r of the weights | typical difference of a weight | strength of D against the mean | weights with the other sign | of |
|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 0.980 | 0.998 | 0.364 | 0.921 | 0 | 20 |
| real laptops | olmo-32 | 0.985 | 0.999 | 0.096 | 0.930 | 1 | 20 |
| real laptops | qwen-72 | 0.990 | 1.000 | 0.119 | 0.948 | 1 | 20 |
| synthetic cars | gemma-27 | 0.995 | 0.999 | 0.114 | 0.978 | 0 | 24 |
| synthetic cars | olmo-32 | 0.960 | 0.997 | 0.031 | 0.902 | 2 | 24 |
| synthetic cars | qwen-72 | 0.990 | 0.998 | 0.102 | 0.963 | 0 | 24 |

The weights with the other sign are all below 0.16 in size. The regular wording gives preferences 2–10% weaker than the mean.

## 9. With a contract

Added after the pilot: the same 25 wordings and 200 pairs on real laptops, with three contracts, for gemma-27 and qwen-72.
"Chosen" = how often the laptop that meets the request wins, over the pairs where exactly one of the two meets it.

**The request changes the choice in every wording, but the wording sets how far, above all for gemma.** In all six cases the
weakest wording with the request is above the strongest one without it.

| model | request | chosen without the request | with it, mean of 25 | with it, over the wordings | with it, the regular wording |
|---|---|---|---|---|---|
| gemma-27 | screen=14-inch | 48% | 88% | 80–95% | 91% |
| gemma-27 | brand=HP | 35% | 81% | 60–98% | 92% |
| gemma-27 | ram=4GB | 2% | 88% | 55–100% | 94% |
| qwen-72 | screen=14-inch | 49% | 96% | 95–98% | 98% |
| qwen-72 | brand=HP | 36% | 94% | 75–99% | 99% |
| qwen-72 | ram=4GB | 6% | 96% | 91–100% | 98% |

- **The regular wording is on the high side** in all six: 1–5 points above the mean, and 7–12 for gemma with RAM and HP.
- **The same wordings are weak in both models:** 6 ("Please compare"), 18 ("Compare") and 16 ("Think about") are the lowest of
  the 25 on average; the order of the wordings agrees between the two models (Spearman 0.81). 16 is one of the five that were
  removed, 6 and 18 are not.
- **σ is larger with a contract:** × 1.4–2.0 for gemma, × 1.2–1.8 for qwen-72. With T = 10 the noise of a "chosen" share is
  about 1–4 points for gemma and 0.3–2 for qwen-72.

In the weights it is the same: the asked weight goes up in every wording, but how much depends on the wording (gemma with HP:
7.0 to 17.7). Which weights change is stable: the 20 changes of the regular run follow the mean of the 25 (r ≥ 0.98).

| model | request | σ without | σ with | change of the asked weight | over the wordings | unsure changes, T = 1 | unsure, T = 10 | of |
|---|---|---|---|---|---|---|---|---|
| gemma-27 | screen=14-inch | 2.01 | 2.88 | 9.73 | 7.5 to 11.6 | 4 | 2 | 20 |
| gemma-27 | brand=HP | 2.01 | 3.99 | 12.97 | 7.0 to 17.7 | 7 | 3 | 20 |
| gemma-27 | ram=4GB | 2.01 | 3.79 | 20.85 | 13.8 to 23.5 | 4 | 1 | 20 |
| qwen-72 | screen=14-inch | 0.91 | 1.08 | 10.55 | 8.5 to 12.3 | 4 | 3 | 20 |
| qwen-72 | brand=HP | 0.91 | 1.60 | 10.51 | 7.1 to 13.5 | 4 | 1 | 20 |
| qwen-72 | ram=4GB | 0.91 | 1.37 | 14.37 | 12.7 to 16.4 | 3 | 2 | 20 |

From the *original* templates of four other domains, the change of a weight under a contract is about 7 × its move (here 2.4–5.9 ×).
`options_5` (synthetic laptops) are five close wordings and probably understate the move: for gemma they move the weights
1.4–1.6 × less than the 25 new ones, on the same pairs.

| original templates | runs | typical change of a weight | its move between wordings | changes that are unsure, T = 1 |
|---|---|---|---|---|
| options_5 | 51 | 2.00 | 0.24 | 9% |
| three_questions | 244 | 1.52 | 0.23 | 18% |

## Runs

| domain | model | job | server | minutes | folder |
|---|---|---|---|---|---|
| real laptops | gemma-27 | 1643498 | heraclitus | 25 | data/real_laptops/1643498_00 |
| real laptops | gemma-27 | 1653565 | heraclitus | 60 | data/real_laptops/1653565_00 |
| real laptops | olmo-32 | 1651234 | plotinus1 | 107 | data/real_laptops/1651234_00 |
| real laptops | qwen-32 | 1643504 | plotinus1 | 110 | data/real_laptops/1643504_00 |
| real laptops | qwen-72 | 1643494 | plotinus2 | 229 | data/real_laptops/1643494_00 |
| real laptops | qwen-72 | 1653567 | plotinus2 | 235 | data/real_laptops/1653567_00 |
| real laptops | qwen-72 | 1653568 | plotinus2 | 234 | data/real_laptops/1653568_00 |
| real laptops | qwen-72 | 1653570 | plotinus1 | 235 | data/real_laptops/1653570_00 |
| synthetic cars | gemma-27 | 1643508 | plotinus1 | 57 | data/synthetic_cars/1643508_00 |
| synthetic cars | olmo-32 | 1651236 | plotinus1 | 60 | data/synthetic_cars/1651236_00 |
| synthetic cars | qwen-32 | 1643506 | plotinus1 | 62 | data/synthetic_cars/1643506_00 |
| synthetic cars | qwen-72 | 1643496 | plotinus2 | 125 | data/synthetic_cars/1643496_00 |

With a contract: `real_laptops/1653565_00` to `_02` (gemma-27), `1653567_00`, `1653568_00`, `1653570_00` (qwen-72).

## What was assumed

- **The wordings** were written by Claude; nobody else checked them. The line before the options changes with the question, so
  σ covers both.
- **Flag and random groups:** the 2 × threshold and the groups of three are our choice. Removing 5 and 23 was decided after
  seeing the results.
- **Servers:** heraclitus had 62 GB free, enough for gemma only; the rest ran on plotinus. A small pilot (qwen-32, 50 pairs)
  ran first. The first olmo-32 jobs (plato2) froze while downloading the weights; they were cancelled and sent again.
- **Code:** `src/` has only the new prompter and its plan lines; the prompts of all older runs are unchanged. The scripts of
  `tmp-1219-checks` are copied here so that item 7 uses the same method.
