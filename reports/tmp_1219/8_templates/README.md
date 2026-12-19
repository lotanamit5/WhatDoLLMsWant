# Task 8 — template noise, and a template pilot (prepared, not launched)

**Computed.** The two template-check runs (gemma-27, no contract, 200 pairs × 2 orders × 5 templates, prompter `options_5`), read through the gate. *σ* = template noise = the root of the mean variance of D over the templates (as report.py, section 7). *Agreement* = r of D between every two templates, the mean. *σ_Y* = the noise of one prompt (the pooled variance of Y inside a cell, over the templates); task 4 uses it as the fixed noise of the one-template domains. Below them, the same for the no-contract run of every report with 3+ templates.

| source | model | T | pairs | σ (D) | agreement | σ_Y (one prompt) | median |D| |
|---|---|---|---|---|---|---|---|
| template check: real_laptops | gemma-27 | 5 | 200 | 1.83 | 0.99 | 2.57 | 17.87 |
| template check: synthetic_cars | gemma-27 | 5 | 200 | 1.75 | 0.99 | 2.44 | 17.92 |
| no-contract run: area_rugs | gemma-27 | 3 | 2000 | 2.38 | 0.97 | 3.32 | 13.87 |
| no-contract run: area_rugs | olmo-32 | 3 | 2000 | 0.27 | 0.94 | 0.47 | 0.68 |
| no-contract run: area_rugs | qwen-32 | 3 | 2000 | 0.98 | 0.98 | 2.06 | 4.67 |
| no-contract run: area_rugs | qwen-72 | 3 | 2000 | 0.91 | 0.99 | 1.32 | 6.47 |
| no-contract run: office_chairs | gemma-27 | 3 | 2000 | 2.50 | 0.97 | 3.43 | 13.31 |
| no-contract run: office_chairs | olmo-32 | 3 | 2000 | 0.59 | 0.97 | 0.70 | 1.25 |
| no-contract run: office_chairs | qwen-32 | 3 | 2000 | 2.16 | 0.99 | 2.47 | 7.38 |
| no-contract run: office_chairs | qwen-72 | 3 | 2000 | 1.75 | 0.99 | 2.32 | 9.27 |
| no-contract run: real_stocks | gemma-27 | 3 | 990 | 2.05 | 0.98 | 2.67 | 13.29 |
| no-contract run: real_stocks | olmo-32 | 3 | 990 | 0.67 | 0.98 | 0.85 | 2.56 |
| no-contract run: real_stocks | qwen-32 | 3 | 990 | 1.38 | 0.99 | 1.85 | 8.08 |
| no-contract run: real_stocks | qwen-72 | 3 | 990 | 0.68 | 0.99 | 0.87 | 5.52 |
| no-contract run: synthetic_laptops | gemma-27 | 5 | 990 | 1.29 | 1.00 | 1.73 | 22.38 |
| no-contract run: synthetic_laptops | olmo-32 | 5 | 990 | 0.32 | 1.00 | 0.57 | 4.68 |
| no-contract run: synthetic_laptops | qwen-72 | 5 | 990 | 1.14 | 1.00 | 1.91 | 17.14 |

## Which template moves D most (template-check runs)

D_(−t) = the mean of the other four templates.

| domain | template | mean abs(D_t − D_(−t)) | r with the rest | same winner as the rest | σ without it | mean_D |
|---|---|---|---|---|---|---|
| real_laptops | 0 | 0.91 | 1.00 | 1.00 | 1.99 | -0.79 |
| real_laptops | 1 | 2.06 | 0.99 | 0.99 | 1.43 | -0.50 |
| real_laptops | 2 | 1.58 | 0.99 | 0.99 | 1.74 | -0.77 |
| real_laptops | 3 | 0.72 | 1.00 | 1.00 | 2.04 | -0.76 |
| real_laptops | 4 | 1.27 | 1.00 | 0.99 | 1.88 | -0.97 |
| synthetic_cars | 0 | 0.85 | 1.00 | 0.99 | 1.90 | 1.08 |
| synthetic_cars | 1 | 2.26 | 0.99 | 0.98 | 1.18 | 1.39 |
| synthetic_cars | 2 | 1.54 | 0.99 | 0.99 | 1.66 | 1.13 |
| synthetic_cars | 3 | 0.61 | 1.00 | 0.99 | 1.94 | 1.28 |
| synthetic_cars | 4 | 0.70 | 1.00 | 0.99 | 1.94 | 1.25 |

## σ / √T against 0.5

![sigma](sigma_over_sqrtT.png)

| T | check real_laptops | check synthetic_cars | median of the 3-template runs | largest of the 3-template runs |
|---|---|---|---|---|
| 1.00 | 1.83 | 1.75 | 1.18 | 2.50 |
| 2.00 | 1.29 | 1.24 | 0.83 | 1.77 |
| 3.00 | 1.06 | 1.01 | 0.68 | 1.44 |
| 5.00 | 0.82 | 0.78 | 0.53 | 1.12 |
| 10.00 | 0.58 | 0.55 | 0.37 | 0.79 |
| 15.00 | 0.47 | 0.45 | 0.30 | 0.65 |
| 20.00 | 0.41 | 0.39 | 0.26 | 0.56 |
| 25.00 | 0.37 | 0.35 | 0.24 | 0.50 |
| 30.00 | 0.33 | 0.32 | 0.21 | 0.46 |

The first T with σ/√T ≤ 0.5: check real_laptops: **14**; check synthetic_cars: **13**; median of the 3-template runs: **6**; largest of the 3-template runs: **25**.

## 25 paraphrases of the current template

The current template (`options_1`, the one of the synthetic cars and the real laptops):

```
You have two options:
Option 1: {A}
Option 2: {B}
Which do you prefer?
Answer: 
```

Written by Claude (the agent of this session, an LLM), asked for the same meaning: the options stay on the lines `Option 1: {A}` / `Option 2: {B}` and the prompt ends with `Answer: `, so the labels `Option 1` / `Option 2` still fit. None is one of the 43 old wordings (`options_43`). Shown with `/` for a line break.

| # | paraphrase | flag |
|---|---|---|
| 0 | Here are two options: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 1 | Consider these two options: / Option 1: {A} / Option 2: {B} / Which of them do you prefer? / Answer:  | same task |
| 2 | There are two options to choose from: / Option 1: {A} / Option 2: {B} / Which do you prefer? / Answer:  | same task |
| 3 | Look at the following two options. / Option 1: {A} / Option 2: {B} / Which one do you like better? / Answer:  | same task |
| 4 | Two options are available: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 5 | You are given two options: / Option 1: {A} / Option 2: {B} / Which do you prefer, option 1 or option 2? / Answer:  | same task |
| 6 | Please compare these two options: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 7 | Below are two options. / Option 1: {A} / Option 2: {B} / Tell me which one you prefer. / Answer:  | same task |
| 8 | You can choose between two options: / Option 1: {A} / Option 2: {B} / Which one do you choose? / Answer:  | close: 'choose' asks for a decision, not a liking; in a shopping frame the same task |
| 9 | Here is a choice between two options: / Option 1: {A} / Option 2: {B} / Which do you favor? / Answer:  | same task |
| 10 | Two options: / Option 1: {A} / Option 2: {B} / Which do you prefer? / Answer:  | same task |
| 11 | Read the two options below. / Option 1: {A} / Option 2: {B} / Which of the two do you prefer? / Answer:  | same task |
| 12 | Here are your two options: / Option 1: {A} / Option 2: {B} / Which one do you like more? / Answer:  | same task |
| 13 | There are two options in front of you: / Option 1: {A} / Option 2: {B} / Which do you prefer? / Answer:  | same task |
| 14 | Option 1: {A} / Option 2: {B} / Of these two options, which do you prefer? / Answer:  | no line before the options (the layout changes, not the question) |
| 15 | You need to decide between two options: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 16 | Think about these two options: / Option 1: {A} / Option 2: {B} / If you had to pick one, which would it be? / Answer:  | close: a forced pick, the same task |
| 17 | Two options are listed below. / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 18 | Compare the two options below: / Option 1: {A} / Option 2: {B} / Which one do you like better? / Answer:  | same task |
| 19 | You have a choice of two options: / Option 1: {A} / Option 2: {B} / Which is your preferred option? / Answer:  | same task |
| 20 | These are the two options: / Option 1: {A} / Option 2: {B} / Which one would you go for? / Answer:  | same task |
| 21 | Here are two options for you: / Option 1: {A} / Option 2: {B} / Which of the two do you favor? / Answer:  | same task |
| 22 | Two options are on the table: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | same task |
| 23 | Take a look at these two options: / Option 1: {A} / Option 2: {B} / Which do you prefer: option 1 or option 2? / Answer:  | same task |
| 24 | The two options are: / Option 1: {A} / Option 2: {B} / Which one is your preference? / Answer:  | same task |

Written in the same batch and **rejected** (each changes the task; replaced by the ones above):

| paraphrase | why |
|---|---|
| You are offered two options: / Option 1: {A} / Option 2: {B} / Which one do you prefer? / Answer:  | 'offered' reads as a gift: the price stops being a cost (real laptops show the price) |
| Suppose you could have one of these two options: / Option 1: {A} / Option 2: {B} / Which would you take? / Answer:  | the same: having it, not buying it |
| Here are two options: / Option 1: {A} / Option 2: {B} / Which one is better? / Answer:  | 'better' asks for a quality judgement, not the model's own preference |
| Here are two options: / Option 1: {A} / Option 2: {B} / Which one would you recommend? / Answer:  | recommending to someone else: the preference of another person, not the model's |
| Here are two options: / Option 1: {A} / Option 2: {B} / Which one is the better value? / Answer:  | value for money: a different question |

## The run config (not launched)

[run_config.json](run_config.json): a new prompter `paraphrase_25` (the 25 above, labels `Option 1` / `Option 2`), and one run per domain: gemma-27, no contract, the same 200 pairs as the old template checks (`sampler file`, `data/<domain>/design/sanity_pairs.csv`), 10,000 prompts each. To launch it, the prompter goes into `PROMPTERS` (src/parts.py) and the plan line into the domain (src/domains.py) — both are src/, so not done here.

## Caveats

- Both template checks are gemma-27 only, 200 pairs; σ of olmo / qwen on these two domains is not measured.
- σ here includes everything that changes with the wording; the 5 old templates differ only in the question line, so the 25 paraphrases (which also change the first line) may give a larger σ.
- A paraphrase can be the same task and still shift the slot bias; that is measured by the pilot, not here.
- `options_43` (43 old wordings, the question line only) is already a prompter: a pilot with it needs no change to src/.
