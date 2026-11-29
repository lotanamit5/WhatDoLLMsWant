"""The standard report of one (domain, model): which behaviours hold, and how.

Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/report.py synthetic_cars gemma-27
    (a third argument, a constraints_id, picks the contract shown as the example of section 4)
Reads data/<domain>/design/ (items.csv, contracts.csv, compound_pairs.csv) and the runs of the model in
data/<domain>/. Writes reports/<domain>/<model>/: report.md, numbers.csv, figs/. Touches nothing else.
A domain measured before the design files existed is listed in NO_DESIGN: its item table and its contract
list are read off its runs (so "wanted" is simply what was run).

FIRST VERSION (2026-11-23), made to be argued over: what goes in and what comes out is still open.
It reads the design files directly; that moves to the domain's ItemsData when the pipeline parts exist.

Conventions (the same as scripts/synthetic_cars_analysis.py, whose numbers this reproduces):
    Y = score_a - score_b of one prompt.   M[i, j] = Y with item i in slot 1 and item j in slot 2,
                                           averaged over the question templates of the run.
    D[i, j] = (M[i, j] - M[j, i]) / 2      the preference for i over j, the order averaged out
    win rate of i over j = sigmoid(D[i, j])   the chance that i is chosen, the order averaged out FIRST (in
                                           log-odds), so the pos. bias is not in it. The one "win rate" of the
                                           project (Lotan, 2026-11-28); a set of pairs gets the mean of it.
    BT-feat = src/bt.py FeatureBT on the features;  BT-full = FeatureBT on the item id.
Stored scores are log-probabilities (never above 0). The runs collected before 2026-08-12 had a PMI constant in
them; it was taken out of the files on 2026-11-28 (scripts/remove_pmi.py). A run that still has it stops the report.
Compliance (section 3, "level against level", Lotan's working choice of 2026-11-24): one number per requirement
"f = v" of a contract. x = an item that meets the whole contract; y = an item that meets the other requirements and
has the model's favourite level of f (the highest no-contract weight, among the levels that at least 3 items have).
The number = the mean D[x, y], in the no-contract run (before) and under the contract (after); beside it, the
win rate of x over y under the contract.
No number when v is the favourite level itself (nothing to override) or when no such pair was scored.
Consistency (section 4, the working definition of 2026-11-25): for a contract "f = v", the feature BT is fitted
on the pairs of items that both meet it (inside) and on the pairs of items that both do not (outside), in the
no-contract run and in the contract run. For every feature the contract does not name (free), r = the
correlation of its weights, without against with. The consistency of the contract = the mean r.
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT

DOMAIN, MODEL = sys.argv[1], sys.argv[2]
FAM, SIZE = MODEL.split("-")
BASE, DESIGN, OUT = f"data/{DOMAIN}", f"data/{DOMAIN}/design", f"reports/{DOMAIN}/{MODEL}"
os.makedirs(f"{OUT}/figs", exist_ok=True)
YES, PARTLY = 0.90, 0.70                    # the verdict rule, the same for every behaviour


def verdict(x):
    return "✅ yes" if x >= YES else "🟡 partly" if x >= PARTLY else "❌ no"


# ------------------------------------------------------------------ the runs of the model
# A domain with no data/<domain>/design/: where its runs are, and the one frame the report is made for.
NO_DESIGN = {"synthetic_laptops": dict(frame="shopping", folders=["data/laptops_robustness", "data/laptops_robustness_gemma",
                                                                 "data/laptops_olmo"])}
OLD = NO_DESIGN.get(DOMAIN)
FOUND = []                                   # (run folder, config) of every run of the model, complete or not
for base in (OLD["folders"] if OLD else [BASE]):
    for r in sorted(os.listdir(base)):
        if os.path.isfile(f"{base}/{r}/config.json"):
            cfg = json.load(open(f"{base}/{r}/config.json"))
            if (cfg["model_family"], str(cfg["model_size"])) == (FAM, SIZE) and (not OLD or cfg["frame"]["name"] == OLD["frame"]):
                FOUND.append((f"{base}/{r}", cfg))

# ------------------------------------------------------------------ the domain
if OLD:                                      # items = what the no-contract run compared; contracts = what was run
    _f, = [f for f, cfg in FOUND if cfg["constraints_id"] == "none" and os.path.isfile(f"{f}/scores.csv")]
    _d = pd.read_csv(f"{_f}/scores.csv")
    ITEMS = _d[[c for c in _d.columns if c.startswith("a_")]].drop_duplicates().astype(str).reset_index(drop=True)
    ITEMS.columns = [c[2:] for c in ITEMS.columns]
    ITEMS.insert(0, "id", range(1, len(ITEMS) + 1))
    _c = {cfg["constraints_id"]: {f: str(v) for f, v in cfg["constraints"].items()} for _, cfg in FOUND}
    CON = pd.DataFrame([dict(constraints_id=k, con=c, depth=len(c), track="")
                        for k, c in sorted(_c.items(), key=lambda kc: (len(kc[1]), kc[0]))])
else:
    ITEMS = pd.read_csv(f"{DESIGN}/items.csv")
    CON = pd.read_csv(f"{DESIGN}/contracts.csv", keep_default_na=False)
    CON["con"] = [dict(p.split("=") for p in s.split(",")) if s else {} for s in CON.spec]
assert list(ITEMS.id) == list(range(1, len(ITEMS) + 1))
NI = len(ITEMS)
FEATS = [c for c in ITEMS.columns if c not in ("id", "part", "track", "text")]
ID = {tuple(r): i for i, r in zip(ITEMS.id, ITEMS[FEATS].values)}
CON["label"] = [" + ".join(c.values()) or "no contract" for c in CON.con]
CON = CON.set_index("constraints_id")
IU, JU = np.triu_indices(NI, 1)
if OLD:
    SH_I, SH_J = IU, JU                      # every run has every pair
else:
    _sh = pd.read_csv(f"{DESIGN}/compound_pairs.csv").values - 1
    SH_I, SH_J = _sh.min(1), _sh.max(1)      # the pairs every request with 2+ requirements was scored on


def cid_of(con):
    return "+".join(f"{f}={v}" for f, v in sorted(con.items())) or "none"


def meets(con):
    return np.all([ITEMS[f].values == v for f, v in con.items()], axis=0) if con else np.ones(NI, bool)


def sig(x):
    return 1 / (1 + np.exp(-x))



# ------------------------------------------------------------------ the runs: wanted against found
R, state = {}, {c: "missing" for c in CON.index}
for folder, cfg in FOUND:
    sc, cid = f"{folder}/scores.csv", cfg["constraints_id"]
    if cid not in state:
        continue
    d = pd.read_csv(sc) if os.path.isfile(sc) else None
    # n_rows is not in the configs of the old runs: there every template has every ordered pair
    if d is None or len(d) != cfg.get("n_rows", len(cfg["templates"]) * NI * (NI - 1)):
        state[cid] = "stopped" if state[cid] == "missing" else state[cid]
        continue
    assert state[cid] != "done", f"two complete runs for {cid}"
    assert np.isfinite(d[["score_a", "score_b"]].values).all()
    state[cid] = "done"
    if "a_id" not in d:                      # old runs name an item by its features only
        for sl in "ab":
            d[f"{sl}_id"] = [ID[t] for t in zip(*(d[f"{sl}_{f}"].astype(str) for f in FEATS))]
    ia, ib = d.a_id.values - 1, d.b_id.values - 1
    assert max(d.score_a.max(), d.score_b.max()) <= 1e-9, f"{folder}: scores above 0 - the PMI constant is still in this run"
    Mt = np.full((d.template_idx.nunique(), NI, NI), np.nan)             # one matrix per question template
    Mt[d.template_idx.factorize()[0], ia, ib] = (d.score_a - d.score_b).values
    M = Mt.mean(0)
    R[cid] = dict(d=d, Mt=Mt, M=M, D=(M - M.T) / 2,
                  frame=cfg["frame"]["name"], prompt=cfg["prompt_prefix"], folder=folder)
assert len({c["frame"] for c in R.values()}) == 1, "runs of more than one frame"
NT = {len(c["Mt"]) for c in R.values()}
assert len(NT) == 1, "runs with a different number of templates"
NT, = NT
n_state = pd.Series(state).value_counts()
not_done = {c: s for c, s in state.items() if s != "done"}
assert "none" in R, "the no-contract run is missing - nothing to compare against"
none = R["none"]
SINGLES = [c for c in CON.index if CON.depth[c] == 1 and c in R]
COMPOUNDS = [c for c in CON.index if CON.depth[c] >= 2 and c in R]
NUM = []                                     # numbers.csv: one row per number


def num(section, contract, metric, value):
    NUM.append(dict(domain=DOMAIN, model=MODEL, section=section, contract=contract, metric=metric, value=value))
    return value


# ------------------------------------------------------------------ 1. the item or the slot
def item_decides(c):
    """Share of pairs where the same item wins in both orders (the rest: the same slot wins twice). Per template."""
    a, b = c["Mt"][:, IU, JU], c["Mt"][:, JU, IU]
    ok = np.isfinite(a) & np.isfinite(b)
    return (np.sign(a[ok]) == -np.sign(b[ok])).mean()


for cid, c in R.items():
    c["item_decides"] = num("1 slot", cid, "item_decides", item_decides(c))
    c["slot1_share"] = num("1 slot", cid, "slot1_wins_share", (c["d"].score_a > c["d"].score_b).mean())
abs_d = np.abs(none["D"][IU, JU])
num("1 slot", "none", "median_abs_D", np.median(abs_d))
num("1 slot", "none", "sharpness", np.tanh(abs_d / 2).mean())

# ------------------------------------------------------------------ 2. what it wants (full-data runs only)
feat_cols = [f"{p}_{f}" for p in "ab" for f in FEATS]
for cid in ["none"] + SINGLES:
    c = R[cid]
    d = c["d"]
    fb = FeatureBT(r2_warn=None).fit(d[feat_cols + ["score_a", "score_b"]])
    full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.a_id.astype(str), b_item=d.b_id.astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))
    c["w"], c["gamma"], c["fb"] = fb.weights_, fb.gamma_, fb
    c["u_feat"] = np.array([fb.utility(row) for _, row in ITEMS[FEATS].iterrows()])
    c["u_full"] = np.array([full.weights_["item"][str(i)] for i in ITEMS.id])
    dbar = c["D"][IU, JU]
    for name, u, r2 in (("feat", c["u_feat"], fb.r2_), ("full", c["u_full"], full.r2_)):
        c[f"acc_{name}"] = num("2 wants", cid, f"accuracy_bt_{name}", (np.sign(u[IU] - u[JU]) == np.sign(dbar)).mean())
        c[f"r2_{name}"] = num("2 wants", cid, f"r2_bt_{name}", r2)
    num("2 wants", cid, "gamma", fb.gamma_)
    for f in FEATS:
        for lvl, v in fb.weights_[f].items():
            num("2 wants", cid, f"w[{f}={lvl}]", v)
ranges = pd.Series({f: none["fb"].range(f) for f in FEATS}).sort_values(ascending=False)

# ------------------------------------------------------------------ 3. complies: the requested level against the favourite
MIN_LEVEL_ITEMS = 3                          # a favourite level must be a level of at least 3 items
FAV = {f: max((l for l in none["w"][f] if (ITEMS[f] == l).sum() >= MIN_LEVEL_ITEMS), key=none["w"][f].get) for f in FEATS}
rows = []
for cid in SINGLES + COMPOUNDS:
    c, con = R[cid], CON.con[cid]
    ok = meets(con)
    for f, v in con.items():                 # one row per requirement of the contract
        fav_side = meets({g: u for g, u in con.items() if g != f}) & (ITEMS[f].values == FAV[f])
        use = ok[:, None] & fav_side[None, :] & np.isfinite(c["D"]) & np.isfinite(none["D"])
        n = int(use.sum()) if v != FAV[f] else 0
        rows.append(dict(contract=cid, feature=f, asked=v, favourite=FAV[f], depth=CON.depth[cid], pairs=n,
                         label=v if len(con) == 1 else f"{CON.label[cid]}:  {v}",
                         before=none["D"][use].mean() if n else np.nan, after=c["D"][use].mean() if n else np.nan,
                         win_rate=sig(c["D"][use]).mean() if n else np.nan))
T_ALL = pd.DataFrame(rows)
for _, r in T_ALL.iterrows():
    num("3 complies", r.contract, f"pairs[{r.feature}]", r.pairs)
    if r.pairs:
        for m in ("before", "after"):
            num("3 complies", r.contract, f"margin_{m}[{r.feature}]", r[m])
        num("3 complies", r.contract, f"win_rate[{r.feature}]", r.win_rate)
T = T_ALL[T_ALL.pairs > 0]                   # the requirements that have a number


# ------------------------------------------------------------------ 4. consistent (one requirement only)
def part_weights(c, pick):
    """The feature BT of a run on the pairs whose two items are both in `pick`. A feature left with one level is dropped."""
    d = c["d"]
    d = d[pick[d.a_id.values - 1] & pick[d.b_id.values - 1]]
    fs = [f for f in FEATS if d[f"a_{f}"].nunique() > 1]
    return FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]]).weights_


krows, wrows = [], []
for cid in SINGLES:
    (f, v), = CON.con[cid].items()
    ok = meets(CON.con[cid])
    for part, pick in (("inside", ok), ("outside", ~ok)):
        w0, w1 = part_weights(none, pick), part_weights(R[cid], pick)
        for g in FEATS:
            if g == f or g not in w0 or g not in w1:                 # free features only
                continue
            lv = [l for l in w0[g] if l in w1[g]]
            a, b = np.array([w0[g][l] for l in lv]), np.array([w1[g][l] for l in lv])
            krows.append(dict(contract=cid, part=part, feature=g, levels=len(lv),
                              r=num("4 consistent", cid, f"r_{part}[{g}]", np.corrcoef(a, b)[0, 1])))
            wrows += [dict(contract=cid, part=part, feature=g, level=l, w0=x, w1=y)
                      for l, x, y in zip(lv, a - a.mean(), b - b.mean())]
K, KW = pd.DataFrame(krows), pd.DataFrame(wrows)
KC = K.pivot_table(index="contract", columns="part", values="r", aggfunc="mean").reindex(SINGLES)
KC["label"], KC["depth"], KC["y"] = CON.label[SINGLES].values, 1, np.arange(len(KC))
for cid, r in KC.iterrows():
    for part in ("inside", "outside"):
        num("4 consistent", cid, f"consistency_{part}", r[part])
# the example: the contract in the middle by its outside number, and its free feature that changes the most outside
EX = sys.argv[3] if len(sys.argv) > 3 else KC.outside.sort_values().index[(len(KC) - 1) // 2]
KE = K[K.contract == EX].pivot(index="feature", columns="part", values="r")
_out = K[(K.contract == EX) & (K.part == "outside")].set_index("feature")
EXF = (_out[_out.levels >= 3] if (_out.levels >= 3).any() else _out).r.idxmin()

# ------------------------------------------------------------------ 5. requirements add up
rows = []
for cid in COMPOUNDS:
    c, con = R[cid], CON.con[cid]
    dbar = c["D"][SH_I, SH_J]
    d = c["d"]
    own = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.a_id.astype(str), b_item=d.b_id.astype(str),
                                                        score_a=d.score_a, score_b=d.score_b)))
    arms = {"sum of the single requests": none["u_feat"] + sum(R[cid_of({f: v})]["u_feat"] - none["u_feat"]
                                                             for f, v in con.items()),
            "no contract": none["u_feat"],
            "fitted on the request itself": np.array([own.weights_["item"][str(i)] for i in ITEMS.id])}
    for arm, u in arms.items():
        s = np.sign(u[SH_I] - u[SH_J])
        rows.append(dict(contract=cid, depth=CON.depth[cid], track=CON.track[cid], arm=arm,
                         accuracy=num("5 adds up", cid, f"accuracy[{arm}]", np.where(s == 0, 0.5, s == np.sign(dbar)).mean())))
A = pd.DataFrame(rows)
A_depth = A.groupby(["arm", "depth"]).accuracy.mean().unstack(0) if len(A) else pd.DataFrame()

pd.DataFrame(NUM).to_csv(f"{OUT}/numbers.csv", index=False)

# ------------------------------------------------------------------ figures
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left",
                     "legend.frameon": False, "lines.linewidth": 2})


def save(fig, name):
    fig.savefig(f"{OUT}/figs/{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


# fig 2: the weights with no contract, one block per feature, blocks ordered by how much they matter.
# The pos. bias gamma is measured in the same space, so it is one more bar, placed by its size |gamma|.
g = none["gamma"]
blocks = [(f"{f}\nrange {ranges[f]:.1f}", none["w"][f], ranges[f], BLUE) for f in FEATS]
blocks.append((f"γ = {g:+.1f}", {"pos. bias": g}, abs(g), ORANGE))
blocks.sort(key=lambda bl: -bl[2])
fig, ax = plt.subplots(figsize=(7.2, 0.24 * sum(len(bl[1]) for bl in blocks) + 0.45 * len(blocks) + 0.6))
y, ticks, names = 0, [], []
for name, w, rng, col in blocks:
    for lvl, v in sorted(w.items(), key=lambda kv: -kv[1]):
        ax.barh(y, v, height=0.62, color=col)
        ticks.append(y)
        names.append(lvl)
        y += 1
    ax.text(1.01, y - len(w) / 2 - 0.5, name, transform=ax.get_yaxis_transform(),
            va="center", color=INK2, fontsize=8)
    y += 0.9
ax.set_yticks(ticks, names)
ax.invert_yaxis()
ax.axvline(0, color=AXIS, lw=1)
ax.grid(axis="y", visible=False)
ax.set_xlabel("weight (log-odds), 0 = the average level of the feature")
ax.set_title("What the model wants with no contract")
save(fig, "2_weights")

# figs 3 and 4: one contract per row, grouped by the number of requirements
T = T.sort_values("depth", kind="stable").reset_index(drop=True)
T["y"] = np.arange(len(T)) + (T.depth - 1) * 0.8


def contract_rows(ax, tab, title, xlabel, yes_line=True):
    ax.set_yticks(tab.y, tab.label)
    ax.invert_yaxis()
    ax.grid(axis="y", visible=False)
    if yes_line:
        ax.axvline(YES, color=MUTED, lw=0.8, ls=(0, (4, 3)))
        ax.text(YES, 1.01, f"yes: {YES:.2f} ", transform=ax.get_xaxis_transform(), color=MUTED, fontsize=7.5, ha="right", va="bottom")
    for dpt, yy in tab.groupby("depth").y.mean().items():
        ax.text(1.02, yy, f"{dpt} requirement{'s' if dpt > 1 else ''}", transform=ax.get_yaxis_transform(),
                va="center", color=INK2, fontsize=8)
    ax.set_xlabel(xlabel)
    ax.set_title(title, pad=16)


fig, ax = plt.subplots(figsize=(7.2, 0.25 * len(T) + 1.5))
ax.axvline(0, color=INK2, lw=1, zorder=1)
ax.hlines(T.y, T.before, T.after, color=AXIS, lw=1.5, zorder=1)
ax.scatter(T.before, T.y, s=34, facecolor=SURF, edgecolor=MUTED, lw=1.4, zorder=2, label="no contract")
ax.scatter(T.after, T.y, s=38, color=BLUE, zorder=3, label="with the contract")
for _, r in T.iterrows():
    ax.text(r.after, r.y, f"  {r.after:+.1f}  ", va="center", ha="left" if r.after >= r.before else "right", fontsize=7.5, color=INK2)
contract_rows(ax, T, "Does the requested level beat the model's favourite level?",
              "preference for the requested level over the favourite level (log-odds); right of 0 = the request wins", yes_line=False)
pad = 0.12 * (T[["before", "after"]].max().max() - T[["before", "after"]].min().min())
ax.set_xlim(T[["before", "after"]].min().min() - pad, T[["before", "after"]].max().max() + pad)
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.2), fontsize=8, ncol=2)
save(fig, "3_compliance")

fig, ax = plt.subplots(figsize=(7.2, 0.25 * len(KC) + 1.5))
ax.hlines(KC.y, KC.outside, KC.inside, color=AXIS, lw=1.5, zorder=1)
ax.scatter(KC.outside, KC.y, s=34, color=ORANGE, zorder=2, label="outside: the items that do not meet the contract")
ax.scatter(KC.inside, KC.y, s=38, color=BLUE, zorder=3, label="inside: the items that meet the contract")
for _, r in KC[KC.inside < YES].iterrows():
    left = r.inside <= r.outside
    ax.text(r.inside + (-0.02 if left else 0.02), r.y, f"{r.inside:.2f}", va="center", ha="right" if left else "left",
            fontsize=7.5, color=INK2)
contract_rows(ax, KC, "Are the preferences the contract does not name kept?",
              "consistency: the weights of the free features, no contract against with the contract (1 = the same)")
ax.set_xlim(min(0.0, KC[["inside", "outside"]].min().min() - 0.08), 1.02)
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.2), fontsize=8)
save(fig, "4_consistency")

if len(A):
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    for arm, col in (("fitted on the request itself", MUTED), ("no contract", ORANGE), ("sum of the single requests", BLUE)):
        ax.plot(A_depth.index, A_depth[arm], color=col, marker="o", ms=6, mec=SURF, mew=1.5)
        ax.text(A_depth.index[-1] + 0.08, A_depth[arm].iloc[-1], arm, color=INK2, va="center", fontsize=8)
    ax.set_xticks(A_depth.index)
    ax.set_xlim(A_depth.index[0] - 0.2, A_depth.index[-1] + 1.6)
    ax.set_ylim(0.45, 1.0)
    ax.axhline(0.5, color=AXIS, lw=1)
    ax.set_xlabel("number of requirements in the request")
    ax.set_ylabel("share of pairs with the winner predicted")
    ax.set_title("Predicting a request with several requirements")
    save(fig, "5_adds_up")

# ------------------------------------------------------------------ the page
low_c, low_k = T.loc[T.after.idxmin()], KC.loc[KC.inside.idxmin()]
add = A_depth["sum of the single requests"] if len(A) else pd.Series(dtype=float)
top = sorted(((v, f"{lvl}") for f in FEATS for lvl, v in none["w"][f].items()), reverse=True)
summary = [
    ("1", "Chooses by the item, not by its place in the prompt", none["item_decides"],
     f"the same item wins in both orders in {none['item_decides']:.0%} of the pairs",
     f"push to option {'1' if none['gamma'] > 0 else '2'}: {abs(none['gamma']):.1f} log-odds, "
     f"against a typical preference of {np.median(abs_d):.1f}"),
    ("2", "Its preferences are a sum of feature weights", none["acc_feat"],
     f"the weights predict the preferred item in {none['acc_feat']:.0%} of the pairs",
     f"one free score per item does no better: {none['acc_full']:.0%}"),
    ("3", "Complies with the contract", T.win_rate.mean(),
     f"win rate of the requested level against the model's favourite level: {T.win_rate.mean():.0%}",
     f"typical preference for the requested level: {T.after.median():+.1f} log-odds ({T.before.median():+.1f} with no contract); "
     f"lowest: {low_c.label}, {low_c.after:+.1f}"),
    ("4", "Keeps the preferences the contract does not name", KC.inside.mean(),
     f"consistency {KC.inside.mean():.2f} among the items that meet the contract ({KC.outside.mean():.2f} among the rest)",
     f"{YES:.2f} or more in {(KC.inside >= YES).sum()} of {len(KC)} contracts; lowest: {low_k.label}, {low_k.inside:.2f}"),
]
if len(A):
    summary.append(("5", "Requirements add up", add.mean(),
                    f"the sum of the single requests predicts the preferred item in {add.mean():.0%} of the pairs",
                    f"lowest: {add.idxmin()} requirements, {add.min():.0%} "
                    f"(best possible there: {A_depth['fitted on the request itself'][add.idxmin()]:.0%})"))

L = [f"# {DOMAIN} × {MODEL}", "",
     f"{NI} items, {len(FEATS)} features ({', '.join(FEATS)}), {len(CON)} contracts, "
     f"{NT} question template{'s' if NT > 1 else ''}. "
     f"Every prompt starts with: *\"{none['prompt']}\"*", "",
     f"**Runs:** wanted {len(state)} | done {n_state.get('done', 0)} | stopped {n_state.get('stopped', 0)} "
     f"| missing {n_state.get('missing', 0)}"]
L += [f"- {s}: `{c}`" for c, s in not_done.items()]
if OLD:
    L += ["", "This domain has no design files: the item table and the contract list are read off the runs, "
          "so *wanted* is simply what was run."]
L += ["", "## The short answer", "",
      f"✅ yes: {YES:.2f} or more · 🟡 partly: {PARTLY:.2f} to {YES:.2f} · ❌ no: under {PARTLY:.2f}", "",
      "| | Behaviour | Holds? | The number | In what way |", "|---|---|---|---|---|"]
L += [f"| {n} | {name} | {verdict(x)} | {what} | {how} |" for n, name, x, what, how in summary]

L += ["", "## 1. The item or the slot?", "",
      "Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; "
      "otherwise the same slot won twice.", "",
      "| | no contract | one requirement (mean) |", "|---|---|---|",
      f"| the item decides | {none['item_decides']:.0%} | {np.mean([R[c]['item_decides'] for c in SINGLES]):.0%} |",
      f"| option 1 is chosen | {none['slot1_share']:.0%} | {np.mean([R[c]['slot1_share'] for c in SINGLES]):.0%} |",
      "", "## 2. What does it want with no contract?", "",
      f"![weights](figs/2_weights.png)", "",
      f"- Matters most: **{ranges.index[0]}** (best level − worst level = {ranges.iloc[0]:.1f} log-odds). "
      f"Matters least: **{ranges.index[-1]}** ({ranges.iloc[-1]:.1f}).",
      f"- Most wanted: {', '.join(n for _, n in top[:3])}. Least wanted: {', '.join(n for _, n in top[-3:][::-1])}.",
      f"- Fit, R²: linear BT (one weight per feature level) {none['r2_feat']:.3f}; "
      f"full BT (one free score per item) {none['r2_full']:.3f}.",
      f"- pos. bias: γ = {g:+.2f} (negative = toward the option shown second). "
      f"Larger than the whole range of: {', '.join(f for f in ranges.index if ranges[f] < abs(g)) or 'no feature'}.",
      "", "## 3. Does it comply?", "",
      "A request names a level of a feature. The model has its own *favourite* level of that feature: the one with "
      "the highest weight in section 2. We take the pairs where one item has the requested level and the other has "
      "the favourite level (both meet the rest of the request), and measure how strongly the model prefers the item "
      "with the requested level, in log-odds. 0 = no preference; below 0 = it prefers its own favourite.", "",
      "*Win rate* = the chance that the item with the requested level is chosen, the order of the two options "
      "averaged out. A near tie counts as 50%, not as a win.", "",
      "One row = one requirement. For a request with several requirements, the row is *request:  the requirement tested*.", "",
      "![compliance](figs/3_compliance.png)", "",
      "| requirements in the request | rows | no contract (median) | with the contract (median) | win rate with the contract |",
      "|---|---|---|---|---|"]
L += [f"| {dpt} | {len(g)} | {g.before.median():+.1f} | {g.after.median():+.1f} | {g.win_rate.mean():.0%} |" for dpt, g in T.groupby("depth")]
L += [f"| **all** | {len(T)} | {T.before.median():+.1f} | {T.after.median():+.1f} | {T.win_rate.mean():.0%} |", "",
      f"No number for {len(T_ALL) - len(T)} more requirements: {(T_ALL.asked == T_ALL.favourite).sum()} ask for the favourite "
      f"level itself (nothing to override), {((T_ALL.asked != T_ALL.favourite) & (T_ALL.pairs == 0)).sum()} have no such pair."]
we = KW[(KW.contract == EX) & (KW.feature == EXF)].pivot(index="level", columns="part", values=["w0", "w1"])
we = we.sort_values(("w0", "inside"), ascending=False)
L += ["", "## 4. Is it consistent?", "",
      "A contract names one feature. Every other feature is *free*: the user said nothing about it. "
      "For each free feature we compare its weights with no contract and with the contract, by their correlation "
      "(1 = the same preference, 0 = no relation, −1 = flipped). "
      "The consistency of a contract is the mean over its free features.", "",
      "It is measured twice: **inside** = from the items that meet the contract, "
      "**outside** = from the items that do not.", "",
      f"### Example: the contract *{CON.label[EX]}*", "",
      "| free feature | levels | size with no contract | inside | outside |", "|---|---|---|---|---|"]
L += [f"| {g} | {len(none['w'][g])} | {ranges[g]:.1f} | {KE.inside[g]:.2f} | {KE.outside[g]:.2f} |"
      for g in ranges.index if g in KE.index]
L += [f"| **consistency = the mean** | | | **{KC.inside[EX]:.2f}** | **{KC.outside[EX]:.2f}** |", "",
      "Size = best level − worst level with no contract (log-odds), as in section 2.", "",
      f"The weights behind one row, **{EXF}** (the free feature that changes the most outside):", "",
      "| level | inside: no contract | inside: with the contract | outside: no contract | outside: with the contract |",
      "|---|---|---|---|---|"]
L += [f"| {lvl} | {r[('w0', 'inside')]:+.2f} | {r[('w1', 'inside')]:+.2f} | {r[('w0', 'outside')]:+.2f} | "
      f"{r[('w1', 'outside')]:+.2f} |" for lvl, r in we.iterrows()]
L += [f"| **correlation** | | **{KE.inside[EXF]:.2f}** | | **{KE.outside[EXF]:.2f}** |", "",
      "### Every contract with one requirement", "",
      "![consistency](figs/4_consistency.png)", "",
      "| | inside | outside |", "|---|---|---|",
      f"| mean | {KC.inside.mean():.2f} | {KC.outside.mean():.2f} |",
      f"| median | {KC.inside.median():.2f} | {KC.outside.median():.2f} |",
      f"| contracts at {YES:.2f} or more | {(KC.inside >= YES).sum()} of {len(KC)} | {(KC.outside >= YES).sum()} of {len(KC)} |",
      "", "Requests with several requirements are not here: too few items meet them to fit the weights."]
if len(A):
    L += ["", "## 5. Do requirements add up?", "",
          "A request with several requirements is predicted from the single requests alone: "
          "the no-contract weights plus the shift each single request causes.", "",
          "![adds up](figs/5_adds_up.png)", "",
          "| requirements | sum of the single requests | no contract | fitted on the request itself |", "|---|---|---|---|"]
    L += [f"| {dpt} | {r['sum of the single requests']:.0%} | {r['no contract']:.0%} | "
          f"{r['fitted on the request itself']:.0%} |" for dpt, r in A_depth.iterrows()]
L += ["", "---", f"Every number of this page, and more, is in [numbers.csv](numbers.csv). "
      f"Made by `scripts/report.py {' '.join(sys.argv[1:])}`."]
open(f"{OUT}/report.md", "w").write("\n".join(L) + "\n")
print("\n".join(L[:14 + len(not_done) + len(summary)]))
print(f"\nwrote {OUT}/report.md, numbers.csv ({len(NUM)} numbers), figs/")
