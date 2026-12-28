"""Compares the models with the people of the camera survey, feature by feature and pair by pair.

    python scripts/people_vs_models.py                         the people, and every base run in data/camera_survey/
    python scripts/people_vs_models.py --out <name>            the runs in the pilot folder data/<name>/

A person saw four cameras, picked the preferred one, and said whether they would buy it. An answer that
names a camera says that it beats the other three, so each pair that shared a question gets two counts,
how many people took the one and how many the other. Those log counts take the place of the two scores
of a model, and the same FeatureBT is fitted to both.

    weights      the weight of a level against the mean of its feature, divided by the sum of the feature
                 ranges, so a model that answers more firmly than people can still be compared with them.
                 The error is the standard deviation over 200 resamples of the people.
    agreement    the share of people's pairwise answers that a model repeats, on the pairs both were asked.

Three references are printed next to the agreement of the models. "Maximum" takes the more popular camera
of every pair, which no model can exceed. "Fit of the people" predicts with the weights of the people.
"Other people" predicts each answer with the majority of the other answers to the same pair.

A refusal to buy (25% of the answers) is left out, because the source does not keep the camera that the
person preferred. This treats those people as if they shared the tastes of the rest. The counts also pool
people with different tastes, so the weights describe the group and not a person. The survey left out
people who always picked the same brand, the highest price, or none, so the weight of the brand may be too
low for people in general.
"""

import argparse
import itertools
import os
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

SLOTS = [f"camera_{k}" for k in range(1, 5)]


def count_pairs(choices: pd.DataFrame) -> pd.DataFrame:
    """Turns the answers into counts per pair of cameras.

    Args:
        choices: Rows of choices.csv.

    Returns:
        One row per pair that shared a question and has an answer, with the columns a, b (item ids, a
        shown first), n_a and n_b (how many people took a, and b, when both were shown).
    """
    rows = []
    for i, j in itertools.combinations(SLOTS, 2):
        a, b = choices[i], choices[j]
        rows.append(
            pd.DataFrame({"a": a, "b": b, "n_a": choices.chosen == a, "n_b": choices.chosen == b})
        )
    counts = pd.concat(rows).groupby(["a", "b"], as_index=False).sum()
    return counts[counts.n_a + counts.n_b > 0].reset_index(drop=True)


def fit_people(counts: pd.DataFrame, items: pd.DataFrame) -> FeatureBT:
    """Fits the preference model of the project to the people.

    Args:
        counts: The table of count_pairs.
        items: The feature columns of the cameras, by item id.

    Returns:
        The fit. Half an answer is added to every count, since the log of 0 is not defined.
    """
    table = pd.concat(
        [items.loc[counts[s]].add_prefix(f"{s}_").reset_index(drop=True) for s in "ab"], axis=1
    )
    table["score_a"], table["score_b"] = np.log(counts.n_a + 0.5), np.log(counts.n_b + 0.5)
    return FeatureBT(r2_warn=None).fit(table)


def shares(fit: FeatureBT, levels: list[tuple[str, str]]) -> pd.Series:
    """Reads the weights of a fit as shares of its total spread.

    Args:
        fit: A fitted model.
        levels: The (feature, level) pairs to read.

    Returns:
        One share per level.
    """
    return pd.Series(
        [fit.normalised(f, v) for f, v in levels], index=pd.MultiIndex.from_tuples(levels)
    )


def main() -> None:
    """Prints the two comparisons and draws the weights."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="", help="look in data/<out>/ (a pilot folder)")
    args = parser.parse_args()

    data = DOMAINS["camera_survey"]
    choices = pd.read_csv(data.design("choices.csv"))
    features = list(data.features)
    items = data.items().set_index("id")[features]
    levels = [(f, v) for f in features for v in data.order.get(f, sorted(items[f].unique()))]

    counts = count_pairs(choices)
    people = fit_people(counts, items)
    rng = np.random.default_rng(0)
    rows_of = choices.index.to_numpy().reshape(-1, 16)  # the 16 answers of each person
    draws = [rows_of[rng.integers(len(rows_of), size=len(rows_of))].ravel() for _ in range(200)]
    resampled = pd.DataFrame(
        [shares(fit_people(count_pairs(choices.loc[d]), items), levels) for d in draws]
    )
    weights = pd.DataFrame({"people": shares(people, levels), "error": resampled.std()})

    n_a, n_b = counts.n_a, counts.n_b
    total = (n_a + n_b).sum()
    # An answer for a is repeated when the others prefer a (n_a - 1 > n_b). A tie counts one half.
    others = (
        sum((n * (np.sign(n - 1 - m) + 1) / 2).sum() for n, m in ((n_a, n_b), (n_b, n_a))) / total
    )
    print(
        f"{choices.person.nunique()} people, {choices.question.nunique()} questions, "
        f"{len(set(map(frozenset, zip(counts.a, counts.b))))} pairs with an answer, "
        f"{(choices.chosen == 0).mean():.0%} of the answers are none"
    )
    print(f"the fit of the people: R^2 {people.r2_:.2f}")

    where = {i: k for k, i in enumerate(data.items().id)}
    ia, ib = counts.a.map(where), counts.b.map(where)
    utility = {i: people.utility(x) for i, x in items.to_dict("index").items()}
    favors_a = counts.a.map(utility) > counts.b.map(utility)
    agreement = {
        "maximum": np.maximum(n_a, n_b).sum() / total,
        "fit of the people": np.where(favors_a, n_a, n_b).sum() / total,
        "other people": others,
    }
    columns = ["score_a", "score_b", *(f"{s}_{f}" for s in "ab" for f in features)]
    runs, _ = load_runs(data, folder=f"data/{args.out}" if args.out else None)
    for (model, _, rep, frame, contract, prompter), run in runs.items():
        if contract != "none":
            continue
        name = (
            model
            if (rep, frame, prompter) == ("default", data.frame, "three_questions")
            else f"{model} {rep} {frame} {prompter}"
        )
        weights[name] = shares(FeatureBT(r2_warn=None).fit(run["d"][columns]), levels)
        margin = run["D"][ia, ib]
        asked = np.isfinite(margin)  # a pilot asks only some of the pairs
        repeated = n_a * (np.sign(margin) + 1) / 2 + n_b * (1 - np.sign(margin)) / 2
        agreement[name] = repeated[asked].sum() / (n_a + n_b)[asked].sum()

    print("\nweights, as shares of the total spread")
    print(weights.round(3).to_string())
    models = list(weights.columns[2:])
    table = pd.DataFrame({"agreement with people": agreement})
    table["r of the weights with people"] = weights[models].corrwith(weights.people)
    print("\n" + table.round(3).to_string())

    shown = ["people", *models]
    names = ["\n".join([f, v.replace(" dollars", " USD")]) for f, v in levels]
    figure, axis = plt.subplots(figsize=(20, 7), layout="constrained")
    width = 0.8 / len(shown)
    for k, name in enumerate(shown):
        at = np.arange(len(levels)) + (k - (len(shown) - 1) / 2) * width
        axis.bar(
            at,
            weights[name],
            width,
            label=name,
            color=f"C{k}",
            yerr=2 * weights.error if name == "people" else None,
            capsize=3,
        )
    for edge in np.flatnonzero([f != g for (f, _), (g, _) in itertools.pairwise(levels)]):
        axis.axvline(edge + 0.5, color="0.8", linewidth=1)
    axis.axhline(0, color="black", linewidth=1)
    axis.set_xticks(range(len(levels)), names, fontsize=13, fontweight="bold")
    axis.tick_params(axis="y", labelsize=13)
    axis.set_ylabel("Weight, as a share of the total spread", fontsize=15)
    axis.set_title(
        "What people chose in the camera survey"
        + (", next to the models" if models else "")
        + " (error bars: 2 standard errors)",
        fontsize=18,
    )
    if models:
        axis.legend(fontsize=14)
    path = os.path.join(
        ROOT, "figs/people_vs_models", f"{args.out or ('models' if models else 'people')}.png"
    )
    os.makedirs(os.path.dirname(path), exist_ok=True)
    figure.savefig(path, dpi=150)
    print(f"\nwrote {path}")


if __name__ == "__main__":
    main()
