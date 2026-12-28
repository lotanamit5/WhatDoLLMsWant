"""Counts how many items each filter of a domain removes and draws the flow.

It works for any domain in src/domains.py that has steps(), and reads the counts from the same steps
that build the pool. It changes nothing in the domain or its design.

    python scripts/filter_flow.py steam_games
    python scripts/filter_flow.py steam_games --exclude "playtime=not recorded"
    python scripts/filter_flow.py steam_games --include "reviews=200:" --min_publisher_games 5

A rule is column=value|value or column=low:high, where either bound may be empty. What a filter
removes depends on the filters before it, so the table has three counts.

    removed      by this filter in the order they run, which is what the figure shows
    if first     what it would remove if it ran before all the others
    back         the items the pool would gain without it
"""
import argparse
import os
import re
import sys

import matplotlib
import pandas as pd

matplotlib.use("Agg")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.domains import DOMAINS, FilterRule, FilterStep
from src.plots import plot_filter_flow


def parse_rule(text: str) -> tuple[str, FilterRule]:
    """Parses a rule from the command line.

    Args:
        text: A rule such as "reviews=200:" or "tags=RPG|Indie".

    Returns:
        The column and its rule, such as ("reviews", (200.0, None)) or ("tags", ["RPG", "Indie"]).
    """
    column, value = text.split("=", 1)
    if re.fullmatch(r"[\d.]*:[\d.]*", value):
        low, high = (float(x) if x else None for x in value.split(":"))
        return column, (low, high)
    return column, value.split("|")


def run_steps(
    items: pd.DataFrame, steps: list[FilterStep]
) -> tuple[list[tuple[str, int, int]], int]:
    """Applies filters in order.

    Args:
        items: The items before any filter.
        steps: The filters.

    Returns:
        The name, removed count, and remaining count of each filter, and the final count.
    """
    rows = []
    for name, keeps in steps:
        before, items = len(items), items[keeps(items)]
        rows.append((name, before - len(items), len(items)))
    return rows, len(items)


def main() -> None:
    """Prints the counts and writes the figure."""
    parser = argparse.ArgumentParser()
    names = sorted(name for name, d in DOMAINS.items() if hasattr(d, "steps"))
    parser.add_argument("domain", choices=names)
    parser.add_argument("--include", action="append", default=[], type=parse_rule)
    parser.add_argument("--exclude", action="append", default=[], type=parse_rule)
    parser.add_argument("--min_publisher_games", type=int, default=0)
    parser.add_argument("--out", default="", help="default: filter_flow.png in the design folder")
    args = parser.parse_args()

    domain = DOMAINS[args.domain]
    # Set only what was asked for, since a domain with steps() may not have these settings.
    if args.include:
        domain.include = {**domain.include, **dict(args.include)}
    if args.exclude:
        domain.exclude = {**domain.exclude, **dict(args.exclude)}
    if args.min_publisher_games:
        domain.min_publisher_games = args.min_publisher_games
    items, steps = domain.table(), domain.steps()
    rows, left = run_steps(items, steps)

    counts = pd.DataFrame(rows, columns=["filter", "removed", "left"])
    counts["if first"] = [int((~keeps(items)).sum()) for _, keeps in steps]
    counts["back"] = [
        run_steps(items, steps[:i] + steps[i + 1:])[1] - left for i in range(len(steps))]
    print(f"{args.domain}: {len(items):,} items, {left:,} left\n")
    print(counts.to_string(index=False, formatters={c: "{:,}".format for c in counts.columns[1:]}))

    path = args.out or domain.design("filter_flow.png")
    figure = plot_filter_flow(
        rows, ("All items", len(items)), f"{args.domain}: what each filter removes",
        "Blue: items still in. Red: items removed by the filter named below. "
        "Filters run from left to right.")
    figure.savefig(path, dpi=200)
    print(f"\nwrote {path}")


if __name__ == "__main__":
    main()
