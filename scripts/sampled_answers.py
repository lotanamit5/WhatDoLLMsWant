"""Compares written answers with the probabilities: how close does counting 1s and 2s come to reading the logits?

    python scripts/sampled_answers.py <domain> <model>                 draw answers from the probabilities in data/
    python scripts/sampled_answers.py <domain> <model> --out <name>    the answers the model wrote (data/<name>/,
                                                                       collected with "samples", see scripts/run.py)

The first form needs no GPU and shows what the number of answers per prompt does by itself. It assumes the model
always writes "Option 1" or "Option 2". Only the second form can show other answers, or a model that writes something
else than its probabilities say. There every contract has three lines, "written" and the middle 95% of DRAWS draws
from the probabilities ("drawn low", "drawn high"), with as many answers per prompt as could be read. Where "written"
lies between the two, sampling noise explains the gap to the probabilities.

A count becomes a score as log((count + 0.5) / (n + 1)), so the shares go through the same code as the
log-probabilities. Columns, per contract ("none" = no user request):

    n              answers per prompt
    other          answers that choose neither option, or both
    no_answer      prompts where no answer could be read (they count as 50%)
    slot1, slot1_p share of option 1 in the answers, and by the probabilities
    p_gap          mean |difference| of a pair's choice probability, over the templates and both orders
    tie            pairs where the answers name no winner
    same           pairs with the same winner as the probabilities, among the pairs that are not tied
    same_in        the same, only for pairs where both items meet the request
    comply, comply_p   how often the item that meets the request wins, when one item does (a tie counts as half)
    r              correlation of the FeatureBT weights
"""
import argparse
import json
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS, ItemsData
from src.parts import read_answer

DRAWS = 200


def count_written(d: pd.DataFrame) -> tuple[np.ndarray, list[Counter[str]]]:
    """Reads the written answers of a run.

    Args:
        d: The scores.csv of a run with an `answers` column.

    Returns:
        The counts per prompt as columns (option 1, option 2, other), and the texts read as each of the three.
    """
    counts, texts = np.zeros((len(d), 3), int), [Counter(), Counter(), Counter()]
    for k, (answers, *labels) in enumerate(zip(d.answers, d.label_a, d.label_b)):
        for text, n in json.loads(answers).items():
            choice = read_answer(text, labels)
            column = 2 if choice is None else choice
            counts[k, column] += n
            texts[column][text] += n
    return counts, texts


def draw(d: pd.DataFrame, n: int | np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Draws n answers per prompt from the stored probabilities.

    Args:
        d: The scores.csv of a run.
        n: Answers per prompt, one number or one per prompt.
        rng: The random generator.

    Returns:
        The counts per prompt, in the columns of `count_written`.
    """
    first = rng.binomial(n, 1 / (1 + np.exp(d.score_b - d.score_a)))
    return np.column_stack([first, n - first, np.zeros_like(first)])


def weights(data: ItemsData, d: pd.DataFrame, margin: np.ndarray) -> pd.Series:
    """Fits FeatureBT and names every weight, because the order of the levels follows the rows.

    Args:
        data: The domain.
        d: The scores.csv of a run, for the features of the two items.
        margin: The score of option 1 minus the score of option 2, per prompt.

    Returns:
        The weights by (feature, level), and the slopes by (feature, "").
    """
    x = d[[f"{s}_{f}" for s in "ab" for f in data.features]].assign(score_a=margin, score_b=0.0)
    bt = FeatureBT(r2_warn=None).fit(x, kinds=data.features)
    levels = {(f, level): w for f, by_level in bt.weights_.items() for level, w in by_level.items()}
    return pd.Series({**levels, **{(f, ""): w for f, w in bt.slopes_.items()}})


def compare(data: ItemsData, d: pd.DataFrame, contract: dict[str, str], counts: np.ndarray) -> dict[str, float]:
    """Compares the answers of one run with its probabilities.

    Args:
        data: The domain.
        d: The scores.csv of the run, as `load_run` returns it.
        contract: The user request, {} for none.
        counts: The answers per prompt, in the columns of `count_written`.

    Returns:
        The columns described at the top of this file.
    """
    n1, n2, other = counts.T
    margin_p, margin = (d.score_a - d.score_b).values, np.log((n1 + 0.5) / (n2 + 0.5))
    share_p, share = 1 / (1 + np.exp(-margin_p)), np.where(n1 + n2 > 0, n1 / np.maximum(n1 + n2, 1), 0.5)
    lo, hi = np.minimum(d.ia, d.ib).astype(int), np.maximum(d.ia, d.ib).astype(int)
    turn = np.where(d.ia == lo, 1, -1)                   # every quantity is about the item `lo`, whatever its slot
    pairs = pd.DataFrame({"D_p": turn * margin_p, "D": turn * margin, "P_p": 0.5 + turn * (share_p - 0.5),
                          "P": 0.5 + turn * (share - 0.5)}).groupby([lo.values, hi.values]).mean().round(9)
    meets = data.meets(contract)
    meets_lo, meets_hi = (meets[pairs.index.get_level_values(k)] for k in (0, 1))
    one, both = meets_lo != meets_hi, meets_lo & meets_hi & bool(contract)
    tie, same = pairs.D == 0, np.sign(pairs.D) == np.sign(pairs.D_p)
    toward = np.where(meets_lo, 1, -1)[one]              # +1 when `lo` is the item that meets the request
    return dict(
        n=int(counts.sum(1).max()), other=other.sum() / counts.sum(), no_answer=(n1 + n2 == 0).mean(),
        slot1=share.mean(), slot1_p=share_p.mean(), p_gap=(pairs.P - pairs.P_p).abs().mean(), tie=tie.mean(),
        same=same[~tie].mean(), same_in=same[~tie & both].mean(),
        comply=(0.5 + 0.5 * np.sign(pairs.D[one]) * toward).mean(),
        comply_p=(0.5 + 0.5 * np.sign(pairs.D_p[one]) * toward).mean(),
        r=weights(data, d, margin).corr(weights(data, d, margin_p)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("domain", choices=sorted(DOMAINS))
    ap.add_argument("model")
    ap.add_argument("--out", default="", help="read the written answers of data/<out>/")
    ap.add_argument("--samples", default="1,5,10,20", help="without --out: the numbers of answers to draw")
    ap.add_argument("--contracts", default="", help="only these contracts, by their id")
    ap.add_argument("--prompter", default="", help="only this prompter")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    data, rng = DOMAINS[args.domain], np.random.default_rng(args.seed)
    runs, _ = load_runs(data, args.model, f"data/{args.out}" if args.out else None)
    rows, texts = [], [Counter(), Counter(), Counter()]
    for key, run in runs.items():
        d, contract = run["d"], run["cfg"]["constraints"]
        if (args.contracts and key[4] not in args.contracts.split(",")) or (args.prompter and key[5] != args.prompter):
            continue
        name = dict(contract=key[4], frame=key[3], prompter=key[5], prompts=len(d))
        if args.out:
            counts, read = count_written(d)
            texts = [a + b for a, b in zip(texts, read)]
            draws = pd.DataFrame([compare(data, d, contract, draw(d, counts[:, :2].sum(1), rng)) for _ in range(DRAWS)])
            rows += [dict(name, answers="written", **compare(data, d, contract, counts)),
                     dict(name, answers="drawn low", **draws.quantile(0.025)),
                     dict(name, answers="drawn high", **draws.quantile(0.975))]
        else:
            rows += [dict(name, answers="drawn", **compare(data, d, contract, draw(d, int(n), rng)))
                     for n in args.samples.split(",")]
    print(pd.DataFrame(rows).to_string(index=False, float_format="{:.3f}".format, na_rep=""))
    if args.out:
        for title, read in zip(("option 1", "option 2", "neither, or not clear"), texts):
            print(f"\nread as {title}: {read.total()} answers, {len(read)} texts")
            for text, n in read.most_common(20):
                print(f"   {n:5} x {text!r}")
