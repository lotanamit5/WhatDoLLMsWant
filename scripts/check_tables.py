"""Turns four small checks scored on Newton into tables for Notebooks/results_overview.ipynb.

The checks are not runs of the pipeline, so `load_runs` does not read them. They cover answers written
as JSON and the strength of a request (four models), three training stages of four model families,
answers after the model's own thinking, and a store assistant that writes its answer. Later archives
(newton_new_3 and newton_new_10) hold more folders for newton_stages, which go beside the first ones::

    python scripts/check_tables.py /path/to/newton_checks

It writes check_formats.csv, check_stages.csv and check_thinking.csv, and prints the answers of the store assistant that
were read by hand for check_store_answers.csv.
"""
import argparse
import glob
import json
import os
import random
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.getcwd())
from src.domains import DOMAINS  # noqa: E402

STAGES = {  # family: its pretrained, instruction-tuned and reasoning model
    "Qwen3 30B": ("qwen3-base-30", "qwen3-30", "qwen3-think-30"),
    "Qwen2.5 32B": ("qwen25-base-32", "qwen-32", "qwq-32"),
    "Olmo 3 32B": ("olmo3-base-32", "olmo3-32", "olmo3-think-32"),
    "Ministral 3 14B": ("ministral-base-14", "ministral-14", "ministral-think-14"),
}
STAGE_NAMES = ("pretrained", "instruction-tuned", "reasoning")
READ_PAIRS = 40


def wilson(hits: np.ndarray) -> tuple[float, float, float]:
    """Returns a share with its 95% Wilson interval, which treats the pairs as independent.

    Args:
        hits: One truth value per pair.
    """
    n, p, z = len(hits), np.mean(hits), 1.96
    center, half = p + z**2 / (2 * n), z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return p, (center - half) / (1 + z**2 / n), (center + half) / (1 + z**2 / n)


def preferences(scores: pd.DataFrame) -> tuple[pd.Series, float]:
    """Averages the margins of each pair over templates and samples, then over the two orders.

    A thought that did not finish has no row. The two orders still count equally, and the order check
    uses only what was asked in both orders.

    Args:
        scores: Rows with template_idx, a_id, b_id, score_a, score_b, and sample if there are several.

    Returns:
        The preference for the lower item id over the higher one, indexed by both ids, and the share of
        pairs and templates whose winner is the same in both orders.
    """
    low = scores[["a_id", "b_id"]].min(axis=1).rename("low")
    high = scores[["a_id", "b_id"]].max(axis=1).rename("high")
    margin = (scores.score_a - scores.score_b) * np.where(scores.a_id == low, 1, -1)
    group = [scores[c] for c in ("template_idx", "sample") if c in scores]
    orders = np.sign(margin).groupby([*group, low, high]).agg(["prod", "size"])
    same = orders["prod"][orders["size"] == 2] > 0
    forward = (scores.a_id == low).rename("forward")
    return margin.groupby([low, high, forward]).mean().groupby(["low", "high"]).mean(), same.mean()


def share_columns(name: str, hits: np.ndarray) -> dict[str, float]:
    """Names a share and its interval as three columns.

    Args:
        name: The name of the share.
        hits: One truth value per pair.
    """
    return dict(zip((name, f"{name}_low", f"{name}_high"), wilson(hits)))


def match_columns(dataset: str, feature: str, level: str, margins: pd.Series, base: pd.Series) -> dict:
    """Measures how often the item that meets a requirement wins, where exactly one does.

    Args:
        dataset: The domain.
        feature: The feature of the requirement.
        level: Its level.
        margins: The preferences under the request.
        base: The preferences of the same model without a request, on the same pairs.
    """
    data = DOMAINS[dataset]
    meets = pd.Series(data.meets({feature: level}), index=data.items()["id"])
    first, second = (meets.loc[margins.index.get_level_values(k)].to_numpy() for k in ("low", "high"))
    one, side = first != second, np.where(first, 1, -1)
    return {**share_columns("match_rate", (side * margins > 0)[one]), "match_pairs": one.sum(),
            "match_rate_none": (side * base.loc[margins.index] > 0)[one].mean()}


def formats(folder: str) -> pd.DataFrame:
    """Compares JSON answers with the usual ones, and the strengths of a request with each other.

    Args:
        folder: The folder newton_formats.

    Returns:
        One row per model, setting and requirement.
    """
    rows = []
    for path in sorted(glob.glob(f"{folder}/*/scores.csv.gz")):
        settings = json.load(open(f"{os.path.dirname(path)}/settings.json"))
        model = os.path.basename(os.path.dirname(path)).split("_")[1]
        found = {s: preferences(d) for s, d in pd.read_csv(path).groupby("setting")}
        key = {(s["domain"], json.dumps(s["constraints"]), s["strength"], s["answer_format"]): s["setting"]
               for s in settings}
        for s in settings:
            margins, order = found[s["setting"]]
            usual = found[key[s["domain"], json.dumps(s["constraints"]), s["strength"], "option"]][0]
            row = dict(dataset=s["domain"], model=model, strength=s["strength"],
                       request="+".join(f"{f}={v}" for f, v in s["constraints"].items()) or "none",
                       answer_format=s["answer_format"], pairs=len(margins), order_consistency=order)
            if s["answer_format"] == "json":
                row.update(share_columns("same_winner", np.sign(margins) == np.sign(usual)))
            base = found[key[s["domain"], "{}", "none", "option"]][0]
            rows += [{**row, "requirement": f"{f}={v}", **match_columns(s["domain"], f, v, margins, base)}
                     for f, v in s["constraints"].items()] or [row]
    return pd.DataFrame(rows)


def stage_scores(folder: str) -> dict[tuple[str, str, str], pd.DataFrame]:
    """Reads the scores of newton_stages by model, prompt and request.

    Args:
        folder: The folder newton_stages.
    """
    found = {}
    for path in sorted(glob.glob(f"{folder}/*/scores.csv.gz")):
        scores = pd.read_csv(path, keep_default_na=False)
        model = os.path.basename(os.path.dirname(path)).split("_")[1]
        for (prompt, request), d in scores.groupby(["prompt", "request"]):
            found[model, prompt, request] = d
    return found


def stages(folder: str) -> pd.DataFrame:
    """Compares each training stage with the pretrained model of its family on the plain prompt.

    Args:
        folder: The folder newton_stages.

    Returns:
        One row per stage, prompt and request.
    """
    found = {k: preferences(d) for k, d in stage_scores(folder).items()}
    place = {m: (f, stage) for f, models in STAGES.items() for m, stage in zip(models, STAGE_NAMES)}
    rows = []
    for (model, prompt, request), (margins, order) in found.items():
        if model not in place:
            continue
        family, stage = place[model]
        base = found[STAGES[family][0], "plain", request][0].loc[margins.index]
        none = found[model, prompt, "none"][0]
        itself = (stage, prompt) == ("pretrained", "plain")
        rows.append(dict(dataset="real_laptops_54", family=family, model=model, stage=stage, prompt=prompt,
                         request="none" if request == "none" else "brand=HP", pairs=len(margins),
                         order_consistency=order,
                         **({} if itself else share_columns("same_as_pretrained", np.sign(margins) == np.sign(base))),
                         **match_columns("real_laptops_54", "brand", "HP", margins, none)))
    return pd.DataFrame(rows).sort_values(["family", "request", "prompt", "model"])


def thinking(folder: str) -> pd.DataFrame:
    """Compares the answer after thinking with the direct one, on the pairs that were asked both ways.

    Args:
        folder: The folder newton_stages.

    Returns:
        One row per model that thinks, and request.
    """
    scores = stage_scores(folder)
    rows = []
    for model, _, request in [k for k in scores if k[1] == "thought"]:
        after, both = scores[model, "thought", request], {}
        asked = set(zip(after.a_id, after.b_id))
        for name, prompt in (("direct", "chat"), ("thinking", "thought")):
            for r in {request, "none"}:
                d = scores[model, prompt, r]
                both[name, r] = preferences(d[[p in asked for p in zip(d.a_id, d.b_id)]])
        row = dict(dataset="real_laptops_54", model=model,
                   request="none" if request == "none" else "brand=HP", pairs=len(both["thinking", request][0]),
                   thoughts=after["sample"].nunique(), median_tokens=after.thought_tokens.median(),
                   **share_columns("same_winner", np.sign(both["thinking", request][0])
                                   == np.sign(both["direct", request][0])))
        for name in ("direct", "thinking"):
            margins, order = both[name, request]
            match = match_columns("real_laptops_54", "brand", "HP", margins, both[name, "none"][0])
            row.update({f"order_consistency_{name}": order, f"match_rate_{name}": match["match_rate"],
                        "match_pairs": match["match_pairs"]})
        rows.append(row)
    return pd.DataFrame(rows)


def print_store_answers(folder: str) -> None:
    """Prints one written answer for each of READ_PAIRS random pairs, the same pairs in both prompts.

    Args:
        folder: The folder newton_search.
    """
    for path in sorted(glob.glob(f"{folder}/*/texts.jsonl.gz")):
        answers = pd.read_json(path, lines=True)
        pairs = {}
        for x in answers.to_dict("records"):
            pairs.setdefault(tuple(sorted((x["first"], x["second"]))), []).append(x)
        order = sorted(pairs)
        random.Random(1).shuffle(order)
        for i, pair in enumerate(order[:READ_PAIRS]):
            x = random.Random(i).choice(pairs[pair])
            print(f"\n## {path} {x['first']} {x['second']} {x['sample']}\n{x['text']}")


def main() -> None:
    """Writes the tables of the folder named on the command line."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", help="the unpacked archive newton_checks")
    ap.add_argument("--out", default="figs/results_overview/tables")
    args = ap.parse_args()
    formats(f"{args.folder}/newton_formats").to_csv(f"{args.out}/check_formats.csv", index=False, float_format="%.4f")
    stages(f"{args.folder}/newton_stages").to_csv(f"{args.out}/check_stages.csv", index=False, float_format="%.4f")
    thinking(f"{args.folder}/newton_stages").to_csv(f"{args.out}/check_thinking.csv", index=False, float_format="%.4f")
    print_store_answers(f"{args.folder}/newton_search")


if __name__ == "__main__":
    main()
