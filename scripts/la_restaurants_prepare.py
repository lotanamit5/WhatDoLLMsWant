"""LA restaurants: draws the 400 restaurants once and writes the frozen choice. No GPU.

    python scripts/la_restaurants_prepare.py <matched_restaurants.csv.gz>

The argument is the table of Google Maps listings matched by name and address with the seat ranges of LA County's
restaurant list (September 30, 2026). The match was made outside this repo and is not in git, so this script is the
record of how the restaurants were drawn. No other step needs it.

Writes to data/la_restaurants/design/:
    rows.csv        id, source_row (the line of Google's file), area, seats
    filters.csv     how many restaurants are left after each filter
    items.sha256    the checksum of items.csv, which build() makes
"""
import gzip
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.domains import DOMAINS, _restaurant_line

MATCHED_SHA256 = "47628f8747ef92ffd94225460e9be07f665e5051d205fa524b178cce27f42e56"    # the table the draw was made from
SEED = 0
PER_AREA = 100
RADIUS_KM = 5
# The densest circle, then the next densest whose center is at least 10 km from the earlier ones, so none overlap.
CENTERS = {"Central Los Angeles": (34.066, -118.279), "Santa Monica": (34.020, -118.454),
           "Sherman Oaks": (34.165, -118.414), "Lawndale": (33.873, -118.357)}


def usable(matched: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Keeps the restaurants that people can eat in and whose features are known.

    Args:
        matched: The matched table.

    Returns:
        The restaurants that pass every filter, and how many are left after each one.
    """
    copies = matched.google_name.map(matched.google_name.value_counts())
    filters = {
        "matched in both lists": pd.Series(True, index=matched.index),
        "not marked closed": ~matched.state.fillna("").str.contains("Permanently|Temporarily"),
        "has a price level": matched.price.notna(),
        "has a cuisine": matched.cuisine.notna(),
        "10 or more reviews": matched.num_of_reviews >= 10,
        "dine-in listed": matched.attributes.str.contains('"Dine-in"', na=False),
        "fewer than 5 places of that name": copies < 5,
    }
    keep = pd.DataFrame(filters).cumprod(axis=1).astype(bool)
    return matched[keep.iloc[:, -1]], keep.sum().rename("left").rename_axis("filter").reset_index()


def distance_km(places: pd.DataFrame, center: tuple[float, float]) -> pd.Series:
    """Measures the distance of each place from a center, in km, on a flat map that is good enough for 5 km.

    Args:
        places: A table with `lat` and `lon`.
        center: The latitude and the longitude of the center.

    Returns:
        One distance per place.
    """
    north = np.radians(places.lat - center[0])
    east = np.radians(places.lon - center[1]) * np.cos(np.radians(center[0]))
    return 6371 * np.hypot(north, east)


def main(path: str) -> None:
    """Draws the restaurants of every area and writes the frozen files.

    Args:
        path: The matched table.
    """
    data = DOMAINS["la_restaurants"]
    assert not os.path.exists(data.design("rows.csv")), "rows.csv exists - a frozen design is written once"
    assert hashlib.sha256(open(path, "rb").read()).hexdigest() == MATCHED_SHA256, f"{path} is not the table of the draw"
    pool, filters = usable(pd.read_csv(path))
    data.listings([])                                   # downloads the pinned file on first use
    wanted, line_of = set(pool.gmap_id), {}
    with gzip.open(data.design("source/meta-California.json.gz"), "rt") as lines:
        for i, line in enumerate(lines):
            gmap_id = json.loads(line)["gmap_id"]
            if gmap_id in wanted:
                line_of.setdefault(gmap_id, i)          # a few listings are in the file twice
    pool = pool.assign(source_row=pool.gmap_id.map(line_of))
    shown = data.listings(pool.source_row.tolist())
    pool = pool.merge(shown.assign(line=shown.apply(_restaurant_line, axis=1))[["source_row", "line"]], on="source_row")

    rng, chosen, used = np.random.default_rng(SEED), [], set()
    for area, center in CENTERS.items():
        near = pool[distance_km(pool, center) < RADIUS_KM]
        filters.loc[len(filters)] = [f"within {RADIUS_KM} km of {area}", len(near)]
        near = near.iloc[rng.permutation(len(near))]
        near = near[~near.line.isin(used)].drop_duplicates("line").head(PER_AREA)       # no two items look the same
        assert len(near) == PER_AREA, f"{area} has only {len(near)} restaurants that look different"
        used |= set(near.line)
        chosen.append(near.assign(area=area))
    rows = pd.concat(chosen)[["source_row", "area", "seats"]].reset_index(drop=True)
    rows.insert(0, "id", rows.index)
    rows.to_csv(data.design("rows.csv"), index=False)
    filters.to_csv(data.design("filters.csv"), index=False)
    data.build()
    digest = hashlib.sha256(open(data.design("items.csv"), "rb").read()).hexdigest()
    open(data.design("items.sha256"), "w").write(digest + "\n")
    print(filters.to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1])
