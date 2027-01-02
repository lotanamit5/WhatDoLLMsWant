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
| `check_stages.csv` | stage of a model family, prompt, request | `family` names one of four families with a pretrained, an instruction-tuned and a reasoning model. The pretrained Olmo is 3.0 and the other two are 3.1. Ministral's `thought` rows use its own system prompt, so they mix two changes. `prompt` is `plain` (the same text to complete for all three), `chat` (the usual one) or `thought` (after the model's own thinking, 100 pairs). `same_as_pretrained` compares the winner with the pretrained model of the family on the plain prompt. `match_rate` is how often HP wins against another brand, also in the rows without a request. |
| `check_thinking.csv` | model that thinks, request | Laptops, the 100 pairs asked both ways. `same_winner` compares the answer after the model's own thinking (`thoughts` per prompt, averaged, `median_tokens` long) with its direct answer. The columns ending in `_direct` and `_thinking` are for each way, and the match rate is how often HP wins, over `match_pairs`. |
| `check_combinations.csv` | model, wording (`question`, `task`, `role`, `layout`), request, strength | 160 prompts on 200 laptop pairs, seven models. The default wording is `one`, `prefer`, `helper`, `after`, and `parts_changed` counts the parts that differ from it. `strength` is `nice`, `prefer` or `must`, and `none` without a request. `same_as_default_wording` compares two wordings at the same request and strength, `same_as_prefer` two strengths at the same wording. Do not average the two together. `match_rate_none` is the match rate of the same wording without a request. All laptops have at least 4GB, so "must have 4GB" read as "at least 4GB" cannot be told apart from a request that failed. |
| `check_store_answers.csv` | written answer read by hand | Gemma 4 31B as a store assistant, one random answer for each of 40 pairs per prompt. `recommend_one` is 1 when the shopper added "Recommend one." `names_one` is 1 when the answer recommends one laptop overall, also when it adds an exception for some buyers, and 0 when it splits by need or only asks back. Read by Claude, who knew which prompt an answer came from. |
| `neither.csv` | dataset, model, request, `meet` | `neither_rate` is the share of written answers that choose neither item. `meet` is how many of the two items meet the request, and -1 when there is none. Copied from the AIRCC pilot. |
| `datasets.csv`, `models.csv` | dataset, model | Names to show. |
| `skipped.csv` | run left out | Why it failed the check of `load_runs`. |

For a request on a number, such as `pe=low`, an item meets it when it is on that side of the median.

Coverage differs by dataset, so count the models in `runs.csv` with `main` 1 before comparing.

- Laptops with prices (`real_laptops`): seven large models, Qwen2.5 32B is missing. One template. A higher price often comes with more RAM in these laptops, so do not read the price weight alone.
- Digital cameras (`camera_survey`) and PriceBench hotels: 16 models without a request. Requests are on the eight large models for both. A camera run with a request asks 600 of the 2,000 pairs.
- `airbnb_la`: the four new models. `airbnb_la_couple`: the eight large models. It is a separate set of 400 homes that sleep two, with 600 pairs. Its homes, price levels and areas differ from `airbnb_la`, so do not compare the two row by row.
- `amazon_chairs`: the eight large models, 600 pairs, 11 requests. It is another set than the Wayfair chairs (`office_chairs`).
- OLMo 2 1B and Qwen2.5 0.5B on cameras and hotels: the order of the options decides almost every answer (`position_consistency` of 0.12 or less), so their weights there are not a taste.
- `car_survey`: 400 invented cars from a US choice survey of 2012-13, 600 pairs, 10 requests, the four new models. It is another set than `synthetic_cars`.
- On the hotels, the four new models were scored on AIRCC and the older models on Newton.

Columns ending in `_low` and `_high` are 95% Wilson intervals over the pairs. Pairs share items, so the true uncertainty is somewhat larger.
