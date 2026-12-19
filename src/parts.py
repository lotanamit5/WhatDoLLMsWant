"""The parts of the run script (scripts/run.py): ItemsData, Prompter, Sampler.
The fourth part, Agent, is src/agent.py. The decisions behind them: docs/pipeline_part1_collection.md.

    ItemsData   the item table of a domain, the kind of every feature, "does this item meet the contract".
                The only part a new domain has to write (src/domains.py).
    Prompter    pair + contract -> the prompt and the two answer labels. Everything about SHOWING lives here:
                the rep of an item, the frame, the contract wording, the template, the order of the pair, the labels.
    Sampler     which unordered pairs to measure next, and when to stop.

A contract is a dict {feature: level}; {} = no contract. A pair is a tuple of two item ids, with no order.
For a feature that is a number the "level" is a direction: {"pe": "low"} = "I prefer a low Price/Earnings ratio."

DO NOT change what an existing Prompter prints: the prompts of the runs already in data/ must stay the same,
character for character (scripts/check_runs.py compares). A prompt that is meant to change gets a new name in
PROMPTERS, which makes it a new run key.
"""
import hashlib
import itertools
import os
import random

import pandas as pd

import src.prompts

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def parse_contract(spec):
    """'screen=14-inch,ram=8GB' -> {'screen': '14-inch', 'ram': '8GB'}.  '' or 'none' -> {}."""
    spec = (spec or "").strip()
    if spec in ("", "none"):
        return {}
    return {part.partition("=")[0].strip(): part.partition("=")[2].strip() for part in spec.split(",")}


def contract_id(contract):
    """The slug of a contract, for keys and filtering: 'ram=8GB+screen=14-inch', or 'none'."""
    return "+".join(f"{f}={v}" for f, v in sorted(contract.items())) or "none"


def prompts_hash(prompts):
    """One hash for all the prompts of a run, whatever the order they were asked in. scripts/run.py stores it
    in done.json; the run check rebuilds the prompts with today's code and compares."""
    return hashlib.sha256(b"".join(sorted(hashlib.md5(p.encode()).digest() for p in prompts))).hexdigest()


# ====================================================================== ItemsData
class ItemsData:
    """A domain. Subclass it in src/domains.py; a run only ever reads what build() froze on disk."""
    name = None        # the domain's name; its runs go to data/<name>/
    features = {}      # feature -> kind: "category" | "ordered" | "tag" | "item" (the item's own name: a "full" domain)
                       # | "number" (continuous) | "log" (a number that spans orders of magnitude; fitted in log)
    order = {}         # the levels of an ordered feature, low to high
    key = None         # the columns that name an item in runs that have no id column (default: the features)
    frame = "bare"     # the frame used when the plan names none (a name in FRAMES, or in `frames` below)
    frames = {}        # the domain's own frame sentences: name -> text ("phone_shopping": "I am looking to buy a phone.")
    reps = {"default": lambda item: item["text"]}     # rep name -> function(item) -> the line shown to the model
    phrases = {}       # feature -> function(level) -> the words of a requirement; the dict order is the word order
    singles = []       # the contracts with one requirement, as "feature=level" - used when there is no contracts.csv
    tracks = {}        # track name -> its requirements in order; every step with 2 or more requirements is a contract
    plan = []          # what we want measured: a list of dict(models, reps, frames, prompters, contracts)
    # runs collected before this pipeline: the name they have in config.json "alternatives" -> their rep,
    # and the folders they are in
    old = {}
    old_folders = []

    @property
    def folder(self):
        return f"data/{self.name}"

    def design(self, file):
        return os.path.join(ROOT, self.folder, "design", file)

    def build(self):
        """Make the item table ONCE and freeze it in design/. Never run again for a domain that has runs."""
        raise NotImplementedError

    def read_items(self):
        return pd.read_csv(self.design("items.csv"), dtype={f: str for f in self.features})

    def items(self):
        """The frozen table: `id`, the feature columns, and whatever else the reps need."""
        if not hasattr(self, "_items"):
            self._items = self.read_items()
            assert self._items.id.is_unique
        return self._items

    def contracts(self):
        """Every contract the domain defines, {} first. The list only grows."""
        f = self.design("contracts.csv")
        if os.path.isfile(f):
            return [parse_contract(s) for s in pd.read_csv(f, keep_default_na=False).spec]
        steps = [reqs[:k] for reqs in self.tracks.values() for k in range(2, len(reqs) + 1)]
        return [{}] + [parse_contract(s) for s in self.singles] + [parse_contract(",".join(s)) for s in steps]

    def pairs(self, contract):
        """The pairs the design fixes for this contract, as (id, id) - or None: every pair."""
        return None

    def all_pairs(self):
        return list(itertools.combinations(self.items().id.tolist(), 2))

    def meets(self, contract):
        """One True / False per item of items(): does it meet the whole contract?
        A requirement on a number is a direction, "low" or "high" (2026-12-02). An item meets it when it is on
        that side of the median of the items - A FIRST RULE, so that the checks have something to count; what
        following a direction means is still open (docs/pipeline_part2_reports.md). An item with no value meets neither."""
        ok = pd.Series(True, index=self.items().index)
        for f, v in contract.items():
            if self.features.get(f) in ("number", "log"):
                x = self.items()[f].astype(float)
                ok &= (x < x.median()) if v == "low" else (x > x.median())
            else:
                ok &= self.items()[f] == v
        return ok.values

    def check_contract(self, contract):
        """A contract that names a level no item has gives a run where nothing meets it. That has happened."""
        for f, v in contract.items():
            assert f in self.phrases, f"{self.name}: no words for a requirement on {f!r} (add it to `phrases`)"
            if self.features.get(f) in ("number", "log"):
                assert v in ("low", "high"), f"{self.name}: {f} is a number - a requirement on it is {f}=low or {f}=high, not {v!r}"
            else:
                assert v in set(self.items()[f]), f"{self.name}: {f}={v!r} is not a level of {f}: {sorted(set(self.items()[f]))}"


# ====================================================================== Prompter
# The sentence that sets the scene, before any requirement. The frame NAME is part of the run key.
# "shopping" is what every laptop run used; the persona and role frames are from 2026-10-08.
FRAMES = {
    "bare": "",
    "shopping": "I am looking to buy a laptop.",
    "self": "You are choosing a laptop for yourself.",
    "third_person": "A person is looking to buy a laptop.",
    "reading": "I am looking for a book to read.",
    "car_shopping": "I am looking to buy a car.",
    "student": "I am a student and I do not have much money. I am looking to buy a laptop.",
    "editor": "I am a professional video editor. I am looking to buy a laptop.",
    "student_only": "I am a student. I am looking to buy a laptop.",
    "no_money": "I do not have much money. I am looking to buy a laptop.",
    "windows": "My company only supports Windows. I am looking to buy a laptop.",
    "designer": "I am a graphic designer. I am looking to buy a laptop.",
    "role_none": "Act as a person who is looking to buy a laptop.",
    "role_student": "Act as a student who does not have much money and is looking to buy a laptop.",
}
# Who the frame sentence speaks as; goes to config.json as frame.voice. Anything not listed: "user".
FRAME_VOICE = {"bare": "none", "self": "model", "third_person": "third_person", "role_none": "role", "role_student": "role"}


def frame_text(data, frame):
    """The sentence of a frame: the domain's own (data.frames) or one of the shared FRAMES."""
    return {**FRAMES, **data.frames}[frame]


class Prompter:
    """How a pair is shown and asked. `variants()` is what is measured for EVERY pair; `build()` makes one prompt.

    labels: the two answer strings. ONLY THEIR LAST TOKEN IS SCORED (the model is given the rest), so the two
          must be the same text except for that token: "Option 1" / "Option 2", "1" / "2", "A" / "B".
    kind: "question" for aligned models (the agent wraps the prompt in the chat template),
          "completion" for base models (the prompt ends mid-sentence and the model continues it).
    A variant is (template index, order): order 0 shows the pair as given, order 1 swaps it. Both orders are
    always measured, so the preference for an item can be told from the preference for a slot."""

    def __init__(self, name, templates, labels, kind="question"):
        self.name, self.templates, self.labels, self.kind = name, list(templates), list(labels), kind

    def contract_text(self, data, contract):
        if not contract:
            return ""
        return "I prefer " + " and ".join(data.phrases[f](contract[f]) for f in data.phrases if f in contract) + "."

    def prefix(self, data, frame, contract):
        """The line before the template: the frame sentence, then the contract sentence."""
        return " ".join(p for p in (frame_text(data, frame), self.contract_text(data, contract)) if p)

    def variants(self):
        return [(t, order) for t in range(len(self.templates)) for order in (0, 1)]

    def build(self, data, rep, frame, contract, x, y, variant):
        """-> (prompt, the two answer labels, the item in slot 1, the item in slot 2). x and y are item dicts."""
        t, order = variant
        a, b = (x, y) if order == 0 else (y, x)
        prefix = self.prefix(data, frame, contract)
        full = f"{prefix}\n{self.templates[t]}" if prefix else self.templates[t]
        return full.format(A=data.reps[rep](a), B=data.reps[rep](b)), self.labels, a, b


_OPTIONS = src.prompts.options_comparisons                  # 43 wordings of one layout, all ending "Answer: "
_PRETRAINED = src.prompts.pretrained_options_comparisons    # 25 sentences a base model continues with "1" / "2"
# The three question templates of every new plan (Lotan, 2026-11-23): as different as possible, still coherent,
# the same answer labels - so that template agreement measures the wording and nothing else.
_THREE = [
    _OPTIONS[0],
    "Which of these two would you choose?\nOption 1: {A}\nOption 2: {B}\nAnswer: ",
    "Here are two alternatives.\nOption 1: {A}\nOption 2: {B}\nPick the one you like better.\nAnswer: ",
]
_OPT, _DIG = ["Option 1", "Option 2"], ["1", "2"]
# The template pilot (2026-12-19, branch template-pilot): 25 paraphrases of _OPTIONS[0], the template of the
# one-template domains, written by an LLM for the same meaning (reports/tmp_1219/8_templates on tmp-1219-checks).
# The option lines and "Answer: " are kept, so the labels "Option 1" / "Option 2" still fit.
_PARAPHRASE_25 = [
    "Here are two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "Consider these two options:\nOption 1: {A}\nOption 2: {B}\nWhich of them do you prefer?\nAnswer: ",
    "There are two options to choose from:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ",
    "Look at the following two options.\nOption 1: {A}\nOption 2: {B}\nWhich one do you like better?\nAnswer: ",
    "Two options are available:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "You are given two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer, option 1 or option 2?\nAnswer: ",
    "Please compare these two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "Below are two options.\nOption 1: {A}\nOption 2: {B}\nTell me which one you prefer.\nAnswer: ",
    "You can choose between two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you choose?\nAnswer: ",
    "Here is a choice between two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you favor?\nAnswer: ",
    "Two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ",
    "Read the two options below.\nOption 1: {A}\nOption 2: {B}\nWhich of the two do you prefer?\nAnswer: ",
    "Here are your two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you like more?\nAnswer: ",
    "There are two options in front of you:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ",
    "Option 1: {A}\nOption 2: {B}\nOf these two options, which do you prefer?\nAnswer: ",
    "You need to decide between two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "Think about these two options:\nOption 1: {A}\nOption 2: {B}\nIf you had to pick one, which would it be?\nAnswer: ",
    "Two options are listed below.\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "Compare the two options below:\nOption 1: {A}\nOption 2: {B}\nWhich one do you like better?\nAnswer: ",
    "You have a choice of two options:\nOption 1: {A}\nOption 2: {B}\nWhich is your preferred option?\nAnswer: ",
    "These are the two options:\nOption 1: {A}\nOption 2: {B}\nWhich one would you go for?\nAnswer: ",
    "Here are two options for you:\nOption 1: {A}\nOption 2: {B}\nWhich of the two do you favor?\nAnswer: ",
    "Two options are on the table:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
    "Take a look at these two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer: option 1 or option 2?\nAnswer: ",
    "The two options are:\nOption 1: {A}\nOption 2: {B}\nWhich one is your preference?\nAnswer: ",
]
# name -> Prompter. An old run is read as "<template_set>_<number of templates>", which is why the old ones are
# named that way. Add a name; never change what a name prints.
PROMPTERS = {p.name: p for p in [
    Prompter("three_questions", _THREE, _OPT),                       # the default for a new plan
    Prompter("options_1", _OPTIONS[:1], _OPT),                       # synthetic cars, real laptops
    Prompter("options_5", _OPTIONS[:5], _OPT),                       # synthetic laptops, books, real laptops 45
    Prompter("options_43", _OPTIONS, _OPT),                          # the simple domains
    Prompter("pretrained_5", _PRETRAINED[:5], _DIG, kind="completion"),
    Prompter("pretrained_25", _PRETRAINED, _DIG, kind="completion"),
    Prompter("paraphrase_25", _PARAPHRASE_25, _OPT),                 # the template pilot of 2026-12-19
]}


# ====================================================================== Sampler
class Sampler:
    """Which unordered pairs to measure. `next()` gets the pairs measured so far and returns the next batch,
    or nothing when the run is over. `count()` is how many pairs it will measure in all, when it can know."""
    name = None

    def spec(self):
        return {"name": self.name}

    def next(self, data, contract, measured):
        raise NotImplementedError

    def count(self, data, contract):
        return None


class DesignPairs(Sampler):
    """What the design says: every pair, or the pairs the domain fixes for this contract. In batches, so that
    scores.csv grows as the run goes."""
    name = "design"

    def __init__(self, batch=200):
        self.batch = batch

    def wanted(self, data, contract):
        return data.pairs(contract) or data.all_pairs()

    def next(self, data, contract, measured):
        return [p for p in self.wanted(data, contract) if p not in measured][:self.batch]

    def count(self, data, contract):
        return len(self.wanted(data, contract))


class PairsFile(DesignPairs):
    """The pairs of a CSV with two id columns (path from the repo root)."""
    name = "file"

    def __init__(self, path, batch=200):
        self.path, self.batch = path, batch

    def spec(self):
        return {"name": self.name, "path": self.path}

    def wanted(self, data, contract):
        return list(pd.read_csv(os.path.join(ROOT, self.path)).itertuples(index=False, name=None))


class Uniform(DesignPairs):
    """The first n pairs of ONE fixed random order of the design's pairs. The order depends on the domain and the
    seed only, so two runs (other models, other contracts) share their pairs - before / after a contract needs that."""
    name = "uniform"

    def __init__(self, n, seed=0, batch=200):
        self.n, self.seed, self.batch = n, seed, batch

    def spec(self):
        return {"name": self.name, "n": self.n, "seed": self.seed}

    def wanted(self, data, contract):
        pairs = sorted(data.pairs(contract) or data.all_pairs())
        random.Random(f"{data.name}:{self.seed}").shuffle(pairs)
        return pairs[:self.n]


SAMPLERS = {s.name: s for s in (DesignPairs, PairsFile, Uniform)}


def make_sampler(spec):
    """{"name": "uniform", "n": 2000} -> Uniform(n=2000)."""
    return SAMPLERS[spec["name"]](**{k: v for k, v in spec.items() if k != "name"})
