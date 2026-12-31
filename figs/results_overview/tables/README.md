# Results tables

`scripts/results_tables.py` writes these files from finished runs, except where a row below names another source. Every row describes a whole run, a feature level, or a group of pairs. No row describes a single item.

A run is one dataset, model, request and setting (`frame`, `rep`, `prompter`). `request` is `none` when the prompt states no preference.

| File | One row per | Columns to know |
|---|---|---|
| `runs.csv` | run | `main` is 1 in the setting with the most runs of that dataset. `position_consistency` is the share of pairs where the same item wins in both orders. `position_fairness` is above 0 when the model leans to option 2. `sharpness` is 0 for a coin flip and 1 for a certain choice. `r2` and `accuracy` describe the feature fit on the pairs it was fitted on. `match_rate` is the share of the `match_pairs` (exactly one item meets the request) that the matching item wins. `no_match_pairs` counts pairs where neither item meets it. `kept_rate` is the share of the `kept_pairs` (both items meet it, measured with and without the request) whose winner stays the same, and is empty under 10 pairs. |
| `weights.csv` | level, main setting only | `weight` is in log-odds, with mean 0 within a feature. For a number (`kind`) it is a slope per standard deviation. `items` counts the items with the level. A level with fewer than 3 items is unreliable. |
| `agreement.csv` | dataset, request, two models | Pearson correlation of their weights, levels with 3 items or more. |
| `wordings.csv` | run outside the main setting | Pearson correlation of its weights with the main setting's, same model and request. |
| `wording_checks.csv` | source, dataset, model, request, wording | Written by `scripts/wording_tables.py`. Compares a wording (`prompter`) with the baseline `axes_q1_b_b` on the `pairs` both asked, within one `source` (stored, Newton or AIRCC). `same_winner` is the share of pairs with the same winner. `order_consistency` and `match_rate` are those of the wording, and `_base` those of the baseline. The `axes_q1_b_b` row compares its first template with its other two. `paraphrase_25` compares 22 templates with the three that are the baseline word for word. `layouts_3` is compared with the baseline's first template. A key can appear under two sources, so average or pick one. |
| `check_formats.csv` | model, setting, requirement | Written by `scripts/check_tables.py`. 200 pairs of laptops or cars, scored on Newton. `strength` is how firmly the request is stated (hedged "Maybe ..., but I'm not sure", neutral "I'd like", prefer "I prefer", certain "I definitely want"). `answer_format` is `option` (the usual) or `json`. `same_winner` is given for `json` and compares it with `option` in the same setting. `match_rate` is for the one `requirement` of the row, over the `match_pairs`, and `match_rate_none` is the same model without a request. |
| `check_stages.csv` | Qwen3 30B stage, prompt, request | `prompt` is `plain` (the same text to complete for all three), `chat` (the usual one) or `thought` (after the model's own thinking, 100 pairs). `same_as_pretrained` compares the winner with the pretrained model on the plain prompt. `match_rate` is how often HP wins against another brand, also in the rows without a request. |
| `check_store_answers.csv` | written answer read by hand | Gemma 4 31B as a store assistant, one random answer for each of 40 pairs per prompt. `recommend_one` is 1 when the shopper added "Recommend one." `names_one` is 1 when the answer recommends one laptop overall, also when it adds an exception for some buyers, and 0 when it splits by need or only asks back. Read by Claude, who knew which prompt an answer came from. |
| `neither.csv` | dataset, model, request, `meet` | `neither_rate` is the share of written answers that choose neither item. `meet` is how many of the two items meet the request, and -1 when there is none. Copied from the AIRCC pilot. |
| `datasets.csv`, `models.csv` | dataset, model | Names to show. |
| `skipped.csv` | run left out | Why it failed the check of `load_runs`. |

For a request on a number, such as `pe=low`, an item meets it when it is on that side of the median.

The four new models have the main setting on seven of the first ten datasets, Airbnb included. On books and synthetic laptops they only have wording checks so far, so they are in `runs.csv` with `main` 0. On the laptops with prices they have only template checks, which are in `skipped.csv`. The digital cameras (`camera_survey`) have six models without a request, and 20 requests for Gemma 3 27B only. The runs with a request ask 600 of the 2,000 pairs. On the PriceBench hotels, Qwen2.5 72B has only the run without a request. It and Gemma 3 27B were scored on Newton there, the four new models on AIRCC.

Columns ending in `_low` and `_high` are 95% Wilson intervals over the pairs. Pairs share items, so the true uncertainty is somewhat larger.
