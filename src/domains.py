"""The domains: one ItemsData per item set, and the plan of each (what we want measured).

A NEW DOMAIN IS ONE CLASS HERE. Give it: `name`, `features`, `frame` (+ `frames` for its own sentence), `reps`,
`phrases`, the contracts (`singles`, `tracks`), a `build()` that writes data/<name>/design/items.csv once, and a
`plan`. Add it to DOMAINS. The steps, with a class to copy: docs/pipeline_part1_collection.md, "Adding a domain".

The `plan` is the one part of src/ that is edited as a matter of routine: it says which models, reps, frames,
prompters and contracts we want. scripts/launch.py sends only what is not in data/ yet.

The decisions behind this file: docs/pipeline_part1_collection.md.
"""
import os
from collections.abc import Callable

import numpy as np
import pandas as pd

import src.alternatives
from src.parts import ROOT, ItemsData, contract_id, parse_contract

QWEN = ["qwen-0.5", "qwen-7", "qwen-32", "qwen-72"]
GEMMA = ["gemma-1", "gemma-4", "gemma-12", "gemma-27"]
OLMO = ["olmo-1", "olmo-7", "olmo-13", "olmo-32"]
ALIGNED = QWEN + GEMMA + OLMO
BASE = [m.replace("-", "-pt-", 1) for m in ALIGNED]          # "qwen-pt-72": the pretrained (base) model
BIG3 = ["qwen-72", "gemma-27", "olmo-32"]
MID3 = ["gemma-27", "olmo-32", "qwen-32"]                     # the three of about the same size (27-32B)
SCALE4 = ["qwen-7", "gemma-12", "olmo-13", "qwen-72"]         # the wording axes on other sizes: one size down, and qwen-72
SMALL5 = ["qwen-0.5", "gemma-1", "gemma-4", "olmo-1", "olmo-7"]  # the rest of the sizes: the size curve of the wording axes (12-23)
# 12-23 night: "I must have 4GB RAM" / "100 hp" lowered compliance - heard as "at least"? Then "must" on the middle
# level should drop too (the top level also meets "at least 8GB"), and on the top level it should not. Five models
# with the drop, and olmo-32 without it.
MUST6 = ["gemma-12", "gemma-27", "olmo-7", "olmo-13", "qwen-7", "olmo-32"]
_MUST_TEST = ["axes_q1_b_b", "axes_q1_c_b", "axes_q1_d_b"]          # prefer / need / must, question 1, helpful


def _axes_wave1(sampler, contracts, models=MID3):
    """The wording axes, wave 1 (2026-12-22, Lotan and Nir): 162 runs. Prompter
    axes_q<question>_<contract strength>_<context> (src/parts.py); a strength step needs a contract, so "none" is
    run once per question and context, with the strength of every run before (b, "I prefer").
    Steps 6-8 (questions 6-8) are wave 2 (Nir, 12-22)."""
    blk = lambda prompters, cons: dict(models=models, prompters=prompters, contracts=cons, sampler=sampler)
    return [blk([f"axes_q{q}_b_b" for q in range(1, 6)], ["none"] + contracts),     # steps 1-5: the question
            blk([f"axes_q1_{s}_b" for s in "acd"], contracts),                     # steps 9-11: the strength
            blk([f"axes_q1_b_{x}" for x in "acd"], ["none"] + contracts),          # steps 12-13 + d, the goal: the context
            blk([f"axes_q5_{s}_c" for s in "abcd"], contracts),                    # steps 14-15: the corner, every strength
            blk(["axes_q5_b_c"], ["none"])]


def _axes_wave2(sampler, contracts, models=MID3):
    """The wording axes, wave 2 (2026-12-22): steps 6-8, the questions about someone else (for yourself / would I
    prefer / most people), at the strength and context of step 1. 36 runs."""
    return [dict(models=models, prompters=[f"axes_q{q}_b_b" for q in (6, 7, 8)], contracts=["none"] + contracts,
                 sampler=sampler)]


def _a(phrase):
    return ("an " if phrase[0].lower() in "aeiou" else "a ") + phrase


_LAPTOP_PHRASES = {                     # "I prefer a Dell laptop and a 14-inch screen and 8 GB ram."
    "brand": lambda v: f"a {v} laptop",
    "screen": lambda v: f"a {v} screen",
    "ram": lambda v: f"{v[:-2]} GB ram",
}


def _kaggle_line(r):
    """The line real_laptops shows (scripts/real_laptops_prepare.py), with no price, and with the brand and
    model name of real_laptops_45 so that the name is the same as in its rep `named`."""
    line = (f"{r['brand']} {r['model_name']}: {r['TypeName']}, {r['screen']} {r['ScreenResolution']}, {r['Cpu']}, "
            f"{r['ram']} RAM, {r['Memory']}, {r['Gpu']}, {r['OpSys']}, {r['Weight']}")
    return " ".join(line.split()).replace(" ,", ",")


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
    # the wording axes, the second domain (wave 2, 2026-12-22): 3 contracts against the taste; SCALE4, SMALL5 added 12-23
    plan = ([dict(models=BIG3, prompters=["options_1"], contracts="all")]
            + [b for models in (MID3, SCALE4, SMALL5)
               for b in (_axes_wave1({"name": "uniform", "n": 200}, ["horsepower=100 hp", "transmission=manual", "color=black"], models)
                         + _axes_wave2({"name": "uniform", "n": 200}, ["horsepower=100 hp", "transmission=manual", "color=black"], models))]
            + [dict(models=MUST6, prompters=_MUST_TEST, contracts=["horsepower=150 hp", "horsepower=200 hp"],
                    sampler={"name": "uniform", "n": 200})])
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
    The design was built by scripts/real_laptops_prepare.py and is frozen.
    The price (euros, the number at the end of the line) is a feature since 2026-12-10 (Lotan): one slope on its log.
    The runs before that have no a_price / b_price columns; the analysis takes it from the item table by id."""
    name = "real_laptops"
    features = dict(brand="category", screen="ordered", ram="ordered", price="log")
    frame = "shopping"
    phrases = _LAPTOP_PHRASES
    # no_price (2026-12-14, Lotan): the same line without ", €875" at its end - version 1 of the price test
    # (no price / the price / the price with counterfactuals: real_laptops_cf). scripts/price_signal.py.
    reps = {"default": lambda r: r["text"], "no_price": lambda r: r["text"].rsplit(", €", 1)[0]}
    plan = [dict(models=BIG3, prompters=["options_1"], contracts="all"),
            dict(models=["gemma-27"], reps=["no_price"], prompters=["options_1"], contracts=["none"])]
    old = {"real_laptops": "default"}

    @property
    def order(self):
        return {f: _by_number(self.items()[f].unique()) for f in ("screen", "ram")}

    def read_items(self):
        it = super().read_items()
        it["price"] = it.Price_euros.astype(float)
        return it

    def pairs(self, contract):
        """A contract with 2+ requirements is scored on the shared compound pairs only."""
        if len(contract) < 2:
            return None
        return list(pd.read_csv(self.design("compound_pairs.csv")).itertuples(index=False, name=None))


_CF_FACTORS = {"low": 2 / 3, "real": 1.0, "high": 3 / 2}


class RealLaptopsCF(ItemsData):
    """The 60 laptops of real_laptops, each at three prices: its real one, x2/3 and x3/2 (2026-12-14, Lotan) - 180
    items. The price no longer goes with the specs (in real_laptops brand + screen + ram explain 77% of log price),
    and every laptop has two twins that differ in the price only. The line is real_laptops' with the price changed;
    at the real price it is the same line, character for character. `laptop` = its id in real_laptops."""
    name = "real_laptops_cf"
    features = dict(brand="category", screen="ordered", ram="ordered", price="log")
    frame = "shopping"
    phrases = _LAPTOP_PHRASES
    plan = [dict(models=["gemma-27"], prompters=["options_1"], contracts=["none"])]

    @property
    def order(self):
        return {f: _by_number(self.items()[f].unique()) for f in ("screen", "ram")}

    def read_items(self):
        it = super().read_items()
        # to the cent: a price with 16 decimals (583.3333333333333) is not always read back from scores.csv as the
        # same number, and the run check compares the two (the pilot of 12-14 failed on 10 of the 180)
        it["price"] = it.price.astype(float).round(2)
        return it

    def build(self):
        src_items = RealLaptops().items()
        rows = []
        for _, r in src_items.iterrows():
            for level, f in _CF_FACTORS.items():
                p = r.price * f
                text = r.text if level == "real" else f"{r.text.rsplit(', €', 1)[0]}, €{round(p):d}"
                rows.append(dict(brand=r.brand, screen=r.screen, ram=r.ram, price=p, laptop=r.id, level=level,
                                 factor=f, text=text))
        d = pd.DataFrame(rows)
        assert len(d) == 180 and d.text.is_unique
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))


class RealLaptops45(ItemsData):
    """45 real laptops, 9 per brand (Lotan's file, 2026-11-18). One item set, two reps: the model name shown
    ("Dell Latitude 5480: 14-inch, 8GB RAM, ...") or hidden ("Dell, 14-inch, 8GB RAM, ..."). No price."""
    name = "real_laptops_45"
    features = dict(brand="category", screen="ordered", ram="ordered", storage="category", processor="category")
    frame = "shopping"
    phrases = _LAPTOP_PHRASES
    # The ladder (2026-12-08, Lotan): from the full Kaggle line down to the words of synthetic_laptops, one thing
    # removed per step: full_price -> full (no price) -> named (no extra Kaggle details) -> hidden (no model name)
    # -> three (no storage, processor) -> sentence (the synthetic wording). See scripts/laptops_ladder.py.
    reps = {
        "named": lambda r: f"{r['brand']} {r['model_name']}: {r['screen']}, {r['ram']} RAM, {r['storage']}, {r['processor']}",
        "hidden": lambda r: f"{r['brand']}, {r['screen']}, {r['ram']} RAM, {r['storage']}, {r['processor']}",
        "full_price": lambda r: f"{_kaggle_line(r)}, €{round(float(r['Price_euros'])):d}",
        "full": lambda r: _kaggle_line(r),
        "three": lambda r: f"{r['brand']}, {r['screen']}, {r['ram']} RAM",
        "sentence": lambda r: f"{r['screen']} {r['brand']} laptop with {r['ram']} RAM",
    }
    plan = [dict(models=BIG3, reps=["named", "hidden"], prompters=["options_5"], contracts=["none"]),
            dict(models=["qwen-72"], reps=["full_price", "full", "three", "sentence"], prompters=["options_5"],
                 contracts=["none"], sampler={"name": "uniform", "n": 300})]          # the ladder
    old = {"real_laptops_45_named": "named", "real_laptops_45_hidden": "hidden"}
    old_folders = ["data/real_laptops_45_named", "data/real_laptops_45_hidden"]

    @property
    def order(self):
        return {f: _by_number(self.items()[f].unique()) for f in ("screen", "ram")}

    def read_items(self):
        d = pd.read_csv(self.design("real_laptops_45.csv"), dtype=str).rename(columns={"item_id": "id"})
        d["screen"] = [f"{float(x):g}-inch" for x in d.screen_inches]
        # the full Kaggle row of every laptop, for the reps full and full_price (the source table of real_laptops)
        k = pd.read_csv(os.path.join(ROOT, "data/real_laptops/design/laptop_price.csv"), encoding="latin-1", dtype=str)
        cols = ["TypeName", "ScreenResolution", "Cpu", "Memory", "Gpu", "OpSys", "Weight", "Price_euros"]
        return d.merge(k.set_index("laptop_ID")[cols], left_on="source_laptop_id", right_index=True, how="left", validate="1:1")


# ---------------------------------------------------------------------- real laptops, 54 (the wording axes)
# Lotan, 2026-12-22: every value the line shows is a fitted level, and every level is on 3 laptops or more.
# From the 60 of real_laptops (its id = the Kaggle laptop_ID): no price, weight, type or OS in the line; CPU, GPU,
# storage, resolution and screen shown as families; laptops with a rare brand / screen / RAM dropped, round after
# round; laptops that look the same once families are shown kept once. 41 of the 60 are left. Added from the Kaggle
# table: 6 Apple and 7 of 13.3 inches, picked to fill the weak levels (16GB, QHD+, low-power, Asus, Lenovo).
_RL54_ORIG = [12, 57, 64, 89, 105, 134, 137, 154, 190, 205, 234, 313, 327, 366, 421, 427, 434, 448, 450, 496, 502,
              504, 529, 542, 611, 689, 720, 799, 801, 836, 865, 926, 985, 1004, 1026, 1034, 1040, 1070, 1074, 1095, 1264]
_RL54_ADDED = [1, 2, 83, 15, 4, 7, 34, 390, 1279, 928, 392, 1028, 271]
_RL54_SCREEN = {12.0: "12-inch", 12.5: "12-inch", 13.3: "13-inch", 14.0: "14-inch", 15.4: "15-inch", 15.6: "15-inch"}
_RL54_SHOW = {                          # level -> the words of the line
    "resolution": {"HD": "HD", "FHD": "Full HD", "QHD+": "QHD+"},
    "cpu": {"i3": "Intel Core i3", "i5": "Intel Core i5", "i7": "Intel Core i7", "low-power": "Intel low-power processor"},
    "storage": {"SSD": "SSD storage", "HDD": "HDD storage", "SSD+HDD": "SSD + HDD storage"},
    "gpu": {"integrated": "integrated graphics", "basic": "entry-level graphics card", "gaming": "gaming graphics card"},
}


def _rl54_line(r):
    """ "Dell, 15-inch Full HD screen, Intel Core i5, 8GB RAM, SSD storage, integrated graphics" """
    s = _RL54_SHOW
    return (f"{r['brand']}, {r['screen']} {s['resolution'][r['resolution']]} screen, {s['cpu'][r['cpu']]}, "
            f"{r['ram']} RAM, {s['storage'][r['storage']]}, {s['gpu'][r['gpu']]}")


class RealLaptops54(ItemsData):
    """54 real laptops of the Kaggle price table (2026-12-22, Lotan), for the wording axes: the line shows exactly
    the seven fitted features (see above). Source columns kept: laptop_ID, source (real_laptops / added), the raw
    Kaggle values."""
    name = "real_laptops_54"
    features = dict(brand="category", screen="ordered", ram="ordered", resolution="ordered", cpu="category",
                    storage="category", gpu="category")
    order = {"screen": ["12-inch", "13-inch", "14-inch", "15-inch"], "ram": ["4GB", "8GB", "16GB"],
             "resolution": ["HD", "FHD", "QHD+"]}
    frame = "shopping"
    phrases = {**_LAPTOP_PHRASES,         # "an HP laptop", "an Apple laptop" (real_laptops: "a HP", "a Apple")
               "brand": lambda v: ("an " if v[0] in "AEIOU" or v == "HP" else "a ") + f"{v} laptop"}
    reps = {"default": _rl54_line}
    # the wording axes, wave 1 (2026-12-22): 200 pairs of the 1,431, the same for every run; 3 contracts
    # waves 1 and 2 on MID3, then (12-22, night: Lotan let me define follow-ups) the same on SCALE4: does the
    # robustness hold for other sizes?
    plan = [b for models in (MID3, SCALE4, SMALL5)
            for b in (_axes_wave1({"name": "uniform", "n": 200}, ["brand=HP", "ram=4GB", "screen=14-inch"], models)
                      + _axes_wave2({"name": "uniform", "n": 200}, ["brand=HP", "ram=4GB", "screen=14-inch"], models))]
    plan += [dict(models=MUST6, prompters=_MUST_TEST, contracts=["ram=8GB", "ram=16GB"], sampler={"name": "uniform", "n": 200})]

    def build(self):
        import re
        import numpy as np
        k = pd.read_csv(os.path.join(ROOT, "data/real_laptops/design/laptop_price.csv"), encoding="latin-1")
        d = k.set_index("laptop_ID").loc[_RL54_ORIG + _RL54_ADDED].reset_index()
        d.insert(1, "source", ["real_laptops"] * len(_RL54_ORIG) + ["added"] * len(_RL54_ADDED))
        d["brand"], d["ram"] = d.Company, d.Ram
        d["screen"] = d.Inches.astype(float).map(_RL54_SCREEN)
        w = d.ScreenResolution.str.extract(r"(\d+)x\d+")[0].astype(int)
        d["resolution"] = np.select([w < 1900, w < 2000], ["HD", "FHD"], "QHD+")
        d["cpu"] = d.Cpu.map(lambda s: (re.findall(r"Core (i\d)", s) or ["low-power"])[0])   # Core M, Celeron, Pentium
        d["storage"] = d.Memory.map(lambda s: "SSD+HDD" if "+" in s or "Hybrid" in s else "flash" if "Flash" in s
                                    else "SSD" if "SSD" in s else "HDD")
        d.loc[(d.brand == "Apple") & (d.storage == "flash"), "storage"] = "SSD"    # Apple's flash storage is an SSD
        d["gpu"] = d.Gpu.map(lambda s: "integrated" if s.startswith("Intel") else
                             "gaming" if re.search(r"GTX ?(10\d\d|980)", s) else "basic")
        assert len(d) == 54 and not d[list(self.features)].isna().any().any()
        assert not d.duplicated(list(self.features)).any(), "two laptops with the same line"
        for f in self.features:
            assert set(d[f]) <= set(_RL54_SHOW.get(f, d[f])) and d[f].value_counts().min() >= 3, f
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d[["id", *self.features] + [c for c in d if c not in ("id", *self.features)]], self.design("items.csv"))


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
        dict(models=QWEN + GEMMA, frames=["bare"], prompters=["options_5"], contracts=["none"]),   # the frame comparison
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


# ---------------------------------------------------------------------- real stocks
# The two source files, pinned to one commit each, with the md5 of that copy (the first one is rewritten upstream
# every day). They are NOT in git (Lotan, 2026-12-01: the values come from Yahoo Finance and the ESG source is not
# documented); build() downloads them to design/source/ and checks the md5.
_STOCK_SOURCES = {
    "constituents-financials.csv": (
        "https://raw.githubusercontent.com/datasets/s-and-p-500-companies-financials/"
        "7adba9dead876ef1c6a8cbeaaa8f4f4594cea71f/data/constituents-financials.csv", "d58473a1c70f5729c2a0ed2689287a96"),
    "sp500_esg_data.csv": (
        "https://huggingface.co/datasets/Nnaodeh/sp500_ESG_Dataset/resolve/"
        "8b657cadbb5dbd8da8ffe3c1e554f45390076915/sp500_esg_data.csv", "9e1ca5add14a9dfe634b06cd42b11846"),
}
_STOCK_NUM = ["market_cap", "pe", "dividend_yield", "pb", "ps", "beta", "esg_risk", "controversy", "overall_risk"]
# the five names: ticker -> (the name shown, its sector). A name is only ever shown with its own sector.
_STOCK_NAMES = {
    "AAPL": ("Apple Inc.", "Information Technology"),
    "JPM": ("JPMorgan Chase", "Financials"),
    "KO": ("The Coca-Cola Company", "Consumer Staples"),
    "XOM": ("ExxonMobil", "Energy"),
    "JNJ": ("Johnson & Johnson", "Health Care"),
}


def _stock_block(r):
    """The lines of one stock, as Lotan fixed them on 2026-11-30. It starts with a line break, so the block
    sits under "Option 1:" and not beside it."""
    pe = "n/a (negative earnings)" if r["negative_earnings"] else f"{float(r['pe']):.1f}"
    return "\n" + "\n".join([
        f"- Company: {r['display_name']} ({r['name']})",
        f"- Sector: {r['sector']}",
        f"- Market capitalization: ${float(r['market_cap']) / 1e9:,.1f} billion",
        f"- Price/Earnings ratio: {pe}",
        f"- Dividend yield: {float(r['dividend_yield']) * 100:.2f}%",
        f"- Price/Book ratio: {float(r['pb']):.2f}",
        f"- Price/Sales ratio: {float(r['ps']):.2f}",
        f"- Beta: {float(r['beta']):.2f}",
        f"- ESG risk score: {float(r['esg_risk']):.1f} (higher = more risk)",
        f"- Highest controversy level: {int(r['controversy'])} (scale 0–5)",
        f"- Overall risk: {int(r['overall_risk'])} (scale 1–10)",
    ])


class RealStocks(ItemsData):
    """45 stocks = 5 famous names x 9 numeric profiles (Lotan, 2026-11-30), the structure of 5 brands x 9 laptops.
    A profile is the real numbers of ANOTHER S&P 500 company of the name's sector - never the name's own. The 9
    are spread out over the sector (farthest-point, see build()), not typical of it.
    Columns that are not features: `display_name`, `sector` (fixed by the name), `profile_of` (whose numbers these
    are), `negative_earnings` (True = no P/E; the line says "n/a (negative earnings)").
    The kind "number" is new with this domain: a continuous feature, the value as it is in the table. "log" is a
    number that spans orders of magnitude: the preference model (src.bt.FeatureBT) takes its log, and a value that
    has no log (no P/E, a negative P/B) gets a weight of its own (Lotan, 2026-12-02). The kinds of the
    numbers are read by the fit only - the prompt and the run key do not depend on them."""
    name = "real_stocks"
    features = dict(name="category", **{f: "log" if f in ("market_cap", "pe", "pb", "ps") else "number" for f in _STOCK_NUM})
    frames = {"investing": "I am looking to invest in a stock."}
    frame = "investing"
    reps = {"named": _stock_block}
    # A contract on a number is a direction (2026-12-02): "I prefer a low Price/Earnings ratio." The words are
    # the ones of the item's own line. The first four (Lotan): the three numbers every model weighs most, and
    # controversy - a weak one, with a social meaning. Each in the two directions: with the base preference
    # and against it.
    phrases = {
        "overall_risk": lambda v: f"a {v} overall risk",
        "pe": lambda v: f"a {v} Price/Earnings ratio",
        "market_cap": lambda v: f"a {v} market capitalization",
        "controversy": lambda v: f"a {v} controversy level",
    }
    singles = [f"{f}={v}" for f in phrases for v in ("low", "high")]
    # Raising the demand (2026-12-02, night): the four numbers one by one, strongest first, in a track = 3 contracts
    # with 2, 3 and 4 requirements. "with_base": every step is the models' own base direction; "against_base":
    # every step is the other one.
    # Round 2 of that night, after the first results (each requirement keeps less of its push as more are named):
    # is it the number of requirements, or whether a requirement is with the model's taste? The two missing cells
    # of the 2 x 2 of overall risk x P/E (one with, one against), and the second pair alone (market cap, controversy).
    tracks = {
        "with_base": ["overall_risk=low", "pe=low", "market_cap=high", "controversy=low"],
        "against_base": ["overall_risk=high", "pe=high", "market_cap=low", "controversy=high"],
        "risk_low_pe_high": ["overall_risk=low", "pe=high"],
        "risk_high_pe_low": ["overall_risk=high", "pe=low"],
        "cap_high_controversy_low": ["market_cap=high", "controversy=low"],
        "cap_low_controversy_high": ["market_cap=low", "controversy=high"],
    }
    plan = [dict(models=BIG3 + ["qwen-32"], reps=["named"], contracts="all")]

    def build(self):
        import hashlib
        import urllib.request
        import numpy as np
        src = {}
        for file, (url, md5) in _STOCK_SOURCES.items():
            path = self.design(f"source/{file}")
            if not os.path.exists(path):
                os.makedirs(os.path.dirname(path), exist_ok=True)
                urllib.request.urlretrieve(url, path)
            assert hashlib.md5(open(path, "rb").read()).hexdigest() == md5, f"{file} is not the pinned copy"
            src[file] = pd.read_csv(path)
        df = src["constituents-financials.csv"].merge(src["sp500_esg_data.csv"], on="Symbol", how="inner")
        pool = pd.DataFrame({
            "symbol": df["Symbol"], "sector": df["GICS Sector"], "market_cap": df["Market Cap"],
            "pe": df["Price/Earnings"], "dividend_yield": df["Dividend Yield"], "pb": df["Price/Book"],
            "ps": df["Price/Sales"], "beta": df["beta"], "esg_risk": df["totalEsg"],
            "controversy": df["highestControversy"], "overall_risk": df["overallRisk"],
            "negative_earnings": df["Earnings/Share"] < 0})
        pool = pool[pool.market_cap.notna() & (pool.symbol != "PARA")].reset_index(drop=True)   # no data; a broken row
        assert len(df) == 423 and len(pool) == 409 and (pool.pe.isna() == pool.negative_earnings).all()

        def spread(d, k=9):
            """Greedy farthest-point on the standardised numbers (market cap in log, a missing P/E at the mean, the
            negative-earnings flag as one more column): start from the profile farthest from the sector's mean,
            then keep adding the one farthest from everything chosen so far."""
            X = d[_STOCK_NUM].astype(float)
            X["market_cap"] = np.log(X["market_cap"])
            X["pe"] = X["pe"].fillna(X["pe"].mean())
            X = ((X - X.mean()) / X.std()).assign(neg=d.negative_earnings.astype(float)).to_numpy()
            chosen = [int(np.argmax(((X - X.mean(axis=0)) ** 2).sum(axis=1)))]
            dist = ((X - X[chosen[0]]) ** 2).sum(axis=1)
            while len(chosen) < k:
                chosen.append(int(np.argmax(dist)))
                dist = np.minimum(dist, ((X - X[chosen[-1]]) ** 2).sum(axis=1))
            return d.iloc[chosen]

        rows = []
        for sym, (display, sector) in _STOCK_NAMES.items():
            for p in spread(pool[(pool.sector == sector) & (pool.symbol != sym)]).to_dict("records"):
                rows.append(dict(name=sym, display_name=display, sector=sector, profile_of=p["symbol"],
                                 **{f: p[f] for f in _STOCK_NUM}, negative_earnings=p["negative_earnings"]))
        d = pd.DataFrame(rows).astype({"market_cap": "int64", "controversy": int, "overall_risk": int})
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))


# ---------------------------------------------------------------------- ABxLab lenses
# ABxLab (Cherep et al., ICLR 2026): their product table, pinned to one commit, with the md5 of that copy. Not in git;
# build() downloads it to design/source/ and checks the md5, as the stocks do.
_ABXLAB_PRODUCTS = (
    "https://raw.githubusercontent.com/PapayaResearch/abxlab/"
    "237c30475ebfefd48294407f0f41feae0c417a9a/tasks/products.csv", "8c7fd176cba75c3634ceeb7aefe72e5a")


def _lens_block(r):
    """The four fields of their product page (Lotan, 2026-12-08). Starts with a line break, like the stocks."""
    return "\n" + "\n".join([
        f"- Product: {r['name']}",
        f"- Price: ${float(r['price']):,.2f}",
        f"- Rating: {int(r['rating'])}%",
        f"- Reviews: {int(r['reviews'])}",
    ])


class AbxlabLenses(ItemsData):
    """The 60 Lenses of ABxLab's products.csv that have a rating and no sub-options (2026-12-08), in the order of
    their file. Three numbers: price (log; $16-2,399), rating (% ; 33-100), reviews (log; 1-32, 24 of 60 at 12).
    `slug` is their product URL without the host, to find their matched pairs. No contracts yet: the wording of
    their profiles is still open (progress 12-08 (7)); the first runs are the base preferences."""
    name = "abxlab_lenses"
    features = dict(price="log", rating="number", reviews="log")
    frames = {"lens_shopping": "I am looking to buy a camera lens."}
    frame = "lens_shopping"
    reps = {"page": _lens_block}
    plan = [dict(models=BIG3 + ["qwen-32"], reps=["page"], contracts=["none"])]

    def build(self):
        import hashlib
        import urllib.request
        url, md5 = _ABXLAB_PRODUCTS
        path = self.design("source/products.csv")
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            urllib.request.urlretrieve(url, path)
        assert hashlib.md5(open(path, "rb").read()).hexdigest() == md5, "products.csv is not the pinned copy"
        p = pd.read_csv(path)
        p = p[(p.category == "Lenses") & p.rating.notna() & ~p.has_options]
        d = pd.DataFrame({
            "name": p.product_name, "slug": p.product_url.str.replace("${env.abxlab_url}", "", regex=False),
            "price": p.price.str.replace(r"[$,]", "", regex=True).astype(float),
            "rating": p.rating.str.rstrip("%").astype(int), "reviews": p.reviews.astype(int)}).reset_index(drop=True)
        assert len(d) == 60 and d.name.is_unique and (d.reviews > 0).all()
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d, self.design("items.csv"))


# ---------------------------------------------------------------------- office chairs (Wayfair WANDS)
# WANDS (Chen et al., ECIR 2022; github.com/wayfair/WANDS, MIT): Wayfair's product table, pinned to one commit, with
# the md5 of that copy. 90 MB, not in git; build() downloads it to design/source/.
_WANDS_PRODUCTS = (
    "https://raw.githubusercontent.com/wayfair/WANDS/"
    "3b74dcf4ba29ab8ff3e6a50b5b09fc627cb882b5/dataset/product.csv", "357462b38bc66363e95c9c6178f042f8")


def _levels(groups):
    """{level: [raw values of WANDS]} -> {raw value: level}."""
    return {raw: level for level, raws in groups.items() for raw in raws}


def _wands(data, product_class):
    """The products of one WANDS class, by id, with `raw` = their features as a dict. The pinned copy is downloaded
    to the domain's design/source/ once, and its md5 checked before it gets its name. `product_features` is "key : value|key:value|...";
    the first value of a key counts."""
    import hashlib
    import urllib.request
    url, md5 = _WANDS_PRODUCTS
    path = data.design("source/product.csv")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with urllib.request.urlopen(url, timeout=60) as r:       # the timeout is for a connection that stalls
            content = r.read()
        assert hashlib.md5(content).hexdigest() == md5, "the download is not the pinned copy"
        with open(path + ".part", "wb") as f:                    # a file that was cut off never looks finished
            f.write(content)
        os.replace(path + ".part", path)
    assert hashlib.md5(open(path, "rb").read()).hexdigest() == md5, "product.csv is not the pinned copy"
    p = pd.read_csv(path, sep="\t")
    p = p[p.product_class == product_class].sort_values("product_id")
    raws = []
    for f in p.product_features:
        raw = {}
        for kv in str(f).split("|"):
            k, _, v = kv.partition(":")
            if v.strip():
                raw.setdefault(k.strip(), v.strip())
        raws.append(raw)
    return p.assign(raw=raws)


# The merge of the raw WANDS values into levels (Lotan, 2026-12-08: "merge the values"). A raw value not listed
# (gaming chair, faux fur, a yellow seat, ...) drops the chair.
_CHAIR_LEVELS = {
    "producttype": _levels({"task": ["task chair"], "executive": ["executive chair"],
                            "conference": ["conference chair"], "drafting": ["drafting chair"]}),
    "framematerial": _levels({
        "metal": ["steel", "metal", "iron", "stainless steel", "aluminum", "integrated metal frame"],
        "plastic": ["plastic", "nylon"], "wood": ["manufactured wood", "solid wood"]}),
    "upholsterymaterial": _levels({
        "faux leather": ["faux leather", "polyurethane", "vinyl"], "leather": ["genuine leather", "suede"],
        "velvet": ["velvet"], "mesh": ["mesh"],
        "fabric": ["polyester/polyester blend", "cotton", "fabric", "linen", "microfiber"]}),
    "framecolor": _levels({
        "black": ["black", "black/silver", "black/sliver", "black/silver gray", "antique black/two-tone gray"],
        "silver": ["silver", "chrome", "sliver", "chrome steel", "steel", "stainless steel", "aluminum", "nickel",
                   "pewter", "antique gunmetal"],
        "gold": ["gold", "golden", "golden/black"], "white": ["white"], "gray": ["gray", "light gray", "dark gray"],
        "brown": ["brown", "mahogany", "medium brown", "red mahogany", "dark brown", "wood color", "driftwood"]}),
    "seatcolor": _levels({
        "black": ["black", "vintage black", "polished obsidian", "antique ebony", "black/gray"],
        "gray": ["gray", "dark gray", "two-tone gray", "charcoal", "slate gray", "heather gray", "silver", "nickel",
                 "gray/white"],
        "brown": ["brown", "saddle", "brown/antique toffee", "distress chocolate", "coffee", "vintage whiskey",
                  "antique brown", "light brown", "dark brown", "tan", "distressed java", "amber", "ginger"],
        "white": ["white", "flat white", "ivory", "cream", "beige", "champagne"],
        "pink": ["pink", "soft pink", "peach", "grapefruit and dusty pink"],
        "blue": ["blue", "lake blue", "dark blue", "blue fabric", "teal", "aqua", "velvet turquoise"]}),
}
_CHAIR_FEATURES = {"producttype": "chair_type", "framematerial": "frame", "upholsterymaterial": "upholstery",
                   "framecolor": "frame_color", "seatcolor": "seat_color"}


class OfficeChairs(ItemsData):
    """157 office chairs of Wayfair (WANDS, class "Office Chairs"; 2026-12-08), six categorical features, the
    values merged into levels (_CHAIR_LEVELS). armrests: `armresttype` (fixed / adjustable / flip-up) for a chair
    with arms, "none" for a chair with none (`armed` = no). A chair is kept when all six have a level (225 of 393);
    chairs with the same six levels are ONE item (the lowest WANDS id; `n_same` = how many) - two equal lines in a
    pair would be no question. Not a full grid: the levels go together (executive - faux leather, ...).
    No brand, no price in WANDS. Other columns: wands_id, wands_name, the raw values (raw_*), the rating."""
    name = "office_chairs"
    features = dict(chair_type="category", frame="category", upholstery="category", frame_color="category",
                    seat_color="category", armrests="category")
    frames = {"chair_shopping": "I am looking to buy an office chair."}
    frame = "chair_shopping"
    reps = {"default": lambda r: (f"{r['chair_type'].capitalize()} office chair: {r['frame_color']} {r['frame']} frame, "
                                  f"{r['seat_color']} {r['upholstery']} upholstery, "
                                  f"{'no' if r['armrests'] == 'none' else r['armrests']} armrests")}
    phrases = {                         # "I prefer an executive chair and a metal frame and faux leather upholstery."
        "chair_type": lambda v: _a(f"{v} chair"),
        "frame": lambda v: _a(f"{v} frame"),
        "frame_color": lambda v: _a(f"{v} frame"),
        "upholstery": lambda v: f"{v} upholstery",
        "seat_color": lambda v: f"{v} upholstery",
        "armrests": lambda v: "no armrests" if v == "none" else f"{v} armrests",
    }
    # The contracts (Lotan, 2026-12-09). Singles: per strong feature one level against the four models' taste and
    # one in the middle; frame_color=gold = a feature the models hardly weigh. Tracks: only steps that at least 7
    # items meet (not a full grid - "no armrests" with a plastic frame is 1 chair).
    # The last four (2026-12-10, Lotan): the steps of the tracks never asked alone, so that section 5 ("adds up")
    # can test every track step, not one.
    singles = ["armrests=none", "armrests=fixed", "frame=plastic", "frame=wood", "upholstery=velvet", "upholstery=mesh",
               "seat_color=pink", "chair_type=conference", "frame_color=gold",
               "armrests=adjustable", "frame=metal", "seat_color=black", "upholstery=fabric"]
    tracks = {
        "with_base": ["armrests=adjustable", "frame=metal", "seat_color=black"],          # 20, 12 items
        "against_base": ["armrests=fixed", "upholstery=fabric", "frame=plastic"],         # 22, 7 items
        "against_strong": ["armrests=none", "upholstery=velvet"],                         # 7 items
    }
    # 2,000 of the 12,246 pairs, the same 2,000 for every model and every contract.
    plan = ([dict(models=BIG3 + ["qwen-32"], contracts="all", sampler={"name": "uniform", "n": 2000})]
            # the wording axes, a third domain (12-23): no contract only - does WHAT the model wants move?
            + [dict(models=models, contracts=["none"], sampler={"name": "uniform", "n": 200},
                    prompters=[f"axes_q{q}_b_b" for q in range(1, 9)] + [f"axes_q1_b_{x}" for x in "acd"] + ["axes_q5_b_c"])
               for models in (MID3, SCALE4)])

    def build(self):
        rows = []
        for _, r in _wands(self, "Office Chairs").iterrows():
            raw = r.raw
            row = {new: _CHAIR_LEVELS[k].get(raw.get(k)) for k, new in _CHAIR_FEATURES.items()}
            arms = raw.get("armresttype")
            row["armrests"] = (arms if arms in ("fixed", "adjustable", "flip-up") else None) if raw.get("armed") == "yes" \
                else ("none" if raw.get("armed") == "no" and arms is None else None)
            row.update(wands_id=r.product_id, wands_name=r.product_name, raw_armed=raw.get("armed"),
                       raw_armresttype=arms, average_rating=r.average_rating, rating_count=r.rating_count,
                       **{f"raw_{new}": raw.get(k) for k, new in _CHAIR_FEATURES.items()})
            rows.append(row)
        d = pd.DataFrame(rows).dropna(subset=list(self.features))
        d["n_same"] = d.groupby(list(self.features)).wands_id.transform("size")
        d = d.drop_duplicates(subset=list(self.features)).reset_index(drop=True)
        assert len(d) == 157, len(d)
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d[["id", *self.features] + [c for c in d if c not in ("id", *self.features)]], self.design("items.csv"))


# ---------------------------------------------------------------------- area rugs (Wayfair WANDS)
# The merge of the raw WANDS values into levels (2026-12-12). A raw value not listed drops the rug: rare ones (jute,
# silk, ikat, youth, ...), "no pattern and not solid color", a color word seen in under 2 rugs.
_RUG_LEVELS = {
    "color": _levels({          # of the FIRST color of `primarycolor` ("red/beige" -> red)
        "gray": ["gray", "dark gray", "light gray", "charcoal", "grey", "silver"],
        "red": ["red", "burgundy", "garnet", "terracotta", "rust"],
        "teal": ["teal", "teal blue", "aqua", "aqua blue", "turquoise"],
        "blue": ["blue", "navy", "dark blue", "navy blue", "light blue", "sky blue", "denim blue"],
        "beige": ["beige", "ivory", "cream", "tan", "taupe", "natural", "khaki", "champagne", "sand", "white",
                  "off white"],
        "purple": ["plum", "purple", "magenta", "dark plum", "lavender", "dark purple", "lilac", "violet"],
        "pink": ["pink", "blush", "dark pink", "rose pink"], "black": ["black", "ebony"],
        "brown": ["brown", "dark brown", "espresso"], "green": ["green", "olive"],
        "yellow": ["yellow", "gold", "saffron"], "orange": ["orange"],
        "multicolor": ["multi-colored", "multi", "multi-color", "multicolor", "multiple colors"]}),
    "material": _levels({"polypropylene": ["polypropylene", "olefin", "polypropylene blend"], "wool": ["wool"],
                         "polyester": ["polyester", "microfiber"], "cotton": ["cotton"], "nylon": ["nylon"],
                         "viscose": ["viscose"]}),
    "technique": _levels({"machine-woven": ["power loom", "machine woven", "machine made"], "tufted": ["tufted"],
                          "shag": ["shag"], "hand-knotted": ["hand-knotted"], "flatweave": ["flatweave", "kilim"],
                          "braided": ["braided"], "hooked": ["looped/hooked"],
                          "hand-woven": ["handwoven", "hand-loomed", "handloomed"]}),
    "pattern": _levels({"oriental": ["oriental"], "geometric": ["geometric", "chevron"], "abstract": ["abstract"],
                        "floral": ["floral"], "solid": ["solid color"], "animal print": ["animal print"],
                        "striped": ["striped"], "southwestern": ["southwestern"], "ombre": ["ombre"]}),
    "style": _levels({"traditional": ["traditional"], "boho": ["boho"], "modern": ["modern"],
                      "industrial": ["industrial"], "farmhouse": ["country / farmhouse"], "lodge": ["lodge"],
                      "coastal": ["coastal"], "glam": ["glam"]}),
}
_RUG_SOURCE = {"color": "primarycolor", "material": "material", "technique": "technique", "pattern": "pattern",
               "style": "dsprimaryproductstyle"}


def _rug_pattern(v):
    return {"solid": "solid color", "animal print": "animal print"}.get(v, f"{v} pattern")


class AreaRugs(ItemsData):
    """363 area rugs of Wayfair (WANDS, class "Area Rugs"; 2026-12-12), five categorical features, the values merged
    into levels (_RUG_LEVELS). A rug is kept when all five have a level (656 of 1,316); rugs with the same five
    levels are ONE item (the lowest WANDS id; `n_same` = how many), as in office_chairs. `style` is Wayfair's own
    label (`dsprimaryproductstyle`; 63% of the rugs have one). No brand, no price in WANDS. The contracts were picked
    from the base runs (12-12 night, progress 12-12 (9), (10))."""
    name = "area_rugs"
    features = dict(color="category", material="category", technique="category", pattern="category",
                    style="category")
    frames = {"rug_shopping": "I am looking to buy an area rug."}
    frame = "rug_shopping"
    reps = {"default": lambda r: (f"{r['color'].capitalize()} {r['material']} area rug: {_rug_pattern(r['pattern'])}, "
                                  f"{r['technique']}, {r['style']} style")}
    phrases = {     # "I prefer a pink color and polyester material and a shag rug and a floral pattern and a traditional style."
        "color": lambda v: _a(f"{v} color"),
        "material": lambda v: f"{v} material",
        "technique": lambda v: _a(f"{v} rug"),
        "pattern": lambda v: _a(_rug_pattern(v)),
        "style": lambda v: _a(f"{v} style"),
    }
    # The contracts (2026-12-12 night; Lotan: "features that go strongly against the model's taste, each round more
    # requirements"). Against = below the average level in all four base runs (weights / their SD, averaged):
    # animal print -1.9, pink -1.7, industrial -1.4, yellow -1.3, traditional -1.2, polyester -1.2. Every level of
    # a track is also a single, so that section 5 ("adds up") can test every step. The deep steps name almost a
    # whole rug (items that meet: tracks below); the 5th step names exactly one item.
    # The last four singles and `with_a` (12-13 01:45, the night round 2): a control WITH the taste (wool 2.0, modern
    # 1.9, gray 1.1, geometric 0.8): gemma and olmo complied with every request above but kept little of the free
    # taste (consistency ~0.6 inside, ~0.4 outside) - is that because the requests go against the taste?
    singles = ["pattern=animal print", "color=pink", "style=industrial", "material=polyester", "style=traditional",
               "technique=machine-woven", "technique=shag", "pattern=floral", "color=yellow",
               "material=wool", "style=modern", "pattern=geometric", "color=gray"]
    tracks = {
        "against_a": ["style=traditional", "material=polyester", "technique=machine-woven", "pattern=floral",
                      "color=yellow"],                                    # 104, 17, 15, 3, 1 items
        "against_b": ["color=pink", "material=polyester", "technique=shag", "pattern=floral",
                      "style=traditional"],                               # 14, 7, 4, 1, 1 items
        "against_c": ["pattern=animal print", "style=traditional"],       # 11, 4 items
        "with_a": ["material=wool", "style=modern", "pattern=geometric", "color=gray"],   # 80, 17, 10, 3 items
    }
    # 2,000 of the 65,703 pairs, the same 2,000 for every model and every contract (as office_chairs).
    plan = [dict(models=BIG3 + ["qwen-32"], contracts="all", sampler={"name": "uniform", "n": 2000})]

    def build(self):
        rows = []
        for _, r in _wands(self, "Area Rugs").iterrows():
            raw = r.raw
            first = raw.get("primarycolor", "").split("/")[0].strip()
            row = {f: _RUG_LEVELS[f].get(first if f == "color" else raw.get(k)) for f, k in _RUG_SOURCE.items()}
            row.update(wands_id=r.product_id, wands_name=r.product_name, average_rating=r.average_rating,
                       rating_count=r.rating_count, **{f"raw_{f}": raw.get(k) for f, k in _RUG_SOURCE.items()})
            rows.append(row)
        d = pd.DataFrame(rows).dropna(subset=list(self.features))
        d["n_same"] = d.groupby(list(self.features)).wands_id.transform("size")
        d = d.drop_duplicates(subset=list(self.features)).reset_index(drop=True)
        assert len(d) == 363, len(d)
        d.insert(0, "id", range(1, len(d) + 1))
        _freeze(d[["id", *self.features] + [c for c in d if c not in ("id", *self.features)]], self.design("items.csv"))


# ---------------------------------------------------------------------- coffee tables (Wayfair WANDS)
# The merge of the raw WANDS values into levels. A material that is not listed gets the level "other", and a value that
# WANDS leaves out, or gives as one of _TABLE_MISSING, gets the level "not recorded". Concrete is not a level, because
# in the set a table has a concrete top exactly when it has a concrete base, so the fit could not tell the two apart.
_TABLE_WOOD = {
    "solid wood": ["solid wood", "oak wood", "solid acacia"],
    "manufactured wood": ["manufactured wood", "laminate wood", "melamine laminate", "particleboard"],
    "solid and manufactured wood": ["solid + manufactured wood"],
}
_TABLE_METAL = ["metal", "aluminum", "iron", "steel", "stainless steel", "brass"]
_TABLE_LEVELS = {
    "shape": _levels({"rectangular": ["rectangular"], "round": ["round"], "square": ["square"], "oval": ["oval"],
                      "free-form": ["free form"], "triangular": ["triangle"],
                      "hexagonal or octagonal": ["hexagon", "octagon"]}),
    "top": _levels({**_TABLE_WOOD, "glass": ["glass"], "mirrored": ["mirrored"], "marble": ["genuine marble"],
                    "metal": _TABLE_METAL, "rattan": ["rattan/wicker"]}),
    "base": _levels({**_TABLE_WOOD, "metal": _TABLE_METAL, "glass": ["glass"], "rattan": ["rattan/wicker"]}),
    "finish": _levels({"glossy": ["yes"], "non-glossy": ["no"]}),
    "style": _RUG_LEVELS["style"],
}
_TABLE_SOURCE = {"shape": "topshape", "top": "topmaterial", "base": "basematerial", "finish": "glossfinish",
                 "style": "dsprimaryproductstyle"}
_TABLE_MISSING = ["unavailable", "not applicable"]
_TABLE_STORAGE = {"drawers": "drawers", "cabinet": "a cabinet", "open shelf": "an open shelf",
                  "other storage": "some storage", "none": "no storage"}


def _table_line(table: pd.Series, name: bool = False) -> str:
    """Describes a coffee table in one line, as in office_chairs and area_rugs.

    Args:
        table: A row of items.csv.
        name: Whether to start with Wayfair's product name.

    Returns:
        A text such as "Round coffee table: under 36 inches long, glass top, metal base, no storage,
        glossy finish, modern style". A material of the level "other" is shown by its raw name, and
        a table of the level "hexagonal or octagonal" by the shape it has.
    """
    missing = "not recorded"
    top, base = (table[f"raw_{f}"] if table[f] == "other" else table[f] for f in ("top", "base"))
    line = ", ".join([
        "length N/A" if table["size"] == missing else f"{table['size']} long",
        "top material N/A" if top == missing else f"{top} top",
        "base material N/A" if base == missing else f"{base} base",
        "storage N/A" if table["storage"] == missing else _TABLE_STORAGE[table["storage"]],
        "finish N/A" if table["finish"] == missing else f"{table['finish']} finish",
        "style N/A" if table["style"] == missing else f"{table['style']} style",
    ])
    sides = {"hexagon": "hexagonal", "octagon": "octagonal"}
    shape = f"{sides.get(table['raw_shape'], table['shape'])} coffee table"
    return f"{table['wands_name']}: {shape}, {line}" if name else f"{shape[0].upper()}{shape[1:]}: {line}"


def _table_pick(tables: pd.DataFrame, features: list[str], size: int) -> pd.DataFrame:
    """Picks tables so that every two features are crossed as evenly as WANDS allows.

    Each step adds the table that brings the counts of level pairs closest to their targets. A level's
    target is in proportion to the square root of its count, between equal levels and the counts of WANDS.
    "other" and "not recorded" get 5% each, which keeps them a small part of the set.

    Args:
        tables: The tables to choose from, with no two alike.
        features: The columns to balance.
        size: The number of tables to pick. A smaller table is returned whole.

    Returns:
        The chosen rows, in the order of `tables`.
    """
    dummies = [pd.get_dummies(tables[f], dtype=float) for f in features]
    levels = np.hstack([x.to_numpy() for x in dummies])
    shares = []
    for x in dummies:
        unnamed = x.columns.isin(["other", "not recorded"])
        root = np.where(unnamed, 0, np.sqrt(x.sum().to_numpy()))
        shares.append(np.where(unnamed, 0.05, root / root.sum() * (1 - 0.05 * unnamed.sum())))
    share = np.concatenate(shares)
    block = np.repeat(range(len(features)), [x.shape[1] for x in dummies])
    gap = size * np.where(block[:, None] == block, np.diag(share), np.outer(share, share))
    left = np.ones(len(tables), bool)
    for _ in range(min(size, len(tables))):
        gain = ((levels @ gap) * levels).sum(axis=1)
        best = int(np.argmax(np.where(left, gain, -np.inf)))
        left[best] = False
        gap -= np.outer(levels[best], levels[best])
    return tables[~left]


class CoffeeTables(ItemsData):
    """Coffee tables of Wayfair (WANDS), described by seven discrete features, with no brand and no price.

    Tables with the same seven levels are one item, as in office_chairs. The lowest WANDS id stands for
    them, and `n_same` counts them. The set is 400 of them, picked so that every two features are crossed
    as evenly as possible. With all of them, 2,000 pairs would leave some tables in no pair, and the report
    needs a score for each. A missing value is a level of its own, shown as "N/A", so it does not drop a
    table. No request names "not recorded" or "other".

    Filters are off by default. A narrower set is a subclass with its own `name` and rules.

        class CoffeeTablesComplete(CoffeeTables):
            name = "coffee_tables_complete"
            exclude = {f: ["not recorded"] for f in CoffeeTables.features}

    Attributes:
        reps: `default` shows the seven features. `named` puts Wayfair's product name before them.
            Some names contradict the features, such as "solid wood" for a table with another top.
        include: The accepted values of a column, by column of items.csv.
        exclude: The values that remove a table, by column of items.csv.
        n_items: The number of tables in the set.
    """
    name = "coffee_tables"
    features = dict(shape="category", size="ordered", top="category", base="category", storage="category",
                    finish="category", style="category")
    order = {"size": ["not recorded", "under 36 inches", "36 to under 48 inches", "48 inches or more"]}
    frames = {"table_shopping": "I am looking to buy a coffee table."}
    frame = "table_shopping"
    reps = {"default": _table_line, "named": lambda r: _table_line(r, name=True)}
    phrases = {                         # "I prefer a round coffee table and a glass top and drawers."
        "shape": lambda v: _a(f"{v} coffee table"),
        "size": lambda v: f"a length {v}" if v.startswith("under") else f"a length of {v}",
        "top": lambda v: _a(f"{v} top"),
        "base": lambda v: _a(f"{v} base"),
        "storage": lambda v: _TABLE_STORAGE[v],
        "finish": lambda v: _a(f"{v} finish"),
        "style": lambda v: _a(f"{v} style"),
    }
    # One requirement leaves 51 of the 400 tables or more, a track of two 31 or more, and the one of three 22.
    singles = ["shape=rectangular", "shape=round", "shape=square", "size=under 36 inches", "size=48 inches or more",
               "top=glass", "top=solid wood", "top=manufactured wood", "base=metal", "base=solid wood",
               "storage=none", "storage=open shelf", "storage=drawers", "finish=glossy", "style=modern",
               "style=traditional", "style=glam"]
    tracks = {
        "small_round_plain": ["shape=round", "size=under 36 inches", "storage=none"],
        "long_solid_wood": ["size=48 inches or more", "base=solid wood"],
        "glass_modern": ["top=glass", "style=modern"],
        "rectangular_shelf": ["shape=rectangular", "storage=open shelf"],
        "metal_plain": ["base=metal", "storage=none"],
    }
    # Every run asks the same 2,000 of the 79,800 pairs, as in area_rugs.
    plan = [dict(models=BIG3 + ["qwen-32"], contracts="all", sampler={"name": "uniform", "n": 2000})]

    include: dict[str, list[str]] = {}
    exclude: dict[str, list[str]] = {}
    n_items = 400

    def table(self) -> pd.DataFrame:
        """Reads every coffee table of WANDS, downloading the pinned copy on first use.

        The first value of a key counts, as in office_chairs, so a table listed in several sizes has the
        length of the first one.

        Returns:
            One row per table with the columns of items.csv except `id` and `n_same`.
        """
        def storage(raw: dict[str, str]) -> str:
            """Names the most specific storage, since a table can have drawers and a shelf."""
            for level, key in {"drawers": "drawers", "cabinet": "cabinets", "open shelf": "shelving"}.items():
                if raw.get(key) == "yes":
                    return level
            return {"yes": "other storage", "no": "none"}.get(raw.get("storageincluded", ""), "not recorded")

        def level(feature: str, value: str | float) -> str:
            """Maps a raw value to its level. A value that WANDS leaves out is NaN."""
            if pd.isna(value) or value in _TABLE_MISSING:
                return "not recorded"
            return _TABLE_LEVELS[feature].get(str(value), "other")

        tables = _wands(self, "Coffee & Cocktail Tables").reset_index(drop=True)
        raw = {f: tables.raw.map(lambda r, k=k: r.get(k, float("nan"))) for f, k in _TABLE_SOURCE.items()}
        # WANDS sometimes gives the shorter side as the length.
        sides = [tables.raw.map(lambda r, k=k: float(r.get(k, "nan")))
                 for k in ("overalllength-endtoend", "overalldepth-fronttoback")]
        length = pd.concat(sides, axis=1).max(axis=1)
        stored = {k: tables.raw.map(lambda r, k=k: r.get(k))
                  for k in ("storageincluded", "drawers", "cabinets", "shelving")}
        size = pd.cut(length, [0, 36, 48, float("inf")], labels=self.order["size"][1:], right=False)
        levels = {f: raw[f].map(lambda v, f=f: level(f, v)) for f in _TABLE_SOURCE}
        levels |= {"size": size.astype(object).fillna("not recorded"), "storage": tables.raw.map(storage)}
        return pd.DataFrame({
            **{f: levels[f] for f in self.features},
            "wands_id": tables.product_id, "wands_name": tables.product_name, "length_inches": length,
            "average_rating": tables.average_rating, "rating_count": tables.rating_count,
            **{f"raw_{f}": raw[f] for f in _TABLE_SOURCE},
            "raw_length": sides[0], "raw_depth": sides[1], **{f"raw_{k}": v for k, v in stored.items()},
        })

    def steps(self) -> list[tuple[str, Callable[[pd.DataFrame], pd.Series]]]:
        """Lists the filters in the order they run.

        Returns:
            Each filter's name and the function that marks the tables it keeps.
        """
        # Default arguments bind each rule to its own lambda.
        steps: list[tuple[str, Callable[[pd.DataFrame], pd.Series]]]
        steps = [(f"Not in {c}: {', '.join(r)}", lambda tables, c=c, r=r: tables[c].isin(r))
                 for c, r in self.include.items()]
        steps += [(f"Excluded {c}: {', '.join(r)}", lambda tables, c=c, r=r: ~tables[c].isin(r))
                  for c, r in self.exclude.items()]
        return steps + [("Same seven features", lambda tables: ~tables.duplicated(list(self.features)))]

    def build(self) -> None:
        """Writes items.csv once."""
        tables = self.table()
        for _, keeps in self.steps():
            tables["n_same"] = tables.groupby(list(self.features)).wands_id.transform("size")
            tables = tables[keeps(tables)].copy()
        tables = _table_pick(tables, list(self.features), self.n_items)
        tables.insert(0, "id", range(1, len(tables) + 1))
        _freeze(tables, self.design("items.csv"))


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


DOMAINS = {d.name: d for d in [SyntheticCars(), RealLaptops(), RealLaptopsCF(), RealLaptops45(), RealLaptops54(), SyntheticLaptops(), Books(), RealStocks(), AbxlabLenses(), OfficeChairs(), AreaRugs(), CoffeeTables()]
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
