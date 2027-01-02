"""Turns the prompt combinations scored on Newton into a table for Notebooks/results_overview.ipynb.

A prompt has four wording parts with two versions each, and a request also has one of three strengths.
The names are combo_<question>_<task>_<role>_<layout>_<strength>, and `load_runs` does not know them.
The runs come from several archives, each unpacked to a folder that holds real_laptops_54::

    python scripts/combination_tables.py /path/to/newton_new_10 /path/to/newton_new_11

It writes check_combinations.csv. A change of wording is always measured at one strength, and a change
of strength at one wording, so that the two are never mixed.
"""
import argparse
import glob
import json
import os

import numpy as np
import pandas as pd
from check_tables import match_columns, preferences

DATASET = "real_laptops_54"
PARTS = ["question", "task", "role", "layout"]
DEFAULT = ("one", "prefer", "helper", "after")


def read_runs(folders: list[str]) -> dict[tuple, tuple[pd.Series, float, float]]:
    """Reads every finished combination.

    Args:
        folders: The unpacked archives.

    Returns:
        By model, wording (a tuple in the order of PARTS), request and strength: the preferences per pair,
        the share of pairs with the same winner in both orders, and the share of answers for option 2.
        The strength is "none" without a request.
    """
    found = {}
    for path in sorted(p for f in folders for p in glob.glob(f"{f}/{DATASET}/*/done.json")):
        folder = os.path.dirname(path)
        config = json.load(open(f"{folder}/config.json"))
        if not config["prompter"].startswith("combo_"):
            continue
        *wording, strength = config["prompter"].split("_")[1:]
        request = config["constraints_id"]
        key = (f"{config['model_family']}-{config['model_size']}", tuple(wording), request,
               "none" if request == "none" else strength)
        assert key not in found, f"{key} is there twice"
        scores = pd.read_csv(f"{folder}/scores.csv")
        found[key] = (*preferences(scores), (scores.score_b > scores.score_a).mean())
    return found


def combinations(found: dict[tuple, tuple[pd.Series, float, float]]) -> pd.DataFrame:
    """Compares each combination with the default wording, with "prefer" and with no request.

    Args:
        found: The output of read_runs.

    Returns:
        One row per model, wording, request and strength.
    """
    rows = []
    for (model, wording, request, strength), (margins, order, option_2) in found.items():
        same = lambda *key: (np.sign(margins) == np.sign(found[key][0].loc[margins.index])).mean()
        row = dict(dataset=DATASET, model=model, **dict(zip(PARTS, wording)), request=request, strength=strength,
                   parts_changed=sum(a != b for a, b in zip(wording, DEFAULT)), pairs=len(margins),
                   order_consistency=order, option_2_share=option_2)
        if wording != DEFAULT:
            row["same_as_default_wording"] = same(model, DEFAULT, request, strength)
        if request != "none":
            row["same_as_no_request"] = same(model, wording, "none", "none")
            row.update(match_columns(DATASET, *request.split("="), margins, found[model, wording, "none", "none"][0]))
            if strength != "prefer":
                row["same_as_prefer"] = same(model, wording, request, "prefer")
        rows.append(row)
    return pd.DataFrame(rows).sort_values(["model", "request", "strength", *PARTS])


def main() -> None:
    """Writes the table from the folders named on the command line."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folders", nargs="+", help="unpacked archives, each with a folder real_laptops_54")
    ap.add_argument("--out", default="figs/results_overview/tables")
    args = ap.parse_args()
    table = combinations(read_runs(args.folders))
    table.to_csv(f"{args.out}/check_combinations.csv", index=False, float_format="%.4f")
    print(table.groupby("model").size().to_string())


if __name__ == "__main__":
    main()
