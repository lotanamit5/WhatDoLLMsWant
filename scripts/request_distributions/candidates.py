"""Five more places to learn a distribution of requests from, each put through the same questions as the laptops.

    python scripts/request_distributions/candidates.py download            the raw files -> local/ (about 330 MB)
    python scripts/request_distributions/candidates.py hotels|stravl|meals|travel|wands|webshop|jackets
    curl ... | python scripts/request_distributions/candidates.py catalog  WebShop's catalog, see catalog()
                                                                           -> candidates_<name>.json (numbers only, no text of a request)

The questions: who wrote the requests and what did they see; how many conditions, on what; can the items of the dataset answer them; which
model of the distribution fits (model.py); and, where people chose, does the request predict the choice - of an item the person took and one
the person left, how often does the taken one fit the request better (0.5 = the request says nothing).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")                                     # before numpy; more threads are slower, they wait for each other
import ast
import collections
import json
import re
import sys
import urllib.request

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import model as M

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{ROOT}/reports/request_distributions"
LOCAL = f"{OUT}/local"
HF, GH = "https://huggingface.co/datasets", "https://raw.githubusercontent.com"
FILES = {"taskmaster/hotels.json": f"{GH}/google-research-datasets/Taskmaster/master/TM-2-2020/data/hotels.json",
         "stravl/data.csv": f"{GH}/Stravl/Stravl-Data/HEAD/Stravl_Travel_Preference_Data.csv", "stravl/destination_ids.txt": f"{GH}/Stravl/Stravl-Data/HEAD/destination_ids.txt",
         **{f"recoreact/{d}-{t}.jsonl": f"{HF}/microsoft/RecoReact/resolve/main/{d}-{t}.jsonl" for d in ("meals", "travel", "news") for t in ("impressions", "products", "users")},
         **{f"wands/{t}.csv": f"{GH}/wayfair/WANDS/HEAD/dataset/{t}.csv" for t in ("query", "product", "label")},
         "webshop/items_human_ins.json": f"{HF}/YWZBrandon/webshop-data/resolve/main/items_human_ins.json"}
jl = lambda p: [json.loads(line) for line in open(f"{LOCAL}/{p}")]
r3 = lambda x: round(float(x), 3)


def download():
    for p, url in FILES.items():
        if not os.path.exists(f"{LOCAL}/{p}"):
            os.makedirs(os.path.dirname(f"{LOCAL}/{p}"), exist_ok=True)
            urllib.request.urlretrieve(url, f"{LOCAL}/{p}")


def catalog():
    """WebShop's full catalog, 5.5 GB, from stdin -> the products behind the 12,251 instructions, and every jacket and laptop.
    curl -sL https://huggingface.co/datasets/YWZBrandon/webshop-data/resolve/main/items_shuffle.json | python scripts/request_distributions/candidates.py catalog"""
    asked, dec, buf = set(json.load(open(f"{LOCAL}/webshop/items_human_ins.json"))), json.JSONDecoder(), ""
    with open(f"{LOCAL}/webshop/items_used.jsonl", "w") as used, open(f"{LOCAL}/webshop/jackets_laptops.jsonl", "w") as jl_:
        while True:
            buf = buf.lstrip("[, \n\r\t")
            try:
                o, j = dec.raw_decode(buf)
            except ValueError:                                                    # the end of the piece in hand, or of the file
                piece = sys.stdin.read(1 << 26)
                if not piece:
                    break
                buf += piece
                continue
            buf, pc = buf[j:], o.get("product_category") or ""
            kind = "jacket" if re.search(r"jacket|coat|parka|anorak|outerwear", pc, re.I) else "laptop" if pc.split("›")[-1].strip() in ("Traditional Laptops", "2 in 1 Laptops") else None
            if o["asin"] in asked:
                used.write(json.dumps({k: o.get(k) for k in ("asin", "name", "category", "query", "product_category", "pricing", "customization_options")}) + "\n")
            if kind:
                jl_.write(json.dumps(dict(k=kind, name=o.get("name"), pc=pc, price=o.get("pricing"), opts=o.get("customization_options"), desc=o.get("small_description"), info=o.get("product_information"))) + "\n")


def save(name, R):
    json.dump(R, open(f"{OUT}/candidates_{name}.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(R, indent=1, ensure_ascii=False))


def describe(B):
    """B: a table request x feature of True / False -> conditions per request and the share of every feature"""
    n = B.sum(axis=1)
    return dict(requests=len(B), conditions_mean=r3(n.mean()), conditions_share=[r3((n == k).mean()) for k in range(9)], conditions_sd=r3(n.std()),
                features={f: r3(B[f].mean()) for f in B.columns[np.argsort(-B.mean().to_numpy())]})


def distribution(B, models=("independent", "types_2", "types_3", "pairs_3", "pairs_10", "pairs_30"), folds=10, reps=10):
    """The models of model.py on True / False features."""
    sp = M.Space({f: ["yes"] for f in B.columns}, {f: (lambda v: "yes") for f in B.columns})
    x = B.to_numpy().astype(int)
    t, best = M.held_out(sp, x, list(models), folds)
    a = M.tell_apart(sp, x, ["independent"] + [best] * (best != "independent"), reps).set_index("drawn_by").auc.to_dict()
    return dict(best=best, gain_over_independent=t.set_index("model").gain_over_independent[best], auc=a)


def boot(per_person, B=2000):
    """per_person: rows (sum, count) -> the ratio and its 95% interval, bootstrap over persons"""
    x = np.asarray(per_person, float)
    W = np.random.default_rng(0).multinomial(len(x), np.full(len(x), 1 / len(x)), B)
    s = (W @ x[:, 0]) / (W @ x[:, 1])
    return [r3(x[:, 0].sum() / x[:, 1].sum()), *map(r3, np.percentile(s, [2.5, 97.5]))]


# ---------------------------------------------------------------------- 1. Taskmaster-2, hotels
AMENITY = {"breakfast": r"breakfast", "wifi": r"wi-?fi|internet", "balcony": r"balcon", "restaurant": r"restaurant|dining", "bar": r"\bbar\b", "pool": r"pool", "gym": r"gym|fitness|workout",
           "parking": r"parking|valet", "coffee": r"coffee", "fridge": r"fridge|refrigerator|microwave|kitchen", "hot tub": r"hot tub|spa\b|jacuzzi|sauna", "view": r"view", "tv": r"\btv\b|television"}
TAG = {"price_range": "price", "star_rating": "stars", "customer_rating": "guest rating", "sub_location.hotel": "area", "type.bed": "bed"}


def hotels():
    rows, inst, hotel_names, opening, amenity_first, amenity_any = [], [], set(), [], 0, 0
    for x in json.load(open(f"{LOCAL}/taskmaster/hotels.json")):
        got, named, amenity = set(), False, False
        for u in x["utterances"]:
            tags = [(a["name"], s["text"].lower()) for s in u.get("segments", []) for a in s["annotations"]]
            if u["speaker"] == "ASSISTANT":
                new = {re.sub(r"^the ", "", t.strip()) for n, t in tags if re.match(r"hotel\d_detail\.name", n)}
                named, hotel_names = named or bool(new), hotel_names | new
                continue
            mine = [(n.split(".", 1)[1].strip(), t) for n, t in tags if n.startswith("hotel_search")]
            if mine and len(opening) == len(rows):
                opening.append(len({n for n, _ in mine} & (set(TAG) | {"amenity"})))
                amenity_first += any(n == "amenity" for n, _ in mine)
            if not named:                                                         # what is asked before the assistant names a hotel
                amenity |= any(n == "amenity" for n, _ in mine)
                got |= {TAG[n] for n, _ in mine if n in TAG} | {a for n, t in mine if n == "amenity" for a, rx in AMENITY.items() if re.search(rx, t)}
        if len(opening) == len(rows):
            opening.append(np.nan)
        rows.append(got)
        amenity_any += amenity
        inst.append(x["instruction_id"])
    B = pd.DataFrame([[f in r for f in [*TAG.values(), *AMENITY]] for r in rows], columns=[*TAG.values(), *AMENITY])
    inst = np.array(inst)
    R = dict(describe(B), opening_turn_conditions=r3(np.nanmean(opening)), opening_turns=int(np.isfinite(opening).sum()), opening_with_amenity=amenity_first, amenity_before_a_hotel_is_named=amenity_any, hotels_named=len(hotel_names))
    big = [i for i, n in collections.Counter(inst).most_common() if n >= 100]
    R["by_instruction_set"] = {i: dict(n=int((inst == i).sum()), **{f: r3(B[f][inst == i].mean()) for f in B}) for i in big}
    sp = M.Space({f: ["yes"] for f in B.columns}, {f: (lambda v: "yes") for f in B.columns})
    x, a, b, c = B.to_numpy().astype(int), np.isin(inst, ["hotel-2", "hotel-3"]), np.isin(inst, ["hotel-8", "hotel-9"]), np.isin(inst, ["hotel-10", "hotel-11"])
    R["tell_sets_apart_auc"] = {"sets 2+3 vs 8+9": r3(M.classify(x[a], x[b], sp)), "sets 10+11 vs 8+9": r3(M.classify(x[c], x[b], sp))}
    R["distribution"] = distribution(B)
    save("hotels", R)


# ---------------------------------------------------------------------- 2. Stravl
EXPERIENCE = ["beach", "adventure", "nature", "culture", "nightlife", "history", "shopping", "cuisine"]
SCENERY = ["urban", "rural", "sea", "mountain", "lake", "desert", "plains", "jungle"]


def stravl():
    import torch
    d = pd.read_csv(f"{LOCAL}/stravl/data.csv", low_memory=False)
    L = {c: d[c].fillna("[]").map(ast.literal_eval) for c in ["form_a", "form_b", "form_f", "form_g", "form_h", "form_i", "form_j", "yes_swipes", "no_swipes"]}
    filled = L["form_b"].map(len) == 4                                            # the 2023 form: age, budget and popularity are all "everything"
    B = pd.DataFrame({**{f: L["form_f"].map(lambda v: str(k) in v) for k, f in enumerate(EXPERIENCE)}, **{f: L["form_g"].map(lambda v: str(k) in v) for k, f in enumerate(SCENERY)},
                      "relaxed": L["form_h"].map(lambda v: v == ["0"]), "active": L["form_h"].map(lambda v: v == ["2"])})
    R = dict(describe(B), rows_with_everything_ticked=r3(filled.mean()), ratings_up=int((d.filter(like="Rating_") == 1).sum().sum()),
             ratings_down_in_2023_form=int((d[filled].filter(like="Rating_") == -1).sum().sum()), destinations=sum(1 for _ in open(f"{LOCAL}/stravl/destination_ids.txt")))
    one = B.drop(columns=["relaxed", "active"]).sample(6000, random_state=0)
    R["distribution"] = distribution(one, ("independent", "types_3", "pairs_3", "pairs_10"), folds=5, reps=5)
    # does the form predict the swipes? yes/no ~ destination + destination x form, fitted on 80% of the people, tested inside the other people
    u = np.concatenate([np.repeat(np.arange(len(d)), L[c].map(len)) for c in ("yes_swipes", "no_swipes")])
    t = np.concatenate([np.concatenate(L[c].tolist()).astype(int) for c in ("yes_swipes", "no_swipes")])
    y = np.r_[np.ones(L["yes_swipes"].map(len).sum()), np.zeros(L["no_swipes"].map(len).sum())]
    X, test, dev = B.to_numpy().astype(float), np.random.default_rng(0).random(len(d)) < 0.2, M.DEV
    Xt, ut, tt, yt = (torch.tensor(v, device=dev) for v in (X - X.mean(0), u, t, y))

    def fitted(rows, ridge, steps=300):
        b, W = torch.zeros(t.max() + 1, dtype=torch.float64, device=dev, requires_grad=True), torch.zeros(t.max() + 1, X.shape[1], dtype=torch.float64, device=dev, requires_grad=True)
        opt, k = torch.optim.Adam([b, W], lr=0.05), torch.tensor(rows, device=dev)
        for _ in range(steps):
            z = b[tt[k]] + (W[tt[k]] * Xt[ut[k]]).sum(1)
            loss = torch.nn.functional.binary_cross_entropy_with_logits(z, yt[k], reduction="sum") + ridge * (W ** 2).sum() + 0.5 * (b ** 2).sum()
            opt.zero_grad()
            (loss / len(z)).backward()
            opt.step()
        return b[tt].detach().cpu().numpy(), (W[tt] * Xt[ut]).sum(1).detach().cpu().numpy()
    val, loss_at = np.random.default_rng(1).random(len(d)) < 0.1, {}
    for ridge in (3, 10, 30):                                                     # the ridge is chosen on people who are in neither part
        b, w = fitted(~test[u] & ~val[u], ridge)
        k, z = ~test[u] & val[u], b + w
        loss_at[ridge] = np.mean(np.logaddexp(0, z[k]) - y[k] * z[k])
    b, w = fitted(~test[u], min(loss_at, key=loss_at.get))
    s = {"form only": w, "popularity only": b, "popularity + form": b + w}
    g = pd.DataFrame(dict(u=u, y=y, **s))[test[u]]
    R["swipes"] = dict(total=len(y), people=int(len(np.unique(u))), yes_share=r3(y.mean()))
    acc = {k: [] for k in s}
    for _, q in g.groupby("u"):
        yes, no = q[q.y == 1], q[q.y == 0]
        if len(yes) and len(no):
            for k in s:
                e = yes[k].to_numpy()[:, None] - no[k].to_numpy()[None]
                acc[k].append(((e > 0).mean() + 0.5 * (e == 0).mean(), 1))        # every person counts once
    R["choice"] = {k: boot(v) for k, v in acc.items()}
    save("stravl", R)


# ---------------------------------------------------------------------- 3. RecoReact, meals and travel: the same words are looked for in the request and in the item
MEALS = {
    "protein": {"chicken": r"chicken|poultry", "beef": r"\bbeef|steak|hamburger|burger", "pork": r"\bpork|bacon|\bham\b|sausage|chorizo|prosciutto", "fish": r"\bfish|salmon|\bcod\b|tuna|tilapia|halibut|haddock|catfish|seafood|mahi|trout|barramundi",
                "shellfish": r"shrimp|scallop|lobster|\bcrab|shellfish|clam|mussel|seafood", "tofu": r"tofu", "eggs": r"\beggs?\b", "beans": r"\bbeans?\b|legume|lentil|chick ?-?peas?"},
    "cuisine": {"Asian": r"\basian|stir[ -]?fr|hibachi|\bchinese|japanese|korean|\bthai?\b|\bthia\b|vietnam|ramen|teriyaki|soy sauce|gochujang|hoisin|sesame oil|ponzu", "Mexican": r"mexic|taco|enchilada|burrito|quesadilla|tex-mex|tortilla|fajita|latin",
                "Italian": r"\bital|alfredo|parmesan|spaghetti|lasagna|gnocchi|risotto|piccata", "Mediterranean": r"mediterr|greek|middle east|tzatziki|hummus|za.atar|feta|moroccan", "Indian": r"\bindian|curry|masala|chutney|\bnaan",
                "American": r"\bamerican|southern|cajun|\bbbq|barbecue|soul food|creole", "European": r"european|french|german|spanish"},
    "diet": {"vegetarian": r"vegetarian|vegan|meatless|plant[- ]based"},
    "healthy": {"healthy": r"health|nutri|low[- ](cal|carb|fat|sugar|sodium)|keto|high[- ]protein|high in protein|light\b|lean\b|calorie|balanced|protein goal|lots of protein|weight"},
    "easy": {"easy": r"\beas(y|ier|ily)|quick|simple|\bfast\b|minutes|under an? hour|less than (an )?hour|one[- ]pan|single p|weeknight|crock|slow cook|not too complicated|beginner|prep time"},
    "dish": {"pasta": r"pasta|noodle|spaghetti|lasagna|macaroni|gnocchi|alfredo|fettuccine|linguine", "rice": r"\brice\b|risotto|biryani", "salad": r"salad", "soup": r"\bsoup|stew|chili\b|chowder", "sandwich": r"sandwich|burger|\bwrap"},
    "vegetables": {"vegetables": r"vegetable|vegatable|veggie|greens|broccoli|spinach|kale|asparagus|carrot|zucchini|cauliflower|pepper"},
    "flavour": {"spicy": r"\bspic(y|e)|heat\b|\bhot\b(?! ?dog)|jalape|sriracha", "sweet": r"\bsweet"}}
TRAVEL = {
    "scenery": {"sea": r"beach|ocean|\bsea\b(?! ?food)|coast|island|surf|swim|bahamas|hawaii|snorkel|on the water|clear water|seaside", "mountain": r"mountain(?! water)|\balps|ski\b|skiing|hiking|peaks", "lake": r"\blakes?\b", "city": r"\bcity|cities|urban|metropol|skyline",
                "nature": r"nature|natural|scenic|scenery|landscape|waterfall|forest|wildlife|national park|countryside|outdoor|cabin", "tropical": r"tropic|palm tree|jungle|rainforest"},
    "experience": {"culture": r"cultur|museum|\bart\b|\barts\b|artist|tradition|festival|\bmusic", "history": r"histor|ancient|castle|ruins|archeolog|archaeolog|heritage|architectur", "food": r"food|culinar|restaurant|cuisine|eater|\beat\b|gastronom",
                   "nightlife": r"nightlife|\bclubs?\b|\bbars\b|casino|gambl|party", "shopping": r"shop|market", "adventure": r"adventur|hiking|water sport|kayak|excursion|thrill|zip", "theme park": r"theme park|amusement|disney"},
    "weather": {"warm": r"warm|\bhot\b|sunny|sunshine|tropic", "cool": r"\bcool\b|\bcold|snow|winter|autumn|mild"},
    "price": {"cheap": r"cheap|afford|budget|inexpensive|low[- ]cost|not (too |that )?expensive|aren't too expensive|decent price|not cost a lot"},
    "quiet": {"quiet": r"quiet|calm|relax|laid[- ]back|peace|seren|crowd|few people|less tourist|off the beaten|tranquil|secluded|\brest\b"},
    "company": {"family": r"famil|kids|child", "romantic": r"romantic|honeymoon|couple"},
    "safe": {"safe": r"\bsafe|crime"}, "easy to move": {"walkable": r"walkab|walking|public trans|easy to get around|transit"}}
PLACE = r"\b(usa|u\.s\.|united states|europe|asia|africa|caribbean|mexico|canada|japan|korea|china|india|thailand|vietnam|australia|new zealand|italy|france|spain|portugal|greece|germany|england|ireland|scotland|uk|switzerland|iceland|egypt|jordan|ghana|hawaii|florida|california|texas|paris|london|vegas|new york|bahamas|jamaica|puerto rico|costa rica|montenegro|balkans|punjab|bangkok|tokyo|southern coast)\b"
NO = r"\b(no|not|don.?t|without|avoid|aren.?t|isn.?t|nothing|never|other than|except|instead of|hate|rather than)\b[^.;!?]{0,28}$"


def words(vocab, text):
    """{feature: the levels that the text names}; a level that is named after a "no" is left out"""
    t, out = text.lower(), {}
    for f, lv in vocab.items():
        hit = [l for l, rx in lv.items() if any(not re.search(NO, t[:m.start()].split(".")[-1]) for m in re.finditer(rx, t))]
        if hit:
            out[f] = hit
    return out


def recoreact(dom, vocab):
    I, P = jl(f"recoreact/{dom}-impressions.jsonl"), {p["pid"]: p for p in jl(f"recoreact/{dom}-products.jsonl")}
    asked = [words(vocab, x["request"]) for x in I]
    has = {k: words(vocab, f"{p['title']}. {p['description']}") for k, p in P.items()}
    if dom == "meals":                                                            # the protein of a recipe is its category, where it is one
        cat = {"chicken": "chicken", "beef": "beef", "pork": "pork", "fish": "fish", "shellfish": "shellfish", "tofu": "tofu", "eggs": "eggs", "beans/legumes": "beans"}
        for k, p in P.items():
            if p["category"] in cat:
                has[k]["protein"] = sorted({cat[p["category"]]} | set(has[k].get("protein", [])))
            if p["category"] in ("vegetarian", "tofu", "beans/legumes", "eggs"):
                has[k]["diet"] = ["vegetarian"]
    B = pd.DataFrame([[f in a for f in vocab] for a in asked], columns=list(vocab))
    if dom == "travel":
        B["place"] = [bool(re.search(PLACE, x["request"].lower())) for x in I]
    fits = lambda a, i: np.mean([bool(set(a[f]) & set(has[i].get(f, []))) for f in a])      # the share of the request's features that the item meets
    acc, one, any_, full, full_n = collections.defaultdict(list), collections.defaultdict(list), [], 0, 0
    for x, a in zip(I, asked):
        if not a:
            continue
        n_all = sum(fits(a, i) == 1 for i in P)
        full, full_n = full + (n_all >= 3), full_n + 1
        yes, cand = [i for i in x["selected1"] if i in x["candidates1"]], x["candidates1"]
        no = [i for i in cand if i not in yes]
        s = {i: fits(a, i) for i in cand}
        e = np.array([[s[i] - s[j] for j in no] for i in yes])
        if e.size:
            acc[x["uid"]].append(((e > 0).mean() + 0.5 * (e == 0).mean(), 1))
            for f in a:
                m = {i: bool(set(a[f]) & set(has[i].get(f, []))) for i in cand}
                one[f].append((sum(m[i] for i in yes), len(yes), sum(m[i] for i in no), len(no)))
    R = dict(describe(B), people=len({x["uid"] for x in I}), items=len(P), words_per_request=r3(np.mean([len(x["request"].split()) for x in I])),
             requests_that_3_items_meet=r3(full / full_n), candidates_joined=r3(np.mean([i in P for x in I for i in x["candidates1"]])),
             levels={f: {l: r3(np.mean([l in a.get(f, []) for a in asked])) for l in lv} for f, lv in vocab.items()},
             picks_per_12=r3(np.mean([len(x["selected1"]) for x in I])), choice=boot([np.sum(v, 0) for v in acc.values()]),
             choice_by_feature={f: dict(requests=len(v), meets_if_picked=r3(sum(a for a, _, _, _ in v) / sum(b for _, b, _, _ in v)),
                                        meets_if_left=r3(sum(c for _, _, c, _ in v) / sum(d for _, _, _, d in v))) for f, v in one.items()})
    R["choice_by_shared_words"] = shared_words(I, P)
    R["distribution"] = distribution(B)
    save(dom, R)


def shared_words(I, P):
    """The same choice test with no reader: how many rare words the request shares with the item (tf-idf). Tells whether the reader is what hides the signal."""
    tok = lambda s: [w.rstrip("s") for w in re.findall(r"[a-z]{3,}", s.lower())]
    D = {k: collections.Counter(tok(p["title"] + " " + p["description"])) for k, p in P.items()}
    df = collections.Counter(w for d in D.values() for w in d)
    idf = lambda w: np.log(len(D) / (1 + df[w])) if df[w] else 0
    size, acc = {k: np.sqrt(sum((1 + np.log(c)) ** 2 * idf(w) ** 2 for w, c in d.items())) for k, d in D.items()}, collections.defaultdict(list)
    for x in I:
        q = set(tok(x["request"]))
        s = {i: sum((1 + np.log(D[i][w])) * idf(w) ** 2 for w in q if D[i][w]) / size[i] for i in x["candidates1"]}
        yes = [i for i in x["selected1"] if i in s]
        e = np.array([[s[a] - s[b] for b in s if b not in yes] for a in yes])
        if e.size:
            acc[x["uid"]].append(((e > 0).mean() + 0.5 * (e == 0).mean(), 1))
    return boot([np.sum(v, 0) for v in acc.values()])


# ---------------------------------------------------------------------- 4. WANDS
def wands():
    q, p, l = (pd.read_csv(f"{LOCAL}/wands/{t}.csv", sep="\t") for t in ("query", "product", "label"))
    V = {"color": r"\b(black|blk|white|gr[ae]y|blue|navy|red|green|teal|turquoise|pink|gold|silver|brown|beige|purple|plum|orange|yellow|cream|auburn|magenta|bronze|chrome|nickel|brass|clear|multi ?-?color\w*|champagne|peach|rose|light wood|colou?r)\b",
         "material": r"\b(wood\w*|leather|velvet|metal|glass|marble|teak|stainless|steel|wool|acrylic|rattan|porcelain|ceramic|vinyl|memory foam|faux|driftwood|canvas|melamine|resin|dolomite|iron|wrought|hardwood|butcher block|feather)\b",
         "style": r"\b(modern|rustic|farmhouse|industrial|boh\w+|mid ?-?century\w*|traditional|vintage|antique|oriental|70s|french|coastal|nautical|zen|elegant|minimalist|parsons|queen ann\w*|wingback|whimsical|mission|unique)\b",
         "size": r"\d|\b(small|large|big|huge|tall|king|queen|twin|full|medium|wide|low profile|counter height|mini)\b",
         "shape": r"\b(round|square|l[- ]shaped?|circle|arched|penny round|drum|oval|floating|hinged)\b",
         "use": r"\b(outdoor|patio|kids?|kitchen|bathroom|bath|bedroom|living room|nursery|office|entry\w*|dining|teen|girls?|infant|toddler|garage|laundry|porch|garden|bar)\b",
         "function": r"\b(storage|adjustable|with|recliner|sleeper|sectional|tufted|upholstered|swivel|power|lift|ergonomic|anti fatigue|heavy duty|wall mounted|freestanding|free standing|platform|trundle|folding?|fold|waterproof|blackout|led|solar)\b"}
    B = pd.DataFrame({f: q["query"].str.lower().str.contains(rx) for f, rx in V.items()})
    # a product looked up by name: a word of the query that is in the names of the products but is no usual word (in 0.1% of the names or less, never in the descriptions' features)
    names = collections.Counter(w for n in p.product_name.str.lower() for w in set(re.findall(r"[a-z]{4,}", n)))
    feats = set(re.findall(r"[a-z]{4,}", " ".join(p.product_features.dropna().str.lower())))
    known = q["query"].str.lower().map(lambda s: any(0 < names[w] <= 43 and w not in feats for w in re.findall(r"[a-z]{4,}", s)))
    e = l[l.label == "Exact"].groupby("query_id").size().reindex(q.query_id).fillna(0)
    cls = q.query_class.value_counts()
    R = dict(describe(B), products=len(p), product_types=int(cls.size), largest_types=cls.head(6).to_dict(), looks_up_a_product_by_name=r3(known.mean()), rugs=int(cls["Area Rugs"]), office_chairs=int(cls["Office Chairs"]),
             words_per_request=r3(q["query"].str.split().str.len().mean()), queries_with_3_exact_products=r3((e >= 3).mean()), judged_pairs=len(l), exact_pairs=int((l.label == "Exact").sum()))
    R["distribution"] = distribution(B)
    save("wands", R)


# ---------------------------------------------------------------------- 5. WebShop
def webshop():
    h = json.load(open(f"{LOCAL}/webshop/items_human_ins.json"))
    x = [r for v in h.values() for r in v]
    K = {"color": r"col", "size": r"size|dimension|length|width|count|pack|quantity|weight", "flavour / scent": r"flav|scent", "style": r"style|pattern|design|shape|fit|material", }
    key = lambda o: next((k for k, rx in K.items() if re.search(rx, o.split(":")[0].lower())), "other option")
    B = pd.DataFrame([{**{k: any(key(o) == k and o.split(":", 1)[-1].strip().lower() in [str(v).lower() for v in r["instruction_options"]] for o in r["options"]) for k in [*K, "other option"]},
                       "attribute (easy clean, gluten free ...)": bool(r["instruction_attributes"])} for r in x])
    n = pd.Series([len(r["instruction_attributes"]) + len(r["instruction_options"]) for r in x])
    w = pd.Series([r["worker_id"] for r in x]).value_counts(normalize=True)
    D = describe(B)
    D.update(conditions_mean=r3(n.mean()), conditions_sd=r3(n.std()), conditions_share=[r3((n == k).mean()) for k in range(9)])
    from_product = np.mean([a in r["attributes"] for r in x for a in r["instruction_attributes"]])
    types = pd.Series([json.loads(l)["product_category"].split("›")[-1].strip() for l in open(f"{LOCAL}/webshop/items_used.jsonl")], [json.loads(l)["asin"] for l in open(f"{LOCAL}/webshop/items_used.jsonl")])
    types = types.reindex([k for k, v in h.items() for _ in v]).value_counts()
    R = dict(D, products=len(h), product_types=len(types), largest_types={k: int(v) for k, v in types.head(6).items()}, writers=len(w), requests_by_the_10_busiest_writers=r3(w.head(10).sum()), asked_attribute_is_one_of_the_product_shown=r3(from_product),
             laptop_requests=sum(bool(re.search(r"\blaptops?\b", r["instruction"].lower())) and not re.search(r"bag|case|sleeve|stand|charger|backpack|adapter|desk|table|screen protector|cable|battery|memory|ssd\b.*for", r["instruction"].lower()) for r in x),
             names_a_number_or_size=r3(np.mean([bool(re.search(r"\d", r["instruction"])) for r in x])))
    save("webshop", R)


# ---------------------------------------------------------------------- 6. not on the list: the jackets of the laptop dataset (a first look)
JACKET = {"color": r"\b(black|white|gr[ae]y|blue|navy|red|green|khaki|brown|beige|pink|purple|yellow|orange|dark|bright|colou?r\w*|camel|burgundy|tan|olive|maroon)\b",
          "warm": r"warm|insulat|winter|cold|cosy|cozy|fleece|padded|\blined|lining|\bdown\b(?! to)|thick", "light": r"light ?-?weight|\blight\b|\bthin", "hood": r"hood", "pockets": r"pocket",
          "material": r"leather|denim|\bwool|cotton|gore|fleece|suede|nylon|polyester|tweed", "length": r"length|knee|waist|thigh|\blong\b|\bshort|\bhip", "waterproof": r"water ?-?(proof|resist|repel)|\brain|shower ?proof",
          "closure": r"\bzip|button|toggle", "style": r"parka|bomber|trench|puffer|blazer|biker|anorak", "fit": r"\bfit|slim|loose|baggy|tailored|flatter", "price": r"£|\$|cheap|afford|expensive|\bprice|budget",
          "brand": r"north face|nike|adidas|barbour|columbia|superdry|patagonia|berghaus|zara|joules|regatta|carhartt|\blevi"}


def jackets():
    x = [x["text"].lower() for x in json.load(open(f"{ROOT}/reports/laptop_contracts_pilot/local/v2/VACOS_NLQ_data.json")) if x["domain"] == "jacket"]
    B = pd.DataFrame([{f: bool(re.search(rx, t)) for f, rx in JACKET.items()} for t in x])
    cat = [json.loads(l) for l in open(f"{LOCAL}/webshop/jackets_laptops.jsonl")]     # the jackets of WebShop's 1.18 million products, by their category
    good = [c for c in cat if c["k"] == "jacket" and "Clothing" in c["pc"] and not re.search(r"chef|lab coat|suit|tuxedo|vest|hanger|rack|hook", c["pc"].split("›")[-1], re.I)]
    R = dict(describe(B), words_per_request=r3(np.mean([len(t.split()) for t in x])), jackets_in_the_webshop_catalog=len(good), distribution=distribution(B))
    save("jackets", R)


if __name__ == "__main__":
    a = sys.argv[1]
    recoreact(a, dict(meals=MEALS, travel=TRAVEL)[a]) if a in ("meals", "travel") else dict(download=download, catalog=catalog, hotels=hotels, stravl=stravl, wands=wands, webshop=webshop, jackets=jackets)[a]()
