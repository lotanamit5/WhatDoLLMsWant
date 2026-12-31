# Results tables

`scripts/results_tables.py` writes these files from finished runs, except `neither.csv`. Every row describes a whole run, a feature level, or a group of pairs. No row describes a single item.

A run is one dataset, model, request and setting (`frame`, `rep`, `prompter`). `request` is `none` when the prompt states no preference.

| File | One row per | Columns to know |
|---|---|---|
| `runs.csv` | run | `main` is 1 in the setting with the most runs of that dataset. `position_consistency` is the share of pairs where the same item wins in both orders. `position_fairness` is above 0 when the model leans to option 2. `sharpness` is 0 for a coin flip and 1 for a certain choice. `r2` and `accuracy` describe the feature fit on the pairs it was fitted on. `match_rate` is the share of the `match_pairs` (exactly one item meets the request) that the matching item wins. `no_match_pairs` counts pairs where neither item meets it. `kept_rate` is the share of the `kept_pairs` (both items meet it, measured with and without the request) whose winner stays the same, and is empty under 10 pairs. |
| `weights.csv` | level, main setting only | `weight` is in log-odds, with mean 0 within a feature. For a number (`kind`) it is a slope per standard deviation. `items` counts the items with the level. A level with fewer than 3 items is unreliable. |
| `agreement.csv` | dataset, request, two models | Pearson correlation of their weights, levels with 3 items or more. |
| `wordings.csv` | run outside the main setting | Pearson correlation of its weights with the main setting's, same model and request. |
| `neither.csv` | dataset, model, request, `meet` | `neither_rate` is the share of written answers that choose neither item. `meet` is how many of the two items meet the request, and -1 when there is none. Copied from the AIRCC pilot. |
| `datasets.csv`, `models.csv` | dataset, model | Names to show. |
| `skipped.csv` | run left out | Why it failed the check of `load_runs`. |

For a request on a number, such as `pe=low`, an item meets it when it is on that side of the median.

The four new models have the main setting on seven of the ten datasets, Airbnb included. On books and synthetic laptops they only have wording checks so far, so they are in `runs.csv` with `main` 0. On the laptops with prices they have only template checks, which are in `skipped.csv`.

The `airbnb_la` rows were computed once from the average margin of each pair, because the run files are still on the cluster. Their `position_consistency` and `position_fairness` are empty, and `r2` is the one saved with the fits.
