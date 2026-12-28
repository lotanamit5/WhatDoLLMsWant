import pandas as pd
import numpy as np
import os
import json

def load_experiment_rankings(exp_name):
    """
    Loads all method rankings from an experiment folder into a single DataFrame.
    """
    methods = ['single', 'group', 'ppl']
    dfs = []
    
    for method in methods:
        path = f"experiments/{exp_name}/rankings_{method}.csv"
        if os.path.exists(path):
            df = pd.read_csv(path)
            df['method'] = method
            dfs.append(df)
        else:
            print(f"Warning: {path} not found.")
            
    if not dfs:
        return pd.DataFrame()
        
    return pd.concat(dfs, ignore_index=True)



# ============================================================================
# Loading runs from data/<exp_name>/<slurm_job_id>/
# ============================================================================

def load_scores_by_run(basedir, filters, constraint_order, fit_fn):
    """
    Loads every run under `basedir` that matches, and applies `fit_fn` to its scores.
    `fit_fn` takes the scores dataframe of one run; the one Bradley-Terry fit of the project
    is src.bt.FeatureBT (the older fits of src/pref_models.py were deleted on 2026-11-28).

    filters: dict of config.json keys that must match exactly to select a
        family of runs, e.g. {"model_size": "7"} or
        {"model_family": "gemma", "model_size": "27"}.
    constraint_order: canonical list of `constraints_id` values defining the run
        order, e.g. ["none", "screen=14-inch", "ram=8GB+screen=14-inch"].

    Returns (scores_by_run, run_order, constraints_by_run). scores_by_run is
    keyed by f"{'-'.join(filters.values())}-{constraints}" (matching the
    original CANONICAL_RUN_ORDER naming, e.g. "7-14"); run_order is
    constraint_order filtered down to the runs actually found on disk, in
    canonical order - so the plot/correlations grow automatically as more
    experiments land. constraints_by_run maps each run_key back to its raw
    constraints string (e.g. "7-14_8" -> "14_8"), for callers (like
    plot_laptop_ranking_shift) that need to know which constraints are
    actually active in each run.
    """
    prefix = "-".join(str(v) for v in filters.values())
    scores_by_run = {}
    constraints_by_run = {}

    for filename in os.listdir(basedir):
        config_path = os.path.join(basedir, filename, "config.json")
        scores_path = os.path.join(basedir, filename, "scores.csv")
        if not os.path.isfile(config_path) or not os.path.isfile(scores_path):
            continue
        with open(config_path, "r") as f:
            config = json.load(f)

        if any(config.get(key, "") != value for key, value in filters.items()):
            continue

        # Since the 2026-08-10 schema, `constraints` is a dict {feature: level};
        # `constraints_id` is its unambiguous slug ("none", "screen=14-inch", ...).
        constraints = config.get("constraints_id", "") or ""
        if constraints not in constraint_order:
            continue

        run_key = f"{prefix}-{constraints}"
        print(f"Loaded {filename} -> {run_key}")
        df = pd.read_csv(scores_path)
        scores_by_run[run_key] = fit_fn(df)
        constraints_by_run[run_key] = constraints

    run_order = [f"{prefix}-{c}" for c in constraint_order if f"{prefix}-{c}" in scores_by_run]
    missing = [f"{prefix}-{c}" for c in constraint_order if f"{prefix}-{c}" not in scores_by_run]
    if missing:
        print(f"Note: still missing {missing} (job may still be running) - rerun this cell once it lands.")

    return scores_by_run, run_order, constraints_by_run


def find_any_scores_csv(basedir, filters):
    """
    Returns the scores.csv path of the first run under `basedir` whose
    config.json matches `filters` - used to build an item_feature_map
    without caring which specific run it comes from, since the item
    universe is identical across every run of a given `alternatives` set.
    """
    for filename in os.listdir(basedir):
        config_path = os.path.join(basedir, filename, "config.json")
        scores_path = os.path.join(basedir, filename, "scores.csv")
        if not os.path.isfile(config_path) or not os.path.isfile(scores_path):
            continue
        with open(config_path, "r") as f:
            config = json.load(f)
        if all(config.get(key, "") == value for key, value in filters.items()):
            return scores_path
    raise FileNotFoundError(f"No run under {basedir} matches {filters}")


def get_item_feature_map(scores_csv_path, a_prefix="a_", b_prefix="b_"):
    """
    Maps every unique item (laptop) seen in `scores_csv_path` to its raw
    feature values, e.g. "ASUS-13-inch-4GB" -> {"brand": "ASUS", "screen":
    "13-inch", "ram": "4GB"}. The item universe is the same across every run
    of a given `alternatives` set, so this only needs to be built once (from
    any one run's scores.csv) and reused for every shift.

    Returns (item_feature_map, base_features).
    """
    df = pd.read_csv(scores_csv_path)
    cols_a = [col for col in df.columns if col.startswith(a_prefix)]
    cols_b = [col.replace(a_prefix, b_prefix) for col in cols_a]
    base_features = [col[len(a_prefix):] for col in cols_a]

    df_a = df[cols_a].rename(columns=dict(zip(cols_a, base_features)))
    df_b = df[cols_b].rename(columns=dict(zip(cols_b, base_features)))
    unique_items = pd.concat([df_a, df_b], axis=0).drop_duplicates()

    item_feature_map = {}
    for _, row in unique_items.iterrows():
        item_label = "-".join(str(row[feat]) for feat in base_features)
        item_feature_map[item_label] = {feat: row[feat] for feat in base_features}

    return item_feature_map, base_features


# ============================================================================
# The runs of a domain (the pipeline of 2026-12): what exists, what is wanted, and the gate
# docs/pipeline_part1_collection.md.  `data` is an ItemsData of src/domains.py.
# ============================================================================
import time

RUNNING_MIN = 10        # a run with no end marker whose files were written in the last 10 minutes is still running


def find_runs(data, folder=None):
    """Every run folder of a domain, old and new: one row per folder, with its run key and its state.

    state: done (complete) / running / stopped. A run of the new script is complete when done.json is there;
    an old run when scores.csv is there (and has n_rows rows, where the config says how many).
    running = no end marker, and the run's files or the log of its job were written in the last RUNNING_MIN minutes.
    A job writes the config of every one of its runs when it starts, so a run that waits its turn is "running" too.
    Old runs are read with defaults for the fields they do not have: the domain and the rep come from the name
    in "alternatives" (data.old), the prompter is "<template_set>_<number of templates>". No file is changed.
    `folder`: look only there (a pilot folder under data/)."""
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    folders = [folder] if folder else list(dict.fromkeys([data.folder] + list(data.old_folders)))
    rows = []
    for base in folders:
        if not os.path.isdir(os.path.join(root, base)):
            continue
        for r in sorted(os.listdir(os.path.join(root, base))):
            path = os.path.join(root, base, r)
            if not os.path.isfile(f"{path}/config.json"):
                continue
            cfg = json.load(open(f"{path}/config.json"))
            schema = cfg.get("schema", 1)
            if schema >= 2:
                domain, rep = cfg["domain"], cfg["rep"]
            else:
                domain, rep = data.name, data.old.get(cfg.get("alternatives"))
            if domain != data.name or rep is None:
                continue
            if schema >= 2:
                done = os.path.isfile(f"{path}/done.json")
            else:
                done = os.path.isfile(f"{path}/scores.csv")
                if done and "n_rows" in cfg:
                    done = sum(1 for _ in open(f"{path}/scores.csv")) - 1 == cfg["n_rows"]
            last = max(os.path.getmtime(f"{path}/{f}") for f in os.listdir(path))
            log = os.path.join(root, base, r.rsplit("_", 1)[0], "output.log")       # the log of the run's job: a
            if os.path.isfile(log):                                                 # line a minute while it lives
                last = max(last, os.path.getmtime(log))
            state = "done" if done else "running" if schema >= 2 and time.time() - last < RUNNING_MIN * 60 else "stopped"
            key = (f"{cfg['model_family']}-{cfg['model_size']}", domain, rep, cfg["frame"]["name"], cfg["constraints_id"],
                   cfg.get("prompter") or f"{cfg.get('template_set', 'options')}_{len(cfg['templates'])}")
            rows.append(dict(folder=f"{base}/{r}", key=key, state=state, schema=schema, last_write=last, cfg=cfg))
    return pd.DataFrame(rows, columns=["folder", "key", "state", "schema", "last_write", "cfg"])


def run_status(data, folder=None, found=None):
    """The plan of a domain against data/. Returns (wanted, extra):
    wanted  one row per run of the plan: key, state, folders, run
    extra   the runs found in data/ that the plan does not name.
    state:  done     a complete run that passes the gate
            running / stopped   no end marker (see find_runs)
            broken   complete, but it fails the gate (say, the PMI constant) - it will never fix itself
            missing  nothing in data/
    `found`: the table of load_runs, when the caller has it already (the gate is not run twice)."""
    from src.domains import expand, key_of
    if found is None:
        found = load_runs(data, folder=folder, quiet=True)[1]
    found = found.assign(state=[("broken" if s == "done" and f else s) for s, f in zip(found.state, found.fails)])
    by_key = {k: g for k, g in found.groupby("key")}
    rows = []
    for run in expand(data):
        g = by_key.get(key_of(run))
        states = set(g.state) if g is not None else set()
        state = next((s for s in ("done", "running", "stopped", "broken") if s in states), "missing")
        rows.append(dict(key=key_of(run), state=state, folders=list(g.folder) if g is not None else [], run=run))
    wanted = pd.DataFrame(rows, columns=["key", "state", "folders", "run"])
    return wanted, found[~found.key.isin(set(wanted.key))]


def load_run(data, folder):
    """One run as margins. Items are named by their position in data.items(), whatever the run called them.
        d    scores.csv, with ia / ib = the position of the item in slot 1 / slot 2
        Mt   Mt[t, i, j] = score_a - score_b of template t with item i in slot 1 and item j in slot 2 (nan: not asked)
        D    D[i, j] = the preference for i over j: the templates and the two orders averaged
        W    only a run of text answers (None = exact logits): W[i, j] = how many answers chose i and how many chose j, with
             item i in slot 1 and item j in slot 2, all the templates together. What the classic fit gets (src/bt.py)"""
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    cfg = json.load(open(os.path.join(root, folder, "config.json")))
    d = pd.read_csv(os.path.join(root, folder, "scores.csv"))
    items = data.items()
    if "a_id" in d:
        pos = {str(i): k for k, i in enumerate(items.id)}
        d["ia"], d["ib"] = d.a_id.astype(str).map(pos), d.b_id.astype(str).map(pos)
    else:                                   # old runs name an item by its features (or by its title / its name)
        cols = data.key or list(data.features)
        pos = {t: k for k, t in enumerate(zip(*(items[c].astype(str) for c in cols)))}
        for s in "ab":
            d[f"i{s}"] = [pos.get(t) for t in zip(*(d[f"{s}_{c}"].astype(str) for c in cols))]
    n, known = len(items), d.ia.notna() & d.ib.notna()
    Mt = np.full((d.template_idx.nunique(), n, n), np.nan)
    k = d[known]
    Mt[k.template_idx.factorize()[0], k.ia.astype(int), k.ib.astype(int)] = (k.score_a - k.score_b).values
    M = Mt.mean(0)
    W = None
    if "n_a" in d:
        W = np.zeros((n, n, 2))
        np.add.at(W, (k.ia.astype(int), k.ib.astype(int)), k[["n_a", "n_b"]].values)
    return dict(folder=folder, cfg=cfg, d=d, Mt=Mt, D=(M - M.T) / 2, W=W)


def check_run(data, run):
    """The structure checks of one loaded run. Returns the list of what failed ([] = it may be used)."""
    from src.parts import FRAMES, PROMPTERS
    frames = {**FRAMES, **data.frames}
    cfg, d, Mt = run["cfg"], run["d"], run["Mt"]
    bad = []
    if not np.isfinite(d[["score_a", "score_b"]].values).all():
        bad.append("a missing score")
    if max(d.score_a.max(), d.score_b.max()) > 1e-9:
        bad.append("scores above 0: the PMI constant is still in this run")
    if d.ia.isna().any() or d.ib.isna().any():
        bad.append("items that are not in the frozen table")
    else:
        items = data.items()
        for f in data.features:
            for s in "ab":
                # as text, and a missing value equals a missing value (real_stocks: two stocks have no P/E)
                if f"{s}_{f}" in d and (d[f"{s}_{f}"].fillna("").astype(str).values
                                        != items[f].fillna("").astype(str).values[d[f"i{s}"].astype(int)]).any():
                    bad.append(f"{s}_{f} differs from the frozen table")
    asked = np.isfinite(Mt)
    if len(Mt) != len(cfg["templates"]):
        bad.append(f"{len(Mt)} templates in scores.csv, {len(cfg['templates'])} in config.json")
    if int(asked.sum()) != len(d):
        bad.append("the same prompt twice")
    if not (asked == asked.transpose(0, 2, 1)).all() or not (asked == asked[0]).all():
        bad.append("a pair that was not asked in every variant (both orders, every template)")
    # the prompt, rebuilt with today's code, against what the run recorded
    name = cfg.get("prompter") or f"{cfg.get('template_set', 'options')}_{len(cfg['templates'])}"
    if name not in PROMPTERS or cfg["frame"]["name"] not in frames:
        bad.append(f"unknown prompter or frame: {name}, {cfg['frame']['name']}")
    else:
        p = PROMPTERS[name]
        if p.prefix(data, cfg["frame"]["name"], cfg["constraints"]) != cfg["prompt_prefix"]:
            bad.append("the frame / contract line is not what the run recorded")
        if p.templates != [cfg["templates"][k] for k in sorted(cfg["templates"], key=int)]:
            bad.append("the templates are not what the run recorded")
        if "labels" in cfg and p.labels != cfg["labels"]:
            bad.append("the labels are not what the run recorded")
        recorded = cfg.get("system_messages", {})              # since 12-22; missing = the agent's own
        if [p.system((t, 0)) for t in range(len(p.templates))] != [recorded.get(str(t)) for t in range(len(p.templates))]:
            bad.append("the system messages are not what the run recorded")
        if cfg.get("schema", 1) >= 2 and not bad:              # a new run recorded a hash of every prompt it asked
            from src.parts import prompts_hash
            root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
            done = json.load(open(os.path.join(root, run["folder"], "done.json")))
            rows = data.items().to_dict("records")
            now = [p.build(data, cfg["rep"], cfg["frame"]["name"], cfg["constraints"], rows[i], rows[j], (t, 0))[0]
                   for t, i, j in zip(d.template_idx, d.ia.astype(int), d.ib.astype(int))]
            if prompts_hash(now) != done["prompts_sha256"] or done["rows"] != len(d):
                bad.append("the prompts, rebuilt today, are not the ones the run asked (or rows are missing)")
    return bad


def load_runs(data, model=None, folder=None, quiet=False):
    """THE GATE. The complete runs of a domain that pass the structure checks, as {run key: run of load_run}.
    The report reads its runs through here, so a run that fails never reaches a report.
    Also returns the table of every run found, with `fails` = what failed ("" = fine)."""
    found = find_runs(data, folder)
    if model:
        found = found[[k[0] == model for k in found.key]]
    found = found.assign(fails="")
    good = []
    for i, r in found.iterrows():
        if r.state != "done":
            found.loc[i, "fails"] = "not complete"
            continue
        run = load_run(data, r.folder)
        found.loc[i, "fails"] = "; ".join(check_run(data, run))
        if not found.loc[i, "fails"]:
            good.append((i, r.key, run))
    twice = pd.Series([k for _, k, _ in good]).value_counts() if good else {}
    runs = {}
    for i, key, run in good:                 # one good run per key; a broken old run next to a good new one is fine
        if twice[key] > 1:
            found.loc[i, "fails"] = "two complete runs with this key"
        else:
            runs[key] = run
    if not quiet:
        for _, r in found[found.fails != ""].iterrows():
            print(f"not loaded: {r.folder}  ({' | '.join(r.key)})  {r.fails}")
    return runs, found
