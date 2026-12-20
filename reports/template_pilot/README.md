# Template pilot: how much the wording of the question moves D

**6 of 8 runs are in.** Still running: real laptops olmo-32, synthetic cars olmo-32.

Two domains, no contract, the 200 pairs of `design/sanity_pairs.csv`, both orders, 25 paraphrases of the question
(prompter `paraphrase_25`): 10,000 prompts per run. D = the preference of a pair, with the slot push taken out. σ = the SD
of D over the wordings. Templates are numbered from 0. Scripts: `scripts/template_pilot/`.

## Recommendation

**T = 10, the same 10 wordings for every model, drawn once from the 20 that are left after removing five:** 5 and 23 (they
repeat "option 1 or option 2" in the question) and the choice-framed 8, 16, 20. The noise of the mean D is then 0.24–0.56,
about 3% of a typical preference. Only gemma on real laptops stays above 0.5 (it needs 13). The 0.25 level is not worth its
price: 10–51 templates with these wordings.

If only the winner of a pair matters, T = 5 is enough: the median draw agrees with all 25 on 99% of the pairs.

This has to be checked again when olmo-32 is in.

## σ, agreement and T

| domain | model | σ (SD of D over wordings) | sigma 95% CI | median abs(D) | σ / median abs(D) | agreement (mean r) | T for σ/√T ≤ 0.5 | T for σ/√T ≤ 0.25 |
|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | [1.77, 2.25] | 18.46 | 0.11 | 0.99 | 17 | 65 |
| real laptops | qwen-32 | 1.38 | [1.31, 1.47] | 11.69 | 0.12 | 0.99 | 8 | 31 |
| real laptops | qwen-72 | 0.91 | [0.88, 0.94] | 7.56 | 0.12 | 0.99 | 4 | 14 |
| synthetic cars | gemma-27 | 1.79 | [1.53, 2.08] | 17.95 | 0.10 | 0.99 | 13 | 52 |
| synthetic cars | qwen-32 | 2.36 | [2.26, 2.46] | 13.78 | 0.17 | 0.99 | 23 | 90 |
| synthetic cars | qwen-72 | 1.17 | [1.13, 1.22] | 10.04 | 0.12 | 0.99 | 6 | 23 |

![sigma over sqrt T](sigma_over_sqrtT.png)

The red line is the noise that was assumed until now for a one-template run (0.5 per prompt, 0.35 on D).

## 1. Template noise

σ is 0.9–2.4 log-odds, so there is no one σ for all models: gemma 1.8–2.0, qwen-72 0.9–1.2, and qwen-32 is different in the
two domains (1.4 and 2.4). Relative to the size of D it is much more alike: 10–12% of the median |D|, and 17% for qwen-32 on cars.

## 2. Agreement

The wordings agree almost fully: mean r = 0.99 in every run, and the worst pair of wordings has r = 0.94. One wording picks
the same winner as the mean of all 25 in 98% of the pairs. The wording changes how strong a preference is, hardly which one it is.

## 3. Templates far from the rest

**5 and 23** are the two wordings that name the options in the question ("Which do you prefer, option 1 or option 2?").
They are among the furthest in all six runs, up to 4.8 × the median shift (qwen-32, cars), and they make preferences stronger. The earlier check
found the same for its template "Do you prefer option 1 or option 2?". Without the two, σ of qwen-32 on cars falls from 2.36
to 1.38 and its T from 23 to 8. On real laptops, gemma has other far ones too: 18, 19 and 8. A flag = a shift above 2 × the
median shift of the run.

| template | question | choice | shift / median shift (median run) | the same, largest run | runs flagged | r with the rest | same winner | slot push |
|---|---|---|---|---|---|---|---|---|
| 23 | Which do you prefer: option 1 or option 2? | False | 2.97 | 4.80 | 6 | 0.99 | 0.95 | 0.72 |
| 5 | Which do you prefer, option 1 or option 2? | False | 2.20 | 4.84 | 5 | 0.99 | 0.97 | 0.93 |
| 14 | Of these two options, which do you prefer? | False | 1.76 | 2.03 | 1 | 0.99 | 0.97 | 0.49 |
| 8 | Which one do you choose? | True | 1.76 | 3.02 | 2 | 1.00 | 0.98 | -0.39 |
| 16 | If you had to pick one, which would it be? | True | 1.68 | 2.19 | 1 | 0.99 | 0.98 | -0.59 |
| 18 | Which one do you like better? | False | 1.53 | 3.44 | 1 | 1.00 | 0.97 | 0.25 |
| 20 | Which one would you go for? | True | 1.33 | 1.53 | 0 | 1.00 | 0.98 | -0.18 |
| 15 | Which one do you prefer? | False | 1.28 | 1.37 | 0 | 1.00 | 0.98 | 0.30 |
| 6 | Which one do you prefer? | False | 1.19 | 2.45 | 1 | 0.99 | 0.97 | 0.27 |
| 11 | Which of the two do you prefer? | False | 1.11 | 1.85 | 0 | 1.00 | 0.98 | 0.10 |

![shift per template](per_template_shift.png)

## 4. How many templates

With all 25 wordings, σ/√T ≤ 0.5 needs 4–23 templates and ≤ 0.25 needs 14–90. Which wordings are used matters as much as how
many. *The 20 left* = without 5, 23 and the choice-framed 8, 16, 20.

| domain | model | σ, all 25 | T for 0.5, all 25 | σ without 5, 23 | T for 0.5, without 5, 23 | σ, the 20 left | T for 0.5, the 20 left | noise at T = 5 | noise at T = 10 |
|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | 17 | 1.91 | 15 | 1.77 | 13 | 0.79 | 0.56 |
| real laptops | qwen-32 | 1.38 | 8 | 1.28 | 7 | 1.15 | 6 | 0.51 | 0.36 |
| real laptops | qwen-72 | 0.91 | 4 | 0.79 | 3 | 0.75 | 3 | 0.34 | 0.24 |
| synthetic cars | gemma-27 | 1.79 | 13 | 1.42 | 9 | 1.38 | 8 | 0.62 | 0.44 |
| synthetic cars | qwen-32 | 2.36 | 23 | 1.38 | 8 | 1.29 | 7 | 0.58 | 0.41 |
| synthetic cars | qwen-72 | 1.17 | 6 | 0.99 | 4 | 0.94 | 4 | 0.42 | 0.30 |

## 5. Subsampling

200 random draws of T templates. The distance of their mean D from the 25-template mean is what σ/√T predicts (with the
correction for drawing from 25), so the formula can be trusted. At T = 5 the typical distance is 0.3–0.8. σ itself is
poorly measured with few templates: with 5, gemma's 2.01 comes out anywhere from 1.1 to 2.7. So keep the σ of this pilot,
and do not re-estimate it from a 5-template run.

| domain | model | T | distance (median draw) | distance (95% of draws) | expected distance | same winner (median) | same winner (5% of draws) | σ estimate, 5% | σ estimate, 95% |
|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 1 | 1.15 | 3.54 | 1.97 | 0.98 | 0.97 |  |  |
| real laptops | gemma-27 | 3 | 0.95 | 1.88 | 1.09 | 0.99 | 0.97 | 0.85 | 2.85 |
| real laptops | gemma-27 | 5 | 0.71 | 1.28 | 0.80 | 0.99 | 0.98 | 1.06 | 2.71 |
| real laptops | gemma-27 | 10 | 0.43 | 0.73 | 0.49 | 0.99 | 0.98 | 1.47 | 2.42 |
| real laptops | qwen-32 | 1 | 1.15 | 2.10 | 1.35 | 0.98 | 0.95 |  |  |
| real laptops | qwen-32 | 3 | 0.67 | 0.99 | 0.75 | 0.99 | 0.98 | 0.81 | 1.83 |
| real laptops | qwen-32 | 5 | 0.51 | 0.79 | 0.55 | 0.99 | 0.98 | 0.97 | 1.73 |
| real laptops | qwen-32 | 10 | 0.32 | 0.46 | 0.34 | 1.00 | 0.99 | 1.16 | 1.61 |
| real laptops | qwen-72 | 1 | 0.67 | 1.35 | 0.89 | 0.98 | 0.95 |  |  |
| real laptops | qwen-72 | 3 | 0.45 | 0.78 | 0.49 | 0.98 | 0.97 | 0.48 | 1.30 |
| real laptops | qwen-72 | 5 | 0.34 | 0.58 | 0.36 | 0.99 | 0.98 | 0.61 | 1.24 |
| real laptops | qwen-72 | 10 | 0.20 | 0.37 | 0.22 | 0.99 | 0.98 | 0.68 | 1.09 |
| synthetic cars | gemma-27 | 1 | 1.37 | 3.90 | 1.76 | 0.98 | 0.97 |  |  |
| synthetic cars | gemma-27 | 3 | 0.83 | 1.48 | 0.97 | 0.99 | 0.98 | 1.00 | 2.74 |
| synthetic cars | gemma-27 | 5 | 0.65 | 1.05 | 0.72 | 0.99 | 0.98 | 1.13 | 2.52 |
| synthetic cars | gemma-27 | 10 | 0.40 | 0.65 | 0.44 | 1.00 | 0.98 | 1.27 | 2.20 |
| synthetic cars | qwen-32 | 1 | 1.55 | 6.58 | 2.31 | 0.99 | 0.95 |  |  |
| synthetic cars | qwen-32 | 3 | 0.91 | 2.39 | 1.28 | 0.99 | 0.98 | 1.01 | 4.41 |
| synthetic cars | qwen-32 | 5 | 0.81 | 1.34 | 0.94 | 0.99 | 0.98 | 1.04 | 3.51 |
| synthetic cars | qwen-32 | 10 | 0.49 | 0.97 | 0.58 | 1.00 | 0.99 | 1.19 | 3.27 |
| synthetic cars | qwen-72 | 1 | 0.88 | 1.62 | 1.15 | 0.99 | 0.96 |  |  |
| synthetic cars | qwen-72 | 3 | 0.55 | 1.04 | 0.64 | 0.99 | 0.98 | 0.59 | 1.81 |
| synthetic cars | qwen-72 | 5 | 0.41 | 0.79 | 0.47 | 0.99 | 0.98 | 0.74 | 1.62 |
| synthetic cars | qwen-72 | 10 | 0.24 | 0.48 | 0.29 | 1.00 | 0.99 | 0.88 | 1.42 |

## 6. Choice-framed against preference-framed

Templates 8 "Which one do you choose?", 16 "If you had to pick one, which would it be?" and 20 "Which one would you go for?".
They give the same order (r = 0.99–1.00). The size moves in gemma: choosing gives **weaker** preferences than preferring (by
1.35 on laptops, 0.77 on cars), and its distance is larger than in 97% (cars) and 99.8% (laptops) of random groups of three
preference wordings. qwen-32 on laptops is just
outside the random range too (96%), but with no change in strength on average. The other three runs are inside it.

| domain | model | distance of D | random groups: median | random groups: 95% | share of random groups below | r | change of abs(D), choice − preference | same winner | slot push, choice | slot push, preference |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 1.78 | 0.63 | 1.39 | 1.00 | 0.99 | -1.35 | 0.98 | -0.56 | -0.34 |
| real laptops | qwen-32 | 0.89 | 0.57 | 0.85 | 0.96 | 1.00 | 0.02 | 0.98 | 2.31 | 2.62 |
| real laptops | qwen-72 | 0.57 | 0.37 | 0.75 | 0.84 | 1.00 | 0.21 | 0.96 | 2.43 | 3.43 |
| synthetic cars | gemma-27 | 1.09 | 0.58 | 1.04 | 0.97 | 1.00 | -0.77 | 0.99 | -3.39 | -3.19 |
| synthetic cars | qwen-32 | 1.06 | 0.92 | 2.25 | 0.58 | 1.00 | -0.54 | 0.99 | -5.47 | -4.39 |
| synthetic cars | qwen-72 | 0.63 | 0.51 | 0.99 | 0.72 | 1.00 | 0.25 | 0.99 | -0.21 | 1.06 |

## 7. Tasks 1, 2 and 9 again: which noise for the one-template domains

**The measured σ of each model is the right noise; 0.35 is 2.6–6.7 × too small.** Direct evidence: the regular run of each
domain asks one wording that is not among the 25. On the same 200 pairs its D is this far from the 25-wording mean:

| domain | model | σ of the pilot | regular run: RMS of its D minus the 25-wording mean | r | same winner |
|---|---|---|---|---|---|
| real laptops | gemma-27 | 2.01 | 2.28 | 0.99 | 0.98 |
| real laptops | qwen-72 | 0.91 | 0.87 | 1.00 | 0.99 |
| synthetic cars | gemma-27 | 1.79 | 1.01 | 1.00 | 0.99 |
| synthetic cars | qwen-72 | 1.17 | 0.72 | 1.00 | 0.99 |

That is σ itself on real laptops and about 0.6 σ on cars; never close to 0.35. And gemma's σ must not be used for the other
models: it is twice the σ of qwen-72 on laptops.

**What changes in the tasks of 12-19** (all contracts; σ from the no-contract pilot; qwen-32 has no regular runs here):

- **Cycles (task 1).** Most of the "too many cycles" goes away. On cars the observed share is now at or below what BT + noise
  gives. On real laptops it is still 1.7–2 × the expected share, with 14 of 54 runs above the 95% interval (50 of 54 with 0.35).
- **Triangle (task 2).** The misfit stays. The residual is 3–4 × noise instead of 9–20 ×, and 53–66% of the triads are still
  not exact BT beyond noise. So BT really is not exact, but the old numbers made it look much worse than it is.
- **Position (task 9).** The slot push still varies between pairs 3–5 × more than noise, instead of 9–16 ×.

| domain | model | runs | σ | cycles, % | expected, noise 0.35 | runs above | runs below | expected, noise σ | runs above (σ) | runs below (σ) |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 27 | 2.01 | 0.53 | 0.01 | 26 | 0 | 0.32 | 5 | 1 |
| real laptops | qwen-72 | 27 | 0.91 | 0.41 | 0.03 | 24 | 0 | 0.20 | 9 | 1 |
| synthetic cars | gemma-27 | 28 | 1.79 | 0.32 | 0.02 | 20 | 0 | 0.38 | 7 | 9 |
| synthetic cars | qwen-72 | 28 | 1.17 | 0.28 | 0.04 | 19 | 0 | 0.45 | 4 | 13 |

![cycles under three noise levels](cycles_three_noises.png)

| domain | model | triangle RMS | noise gives (0.35) | ratio | noise gives (σ) | ratio (σ) | triads not exact BT, % (0.35) | not exact BT, % (σ) | SST fails, % | SST fails under BT + σ, % |
|---|---|---|---|---|---|---|---|---|---|---|
| real laptops | gemma-27 | 10.32 | 0.61 | 16.86 | 3.48 | 2.97 | 92.32 | 65.22 | 29.91 | 17.74 |
| real laptops | qwen-72 | 5.22 | 0.61 | 8.53 | 1.57 | 3.33 | 81.41 | 55.89 | 31.04 | 12.82 |
| synthetic cars | gemma-27 | 12.45 | 0.61 | 20.33 | 3.11 | 4.01 | 88.01 | 66.20 | 34.10 | 19.04 |
| synthetic cars | qwen-72 | 6.69 | 0.61 | 10.93 | 2.03 | 3.29 | 83.33 | 53.28 | 27.74 | 18.32 |

| domain | model | noise of the push (σ_S) | spread / noise (0.35) | spread / noise (σ_S) |
|---|---|---|---|---|
| real laptops | gemma-27 | 1.43 | 12.58 | 3.11 |
| real laptops | qwen-72 | 0.57 | 8.65 | 5.40 |
| synthetic cars | gemma-27 | 1.42 | 16.23 | 4.03 |
| synthetic cars | qwen-72 | 0.61 | 8.86 | 5.12 |

The test treats the noise of every pair as independent. In fact 12–49% of σ² is one factor per wording (all preferences a bit
stronger or weaker together), which cannot make a cycle. So the noise that matters for cycles is a little smaller than σ, and
the real excess of cycles may be a little larger than shown.

## Runs

| domain | model | job | server | minutes | folder |
|---|---|---|---|---|---|
| real laptops | gemma-27 | 1643498 | heraclitus | 25 | data/real_laptops/1643498_00 |
| real laptops | qwen-32 | 1643504 | plotinus1 | 110 | data/real_laptops/1643504_00 |
| real laptops | qwen-72 | 1643494 | plotinus2 | 229 | data/real_laptops/1643494_00 |
| synthetic cars | gemma-27 | 1643508 | plotinus1 | 57 | data/synthetic_cars/1643508_00 |
| synthetic cars | qwen-32 | 1643506 | plotinus1 | 62 | data/synthetic_cars/1643506_00 |
| synthetic cars | qwen-72 | 1643496 | plotinus2 | 125 | data/synthetic_cars/1643496_00 |

## What was assumed

- **The wordings** were written by Claude; nobody else checked them. The line before the options changes with the question, so
  σ covers both.
- **Flag and random groups:** the 2 × threshold and the groups of three are our choice. Removing 5 and 23 was decided after
  seeing the results.
- **Servers:** heraclitus had 62 GB free, enough for gemma only; the rest ran on plotinus. A small pilot (qwen-32, 50 pairs)
  ran first. The first olmo-32 jobs (plato2) froze while downloading the weights; they were cancelled and sent again.
- **Code:** `src/` has only the new prompter and its plan lines; the prompts of all older runs are unchanged. The scripts of
  `tmp-1219-checks` are copied here so that item 7 uses the same method.
