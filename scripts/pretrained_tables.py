"""Turns the Newton reruns of Lotan's pretrained runs into a table for Notebooks/results_overview.ipynb.

Each rerun names the run it repeats under `reproduces` in config.json. A prompt list is scored up to three
times: as stored in data/, again on Newton the same way (`rerun`), and for Gemma 3 on Newton with the start
token that its tokenizer adds by default (`start_token`). The stored Gemma 3 runs have no start token::

    python scripts/pretrained_tables.py /path/to/newton_pretrained_reruns \\
        /path/to/newton_gemma_pretrained_start_token

It writes check_pretrained.csv. Both scores of a prompt can be exactly equal, because they are rounded. Such
a tie is no choice, so every share below leaves it out and tie_rate counts it.
"""
import argparse
import glob
import json
import os

import numpy as np
import pandas as pd

FAMILIES = {"gemma-pt": "Gemma 3", "qwen-pt": "Qwen2.5", "olmo-pt": "OLMo 2"}


def read_scores(folder: str) -> pd.DataFrame:
    """Reads a run as one row per prompt.

    Args:
        folder: The folder of the run.

    Returns:
        The columns template, a and b (each item as a tuple of its levels) and margin, which is above 0 when
        the model picks the first option.
    """
    scores = pd.read_csv(f"{folder}/scores.csv", dtype={"option_a": str, "option_b": str})
    a = [c for c in scores if c.startswith("a_") or c == "option_a"]
    b = [c for c in scores if c.startswith("b_") or c == "option_b"]
    return pd.DataFrame({"template": scores.template_idx,
                         "a": list(scores[a].itertuples(index=False, name=None)),
                         "b": list(scores[b].itertuples(index=False, name=None)),
                         "margin": scores.score_a - scores.score_b})


def pair_margins(run: pd.DataFrame) -> pd.Series:
    """Averages the margin of each pair over the templates, then over the two orders.

    Args:
        run: The output of read_scores.

    Returns:
        The preference for the lower item over the higher one, by pair.
    """
    forward = run.a < run.b
    pair = [tuple(sorted(p)) for p in zip(run.a, run.b)]
    margin = run.margin * np.where(forward, 1, -1)
    return margin.groupby([pd.Series(pair, name="pair"), forward.rename("forward")]).mean().groupby("pair").mean()


def same_sign(x: pd.Series, y: pd.Series) -> float:
    """Returns how often two margins name the same winner, among those where neither is a tie.

    Args:
        x: The first margins.
        y: The second margins, in the same order.
    """
    decided = (x != 0) & (y != 0)
    return (np.sign(x) == np.sign(y))[decided].mean()


def describe(run: pd.DataFrame, constraints: dict[str, str], features: list[str]) -> dict[str, float]:
    """Measures one scoring of a run.

    Args:
        run: The output of read_scores.
        constraints: The request, by feature, empty without one.
        features: The feature names, in the order of the item tuples.

    Returns:
        The columns of the table that need only this run. The match rates are empty without a request.
    """
    decided = run.margin != 0
    both = run.merge(run, left_on=["template", "a", "b"], right_on=["template", "b", "a"])
    both = both[both.a_x < both.b_x]
    pairs = pair_margins(run)
    row = dict(prompts=len(run), pairs=len(pairs), tie_rate=(~decided).mean(),
               option_2_share=(run.margin < 0)[decided].mean(),
               order_consistency=same_sign(both.margin_x, -both.margin_y))
    if constraints:
        def meets(item: tuple) -> bool:
            return all(item[features.index(f)] == level for f, level in constraints.items())

        side = run.a.map(meets).astype(int) - run.b.map(meets).astype(int)
        row["prompt_match_rate"] = (side * run.margin > 0)[decided & (side != 0)].mean()
        side = pd.Series([meets(low) - meets(high) for low, high in pairs.index], pairs.index)
        one = (side != 0) & (pairs != 0)
        row.update(match_rate=(side * pairs > 0)[one].mean(), match_pairs=one.sum())
    return row


def compare(run: pd.DataFrame, reference: pd.DataFrame) -> dict[str, float]:
    """Compares two scorings of the same prompts.

    Args:
        run: The output of read_scores.
        reference: The scoring to compare it with.
    """
    assert (run.template == reference.template).all() and (run.a == reference.a).all() and (run.b == reference.b).all()
    return dict(same_choice=same_sign(run.margin, reference.margin),
                same_winner=same_sign(pair_margins(run), pair_margins(reference)),
                margin_correlation=run.margin.corr(reference.margin))


def main() -> None:
    """Reads both archives and the stored runs, and writes check_pretrained.csv."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("reruns")
    parser.add_argument("start_token")
    parser.add_argument("--out", default="figs/results_overview/tables")
    args = parser.parse_args()
    with_token = {}
    for path in glob.glob(f"{args.start_token}/*/*/done.json"):
        folder = os.path.dirname(path)
        config = json.load(open(f"{folder}/config.json"))
        assert config["start_token"] == "<bos>", folder
        with_token[config["reproduces"]] = folder
    rows = []
    for path in sorted(glob.glob(f"{args.reruns}/*/*/done.json")):
        folder = os.path.dirname(path)
        config = json.load(open(f"{folder}/config.json"))
        stored = config["reproduces"]
        header = pd.read_csv(f"{folder}/scores.csv", nrows=0)
        features = [c[2:] for c in header if c.startswith("a_")]
        key = dict(model=f"{config['model_family']}-{config['model_size']}",
                   label=f"{FAMILIES[config['model_family']]} {config['model_size']}B",
                   folder=stored.split("/")[1], items=config["alternatives"], request=config["constraints_id"])
        runs = {"stored": read_scores(stored), "rerun": read_scores(folder)}
        if stored in with_token:
            runs["start_token"] = read_scores(with_token.pop(stored))
        reference = {"rerun": "stored", "start_token": "rerun"}
        for version, run in runs.items():
            against = reference.get(version, "")
            rows.append({**key, "version": version, **describe(run, config["constraints"], features),
                         "compared_with": against, **(compare(run, runs[against]) if against else {})})
    assert not with_token, f"no rerun for {list(with_token)}"
    table = pd.DataFrame(rows)
    assert not table.duplicated(["model", "folder", "items", "request", "version"]).any()
    table.to_csv(f"{args.out}/check_pretrained.csv", index=False, float_format="%.6g")


if __name__ == "__main__":
    main()
