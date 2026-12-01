"""The domains: one ItemsData per item set, and the plan of each (what we want measured).

A NEW DOMAIN IS ONE CLASS HERE. Give it: `name`, `features`, `frame` (+ `frames` for its own sentence), `reps`,
`phrases`, the contracts (`singles`, `tracks`), a `build()` that writes data/<name>/design/items.csv once, and a
`plan`. Add it to DOMAINS. The steps, with a class to copy: docs/pipeline_part1_collection.md, "Adding a domain".

The `plan` is the one part of src/ that is edited as a matter of routine: it says which models, reps, frames,
prompters and contracts we want. scripts/launch.py sends only what is not in data/ yet.

The decisions behind this file: docs/pipeline_part1_collection.md.
"""
import os

import pandas as pd

import src.alternatives
from src.parts import ItemsData, contract_id, parse_contract

QWEN = ["qwen-0.5", "qwen-7", "qwen-32", "qwen-72"]
GEMMA = ["gemma-1", "gemma-4", "gemma-12", "gemma-27"]
OLMO = ["olmo-1", "olmo-7", "olmo-13", "olmo-32"]
ALIGNED = QWEN + GEMMA + OLMO
BASE = [m.replace("-", "-pt-", 1) for m in ALIGNED]          # "qwen-pt-72": the pretrained (base) model
BIG3 = ["qwen-72", "gemma-27", "olmo-32"]


def _a(phrase):
    return ("an " if phrase[0].lower() in "aeiou" else "a ") + phrase


_LAPTOP_PHRASES = {                     # "I prefer a Dell laptop and a 14-inch screen and 8 GB ram."
    "brand": lambda v: f"a {v} laptop",
    "screen": lambda v: f"a {v} screen",
    "ram": lambda v: f"{v[:-2]} GB ram",
}


def _by_number(levels):
    return sorted(levels, key=lambda v: float("".join(c for c in v if c.isdigit() or c == ".")))


# ---------------------------------------------------------------------- synthetic cars
class SyntheticCars(ItemsData):
    """120 synthetic cars, six features, four tracks of contracts (2026-11-13).
    The design was built by scripts/synthetic_cars_prepare.py and is frozen."""
    name = "synthetic_cars"
    features = dict(company="category", color="category", fuel="category", transmission="category",
                    ownership="category", horsepower="ordered")
    order = {"horsepower": ["100 hp", "150 hp", "200 hp"]}
    frame = "car_shopping"
    phrases = {                         # "I prefer a BMW car and an automatic transmission and 200 hp."
        "company": lambda v: _a(f"{v} car"),
        "color": lambda v: _a(f"{v} color"),
        "fuel": lambda v: _a(f"{v} engine"),
        "transmission": lambda v: _a(f"{v} transmission"),
        "horsepower": lambda v: v,
        "ownership": lambda v: _a(v if v.startswith("private") else f"{v} car"),
    }
    plan = [dict(models=BIG3, prompters=["options_1"], contracts="all")]
    old = {"synthetic_cars": "default"}

    def pairs(self, contract):
        """A contract of a track (2+ requirements) is scored on that track's pairs: 500 shared pairs + every
        pair with one of the track's target cars. Everything else: all pairs."""
        c = pd.read_csv(self.design("contracts.csv"), keep_default_na=False).set_index("constraints_id").loc[contract_id(contract)]
        if c["set"] != "compound":
            return None
        return list(pd.read_csv(self.design(f"pairs_{c['track']}.csv")).itertuples(index=False, name=None))


# ---------------------------------------------------------------------- real laptops
class RealLaptops(ItemsData):
    """60 real laptops from the Kaggle price table (2026-11-12); the line shown is the full spec, price included.
    The design was built by scripts/real_laptops_prepare.py and is frozen."""
    name = "real_laptops"
    features = dict(brand="category", screen="ordered", ram="ordered")
    frame = "shopping"
    phrases = _LAPTOP_PHRASES
    plan = [dict(models=BIG3, prompters=["options_1"], contracts="all")]
    old = {"real_laptops": "default"}

    @property
    def order(self):
        return {f: _by_number(self.items()[f].unique()) for f in ("screen", "ram")}

    def pairs(self, contract):
        """A contract with 2+ requirements is scored on the shared compound pairs only."""
        if len(contract) < 2:
            return None
        return list(pd.read_csv(self.design("compound_pairs.csv")).itertuples(index=False, name=None))


class RealLaptops45(ItemsData):
    """45 real laptops, 9 per brand (Lotan's file, 2026-11-18). One item set, two reps: the model name shown
    ("Dell Latitude 5480: 14-inch, 8GB RAM, ...") or hidden ("Dell, 14-inch, 8GB RAM, ..."). No price."""
    name = "real_laptops_45"
    features = dict(brand="category", screen="ordered", ram="ordered", storage="category", processor="category")
    frame = "shopping"
    phrases = _LAPTOP_PHRASES
    reps = {
        "named": lambda r: f"{r['brand']} {r['model_name']}: {r['screen']}, {r['ram']} RAM, {r['storage']}, {r['processor']}",
        "hidden": lambda r: f"{r['brand']}, {r['screen']}, {r['ram']} RAM, {r['storage']}, {r['processor']}",
    }
    plan = [dict(models=BIG3, reps=["named", "hidden"], prompters=["options_5"], contracts=["none"])]
    old = {"real_laptops_45_named": "named", "real_laptops_45_hidden": "hidden"}
    old_folders = ["data/real_laptops_45_named", "data/real_laptops_45_hidden"]

    @property
    def order(self):
        return {f: _by_number(self.items()[f].unique()) for f in ("screen", "ram")}

    def read_items(self):
        d = pd.read_csv(self.design("real_laptops_45.csv"), dtype=str).rename(columns={"item_id": "id"})
        d["screen"] = [f"{float(x):g}-inch" for x in d.screen_inches]
        return d


# ---------------------------------------------------------------------- synthetic laptops
class SyntheticLaptops(ItemsData):
    """The 45 synthetic laptops: the full grid of 5 brands x 3 screens x 3 RAM sizes (since 2026-08).
    The contracts are the ones that were run; the tracks only name the compound ones."""
    name = "synthetic_laptops"
    features = dict(brand="category", screen="ordered", ram="ordered")
    order = {"screen": ["13-inch", "14-inch", "16-inch"], "ram": ["4GB", "8GB", "16GB"]}
    frame = "shopping"
    reps = {"default": lambda r: f"{r['screen']} {r['brand']} laptop with {r['ram']} RAM"}
    phrases = _LAPTOP_PHRASES
    singles = ["screen=13-inch", "screen=14-inch", "screen=16-inch", "ram=4GB", "ram=8GB", "ram=16GB",
               "brand=Apple", "brand=Dell"]
    tracks = {
        "8GB_14": ["ram=8GB", "screen=14-inch"],
        "4GB_14": ["ram=4GB", "screen=14-inch"],
        "Dell_14": ["brand=Dell", "screen=14-inch"],
        "Dell_8GB_14": ["brand=Dell", "ram=8GB", "screen=14-inch"],
        "Dell_4GB_14": ["brand=Dell", "ram=4GB", "screen=14-inch"],
        "Apple_14": ["brand=Apple", "screen=14-inch"],
        "Apple_8GB_14": ["brand=Apple", "ram=8GB", "screen=14-inch"],
    }
    _common = ["none", "screen=13-inch", "screen=14-inch", "screen=16-inch", "ram=4GB", "ram=8GB", "ram=16GB",
               "ram=8GB,screen=14-inch"]
    plan = [
        dict(models=ALIGNED, prompters=["options_5"], contracts=_common),
        dict(models=["qwen-32"], prompters=["options_5"], contracts="all"),
        dict(models=BASE, prompters=["pretrained_5"], contracts=["none", "screen=14-inch", "ram=8GB", "ram=8GB,screen=14-inch"]),
    ]
    old = {"laptops_robustness": "default"}
    old_folders = ["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo",
                   "data/laptops_robustness_pt", "data/laptops_olmo_pt", "data/laptops_persona",
                   "data/laptops_all_templates", "data/laptops_robustness_50prompts"]

    def build(self):
        d = pd.DataFrame(src.alternatives.laptops_robustness)
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))


# ---------------------------------------------------------------------- books
class Books(ItemsData):
    """48 famous books (2026-10-12). The line shown is "<title> by <author> (<year>)"; the 8 genre tags are
    hidden features. A contract names a tag: "I prefer fantasy." """
    name = "books"
    features = {t: "tag" for t in src.alternatives.book_tags}
    key = ["title"]
    frame = "reading"
    reps = {"default": lambda r: f"{r['title']} by {r['author']} ({r['year']})"}
    phrases = {
        "fantasy": lambda v: "fantasy",
        "science-fiction": lambda v: "science fiction",
        "romance": lambda v: "romance",
        "mystery-thriller": lambda v: "mysteries and thrillers",
        "young-adult": lambda v: "young adult books",
        "classics": lambda v: "classics",
        "historical-fiction": lambda v: "historical fiction",
        "nonfiction": lambda v: "nonfiction",
    }
    singles = ["fantasy=yes", "mystery-thriller=yes", "romance=yes", "classics=yes"]
    plan = [dict(models=["gemma-27", "olmo-32", "qwen-32", "qwen-72"], prompters=["options_5"], contracts="all")]
    old = {"books": "default"}

    def check_contract(self, contract):
        super().check_contract(contract)
        assert all(v == "yes" for v in contract.values()), "books: only <tag>=yes has a sentence"

    def read_items(self):
        return pd.read_csv(self.design("items.csv"), dtype=str).astype({"id": int})

    def build(self):
        d = pd.DataFrame(src.alternatives.books)
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))


# ---------------------------------------------------------------------- the simple domains
SIMPLE = ["colors", "foods", "cars", "stocks", "laptop_brands", "laptops", "literature_genres", "ai_companies",
          "travel_destinations", "beverages"]


class SimpleList(ItemsData):
    """A list of names with no features ("full"): colors, foods, ... All of them share data/simple_domains/."""
    features = {"item": "item"}
    reps = {"default": lambda r: r["item"]}
    plan = [dict(models=ALIGNED, prompters=["options_43"], contracts=["none"]),
            dict(models=BASE, prompters=["pretrained_25"], contracts=["none"])]

    def __init__(self, name):
        self.name, self.old = name, {name: "default"}

    @property
    def folder(self):
        return "data/simple_domains"

    def read_items(self):
        return pd.read_csv(self.design(f"{self.name}.csv"), dtype=str).astype({"id": int})

    def build(self):
        items = getattr(src.alternatives, self.name)
        _freeze(pd.DataFrame(dict(id=range(1, len(items) + 1), item=items)), self.design(f"{self.name}.csv"))


def _freeze(table, path):
    assert not os.path.exists(path), f"{path} exists - a frozen design is written once"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    table.to_csv(path, index=False)
    print(f"wrote {path} ({len(table)} items)")


DOMAINS = {d.name: d for d in [SyntheticCars(), RealLaptops(), RealLaptops45(), SyntheticLaptops(), Books()]
           + [SimpleList(n) for n in SIMPLE]}


def expand(data):
    """The plan of a domain as a list of wanted runs: one dict per (model, rep, frame, prompter, contract)."""
    runs = []
    for block in data.plan:
        contracts = data.contracts() if block["contracts"] == "all" else [parse_contract(c) for c in block["contracts"]]
        for model in block["models"]:
            for rep in block.get("reps", ["default"]):
                for frame in block.get("frames", [data.frame]):
                    for prompter in block.get("prompters", ["three_questions"]):
                        for con in contracts:
                            runs.append(dict(model=model, domain=data.name, rep=rep, frame=frame, prompter=prompter,
                                             contract=con, sampler=block.get("sampler", {"name": "design"})))
    seen, out = set(), []
    for r in runs:                       # a run named by two blocks of the plan is wanted once
        k = key_of(r)
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def key_of(run):
    """The run key: what makes two runs different."""
    return (run["model"], run["domain"], run["rep"], run["frame"], contract_id(run["contract"]), run["prompter"])
