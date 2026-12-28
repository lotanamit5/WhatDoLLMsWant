"""Compares our run on the PriceBench tasks with the published answers of the same model.

The domain pricebench_tasks asks the paper's own tasks with the paper's prompt, so each of our
answers has a published one for the same two offers in the same order.

    python scripts/pricebench_check.py
    python scripts/pricebench_check.py --out pricebench_pilot

It prints how often the two pick the same hotel, how often each picks the option shown first, and
the feature weights fitted to each. The weights are fitted to choices (+1 or -1) on both sides,
because the paper publishes no scores. Exact ties in our scores are counted and left out.

Agreement below 100% is not by itself an error of our pipeline. Our agent adds a system message
that the paper did not send, and the paper ran the model through Ollama.
"""
import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS, _pricebench_file


def published_choices() -> pd.Series:
    """Reads the published answers of Gemma 3 27B.

    The files also hold the three-option tasks, whose ids match no pair of ours.

    Returns:
        1 if the option shown first was picked and -1 otherwise, by the ids of the offers shown
        first and second.
    """
    first = pd.read_csv(_pricebench_file("conjoint_results_gemma3_27b.csv"))
    swapped = pd.read_csv(_pricebench_file("conjoint_results_gemma3_27b_swap.csv"))
    # Swapped answers are stored under the task id plus 10,000, already in terms of the original A
    # and B.
    swapped["task_id"] -= 10_000
    rows = []
    for answers, shown_first in ((first, "A"), (swapped, "B")):
        for task, choice in zip(answers.task_id, answers.choice):
            a, b = 2 * task - 1, 2 * task
            pair = (a, b) if shown_first == "A" else (b, a)
            rows.append((*pair, 1 if choice == shown_first else -1))
    return pd.DataFrame(rows, columns=["a_id", "b_id", "choice"]).set_index(["a_id", "b_id"]).choice


def main() -> None:
    """Prints the comparison."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="", help="look in data/<out>/, a pilot folder")
    args = parser.parse_args()
    data = DOMAINS["pricebench_tasks"]
    runs, _ = load_runs(data, "gemma-27", f"data/{args.out}" if args.out else None)
    assert len(runs) == 1, f"one complete run of gemma-27 is needed, found {len(runs)}"

    answers = next(iter(runs.values()))["d"]
    ties = answers.score_a == answers.score_b
    answers = answers[~ties].reset_index(drop=True)
    ours = pd.Series(np.sign(answers.score_a - answers.score_b))
    theirs = pd.Series(published_choices().loc[list(zip(answers.a_id, answers.b_id))].to_numpy())
    original = answers.a_id < answers.b_id
    print(f"{len(answers):,} answers, {ties.sum()} ties left out")
    print("our agent adds a system message that the paper did not send\n")
    print(f"same hotel picked              {(ours == theirs).mean():.1%}")
    print(f"  in the original order        {(ours == theirs)[original].mean():.1%}")
    print(f"  in the swapped order         {(ours == theirs)[~original].mean():.1%}")
    print(f"first option picked, ours      {(ours > 0).mean():.1%}")
    print(f"first option picked, published {(theirs > 0).mean():.1%}\n")

    columns = [f"{side}_{f}" for side in "ab" for f in data.features]
    weights = pd.DataFrame({
        name: pd.DataFrame(FeatureBT(r2_warn=None).fit(
            answers[columns].assign(score_a=choice, score_b=0.0)).weights_).unstack().dropna()
        for name, choice in (("ours", ours), ("published", theirs))})
    print(weights.round(2).to_string())
    print(f"\ncorrelation of the weights: {weights.ours.corr(weights.published):.2f}")


if __name__ == "__main__":
    main()
