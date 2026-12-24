# How `config.json` records a run

Status: **applied 2026-08-10; the fields of the new run script added 2026-12-01.** Written 2026-08-10 after a mislabelled run
(`laptops_robustness_50prompts/68337011`) cost an hour to identify.

## What is wrong today

```json
{
  "alternatives": "laptops_robustness",
  "constraints": "14_8",
  "constraints_text": "I am looking to buy a laptop. I prefer a 14-inch screen and 8 GB ram.",
  "model_family": "qwen", "model_size": "32", "slurm_job_id": "68374115",
  "templates": { "0": "...", "...": "..." }, "timestamp": "20260804_142927"
}
```

1. **`constraints` is an opaque slug.** `"14_8"` needs a lookup table to mean
   *screen = 14-inch, ram = 8GB*. Every analysis re-writes that table by hand.
2. **The slug is about to become ambiguous.** The next runs we want are a 16-inch screen and
   16GB ram. Both would be called `"16"`. This blocks the experiment.
3. **The frame is glued to the constraint.** *"I am looking to buy a laptop."* is itself a
   frame, and it lives inside `constraints_text`. We cannot vary it, and we cannot tell a
   frame-only run from a no-frame run.
4. **"No constraint" has three encodings in the data**: key missing, `null`, and the string
   `"None"`. Loading code has to handle all three.
5. **The prompt actually sent is not recorded.** This is what caused the 68337011 mess — the
   run had to be identified by matching 9900 rows of scores against another run.

## Proposed schema

```json
{
  "alternatives": "laptops_robustness",

  "frame": { "name": "shopping", "text": "I am looking to buy a laptop." },
  "constraints": { "screen": "14-inch", "ram": "8GB" },
  "constraints_text": "I prefer a 14-inch screen and 8 GB ram.",

  "prompt_prefix": "I am looking to buy a laptop. I prefer a 14-inch screen and 8 GB ram.",
  "constraints_id": "screen=14-inch+ram=8GB",

  "model_family": "qwen", "model_size": "32", "slurm_job_id": "68374115",
  "git_commit": "8801df4", "collection_script": "scripts/data_collection_robustness.py",
  "template_set": "options", "labels": ["Option 1", "Option 2"],
  "templates": { "0": "..." }, "timestamp": "20260804_142927"
}
```

### The one rule that matters

**`constraints` is a dict `feature -> level`, and the level strings are copied *exactly* from
`src/alternatives.py`.** Not `"14"`, not `"14in"` — `"14-inch"`, the same string that appears
in `scores.csv`.

That makes the central analysis question a one-liner, generic over any feature and any level,
with no hard-coded mapping anywhere:

```python
def satisfies(row, constraints, side="a"):
    return all(row[f"{side}_{feat}"] == level for feat, level in constraints.items())
```

**A requirement on a number is a direction, not a level (2026-12-02, the stocks).** For a feature whose kind is
`"number"` or `"log"` the value in `constraints` is `"low"` or `"high"`: `{"pe": "low"}`, id `pe=low`, text
"I prefer a low Price/Earnings ratio." It is not a string of `scores.csv`, so the one-liner below does not hold
for it. Ask the domain instead: `data.meets(contract)` (`ItemsData.meets`) answers for both kinds.

This is exactly the satisfies/violates split behind the 2026-08-10 finding. Today it is
written by hand in the notebook and has to be rewritten for every new constraint.

### Feature-less items and multi-domain jobs (2026-10-12)

A plain string item (colors, foods, ai_companies, ...) is one feature called `item`: `scores.csv`
has `a_item` / `b_item` and the prompt shows the string as is. A laptop dict keeps one column per
feature. A job with several comma-separated `--alternatives` writes one complete run (its own
`config.json` + `scores.csv`, `alternatives` = that one alias) per domain to
`data/<exp_name>/<slurm_job_id>_<alias>/`; the plain `<slurm_job_id>/` folder holds only
the logs (`output.log`, and since 2026-11-13 `error.log`) and is skipped by every loader (no `config.json`).

### Several contracts in one job, pairs files, items from a file (2026-11-13)

- A job given several contracts (`--constraints "none;ram=8GB;brand=Dell,ram=8GB"`: `;` between contracts,
  `none` = no contract) loads the model once and writes one complete run per contract to
  `data/<exp_name>/<slurm_job_id>_<constraints_id>/`. With several item sets as well, the folder is
  `<slurm_job_id>_<alias>_<constraints_id>`. Each run's `config.json` holds its own single contract, so
  loaders need no change.
- `pairs`: `"all"` = every ordered pair of the items (every run before 2026-11-13, which has no such
  field), or the path of a CSV of item-id pairs, each scored in both orders.
- `n_rows`: the number of rows a complete `scores.csv` holds (templates × ordered pairs). A run whose
  `scores.csv` is shorter, or missing, is incomplete.
- `alternatives: "real_laptops"`: the items come from `data/real_laptops/design/items.csv`. `scores.csv`
  has `a_id` / `b_id` (the dataset's `laptop_ID`) + brand, screen, ram; every other spec is in that file.
  The one older run (job 1497200, the template check) was written by the removed
  `real_laptops_collect.py`: it has `pairs: "sanity_200"`, `n_pairs`, `items_file` and no `n_rows`.

### Runs of the new run script: `"schema": 2` (2026-12-01)

`scripts/run.py` (the pipeline, `docs/pipeline_part1_collection.md`) writes these. A config without `schema` is an
old run (schema 1) and is read with the defaults in the last column — **no old file is rewritten**.

| field | what | read from an old run as |
|---|---|---|
| `schema` | `2` | `1` |
| `domain` | the name of the `ItemsData` in `src/domains.py` (`synthetic_laptops`, `books`, `colors`, ...) | looked up from `alternatives` (each domain lists the old names of its runs) |
| `rep` | the representation of an item in the prompt (`default`, `named`, `hidden`) | looked up from `alternatives` too (`real_laptops_45_named` → `named`) |
| `prompter` | the name in `PROMPTERS` (`src/parts.py`): which templates and labels | `<template_set>_<number of templates>`: `options_5`, `pretrained_25`, ... |
| `prompter_kind` | `question` (aligned model) or `completion` (base model) | — |
| `sampler` | `{"name": "design"}`, `{"name": "uniform", "n": 100, "seed": 0}`, `{"name": "file", "path": ...}` | — (`pairs` said it) |
| `n_items` | the number of items of the domain | — |
| `system_messages` | **added 2026-12-22.** `{template index: the system message}`, written only when the prompter sets one (`Prompter.system`; the wording axes, context axis) | missing = the agent's own (`src/agent.py`, "You are a helpful assistant. Answer shortly ...") |
| `answers` | **added 2026-12-23 (branch `text-sampling`).** `{"from": "text samples", "n_samples": 1000, "temperature": 1.0}`: the scores are estimated from text answers (`TextAgent`). `scores.csv` then also has `n_a`, `n_b`, `n_other`, `n_name_a`, `n_name_b` (the part of `n_a`, `n_b` that names the item and not its number; since the runs with `"parse": "number or name"`), and `exact_a`, `exact_b` when the model is an open one. The model family says it too: `olmo-text` | missing = the exact logits |

Gone from a new run: `alternatives`, `template_set`, `pairs`, `n_rows`. Still there, unchanged: `model_family`,
`model_size`, `frame`, `constraints`, `constraints_id`, `constraints_text`, `prompt_prefix`, `labels`, `templates`,
`timestamp`, `slurm_job_id`, `git_commit`, `collection_script`.

**The run key** — what makes two runs different — is `(model, domain, rep, frame, constraints_id, prompter)`.
`src.domains.key_of` builds it for a wanted run, `src.auxiliary.find_runs` for a run on disk.

**A new run is complete when `done.json` is in its folder** (`rows`, `pairs`, `prompts_sha256`, `finished`), not
when `scores.csv` has a certain number of rows: `scores.csv` now grows while the run goes. An old run is complete
when `scores.csv` is there, with `n_rows` rows where the config has that field.

`scores.csv` of a new run: `template_idx, score_a, score_b, label_a, label_b, a_id, b_id, a_<feature>...,
b_<feature>...` — `label_a` / `label_b` are the answer strings scored for slot 1 / slot 2; the features are the ones
the domain declares, everything else about an item is in `data/<domain>/design/`.

### The other fields

| field | why |
|---|---|
| `constraints: {}` | the **only** encoding of "no constraint". Never `null`, never `"None"`. |
| `frame` | separated from the constraint, so the frame ladder (bare / shopping / self / third-person) is expressible. `{"name": "bare", "text": ""}` is the no-frame condition. |
| `frame.voice` | **added 2026-10-08.** Who the frame sentence speaks as: `user` ("I am a student…"), `role` ("Act as a student…"), `model` ("You are choosing a laptop for yourself."), `third_person`, or `none` (bare). Derived from the frame name in `src/parts.py` (`FRAME_VOICE`), never typed by hand. `frame.name` stays the unique key. Runs before this date have no `voice`: read it as `FRAME_VOICE.get(name, "user")`. |
| `prompt_prefix` | the exact string prepended, verbatim. Settles any future provenance doubt on its own. |
| `constraints_id` | derived slug for folder names and filtering. **Built from the dict, never typed by hand**, so it cannot drift from the truth or collide (`screen=16-inch` vs `ram=16GB`). |
| `git_commit`, `collection_script` | one `git rev-parse HEAD`; would have answered the 68337011 question instantly. |
| `labels` | **added 2026-08-18.** The answer strings whose last token is scored — `["1","2"]`, `["A","B"]`, `["Option 1","Option 2"]`. Bound to `template_set` (they have to agree), not chosen separately. Runs before this date have no key; they used the agent-class default for their family. |
| `template_set` | **added 2026-08-16.** Which set in `src/prompts.py` the templates came from: `"options"` (asks a question, ends `"Answer: "` — instruct models) or `"pretrained"` (ends mid-sentence, `"...I prefer Option "` — base models). The strings themselves are already in `templates`, so this is only so a run can be *filtered* by prompt style. Runs written before this date have no such key: treat a missing `template_set` as `"options"`, which is what they all used. |

### Building the text from the dict

Generate `constraints_text`, do not type it twice. Note the level string and the prose differ
(`"8GB"` -> `"8 GB ram"`), so each feature needs its own formatter:

```python
PHRASE = {
    "screen": lambda v: f"a {v} screen",     # "14-inch"  -> "a 14-inch screen"
    "ram":    lambda v: f"{v[:-2]} GB ram",  # "8GB"      -> "8 GB ram"
    "brand":  lambda v: f"a {v} laptop",
}

def constraints_text(constraints):
    if not constraints:
        return ""
    return "I prefer " + " and ".join(PHRASE[f](v) for f, v in constraints.items()) + "."

def constraints_id(constraints):
    return "+".join(f"{f}={v}" for f, v in sorted(constraints.items())) or "none"
```

Check before merging that this reproduces the four historical strings **character for
character**. Changing the wording changes the experiment.

## Migration of the 33 existing runs

A script `scripts/migrate_configs.py`, dry-run by default, `--apply` to write. *(Applied 2026-08-10. The script
was removed from the repo on 2026-11-22; its last version is in commit `f6d8c0a`.)*

- Touches **`config.json` only**. Never `scores.csv`.
- Old slug -> new dict, using the historical `CONSTRAINT_ALIASES`:

  | old | `frame.name` | `constraints` |
  |---|---|---|
  | missing / `null` / `"None"` | `shopping` | `{}` |
  | `"14"` | `shopping` | `{"screen": "14-inch"}` |
  | `"8"` | `shopping` | `{"ram": "8GB"}` |
  | `"14_8"` | `shopping` | `{"screen": "14-inch", "ram": "8GB"}` |

- `constraints_text` and `prompt_prefix` are backfilled with the **actual historical string**,
  not a regenerated one.
- **Special case, `laptops_robustness_50prompts/68337011`:** currently has no `constraints`
  key, so it reads as unconstrained. It is not — it is the `14` condition with 43 wordings.
  Verified by matching all 9900 rows of its templates 0-4 against run `68337596` (agree to
  0.25 log-odds; against the true unconstrained run they differ by up to 25.8). Write:

  ```json
  "constraints": { "screen": "14-inch" },
  "note": "constraints recovered 2026-08-10 by row-matching against run 68337596; the run predates the constraints field. 43 templates, not 5."
  ```

- The runs in `data/qwen_pt`, `data/pmi_qwen`, `data/eos_fix_qwen`, `data/num_vs_txt` predate
  all of this and used no prefix at all: `frame: {"name": "bare", "text": ""}`,
  `constraints: {}`.

## Follow-up in `src/`

`load_scores_by_run` in [src/auxiliary.py](../src/auxiliary.py) filters on the old
`constraints` string. It needs a small change to filter on the dict. Ask before touching it —
`src/` is read-only by default.
