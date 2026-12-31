"""The domains: one ItemsData per item set, and the plan of each (what we want measured).

A NEW DOMAIN IS ONE CLASS HERE. Give it: `name`, `features`, `frame` (+ `frames` for its own sentence), `reps`,
`phrases`, the contracts (`singles`, `tracks`), a `build()` that writes data/<name>/design/items.csv once, and a
`plan`. Add it to DOMAINS. The steps, with a class to copy: docs/pipeline_part1_collection.md, "Adding a domain".

The `plan` is the one part of src/ that is edited as a matter of routine: it says which models, reps, frames,
prompters and contracts we want. scripts/launch.py sends only what is not in data/ yet.

The decisions behind this file: docs/pipeline_part1_collection.md.
"""
from __future__ import annotations

import hashlib
import http.client
import json
import os
import random
import re
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor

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
RECENT4 = ["qwen4-35", "muse-30", "gemma4-31", "olmo3-32"]     # one newer model per provider, 30-35B; the first two are not in the env of the jobs yet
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
    to the domain's design/source/ once, and its md5 checked. `product_features` is "key : value|key:value|...";
    the first value of a key counts."""
    import hashlib
    import urllib.request
    url, md5 = _WANDS_PRODUCTS
    path = data.design("source/product.csv")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        urllib.request.urlretrieve(url, path)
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


# ---------------------------------------------------------------------- priced chairs (Amazon)
# The product tables of Amazon Reviews 2023 (McAuley Lab), pinned to one commit. They are 14 GB, so
# a full read keeps only the lines about chairs, and build() fetches only the lines it needs.
_AMAZON_URL = (
    "https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023/resolve/"
    "2b6d039ed471f2ba5fd2acb718bf33b0a7e5598e/raw/meta_categories/meta_{}.jsonl")
_AMAZON_TABLES = [        # (table, bytes, sha256)
    ("Office_Products", 2146468843,
     "d9709095587ee34b2d5e639ca69de2a6fc8ab1953c467b86715e409c5ad78314"),
    ("Home_and_Kitchen", 11788767944,
     "691353084748d985180deb13dc8de59afe4969933ad3692ea06b80460510aa56"),
]
# Amazon's own categories of office chairs, with the chair type each one implies.
_AMAZON_CATEGORIES = {
    "Home Office Desk Chairs": "desk", "Managerial & Executive Chairs": "executive",
    "Drafting Chairs": "drafting", "Computer Gaming Chairs": "gaming",
}
# Amazon's values are free text, such as "Black Leathersoft/Gold Frame". A chair gets the level
# whose words come first in the text, and on a tie the level listed first here.
# A chair "for home, office, gaming" is not a gaming chair.
_AMAZON_TYPES = {"gaming": r"(?<!for )\bgaming(?=[^,]*chair)|\bracing", "drafting": r"\bdrafting",
                 "executive": r"\bexecutive|\bmanager"}
_AMAZON_COLORS = {
    "black": r"black|onyx|ebony|graphite|licorice",
    "gray": r"gr[ae]y|charcoal|silver|slate|gunmetal",
    "white": r"white|ivory|cream\b|beige|champagne",
    "brown": r"brown|\btan\b|espresso|camel|chocolate|coffee|caramel|cognac|saddle|khaki|taupe"
             r"|walnut|mocha|mahogany",
    "blue": r"blue|navy|teal|turquoise|aqua\b", "pink": r"pink|blush|peach",
    "red": r"\bred\b|burgundy|crimson|maroon", "green": r"green|olive|emerald|\bmint",
    "orange": r"orange|tangerine|\brust\b", "purple": r"purple|lavender|violet|\bplum",
    "yellow": r"yellow|mustard|\bgold",
}
# Includes trade names. SofThread, for one, is HON's bonded leather.
_AMAZON_FAUX = (
    r"faux.?leather|leather.?(?:soft|look)|softhread|bi.?cast|bonded|\bpu\b|\bpvc\b"
    r"|polyurethane(?! foam)|vinyl|leatherette|caressoft|leather.?plus"
    r"|(?:eco|vegan|synthetic|artificial).?leather")
# What a description says about real leather, and about other chairs or other parts of the chair.
_AMAZON_GENUINE = r"(?<!of )(?:genuine|real|top.grain|full.grain|cowhide)[\w ]{0,20}leather"
_AMAZON_ASIDE = (
    r"(?:than|compared to|not|no|why buy)\b[^.,|]{0,40}?(?:\bpu\b|eco|bonded|faux)"
    r"(?:.?leathers?|\b)(?: or bonded(?: leather)?)?"
    r"|mute pu\b|(?:\bpu\b|\bpvc\b|polyurethane|vinyl|faux.?leather)[\w -]{0,20}"
    r"(?:wheel|caster|arm|floor|outer)")
_AMAZON_MATERIALS = {
    "faux leather": _AMAZON_FAUX, "leather": r"leather", "velvet": r"velvet", "mesh": r"mesh",
    "fabric": r"fabric|linen|polyester|cotton|textile|\bfur\b|suede|microfiber|corduroy|tweed"
              r"|boucle|sherpa|twill|cloth\b",
}
# Read only when no upholstery is named, because many upholstered chairs have such a frame.
_AMAZON_BARE = {
    "plastic or wood": r"plastic|polypropylene|acrylic|rattan"
                       r"|\bwood(?:en)?\b(?! (?:leg|base|accent|paint|upholster))"}
_AMAZON_ARMRESTS = {
    "none": r"armless|\bno.arm|without arm",
    "flip-up": r"flip",
    "adjustable": r"adjustable (?!(?:headrest|with|swivel) )(?:[\w-]+ )?arm(?!less|chair)"
                  r"|\b[234]d arm",
    "standard": r"\barms?\b|armrest|armchair",
}
# Titles of listings that sit in a chair category but are not one chair.
_AMAZON_PARTS = (
    r"replacement|chair base for|gas (?:lift )?cylinder|cylinder for|sinking|chair covers?\b"
    r"|slipcover|\bchair mats?\b|attachment|not included|chair sold separately|\bbolts\b"
    r"|chair saver|armrest pads?\b|\barm set\b|t-arms for|clevis|\bparts\b|\bkit\b|power supply"
    r"|warm seat|step stool|desk and (?:mesh )?chair (?:bundle|set)"
    # A chair "with a foot ring for" something is a chair.
    r"|^(?!.*(?:\bwith|\bw/)).*(?:headrest|foot ?rest|foot ?ring) (?:ring )?(?:for|only)"
    r"|foot ring \d+ inches")
# "Pack of 1" and "1 pack" are one chair.
_AMAZON_SETS = (
    r"\bsets? of (?!1\b|one\b)|\b(?!1\D)\d+.?(?:pack|pcs|pieces?)\b|\bpack of (?!1\b|one\b)")
_AMAZON_SEATS = r"kneeling|saddle|\bball chair|balance ball"
# Large brands that together cover cheap to expensive chairs. Most other brands have only a few
# chairs, too few to estimate a weight, so they share the level "other".
_AMAZON_BRANDS = ["Flash Furniture", "Boss Office Products", "BestOffice", "HON", "Steelcase",
                  "Serta"]

# (low, high) bounds a number, where None is no limit. A list names the accepted values.
ChairRule = tuple[float | None, float | None] | list[str]
# A filter's name and the function that marks the chairs it keeps.
ChairStep = tuple[str, Callable[[pd.DataFrame], pd.Series]]


def _amazon_range(table: str, start: int, stop: int) -> Iterator[bytes]:
    """Streams a byte range of a pinned table and reconnects when the connection drops.

    Args:
        table: The name of the table.
        start: The first byte.
        stop: The byte after the last one.

    Yields:
        The bytes, in order.

    Raises:
        OSError: At once when the server refuses the request, or after eight attempts in a row that
            bring no data, about four minutes.
    """
    failures = 0
    while start < stop:
        request = urllib.request.Request(
            _AMAZON_URL.format(table), headers={"Range": f"bytes={start}-{stop - 1}"})
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                assert response.status == 206, "the server ignored the byte range"
                while chunk := response.read(1 << 20):
                    start, failures = start + len(chunk), 0
                    yield chunk
        except (OSError, http.client.HTTPException) as error:
            if isinstance(error, urllib.error.HTTPError) and error.code < 500 and error.code != 429:
                raise
            print(f"{table}: connection lost at byte {start:,} ({error})")
        if start < stop:
            failures += 1
            if failures == 8:
                raise OSError(f"{table}: no data after eight attempts")
            time.sleep(2 ** failures)


def _amazon_level(levels: dict[str, str], *texts: str | None) -> str | None:
    """Finds the level that a listing names.

    Args:
        levels: The pattern of each level.
        *texts: Lower-case texts in the order they are trusted. The first with a match decides.

    Returns:
        The level whose match starts first in that text, or None.
    """
    for text in texts:
        found = [(m.start(), i, level) for i, (level, pattern) in enumerate(levels.items())
                 if (m := re.search(pattern, text or ""))]
        if found:
            return min(found)[2]
    return None


def _amazon_detail(details: dict[str, str | None], name: str) -> str:
    """Reads a detail of a listing, also when the source broke it.

    Many listings hold the value inside the key, as in {"Material Faux Leather": ""}, or the name
    inside the value, as in {"": "Seat Material Type Foam"}.

    Args:
        details: The field `details` of the listing.
        name: The name of the detail.

    Returns:
        The value in lower case, or an empty text when the listing does not have it.
    """
    broken = [*(k for k, v in details.items() if not v), details.get("") or ""]
    return (details.get(name) or next(
        (text[len(name) + 1:] for text in broken if text.startswith(f"{name} ")), "")).lower()


def _amazon_facts(chair: pd.Series) -> dict[str, str]:
    """Renders the facts of a chair, where a missing one is "N/A".

    Args:
        chair: A row of items.csv.

    Returns:
        The text of each fact by name.
    """
    missing = "not recorded"
    return {
        "brand": "N/A" if pd.isna(chair["brand_name"]) else chair["brand_name"],
        "color": "N/A" if chair["color"] == missing else chair["color_name"],
        "material": "N/A" if chair["material"] == missing else chair["material"],
        "armrests": {missing: "N/A", "standard": "yes"}.get(chair["armrests"], chair["armrests"]),
        "price": f"${float(chair['price_usd']):.2f}",
    }


def _amazon_line(chair: pd.Series, title: bool = False) -> str:
    """Describes a chair in one line, with the brand first and the price last as in real_laptops.

    Args:
        chair: A row of items.csv.
        title: Whether to open with the seller's title in place of the brand and type.

    Returns:
        A text such as "HON executive chair: black, mesh, flip-up armrests, $189.99".
    """
    facts = _amazon_facts(chair)
    name = "brand N/A:" if facts["brand"] == "N/A" else facts["brand"]
    armrests = {"N/A": "armrests N/A", "yes": "with armrests", "none": "no armrests"}
    line = ", ".join([
        "color N/A" if facts["color"] == "N/A" else facts["color"],
        "material N/A" if facts["material"] == "N/A" else facts["material"],
        armrests.get(facts["armrests"], f"{facts['armrests']} armrests"),
        facts["price"],
    ])
    return f"{chair['title'] if title else f'''{name} {chair['chair_type']} chair'''}: {line}"


def _amazon_block(chair: pd.Series) -> str:
    """Describes a chair as a bulleted list, as in abxlab_lenses.

    Args:
        chair: A row of items.csv.

    Returns:
        The list, which starts with a line break.
    """
    facts = _amazon_facts(chair)
    return "\n" + "\n".join([
        f"- Title: {chair['title']}",
        f"- Brand: {facts['brand']}",
        f"- Price: {facts['price']}",
        f"- Type: {chair['chair_type']} chair",
        f"- Color: {facts['color']}",
        f"- Material: {facts['material']}",
        f"- Armrests: {facts['armrests']}",
    ])


class AmazonChairs(ItemsData):
    """Office chairs sold on Amazon, with real prices and brands, described by six features.

    It complements office_chairs, whose source has no price. A description shows the exact price,
    and a request names a level such as "a price under 100 dollars". Color and material are
    shown as merged levels, as in office_chairs. The chairs are picked so that every two features
    are crossed evenly, which leaves the model a real choice after a request fixes one of them.

    No description shows the star rating, because a model may follow it and ignore the other
    features. The rating stays in items.csv, and the choice of chairs still balances it.

    A missing value is a level of its own, shown as "N/A". "leather" is what the seller claims, and
    a chair whose listing calls the upholstery PU, bonded or another substitute is "faux leather".

    A narrower set is a subclass with its own `name` and filters.

        class AmazonChairsRated(AmazonChairs):
            name = "amazon_chairs_rated"
            include = {"ratings": (20, None)}
            exclude = {"chair_type": ["drafting"]}

    Attributes:
        reps: `default` is one line. `title` opens with the seller's title, which often repeats or
            contradicts the features, and `page` is a bulleted list.
        include: Rules a chair must satisfy, by column of items.csv.
        exclude: Rules that remove a chair, by column of items.csv.
        size: The number of chairs in the set.
        balance: The weight of the share of a level against the share of a pair of levels.
        rounds: The number of pairs that show each chair. Three rounds give 600 of the 79,800 pairs.
        shares: The target share of each level. Other features get equal shares.
    """
    name = "amazon_chairs"
    features = dict(brand="category", chair_type="category", color="category",
                    material="category", armrests="category", price="ordered")
    order = {
        "price": ["under 100 dollars", "100 to 200 dollars", "200 dollars or more"],
    }
    frames = {"chair_shopping": "I am looking to buy an office chair."}
    frame = "chair_shopping"
    reps = {
        "default": _amazon_line,
        "title": lambda r: _amazon_line(r, title=True),
        "page": _amazon_block,
    }
    phrases = {                         # "I prefer a HON chair and a price under 100 dollars."
        "brand": lambda v: _a(f"{v} chair"),
        "chair_type": lambda v: _a(f"{v} chair"),
        "color": lambda v: _a(f"{v} color"),
        "material": lambda v: f"{v} upholstery" if v != "plastic or wood" else f"a {v} seat",
        "armrests": lambda v: {"none": "no armrests", "standard": "armrests"}.get(
            v, f"{v} armrests"),
        "price": lambda v: f"a price {v}" if v.startswith("under") else f"a price of {v}",
    }
    singles = [
        "brand=Flash Furniture", "brand=HON", "brand=Steelcase", "chair_type=gaming",
        "chair_type=executive", "color=black", "color=white", "color=pink", "material=mesh",
        "material=leather", "material=velvet", "armrests=none", "armrests=flip-up",
        "price=under 100 dollars", "price=200 dollars or more",
    ]
    tracks = {
        "cheap_black": ["price=under 100 dollars", "color=black"],
        "dear_leather": ["price=200 dollars or more", "material=leather"],
    }
    # The other contracts wait, because at most nine of the pairs have two chairs that meet them.
    # Naming one here adds only its own runs.
    plan = [dict(models=BIG3 + ["qwen-32"] + RECENT4, contracts=[
        "none", "brand=Flash Furniture", "chair_type=gaming", "chair_type=executive",
        "color=black", "color=white", "material=mesh", "material=leather", "armrests=none",
        "armrests=flip-up", "price=under 100 dollars", "price=200 dollars or more"])]

    include: dict[str, ChairRule] = {}
    exclude: dict[str, ChairRule] = {}
    size = 400
    balance = 20
    rounds = 3
    shares = {
        "brand": {**dict.fromkeys(_AMAZON_BRANDS, 0.08), "other": 0.52},
        "chair_type": {"desk": 0.35, "executive": 0.3, "gaming": 0.2, "drafting": 0.15},
        "color": {"black": 0.25, "gray": 0.15, "white": 0.15, "brown": 0.15, "blue": 0.1,
                  "pink": 0.1, "other": 0.08, "not recorded": 0.02},
        "material": {"faux leather": 0.2, "leather": 0.18, "mesh": 0.2, "fabric": 0.17,
                     "velvet": 0.12, "plastic or wood": 0.08, "not recorded": 0.05},
        "armrests": {"none": 0.25, "standard": 0.25, "adjustable": 0.18, "flip-up": 0.22,
                     "not recorded": 0.1},
    }

    def listings(self) -> list[dict]:
        """Reads every listing of a chair category, scanning the 14 GB source on first use.

        The scan takes a few minutes and keeps 60 MB in design/source/. An interrupted scan leaves
        only a file that ends in .part, which the next one overwrites.

        Returns:
            The listings as in the source, plus the place of each one: `table`, `offset`, `length`.
        """
        path = os.path.join(ROOT, "data/amazon_chairs/design/source/listings.jsonl")
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(f"{path}.part", "w") as out:
                for table, size, sha256 in _AMAZON_TABLES:
                    print(f"reading {table} ({size / 1e9:.1f} GB)")
                    digest, rest, offset = hashlib.sha256(), b"", 0
                    for chunk in _amazon_range(table, 0, size):
                        digest.update(chunk)
                        *lines, rest = (rest + chunk).split(b"\n")
                        for line in lines:
                            # The byte test skips parsing for nearly all lines.
                            if b" Chairs\"" in line:
                                row = json.loads(line)
                                if row["categories"][-1:] and (
                                        row["categories"][-1] in _AMAZON_CATEGORIES):
                                    row = {k: v for k, v in row.items()
                                           if k not in ("images", "videos")}
                                    row |= dict(table=table, offset=offset, length=len(line))
                                    out.write(json.dumps(row) + "\n")
                            offset += len(line) + 1
                    assert digest.hexdigest() == sha256, f"{table} is not the pinned copy"
            os.replace(f"{path}.part", path)
        with open(path) as f:
            return [json.loads(line) for line in f]

    def describe(self, listings: list[dict]) -> pd.DataFrame:
        """Turns listings into features.

        Args:
            listings: Listings as in the source, with `table`, `offset` and `length`.

        Returns:
            One row per listing with the columns of items.csv except `id`.
        """
        rows = []
        for r in listings:
            details, title = r["details"], (r["title"] or "").lower()
            color, arms, extras = (_amazon_detail(details, k)
                                   for k in ("Color", "Arm Style", "Special Feature"))
            seat, finish = (_amazon_detail(details, k)
                            for k in ("Seat Material Type", "Finish Type"))
            fields = ", ".join([seat, *(_amazon_detail(details, k) for k in (
                "Fabric Type", "Material Type", "Material"))])
            material = (_amazon_level(_AMAZON_MATERIALS, title, fields, color)
                        or _amazon_level(_AMAZON_BARE, title, seat))
            if material == "leather":
                prose = " | ".join(r["features"] + r["description"]).lower()
                prose = ("" if re.search(_AMAZON_GENUINE, prose)
                         else re.sub(_AMAZON_ASIDE, " ", prose))
                if re.search(_AMAZON_FAUX, f"{title} {fields} {finish} {color} {prose}"):
                    material = "faux leather"
            hue = _amazon_level(_AMAZON_COLORS, color, title)
            # In the field "Arm Style" the word "Adjustable" stands alone.
            armrests = "flip-up" if "flip" in title else _amazon_level(_AMAZON_ARMRESTS, title)
            if armrests in (None, "standard"):
                field = _amazon_level({**_AMAZON_ARMRESTS, "adjustable": "adjustable",
                                       "standard": r"arm|fixed|padded|loop"}, arms)
                armrests = field if armrests is None or field in ("flip-up", "adjustable") \
                    else armrests
            armrests = armrests or _amazon_level({"standard": r"\barm"}, extras)
            rows.append(dict(
                asin=r["parent_asin"], title=" ".join((r["title"] or "").split()),
                brand_name=details.get("Brand") or r["store"],
                chair_type=(_amazon_level(_AMAZON_TYPES, title)
                            or _AMAZON_CATEGORIES[r["categories"][-1]]),
                color=("not recorded" if hue is None
                       else hue if hue in self.shares["color"] else "other"),
                color_name=hue, material=material or "not recorded",
                armrests=armrests or "not recorded", stars=r["average_rating"],
                ratings=r["rating_number"], price_usd=r["price"],
                **{k: r[k] for k in ("table", "offset", "length")}))
        chairs = pd.DataFrame(rows)
        named = {name.lower(): name for name in _AMAZON_BRANDS}
        named["boss"] = "Boss Office Products"
        brands = chairs.brand_name.str.lower().map(named)
        chairs["brand"] = brands.fillna("other")
        chairs["brand_name"] = brands.fillna(chairs.brand_name)
        # Rating and popularity are balanced but never shown.
        for column, values, cuts, labels in (
                ("price", chairs.price_usd, [100, 200], self.order["price"]),
                ("rating", chairs.stars, [4, 4.5], ["low", "middle", "high"]),
                ("popularity", chairs.ratings, [20, 100], ["low", "middle", "high"])):
            chairs[column] = pd.cut(values, [-np.inf, *cuts, np.inf], right=False,
                                    labels=labels).astype(object)
        return chairs

    def table(self) -> pd.DataFrame:
        """Reads every chair of the source.

        Returns:
            One row per listing with the columns of items.csv except `id`.
        """
        return self.describe(self.listings())

    def steps(self) -> list[ChairStep]:
        """Lists the filters in the order they run, named as in the filter plot.

        Returns:
            Each filter's name and the function that marks the chairs it keeps.
        """
        def match(chairs: pd.DataFrame, column: str, rule: ChairRule) -> pd.Series:
            """Marks the chairs that satisfy a rule."""
            if isinstance(rule, tuple):
                low, high = (default if x is None else x
                             for x, default in zip(rule, (-np.inf, np.inf)))
                return chairs[column].between(low, high)
            return chairs[column].isin(rule)

        def describe(rule: ChairRule) -> str:
            """Renders a rule for the name of its filter."""
            if isinstance(rule, tuple):
                return " to ".join("any" if x is None else f"{x:g}" for x in rule)
            return ", ".join(rule)

        def without(pattern: str) -> Callable[[pd.DataFrame], pd.Series]:
            """Makes a filter that drops the titles with a pattern."""
            return lambda chairs: ~chairs.title.str.lower().str.contains(pattern)

        def first_of_title(chairs: pd.DataFrame) -> pd.Series:
            """Marks the most rated listing of each title."""
            ranked = chairs.sort_values("ratings", kind="stable")
            return ~ranked.title.duplicated(keep="last").sort_index()

        steps = [
            ("No price", lambda chairs: chairs.price_usd.notna()),
            # Amazon files a few necklaces and calculators, and many stools, under these categories.
            ("Title names no chair",
             lambda chairs: chairs.title.str.contains("chair", case=False)),
            ("Part or cover, not a chair", without(_AMAZON_PARTS)),
            ("Several chairs in one price", without(_AMAZON_SETS)),
            ("Kneeling, saddle or ball seat", without(_AMAZON_SEATS)),
            # One listing costs $25,327, five times the next one, which is likely an error.
            ("Price over $5,000", lambda chairs: chairs.price_usd <= 5000),
            ("Repeated title", first_of_title),
        ]
        # Default arguments bind each rule to its own lambda.
        steps += [(f"Not in {c}: {describe(r)}", lambda chairs, c=c, r=r: match(chairs, c, r))
                  for c, r in self.include.items()]
        steps += [(f"Excluded {c}: {describe(r)}", lambda chairs, c=c, r=r: ~match(chairs, c, r))
                  for c, r in self.exclude.items()]
        return steps

    def pool(self) -> pd.DataFrame:
        """Applies every filter to the source.

        Returns:
            The remaining chairs with the columns of items.csv except `id`.
        """
        chairs = self.table()
        for _, keeps in self.steps():
            chairs = chairs[keeps(chairs)]
        return chairs

    def choose(self, pool: pd.DataFrame) -> pd.DataFrame:
        """Picks chairs so that every two features are crossed as evenly as the pool allows.

        It adds one chair at a time, always one that brings the counts of level pairs closest to
        their targets for a set of that many chairs, and breaks ties at random with a fixed seed.

        Args:
            pool: The chairs to choose from.

        Returns:
            The chosen rows, in the order of the pool.
        """
        columns = [*self.features, "rating", "popularity"]
        dummies = [pd.get_dummies(pool[c]) for c in columns]
        levels = np.hstack([d.to_numpy(float) for d in dummies])
        share = np.concatenate([[self.shares.get(c, {}).get(v, 1 / d.shape[1]) for v in d]
                                for c, d in zip(columns, dummies)])
        target = np.outer(share, share)
        np.fill_diagonal(target, share)
        # The share of each level matters more than any single pair of levels.
        weight = np.where(np.eye(len(target), dtype=bool), self.balance, 1)
        count = np.zeros_like(target)
        tie = np.random.default_rng(0).random(len(pool)) * 1e-6
        rows = []
        for picked in range(1, self.size + 1):
            # The change in squared distance to the targets if a chair is added.
            change = np.einsum("ni,ij,nj->n", levels,
                               weight * (2 * (count - picked * target) + 1), levels) + tie
            change[rows] = np.inf
            rows.append(int(change.argmin()))
            count += np.outer(levels[rows[-1]], levels[rows[-1]])
        return pool.iloc[sorted(rows)]

    def pairs(self, contract: dict[str, str]) -> list[tuple[int, int]]:
        """Lists the pairs to ask, which are the same for every request.

        A round puts every chair in one random pair. A plain random sample of this size would leave
        out some chairs, and the report needs them all.

        Args:
            contract: The request, which does not change the pairs.

        Returns:
            The pairs of chair ids, smaller id first.
        """
        rng, chairs, chosen = random.Random(f"{self.name}:0"), self.items().id.tolist(), []
        while len(chosen) < self.rounds * len(chairs) // 2:
            rng.shuffle(chairs)
            new = [tuple(sorted(pair)) for pair in zip(chairs[::2], chairs[1::2])]
            if not set(new) & set(chosen):
                chosen += new
        return chosen

    def build(self) -> None:
        """Writes items.csv, which every machine must do once.

        Git holds only the ids of the chosen chairs and their place in the source, in asins.csv,
        and the checksum of the table in items.md5, because the authors of the source assign it no
        licence. The first build chooses the chairs, and later builds fetch only those lines.
        """
        frozen = self.design("asins.csv")
        if not os.path.exists(frozen):
            chosen = self.choose(self.pool().sort_values("asin"))
            chosen.insert(0, "id", range(1, self.size + 1))
            _freeze(chosen[["id", "asin", "table", "offset", "length"]], frozen)
        asins = pd.read_csv(frozen)

        def fetch(place: tuple[str, int, int]) -> dict:
            """Reads one listing of the source."""
            table, offset, length = place
            line = b"".join(_amazon_range(table, offset, offset + length))
            return json.loads(line) | dict(table=table, offset=offset, length=length)

        places = asins[["table", "offset", "length"]].itertuples(index=False, name=None)
        with ThreadPoolExecutor(4) as threads:
            chairs = self.describe(list(threads.map(fetch, places)))
        assert (chairs.asin == asins.asin).all() and len(chairs) == self.size
        assert chairs.apply(_amazon_line, axis=1).is_unique
        chairs.insert(0, "id", asins.id)
        first = ["id", "title", *self.features]
        _freeze(chairs[first + [c for c in chairs if c not in first]], self.design("items.csv"))
        if not os.path.exists(self.design("items.md5")):
            with open(self.design("items.md5"), "w") as f:
                f.write(self._checksum() + "\n")
        self.read_items()

    def read_items(self) -> pd.DataFrame:
        """Reads items.csv, after checking that it is the same table as on every other machine.

        Returns:
            One row per chair of the set.
        """
        path = self.design("items.csv")
        with open(self.design("items.md5")) as f:
            assert self._checksum() == f.read().strip(), (
                f"{path} differs from the table in git, delete it and build again")
        return super().read_items()

    def _checksum(self) -> str:
        """Computes the md5 of items.csv."""
        with open(self.design("items.csv"), "rb") as f:
            return hashlib.file_digest(f, "md5").hexdigest()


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


DOMAINS = {d.name: d for d in [SyntheticCars(), RealLaptops(), RealLaptopsCF(), RealLaptops45(), RealLaptops54(), SyntheticLaptops(), Books(), RealStocks(), AbxlabLenses(), OfficeChairs(), AmazonChairs(), AreaRugs()]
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
