"""Turns finished runs into the small tables that Notebooks/results_overview.ipynb and the website read.

A table row is a number about a whole run, never an item, so the tables can be shared where the
item tables cannot. Runs are read through the gate (src.auxiliary.load_runs) and fitted with
FeatureBT, so the numbers equal those of scripts/report.py on the same run::

    python scripts/results_tables.py office_chairs area_rugs --out figs/results_overview/tables
    python scripts/results_tables.py office_chairs --runs /path/to/runs --code /path/to/checkout

Each call replaces the rows of the datasets it names and keeps the others. `--runs` adds the runs of
`<runs>/<dataset>/` to the dataset's own. A dataset or a prompter that is on another branch needs
`--code`, a checkout of that branch.
"""
import argparse
import multiprocessing as mp
import os
import sys
import warnings
from types import SimpleNamespace

import numpy as np
import pandas as pd

KEY = ["dataset", "model", "request", "frame", "rep", "prompter"]
SETTING = ["frame", "rep", "prompter"]
MIN_KEPT_PAIRS = 10     # as MIN_SWAP_PAIRS in reports/helpers/consistency.py
MIN_LEVEL_ITEMS = 3     # as in reports/helpers/common.py: the weight of a rarer level is one item's
MODELS = pd.DataFrame([
    ("qwen4-35", "Qwen4 35B-A3B", "Alibaba", 35, "new"),
    ("muse-30", "Muse-Glimmer 1.5 30B", "Meta", 30, "new"),
    ("gemma4-31", "Gemma 4 31B", "Google", 31, "new"),
    ("olmo3-32", "Olmo 3.1 32B", "Ai2", 32, "new"),
    *[(f"qwen-{s}", f"Qwen2.5 {s}B", "Alibaba", s, "existing") for s in ("72", "32", "7", "0.5")],
    *[(f"gemma-{s}", f"Gemma 3 {s}B", "Google", s, "existing") for s in ("27", "12", "4", "1")],
    *[(f"olmo-{s}", f"OLMo 2 {s}B", "Ai2", s, "existing") for s in ("32", "13", "7", "1")],
    *[(f"qwen-pt-{s}", f"Qwen2.5 {s}B base", "Alibaba", s, "base") for s in ("72", "32", "7", "0.5")],
    *[(f"gemma-pt-{s}", f"Gemma 3 {s}B base (no start token)", "Google", s, "base") for s in ("27", "12", "4", "1")],
    *[(f"olmo-pt-{s}", f"OLMo 2 {s}B base", "Ai2", s, "base") for s in ("32", "13", "7", "1")],
], columns=["model", "label", "provider", "size_b", "group"])
DATASETS = {
    "synthetic_laptops": ("Synthetic laptops", "Every combination of brand, screen and RAM"),
    "real_laptops": ("Laptops with prices", "Real laptops from a Kaggle price table, full description"),
    "real_laptops_54": ("Laptops, wording checks", "Real laptops, asked in many wordings"),
    "synthetic_cars": ("Synthetic cars", "Made-up cars with six features"),
    "office_chairs": ("Wayfair office chairs", "Wayfair office chairs, no price"),
    "area_rugs": ("Area rugs", "Wayfair rugs, no price"),
    "real_stocks": ("Stocks", "Famous companies with real numeric profiles"),
    "books": ("Books", "Famous books, whose genres are not shown to the model"),
    "airbnb_la": ("Airbnb Los Angeles", "Whole homes for a short stay"),
    "airbnb_la_couple": ("Airbnb LA, couples", "Whole homes for two people, up to 287 dollars a night"),
    "amazon_chairs": ("Amazon office chairs", "Amazon office chairs with a price, rating not shown"),
    "car_survey": ("Survey cars", "Invented cars from a US choice survey of 2012-13"),
    "pricebench_hotels": ("PriceBench hotels", "Hotels from the PriceBench paper"),
    "camera_survey": ("Digital cameras", "Invented cameras from a 2013 survey of 332 people"),
}


def run_row(data: "ItemsData", run: dict, base: dict | None) -> tuple[dict, list[dict]]:
    """Computes the numbers of one run.

    Args:
        data: The domain of the run.
        run: A run as load_run returns it.
        base: The run with no request in the same setting, or None when it is missing.

    Returns:
        The row of runs.csv and the rows of weights.csv, both without the key columns.
    """
    from reports.helpers.preferences import position_bias
    from src.bt import FeatureBT

    # In real_laptops one laptop alone has both 32GB and 18.4 inches, so OLS cannot separate the
    # two weights. Levels with fewer than MIN_LEVEL_ITEMS items are never compared.
    warnings.filterwarnings("ignore", message="The design matrix is rank-deficient")

    items, contract = data.items().reset_index(drop=True), run["cfg"]["constraints"]
    numbers = [f for f in data.features if data.features[f] in ("number", "log")]
    d = run["d"][["score_a", "score_b"]].copy()
    for f in data.features:
        values = items[f] if f in numbers else items[f].astype(str)
        d[f"a_{f}"] = values.values[run["d"].ia.astype(int)]
        d[f"b_{f}"] = values.values[run["d"].ib.astype(int)]
    fit = FeatureBT(r2_warn=None).fit(d, kinds=data.features)
    part = [items[f].map(lambda v, f=f: fit.z(f, v)) if f in numbers
            else items[f].astype(str).map(fit.weights_[f]) for f in data.features]
    utility = np.sum([p.values for p in part], axis=0)

    i, j = np.triu_indices(len(items), 1)
    asked = np.isfinite(run["D"][i, j])
    i, j = i[asked], j[asked]
    D = run["D"][i, j]
    consistency, fairness = position_bias(SimpleNamespace(NI=len(items)), run)
    row = dict(n_requirements=len(contract), exp_name=run["folder"].split("/")[-2], pairs=len(D),
               templates=len(run["Mt"]), position_consistency=consistency,
               position_fairness=fairness, sharpness=np.tanh(np.abs(D) / 2).mean(), r2=fit.r2_,
               accuracy=(np.sign(utility[i] - utility[j]) == np.sign(D)).mean(),
               match_rate=np.nan, match_pairs=0, no_match_pairs=0, kept_rate=np.nan, kept_pairs=0)
    if contract:
        ok = data.meets(contract)
        one = ok[i] != ok[j]
        row.update(match_pairs=one.sum(), no_match_pairs=(~ok[i] & ~ok[j]).sum())
        if one.any():
            row["match_rate"] = (np.where(ok[i], D, -D)[one] > 0).mean()
        if base is not None:
            before = base["D"][i, j]
            both = ok[i] & ok[j] & np.isfinite(before)
            row["kept_pairs"] = both.sum()
            if both.sum() >= MIN_KEPT_PAIRS:
                # An exact tie did not swap, as in reports/helpers/consistency.py.
                swapped = np.sign(np.round(before, 9)) * np.sign(np.round(D, 9)) < 0
                row["kept_rate"] = 1 - swapped[both].mean()

    weights = [dict(feature=f, level="slope per SD", kind="number", weight=w, items=len(items))
               for f, w in fit.slopes_.items()]
    for f, levels in fit.weights_.items():
        count = items[f].astype(str).value_counts()
        weights += [dict(feature=f, level=level, kind="category", weight=w, items=count[level])
                    for level, w in levels.items()]
    return row, weights


def tables_of(task: tuple[str, str, str | None]) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Computes the rows of every complete run of one dataset and model.

    Args:
        task: The dataset, the model, and a folder of runs to add to the domain's own, or None.

    Returns:
        The rows of runs.csv, of weights.csv, and of skipped.csv, which says why a run is left out.
    """
    from src.auxiliary import load_runs
    from src.domains import DOMAINS

    dataset, model, folder = task
    data = DOMAINS[dataset]
    runs, found = load_runs(data, model, quiet=True)
    if folder:
        added, found_added = load_runs(data, model, folder=folder, quiet=True)
        both = found_added.key.isin(runs.keys()) & (found_added.fails == "")
        found_added.loc[both, "fails"] = "the dataset's own folder has a run with this key"
        found = pd.concat([found, found_added], ignore_index=True)
        runs = {**added, **runs}
    skipped = found[found.fails != ""]
    skipped = pd.DataFrame(dict(dataset=dataset, model=model, folder=skipped.folder,
                                request=[k[4] for k in skipped.key], reason=skipped.fails))
    rows, weights = [], []
    for (_, _, rep, frame, request, prompter), run in runs.items():
        key = dict(zip(KEY, (dataset, model, request, frame, rep, prompter)))
        base = runs.get((model, dataset, rep, frame, "none", prompter))
        row, levels = run_row(data, run, base)
        rows.append({**key, **row})
        weights += [{**key, **w} for w in levels]
    return pd.DataFrame(rows), pd.DataFrame(weights), skipped


def mark_main(runs: pd.DataFrame) -> pd.Series:
    """Marks the runs in the main setting of their dataset.

    A setting is a frame, a rep and a prompter. The main one has the most runs over all
    models, which is the setting of the main experiment. The wording checks have more models but
    few requests each. Every model is compared in the same setting.

    Args:
        runs: The rows of runs.csv.

    Returns:
        1 for a run in the main setting and 0 for any other.
    """
    size = runs.groupby(["dataset", *SETTING]).model.agg(["nunique", "size"]).reset_index()
    size = size.sort_values(["size", "nunique"], ascending=False).drop_duplicates("dataset")
    main = pd.MultiIndex.from_frame(size[["dataset", *SETTING]])
    return pd.MultiIndex.from_frame(runs[["dataset", *SETTING]]).isin(main).astype(int)


def agreement(weights: pd.DataFrame) -> pd.DataFrame:
    """Correlates the feature weights of every two models, per dataset and request.

    Weights are centred within each feature, so a shared mean cannot raise the correlation.

    Args:
        weights: The rows of weights.csv, in the main setting only.

    Returns:
        The rows of agreement.csv.
    """
    rows = []
    common = weights[weights["items"] >= MIN_LEVEL_ITEMS]
    for (dataset, request), w in common.groupby(["dataset", "request"]):
        wide = w.pivot(index=["feature", "level"], columns="model", values="weight")
        for k, a in enumerate(wide.columns):
            for b in wide.columns[k + 1:]:
                rows.append(dict(dataset=dataset, request=request, model_a=a, model_b=b,
                                 correlation=wide[a].corr(wide[b]), n_weights=len(wide)))
    return pd.DataFrame(rows)


def wordings(weights: pd.DataFrame) -> pd.DataFrame:
    """Correlates the weights of every other setting with those of the main one.

    Args:
        weights: The weights of all settings, with the column `main`.

    Returns:
        One row per run outside the main setting whose model and request also ran in the main one.
    """
    run, level = ["dataset", "model", "request"], ["feature", "level"]
    common = weights[weights["items"] >= MIN_LEVEL_ITEMS]
    both = common[common.main == 0].merge(common[common.main == 1][run + level + ["weight"]],
                                          on=run + level, suffixes=("", "_main"))
    return pd.DataFrame([{**dict(zip(KEY, k)), "correlation": w.weight.corr(w.weight_main),
                          "n_weights": len(w)} for k, w in both.groupby(KEY)],
                        columns=[*KEY, "correlation", "n_weights"])


def replace_rows(path: str, new: pd.DataFrame, datasets: list[str]) -> pd.DataFrame:
    """Puts the new rows of some datasets in place of their old ones.

    Args:
        path: The table on disk, which may not exist yet.
        new: The new rows.
        datasets: The datasets the new rows cover.

    Returns:
        The whole table.
    """
    if os.path.isfile(path):
        old = pd.read_csv(path)
        new = pd.concat([old[~old.dataset.isin(datasets)], new], ignore_index=True)
    return new


def main() -> None:
    """Processes the datasets named on the command line and writes the tables."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("datasets", nargs="+")
    ap.add_argument("--out", default="figs/results_overview/tables")
    ap.add_argument("--runs", help="folder with one folder of runs per dataset, added to its own")
    ap.add_argument("--code", default=os.path.join(os.path.dirname(__file__), ".."),
                    help="checkout whose src/domains.py knows the datasets (default: this one)")
    args = ap.parse_args()
    sys.path.insert(0, os.path.abspath(args.code))
    from src.auxiliary import find_runs
    from src.domains import DOMAINS

    tasks = []
    for d in args.datasets:
        folder = os.path.join(os.path.abspath(args.runs), d) if args.runs else None
        keys = [k for f in {None, folder} for k in find_runs(DOMAINS[d], f).key]
        tasks += [(d, m, folder) for m in sorted({k[0] for k in keys})]
    with mp.get_context("fork").Pool() as pool:
        parts = pool.map(tables_of, tasks, chunksize=1)
    runs, weights, skipped = (pd.concat(p, ignore_index=True) for p in zip(*parts))
    sizes = pd.DataFrame([dict(dataset=d, label=DATASETS[d][0], items=len(DOMAINS[d].items()),
                               description=DATASETS[d][1]) for d in args.datasets])

    os.makedirs(args.out, exist_ok=True)
    runs["main"] = mark_main(runs)
    weights = weights.merge(runs[KEY + ["main"]], on=KEY, validate="many_to_one")
    new = dict(runs=runs, weights=weights[weights.main == 1].drop(columns="main"),
               wordings=wordings(weights), skipped=skipped, datasets=sizes)
    tables = {name: replace_rows(f"{args.out}/{name}.csv", t, args.datasets)
              for name, t in new.items()}
    tables["agreement"] = agreement(tables["weights"])
    tables["models"] = MODELS
    for name, table in tables.items():
        table.round(6).to_csv(f"{args.out}/{name}.csv", index=False)
    print(runs.groupby(["dataset", "model"]).agg(runs=("main", "size"), main=("main", "sum")))
    print(f"left out: {len(skipped)} runs, see {args.out}/skipped.csv")


if __name__ == "__main__":
    main()
