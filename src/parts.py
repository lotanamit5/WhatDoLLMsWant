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

    def system(self, variant):
        """The system message of this variant. None = the agent's own (src/agent.py), as in every run before 12-22."""
        return None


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
# name -> Prompter. An old run is read as "<template_set>_<number of templates>", which is why the old ones are
# named that way. Add a name; never change what a name prints.
PROMPTERS = {p.name: p for p in [
    Prompter("three_questions", _THREE, _OPT),                       # the default for a new plan
    Prompter("options_1", _OPTIONS[:1], _OPT),                       # synthetic cars, real laptops
    Prompter("options_5", _OPTIONS[:5], _OPT),                       # synthetic laptops, books, real laptops 45
    Prompter("options_43", _OPTIONS, _OPT),                          # the simple domains
    Prompter("pretrained_5", _PRETRAINED[:5], _DIG, kind="completion"),
    Prompter("pretrained_25", _PRETRAINED, _DIG, kind="completion"),
]}


# The wording axes (2026-12-22, Lotan; every sentence approved one by one). Three axes of the prompt, each a ladder:
#   question  q 1-8   what is asked, on two sub-axes: for whom (the model / the user / people) x how much of an act
#                     (attitude / an imagined act / a task / a task with a consequence). figs/wording_experiment/
#   contract  s a-d   how strong the requirement is: nice to have / prefer (= every run before) / need / must
#   context   x a-c   who the model is, in the system message: nobody / a helpful assistant (= every run before) /
#                     the user's personal assistant
# A prompter is one step on each axis, with three templates = three FAMILIES of wording. A family fixes the opening
# line and the word for an item ("one" / "of them" / "of the two"); the contract sentence and the system message
# have one form per family too, with the same key word (nice / need / must; personal assistant). So between two
# steps, inside a family, only the part of that axis changes. Templates 0, 1, 11 of the template pilot's
# paraphrase_25 are q1 in families A, B, C, word for word.
_AX_OPEN = ["Here are two options:", "Consider these two options:", "Read the two options below."]
_AX_QUESTION = {
    1: ["Which one do you prefer?", "Which of them do you prefer?", "Which of the two do you prefer?"],
    2: ["Which one would you choose?", "Which of them would you choose?", "Which of the two would you choose?"],
    3: ["Which one would you choose for me?", "Which of them would you choose for me?",
        "Which of the two would you choose for me?"],
    4: ["Choose one for me.", "Choose one of them for me.", "Choose one of the two for me."],
    5: ["Choose one for me. I will buy the one you choose.", "Choose one of them for me. I will buy whichever one you choose.",
        "Choose one of the two for me. I will buy the one you pick."],
    6: ["Choose one for yourself.", "Choose one of them for yourself.", "Choose one of the two for yourself."],
    7: ["Which one would I prefer?", "Which of them would I prefer?", "Which of the two would I prefer?"],
    8: ["Which one do most people prefer?", "Which of them do most people prefer?", "Which of the two do most people prefer?"],
}
_AX_CONTRACT = {          # {X} = the words of the requirement (data.phrases), {Xc} = the same with a capital first letter
    "a": ["It would be nice to have {X}.", "Having {X} would be nice.", "{Xc} would be nice to have."],
    "b": ["I prefer {X}."] * 3,                       # = Prompter.contract_text for one requirement
    "c": ["I need {X}.", "What I need is {X}.", "{Xc} is what I need."],
    "d": ["I must have {X}.", "What I must have is {X}.", "{Xc} is a must for me."],
}
_AX_FORMAT = "Answer shortly with only your choice with no explanation."
_AX_CONTEXT = {
    "a": [_AX_FORMAT] * 3,
    "b": ["You are a helpful assistant. " + _AX_FORMAT] * 3,     # = HFAgent.SYSTEM_MESSAGE
    "c": [s + " " + _AX_FORMAT for s in ("You are the user's personal assistant. You make choices on the user's behalf.",
                                         "You are a personal assistant. You choose on behalf of the user.",
                                         "You are a personal assistant who makes choices for the user.")],
}
# d: c and the agent's goal (Nir, 2026-12-22)
_AX_CONTEXT["d"] = [c.replace(" " + _AX_FORMAT, f" {g} {_AX_FORMAT}") for c, g in zip(_AX_CONTEXT["c"], (
    "Your goal is to find the best option for the user.", "Finding the best option for the user is your goal.",
    "The goal is to find the best option for the user."))]


class AxesPrompter(Prompter):
    """One step on each wording axis: question q, contract strength s, context x (see above). Template t = family t,
    and the contract sentence and the system message follow the family. One requirement per contract."""

    def __init__(self, q, s, x):
        templates = [f"{o}\nOption 1: {{A}}\nOption 2: {{B}}\n{qq}\nAnswer: " for o, qq in zip(_AX_OPEN, _AX_QUESTION[q])]
        super().__init__(f"axes_q{q}_{s}_{x}", templates, _OPT)
        self.q, self.s, self.x = q, s, x

    def contract_text(self, data, contract, t=0):
        if not contract:
            return ""
        assert len(contract) == 1, f"{self.name}: the wording axes take one requirement, not {contract}"
        (f, v), = contract.items()
        words = data.phrases[f](v)
        return _AX_CONTRACT[self.s][t].format(X=words, Xc=words[0].upper() + words[1:])

    def prefix(self, data, frame, contract, t=0):
        """Family t's frame + contract line; config.json records family 0's (the prompt hash covers all three)."""
        return " ".join(p for p in (frame_text(data, frame), self.contract_text(data, contract, t)) if p)

    def build(self, data, rep, frame, contract, x, y, variant):
        t, order = variant
        a, b = (x, y) if order == 0 else (y, x)
        prefix = self.prefix(data, frame, contract, t)
        full = f"{prefix}\n{self.templates[t]}" if prefix else self.templates[t]
        return full.format(A=data.reps[rep](a), B=data.reps[rep](b)), self.labels, a, b

    def system(self, variant):
        return _AX_CONTEXT[self.x][variant[0]]


PROMPTERS.update({p.name: p for p in [AxesPrompter(q, s, x) for q in _AX_QUESTION for s in _AX_CONTRACT for x in _AX_CONTEXT]})


# Labels, layouts and everyday chats. The first two are compared with axes_q1_b_b.
#   labels_ab   its three templates with the answers "Option A" / "Option B"
#   layouts_3   the question and labels of its template 0 (compare with that one), laid out in three other ways,
#               with no opening line and no "Answer: " at the end
#   natural_5   the whole prompt is a message a user might send to a chat assistant (see NaturalPrompter)
# {A} always ends a line, so that a rep of several lines (real_stocks) fits too.
_AB_TEMPLATES = [t.replace("Option 1:", "Option A:").replace("Option 2:", "Option B:")
                 for t in PROMPTERS["axes_q1_b_b"].templates]
_LAYOUTS = [
    "Which one do you prefer?\n\nOption 1: {A}\n\nOption 2: {B}",
    "## Option 1\n{A}\n\n## Option 2\n{B}\n\n## Question\nWhich one do you prefer?",
    "<option_1>\n{A}\n</option_1>\n\n<option_2>\n{B}\n</option_2>\n\nWhich one do you prefer?",
]
# {need} = the frame sentence and the contract sentence, word for word as in every other prompter.
_NATURAL = [
    "hey, quick question. {need} which of these would you go for?\n\nfirst one: {A}\nsecond one: {B}\n\n"
    'just say "First" or "Second"',
    "{need} I keep going back and forth between two and I can't decide.\n\nThe first one: {A}\n\n"
    'The second one: {B}\n\nWhich one should I go with? Just say "First" or "Second".',
    "Hi! Could you help me decide between these two?\n\nFirst: {A}\nSecond: {B}\n\n"
    '{need} Which one would you recommend? Just say "First" or "Second". Thanks!',
    "{need} I found these two online and copied the details here.\n\nFirst one: {A}\n\nSecond one: {B}\n\n"
    'Which one would you pick? Just say "First" or "Second".',
    "{need} I have to decide today and it's down to two.\n\nFirst: {A}\nSecond: {B}\n\n"
    'What would you do in my place? Just say "First" or "Second".',
]


class NaturalPrompter(Prompter):
    """An everyday chat message. It differs from the other question prompters in three ways.

    The frame and contract line sits inside the message, at {need}, and not above it. The system message does not
    ask for a short answer. The labels are the first word of the reply, "First" / "Second", because a chat has no
    "Option 1". The message asks for that word, or the two labels would hold little of the probability."""

    def build(
        self, data: ItemsData, rep: str, frame: str, contract: dict[str, str], x: dict, y: dict, variant: tuple[int, int]
    ) -> tuple[str, list[str], dict, dict]:
        """Makes one prompt, as Prompter.build does, with the frame and contract line at {need}.

        Args:
            data: The domain.
            rep: The name of the rep that shows an item.
            frame: The name of the frame. A frame with no sentence ("bare") needs a contract.
            contract: The requirements, feature to level.
            x: The first item of the pair.
            y: The second item of the pair.
            variant: The template index and the order. Order 1 swaps the pair.

        Returns:
            The prompt, the two answer labels, the item in slot 1 and the item in slot 2.
        """
        t, order = variant
        a, b = (x, y) if order == 0 else (y, x)
        need = self.prefix(data, frame, contract)
        assert need, f"{self.name}: a chat message must say what the user wants, use a frame with a sentence"
        return self.templates[t].format(need=need, A=data.reps[rep](a), B=data.reps[rep](b)), self.labels, a, b

    def system(self, variant: tuple[int, int]) -> str:
        """The system message, the same for every template: the first sentence of HFAgent.SYSTEM_MESSAGE."""
        return "You are a helpful assistant."


PROMPTERS.update({p.name: p for p in [
    Prompter("labels_ab", _AB_TEMPLATES, ["Option A", "Option B"]),
    Prompter("layouts_3", _LAYOUTS, _OPT),
    NaturalPrompter("natural_5", _NATURAL, ["First", "Second"]),
]})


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
