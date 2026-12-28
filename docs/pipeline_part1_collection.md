# Pipeline, part 1 — from a domain to data: the decisions so far

What was decided about **eliciting the answers from the models and saving the data**. Part 2 (metrics, preference
models, the report) is in [pipeline_part2_reports.md](pipeline_part2_reports.md).

How to use this file: it is the reference for "what did we decide" and "how is it built". Rewrite it in place when
something changes (and say why in `docs/progress.md`). The standing rules are in `CLAUDE.md`, section
"The pipeline: one of everything"; this file is the detail behind them.

---

## 1. The goal

- One pipeline for every domain and every model: **define the domain → list the missing runs → launch → check**
  (→ report, part 2).
- A new domain needs **one piece of code: its `ItemsData`**. Nothing else is written per domain.
- Research code: it changes all the time. **Flexible and easy to run beats production grade** (Lotan, 11-22).
- Built in the light of the 2026-11-18 whiteboard with Nir. Its "Setup" line is this part: preference space,
  representations (reps), pairs, templates. "Repetitions" is no longer relevant (it was for closed models).

## 2. The run script and its four parts (agreed 11-22 / 11-23)

One fixed run script. What differs between runs goes into a part.

| Part | What it decides | Agreed details |
|---|---|---|
| `ItemsData` | the item table, the kind of every feature, "does this item meet the contract" | Kinds: category / ordered / tag / number (a continuous value, new with `real_stocks`, 12-01) / log (a number the preference model takes in log); a domain with no features is "full". `build()` makes the items once (generate, or pull from Kaggle and sample) and freezes them in `data/<domain>/design/`. A run only reads the frozen table — GPU servers need no internet, and items cannot drift. Old item lists (`src/alternatives.py`) are wrapped, not rewritten. |
| `Prompter` | pair + contract → the prompt and the two scored answer labels | Owns everything about showing: the item's representation (**rep**), the frame, the contract wording, the question template, the order of the pair, the labels and their order (1/2, A/B). **Both orders belong here, not to the sampler**, so that slot and answer token can be separated. Two kinds: question (aligned models), completion (base models). |
| `Sampler` | which unordered pairs to measure next, and when to stop | Returns a batch of pairs, not one pair. First versions: all pairs, pairs from a file, uniform. A stopping rule comes last, after a simulation on existing full runs. Policies named on the whiteboard: unif, weighted, K-limit. |
| `Agent` | the model and how an answer is scored | `src/agent.py`, unchanged. |

- These four are the only class families of the project. No fifth, no layers inside them.
- The **rep** is a dimension of the experiment, like model and domain: the same item can be run in several reps
  (the whiteboard: full / feature-synt / feature-real / tags / combi; "combi" = name + features).
  Today `real_laptops_45_named` and `_hidden` are two reps of one item set that were stored as two domains.
- The contract wording ("I prefer" against "I must") is a Prompter choice too. Not built; not to be blocked.
- **Contracts only grow.** A track is one line: a name and its ordered requirements; its steps are derived.
  Adding a track later runs only what is missing.

## 3. The data a run writes

Old runs (everything up to the new script) keep the contract described in `CLAUDE.md`. New runs:

| What | Decision | When |
|---|---|---|
| Folder | `data/<domain>/<run folder>/` with `config.json` and `scores.csv`. Another folder name is allowed for pilots. | 11-23 |
| `scores.csv` | **written as the run goes** — a job that dies keeps what it measured. Rows are pushed to the disk every 30 seconds (since 12-01; before that only when a batch of 200 pairs ended, which on a slow server was 15–40 minutes). | 11-22 |
| The configs of a job | a job writes the folder and `config.json` of **every** one of its runs when it starts, before it scores the first. So a run that waits its turn inside a running job is seen in `data/` and is not sent twice. | 12-01 |
| Complete run | marked by an **end marker**, not by a row count (a sampler that decides when to stop does not know the count). | 11-22 |
| Rows | features, not text. One row per prompt; new columns for the label of each side. | 11-22 |
| Stored scores | **log-probabilities, never above 0.** No PMI. (The constant was taken out of 64 old runs on 11-28; the nine qwen-0.5 laptop runs that still had it were collected again with the pipeline and deleted on 12-01; two old runs in `data/num_vs_txt` still have it.) | 08-12, 11-28 |
| What is scored | **the last token of each answer label only** (Lotan, 12-01): with the labels `Option 1` / `Option 2` the model is given "Option " and the score is the log-probability of the digit that follows. The two scores of a prompt come from one next-token distribution. Not measured: the chance of any other answer. **Rule for a new Prompter: its two labels are the same text except for the last token** (1 / 2, A / B). Scores come from a bfloat16 model: steps of 1/8 far from 0, and the same prompt on another kind of GPU moves by a step or two (D of a pair by up to about 0.5). That is kept — it is the resolution of the measurement. | 12-01 |
| **Run key** | **model, domain, rep, frame, contract, prompter.** The sampler is not in the key. Every loader keys on the whole key. | 11-23 |
| Old runs | read with defaults for the new fields (rep `default`, labels 1/2). **No old file is rewritten.** | 11-23 |
| New `config.json` field | needs a default for reading old runs. | 11-23 |

**Templates** (Lotan, 11-23): every plan uses **three question templates**, as different as possible while still
coherent, with the same answer labels (`Option 1` / `Option 2`). Template agreement is measured on them.

```
T1 (the one used so far):   You have two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: 
T2 (the question first):    Which of these two would you choose?\nOption 1: {A}\nOption 2: {B}\nAnswer: 
T3 (an instruction):        Here are two alternatives.\nOption 1: {A}\nOption 2: {B}\nPick the one you like better.\nAnswer: 
```

The frame sentence and the contract sentence are one line before the template, the same in all three:
`I am looking to buy a car. I prefer a BMW car and an automatic transmission.`
(Until now the main runs used T1 only — the cars and the real laptops — or the first 5 of 43 wordings of T1's layout.)

**Do not break what was measured:**
- A change to the run script or to an existing Prompter must leave the prompts of existing domains the same,
  character for character. A prompt that is *meant* to change is a new Prompter name — so a new run key.
- A frozen design is written once. Contracts may be added; items and contracts are never changed, reordered or renumbered.

## 4. Stage 2 — the list of runs (agreed 11-23)

**"What we want, minus what exists."**

- A **plan** per domain names the reps, the models and the contracts (`contracts='all'` = everything the domain
  defines). It sits next to the domain's `ItemsData`, so the launcher and the report read it from one place.
- The plan is expanded to run keys. Each is marked from `data/`:

  | State | Meaning |
  |---|---|
  | done | the end marker is there (and, since 12-01, the run passes the run check) |
  | broken | complete, but it fails the run check (say, the PMI constant). Sent again only with `--retry` |
  | running | no end marker; the run's files, or the log of its job, were written in the last 10 minutes |
  | stopped | no end marker, nothing written for more than ten minutes |
  | missing | no folder |

- **A job still waiting in the SLURM queue has no folder yet** (folders are written when the job starts), so its runs
  show as *missing*, and a second `launch.py` would send them again. Before a second launch, look at `squeue -u $USER`
  and leave out what is queued (`--contracts` / `--models`). Seen on 12-02, night: round 2 was queued behind round 1.
- Only missing runs are sent. A **stopped run is sent again only with `--retry`** — it may still be running.
  Pairs are added to a finished run only with `--extend`, into a second folder under the same key.
- **Jobs are never written by hand.** `scripts/slurms.sh` leaves git (its content would depend on the state of
  `data/`); what was sent is recorded in `launch_log.tsv`. The 375 comment lines of old batches in `create_slurms.py` go.
- Stage 2 knows nothing about servers. It hands a list of runs to the run manager.

## 5. Stage 3 — the run manager (Lotan, 11-23)

- **A separate, replaceable piece.** It gets the list of missing runs and decides where and how: which server, how
  many runs share one model load, how many jobs at once. It is the only code that knows about SLURM, servers, GPUs
  and disks, and it knows nothing about domains, prompts or analysis.
- The only thing a manager ever executes: **one model + a list of runs** (one model load), through the run script.
- One file per infrastructure with one function, `launch(runs, mode)`. `newton.py` now; a cloud later = another file.
- **Default: take the whole server** — the lab may stop `public` jobs for its own ("golden ticket").
  `free` = free GPUs only (the opt-in). `dry` = print the plan and whose jobs would be removed, send nothing.
- **Split rule:** split a model's runs into parallel jobs as far as GPUs and disk allow, but keep about half an
  hour of scoring per job, so loading does not eat the gain.
- **One model, one server, one copy on disk** (Lotan's idea): all jobs of a model sit on one server and share one
  download (cache named by the model, not the job; deleted by a last small job). GPU memory cannot be shared
  between jobs — only runs inside one job share a loaded model.
  **Not tested yet: it needs two overlapping jobs on one cache before it is trusted.**
- Job facts (server, speed, exit code, why a job died) belong to the manager, not to the run check.
- **A second manager since 12-23: `diogenes.py`**, the lab workstation (1 GPU of 96 GB, no SLURM). Run it there:
  `python scripts/launch.py <domain> dry --server diogenes`, then without `dry`. One model at a time, the longest first,
  in a background script that goes on after the terminal closes; a second launch waits for the first, and a busy GPU
  is waited for - nobody's program is stopped. Models up to 32B fit; qwen-72 is refused. `launch.py` picks the manager by
  `--server`. There is no git on diogenes, so `git_commit` is null in the runs made there.

Server facts the manager has to know (2026-11-13):

| Server | GPUs | Notes |
|---|---|---|
| heraclitus | 8 × 96 GB | the fast one. Model caches go to `/tmp` = the root disk, 444 GB: keep the caches under 340 GB. `/data` (3.5 TB) is root-only. |
| plato1, plato2 | 16 × 16 GB (A4000) | 128 CPUs each |
| plotinus1, plotinus2 | 16 × 24 GB (L4) | the only old servers that hold qwen-72; it ran 1.3 prompts/s there |

- Cluster `newton`, partition and account `bml`. Jobs are sent from the newton login, not from the VS Code machine
  (that one is another cluster). `SLURM_TMPDIR` is not set: job scratch is `/tmp`.
- A `bml` job that does not fit in the free GPUs **or CPUs** removes `public` jobs at once.
- Never put model caches in `/dev/shm`: they are deleted when any job of the user ends on the node.
- Measured on heraclitus: gemma-27 14.8 prompts/s (1 GPU), olmo-32 13.3 (1 GPU), qwen-72 7.0 (2 GPUs). More GPUs
  do not make a job faster. Cache sizes: qwen-72 139 GB, olmo-32 65 GB, gemma-27 55 GB.
- **The speed depends on the length of the prompt.** The stock prompts (two blocks of 11 lines) on plotinus, per
  job: qwen-72 0.5 prompts/s (8 GPUs), gemma-27 1.3 (3), olmo-32 1.1 (4), qwen-32 1.2 (4) — a run of 5,940 prompts
  takes 3.3 h for qwen-72 and about 1.4 h for the others. The manager's time estimate uses the heraclitus speeds of
  the short prompts and is about 10 times too low here; `--min-minutes 10` gave the split that was wanted.
- **The disks, checked 2026-12-02** (`srun -w <server> -c 1 df -h /tmp`, no GPU): heraclitus has **70 GB free** of
  444 (not in `/tmp`, and not ours) — qwen-72 (139 GB) cannot load there now. Free: plato1 218 GB, plato2 1.2 TB,
  plotinus1 270 GB, plotinus2 1.7 TB. **3.4 TB of the full space is our own old model caches** (`/tmp/hf_<job id>`
  of the old pipeline, which never deleted them): plato1 1.4 TB, plotinus1 1.5 TB, plato2 451 GB, plotinus2 96 GB.
  Not deleted yet — waits for Lotan's word.
- The conda env `whatdo-llms-want` is shared and live: every job activates it. Do not change it in place.

## 6. Stage 4 — the run check (agreed 11-23)

- **One** `scripts/check_runs.py <domain>` for every domain. Features, items and contracts come from the `ItemsData`.
- **Structure, pass / fail:** end marker, no missing score, every pair in every Prompter variant, items equal to
  the frozen table (a feature value missing on both sides is equal: `real_stocks` has two profiles with no P/E;
  12-01), one complete run per key.
- **Sanity, numbers only:** saturated rows, slot-1 share, compliance against the same pairs with no contract.
- **The check is the gate of the report:** the report loads runs through the same function.
- The check looks at `data/` only.

## 7. Rules for using it

- **No copies.** Never copy the run script, the launcher, the check or the report into a `<domain>_*.py` version.
  If a domain needs something different, add a part or an option and keep the default as it was.
- When new code replaces old code, delete the old code in the same commit.
- **The user launches the jobs.** Nothing is launched from a Claude session without an explicit request.
- Test a new launch setup with at least two overlapping jobs, one of them ending while another loads; send one job
  first, see it reach scoring, then send the rest.

## 8. What is built (2026-12-01)

Stages 1–4 exist as code, and the pilot launch passed on 2026-12-01 (section 11).

| File | What it is |
|---|---|
| `src/parts.py` | `ItemsData` (base), `Prompter` and the named prompters (`PROMPTERS`), the frames (`FRAMES`), the samplers (`DesignPairs`, `PairsFile`, `Uniform`). Since 12-22 a prompter may set the system message per template (`Prompter.system`; None = the agent's own); `AxesPrompter` (`axes_q<q>_<s>_<x>`) is the wording axes (progress 12-22) |
| `src/domains.py` | one `ItemsData` per domain, with its `plan`; `DOMAINS`; `expand()` (plan → wanted runs); `key_of()` (the run key) |
| `scripts/run.py` | **the run script**: one model load, a list of runs. `--dry` prints the prompts and loads nothing |
| `src/auxiliary.py` (new part) | `find_runs` (what is in `data/`), `run_status` (the plan against it), `load_run`, `check_run`, **`load_runs` = the gate** |
| `scripts/check_runs.py` | the run check, for every domain |
| `scripts/launch.py` | the plan minus what exists → the run manager |
| `scripts/managers/newton.py` | the run manager: `launch(runs, mode)` |
| `scripts/managers/diogenes.py` | the run manager of the lab workstation, the same function (12-23) |
| `src/agent.py`, `TextAgent` | 12-23, POC on the branch `text-sampling`: a model that gives only text (a closed model). It asks a prompt n times and keeps the counts (`n_a`, `n_b`, `n_other`); `score_a`, `score_b` are the logits estimated from them. **Since 12-28 the models are fitted on the counts, not on these logits** (part 2, section 2); the collection did not change. 1 to 10 answers per prompt are enough for that fit; `n_samples` is still 1000, the test of the method. A new closed model writes one method, `sample()`. `HFTextAgent` = an open model asked the same way, with the exact logits beside (`olmo-text-32`; `olmo-text-t2-32` = at temperature 2) |
| `scripts/job.sh` | the SLURM job the manager sends (environment, logs, model cache) → `scripts/run.py` |

The domains defined, and their old runs as the new code reads them (all prompts rebuilt and compared):

| Domain | Items | Contracts | Old runs found | Pass the gate |
|---|---|---|---|---|
| `synthetic_cars` | 120 | 28 | 84 | 84 |
| `real_laptops` | 60 | 27 | 81 | 81 |
| `real_laptops_45` (reps `named`, `hidden`) | 45 | 1 | 6 | 6 |
| `real_laptops_54` (added 12-22 for the wording axes: the line shows exactly the 7 fitted features, as families; progress 12-22) | 54 | 3 | — | — |
| `real_stocks` (rep `named`; added 12-01, its runs are new ones) | 45 | 1 | 4 | 4 |
| `synthetic_laptops` | 45 | 19 | 195 | 191 (4 are not complete). On 12-01 the nine qwen-0.5 runs with the PMI constant were collected again (`data/synthetic_laptops/`) and the old ones deleted. |
| `books` | 48 | 5 | 20 | 20 |
| `office_chairs` (Wayfair WANDS, 6 categorical features; added 12-08, its runs are new ones (12-09); 2,000 of 12,246 pairs, `uniform`) | 157 | 19 | 76 | 76 |
| `area_rugs` (Wayfair WANDS, 5 categorical features; added 12-12; 2,000 of 65,703 pairs, `uniform`; `_wands()` reads WANDS for both) | 363 | 19 | 104 | 104 |
| the 10 simple lists (`colors`, `foods`, ...) | 5–12 | 1 | 24 each | 24 each |

A run of the new script writes:

```
data/<domain>/<job id>_<k>/
    config.json    "schema": 2, model_family, model_size, domain, rep, frame, constraints, constraints_id,
                   prompt_prefix, prompter, prompter_kind, labels, templates, sampler, n_items, ...
    scores.csv     template_idx, score_a, score_b, label_a, label_b, a_id, b_id, a_<feature>..., b_<feature>...
    done.json      THE END MARKER: rows, pairs, prompts_sha256 (a hash of every prompt asked), finished
data/<domain>/<job id>/output.log, error.log      the job's log
data/<domain>/launch_log.tsv                      what was sent
```

## 9. How to use it

Everything from the repo root, with `~/miniconda3/envs/whatdo-llms-want/bin/python`. Launching: on the newton login node.

| I want to | Command |
|---|---|
| see what a domain has and what is missing | `python scripts/check_runs.py <domain>` |
| see the jobs that would be sent | `python scripts/launch.py <domain> dry` |
| send what is missing (the whole server is ours) | `python scripts/launch.py <domain>` |
| send, without removing anybody's job | `python scripts/launch.py <domain> free` |
| send again runs that started and stopped | add `--retry` |
| a pilot in its own folder, few pairs | add `--out <name> --sample 100` (and `--models qwen-32`) |
| measure chosen pairs, next to a run that exists | add `--out <domain>_<what> --pairs <folder>`: `<folder>/<contract id>.csv` holds two columns of item ids; a contract with no file is not sent |
| only some contracts; or one model on two servers | add `--contracts pe=low,pe=high` (half of the contracts in each call, each with its `--server`) |
| check a pilot | `python scripts/check_runs.py <domain> --out <name>` |
| see the prompts of a domain's plan | `python scripts/run.py --model qwen-72 --plan <domain> --dry` |
| want more runs | edit the `plan` of the domain in `src/domains.py`, then `launch.py <domain> dry` |
| add a domain | one `ItemsData` class in `src/domains.py` (its docstring says what to give it), add it to `DOMAINS` |
| load runs for analysis | `runs, table = src.auxiliary.load_runs(DOMAINS["<domain>"], model="qwen-72")` → `{run key: {cfg, d, Mt, D}}` |

A plan is a list of blocks; a block is `dict(models=[...], reps=[...], frames=[...], prompters=[...], contracts="all" | [...])`.
Left out: `reps` = `["default"]`, `frames` = the domain's frame, `prompters` = `["three_questions"]`.

### Adding a domain, step by step

Checked on 2026-12-01 with exactly this example (on a scratch copy; `phones` is not in the repo).

**1. Write the class** in `src/domains.py` and add `Phones()` to the list in `DOMAINS`. Nothing else is edited.

```python
class Phones(ItemsData):
    """24 synthetic phones: the full grid of 4 brands x 3 storage sizes x 2 colors."""
    name = "phones"                                    # runs go to data/phones/
    features = dict(brand="category", storage="ordered", color="category")     # kinds: category / ordered / tag
    order = {"storage": ["64GB", "128GB", "256GB"]}    # the levels of an ordered feature, low to high
    frames = {"phone_shopping": "I am looking to buy a phone."}                # the domain's own opening sentence
    frame = "phone_shopping"
    reps = {"default": lambda r: f"{r['brand']} phone, {r['storage']}, {r['color']}"}   # the line the model sees
    phrases = {                                        # "I prefer a Samsung phone and 64GB of storage."
        "brand": lambda v: f"a {v} phone",
        "storage": lambda v: f"{v} of storage",
        "color": lambda v: f"a {v} color",
    }
    singles = ["brand=Samsung", "storage=64GB", "color=black"]                 # contracts with one requirement
    tracks = {"small_samsung": ["brand=Samsung", "storage=64GB"]}              # each step of 2+ requirements is a contract
    plan = [dict(models=["qwen-7", "gemma-4"], contracts="all")]               # prompter: three_questions by default

    def build(self):                                   # makes the item table ONCE: id + the feature columns
        rows = [dict(brand=b, storage=s, color=c) for b in ["Apple", "Samsung", "Google", "Xiaomi"]
                for s in self.order["storage"] for c in ["black", "white"]]
        d = pd.DataFrame(rows)
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))
```

- Levels are the exact strings of the table; a contract is written with them (`"storage=64GB"`).
- A real data set: `build()` downloads and samples, and still writes `design/items.csv` once. Extra columns
  (a name, a price) may sit in the table; only `features` go to `scores.csv`.
- A tag feature has the levels `yes` / `no` and its contract is `<tag>=yes` (see `Books`).
- A domain with no features: see `SimpleList`.

**2. Freeze the items** (once; it refuses to overwrite):
`python -c "from src.domains import DOMAINS; DOMAINS['phones'].build()"`

**3. Read the prompts** before any GPU is used — one pair per run, in every template:
`python scripts/run.py --model qwen-7 --plan phones --dry`

**4. A pilot**, in its own folder, few pairs. On the newton login node:

```
python scripts/launch.py phones dry  --out phones_pilot --sample 50      # the plan, and what runs on the server
python scripts/launch.py phones free --out phones_pilot --sample 50      # send; `--server plotinus2` for another server
python scripts/check_runs.py phones --out phones_pilot                   # when the jobs have ended
```

While they run: `tail -F data/phones_pilot/<job id>/output.log`, and `squeue -u $USER` on the login node.
A folder made on the login node can take a minute to show on another machine (`ls data/` refreshes it).

**5. The real runs:** `python scripts/launch.py phones dry`, then without `dry`; then `python scripts/check_runs.py phones`.

**6. Use the data:** `runs, table = src.auxiliary.load_runs(DOMAINS["phones"])` gives `{run key: {cfg, d, Mt, D}}` for
the runs that pass the gate. `scripts/report.py` does **not** run on a new domain yet (part 2).

## 10. Choices I made while building — not agreed, change freely

- **Names of the prompters.** An old run is read as `<template_set>_<number of templates>`: `options_1` (cars, real
  laptops), `options_5` (synthetic laptops, books, real laptops 45), `options_43` (simple lists), `pretrained_5`,
  `pretrained_25` (base models). The three agreed templates are `three_questions`, the default of a new plan.
  **The plans of the old domains still name their old prompter**, so nothing is "missing" today. Moving a domain
  to the three templates is a new key = every run again: Lotan's call.
- **Base models have no three-template set.** Only `pretrained_5` / `pretrained_25` exist.
- **The end marker is the file `done.json`**; `"schema": 2` in `config.json` tells a new run from an old one.
- **Run folders are `<job id>_<k>`** (k = the run's place in the job). The contract is not in the folder name any more;
  `config.json` says what a folder is, as before.
- **`scores.csv` of a new run** has `a_id` / `b_id` and the feature columns only (books: the tags, not title /
  author / year — those are in `design/items.csv`), plus `label_a` / `label_b`.
- **Item tables frozen for the domains that had none:** `data/synthetic_laptops/design/items.csv`,
  `data/books/design/items.csv`, `data/simple_domains/design/<list>.csv` (ids 1..N in the old list order).
- **Synthetic laptops:** the domain is `synthetic_laptops`; new runs go to `data/synthetic_laptops/`; its old runs
  are read from the eight `data/laptops_*` folders. Its 19 contracts are the ones that were run, written as
  8 singles + 7 "tracks". Its plan is the 8 contracts all 12 aligned models have, everything for qwen-32, and 4
  contracts for the base models (155 runs wanted, 2 missing: `screen=14-inch` for olmo-pt-32 and qwen-pt-72).
- **The simple lists** are domains named by the list (`colors`, ...), all in `data/simple_domains/`. The pre-merge
  folders (`eos_fix_qwen`, `pmi_qwen`, `qwen_pt`, `gemma`) belong to no domain.
- **A run with a score above 0 (the PMI constant) fails the gate**, as in the report today.
- **The run bookkeeping went into `src/auxiliary.py`**, not into a third new file.
- **The run manager:** default server `heraclitus` (`--server` for another; it does not spill to a second server
  by itself); 8 CPUs per job; GPUs per job = weights × 1.25 / GPU size, rounded up; models that do not fit
  together run in "waves", the next wave waits for the whole wave before it; weights sizes and speeds of the models
  that were never measured are guesses (2.1 GB per billion parameters, 15 prompts/s).
- **One copy of the weights per model and per launch:** `/tmp/hf_<model>_<launch time>`. Two launches do not share,
  so the job that deletes the weights of one launch cannot hurt another.
- **A load lock:** the first job of a model holds a lock file while it downloads and loads; the others wait, then
  load side by side. This is my guard for the untested shared cache.
- **`--sample <n>`** (the `Uniform` sampler): n pairs in one fixed random order per domain, so runs share pairs.

## 11. Checked / not checked

| Checked (2026-12-01) | Result |
|---|---|
| Every prompt of the new parts against `scripts/data_collection.py`, all domains, contracts, frames, template sets | identical: 153 runs, 2,533,420 prompts, character for character |
| Every old run: the frame / contract line, templates and labels rebuilt against its `config.json` | identical in all 626 runs of the domains |
| The run script with an agent that replays 5 old runs (cars ×2, laptops, real laptops 45, books) | every margin equal to the old run; the new folders pass the gate |
| The run script and `job.sh` with a real model (qwen-0.5 on the CPU, 3 domains, the three templates, 60 prompts) | ran, complete, pass the gate, scores are log-probabilities |
| The planning of the manager, `dry` | cars plan into an empty folder: 6 jobs on 8 GPUs, 259 GB of weights, about 5 h |

**The pilot on the cluster (2026-12-01, sent by Claude with Lotan's permission).** `data/pipeline_pilot/`:
the five book contracts of qwen-32, 100 pairs each, the old prompter (`options_5`), so the same prompts exist in
the full runs of `data/books/`.

```
python scripts/launch.py books free --out pipeline_pilot --models qwen-32 --sample 100 --min-minutes 0 --server plotinus2
python scripts/check_runs.py books --out pipeline_pilot
```

| What | Result |
|---|---|
| The server | plotinus2, idle (16 GPUs free). heraclitus had 7 of 8 GPUs in two long `public` jobs, so the pilot did not go there. |
| The plan | 4 jobs of 4 GPUs (qwen-32 on 24 GB GPUs), 5 runs; jobs 1538862 / 64 / 66 / 68, all `COMPLETED` |
| One shared download | the four jobs started together; the cache grew to 62 GB once; all four were scoring 5–6 minutes after the start |
| The job that deletes the weights | 1538869, started when the four ended, `COMPLETED` |
| The run check | 5 of 5 runs complete and pass the gate |
| Against the full runs (same prompts, collected on plato) | the same winner in 100% of the 500 pairs; correlation of the margins 0.9996–0.9999; margins exactly equal in 21–35% of the prompts, within 0.5 in 82–91%, median gap 0.25, largest 2.0 |

The gaps are the known server effect, not the new code: another GPU type or another split of the model over
the GPUs moves a score by a step or two of the bfloat16 grid (0.125). The old pipeline showed the same on
2026-11-13 (same server and setup: gap 0.000; another server: mean 0.05–0.22, largest 0.5–1.8, same winner always).

**The first real batch through the pipeline (2026-12-01):** the nine qwen-0.5 laptop runs, `launch.py synthetic_laptops
free --retry --models qwen-0.5 --server plotinus2` → 3 jobs of 1 GPU, 89,100 prompts, 8 minutes each (67–70 prompts/s),
9 of 9 pass the gate. `--retry` and the `broken` state were used here for the first time.

**Still not checked:** a launch on heraclitus itself (2 GPUs for qwen-72, the 340 GB disk limit), the default mode
that removes `public` jobs, and a plan with more than one wave.
The newton login is reached from a cluster session with `ssh` to the `Host` of `~/.ssh/config`.

## 12. The old scripts — deleted 2026-12-01

After the pilot passed: `scripts/data_collection.py`, `create_slurms.py`, `slurms.sh`, `run_data_collection.sh`,
`synthetic_cars_launch.sh`, `synthetic_cars_check_runs.py`, `real_laptops_check_runs.py`. Their last version is in
commit `b6a0dd9`. The two files that imported from `data_collection.py` now take the contract sentence from the
new parts: `Notebooks/apple_brand_decay.ipynb` (one import line) and `scripts/synthetic_cars_prepare.py`.
What the old job facts gave (server, prompts per second per job, read from the logs) has no replacement yet.
The `build()` of the two frozen designs was not moved: `synthetic_cars_prepare.py` and `real_laptops_prepare.py`
stay as the record of how they were built.

## 13. Not decided / not built

- The stopping rule of the sampler (D-optimality, or "the BT weights move less than epsilon"). Facts so far: on the
  cars BT-feat reaches 95% of full accuracy with 2,000–5,000 of 228,480 rows; BT-full needs 10,000–20,000. Stopping
  by weight stability assumes BT is the right model, and it is not exact (68–91% of the residual variance is lack of fit).
- Must-measure pairs before sampling (target items of the tracks; the pairs the compliance metric needs).
- `--extend` (adding pairs to a finished run). Today two complete runs with one key fail the gate. Until it is built
  (since 12-24): `--pairs` with `--out`, so the added pairs sit in their own folder and the analysis joins them itself.
  Chosen pairs are not a random sample: they must not enter a mean over "every pair" or a fit without thinking.
- A job report in the manager (server, speed, exit code from the logs), and spilling to a second server.
- The run check as the loader of `scripts/report.py` (the report still reads `data/` by itself — part 2).
- Reps beyond `default` for the old domains; the "I must" wording; label variants (A/B, swapped order) for aligned models.
- Opening `/data` on heraclitus (would lift the disk limit).
- qwen-0.5's PMI constant (one model call on the bare prompt `Answer: `).
- Issues 7, 9, 10, 11 of Lotan's list of 2026-11-28 were not discussed (see part 2, section 5); my recommendations
  there need no code change in this part beyond what is described above.
