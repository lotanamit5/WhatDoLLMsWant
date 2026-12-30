"""The three reports of reports/request_distributions/, from the numbers in that folder (no text of a request is in them).

    python scripts/request_distributions/report.py [folder for page images]    -> 1_laptops.pdf, 2_potential.pdf, 3_candidates.pdf
"""
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import pandas as pd

import laptops as L
from page import AXIS, BLUE, INK, INK2, MARGIN, MUTED, ORANGE, Report, W, plt, width, wrap

OUT, FULL = L.OUT, W - 2 * MARGIN
NOTE = "UNVALIDATED. No human has checked these numbers yet."
J = lambda name: json.load(open(f"{OUT}/{name}.json"))
C = {n: J(f"candidates_{n}") for n in ("hotels", "stravl", "meals", "travel", "wands", "webshop", "jackets")}
N = J("laptops_numbers")
tint = lambda c, a: tuple(1 - a * (1 - v) for v in plt.matplotlib.colors.to_rgb(c))
WORD, EXACT = tint(ORANGE, 0.42), tint(BLUE, 0.42)
pct = lambda v: f"{100 * v:.0f}%"


def bare(ax, x=False):
    """No frame; the rows are named on the left."""
    for s in ax.spines.values():
        s.set_visible(False)
    if not x:
        ax.set_xticks([])


# ---------------------------------------------------------------------- 1. the laptops
def what_they_ask(r):
    ax, room = r.axes(0.85, 5.75, 3.05), 5.75
    parts, top = N["parts"], 0.37
    total = {f: sum(p["word"].values()) + sum(p["exact"].values()) for f, p in parts.items()}
    order = sorted(total, key=lambda f: -total[f])
    for k, f in enumerate(order):
        x = 0
        for kind, color in (("word", WORD), ("exact", EXACT)):
            for name, v in sorted(parts[f][kind].items(), key=lambda t: -t[1]):
                ax.barh(k, v, left=x, height=0.72, color=color, edgecolor="white", lw=1.3)
                if width(name, 6.8) < v / top * room - 0.05:
                    ax.text(x + v / 2, k, name, ha="center", va="center", fontsize=6.8)
                x += v
        ax.text(x + 0.003, k, pct(x), va="center", fontsize=7.5, color=INK2)
    ax.set(xlim=(0, top), ylim=(len(order) - 0.45, -0.55), yticks=range(len(order)))
    ax.set_yticklabels([{"cpu": "CPU", "ram": "RAM", "gpu": "graphics", "os": "system"}.get(f, f) for f in order], fontsize=8, color=INK)
    bare(ax)
    for y, c, t in ((8.4, WORD, "a word: we must decide what it means"), (9.6, EXACT, "exact: can be checked as it was said")):
        ax.barh(y, 0.012, left=0.205, height=0.72, color=c)
        ax.text(0.221, y, t, va="center", fontsize=7.5)
    r.space(3.1)


def together(r):
    t = pd.read_csv(f"{OUT}/laptops_final.csv").set_index(["what", "name"])
    share, rows = t.loc["feature"], []
    for name, p in t.loc["pair"].iterrows():
        a, b = name.split(" + ")
        by = {k: share.loc[a, k] * share.loc[b, k] for k in ("real", "drawn")}
        if by["real"] * N["requests"] >= 15:                                      # fewer expected than 15 is mostly noise
            rows.append((name, p.real / by["real"], p.drawn / by["drawn"]))
    ax = r.axes(0.42, 3.35, 2.55, top=0.25)
    ax.plot([0.3, 3], [0.3, 3], color=AXIS, lw=0.9)
    ax.axhline(1, color=ORANGE, lw=1.4, ls=(0, (4, 2)))
    ax.text(0.345, 1.035, "every feature drawn on its own", fontsize=6.8, color=INK2)
    ax.scatter([x for _, x, _ in rows], [y for _, _, y in rows], s=22, color=BLUE, edgecolor="white", lw=0.6, zorder=3)
    at = {"cpu + gpu": (-5, 3, "right"), "cpu + ram": (-5, 3, "right"), "ram + storage": (6, -7, "left"), "resolution + price": (-2, -10, "left"),
          "screen + weight": (6, -8, "left"), "ram + gpu": (-6, -12, "center")}
    for name, x, y in rows:
        if name in at:
            dx, dy, ha = at[name]
            ax.annotate(name.replace("cpu", "CPU").replace("ram", "RAM").replace("gpu", "graphics"), (x, y), (dx, dy), textcoords="offset points", ha=ha, fontsize=6.8, color=INK)
    ax.set(xscale="log", yscale="log", xlim=(0.33, 3), ylim=(0.33, 3), xlabel="real requests", ylabel="drawn requests")
    ax.set_title("Asked for together, against chance (1 = chance)", x=-0.12)
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(plt.FixedLocator([0.5, 1, 2]))
        axis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"×{v:g}"))
        axis.set_minor_locator(plt.NullLocator())
    a = pd.read_csv(f"{OUT}/laptops_tell_apart.csv").set_index("drawn_by").auc
    ax = r.axes(5.35, 1.6, 1.35, top=0.55)
    names = {"real vs real": "other real requests", "pairs_3": "our sampler", "types_3": "3 kinds of users", "independent": "every feature\non its own"}
    for k, (m, label) in enumerate(names.items()):
        c = BLUE if m == "pairs_3" else MUTED
        ax.plot([0.5, a[m]], [k, k], color=c, lw=1.6, solid_capstyle="round")
        ax.scatter(a[m], k, s=42, color=c, zorder=3, edgecolor="white", lw=0.8)
        ax.text(a[m] + 0.012, k, f"{a[m]:.2f}", va="center", fontsize=8, fontweight="bold" if m == "pairs_3" else "normal")
    ax.axvline(0.5, color=AXIS, lw=0.9, zorder=0)
    ax.set(xlim=(0.49, 0.7), ylim=(3.5, -0.5), yticks=range(4))
    ax.set_yticklabels(names.values(), fontsize=7.5, color=INK)
    bare(ax)
    ax.set_title("Can a classifier tell drawn from real?\n(0.50 = no, 1.00 = always)", x=-0.72)
    r.space(3.2)


def say(f, v):
    """A condition in words, as in the table of draws."""
    v = v.replace("|", " or ")
    if f in L.WORD_PARTS and v in L.WORD_PARTS[f]:
        w = L.WORD_PARTS[f][v]
        return {"weight": "light", "price": f"{w} price", "type": w}.get(f, f"{w} {dict(cpu='CPU', ram='RAM', gpu='graphics', screen='screen').get(f, f)}" if w != "a lot" else f"a lot of {dict(ram='RAM').get(f, f)}")
    v = v.replace(">=", "at least ").replace("<=", "at most ")
    return {"screen": f"{v} inch", "ram": f"{v} RAM", "touch": "touch screen", "gpu": f"{v} graphics", "storage": v if "SSD" in v or "HDD" in v else f"{v} storage"}.get(f, v)


def laptops():
    r = Report(f"{OUT}/1_laptops.pdf", "Laptop requests: a distribution we can draw from", NOTE, PNG and f"{PNG}/1")
    drawn, real, a = N["laptops_that_meet_drawn"], N["laptops_that_meet_real"], pd.read_csv(f"{OUT}/laptops_tell_apart.csv").set_index("drawn_by").auc
    r.bullets([f"**We can draw realistic laptop requests.** The sampler is learned from {N['requests']:,} requests that real people wrote, over 12 features of the full Kaggle table ({N['laptops']:,} laptops).",
               f"**The draws look real.** Shown one drawn and one real request, a classifier picks the drawn one {pct(a['pairs_3'])} of the time (guessing: 50%). With every feature drawn on its own: {pct(a['independent'])}.",
               f"**People ask for little, and in words.** {N['conditions_mean']:.1f} of the 12 features per request, and {pct(N['conditions_in_words'])} of the conditions are words such as “fast” or “cheap”, with no number."])
    r.head("What people ask for")
    r.text("Share of the requests with a condition on the feature, and what the condition says.", size=7.8, color=INK2, gap=0.08)
    what_they_ask(r)
    r.head("How the sampler works")
    r.bullets(["**Read.** In the dataset (VACOS-NLQ) a human marked the words of every wish. Simple rules turn the marked words into conditions. No language model.",
               "**Learn.** One weight for every condition and one for every pair of conditions, so that “gaming” comes with “good graphics” as often as in real life.",
               f"**Draw.** First which conditions, then a value from a real request. Every value exists in the Kaggle table. {pct(N['drawn_that_no_real_request_has'])} of the draws are new combinations."])
    together(r)
    r.text(f"Left: one dot is a pair of features; on the gray line the sampler is exactly right. It keeps the structure: specs come together, and people who name a brand ask for less else. "
           f"The share of every single feature is within {100 * N['largest_gap']['feature']:.1f} points of the real one.", size=7.8, color=INK2)

    r.page()
    r.head("What a draw looks like")
    c = L.sample(12, seed=0)
    rows = [(" · ".join(say(f, v) for f, v in q.items() if v), f"{L.meets_all(q)[0].sum():,}") for _, q in c.iterrows() if any(q)][:6]
    r.table(["The first six draws that ask for something", f"laptops that meet it, of {N['laptops']:,}"], rows, [5.4, 1.63])
    r.bullets([f"The table can answer most requests: half of them are met by {real['quartiles'][1]} laptops or more. **{pct(real['none'])} of the real and {pct(drawn['none'])} of the drawn requests are met by none**: almost never with one condition, {pct(real['none_with_4_or_more'])} with four or more.",
               f"For a test, the sampler can keep only requests that at least 3 laptops meet and at least 3 do not ({pct(drawn['usable'])} of the draws)."])
    r.head("What the words mean: my first rules, please correct them")
    mean = {("screen", "high"): ("big screen", "17 inch or more"), ("screen", "low"): ("small screen", "13 inch or less"), ("weight", "light"): ("light, portable", "1.5 kg or less"), ("price", "low"): ("cheap", "€600 or less"),
            ("price", "enough"): ("middle price", "€600 to €1,200"), ("cpu", "high"): ("fast", "Intel i7 or similar"), ("ram", "high"): ("a lot of RAM", "16GB or more"), ("storage", "high"): ("a lot of storage", "500GB or more"),
            ("gpu", "high"): ("good graphics", "GTX, Quadro or RX card"), ("resolution", "high"): ("high resolution", "Full HD or more")}
    cells = [(f"**{w}**", rule, pct(L.MEANS[k].mean())) for k, (w, rule) in mean.items()]
    r.table(["word", "rule", "laptops"] * 2, [a + b for a, b in zip(cells[:5], cells[5:])], [1.1, 1.55, 0.75, 1.3, 1.6, 0.73])
    r.text("“Decent” and “enough” ask for nothing that can be checked, so every laptop meets them.", size=7.8, color=INK2)
    r.head("How far to trust it")
    k = pd.read_csv(f"{OUT}/laptops_check.csv").query("against == 'claude_50'").set_index("feature")
    r.bullets([f"**The reader misses some conditions.** Against labels that Claude wrote for {k.requests.iloc[0]} requests, almost all it finds is right ({k.both.sum()} of {k.reader.sum()}), but it finds {k.both['os']} of {k.other['os']} system conditions and "
               f"{k.both['ram']} of {k.other['ram']} RAM conditions. These two shares are probably too low. The others: at least {pct(k.recall.drop(['os', 'ram']).min())} found.",
               f"**{pct(1 - N['marked_key_facts_in_these_categories'])} of the wishes are not in the table:** design and color, battery, programs, keyboard, ports. The sampler does not know them.",
               "**The time and the people.** The requests are from 2020 and the laptops from 2017–2018 (no 16-inch, no i9). The writers are native English speakers who described a laptop for a study; they did not buy one.",
               f"**It depends on the person.** People who know laptops well ask for more ({N['by_knowledge_1_to_7']['conditions']['7']} conditions against {N['by_knowledge_1_to_7']['conditions']['1']}) and give exact specs more often "
               f"({pct(N['by_knowledge_1_to_7']['exact_ram_cpu_or_storage']['7'])} against {pct(N['by_knowledge_1_to_7']['exact_ram_cpu_or_storage']['1'])}). The sampler mixes everybody."])
    r.head("Next")
    a, b = N["requests_only_about"].values()
    r.bullets([f"**A laptop set that shows all 12 features.** Our sets show too little: only {pct(a)} of the requests stay inside the features of real_laptops, and {pct(b)} inside those of real_laptops_54.",
               "**For you to decide:** the rules for the words above, and whether to build that set."])
    r.close()


# ---------------------------------------------------------------------- 2. the potential of the other sources
GOOD, PART = tint(BLUE, 0.42), tint(BLUE, 0.14)
kinds = lambda n: max(C[n]["largest_types"].values())


def scorecard(r):
    """One row per source: colored cells (● yes, ◐ in part, ○ no) and bars. The numbers come from the files of the folder."""
    m, t, s, h, w, b, j = (C[n] for n in ("meals", "travel", "stravl", "hotels", "wands", "webshop", "jackets"))
    k = lambda n: f"{n:,}"
    rows = [("Laptops", "done, report 1", (2, f"yes, about {N['words_per_request']:.0f} words"), N["requests"], N["conditions_mean"], (2, f"{k(N['laptops'])} laptops, all features"), (0, "no")),
            ("Meals", "RecoReact", (2, f"yes, about {m['words_per_request']:.0f} words"), m["requests"], m["conditions_mean"], (1, f"{k(m['items'])} recipes, as text"), (2, f"{m['picks_per_12']:.0f} picked of 12")),
            ("Travel", "RecoReact", (2, f"yes, about {t['words_per_request']:.0f} words"), t["requests"], t["conditions_mean"], (1, f"{t['items']} places, as text"), (2, f"{t['picks_per_12']:.0f} picked of 12")),
            ("Jackets", "not on your list", (2, f"yes, about {j['words_per_request']:.0f} words"), j["requests"], j["conditions_mean"], (1, f"{k(j['jackets_in_the_webshop_catalog'])} in WebShop, as text"), (0, "no")),
            ("Trips", "Stravl", (0, "ticked boxes in a form"), s["requests"], s["conditions_mean"], (0, f"{k(s['destinations'])} places, names only"), (2, f"{s['swipes']['total'] / 1000:.0f}k yes / no")),
            ("Hotels", "Taskmaster-2", (0, "spoken, with instructions"), h["requests"], h["conditions_mean"], (0, "no table of hotels"), (0, "no")),
            ("Home goods", "Wayfair WANDS", (1, f"search box, {w['words_per_request']:.0f} words"), kinds("wands"), w["conditions_mean"], (2, f"{k(w['products'])}, with features"), (0, "no")),
            ("Amazon products", "WebShop", (0, "described a given product"), kinds("webshop"), b["conditions_mean"], (2, f"{k(b['products'])}, with features"), (0, "no"))]
    x0, w_ = [0, 1.18, 2.55, 3.87, 4.75, 6.1], [1.18, 1.37, 1.32, 0.88, 1.35, 0.93]
    head = ["", "Their own wish, in their own words?", "Requests about one kind of item", "Conditions per request", "Items to test on", "What people chose"]
    for x, w1, t1 in zip(x0, w_, head):
        r.lines(MARGIN + x + 0.05, [[(l, True)] for l in wrap_plain(t1, 7, w1 - 0.08, True)], 7, INK2)
    r.space(0.36)
    step = 0.37
    for i, (name, sub, own, n, cond, items, chose) in enumerate(rows):
        y = r.y + i * step
        if i in (1, 4):
            r.fig.add_artist(plt.Line2D([MARGIN / W, (MARGIN + FULL) / W], [1 - y / 11.69] * 2, color=AXIS, lw=0.9))
        r.put(MARGIN + 0.05, y + 0.165, name, 8, True)
        r.put(MARGIN + 0.05, y + 0.295, sub, 6.6, color=ORANGE if sub.startswith("not") else MUTED)
        for col, (level, txt) in ((1, own), (4, items), (5, chose)):
            if level:
                r.box(MARGIN + x0[col] + 0.02, y + 0.025, w_[col] - 0.04, step - 0.05, [None, PART, GOOD][level])
            ls = wrap_plain("○◐●"[level] + " " + txt, 7, w_[col] - 0.14)
            for q, l in enumerate(ls):
                r.put(MARGIN + x0[col] + 0.07, y + 0.215 + (q - (len(ls) - 1) / 2) * 0.13, l, 7, color=INK if level else INK2)
        blue = own[0] == 2
        long = 0.72 * np.log10(n) / np.log10(80301)
        r.box(MARGIN + x0[2] + 0.05, y + 0.11, long, 0.15, BLUE if blue else AXIS)
        r.put(MARGIN + x0[2] + 0.1 + long, y + 0.215, f"{n:,}", 7.3)
        long = 0.42 * cond / 7.05
        r.box(MARGIN + x0[3] + 0.05, y + 0.11, long, 0.15, BLUE if blue else AXIS)
        r.put(MARGIN + x0[3] + 0.1 + long, y + 0.215, f"{cond:.1f}", 7.3)
    r.space(step * len(rows) + 0.1)
    r.text("● yes   ◐ in part   ○ no.   Blue bars: people wrote their own wish. The bars of the requests are on a log scale.", size=7, color=MUTED)


def wrap_plain(t, size, room, bold=False):
    return ["".join(p for p, _ in line).rstrip() for line in wrap(t, size, room, bold)]


def potential():
    m, s, h, w, b, j = (C[n] for n in ("meals", "stravl", "hotels", "wands", "webshop", "jackets"))
    r = Report(f"{OUT}/2_potential.pdf", "Where else can we learn requests from?", NOTE, PNG and f"{PNG}/2")
    r.bullets(["**Take the meals of RecoReact next.** It is the only source where people wrote their own wish and then chose from real items. We can ask whether a model picks what the person picked. The laptops cannot tell us that.",
               "**The other suggestions do not give a distribution of requests.** Stravl is a form, the hotel callers had instruction sheets, WebShop describes a product that the writer was shown, and WANDS has too few queries per product.",
               f"**One more, my own idea: jackets.** The laptop dataset also has {j['requests']:,} jacket requests, collected in the same way. This is the closest twin of the laptops, but its items must be prepared first."])
    r.head("The sources next to the laptops")
    scorecard(r)
    r.head("What each one adds, and what it lacks")
    r.table(["source", "better than the laptops", "worse than the laptops", "verdict"],
            [("**Meals**", "real choices; everyday topic, no expert knowledge needed", f"a third of the requests; the features of the recipes must be read out of the text", "**next**"),
             ("**Jackets**", f"more conditions per request ({j['conditions_mean']:.1f} against {N['conditions_mean']:.1f}); color is asked by {pct(j['features']['color'])}", "no ready item table; no human labels of the wishes", "**second**"),
             ("**Travel**", "real choices", "places have a short text and no price; many wishes cannot be checked", "only together with the meals"),
             ("**Trips (Stravl)**", f"{s['requests']:,} people and {s['swipes']['total']:,} yes / no answers", "no language; people tick far more than they would say", "for human choices, not for requests"),
             ("**Hotels**", "wishes come step by step in a dialogue", "wishes follow the instructions; nothing to choose from", "only to study clarifying questions"),
             ("**WANDS**", "real shoppers; every query has judged products", f"{w['requests']} queries over {w['product_types']} kinds of product", "a small check for our chairs and rugs"),
             ("**WebShop**", "1.18 million products", "not wishes", "as a catalog, for example for the jackets")],
            [1.05, 2.25, 2.35, 1.38])
    r.head("If you say yes to the meals")
    r.bullets([f"**Items:** read cuisine, effort, diet and main ingredients out of {m['items']:,} recipes, with our own model on the cluster, and check a sample by hand.",
               "**Requests:** the same sampler as for the laptops; it already runs on them.",
               "**Test:** give a model the person’s request and the same 12 recipes, and compare its picks with the person’s."])
    r.close()


# ---------------------------------------------------------------------- 3. the results of the candidates
NAMES = {"protein": "main ingredient", "dish": "dish (pasta, soup ...)", "flavour": "spicy or sweet", "easy": "easy, quick", "place": "a named place", "scenery": "scenery (sea, city ...)", "experience": "experience (food, art ...)",
         "company": "for family, couple", "easy to move": "easy to move around"}


def bars(ax, f, names=None, top=0.75, color=BLUE, size=7.4):
    """Horizontal bars, one per feature, with the share at the end."""
    names = names or {}
    ax.barh(range(len(f)), list(f.values()), height=0.62, color=color)
    for k, v in enumerate(f.values()):
        ax.text(v + top * 0.02, k, pct(v), va="center", fontsize=size - 0.6, color=INK2)
    ax.set(xlim=(0, top), ylim=(len(f) - 0.4, -0.6), yticks=range(len(f)))
    ax.set_yticklabels([names.get(n, n) for n in f], fontsize=size, color=INK)
    bare(ax)


def dumbbell(ax, rows, colors, top, size=6.6):
    """rows: (first, second) or None; a line between two dots, both with their number."""
    for k, q in enumerate(rows):
        ax.axhline(k, color=tint(AXIS, 0.35), lw=0.6, zorder=0)
        if q is None:
            continue
        ax.plot(q, [k, k], color=AXIS, lw=2, zorder=1, solid_capstyle="round")
        for v, c in zip(q, colors):
            ax.scatter(v, k, s=34, color=c, edgecolor="white", lw=0.7, zorder=3)
        lo, hi = sorted(q)
        ax.text(lo - top * 0.022, k, pct(lo), ha="right", va="center", fontsize=size, color=INK2)
        ax.text(hi + top * 0.022, k, pct(hi), va="center", fontsize=size, color=INK2)
    ax.set(xlim=(-0.09 * top, top), ylim=(len(rows) - 0.4, -0.6), yticks=[])
    bare(ax)


def key(ax, items, x, y, size=7):
    """A small legend of dots, in the coordinates of the axes."""
    for (c, t), xx in zip(items, x):
        ax.scatter(xx, y, s=30, color=c, transform=ax.transAxes, clip_on=False, zorder=4)
        ax.text(xx + 0.025, y, t, transform=ax.transAxes, va="center", fontsize=size, color=INK2)


def recoreact(r):
    y = 0.22
    for dom, title in (("meals", "Meals"), ("travel", "Travel")):
        R = C[dom]
        f = {k: v for k, v in R["features"].items() if k not in ("safe", "easy to move")}
        h = 0.2 * len(f)
        ax = r.axes(1.45, 2.05, h, top=y)
        bars(ax, f, NAMES, top=0.62)
        ax.set_title(f"{title}: share of the requests that ask for it", x=-0.7)
        ax = r.axes(4.05, 2.95, h, top=y)
        c = R["choice_by_feature"]
        dumbbell(ax, [(c[k]["meets_if_left"], c[k]["meets_if_picked"]) if k in c and c[k]["meets_if_picked"] > 0.05 else None for k in f], (MUTED, BLUE), 0.95)
        for i, k in enumerate(f):
            if k not in c or c[k]["meets_if_picked"] <= 0.05:
                ax.text(0, i, "not tested" if k == "place" else "the texts of the places do not say it", va="center", fontsize=6.4, color=MUTED)
        ax.set_title("Items that fit this wish")
        key(ax, [(MUTED, "items left"), (BLUE, "items picked")], (0.56, 0.78), 1.07)
        y += h + 0.38
    r.space(y - 0.12)


def stravl(r):
    s, t = C["stravl"], C["travel"]
    said = {**t["levels"]["scenery"], **t["levels"]["experience"]}
    pairs = {"food": "cuisine", "sea": "sea", "culture": "culture", "city": "urban", "nature": "nature", "mountain": "mountain", "history": "history", "adventure": "adventure", "nightlife": "nightlife", "shopping": "shopping"}
    ax = r.axes(0.75, 3.2, 1.95, top=0.3)
    dumbbell(ax, [(said[a], s["features"][b]) for a, b in pairs.items()], (ORANGE, BLUE), 0.72)
    ax.set_yticks(range(len(pairs)))
    ax.set_yticklabels(pairs, fontsize=7.4, color=INK)
    ax.set_title("Tick it in a form, or say it?", x=-0.2, pad=14)
    key(ax, [(ORANGE, "wrote it (RecoReact)"), (BLUE, "ticked it (Stravl)")], (0.02, 0.5), 1.05)
    ax = r.axes(5.35, 1.6, 1.0, top=0.45)
    c = {"their form": s["choice"]["form only"], "popularity": s["choice"]["popularity only"], "both": s["choice"]["popularity + form"]}
    for k, v in enumerate(c.values()):
        ax.barh(k, v[0] - 0.5, left=0.5, height=0.55, color=BLUE if k != 1 else AXIS)
        ax.text(v[0] + 0.006, k, f"{v[0]:.2f}", va="center", fontsize=7.4)
    ax.axvline(0.5, color=AXIS, lw=0.9)
    ax.set(xlim=(0.5, 0.82), ylim=(2.5, -0.6), yticks=range(3))
    ax.set_yticklabels(c, fontsize=7.4, color=INK)
    bare(ax)
    ax.set_title("What tells a yes from a no?\n(0.50 = nothing, 1.00 = always right)", x=-0.55)
    r.space(2.35)
    return np.median([s["features"][b] / said[a] for a, b in pairs.items()])


def hotels(r):
    h = C["hotels"]["by_instruction_set"]
    order = ["price", "stars", "area", "bed", "breakfast", "balcony", "fridge", "view", "tv", "gym", "pool", "hot tub"]
    ax = r.axes(0.75, 6.1, 2.1, top=0.3)
    for k, f in enumerate(order):
        ax.axhline(k, color=tint(AXIS, 0.35), lw=0.6, zorder=0)
        for i, v in h.items():
            odd = i in ("hotel-2", "hotel-3")
            ax.scatter(v[f], k, s=26 + v["n"] / 6, color=ORANGE if odd else BLUE, alpha=0.75, edgecolor="white", lw=0.7, zorder=3 if odd else 2)
    ax.set(xlim=(-0.02, 1), ylim=(len(order) - 0.4, -0.6), yticks=range(len(order)))
    ax.set_yticklabels([{"tv": "TV"}.get(f, f) for f in order], fontsize=7.4, color=INK)
    bare(ax, True)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: pct(v)))
    ax.set_title("Share of the dialogues that ask for it; one dot = one instruction sheet", x=-0.105, pad=14)
    key(ax, [(ORANGE, "sheets 2 and 3"), (BLUE, "the 7 other large sheets")], (0.01, 0.19), 1.05)
    r.space(2.7)


def three(r):
    w, b, j = C["wands"], C["webshop"], C["jackets"]
    top = lambda f, n: dict(list(f.items())[:n])
    name = {"attribute (easy clean, gluten free ...)": "a property", "flavour / scent": "flavour, scent", "use": "use or room", "waterproof": "waterproof"}
    for x, room, f, title, c in ((0.8, 1.35, w["features"], f"WANDS: {w['conditions_mean']:.1f} per query", AXIS), (3.2, 1.35, {k: v for k, v in b["features"].items() if k != "other option"}, f"WebShop: {b['conditions_mean']:.1f} per text", AXIS),
                                 (5.45, 1.35, top(j["features"], 8), f"Jackets: {j['conditions_mean']:.1f} per request", BLUE)):
        ax = r.axes(x, room, 0.19 * min(len(f), 8), top=0.25)
        bars(ax, f, name, top=1.15, color=c, size=7.2)
        ax.set_title(title, x=-0.57)
    r.space(1.9)


def candidates():
    m, t, s, h, w, b, j = (C[n] for n in ("meals", "travel", "stravl", "hotels", "wands", "webshop", "jackets"))
    ci = lambda v: f"{v[0]:.2f} [{v[1]:.2f}, {v[2]:.2f}]"
    r = Report(f"{OUT}/3_candidates.pdf", "The five suggested sources: what the files say", NOTE, PNG and f"{PNG}/3")
    r.bullets(["**The AI’s numbers are right.** I recounted them all in the raw files. But it did not ask the main question: is this what a person wants, in their own words? Only RecoReact passes fully.",
               "**One source is worth the next step: RecoReact, the meals.**"])
    r.table(["source", "the AI said", "in the files", "what matters for us"],
            [("**RecoReact**", "199 first requests; every recipe is in the catalog", "true", f"each person wrote three requests: {m['requests']} for meals, {t['requests']} for travel"),
             ("**Stravl**", "wishes of 80,000 travelers, and their ratings", "true", f"a form with boxes; only {s['ratings_up'] + s['ratings_down_in_2023_form']:,} ratings, but {s['swipes']['total']:,} yes / no answers"),
             ("**Hotels**", f"{h['opening_with_amenity']} of {h['opening_turns']:,} first turns name an amenity; {h['amenity_before_a_hotel_is_named']:,} dialogues before a hotel is named", "true", "paid callers with instruction sheets"),
             ("**WANDS**", "480 real queries, many product classes", "true", f"{w['words_per_request']:.1f} words per query; {pct(w['conditions_share'][0])} have no condition at all"),
             ("**WebShop**", "“the easiest starting point”: the requests are labeled", "labels: true", "the writer described a product they were shown, not a wish")],
            [0.95, 2.45, 0.85, 2.78])
    r.head("1. RecoReact (Microsoft): the best one")
    r.text(f"{m['people']} people wrote what they want to eat, saw 12 random recipes of the food types they had chosen, and picked about {m['picks_per_12']:.0f}. Another {t['people']} did the same for travel.", size=8.3, gap=0.08)
    recoreact(r)
    r.bullets([f"**The request says something about the choice, but little.** Take one recipe the person picked and one they left: the picked one fits the request better {pct(m['choice'][0])} of the time [{pct(m['choice'][1])}, {pct(m['choice'][2])}]; travel {pct(t['choice'][0])}. "
               "Guessing gives 50%.",
               f"**A part of this is our reading.** A concrete wish (cuisine, dish) works. “Healthy” and “easy” do not, because the recipe texts rarely say it: only {pct(m['choice_by_feature']['healthy']['meets_if_picked'])} of the picked recipes say healthy.",
               f"**Few wishes.** {m['conditions_mean']:.1f} per request (laptops: {N['conditions_mean']:.1f}). The rest is left open, and this is exactly the part we study."])

    r.page()
    r.head("2. Stravl: many people, but a form")
    r.text(f"{s['requests']:,} people filled in a travel form, and many then said yes or no to destinations.", gap=0.08)
    ratio = stravl(r)
    r.bullets([f"**A form is not a request.** The same kind of wish is ticked about {ratio:.0f} times more often than it is written. People tick {s['conditions_mean']:.0f} boxes; in their own words they name {t['conditions_mean']:.1f} things. (The form invites people to tick several, and these are different people, so this is only a rough size.)",
               f"**The choices are the useful part.** {s['swipes']['total']:,} answers of {s['swipes']['people']:,} people. How popular a place is tells most ({s['choice']['popularity only'][0]:.2f}), and the form adds little ({s['choice']['popularity + form'][0]:.2f}).",
               "**The places are only names.** To use them, somebody must add the features of each place."])
    r.head("3. Taskmaster-2 hotels: the instructions speak")
    r.text("Paid people spoke with a hotel assistant and played a customer. They got instructions first, and there are several versions of the sheet.", gap=0.08)
    hotels(r)
    a = h["tell_sets_apart_auc"]
    r.bullets([f"**The wishes follow the sheet.** With sheets 2 and 3, {pct(h['by_instruction_set']['hotel-2']['view'])} and {pct(h['by_instruction_set']['hotel-3']['view'])} ask for a view; with the others at most {pct(max(v['view'] for i, v in h['by_instruction_set'].items() if i not in ('hotel-2', 'hotel-3')))}. "
               f"A classifier can tell these dialogues from those of sheets 8 and 9 ({a['sets 2+3 vs 8+9']:.2f}), but not sheets 10 and 11 from 8 and 9 ({a['sets 10+11 vs 8+9']:.2f}; 0.50 = cannot tell).",
               f"**The wishes come late.** {h['opening_turn_conditions']:.1f} conditions in the first turn (not counting the city), {h['conditions_mean']:.1f} by the time a hotel is named. So the AI is right: this is good for studying clarifying questions, not one-shot requests.",
               "**There is no table of hotels** to test a request on."])

    r.page()
    r.head("4. WANDS and WebShop: products, not wishes. And jackets")
    r.text("What the texts ask for. Gray: not a person’s own full wish. Blue: people’s own wishes.", size=7.8, color=INK2, gap=0.05)
    three(r)
    r.bullets([f"**WANDS** (Wayfair): {w['requests']} search queries over {w['product_types']} kinds of product, and at most {kinds('wands')} for one kind. Our chairs have {w['office_chairs']} and our rugs {w['rugs']}. Too few to learn a distribution. "
               "The queries were also chosen by Wayfair, so their shares are not the shares of real searches.",
               f"**WebShop:** {b['requests']:,} texts, but the writer was shown a product and had to describe it. So this is the distribution of the products, not of wishes. Ten writers wrote {pct(b['requests_by_the_10_busiest_writers'])} of the texts, and only {b['laptop_requests']} ask for a laptop.",
               f"**Jackets** (not on your list): {j['requests']:,} requests from the same study as the laptops. The shares here come from a quick word search, so they are rough. WebShop’s catalog has {j['jackets_in_the_webshop_catalog']:,} real jackets that could be the items."])
    r.head("5. Can we draw from them?")
    r.text("The laptop sampler, run on every source as it is. The number: how well a classifier tells drawn requests from real ones (0.50 = it cannot).", gap=0.05)
    f3 = lambda D: D["distribution"]
    best = lambda D: f3(D)["auc"][f3(D)["best"]]
    a = pd.read_csv(f"{OUT}/laptops_tell_apart.csv").set_index("drawn_by").auc
    rows = [("Laptops", f"{N['requests']:,}", f"{a['pairs_3']:.2f}", f"{a['independent']:.2f}", "wishes come in groups")]
    say_ = {"meals": "wishes are nearly independent", "travel": "wishes are nearly independent", "jackets": "wishes come in groups", "stravl": "ticks come in groups", "hotels": "groups, made by the sheets", "wands": "wishes are independent"}
    rows += [({"stravl": "Trips (Stravl)", "wands": "WANDS"}.get(n, n.capitalize()), f"{C[n]['requests']:,}", f"{best(C[n]):.2f}", f"{f3(C[n])['auc']['independent']:.2f}", say_[n]) for n in say_]
    r.table(["source", "requests", "our sampler", "every feature on its own", "what it means"], rows, [1.3, 0.9, 1.05, 1.6, 2.18])
    r.bullets(["**The method moves to new sources with no change.** The sampler is not the hard part; finding texts that are real wishes is.",
               "**Not checked:** the readers of meals, travel, WANDS and jackets are simple word lists. I read 40 meal and 40 travel requests next to the output; they catch the main wish and miss some details (potatoes, breakfast, gluten free, some place names)."])
    r.head("Terms")
    r.table(["source", "license"], [("RecoReact", "CDLA-Permissive 2.0"), ("Stravl", "free for any use"), ("Taskmaster-2", "CC BY 4.0"), ("WANDS", "MIT"), ("Laptops and jackets (VACOS-NLQ)", "CC BY-NC-SA 3.0: no request text in our public repo")], [2.6, 4.43])
    r.close()


if __name__ == "__main__":
    PNG = sys.argv[1] if len(sys.argv) > 1 else None
    laptops()
    potential()
    candidates()
