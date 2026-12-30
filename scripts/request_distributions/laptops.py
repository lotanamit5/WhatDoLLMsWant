"""Laptop requests, read against the full Kaggle price table: what people ask for, as conditions that a real laptop can meet or not.

    python scripts/request_distributions/laptops.py read       human labels of VACOS-NLQ v2 -> local/laptops.csv, one contract per request
    python scripts/request_distributions/laptops.py check      the reader against Claude's labels of 49 requests and qwen-72 on 192 (totals only)
    python scripts/request_distributions/laptops.py model      which distribution fits, and can its draws be told from real requests
    python scripts/request_distributions/laptops.py final      the sampler against the real requests and the 1,303 laptops
    python scripts/request_distributions/laptops.py sample 10  ten contracts, with how many of the 1,303 laptops meet each

The reference is data/real_laptops/design/laptop_price.csv, 1,303 laptops: a feature is a column of it, a value is something at least one
of its laptops has. Requests: 1,695 people described the laptop they want (CC BY-NC-SA 3.0); a human marked the words of every condition and
gave them a category. This script reads the value in the marked words. No LLM. The text stays in local/.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")                                     # before numpy; more threads are slower, they wait for each other
import collections
import itertools
import json
import re
import sys

import numpy as np
import pandas as pd

sys.path[:0] = [os.path.dirname(__file__), os.path.join(os.path.dirname(__file__), "..")]
import model as M
from laptop_contracts_pilot import LOCAL as PILOT_LOCAL, OUT as PILOT_OUT, ROOT, brands, digits, nums

OUT = f"{ROOT}/reports/request_distributions"
LOCAL = f"{OUT}/local"
FEATURES = ["brand", "type", "screen", "resolution", "touch", "cpu", "ram", "storage", "gpu", "os", "weight", "price"]
COLUMN = {"brand": "Company + Product", "type": "TypeName", "screen": "Inches", "resolution": "ScreenResolution", "touch": "ScreenResolution", "cpu": "Cpu", "ram": "Ram",
          "storage": "Memory", "gpu": "Gpu", "os": "OpSys", "weight": "Weight", "price": "Price_euros"}
CATEGORY = {"meta_brand": "brand", "meta_model": "brand", "hardware_peri_display": "screen", "outer_size": "screen", "hardware_core_ram": "ram",
            "hardware_core_storage": "storage", "hardware_core_processor": "cpu", "outer_weight": "weight", "software_os": "os",
            "purchase_price": "price", "hardware_core_graphics": "gpu", "purpose": "type", "meta": "type", "purpose_portability": "weight",
            "hardware_performance": "cpu", "outer_design": "screen"}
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


LINES = {"MacBook Pro": ("Apple", r"mac ?book pro|\bmac pro"), "MacBook Air": ("Apple", r"mac ?book air|\bair ?book|\bmac air"), "XPS": ("Dell", r"\bxps\b"),
         "Inspiron": ("Dell", "inspiron"), "Latitude": ("Dell", "latitude"), "Alienware": ("Dell", "alienware"), "Pavilion": ("HP", r"pavil+ion"), "Envy": ("HP", r"\benvy\b"),
         "Omen": ("HP", r"\bomen\b"), "Spectre": ("HP", "spectre"), "EliteBook": ("HP", "elite ?book"), "ThinkPad": ("Lenovo", "think ?pad"), "IdeaPad": ("Lenovo", "idea ?pad"),
         "Yoga": ("Lenovo", "yoga"), "ZenBook": ("Asus", "zen ?book"), "VivoBook": ("Asus", "vivo ?book"), "Rog": ("Asus", r"\brog\b"), "Aspire": ("Acer", "aspire"),
         "Predator": ("Acer", "predator"), "Surface": ("Microsoft", "surface"), "Blade": ("Razer", "blade")}


def read(category, words, pre, after):
    """One marked key fact -> [(feature, value)]. words: as marked; pre: the clause before it; after: a few words after it.
    The negations a human marked in the dataset are not used: they miss about 100 clear ones ("not a Mac")."""
    f, w = CATEGORY.get(category), digits(words.lower())
    neg = bool(re.search(NOT, pre))
    free = bool(re.search(NOTHING, pre + " " + w))
    if f is None or (free and f != "price"):
        return []
    if f == "brand":
        line = [n for n, (_, rx) in LINES.items() if re.search(rx, w)]
        name = [f"{LINES[n][0]} {n}" for n in line] or brands(w)
        out = [("brand", ("not " if neg else "") + b) for b in name]
        out += [("os", "not Chrome OS" if neg else "Chrome OS")] if re.search(r"chrome ?book", w) and "Google" not in brands(w) else []
        return out + ([("type", "Netbook")] if re.search("net ?book", w) and not neg else [])
    if f == "type":
        if category == "purpose":
            return [("type", "Gaming")] if re.search(r"\bgam(ing|er)", w) and not neg and not re.search(r"light|casual|basic|occasional|little|some|bit of", pre[-22:] + " " + w) else []
        two = re.search(r"tablet|2 ?-?in ?-?1|two in one|convert|hybrid|flip|360|detach|rotate|dual[- ](use|func)", w)
        return [("type", "2 in 1")] if two and not neg else [("type", "Netbook")] if re.search("net ?book", w) and not neg else []
    if f == "os":
        name = next((n for n, rx in [("Windows", r"windows|\bwin\b|microsoft|\bpc\b"), ("macOS", r"\bmac|\bios\b|apple|catalina"), ("Chrome OS", r"chrom"),
                                     ("Linux", r"linux|ubuntu")] if re.search(rx, w)), None)
        return [("os", ("not " if neg else "") + name)] if name and not re.search(r"multiple|concurrent|office", w) else []
    if f == "weight":
        if category == "purpose_portability":                                    # portable, easy to carry
            return [] if neg and not re.search("unwieldy|bulk|heav", pre + w) else [("weight", "light")]
        if re.search(r"\d", w):
            return [("weight", "light")]                                         # the few numbers (2kg, 5 pounds) are all upper limits
        heavy = re.search(r"heav|weigh|bulk", w) and not re.search(r"light|low|little", w)
        return [("weight", "light")] if (bool(heavy) == neg or re.search(r"\blight|lite|ultra", w) and not neg) else []
    if f == "price":
        t = re.sub(r"(\d),(\d{3})", r"\1\2", re.sub(r"(\d)\.\d\d\b", r"\1", w + " " + (after if re.match(r"\s*(pounds|dollars|euro|gbp|usd|quid|£|\$)", after) else "")))
        n = [x * (1000 if re.search(rf"{x:g}k", t) else 1) for x in nums(t)]
        n = [x for x in n if x >= 80]
        if n:
            rate = 0.89 if re.search(r"\$|dollar|usd", pre[-3:] + t) else 1.0 if re.search(r"€|euro", pre[-3:] + t) else 1.14         # euros of 2018; no sign: pounds
            b = ">=" if bound(pre, w) == ">=" and len(n) == 1 else "<="
            return [("price", f"{b}{round(max(n) * rate / 50) * 50:g} EUR")]
        if re.search(r"mid|average|medium|moderate|reasonabl|resonabl|decent|fair", w):
            return [("price", "enough")]
        dear = re.search(r"expensive|fortune|a lot|much|high|premium|extra|pricey|pricy", w) and not re.search(r"inexpensive|not |n.t ", w)
        return [("price", "low")] if (dear and neg) or re.search(r"cheap|afford|inexpensive|budget|low|good (price|value|deal)|bargain|value", w) and not neg else []
    if f == "gpu":
        if neg or re.search(r"onboard|integrated|on board|low|lpw", w):
            return []
        return [("gpu", "Nvidia" if re.search(r"nvid|gtx|rtx|geforce|\b(1050|1060|1070|1080|1650|1660|2060|2070|2080)", w) else "AMD" if re.search(r"radeon|\bamd\b", w) else
                 "dedicated" if re.search(r"dedicated|discre|own graphics|external", w) else "enough" if re.search(ENOUGH, w) else "high")]
    if f == "screen":
        out = []
        if re.search(r"touch", w) and not re.search(r"touch ?(pad|bar|id)", w):
            out.append(("touch", "no" if neg else "yes"))
        if re.search(r"\b(ultra ?)?(thin|slim)|slender", w) and not neg:
            out.append(("type", "thin"))
        if re.search(r"detach|flip|360|convert", w) and not neg:
            out.append(("type", "2 in 1"))
        if category == "outer_design":
            return [(a, b) for a, b in out if a == "type"]
        if category == "hardware_peri_display" and not neg:
            res = "4K" if re.search(r"\b4k|2160|uhd|ultra hd", w) else "Quad HD" if re.search(r"1440|qhd|quad|\b2k", w) else "Retina" if "retina" in w else \
                "Full HD" if re.search(r"1080|full hd|fhd|1920|full high def", w) else "high" if re.search(r"\bhd\b|resolution|definition|\bdef\b|sharp|crisp|hi-?res|clear|clarity|quality|graphic", w) else None
            out += [("resolution", "enough" if res == "high" and re.search(r"decent|reasonabl|average", w) else res)] if res else []
        m = re.sub(r"\b(1[0-9]) ([1-9])\b(?! ?to)", r"\1.\2", re.sub(r"\d+ ?[x×] ?\d+|\d{3,}p?|\dk\b", "", w))      # "15 6 inches" -> 15.6; no 1920x1080, 4k
        n = sorted({int(x) for x in nums(m) if 9 < x < 22})
        if n:
            b = bound(pre, w + " " + after)
            return out + [("screen", b + str(x)) for x in (range(n[0], n[-1] + 1) if len(n) == 2 and re.search(r"-| to |between", w) else n)]
        size = re.search(r"\b(size\w*|sized|large\w*|big\w*|small\w*|medium|wide|compact|full size\w*|huge)\b", w)
        if not size or any(a == "touch" for a, _ in out):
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
        if category == "hardware_performance" and not re.search(r"process|cpu", w):
            return []                                                            # "fast", "powerful": the whole laptop
        fam = [f"Core i{x}" for x in re.findall(r"\bi ?-?([3579])\b", w)]
        if neg or re.search("word processor", w):
            return []
        fam = fam or (["AMD"] if re.search(r"\bamd\b|ryzen", w) else ["Intel"] if re.search(r"intel", w) else ["cores / GHz"] if re.search(r"\d ?ghz|core\b|cores\b", w) else [])
        d = "enough" if re.search(ENOUGH, w) else "high"
        return [("cpu", x) for x in dict.fromkeys(fam)] or ([("cpu", d)] if re.search(HIGH + "|" + ENOUGH + r"|process|power", w) else [])


WORDS = ("high", "enough", "low")


def contract(x):
    """One request -> {feature: value}. Two named values of a feature are alternatives ("Dell|HP"); a named value wins over a word
    ("a lot of RAM, 16GB" -> 16GB); an SSD with a size beside it is one drive."""
    text, facts, found = x["text"], collections.defaultdict(list), collections.defaultdict(list)
    for a in x["key facts"]["annotations"]:
        facts[a["keyfact index"], a["attribute category"]].append(a)
    for (_, cat), g in facts.items():
        s, e = g[0]["start index"], g[-1]["start index"] + len(g[-1]["word"])
        for f, v in read(cat, " ".join(a["word"] for a in g), before(text, s), re.split(r"[.;!?,\n]", text[e:e + 18].lower())[0]):
            if v not in found[f]:
                found[f].append(v)
    out = {}
    for f, vs in found.items():
        named = [v for v in vs if v not in WORDS]
        if f in ("brand", "os"):
            named = [v for v in named if not v.startswith("not ")] or named
            named = [v for v in named if not any(o != v and o.startswith(v + " ") for o in named)]         # "a Mac, a MacBook Air" is the Air
        if f == "type" and named:
            named = [min(named, key=["Gaming", "2 in 1", "Netbook", "thin"].index)]
        if f == "resolution" and named:
            named = named[:1]
        if f == "storage" and named:
            size, kind = [v for v in named if re.match(r"[<>=]*\d", v)], [v for v in named if v in ("SSD", "HDD")]
            named = ([f"{size[0]} {kind[0]}"] if len(size) == 1 and kind and not re.search("SSD|HDD", size[0]) else size) or named
        if f == "cpu":                                                            # "an Intel i7" is an i7
            named = [v for v in named if v.startswith("Core")] or [v for v in named if v != "cores / GHz"] or named
        least = [v for v in named if v.startswith(">=")] if f in ("ram", "screen", "storage") else []
        if least:                                                                 # "6 to 8GB at least", "at least 8GB, ideally 16GB": the lowest
            named = [min(least, key=lambda v: nums(v)[0] * (1000 if "TB" in v else 1))]
        if f == "price" and named:
            named = [max(named, key=lambda v: nums(v)[0])]
        out[f] = "|".join(sorted(set(named), key=lambda v: ((nums(v) or [0])[0], v))) if named else next(d for d in ("high", "low", "enough") if d in vs)
    if out.get("brand", "").startswith("Apple") and out.get("os") == "macOS":
        del out["os"]                                                             # said twice
    return out


def load_requests():
    return [x for x in json.load(open(f"{PILOT_LOCAL}/v2/VACOS_NLQ_data.json")) if x["domain"] == "laptop"]


def read_all():
    d = pd.DataFrame([dict(query_id=str(x["ID"]), knowledge=x["user"]["domain knowledge"], marked=len({(a["keyfact index"], a["attribute category"]) for a in x["key facts"]["annotations"]}),
                           **contract(x)) for x in load_requests()]).reindex(columns=["query_id", "knowledge", "marked"] + FEATURES).fillna("")
    os.makedirs(LOCAL, exist_ok=True)
    d.to_csv(f"{LOCAL}/laptops.csv", index=False)
    return d


def load():
    return pd.read_csv(f"{LOCAL}/laptops.csv", dtype=str, keep_default_na=False)


# ---------------------------------------------------------------------- the reference: which of the 1,303 laptops meet a condition
K = pd.read_csv(f"{ROOT}/data/real_laptops/design/laptop_price.csv", encoding="latin-1")
_gb = lambda s: sum(float(n) * (1000 if u == "TB" else 1) for n, u in re.findall(r"([\d.]+)(TB|GB)", s))
_wide = K.ScreenResolution.str.extract(r"(\d+)x")[0].astype(int)
T = pd.DataFrame(dict(name=K.Company + " " + K.Product, brand=K.Company, type=K.TypeName, inches=np.floor(K.Inches), wide=_wide, res=K.ScreenResolution, ram=K.Ram.map(lambda s: nums(s)[0]),
                      gb=K.Memory.map(_gb), mem=K.Memory, cpu=K.Cpu, gpu=K.Gpu, os=K.OpSys, kg=K.Weight.map(lambda s: nums(s)[0]), eur=K.Price_euros.astype(float)))
# What a word means on this table. A first rule, for Lotan to change: about the top / bottom quarter to third of the 1,303 laptops where the levels allow it.
MEANS = {("screen", "high"): T.inches >= 17, ("screen", "low"): T.inches <= 13, ("ram", "high"): T.ram >= 16, ("ram", "low"): T.ram <= 4, ("storage", "high"): T.gb >= 500,
         ("storage", "low"): T.gb <= 128, ("cpu", "high"): T.cpu.str.contains("i7|Xeon|Ryzen 1[67]"), ("resolution", "high"): T.wide >= 1920, ("gpu", "high"): T.gpu.str.contains("GTX|Quadro|RX"),
         ("weight", "light"): T.kg <= 1.5, ("price", "low"): T.eur <= 600, ("price", "enough"): T.eur.between(600, 1200)}


def meets(f, v):
    """One True / False per laptop of the table; None when the condition asks nothing that can be checked ("decent RAM")."""
    if (f, v) in MEANS:
        return MEANS[f, v].to_numpy()
    if v == "enough" or v == "cores / GHz":
        return None
    ok = pd.Series(False, index=T.index)
    alts = v.split("|")
    if alts[0].startswith("not "):                                               # "not Apple" with nothing else named
        return ~np.logical_or.reduce([meets(f, a[4:]) for a in alts])
    for a in alts:
        b, n = a.strip("<>="), nums(a)
        cmp = lambda x, y: x >= y * 0.95 if a.startswith(">=") else x <= y * 1.05 if a.startswith("<=") else (x / y).between(0.95, 1.05)
        if f == "brand":
            line = next((l for l in LINES if b.endswith(" " + l)), None)
            ok |= T.name.str.contains(LINES[line][1], case=False) & (T.brand == LINES[line][0]) if line else T.brand == b
        elif f == "type":
            ok |= {"Gaming": T.type == "Gaming", "2 in 1": T.type == "2 in 1 Convertible", "thin": T.type == "Ultrabook", "Netbook": T.type == "Netbook"}[b]
        elif f == "os":
            ok |= T.os.str.contains({"macOS": "mac|Mac"}.get(b, b))
        elif f == "resolution":
            ok |= {"4K": T.wide >= 3840, "Quad HD": T.wide >= 2560, "Retina": T.res.str.contains("Retina"), "Full HD": T.wide >= 1920}[b]
        elif f == "touch":
            ok |= T.res.str.contains("Touch") == (b == "yes")
        elif f == "gpu":
            ok |= T.gpu.str.contains({"Nvidia": "Nvidia", "AMD": "AMD", "dedicated": "Nvidia|AMD Radeon (?:RX|R[79]|Pro|5[23]0)|FirePro"}[b])
        elif f == "cpu":
            ok |= T.cpu.str.contains({"Core i9": "i9"}.get(b, b.replace("Core ", r"\b")))
        elif f == "price":
            ok |= cmp(T.eur, n[0])
        elif f == "ram":
            ok |= cmp(T.ram, n[0])
        elif f == "screen":
            ok |= T.inches >= n[0] if a.startswith(">=") else T.inches <= n[0] if a.startswith("<=") else T.inches == n[0]
        elif f == "storage":
            size = cmp(T.gb, n[0] * (1000 if "TB" in a else 1)) if n else True
            ok |= size & (T.mem.str.contains("SSD|Flash") if "SSD" in a else T.mem.str.contains("HDD|Hybrid") if "HDD" in a else True)
    return ok.to_numpy()


def meets_all(row):
    """The laptops that meet every condition of a contract that can be checked, and how many conditions that is."""
    m = [x for x in (meets(f, row[f]) for f in FEATURES if row[f]) if x is not None]
    return np.logical_and.reduce(m) if m else np.ones(len(T), bool), len(m)


def in_reference(d):
    """{feature: the values that at least one laptop of the table has}"""
    return {f: {v for v in d[f].unique() if v and (lambda m: m is None or m.any())(meets(f, v))} for f in FEATURES}


# ---------------------------------------------------------------------- the reader against other readings of the same requests
def check():
    """Precision and recall of "the request has a condition on the feature", and whether the value is the same. Totals only."""
    d, rows = load().set_index("query_id"), []
    base = pd.read_csv(f"{PILOT_OUT}/sample_ids.csv", dtype=str)
    for who, file in [("claude_50", "annotate_50_claude.csv"), ("qwen-72", "conditions_with_text.csv")]:
        c = pd.read_csv(f"{PILOT_LOCAL}/{file}", dtype=str, keep_default_na=False)
        c = c[(c.feature != "") & c.query_id.isin(d.index)]
        c["feature"] = c.feature.replace({"screen_size": "screen"})
        ids = [i for i in (base.id[base.annotate == "1"] if who == "claude_50" else base.id) if i in d.index]
        for f in ["brand", "screen", "ram", "storage", "cpu", "weight", "os", "price", "gpu"]:
            theirs = c[c.feature == f].groupby("query_id")
            a, b, ok, n = {i for i in ids if d.loc[i, f] != ""}, {i for i in ids if i in theirs.groups}, 0, 0
            for i in a & b if f in ("brand", "screen", "ram", "storage", "cpu") else []:
                g, v = theirs.get_group(i), d.loc[i, f]
                ex, n = g[g.type != "vague"], n + 1
                say = " ".join(digits(re.sub(r"ddr ?\d", "", x, flags=re.I)) for x in ex.value)
                if len(ex) == 0 or v in WORDS:
                    ok += (len(ex) == 0) == (v in WORDS)
                elif f == "brand":
                    ok += set(brands(say)) == set(brands(v))
                elif f == "screen":
                    u, w = {int(x) for x in nums(say)}, {int(x) for x in nums(v)}
                    ok += u == w or bool(re.search(r"\bto\b|-", say)) and u <= w
                else:
                    ok += set(nums(say)) == set(nums(v))
            rows.append(dict(against=who, feature=f, requests=len(ids), reader=len(a), other=len(b), both=len(a & b), precision=round(len(a & b) / max(len(a), 1), 2),
                             recall=round(len(a & b) / max(len(b), 1), 2), value_same=f"{ok}/{n}" if n else ""))
    t = pd.DataFrame(rows)
    t.to_csv(f"{OUT}/laptops_check.csv", index=False)
    print(t.to_string(index=False))


# ---------------------------------------------------------------------- the distribution
def _ram(v):
    return "word" if v in WORDS else "8GB or less" if max(nums(v)) <= 12 else "16GB or more"


STATES = {"brand": ["Apple", "other"], "type": ["gaming", "2 in 1", "thin"], "screen": ["big", "small", "ok size", "inches"], "resolution": ["yes"], "touch": ["yes"], "cpu": ["word", "named"],
          "ram": ["word", "8GB or less", "16GB or more"], "storage": ["word", "SSD", "size"], "gpu": ["yes"], "os": ["Windows", "other"], "weight": ["yes"], "price": ["low", "middle", "amount"]}
STATE_OF = {"brand": lambda v: "Apple" if v.startswith("Apple") and "|" not in v.replace("Apple MacBook Air|Apple MacBook Pro", "") else "other",
            "type": lambda v: {"Gaming": "gaming", "2 in 1": "2 in 1"}.get(v, "thin"), "screen": lambda v: {"high": "big", "low": "small", "enough": "ok size"}.get(v, "inches"),
            "cpu": lambda v: "word" if v in WORDS else "named", "ram": _ram, "storage": lambda v: "word" if v in WORDS else "size" if nums(v) else "SSD",
            "os": lambda v: "Windows" if v == "Windows" else "other", "price": lambda v: {"low": "low", "enough": "middle"}.get(v, "amount"),
            **{f: lambda v: "yes" for f in ("resolution", "touch", "gpu", "weight")}}


def space():
    return M.Space(STATES, STATE_OF)


MODEL = "pairs_3"                                                                 # the best on held-out requests (laptops_models.csv)


def model():
    d, sp = load(), space()
    x = sp.encode(d)
    t, best = M.held_out(sp, x)
    t.to_csv(f"{OUT}/laptops_models.csv", index=False)
    print(len(x), "requests,", len(sp.grid), "combinations of states,", len(set(sp.index(x))), "of them seen; best:", best)
    print(t.to_string(index=False))
    a = M.tell_apart(sp, x, ["independent", "types_3", "types_6", best])
    a.to_csv(f"{OUT}/laptops_tell_apart.csv", index=False)
    print(a.to_string(index=False))


def sample(n, seed=0, min_laptops=0):
    """n contracts: one column per feature, "" = nothing asked. Every value is one that a laptop of the Kaggle table has.
    min_laptops=3: only contracts with something to check, that 3 laptops of the table meet and 3 do not (the others are drawn again)."""
    d, sp, rng = load(), space(), np.random.default_rng(seed)
    x = sp.encode(d)
    draw = lambda k: M.fill_values(sp, M.draw_states(sp, lp, k, rng), x, d, rng, in_reference(d), ("ram", "cpu", "storage"))
    lp = M.fit(sp, x, MODEL)
    if not min_laptops:
        return draw(n)
    c = draw(2 * n + 50)                                                          # about 3 of 4 stay
    ok = [b > 0 and min_laptops <= a.sum() <= len(T) - min_laptops for a, b in (meets_all(r) for _, r in c.iterrows())]
    return c[ok].head(n).reset_index(drop=True)


# The parts of a feature in the figure: words that need a rule (MEANS) first, then what can be checked as it was said
WORD_PARTS = {"screen": {"high": "big", "low": "small", "enough": "ok size"}, "ram": {"high": "a lot", "enough": "decent"}, "storage": {"high": "a lot", "enough": "decent"},
              "cpu": {"high": "fast", "enough": "decent"}, "price": {"low": "cheap", "enough": "middle"}, "gpu": {"high": "good", "enough": "decent"}, "resolution": {"high": "high", "enough": "decent"},
              "weight": {"light": "light, portable"}, "type": {"thin": "thin"}}
EXACT_PARTS = {"brand": lambda v: "Apple" if v.startswith("Apple") else "another brand", "screen": lambda v: "in inches", "ram": lambda v: "in GB", "storage": lambda v: "GB / TB" if nums(v) else "SSD",
               "cpu": lambda v: "i5, i7 ..." if "Core" in v else "other", "price": lambda v: "an amount", "gpu": lambda v: "Nvidia ...", "resolution": lambda v: "Full HD ...", "touch": lambda v: "touch",
               "type": lambda v: {"Gaming": "gaming"}.get(v, "2 in 1"), "os": lambda v: "Windows" if v == "Windows" else "Chrome OS, other"}


def final():
    """The sampler against the real requests -> laptops_final.csv (every share, real and drawn) and laptops_numbers.json (the rest of the report)."""
    d, sp = load(), space()
    c, ref = sample(20000), in_reference(d)
    t = M.compare_tables(sp, d, c)
    t.to_csv(f"{OUT}/laptops_final.csv", index=False)
    n, r3 = (d[FEATURES] != ""), lambda v: round(float(v), 3)
    R = dict(requests=len(d), words_per_request=r3(np.mean([len(x["text"].split()) for x in load_requests()])), laptops=len(T), conditions=int(n.to_numpy().sum()), conditions_mean=r3(n.sum(axis=1).mean()), conditions_mean_drawn=r3((c[FEATURES] != "").sum(axis=1).mean()),
             largest_gap={w: r3((q.real - q.drawn).abs().max()) for w, q in t[~t.name.str.startswith("screen=16")].groupby("what")}, combinations=len(sp.grid), seen=len(set(sp.index(sp.encode(d)))))
    R["parts"] = {f: dict(word={}, exact={}) for f in FEATURES}
    for f in FEATURES:
        for v, k in d[f][d[f] != ""].value_counts().items():
            kind = "word" if v in WORD_PARTS.get(f, {}) else "exact"
            name = WORD_PARTS[f][v] if kind == "word" else EXACT_PARTS[f](v)
            R["parts"][f][kind][name] = round(R["parts"][f][kind].get(name, 0) + k / len(d), 4)
    R["conditions_in_words"] = r3(sum(sum(p["word"].values()) for p in R["parts"].values()) * len(d) / n.to_numpy().sum())
    R["conditions_no_laptop_has"] = sum(int(((d[f] != "") & ~d[f].isin(ref[f])).sum()) for f in FEATURES)
    for name, e in [("real", d), ("drawn", c.head(3000))]:
        m = [meets_all(r) for _, r in e.iterrows()]
        k = np.array([a.sum() for a, b in m if b])
        R[f"laptops_that_meet_{name}"] = dict(something_to_check=r3(np.mean([b > 0 for _, b in m])), quartiles=[int(v) for v in np.percentile(k, [25, 50, 75])], none=r3(np.mean(k == 0)),
                                              none_with_1_condition=r3(np.mean([a.sum() == 0 for a, b in m if b == 1])), none_with_4_or_more=r3(np.mean([a.sum() == 0 for a, b in m if b >= 4])),
                                              under_3=r3(np.mean(k < 3)), usable=r3(np.mean([b > 0 and 3 <= a.sum() <= len(T) - 3 for a, b in m])))
    have = set(map(tuple, d[FEATURES].to_numpy()))
    R["drawn_that_no_real_request_has"] = r3(np.mean([tuple(r) not in have for r in c[FEATURES].to_numpy()]))
    kn, exact = d.knowledge.astype(int), d.ram.map(lambda v: bool(nums(v))) | d.cpu.str.contains("Core") | d.storage.map(lambda v: bool(nums(v)))
    R["by_knowledge_1_to_7"] = dict(conditions=n.sum(axis=1).groupby(kn).mean().round(2).to_dict(), exact_ram_cpu_or_storage=exact.groupby(kn).mean().round(2).to_dict())
    marked = d.marked.astype(int).sum()
    R["marked_key_facts_in_these_categories"] = r3(sum(1 for x in load_requests() for a in {(a["keyfact index"], a["attribute category"]) for a in x["key facts"]["annotations"]} if a[1] in CATEGORY) / marked)
    inside = lambda F: r3((n[[f for f in FEATURES if f not in F]].sum(axis=1) == 0)[n.any(axis=1)].mean())
    R["requests_only_about"] = {"real_laptops: brand, screen, ram, price": inside(["brand", "screen", "ram", "price"]),
                                "real_laptops_54: brand, screen, ram, resolution, cpu, storage, gpu": inside(["brand", "screen", "ram", "resolution", "cpu", "storage", "gpu"])}
    json.dump(R, open(f"{OUT}/laptops_numbers.json", "w"), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == "__main__":
    if sys.argv[1] in ("check", "model", "final"):
        dict(check=check, model=model, final=final)[sys.argv[1]]()
    if sys.argv[1] == "sample":
        c = sample(int(sys.argv[2]))
        print(c.assign(laptops=[meets_all(r)[0].sum() for _, r in c.iterrows()]).to_string())
    if sys.argv[1] == "read":
        d = read_all()
        has = d[FEATURES] != ""
        print(len(d), "requests; conditions per request", round(has.sum(axis=1).mean(), 2), "; none:", round((~has.any(axis=1)).mean(), 3))
        for f in FEATURES:
            print(f"{f:11s} {has[f].mean():.3f}", d[f][d[f] != ""].value_counts().head(22).to_dict())
