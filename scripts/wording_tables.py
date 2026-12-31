"""Compares each wording of the question with one baseline wording, on the same pairs of items.

The baseline is "Which one do you prefer?" with "I prefer" and the plain assistant (axes_q1_b_b).
Its own row compares its first template with its other two, as a yardstick for a small rewording.
The scores of a model move a little with the versions of the packages it runs on, so a run is
compared only with a baseline from its own source, a folder of runs scored on one setup::

    python scripts/wording_tables.py stored=data Newton=/path/to/newton AIRCC=/path/to/new_models

A source holds folders of runs, one level down. The table wording_checks.csv has one row per source,
dataset, model, request and wording. Needs a checkout with the prompters of the branch new-prompts
(`--code`) for the runs that use them.
"""
import argparse
import glob
import json
import multiprocessing as mp
import os
import sys

import numpy as np
import pandas as pd

BASELINE = "axes_q1_b_b"
# paraphrase_25 is not in src/parts.py any more. Its templates are read from a stored run, and three of
# them are the baseline word for word (src/parts.py, "The wording axes"), so it is its own baseline.
PARAPHRASE, PARAPHRASE_BASELINE = "paraphrase_25", [0, 1, 11]
PARAPHRASE_RUN = "data/real_laptops_paraphrase_pilot/*/config.json"
DATASETS = ["synthetic_laptops", "real_laptops", "real_laptops_54", "synthetic_cars", "office_chairs",
            "area_rugs", "real_stocks", "books"]
MIN_PAIRS = 50


def preference(margins: np.ndarray) -> np.ndarray:
    """Averages margins over templates and the two orders.

    Args:
        margins: Mt of src.auxiliary.load_run, or some of its templates.

    Returns:
        The preference for item i over item j, NaN for a pair that was not asked.
    """
    mean = margins.mean(0)
    return (mean - mean.T) / 2


def order_consistency(margins: np.ndarray, i: np.ndarray, j: np.ndarray) -> float:
    """Returns the share of pairs and templates whose winner is the same in both orders.

    This is the position consistency of reports/helpers/preferences.py, over the given pairs.

    Args:
        margins: Mt of src.auxiliary.load_run, or some of its templates.
        i: The first item of each pair.
        j: The second item of each pair.
    """
    return (np.sign(margins[:, i, j]) == -np.sign(margins[:, j, i])).mean()


def compare(data: "ItemsData", contract: dict, wording: np.ndarray, base: np.ndarray) -> dict | None:
    """Compares two sets of margins on the pairs that both asked.

    Args:
        data: The domain.
        contract: The request, feature to level.
        wording: The margins under the wording.
        base: The margins under the baseline.

    Returns:
        The numbers of one row, or None when fewer than MIN_PAIRS pairs are shared.
    """
    new, old = preference(wording), preference(base)
    i, j = np.triu_indices(len(new), 1)
    shared = np.isfinite(new[i, j]) & np.isfinite(old[i, j])
    i, j = i[shared], j[shared]
    if len(i) < MIN_PAIRS:
        return None
    x, y = new[i, j], old[i, j]
    row = dict(pairs=len(i), same_winner=(np.sign(x) == np.sign(y)).mean(),
               margin_correlation=np.corrcoef(x, y)[0, 1],
               order_consistency=order_consistency(wording, i, j),
               order_consistency_base=order_consistency(base, i, j),
               match_rate=np.nan, match_rate_base=np.nan, match_pairs=0)
    if contract:
        ok = data.meets(contract)
        one = ok[i] != ok[j]
        side = np.where(ok[i], 1, -1)[one]
        row.update(match_rate=(side * x[one] > 0).mean(), match_rate_base=(side * y[one] > 0).mean(),
                   match_pairs=one.sum())
    return row


def rows_of(task: tuple[str, str, str]) -> tuple[list[dict], list[dict]]:
    """Compares every wording of one source and dataset with its baseline.

    Args:
        task: The name of the source, its folder, and the dataset.

    Returns:
        The rows of wording_checks.csv, and one row per run left out, with the reason.
    """
    from src.auxiliary import load_runs
    from src.domains import DOMAINS

    source, folder, dataset = task
    data, runs, left = DOMAINS[dataset], {}, []
    # The folders of a dataset's stored runs are known to its ItemsData. Any other source is searched.
    folders = [None] if source == "stored" else sorted(glob.glob(f"{folder}/*/"))
    for f in folders:
        good, found = load_runs(data, folder=f, quiet=True)
        runs.update(good)
        left += [dict(source=source, dataset=dataset, model=k[0], request=k[4], prompter=k[5], reason=why)
                 for k, why in zip(found.key, found.fails) if why]
    rows = []
    for (model, _, rep, frame, request, prompter), run in runs.items():
        if prompter == PARAPHRASE:
            rest = [t for t in range(len(run["Mt"])) if t not in PARAPHRASE_BASELINE]
            pair = run["Mt"][rest], run["Mt"][PARAPHRASE_BASELINE]
        elif prompter == BASELINE:
            pair = run["Mt"][:1], run["Mt"][1:]
        elif prompter.startswith(("axes_", "labels_", "layouts_", "natural_")):
            base = runs.get((model, dataset, rep, frame, request, BASELINE))
            # layouts_3 changes the layout of the baseline's first template only.
            pair = base and (run["Mt"], base["Mt"][:1] if prompter == "layouts_3" else base["Mt"])
        else:
            continue
        key = dict(source=source, dataset=dataset, model=model, request=request, prompter=prompter)
        row = compare(data, run["cfg"]["constraints"], *pair) if pair else None
        if row:
            rows.append({**key, **row})
        else:
            left.append({**key, "reason": "too few shared pairs" if pair else "no baseline in this source"})
    return rows, left


def main() -> None:
    """Compares the sources named on the command line and writes the table."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("sources", nargs="+", help="name=folder, where stored means the repo's own data/")
    ap.add_argument("--out", default="figs/results_overview/tables")
    ap.add_argument("--code", default=os.path.join(os.path.dirname(__file__), ".."))
    args = ap.parse_args()
    sys.path.insert(0, os.path.abspath(args.code))
    from src.parts import PROMPTERS, Prompter

    templates = json.load(open(glob.glob(PARAPHRASE_RUN)[0]))["templates"]
    PROMPTERS[PARAPHRASE] = Prompter(PARAPHRASE, [templates[k] for k in sorted(templates, key=int)],
                                     ["Option 1", "Option 2"])
    tasks = [(name, os.path.abspath(folder), d) for name, folder in (s.split("=", 1) for s in args.sources)
             for d in DATASETS]
    with mp.get_context("fork").Pool() as pool:
        parts = pool.map(rows_of, tasks, chunksize=1)
    rows, left = (pd.DataFrame([r for p in part for r in p]) for part in zip(*parts))
    rows.round(6).to_csv(f"{args.out}/wording_checks.csv", index=False)
    print(rows.groupby(["source", "dataset"]).agg(rows=("pairs", "size"), models=("model", "nunique")))
    print("left out:")
    print(left.groupby(["source", "dataset", "prompter", "reason"]).model.agg(["size", "unique"]).to_string())


if __name__ == "__main__":
    main()
