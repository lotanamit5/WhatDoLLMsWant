"""Laptop contracts pilot: which conditions do real users state in a laptop request (VACOS-NLQ)?

    python scripts/laptop_contracts_pilot.py sample     download, draw the 200 queries, write the blind annotation file
    sbatch scripts/laptop_contracts_extract.sh          (cluster) qwen-72 -> local/raw_outputs_qwen-72.jsonl
    python scripts/laptop_contracts_pilot.py report     raw outputs -> conditions.csv, distributions.json, figs, tables.md
    python scripts/laptop_contracts_pilot.py score      the returned annotations -> precision, recall, level, operator
    python scripts/laptop_contracts_pilot.py compare_v2 the features against the human categories of dataset version 2

Everything with text of the dataset stays in reports/laptop_contracts_pilot/local/ (gitignored; CC BY-NC-SA 3.0).
A one-off analysis: it reads the item table of real_laptops and is not connected to the pipeline.
"""
import difflib
import hashlib
import itertools
import json
import os
import re
import sys
import urllib.request
import warnings

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = f"{ROOT}/reports/laptop_contracts_pilot"
LOCAL = f"{OUT}/local"
# VACOS-NLQ v1, laptop: 1,754 requests; key_facts are marked words with no feature. The commit is pinned.
URL = ("https://git.gesis.org/papenmaa/chiir21_naturallanguagequeries/-/raw/b943c40b0f6c54caf8023e2031d635390ca02679/"
       "VACOS_NLQ_v1/VACOS_NLQ_data.jsonl")
MD5 = "ab2cd80afa911a6149b9656937a0a69f"
# v2, the same commit: 1,695 of these requests, each key fact with a human category.
URL2, MD5_2 = URL.replace("_v1/VACOS_NLQ_data.jsonl", "_v2/VACOS_NLQ_data.json"), "b2208560569b46a3a52ae0b18272ea30"
V2 = {"brand": ["meta_brand", "meta_model"], "ram": ["hardware_core_ram"], "storage": ["hardware_core_storage"],
      "cpu": ["hardware_core_processor"], "price": ["purchase_price"], "os": ["software_os"], "battery": ["hardware_peri_battery"],
      "weight": ["outer_weight"], "gpu": ["hardware_core_graphics"], "use_case": ["purpose"]}      # screen size has no category of its own
SEED, N_SAMPLE, N_ANNOTATE, B = 20261229, 200, 50, 2000
SLOTS = 10                                 # rows per query in the annotation file, the same for every query
DOMAIN = ["brand", "screen_size", "ram", "storage", "cpu"]
OUTSIDE = ["price", "os", "battery", "weight", "gpu", "use_case", "other"]
FEATURES = DOMAIN + OUTSIDE
OPERATORS = ["=", "at least", "at most", "range", "not"]
NAMES = {"screen_size": "screen size", "ram": "RAM", "cpu": "CPU", "os": "OS", "gpu": "GPU", "use_case": "use case"}
SURVEY = {"ram": 0.88, "screen_size": 0.85, "storage": 0.80, "brand": 0.72}      # arXiv 2302.06398, n=277


# ---------------------------------------------------------------------- the sample
def sample():
    """The 200 queries (sample_ids.csv, in git), their text (local) and the blind annotation file of 50 (local).
    Drawn once: when sample_ids.csv is there, its ids are used."""
    os.makedirs(LOCAL, exist_ok=True)
    src = f"{LOCAL}/VACOS_NLQ_data.jsonl"
    if not os.path.exists(src):
        urllib.request.urlretrieve(URL, src)
    raw = open(src, "rb").read()
    assert hashlib.md5(raw).hexdigest() == MD5, f"{src} is not the pinned file"
    d = {str(x["ID"]): x for x in map(json.loads, raw.decode("utf-8").splitlines()) if x["domain"] == "laptop"}
    assert len(d) == 1754
    if not os.path.exists(f"{OUT}/sample_ids.csv"):
        ids = np.random.default_rng(SEED).choice(sorted(d, key=int), N_SAMPLE, replace=False)      # in random order,
        pd.DataFrame(dict(id=ids, annotate=[int(k < N_ANNOTATE) for k in range(N_SAMPLE)])         # so the first 50
                     ).to_csv(f"{OUT}/sample_ids.csv", index=False)                                # are a random 50
    ids = pd.read_csv(f"{OUT}/sample_ids.csv", dtype={"id": str})
    pd.DataFrame(dict(id=ids.id, query=[d[i]["text"] for i in ids.id])).to_csv(f"{LOCAL}/queries_200.csv", index=False)
    json.dump({i: d[i]["key facts"]["segments"] for i in ids.id}, open(f"{LOCAL}/segments_200.json", "w"), ensure_ascii=False)
    blind = f"{LOCAL}/annotate_50.csv"
    if not os.path.exists(blind):                                                # never over a file that may be filled in
        rows = [dict(query_id=i, slot=k + 1, query=d[i]["text"] if k == 0 else "") for i in ids.id[ids.annotate == 1] for k in range(SLOTS)]
        cols = ["feature", "operator", "value", "level", "strength", "type", "evidence"]
        pd.DataFrame(rows).reindex(columns=["query_id", "slot", "query"] + cols).to_csv(blind, index=False, encoding="utf-8-sig")
    print(f"{len(ids)} queries, {ids.annotate.sum()} to annotate -> {blind}")


# ---------------------------------------------------------------------- the levels, from the items table
ITEMS = pd.read_csv(f"{ROOT}/data/real_laptops/design/items.csv")


_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
          "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
          "twenty": 20, "thirty": 30, "hundred": 100, "thousand": 1000}


def nums(s):
    return [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", str(s))]


def digits(s):
    """ "eight gigs" -> "8 gigs" """
    return re.sub(r"\b(" + "|".join(_WORDS) + r")\b", lambda m: str(_WORDS[m[0].lower()]), str(s), flags=re.I)


def by_number(v):
    return sorted(set(v), key=lambda s: nums(s)[0])


_CPU = {"Core i3": r"\bi ?-?3\b", "Core i5": r"\bi ?-?5\b", "Core i7": r"\bi ?-?7\b", "Core M": r"\bcore ?m\b|\bm3\b",
        "Celeron": r"celeron", "Pentium": r"pentium", "Atom": r"\batom\b"}
_drive = lambda s: (nums(s)[0] * (1000 if "TB" in s else 1), re.search(r"SSD|HDD|Hybrid|Flash", s)[0])
STORAGE = {" + ".join(p.strip().replace("1.0TB", "1TB") for p in m.split("+")): sorted(_drive(p) for p in m.split("+"))
           for m in ITEMS.Memory.unique()}                                        # "128GB SSD + 1TB HDD" -> its drives
LEVELS = {
    "brand": sorted(ITEMS.brand.unique()),
    "screen_size": by_number(ITEMS.screen),
    "ram": by_number(ITEMS.ram),
    "storage": sorted(STORAGE, key=lambda k: (len(STORAGE[k]), STORAGE[k])),
    "cpu": [k for k, rx in _CPU.items() if ITEMS.Cpu.str.contains(rx, case=False).any()],     # families of the Cpu column
}
_BRAND = {"Asus": r"asus|zenbook|vivobook|\brog\b", "Lenovo": r"lenov|think ?pad|idea ?pad", "Acer": r"acer|predator|aspire", "MSI": r"\bmsi\b",
          "Dell": r"dell|alienware|inspiron|latitude|\bxps\b", "HP": r"\bhp\b|hewlett|packard|pavil|elite ?book|\benvy\b|\bomen\b|spectre",
          "Apple": r"apple|mac ?book|\bi?macs?\b|air ?book", "Microsoft": r"microsoft|surface", "Samsung": r"samsung", "Sony": r"sony|vaio",
          "Toshiba": r"toshiba", "LG": r"\blg\b", "Huawei": r"huawei|matebook", "Razer": r"razer", "Medion": r"medion",
          "Fujitsu": r"fujitsu", "Google": r"google|pixelbook", "IBM": r"\bibm\b", "Gateway": r"gateway", "Panasonic": r"panasonic|toughbook"}


def brands(s):
    return [b for b, rx in _BRAND.items() if re.search(rx, str(s), re.I)]


def name_hdd(s):
    """A "hard drive" named beside an SSD is an HDD: "SSD + hard drive", "SSD or hard drive". Alone it stays unnamed."""
    parts = re.split(r"(\+|&|/|\band\b|\bplus\b|\bor\b)", str(s), flags=re.I)
    ssd = [bool(re.search(r"ssd|solid", p, re.I)) for p in parts]
    return "".join(re.sub(r"hard[ -]?(disk|drive)( drive)?", "HDD", p, flags=re.I) if any(ssd) and not x else p for p, x in zip(parts, ssd))


def drives(s):
    """ "512gb ssd and a 1tb hard drive" -> [(512, "SSD"), (1000, "HDD")]; a part with no type ("1tb hard drive" alone) is None. """
    out = []
    for p in re.split(r"\+|&|\band\b|\bplus\b", name_hdd(s), flags=re.I):
        cap = re.search(r"(\d+(?:[.,]\d+)?|\ba\b)\s*(tb|t\b|ter+[ab]|gb|g\b|gig)", p, re.I)
        size = None if not cap else (1.0 if cap[1].lower() == "a" else nums(cap[1])[0]) * (1000 if cap[2][0] in "tT" else 1)
        kind = next((k for k, rx in [("Hybrid", r"hybrid|sshd"), ("SSD", r"ssd|solid"), ("Flash", r"flash|emmc"),
                                     ("HDD", r"hdd|hard disk drive")] if re.search(rx, p, re.I)), None)
        if size or kind:
            out.append(({1024.0: 1000.0, 2048.0: 2000.0}.get(size, size), kind))
    return out


# Decision (Lotan, 2026-12-29): these whole inches are the trade names of three levels, not other sizes. The only exception
# to "no rounding"; every other size must be equal. conditions.csv marks the rows that use it (trade_name = 1).
TRADE_INCH = {13.0: 13.3, 15.0: 15.6, 17.0: 17.3}


def match(feature, op, value, trade=TRADE_INCH):
    """The levels of real_laptops the stated value names. Equal or nothing: no rounding, and "at least 16GB" is 16GB
    only. Screen sizes: TRADE_INCH first (trade={} is the strict rule). A range names the levels inside it. A partly stated value ("SSD", "Intel") names every level it fits."""
    v = digits(value)
    if feature == "brand":
        return [b for b in LEVELS["brand"] if b in brands(v)]
    if feature == "cpu":
        fam = [k for k in LEVELS["cpu"] if re.search(_CPU[k], v, re.I)]
        return fam or (LEVELS["cpu"] if re.search("intel", v, re.I) and not nums(v) else [])
    if feature in ("ram", "screen_size"):
        v = re.sub(r"ddr ?\d\w?|\d+ ?mhz", "", v, flags=re.I) if feature == "ram" else v        # "8GB DDR4" is 8GB, not 4GB or 8GB
        n = [trade.get(x, x) if feature == "screen_size" else x for x in nums(v)]
        inside = (lambda x: min(n) <= x <= max(n)) if op == "range" and len(n) > 1 else (lambda x: x in n)
        return [l for l in LEVELS[feature] if inside(nums(l)[0])]
    fits = lambda want, have: (want[0] in (None, have[0])) and (want[1] in (None, have[1]))
    if op == "range":
        n, kind = nums(re.sub(r"(\d+)\s*tb", lambda m: str(int(m[1]) * 1000), v, flags=re.I)), (drives(v) or [(None, None)])[-1][1]
        return [l for l, d in STORAGE.items() if len(d) == 1 and len(n) > 1 and min(n) <= d[0][0] <= max(n) and kind in (None, d[0][1])]
    found = []
    for alt in re.split(r"\bor\b|/", name_hdd(v), flags=re.I):
        want = drives(alt)
        found += [l for l, d in STORAGE.items() if want and len(d) == len(want)
                  and any(all(fits(w, h) for w, h in zip(want, perm)) for perm in itertools.permutations(d))]
    return [l for l in LEVELS["storage"] if l in found]


def label(feature, op, value, levels):
    """The name of an outcome in the distributions: a level, or the set of levels a partly stated value fits."""
    if len(levels) <= 1:
        return levels[0] if levels else "off-grid"
    value = digits(value)
    if op == "range" and feature == "storage":
        return value.strip().lower()
    if feature == "cpu" and len(levels) == len(LEVELS["cpu"]):
        return "Intel, any"
    if feature == "storage":
        part = lambda d: f"{d[0] / 1000:g}TB" * (d[0] >= 1000) + f"{d[0]:g}GB" * (d[0] < 1000) if d[0] else ""
        alts = [" + ".join(f"{part(d)} {d[1] or ''}".strip() + ("" if d[0] and d[1] else ", any size" if d[1] else ", any type")
                           for d in drives(a)) for a in re.split(r"\bor\b|/", name_hdd(value), flags=re.I)]
        return " or ".join(alts)
    return " / ".join(levels)


# ---------------------------------------------------------------------- raw outputs -> conditions
def supported(feature, value, evidence):
    """The concrete parts of an explicit value (its numbers, brands, CPU families, drive types) are in the evidence too."""
    value, evidence = digits(value), digits(evidence)
    ev = nums(evidence.replace(",", "") + " " + evidence)
    ev += [x * 1000 for x in ev] + [x / 1000 for x in ev]                         # 1.5k, 1TB = 1000GB
    if re.search(r"\ba (tb|tera)", evidence, re.I):
        ev += [1, 1000]
    names = {"brand": brands, "storage": lambda s: [k for _, k in drives(s) if k],
             "cpu": lambda s: [k for k, rx in {**_CPU, "Intel": "intel", "AMD": r"\bamd\b|ryzen"}.items() if re.search(rx, s, re.I)]}
    has = names.get(feature, lambda s: [])
    return all(any(abs(n - e) < 1e-9 for e in ev) for n in nums(value)) and set(has(value)) <= set(has(evidence))


def locate(text, evidence):
    """(start, end) of the evidence in the request, or (-1, -1). Character by character, except capital letters and two traits of
    the source file: a quote is doubled there (15"" screen) and some spaces are doubled."""
    if not evidence.strip():
        return -1, -1
    rx = r"\s+".join(re.escape(w).replace('"', '"{1,2}') for w in evidence.split())
    m = re.search(rx, text, re.I)
    return m.span() if m else (-1, -1)


def parse(raw):
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        c = json.loads(m[0])["conditions"]
        return c if isinstance(c, list) else None
    except Exception:
        return None


def conditions(outputs, queries):
    """-> (the kept conditions, the dropped ones with the reason, the ids whose JSON could not be read)"""
    norm = lambda f, v: tuple(brands(v)) if f == "brand" and brands(v) else re.sub(r"\W+", "", v.lower())
    text, rows, unread = queries.set_index("id")["query"], [], []
    for o in outputs:
        found = parse(o["output"])
        if found is None:
            unread.append(o["id"])
            continue
        seen = set()
        for k, c in enumerate(found):
            r = dict(query_id=o["id"], cond=k + 1, **{x: str(c.get(x, "")).strip() for x in
                                                    ("feature", "operator", "value", "strength", "type", "evidence")})
            q, ev = text[o["id"]], str(c.get("evidence", ""))
            r["evidence"], (r["start"], r["end"]) = ev, locate(q, ev)
            r["drop"] = ("evidence not in the text" if r["start"] < 0 else
                         "not in the schema" if r["feature"] not in FEATURES or r["operator"] not in OPERATORS
                         or r["strength"] not in ("must", "prefer") or r["type"] not in ("explicit", "vague") else
                         "value not in the evidence" if r["type"] == "explicit" and not supported(r["feature"], r["value"], ev) else "")
            key = r["feature"], r["operator"], norm(r["feature"], r["value"]), r["type"]          # rule 8: said twice = listed once
            r["drop"] = r["drop"] or ("said twice" if key in seen else "")
            seen |= set() if r["drop"] else {key}
            lev = match(r["feature"], r["operator"], r["value"]) if r["feature"] in DOMAIN and r["type"] == "explicit" else []
            r["level"] = (" | ".join(lev) or "off-grid") if r["feature"] in DOMAIN and r["type"] == "explicit" else ""
            r["trade_name"] = int(r["feature"] == "screen_size" and lev != match("screen_size", r["operator"], r["value"], {})) if lev else 0
            r["outcome"] = ("" if r["feature"] not in DOMAIN else "vague" if r["type"] == "vague" else
                            "negated" if r["operator"] == "not" else label(r["feature"], r["operator"], r["value"], lev))
            rows.append(r)
    d = pd.DataFrame(rows)
    return d[d["drop"] == ""].drop(columns="drop").reset_index(drop=True), d[d["drop"] != ""], unread


# ---------------------------------------------------------------------- statistics, bootstrap over queries
def ci(boot):
    with warnings.catch_warnings():                      # a feature nobody mentions has no interval
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanpercentile(boot, [2.5, 97.5], axis=0)


class Boot:
    """W: how often each query is in each of the B resamples (the first row is the sample itself)."""

    def __init__(self, n, seed=SEED):
        self.n = n
        self.W = np.vstack([np.ones(n), np.random.default_rng(seed).multinomial(n, np.full(n, 1 / n), size=B)])

    def ratio(self, top, bottom=None):
        """sum(top) / sum(bottom) over queries (bottom None: the number of queries) -> (estimate, low, high)"""
        x = self.W @ np.asarray(top, float)
        y = self.W @ (np.ones(self.n) if bottom is None else np.asarray(bottom, float))
        with np.errstate(invalid="ignore", divide="ignore"):
            r = x / (y[:, None] if x.ndim > 1 else y)
        return r[0], *ci(r[1:])


MASKS = np.array(list(itertools.product([0, 1], repeat=len(DOMAIN))))
PAIRS = list(itertools.combinations(range(len(DOMAIN)), 2))


def count_model(p, steps=300):
    """The compound sampler: draw how many features (their real distribution), then which ones, with one weight per
    feature, set so that every feature comes out as often as in the data. p: (.., 32) -> P of each subset, and weights."""
    size, marg = MASKS.sum(1), p @ MASKS
    pk = np.stack([p[..., size == k].sum(-1) for k in range(len(DOMAIN) + 1)], -1)
    w = np.maximum(marg, 1e-9)
    for _ in range(steps):
        s = np.exp(np.log(w) @ MASKS.T)
        z = np.stack([s[..., size == k].sum(-1) for k in range(len(DOMAIN) + 1)], -1)
        m = s * (pk / z)[..., size]
        w = np.maximum(w * marg / np.maximum(m @ MASKS, 1e-12), 1e-9)
        w = w / w.max(-1, keepdims=True)
    return m, w


def independent(p):
    marg = p @ MASKS
    return np.prod(np.where(MASKS == 1, marg[..., None, :], 1 - marg[..., None, :]), -1)


def misfit(counts, model):
    """G2 of the 32 subsets against a model fitted on them, and its p-value by simulating from that model."""
    n = counts.sum()
    g2 = lambda c: 2 * np.where(c > 0, c * np.log(np.where(c > 0, c, 1) / np.maximum(n * model(c / n), 1e-12)), 0).sum(-1)
    p0 = model(counts / n)
    sim = np.random.default_rng(SEED).multinomial(n, p0 / p0.sum(), size=1000)
    return g2(counts), float((1 + (g2(sim) >= g2(counts) - 1e-9).sum()) / 1001)


# ---------------------------------------------------------------------- the report
def report(validated=False, model="qwen-72"):
    q = pd.read_csv(f"{LOCAL}/queries_200.csv", dtype={"id": str})
    raw = [json.loads(line) for line in open(f"{LOCAL}/raw_outputs_{model}.jsonl")]
    assert len(raw) == len(q) == len({r["id"] for r in raw}) and {r["id"] for r in raw} == set(q.id), "one output per sampled query"
    c, dropped, unread = conditions(raw, q)
    q = q[~q.id.isin(unread)].reset_index(drop=True)                             # a query we could not read is not a query with 0
    n, boot, at = len(q), Boot(len(q)), {i: k for k, i in enumerate(q.id)}
    c["q"] = c.query_id.map(at)
    c.drop(columns="q").to_csv(f"{LOCAL}/conditions_with_text.csv", index=False)
    dropped.to_csv(f"{LOCAL}/dropped.csv", index=False)
    # conditions.csv is in git, so Lotan can see it: until his annotations are back, the 50 requests he annotates blind stay out
    ids50 = pd.read_csv(f"{OUT}/sample_ids.csv", dtype={"id": str}).query("annotate == 1").id
    shown = c if os.path.exists(f"{LOCAL}/annotate_50_done.csv") else c[~c.query_id.isin(ids50)]
    # no value column: for "other" and use_case it is a phrase of the request, and no request text goes to git
    shown[["query_id", "cond", "feature", "operator", "outcome", "level", "trade_name", "strength", "type", "start", "end"]].rename(
        columns={"start": "evidence_start", "end": "evidence_end"}).to_csv(f"{OUT}/conditions.csv", index=False)

    per = lambda d: np.bincount(d.q.astype(int), minlength=n)                    # conditions per query
    R = dict(status="validated" if validated else "UNVALIDATED", model=model, n_queries=n, unread=len(unread),
             n_extracted=len(c) + len(dropped), n_conditions=len(c), dropped=dropped["drop"].value_counts().to_dict())
    # 1. how many conditions
    R["count"] = {}
    for name, d in [("domain", c[c.feature.isin(DOMAIN)]), ("all", c)]:
        k = per(d)
        R["count"][name] = dict(mean=boot.ratio(k), share=[boot.ratio(k == i) for i in range(k.max() + 1)])
    has = np.zeros((n, len(DOMAIN)), int)
    for j, f in enumerate(DOMAIN):
        has[:, j] = per(c[c.feature == f]) > 0
    k = has.sum(1)
    e = c[c.feature.isin(DOMAIN) & (c.type == "explicit")]
    for name, d in [("explicit", e), ("on_a_level", e[(e.operator != "not") & (e.level != "off-grid")])]:
        R["count"][name] = dict(mean=boot.ratio(per(d)), at_least_one=boot.ratio(per(d) > 0))
    R["count"]["domain_features"] = dict(mean=boot.ratio(k), share=[boot.ratio(k == i) for i in range(len(DOMAIN) + 1)])
    # 2. which features; a query with an explicit and a vague condition on one feature is explicit
    R["mention"] = {}
    for f in FEATURES:
        ex, any_ = per(c[(c.feature == f) & (c.type == "explicit")]) > 0, per(c[c.feature == f]) > 0
        R["mention"][f] = dict(any=boot.ratio(any_), explicit=boot.ratio(ex), vague_only=boot.ratio(any_ & ~ex))
    # 3. which levels: shares of the conditions on the feature; the outcomes add up to 1
    R["levels"] = {}
    for f in DOMAIN:
        d = c[c.feature == f]
        names = list(LEVELS[f]) + sorted(set(d.outcome) - set(LEVELS[f]) - {"vague", "off-grid", "negated"}) + ["off-grid", "negated", "vague"]
        top = np.stack([per(d[d.outcome == o]) for o in names], 1)
        est, lo, hi = boot.ratio(top, per(d))
        ex = d[(d.type == "explicit") & (d.operator != "not")]
        says = lambda x: (x.value.map(lambda v: " or ".join(brands(v)) or v) if f == "brand" else x.value.str.lower()).value_counts().to_dict()
        R["levels"][f] = dict(n=len(d), outcomes=[dict(outcome=o, share=[e, l, h]) for o, e, l, h in zip(names, est, lo, hi)],
                              fits={o: g.level.iloc[0].split(" | ") for o, g in ex[ex.outcome != "off-grid"].groupby("outcome")},
                              off_grid_values=says(ex[ex.outcome == "off-grid"]),
                              negated_values=says(d[(d.operator == "not") & (d.type == "explicit")]),
                              operator=d[d.type == "explicit"].operator.value_counts(normalize=True).to_dict(),
                              must=boot.ratio(per(d[d.strength == "must"]), per(d)))
    t = per(c[(c.trade_name == 1) & (c.outcome != "negated")])
    R["trade_name"] = dict(rule={f"{k:g}": f"{v:g}-inch" for k, v in TRADE_INCH.items()}, conditions=int(t.sum()),
                           share_of_screen=boot.ratio(t, per(c[c.feature == "screen_size"])))
    # 4. together or independent, over the 32 subsets of the domain features
    sub = (has[:, None, :] == MASKS[None]).all(2).astype(float)                  # which subset each query is
    p = boot.W @ sub / n
    both = np.array([[MASKS[:, i] * MASKS[:, j]] for i, j in PAIRS])[:, 0].T
    ind, (cm, w) = independent(p), count_model(p)
    R["together"] = []
    for x, (i, j) in enumerate(PAIRS):
        o, a, b = p @ both[:, x], ind @ both[:, x], cm @ both[:, x]
        R["together"].append(dict(pair=[DOMAIN[i], DOMAIN[j]], observed=[o[0], *ci(o[1:])], independent=a[0], count_then_features=b[0],
                                  minus_independent=[(o - a)[0], *ci((o - a)[1:])], minus_count_model=[(o - b)[0], *ci((o - b)[1:])],
                                  # the smallest true difference that a test at 5% finds in 80% of such samples: (1.96 + 0.84) SE
                                  could_miss=2.8 * float(np.std((o - b)[1:]))))
    counts = sub.sum(0)
    R["misfit"] = {"independent": misfit(counts, independent), "count_then_features": misfit(counts, lambda x: count_model(x)[0])}
    R["sampler_weights"] = dict(zip(DOMAIN, w[0]))

    cov = coverage(c, list(q.id), boot)
    R["coverage"] = dict(share=cov["share"], segments=cov["segments"])

    plain = lambda x: ({k: plain(v) for k, v in x.items()} if isinstance(x, dict) else [plain(v) for v in x]
                       if isinstance(x, (list, tuple, np.ndarray)) else round(float(x), 4) if isinstance(x, (float, np.floating)) else
                       int(x) if isinstance(x, np.integer) else x)
    R = plain(R)
    json.dump(R, open(f"{OUT}/distributions.json", "w"), indent=1, ensure_ascii=False)
    figures(R)
    tables(R)
    return R


# ---------------------------------------------------------------------- coverage of the marked words
def covered(segment, evidences):
    """At least half of the words of the segment are in the evidence of one condition. The segments are lightly reworded
    in the dataset (spelling corrected, joined words split), so the words are compared, not the string."""
    words = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    w = words(segment)
    return any(sum(x in e or x in "".join(e) and len(x) > 3 or bool(difflib.get_close_matches(x, e, 1, 0.8)) for x in w) * 2 >= len(w)
               for e in map(words, evidences)) if w else False


def coverage(c, ids, boot):
    seg = json.load(open(f"{LOCAL}/segments_200.json"))
    hit = [[covered(s, list(c.evidence[c.query_id == i])) for s in seg[i]] for i in ids]
    missed = pd.DataFrame([dict(query_id=i, segment=s) for i, h in zip(ids, hit) for s, ok in zip(seg[i], h) if not ok])
    missed = missed.sample(min(20, len(missed)), random_state=SEED) if len(missed) else missed
    missed.to_csv(f"{LOCAL}/missed_20.csv", index=False)
    return dict(share=boot.ratio([sum(h) for h in hit], [len(h) for h in hit]), segments=sum(map(len, hit)), missed_20=missed.values.tolist())


# ---------------------------------------------------------------------- figures and tables
def figures(R):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sys.path.append(ROOT)
    from reports.helpers.figures import AXIS, BLUE, INK2, MUTED, ORANGE, SURF             # the look of the other reports
    AQUA, note = "#00b894", "" if R["status"] == "validated" else "   [UNVALIDATED]"
    nm = lambda f: NAMES.get(f, f)
    os.makedirs(f"{OUT}/figs", exist_ok=True)

    def save(fig, name):
        fig.savefig(f"{OUT}/figs/{name}.png", dpi=150, bbox_inches="tight")
        plt.close(fig)

    def bars(ax, y, share, color=BLUE, horizontal=True):
        e = np.array(share)
        err = np.abs(np.stack([e[:, 0] - e[:, 1], e[:, 2] - e[:, 0]]))
        kw = dict(color=color, zorder=2, ecolor=INK2, error_kw=dict(lw=1.1, capsize=2))
        ax.barh(y, e[:, 0], height=0.62, xerr=err, **kw) if horizontal else ax.bar(y, e[:, 0], width=0.62, yerr=err, **kw)

    fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.2), sharey=True, layout="constrained")
    for ax, key, t in zip(axs, ("domain", "all"), ("domain features only", "all features")):
        s = R["count"][key]["share"]
        bars(ax, range(len(s)), s, horizontal=False)
        m = R["count"][key]["mean"]
        ax.set_title(f"{t}: mean {m[0]:.2f} [{m[1]:.2f}, {m[2]:.2f}]")
        ax.set_xlabel("conditions in the query")
        ax.set_xticks(range(len(s)))
        ax.grid(axis="x", visible=False)
    axs[0].set_ylabel("share of queries")
    fig.suptitle(f"How many conditions a user states ({R['n_queries']} queries){note}", x=0.01, ha="left", fontweight="bold")
    save(fig, "1_count")

    fig, ax = plt.subplots(figsize=(9.5, 4.4), layout="constrained")
    y = np.array([i + (0.6 if i >= len(DOMAIN) else 0) for i in range(len(FEATURES))])
    M = [R["mention"][f] for f in FEATURES]
    ex, vg = np.array([m["explicit"][0] for m in M]), np.array([m["vague_only"][0] for m in M])
    ax.barh(y, ex, height=0.62, color=BLUE, label="explicit", zorder=2)
    ax.barh(y, vg, left=ex, height=0.62, color=ORANGE, label="vague only", edgecolor=SURF, lw=1.5, zorder=2)
    tot = np.array([m["any"] for m in M])
    ax.errorbar(tot[:, 0], y, xerr=np.abs(np.stack([tot[:, 0] - tot[:, 1], tot[:, 2] - tot[:, 0]])), fmt="none", ecolor=INK2, elinewidth=1.1, capsize=2, zorder=3)
    for f, v in SURVEY.items():
        ax.scatter(v, y[FEATURES.index(f)], marker="D", s=52, color=AQUA, edgecolor=SURF, lw=1.2, zorder=4,
                   label="chose a value when\nasked (survey, n=277)" if f == "ram" else None)
    ax.set_yticks(y, [nm(f) for f in FEATURES])
    ax.invert_yaxis()
    ax.grid(axis="y", visible=False)
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of queries that mention the feature (line: 95% CI of the total)")
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    ax.set_title(f"Which features a user mentions{note}")
    save(fig, "2_features")

    shown = {f: [o for o in R["levels"][f]["outcomes"] if o["share"][0] > 0 or o["outcome"] in LEVELS[f]] for f in DOMAIN}
    fig, axs = plt.subplots(1, len(DOMAIN), figsize=(16, 0.27 * max(map(len, shown.values())) + 1.3), sharex=True, layout="constrained")
    for ax, f in zip(axs, DOMAIN):
        o = shown[f]
        y = np.arange(len(o))
        col = [BLUE if x["outcome"] in LEVELS[f] else MUTED if x["outcome"] in ("off-grid", "negated", "vague") else "#9ec5f4" for x in o]
        if R["levels"][f]["n"]:
            bars(ax, y, [x["share"] for x in o], col)
        ax.set_yticks(y, [x["outcome"] for x in o])
        ax.set_ylim(max(map(len, shown.values())) - 0.4, -0.6)
        ax.set_title(f"{nm(f)} ({R['levels'][f]['n']} conditions)")
        ax.grid(axis="y", visible=False)
    axs[0].legend(handles=[matplotlib.patches.Patch(color=x, label=l) for x, l in
                           [(BLUE, "a level of real_laptops"), ("#9ec5f4", "fits several levels"), (MUTED, "no level")]], loc="lower right", fontsize=8)
    fig.supxlabel("share of the conditions on the feature, 95% CI", fontsize=9, color=INK2)
    fig.suptitle(f"Which levels{note}", x=0.01, ha="left", fontweight="bold")
    save(fig, "3_levels")

    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    T = R["together"]
    for i, t in enumerate(T):
        o = t["observed"]
        ax.plot(o[1:], [i, i], color=BLUE, lw=2, zorder=2)
        ax.scatter(o[0], i, s=60, color=BLUE, edgecolor=SURF, lw=1.2, zorder=3, label="observed, 95% CI" * (i == 0) or None)
        ax.scatter(t["independent"], i + 0.2, s=46, marker="D", color=ORANGE, edgecolor=SURF, lw=1, zorder=4, label="if independent" * (i == 0) or None)
        ax.scatter(t["count_then_features"], i - 0.2, s=52, marker="^", color=AQUA, edgecolor=SURF, lw=1, zorder=4, label="draw a count, then features" * (i == 0) or None)
    ax.set_yticks(range(len(T)), [f"{nm(t['pair'][0])} + {nm(t['pair'][1])}" for t in T])
    ax.invert_yaxis()
    ax.grid(axis="y", visible=False)
    ax.set_xlim(0)
    ax.set_xlabel("share of queries that mention both")
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    ax.set_title(f"Do features come together?{note}")
    save(fig, "4_together")


def tables(R):
    """tables.md: every number behind the figures, for the README."""
    f3 = lambda x: f"{x[0]:.2f} [{x[1]:.2f}, {x[2]:.2f}]"
    nm = lambda f: NAMES.get(f, f)
    L = [f"**{R['status']}.** {R['n_queries']} queries, {R['model']}. In brackets: bootstrap 95% CI over queries.", "",
         f"Extracted: {R['n_extracted']} conditions. Dropped: " + (", ".join(f"{v} ({k})" for k, v in R["dropped"].items()) or "none")
         + f". Kept: {R['n_conditions']}. Queries whose JSON could not be read: {R['unread']}.", "",
         f"Coverage: {f3(R['coverage']['share'])} of the {R['coverage']['segments']} key_facts segments are covered by a condition "
         "(20 missed ones: `local/missed_20.csv`).", "",
         "## 1. Conditions per query", "", "| number | domain conditions | all conditions | different domain features |", "|---|---|---|---|"]
    C = R["count"]
    cols = [C["domain"]["share"], C["all"]["share"], C["domain_features"]["share"]]
    L += [f"| {i} | " + " | ".join(f3(s[i]) if i < len(s) else "-" for s in cols) + " |" for i in range(max(map(len, cols)))]
    L += ["| mean | " + " | ".join(f3(C[k]["mean"]) for k in ("domain", "all", "domain_features")) + " |", "",
          f"Explicit domain conditions: {f3(C['explicit']['mean'])} per query; at least one in {f3(C['explicit']['at_least_one'])} of the queries. Explicit, "
          f"not negated and on a level of real_laptops: {f3(C['on_a_level']['mean'])}; at least one in {f3(C['on_a_level']['at_least_one'])}.", "",
          "## 2. Features", "", "| feature | mentioned | explicit | vague only | survey, chose a value |", "|---|---|---|---|---|"]
    L += [f"| {nm(f)} | {f3(m['any'])} | {f3(m['explicit'])} | {f3(m['vague_only'])} | {SURVEY.get(f, '-')} |" for f, m in R["mention"].items()]
    L += ["", "## 3. Levels", ""]
    for f in DOMAIN:
        d = R["levels"][f]
        L += [f"**{nm(f)}** ({d['n']} conditions)", "", "| outcome | share |", "|---|---|"]
        L += [f"| {o['outcome']} | {f3(o['share'])} |" for o in d["outcomes"] if o["share"][0] > 0]
        L += ["", "Off-grid values: " + (", ".join(f"{k} ({v})" for k, v in d["off_grid_values"].items()) or "none") + ". Negated: "
              + (", ".join(f"{k} ({v})" for k, v in d["negated_values"].items()) or "none") + ". Operators of the explicit ones: "
              + (", ".join(f"{k} {v:.0%}" for k, v in d["operator"].items()) or "none") + ".", ""]
    t = R["trade_name"]
    L += [f"Screen size, decision of 2026-12-29: 13, 15 and 17 inch count as 13.3, 15.6 and 17.3. This places {t['conditions']} conditions, "
          f"{f3(t['share_of_screen'])} of the screen conditions, that the strict rule would match otherwise or call off-grid.", ""]
    L += ["## 4. Together or independent", "", "| pair | observed | independent | count, then features | observed - independent | observed - count model | could miss |", "|---|---|---|---|---|---|---|"]
    L += [f"| {nm(t['pair'][0])} + {nm(t['pair'][1])} | {f3(t['observed'])} | {t['independent']:.2f} | {t['count_then_features']:.2f} | "
          f"{f3(t['minus_independent'])} | {f3(t['minus_count_model'])} | {t['could_miss']:.2f} |" for t in R["together"]]
    L += ["", "Could miss: a true difference from the count model below this size is found in less than 80% of samples of this size (5% test, one pair)."]
    L += ["", "Fit of the 32 feature subsets (G2, p by simulation; a small p = the model misses something): "
          + "; ".join(f"{k.replace('_', ' ')} G2 {v[0]:.1f}, p = {v[1]:.3f}" for k, v in R["misfit"].items()) + ".", ""]
    open(f"{OUT}/tables.md", "w").write("\n".join(L))


# ---------------------------------------------------------------------- the annotations against the model
def score(path=None):
    """Conditions are paired inside a query and a feature, the most alike first (level, operator, type). Paired = found.
    Another label file (annotate_50_claude.csv) gets its own outputs: validation_claude.csv."""
    who = os.path.basename(path)[len("annotate_50"):-len(".csv")] if path else ""
    a = pd.read_csv(path or f"{LOCAL}/annotate_50_done.csv", dtype=str, encoding="utf-8-sig", keep_default_na=False).apply(lambda s: s.str.strip())
    a["query_id"] = a.query_id.replace("", np.nan).ffill()                       # an inserted row belongs to the query above
    for col, empty in [("operator", "="), ("strength", "must"), ("type", "explicit")]:       # what an empty cell means
        a[col] = a[col].str.lower().replace("", empty)
    ids = list(dict.fromkeys(a.query_id))
    a = a[a.feature != ""].copy()
    a["feature"] = a.feature.str.lower().str.replace(" ", "_")
    full = lambda f, v: [v] if v.lower() in ("", "off-grid") or v in LEVELS.get(f, []) else match(f, "=", v) or [v]     # "SSD" -> every SSD
    a["level"] = [" | ".join(x for v in r.level.split("|") for x in full(r.feature, v.strip())) for r in a.itertuples()]
    # the level of a screen size comes from the stated value, so the TRADE_INCH decision holds for both sides alike
    a["level"] = [" | ".join(match("screen_size", r.operator, r.value)) or "off-grid" if r.feature == "screen_size" and r.type == "explicit"
                  and nums(r.value) else r.level for r in a.itertuples()]
    bad = a[~a.feature.isin(FEATURES) | ~a.operator.isin(OPERATORS) | ~a.type.isin(["explicit", "vague"])]
    assert bad.empty, f"values outside the guide:\n{bad}"
    norm = lambda f, s: "|".join(sorted(x.strip().lower() for x in re.split(r"\|", s) if x.strip()))
    m = pd.read_csv(f"{LOCAL}/conditions_with_text.csv", dtype=str, keep_default_na=False)
    m = m[m.query_id.isin(ids)]
    pairs, X = [], {f: np.zeros((len(ids), 3)) for f in FEATURES}                # paired, model, human
    apart = []                                                                   # the disagreements, for reading
    side = lambda x: dict(value=x.value, operator=x.operator, type=x.type, level=x.level, evidence=x.evidence)
    row = lambda what, i, f, x, y: dict(what=what, query_id=i, feature=f, **{f"label_{c}": v for c, v in (side(x) if x is not None else {}).items()},
                                        **{f"model_{c}": v for c, v in (side(y) if y is not None else {}).items()})
    for qi, i in enumerate(ids):
        for f in FEATURES:
            h, k = a[(a.query_id == i) & (a.feature == f)], m[(m.query_id == i) & (m.feature == f)]
            X[f][qi] = min(len(h), len(k)), len(k), len(h)
            same = sorted(((norm(f, x.level) == norm(f, y.level)) * 4 + (x.operator == y.operator) * 2 + (x.type == y.type), ix, iy)
                          for ix, x in h.iterrows() for iy, y in k.iterrows())[::-1]
            used = set()
            for _, ix, iy in same:
                if ("h", ix) in used or ("m", iy) in used:
                    continue
                used |= {("h", ix), ("m", iy)}
                x, y = h.loc[ix], k.loc[iy]
                pairs.append(dict(q=qi, feature=f, operator=x.operator == y.operator, type=x.type == y.type,
                                  level=norm(f, x.level) == norm(f, y.level) if f in DOMAIN and "explicit" in (x.type, y.type) else None))
                what = [c for c in ("level", "operator", "type") if pairs[-1][c] == False]
                apart += [row("+".join(what), i, f, x, y)] if what else []
            apart += [row("model missed", i, f, x, None) for ix, x in h.iterrows() if ("h", ix) not in used]
            apart += [row("model added", i, f, None, y) for iy, y in k.iterrows() if ("m", iy) not in used]
    P, boot = pd.DataFrame(pairs), Boot(len(ids))
    f3 = lambda x: "-" if np.isnan(x[0]) else f"{x[0]:.2f} [{x[1]:.2f}, {x[2]:.2f}]"
    rows = []
    for f in FEATURES + ["domain", "all"]:
        fs = DOMAIN if f == "domain" else FEATURES if f == "all" else [f]
        x, p = sum(X[g] for g in fs), P[P.feature.isin(fs)]
        acc = lambda col: boot.ratio(np.bincount(p.q[p[col] == True], minlength=len(ids)), np.bincount(p.q[p[col].notna()], minlength=len(ids)))
        rows.append(dict(feature=NAMES.get(f, f), human=int(x[:, 2].sum()), model=int(x[:, 1].sum()), precision=f3(boot.ratio(x[:, 0], x[:, 1])),
                         recall=f3(boot.ratio(x[:, 0], x[:, 2])), level=f3(acc("level")) if set(fs) & set(DOMAIN) else "-",
                         operator=f3(acc("operator")), type=f3(acc("type"))))
    t = pd.DataFrame(rows)
    t.to_csv(f"{OUT}/validation{who}.csv", index=False)
    pd.DataFrame(apart).to_csv(f"{LOCAL}/disagreements{who}.csv", index=False)
    print(t.to_string(index=False))


# ---------------------------------------------------------------------- the features against dataset version 2
def compare_v2():
    """Per request and feature: did the model find a condition, does v2 have a key fact of the category. No levels.
    -> check_v2.csv (counts, agreement, kappa, recall and precision against v2); the texts of the disagreements in local/.
    -> check_v2_together.csv: do features come together, in the human categories of all 1,695 requests."""
    src = f"{LOCAL}/v2/VACOS_NLQ_data.json"
    if not os.path.exists(src):
        os.makedirs(f"{LOCAL}/v2", exist_ok=True)
        urllib.request.urlretrieve(URL2, src)
    raw = open(src, "rb").read()
    assert hashlib.md5(raw).hexdigest() == MD5_2, f"{src} is not the pinned file"
    v2 = {str(x["ID"]): x["key facts"]["annotations"] for x in json.loads(raw) if x["domain"] == "laptop"}
    q = pd.read_csv(f"{LOCAL}/queries_200.csv", dtype={"id": str})
    q = q[q.id.isin(v2)].reset_index(drop=True)
    c = pd.read_csv(f"{LOCAL}/conditions_with_text.csv", dtype=str, keep_default_na=False)
    boot, rows, diff = Boot(len(q)), [], []
    for f, cats in V2.items():
        ours = q.id.isin(c.query_id[c.feature == f]).to_numpy()
        theirs = np.array([any(a["attribute category"] in cats for a in v2[i]) for i in q.id])
        both = (boot.W @ np.stack([ours & theirs, ours & ~theirs, ~ours & theirs, ~ours & ~theirs], 1).astype(float)) / len(q)
        agree, pe = both[:, 0] + both[:, 3], (both[:, 0] + both[:, 1]) * (both[:, 0] + both[:, 2]) + (both[:, 3] + both[:, 1]) * (both[:, 3] + both[:, 2])
        with np.errstate(invalid="ignore"):
            kappa = (agree - pe) / (1 - pe)
        f3 = lambda e: f"{e[0]:.2f} [{e[1]:.2f}, {e[2]:.2f}]"
        rows.append(dict(feature=NAMES.get(f, f), v2=" + ".join(cats), both=int((ours & theirs).sum()), only_model=int((ours & ~theirs).sum()),
                         only_v2=int((~ours & theirs).sum()), neither=int((~ours & ~theirs).sum()), agreement=f3((agree[0], *ci(agree[1:]))),
                         kappa=f3((kappa[0], *ci(kappa[1:]))), recall=f3(boot.ratio(ours & theirs, theirs)), precision=f3(boot.ratio(ours & theirs, ours))))
        for k in np.flatnonzero(ours != theirs):
            i = q.id[k]
            diff.append(dict(query_id=i, feature=f, found_by="model" if ours[k] else "v2", query=q["query"][k],
                             model=" ; ".join(c.evidence[(c.query_id == i) & (c.feature == f)]),
                             v2=" ".join(a["word"] for a in v2[i] if a["attribute category"] in cats)))
    pd.DataFrame(rows).to_csv(f"{OUT}/check_v2.csv", index=False)
    pd.DataFrame(diff).to_csv(f"{LOCAL}/check_v2_disagreements.csv", index=False)
    print(f"{len(q)} requests\n" + pd.DataFrame(rows).drop(columns="v2").to_string(index=False))

    # The fit test of figure 4 on the human categories alone, all 1,695 requests, no model. Screen size has no category, so it
    # is never mentioned here. A brand counts only when a key fact names one ("new model" and "make" are meta_model / meta_brand too).
    named = lambda an, f: (bool(brands(" ".join(a["word"] for a in an if a["attribute category"] in V2[f]))) if f == "brand" else
                           f in V2 and any(a["attribute category"] in V2[f] for a in an))
    has = np.array([[named(an, f) for f in DOMAIN] for an in v2.values()], int)
    boot, sub = Boot(len(has)), (has[:, None, :] == MASKS[None]).all(2).astype(float)
    p, cm = boot.W @ sub / len(has), count_model(boot.W @ sub / len(has))[0]
    g2, pv = misfit(sub.sum(0), lambda x: count_model(x)[0])
    T = []
    for i, j in PAIRS:
        if "screen_size" not in (DOMAIN[i], DOMAIN[j]):
            b = MASKS[:, i] * MASKS[:, j]
            o, m = p @ b, cm @ b
            T.append(dict(pair=f"{NAMES.get(DOMAIN[i], DOMAIN[i])} + {NAMES.get(DOMAIN[j], DOMAIN[j])}", observed=round(o[0], 3), count_then_features=round(m[0], 3),
                          difference="{:+.3f} [{:+.3f}, {:+.3f}]".format((o - m)[0], *ci((o - m)[1:]))))
    pd.DataFrame(T).to_csv(f"{OUT}/check_v2_together.csv", index=False)
    print(f"\n{len(has)} requests, human categories only: count, then features G2 {g2:.1f}, p = {pv:.3f}\n" + pd.DataFrame(T).to_string(index=False))


if __name__ == "__main__":
    dict(sample=sample, report=report, score=score, compare_v2=compare_v2)[sys.argv[1]](*sys.argv[2:])
