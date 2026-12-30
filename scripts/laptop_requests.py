"""The distribution of laptop requests, learned from the human labels of VACOS-NLQ version 2 (1,695 requests). No LLM.

    python scripts/laptop_requests.py read      the marked words -> one contract per request (local/contracts_1695.csv, with no text)
    python scripts/laptop_requests.py check     the reader against the 200 of the pilot: Claude's labels of the 50, and qwen-72

A human marked the words of every condition and gave them a category ("16gb ram" = hardware_core_ram); this script only reads the
value in those words: the level (16GB), or the direction (a lot of RAM = high). A feature = a value, for the ten features that a
table of real laptops can answer. A one-off analysis, not connected to the pipeline. Text of the dataset stays in local/.
"""
import collections
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from laptop_contracts_pilot import LOCAL, OUT, Boot, brands, digits, nums

FEATURES = ["brand", "screen", "ram", "storage", "cpu", "weight", "os", "price", "gpu", "touch"]
CATEGORY = {"meta_brand": "brand", "meta_model": "brand", "hardware_peri_display": "screen", "outer_size": "screen", "hardware_core_ram": "ram",
            "hardware_core_storage": "storage", "hardware_core_processor": "cpu", "outer_weight": "weight", "software_os": "os",
            "purchase_price": "price", "hardware_core_graphics": "gpu"}
# the feature is named, but only to say that it does not matter: nothing is asked
NOTHING = (r"\b(not|n.?t|no|dont|doesnt)\b[^.]{0,12}\b(bother\w*|mind|care|sure|matter\w*|worried|fuss\w*|need|have to|important|require\w*|necessar\w*)\b|"
           r"\bregardless|\bno preference|\bunsure|\bany\b")
NOT = r"\b(not|no|non|never|without|avoid|dont|doesnt|isnt|wouldnt|cant|nothing|rather than|other than|except|hate|dislike|instead of|less)\b|n['’]t\b"
HIGH = (r"\b(most|ton|lots\w*|\w*reater|save|large\w*|larg|big+\w*|huge|lots?|alot|plenty|loads?|high\w*|more|much|maximum|max|massive|extensive|copious|ample|extra|great\w*|good|"
        r"fast\w*|quick\w*|powerful\w*|strong\w*|best|top|latest|better|excellent|new\w*|increased|tons?|vast|very|wide|full|upgraded|many|super|expandable|speed\w*)\b")
ENOUGH = r"\b(suitable|decent\w*|enough|reasonabl[ey]|sufficient\w*|adequate|fair\w*|medium\w*|average|moderate\w*|standard|normal|regular|some|ok|okay|mid\w*|not too)\b"
LOW = r"\b(small\w*|compact|little|tiny|mini\w*|less|low\w*|portable)\b"


def before(text, start, n=45):
    """The words just before a marked word, inside its own clause."""
    return re.split(r"[.;:!?,\n()]|\bbut\b|\bwith\b|\band\b", text[max(0, start - n):start].lower())[-1]


def bound(pre, words):
    s = f"{pre} {words}"
    if re.search(r"\b(at ?least|min\w*|no (less|smaller) than|not (less|smaller) than|or (more|above|higher|bigger|larger|over)|more than|over|above|bigger than|larger than|upwards)\b", s) and \
            not re.search(r"\b(no|not|nothing|n.t)\b.{0,12}\b(bigger|larger|more|over|above)\b", s):
        return ">="
    if re.search(r"\b(at ?most|max\w*|up to|under|below|less than|smaller than|or (less|smaller|under)|(no|not|nothing|n.t).{0,12}(bigger|larger|more|over|above))\b", s):
        return "<="
    return ""


def direction(words, neg):
    """high / enough / low, or None: no size word at all ("ram")"""
    d = "enough" if re.search(ENOUGH, words) else "low" if re.search(LOW, words) else "high" if re.search(HIGH, words) else None
    return {"high": None, "low": None}.get(d, d) if neg else d


def read(category, words, pre, after):
    """One marked key fact -> [(feature, value)]. words: as marked; pre: the clause before it; after: a few words after it."""
    f, w = CATEGORY.get(category), digits(words.lower())
    neg, free = bool(re.search(NOT, pre)), bool(re.search(NOTHING, pre + " " + w))
    if f is None or (free and f != "price"):
        return []
    if f == "brand":
        out = [("brand", ("not " if neg else "") + b) for b in brands(w)]
        return out + ([("os", "not Chrome" if neg else "Chrome")] if re.search(r"chrome ?book", w) and "Google" not in brands(w) else [])
    if f == "os":
        name = next((n for n, rx in [("Windows", r"windows|\bwin\b|microsoft|\bpc\b"), ("Mac", r"\bmac|\bios\b|\bosx?\b.*apple|apple|catalina"), ("Chrome", r"chrom"),
                                     ("Linux", r"linux|ubuntu")] if re.search(rx, w)), None)
        return [("os", ("not " if neg else "") + name)] if name and not re.search(r"multiple|concurrent|office", w) else []
    if f == "weight":
        if re.search(r"\d", w):
            return [("weight", "light")]                                         # the few numbers (2kg, 5 pounds) are all upper limits
        heavy = re.search(r"heav|weigh|bulk", w) and not re.search(r"light|low|little", w)
        return [("weight", "light")] if (bool(heavy) == neg or re.search(r"\blight|lite|ultra", w) and not neg) else []
    if f == "price":
        if re.search(r"\d", w):
            return [("price", "budget")]
        if re.search(r"mid|average|medium|moderate|reasonabl|resonabl|decent|fair", w):
            return [("price", "enough")]
        dear = re.search(r"expensive|fortune|a lot|much|high|premium|extra|pricey|pricy", w) and not re.search(r"inexpensive|not |n.t ", w)
        return [("price", "low")] if (dear and neg) or re.search(r"cheap|afford|inexpensive|budget|low|good (price|value|deal)|bargain|value", w) and not neg else []
    if f == "gpu":
        if neg:
            return []
        return [("gpu", "dedicated" if re.search(r"dedicated|discre|nvid|gtx|rtx|\d{3,4}|radeon|geforce|own graphics", w) else
                 "enough" if re.search(ENOUGH, w) else "high")] if not re.search(r"onboard|integrated|on board|low|lpw", w) else []
    if f == "screen":
        out = []
        if re.search(r"touch", w) and not re.search(r"touch ?pad", w):
            out.append(("touch", "no" if neg else "yes"))
        m = re.sub(r"\b(1[0-9]) ([1-9])\b(?! ?to)", r"\1.\2", re.sub(r"\d+ ?[x×] ?\d+|\d{3,}p?|\dk\b", "", w))      # "15 6 inches" -> 15.6; no 1920x1080, 4k
        n = sorted({int(x) for x in nums(m) if 9 < x < 22})
        if n:
            b = bound(pre, w + " " + after)
            return out + [("screen", b + str(x)) for x in (range(n[0], n[-1] + 1) if len(n) == 2 and re.search(r"-| to |between", w) else n)]
        size = re.search(r"\b(size\w*|sized|large\w*|big\w*|small\w*|medium|wide|compact|full|huge)\b", w)
        if not size or out:
            return out
        d = "enough" if re.search(ENOUGH + r"|good.{0,6}siz", w) else "low" if re.search(r"small|compact", w) else "high" if re.search(r"larg|big|wide|huge|full", w) else None
        if neg and d in ("high", "low"):
            d = "enough" if re.search(r"\btoo\b|overly|excessively|massive", pre + w) else {"high": "low", "low": "high"}[d]
        return out + ([("screen", d)] if d else [])
    if f == "ram":
        n = [x for x in nums(re.sub(r"ddr ?\d\w?|\d+ ?mhz|\b\d+ ?tb|vram", "", w)) if x in (2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 64, 128)]
        if n:
            return [("ram", bound(pre, w + " " + after) + f"{x:g}GB") for x in n]
        d = direction(w, neg)
        return [("ram", d)] if d else []
    if f == "storage":
        if re.search(r"\b(dvd|cd|disc|optical|usb|cloud)\b", w):
            return []
        kind = "SSD" if re.search(r"ssd|sdd|\bsd drive|solid|flash|nvme|m\.2", w) else "HDD" if re.search(r"hdd|normal hard|mechanical", w) else ""
        size = [f"{float(a.replace(',', '.')):g}{'TB' if u[0] == 't' else 'GB'}" for a, u in re.findall(r"(\d+(?:[.,]\d+)?) ?(tb|t\b|ter|gb|g\b|gig)", w)]
        size = size or (["1TB"] if re.search(r"\ba? ?(tb|terr?abyte)", w) else [])
        if size and not neg:
            return [("storage", (bound(pre, w + " " + after) + s + " " + kind).strip()) for s in size]
        if kind and not neg:
            return [("storage", kind)]
        d = direction(w, neg)
        return [("storage", d)] if d else []
    if f == "cpu":
        fam = [f"Core i{x}" for x in re.findall(r"\bi ?-?([3579])\b", w)]
        if neg or re.search("word processor", w):
            return []
        fam = fam or (["AMD"] if re.search(r"\bamd\b|ryzen", w) else ["Intel"] if re.search(r"intel", w) else ["cores / GHz"] if re.search(r"\d ?ghz|core\b|cores\b", w) else [])
        d = "enough" if re.search(ENOUGH, w) else "high"
        return [("cpu", x) for x in dict.fromkeys(fam)] or ([("cpu", d)] if re.search(HIGH + "|" + ENOUGH + r"|process|power", w) else [])


DIRECTIONS = ("high", "enough", "low")


def contract(x):
    """One request -> {feature: value}. Two named values of a feature are alternatives ("Dell|HP"); a named value wins over a
    direction ("a lot of RAM, 16GB" -> 16GB); an SSD with a size beside it is one drive."""
    text, facts, found = x["text"], collections.defaultdict(list), collections.defaultdict(list)
    for a in x["key facts"]["annotations"]:
        facts[a["keyfact index"], a["attribute category"]].append(a)
    for (_, cat), g in facts.items():
        s, e = g[0]["start index"], g[-1]["start index"] + len(g[-1]["word"])
        for f, v in read(cat, " ".join(a["word"] for a in g), before(text, s), re.split(r"[.;!?,\n]", text[e:e + 18].lower())[0]) or []:
            if v not in found[f]:
                found[f].append(v)
    out = {}
    for f, vs in found.items():
        named = [v for v in vs if v not in DIRECTIONS]
        if f in ("brand", "os"):
            named = [v for v in named if not v.startswith("not ")] or named
        if f == "storage" and named:
            size, kind = [v for v in named if re.match(r"[<>=]*\d", v)], [v for v in named if v in ("SSD", "HDD")]
            named = ([f"{size[0]} {kind[0]}"] if len(size) == 1 and kind and not re.search("SSD|HDD", size[0]) else size) or named
        if f == "cpu":                                                            # "an Intel i7" is an i7
            named = [v for v in named if v.startswith("Core")] or [v for v in named if v != "cores / GHz"] or named
        if f == "price":
            named = [v for v in named if v == "budget"]
        out[f] = "|".join(sorted(set(named), key=lambda v: ((nums(v) or [0])[0], v))) if named else next(d for d in ("high", "low", "enough") if d in vs)
    return out


def load():
    return [x for x in json.load(open(f"{LOCAL}/v2/VACOS_NLQ_data.json")) if x["domain"] == "laptop"]


def read_all():
    d = pd.DataFrame([dict(query_id=str(x["ID"]), **contract(x)) for x in load()]).reindex(columns=["query_id"] + FEATURES).fillna("")
    d.to_csv(f"{LOCAL}/contracts_1695.csv", index=False)
    return d


def check():
    """The reader against the pilot's 200 (the 192 that version 2 has): Claude's labels of the 50, and qwen-72. Totals only.
    presence: precision and recall of "the request has a condition on the feature"; value: both have one and it says the same."""
    d = read_all().set_index("query_id")
    name = {"screen_size": "screen"}
    same = lambda f, a, b: (set(brands(a)) == set(brands(b)) if f == "brand" else set(nums(a)) == set(nums(b)))
    rows = []
    for who, file in [("claude_50", "annotate_50_claude.csv"), ("qwen-72", "conditions_with_text.csv")]:
        c = pd.read_csv(f"{LOCAL}/{file}", dtype=str, keep_default_na=False)
        c = c[(c.feature != "") & c.query_id.isin(d.index)]
        c["feature"] = c.feature.replace(name)
        c.loc[(c.feature == "other") & c.value.str.contains("touch", case=False), "feature"] = "touch"
        base = pd.read_csv(f"{OUT}/sample_ids.csv", dtype=str)
        ids = [i for i in (base.id[base.annotate == "1"] if who == "claude_50" else base.id) if i in d.index]
        for f in FEATURES:
            theirs = c[c.feature == f].groupby("query_id")
            a, b = {i for i in ids if d.loc[i, f] != ""}, {i for i in ids if i in theirs.groups}
            ok = n = 0
            for i in a & b if f in ("brand", "screen", "ram", "storage", "cpu") else []:
                g, v = theirs.get_group(i), d.loc[i, f]
                ex = g[(g.type != "vague")]
                n += 1
                if len(ex) == 0 or v in DIRECTIONS:
                    ok += (len(ex) == 0) == (v in DIRECTIONS)
                else:
                    inch = lambda s: " ".join(str(int(x)) for x in nums(s))
                    say = " ".join(digits(x) for x in ex.value)
                    if f == "screen":
                        ok += set(nums(inch(say))) == set(nums(v)) or bool(re.search(r"\bto\b|-", say) and set(nums(inch(say))) <= set(nums(v)))
                    else:
                        ok += same(f, say if f != "ram" else re.sub(r"ddr ?\d", "", say, flags=re.I), v)
            rows.append(dict(against=who, feature=f, requests=len(ids), reader=len(a), other=len(b), both=len(a & b),
                             precision=round(len(a & b) / max(len(a), 1), 2), recall=round(len(a & b) / max(len(b), 1), 2),
                             value_same=f"{ok}/{n}" if n else ""))
    t = pd.DataFrame(rows)
    t.to_csv(f"{OUT}/requests_check.csv", index=False)
    print(t.to_string(index=False))


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    if sys.argv[1] == "read":
        d = read_all()
        print(len(d), "requests; share with a condition on ...")
        print((d[FEATURES] != "").mean().round(3).to_string())
        print("conditions per request:", (d[FEATURES] != "").sum(1).mean().round(2))
        for f in FEATURES:
            print(f, d[f][d[f] != ""].value_counts().head(28).to_dict())
