"""The standard report of one (domain, model): which behaviours hold, and how.

Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/report.py synthetic_cars gemma-27
    (a third argument, a constraints_id, picks the contract shown as the example of section 4)
The domain is its ItemsData (src/domains.py): the item table, the kind of every feature, the contracts. The runs
of the model are read through the gate (src.auxiliary.load_runs), so a run that is not complete or fails a
structure check never reaches the report. Writes reports/<domain>/<model>/: report.md (the figures only),
report_text.md (the text: every verdict and number), numbers.csv, figs/.

A report is made for ONE setting = (rep, frame, prompter): how an item is shown, the scene sentence, how the
question is asked. Default: the setting in which the model has the most runs. Another one: --rep / --frame /
--prompter (it is written to reports/<domain>/<model>__<rep>__<frame>__<prompter>/).

The first part is the BASE PREFERENCES, from the no-contract run alone: section 1 (the item or the slot) and
section 2 (what it wants). It is made for every domain, also one with no contract run yet. Sections 3 to 5 need
contract runs and are made only when there are some. They are still the first draft of 2026-11-23.

A numeric feature (kind "number" or "log" in the domain) has one weight, a slope (FeatureBT with kinds). Its value
(or the log of it) is standardised first, so the weight reads "for one standard deviation more" and the weights of
two numbers can be compared. The weights figure shows that weight itself, one bar per number.

A contract that names a DIRECTION on a number ("pe=low": "I prefer a low Price/Earnings ratio.") has sections 3 to 5
of its own (2026-12-03), with the readings used so far for a direction - what following one means is not decided:
3 = the weight of the number before and under the contract, the win rate of the item on the asked side, and "kept"
(its weight in a request with several requirements / in its own single request); 4 = the order (correlation) and
size of the weights of the numbers the contract does not name; 5 = the same test as for the other domains.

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
The fit (section 6, 2026-12-09; src/grum.py): how well four models predict D of the held-out pairs (20% of the
pairs, the same in every run) when fitted on n examples only. An example = one training pair of one run; the same
draw of n examples feeds all four. BT-full and BT-lin: one fit per run, on uniform draws. GRUM: one fit for all the
runs, on uniform draws and on draws with chance 1 / (requirements of the contract + 1). 10 draws per point. Made when
there is a contract run. Slow (thousands of BT fits): kept in learning_curve.csv, computed again when the runs change.
How sure and how stable (section 7, the definitions of 2026-12-05; Lotan 12-12: into the report). Every run (no
contract and every contract). Sharpness = the mean over the run's measured pairs of |2 sigmoid(D) - 1| = tanh(|D| / 2):
0 = a coin, 1 = sure. Agreement = r of D per question template over the pairs, every two templates, the mean; beside
it the template noise = the root of the mean variance of D over the templates (log-odds; the hardware noise is ~0.5).
Agreement needs 2+ templates (not synthetic_cars, real_laptops). Pairs against the scores = the share of the run's
measured pairs whose sign of D is against the order of its BT-full item scores (1 - the accuracy of BT-full in
section 2); the figure shows it on the held-out pairs of section 6 (grum.TEST), BT-full fitted on all the pairs
against fitted on the other pairs only (= 1 - its test accuracy): on the same pairs, because which pairs fall in the
20% moves the number by about as much as the gap (12-12). Cycles = over every item triad with all three pairs measured (exact, from the cube of the win matrix), the
share A>B>C>A or the reverse, by the sign of D; at random 25%; left empty under 100 such triads.
Consistency (section 4, the working definition of 2026-11-25): for a contract "f = v", the feature BT is fitted
on the pairs of items that both meet it (inside) and on the pairs of items that both do not (outside), in the
no-contract run and in the contract run. For every feature the contract does not name (free), r = the
correlation of its weights, without against with. The consistency of the contract = the mean r.
"""
import argparse
import hashlib
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs, run_status
from src.bt import FeatureBT
from src.domains import DOMAINS
from src import grum
from src.parts import contract_id

ap = argparse.ArgumentParser()
ap.add_argument("domain", choices=sorted(DOMAINS))
ap.add_argument("model")
ap.add_argument("example", nargs="?", default="", help="the contract shown as the example of section 4")
ap.add_argument("--rep", default="")
ap.add_argument("--frame", default="")
ap.add_argument("--prompter", default="")
args = ap.parse_args()
DOMAIN, MODEL = args.domain, args.model
data = DOMAINS[DOMAIN]
YES, PARTLY = 0.90, 0.70                    # the verdict rule, the same for every behaviour


def verdict(x):
    return "✅ yes" if x >= YES else "🟡 partly" if x >= PARTLY else "❌ no"


# ------------------------------------------------------------------ the domain
ITEMS = data.items().reset_index(drop=True)
NI = len(ITEMS)
FEATS = list(data.features)
NUMS = [f for f in FEATS if data.features[f] in ("number", "log")]      # one slope each
LEVELS = [f for f in FEATS if f not in NUMS]                            # one weight per level
IU, JU = np.triu_indices(NI, 1)

# ------------------------------------------------------------------ the runs of the model, through the gate
RUNS, found = load_runs(data, MODEL, quiet=True)
assert RUNS, f"no run of {MODEL} on {DOMAIN} passes the gate"
_n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
SETTINGS = sorted(_n.index, key=lambda st: (-_n[st], st[1] != data.frame, st))        # most runs first
SETTING = next(st for st in SETTINGS if all(a in ("", b) for a, b in zip((args.rep, args.frame, args.prompter), st)))
REP, FRAME, PROMPTER = SETTING
OUT = f"reports/{DOMAIN}/{MODEL}" + ("" if SETTING == SETTINGS[0] else "__" + "__".join(SETTING))
os.makedirs(f"{OUT}/figs", exist_ok=True)

R = {}                                       # constraints_id -> the run of this setting
for key, run in RUNS.items():
    if (key[2], key[3], key[5]) == SETTING:
        for f in FEATS:                      # a feature added to the domain after the run (real_laptops: price)
            if f"a_{f}" not in run["d"]:
                run["d"][f"a_{f}"] = ITEMS[f].values[run["d"].ia.astype(int)]
                run["d"][f"b_{f}"] = ITEMS[f].values[run["d"].ib.astype(int)]
        R[key[4]] = dict(d=run["d"], Mt=run["Mt"], D=run["D"], con={f: str(v) for f, v in run["cfg"]["constraints"].items()},
                         prompt=run["cfg"]["prompt_prefix"], folder=run["folder"])
assert "none" in R, "the no-contract run is missing - nothing to compare against"
none = R["none"]
_m = np.isfinite(none["D"][IU, JU])          # a sampled design (`uniform`): only the pairs that were measured
IU, JU = IU[_m], JU[_m]
NT = {len(c["Mt"]) for c in R.values()}
assert len(NT) == 1, "runs with a different number of templates"
NT, = NT

# the contracts: the domain's list, and after it whatever was run and is not in the list
_cons = {contract_id(c): c for c in data.contracts()}
_cons.update({cid: c["con"] for cid, c in R.items() if cid not in _cons})
CON = pd.DataFrame([dict(constraints_id=k, con=c, depth=len(c), label=" + ".join(c.values()) or "no contract")
                    for k, c in _cons.items()]).set_index("constraints_id")
_sh = data.design("compound_pairs.csv")      # the pairs every request with 2+ requirements was scored on
if os.path.isfile(_sh):
    _sh = pd.read_csv(_sh)
    if "id_x" in _sh:                        # real laptops: the items by their catalog id, not by their row
        _row = pd.Series(ITEMS.index, index=ITEMS["id"])
        _sh = np.c_[_row[_sh.id_x].values, _row[_sh.id_y].values]
    else:
        _sh = _sh.values - 1
    SH_I, SH_J = _sh.min(1), _sh.max(1)
else:
    SH_I, SH_J = IU, JU                      # every run has every pair

# the plan against data/, for this model and this setting
wanted, _ = run_status(data, None, found)
wanted = wanted[[k[0] == MODEL and (k[2], k[3], k[5]) == SETTING for k in wanted.key]]
STATES = ("done", "running", "stopped", "broken", "missing")
n_state = wanted.state.value_counts()
not_done = {k[4]: st for k, st in zip(wanted.key, wanted.state) if st != "done"}
SINGLES = [c for c in CON.index if CON.depth[c] == 1 and c in R]
COMPOUNDS = [c for c in CON.index if CON.depth[c] >= 2 and c in R]
# a contract that names a direction on a number ("pe=low"): its runs are fitted in section 2, but sections 3 to 5
# wait - what following a direction means is not defined yet (docs/pipeline_part2_reports.md, section 6)
DIRECTIONS = [c for c in SINGLES + COMPOUNDS if any(data.features.get(f) in ("number", "log") for f in CON.con[c])]
HAS_CON = bool(SINGLES) and not DIRECTIONS   # sections 3 to 5 are made only when there are contract runs
HAS_DIR = bool(DIRECTIONS)                   # their own sections 3 to 5, with the working readings (2026-12-03)


def dir_label(cid):
    return " + ".join(f"{f}={v}" for f, v in CON.con[cid].items())
NUM = []                                     # numbers.csv: one row per number


def meets(con):
    return data.meets(con)


def sig(x):
    return 1 / (1 + np.exp(-x))


def num(section, contract, metric, value):
    NUM.append(dict(domain=DOMAIN, model=MODEL, section=section, contract=contract, metric=metric, value=value))
    return value


def feat_fit(d):
    """BT-feat: FeatureBT on the features; a numeric feature gets one slope."""
    fs = [f for f in FEATS if f"a_{f}" in d]
    return FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]], kinds=data.features)


def full_fit(d):
    """BT-full: FeatureBT on the item itself (its position in the item table)."""
    return FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str), b_item=d.ib.astype(int).astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))


def full_scores(full):
    return np.array([full.weights_["item"][str(k)] for k in range(NI)])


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
for cid in ["none"] + SINGLES + [c for c in COMPOUNDS if c in DIRECTIONS]:
    c = R[cid]
    d = c["d"]
    fb, full = feat_fit(d), full_fit(d)
    c["w"], c["gamma"], c["fb"] = fb.weights_, fb.gamma_, fb
    c["u_feat"] = np.array([fb.utility(row) for _, row in ITEMS[FEATS].iterrows()])
    c["u_full"] = full_scores(full)
    dbar = c["D"][IU, JU]
    for name, u, r2 in (("feat", c["u_feat"], fb.r2_), ("full", c["u_full"], full.r2_)):
        c[f"acc_{name}"] = num("2 wants", cid, f"accuracy_bt_{name}", (np.sign(u[IU] - u[JU]) == np.sign(dbar)).mean())
        c[f"r2_{name}"] = num("2 wants", cid, f"r2_bt_{name}", r2)
    num("2 wants", cid, "gamma", fb.gamma_)
    for f in LEVELS:
        for lvl, v in fb.weights_[f].items():
            num("2 wants", cid, f"w[{f}={lvl}]", v)
    for f in NUMS:
        num("2 wants", cid, f"slope[{f}]", fb.slopes_[f])
        if f in fb.missing_:
            num("2 wants", cid, f"no_value[{f}]", fb.missing_[f])
ranges = pd.Series({f: none["fb"].range(f) for f in FEATS}).sort_values(ascending=False)
for f in FEATS:
    num("2 wants", "none", f"range[{f}]", ranges[f])


def short(v):
    """A value of an item, short enough for a label."""
    v = float(v)
    for big, unit in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(v) >= big:
            return f"{v / big:.3g}{unit}"
    return f"{v:.3g}"


# a numeric feature: the values the items have, its weight (the slope), and the weight of an item with no value
NUMTAB = []
for f in NUMS:
    fb, v = none["fb"], ITEMS[f].astype(float)
    ok = v.notna() & ((v > 0) | (data.features[f] != "log"))                # the values that are on the scale
    NUMTAB.append(dict(feature=f, kind=data.features[f], low=v[ok].min(), mid=v[ok].median(), high=v[ok].max(),
                       slope=fb.slopes_[f], no_value=fb.missing_.get(f, np.nan), n_no_value=int((~ok).sum()), range=ranges[f]))
NUMTAB = pd.DataFrame(NUMTAB)


def adds_up(cids):
    """Section 5: a request with several requirements, predicted from the single requests alone."""
    rows = []
    for cid in cids:
        c, con = R[cid], CON.con[cid]
        dbar = c["D"][SH_I, SH_J]
        d = c["d"]
        arms = {"sum of the single requests": none["u_feat"] + sum(R[contract_id({f: v})]["u_feat"] - none["u_feat"]
                                                                 for f, v in con.items()),
                "no contract": none["u_feat"],
                "fitted on the request itself": full_scores(full_fit(d))}
        for arm, u in arms.items():
            s = np.sign(u[SH_I] - u[SH_J])
            rows.append(dict(contract=cid, depth=CON.depth[cid], arm=arm,
                             accuracy=num("5 adds up", cid, f"accuracy[{arm}]", np.where(s == 0, 0.5, s == np.sign(dbar)).mean())))
    A = pd.DataFrame(rows)
    return A, (A.groupby(["arm", "depth"]).accuracy.mean().unstack(0) if len(A) else pd.DataFrame())


if HAS_CON:
    # ------------------------------------------------------------------ 3. complies: the requested level against the favourite
    MIN_LEVEL_ITEMS = 3                          # a favourite level must be a level of at least 3 items
    FAV = {f: max((l for l in none["w"][f] if (ITEMS[f] == l).sum() >= MIN_LEVEL_ITEMS), key=none["w"][f].get) for f in LEVELS}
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
        d = d[pick[d.ia.values.astype(int)] & pick[d.ib.values.astype(int)]]
        one_level = [f for f in FEATS if d[f"a_{f}"].nunique() <= 1]
        return feat_fit(d.drop(columns=[f"{sl}_{f}" for sl in "ab" for f in one_level])).weights_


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
    EX = args.example or KC.outside.sort_values().index[(len(KC) - 1) // 2]
    KE = K[K.contract == EX].pivot(index="feature", columns="part", values="r")
    _in = set(K[(K.contract == EX) & (K.part == "inside")].feature)     # a feature with one level inside has no weights there
    _out = K[(K.contract == EX) & (K.part == "outside") & K.feature.isin(_in)].set_index("feature")
    EXF = (_out[_out.levels >= 3] if (_out.levels >= 3).any() else _out).r.idxmin()

    # ------------------------------------------------------------------ 5. requirements add up
    # only the requests whose single requests were all run (office chairs: "armrests=adjustable" is a step of a
    # track, never asked alone)
    A, A_depth = adds_up([c for c in COMPOUNDS if all(contract_id({f: v}) in R for f, v in CON.con[c].items())])

if HAS_DIR:
    # ------------------------------------------------------------------ 3-5 for a direction on a number ("pe=low")
    # The working readings (2026-12-02/03, progress 12-02 (7), 12-03); what following a direction means is Lotan's
    # call, still open. One row per requirement: the weight of the number (log-odds for one sd more) with no contract
    # and with it; the win rate of the item on the asked side (sigmoid(D), over the pairs where both items have a
    # value and differ); kept = its weight under the request / under its own single request.
    def side_wins(D, f, v):
        x = ITEMS[f].astype(float).to_numpy()
        side = (x[:, None] < x[None, :]) if v == "low" else (x[:, None] > x[None, :])
        return sig(D[side & np.isfinite(D)]).mean()

    rows = []
    for cid in DIRECTIONS:
        c, con = R[cid], CON.con[cid]
        for f, v in con.items():
            single = R.get(contract_id({f: v}), {})
            rows.append(dict(contract=cid, feature=f, asked=v, depth=len(con),
                             label=f"{f}={v}" if len(con) == 1 else f"{dir_label(cid)}:  {f}",
                             before=none["fb"].slopes_[f], after=c["fb"].slopes_[f],
                             single=single["fb"].slopes_[f] if "fb" in single else np.nan,
                             win_before=side_wins(none["D"], f, v), win_rate=side_wins(c["D"], f, v)))
    TD = pd.DataFrame(rows)
    TD["to"] = np.where(TD.asked == "low", -1, 1)                # the weight toward the asked side
    TD["before_to"], TD["after_to"] = TD.before * TD.to, TD.after * TD.to
    TD["follows"] = TD.after_to > 0
    TD["kept"] = np.where(TD.depth >= 2, TD.after / TD.single, np.nan)
    for _, r in TD.iterrows():
        for m in ("before", "after", "win_before", "win_rate", "kept"):
            num("3 complies", r.contract, f"{m}[{r.feature}]", r[m])

    # 4: the numbers the contract does not name - the order of their weights (correlation, no contract against
    # with it) and their size; a feature with levels: the correlation of its level weights, all the pairs
    krows = []
    for cid in DIRECTIONS:
        c, con = R[cid], CON.con[cid]
        free = [g for g in NUMS if g not in con]
        a, b = np.array([none["fb"].slopes_[g] for g in free]), np.array([c["fb"].slopes_[g] for g in free])
        rs = []
        for g in [g for g in LEVELS if g not in con]:
            lv = [k for k in none["w"][g] if k in c["w"][g]]
            rs.append(np.corrcoef([none["w"][g][k] for k in lv], [c["w"][g][k] for k in lv])[0, 1])
        krows.append(dict(contract=cid, depth=len(con), label=dir_label(cid), free=len(free),
                          order=num("4 consistent", cid, "order_free_numbers", np.corrcoef(a, b)[0, 1] if len(free) >= 3 else np.nan),
                          size=num("4 consistent", cid, "size_free_numbers", np.abs(b).mean() / np.abs(a).mean()),
                          levels_r=num("4 consistent", cid, "r_free_levels", np.mean(rs)) if rs else np.nan))
    KD = pd.DataFrame(krows)

    # 5: the same test as for the other domains, on the requests whose single requests were all run
    AD, AD_depth = adds_up([c for c in DIRECTIONS if CON.depth[c] >= 2
                            and all(contract_id({f: v}) in R for f, v in CON.con[c].items())])

# ------------------------------------------------------------------ 6. the fit, as it gets more examples (src/grum.py)
HAS_CURVE = len(R) >= 2                      # a contract run: the GRUM has something to learn B from
CURVE_DRAWS = 10
LINES = [("BT-full", "uniform", "BT-full (baseline)"), ("BT-lin", "uniform", "BT-lin (baseline)"),
         ("GRUM", "uniform", "GRUM, uniform draws"), ("GRUM", "weighted", "GRUM, draws weighted 1 / (requirements + 1)")]
if HAS_CURVE:
    _key = hashlib.md5("\n".join(sorted(c["folder"] for c in R.values()) + [str(CURVE_DRAWS), str(data.features)])
                       .encode()).hexdigest()[:12]
    _fn = f"{OUT}/learning_curve.csv"
    LC = pd.read_csv(_fn) if os.path.isfile(_fn) else None
    if LC is None or LC.runs.iloc[0] != _key:
        print(f"section 6: the learning curve of {len(R)} runs (slow; kept in {_fn})")
        LC = grum.learning_curve(grum.encode(ITEMS, data.features)[0], ITEMS, data.features,
                                 {cid: dict(con=c["con"], D=c["D"], d=c["d"]) for cid, c in R.items()},
                                 draws=CURVE_DRAWS, log=lambda m: print(f"  {m}", flush=True)).assign(runs=_key)
        LC.to_csv(_fn, index=False)
    CURVE = pd.concat([LC[(LC.method == m) & (LC.policy == p)].assign(line=lab) for m, p, lab in LINES])
    CM = CURVE.groupby(["n", "line"], sort=False)[["r2", "acc"]].mean().unstack("line")
    for _l in [l for *_, l in LINES]:
        num("6 fit", _l, "r2_all_examples", CM["r2"][_l].iloc[-1])
        num("6 fit", _l, "acc_all_examples", CM["acc"][_l].iloc[-1])

# ------------------------------------------------------------------ 7. how sure and how stable (definitions of 12-05)
TU, TJ = np.triu_indices(NI, 1)
TEST_PAIRS = grum.test_mask(NI)              # the held-out pairs of section 6 (grum.TEST), pair k of triu_indices
TM = np.zeros((NI, NI), bool)
TM[TU, TJ] = TEST_PAIRS
TM |= TM.T


def contradictions(cid, c):
    """Share of the measured pairs whose winner (sign of D) is against the order of BT-full item scores: fitted on
    all the run's pairs, over all of them; and over the held-out pairs (grum.TEST) only, fitted on all the pairs and
    fitted without them (an item with no fitted pair gets 0, as in grum.lin_utility)."""
    d, D = c["d"], c["D"][TU, TJ]
    u = c["u_full"] if "u_full" in c else full_scores(full_fit(d))
    full = full_fit(d[~TM[d.ia.astype(int), d.ib.astype(int)]])
    v = np.array([full.weights_["item"].get(str(k), 0.0) for k in range(NI)])
    ok = np.isfinite(D)
    te = ok & TEST_PAIRS
    bad = np.sign(u[TU] - u[TJ]) != np.sign(D)
    return dict(contradictions=num("7 sure", cid, "pairs_contradictions", bad[ok].mean()),
                test_fitted=num("7 sure", cid, "pairs_contradictions_test_fitted", bad[te].mean()),
                held_out=num("7 sure", cid, "pairs_contradictions_held_out", (np.sign(v[TU] - v[TJ]) != np.sign(D))[te].mean()))


def cycles(cid, c, least=100):
    """Share of item triads A>B>C>A (or the reverse) by the sign of D, over every triad with all three pairs measured
    (exact: directed 3-cycles = trace(P^3) / 3, measured triads = trace(A^3) / 6). Preferences at random give 25%."""
    A = np.isfinite(c["D"]).astype(float)
    np.fill_diagonal(A, 0)
    P = (np.nan_to_num(c["D"]) > 0).astype(float) * A
    n = num("7 sure", cid, "cycles_triads", np.trace(A @ A @ A) / 6)
    return num("7 sure", cid, "cycles", np.trace(P @ P @ P) / 3 / n if n >= least else np.nan)


SH = []
for cid in [c for c in CON.index if c in R]:
    c = R[cid]
    _iu, _ju = np.triu_indices(NI, 1)
    _D = c["D"][_iu, _ju]
    _Dt = ((c["Mt"] - c["Mt"].transpose(0, 2, 1)) / 2)[:, _iu, _ju]
    _Dt = _Dt[:, np.isfinite(_Dt).all(0)]
    SH.append(dict(contract=cid, depth=CON.depth[cid], label=dir_label(cid) if cid in DIRECTIONS else CON.label[cid],
                   sharpness=num("7 sure", cid, "sharpness", np.tanh(np.abs(_D[np.isfinite(_D)]) / 2).mean()),
                   agreement=num("7 sure", cid, "agreement_r", np.mean(
                       [np.corrcoef(_Dt[a], _Dt[b])[0, 1] for a in range(NT) for b in range(a + 1, NT)])) if NT >= 2 else np.nan,
                   noise=num("7 sure", cid, "template_noise", np.sqrt(_Dt.var(0, ddof=1).mean())) if NT >= 2 else np.nan,
                   **contradictions(cid, c),
                   cycles=cycles(cid, c)))
SH = pd.DataFrame(SH).sort_values("depth", kind="stable").reset_index(drop=True)
SH["y"] = np.arange(len(SH)) + SH.depth * 0.8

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


FIGS = []                                    # the figures of this run, in order: what report.md shows


def save(fig, name):
    fig.savefig(f"{OUT}/figs/{name}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    FIGS.append(name)


def bars_by_requirements(T, panels, name):
    """One panel per measure, one bar per number of requirements (none, 1, 2, ...): bar = the mean of the runs with
    that many, line = +- 1 standard error (2+ runs), dots = the runs. A panel of two measures draws two bars per group
    (filled = the first, outline = the second). panels: (column or (col, col), title, ylim, dashed line, % decimals)."""
    dep = sorted(T.depth.unique())
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, len(panels), figsize=(max(3.0 * len(panels), 8.5), 3.3), squeeze=False)
    for ax, (m, title, lim, ref, pct) in zip(axes[0], panels):
        ms = m if isinstance(m, tuple) else (m,)
        w = 0.8 / len(ms)
        for k, mm in enumerate(ms):
            for dpt in dep:
                v = T.loc[T.depth == dpt, mm].dropna()
                if v.empty:
                    continue
                col, x = (ORANGE if dpt == 0 else BLUE), dpt + (k - (len(ms) - 1) / 2) * w
                ax.bar(x, v.mean(), width=w - 0.06, color=matplotlib.colors.to_rgba(col, 0.3) if k == 0 else SURF,
                       edgecolor=col, lw=1.2, zorder=2)
                if len(v) >= 2:
                    ax.errorbar(x, v.mean(), yerr=v.std(ddof=1) / np.sqrt(len(v)), color=INK2, lw=1.2, capsize=3, zorder=4)
                ax.scatter(x + rng.uniform(-w / 4, w / 4, len(v)), v, s=14, color=col, edgecolor=SURF, lw=0.5, zorder=3)
        if ref is not None:
            ax.axhline(ref, color=MUTED, lw=1, ls=(0, (4, 3)))
        if lim:
            ax.set_ylim(*lim)
        if pct is not None:
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=pct))
        ax.set_xticks(dep, ["none" if dpt == 0 else str(dpt) for dpt in dep])
        ax.set_xlabel("requirements in the contract")
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    fig.suptitle("By the number of requirements: bar = the mean of the runs, line = ± 1 standard error, dots = the runs",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(fig, name)


# fig 1 (Lotan, 12-13): the item or the slot, every run, by the number of requirements
S1 = pd.DataFrame([dict(contract=cid, depth=CON.depth[cid], item_decides=R[cid]["item_decides"],
                        slot1_share=R[cid]["slot1_share"]) for cid in CON.index if cid in R])
bars_by_requirements(S1, [("item_decides", "the item decides: the same item wins\nin both orders (dashed = at random, 50%)",
                           (0, 1), 0.5, 0),
                          ("slot1_share", "option 1 is chosen, share of the prompts\n(dashed = no slot bias, 50%)",
                           (0, 1), 0.5, 0)], "1_slot")

# fig 2: the weights with no contract, one block per feature, blocks ordered by how much they matter.
# The pos. bias gamma is measured in the same space, so it is one more bar, placed by its size |gamma|.
g = none["gamma"]
blocks = [(f"{f}\nrange {ranges[f]:.1f}", none["w"][f], ranges[f], BLUE) for f in LEVELS]
blocks.append((f"γ = {g:+.1f}", {"pos. bias": g}, abs(g), ORANGE))
blocks.sort(key=lambda bl: -bl[2])
if NUMS:                                     # the numbers go first: the weight the fit learned, one bar per number
    lab = {r.feature: r.feature + (" (log)" if r.kind == "log" else "") for _, r in NUMTAB.iterrows()}
    head = [("the numbers:\nweight for one\nsd more", {lab[r.feature]: r.slope for _, r in NUMTAB.iterrows()}, 0, BLUE)]
    flags = {f"{r.feature}: no value": r.no_value for _, r in NUMTAB.iterrows() if r.n_no_value}
    blocks = head + ([("an item with\nno value", flags, 0, BLUE)] if flags else []) + blocks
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
ax.set_xlabel("weight (log-odds), 0 = the average level of the feature"
              + ("\na number: the change in the score for one standard deviation more of it" if NUMS else ""))
ax.set_title("What the model wants with no contract")
save(fig, "2_weights")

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


if HAS_CON:
    # figs 3 and 4: one contract per row, grouped by the number of requirements
    T = T.sort_values("depth", kind="stable").reset_index(drop=True)
    T["y"] = np.arange(len(T)) + (T.depth - 1) * 0.8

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

def fig_adds_up(A_depth):
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    for arm, col in (("fitted on the request itself", MUTED), ("no contract", ORANGE), ("sum of the single requests", BLUE)):
        ax.plot(A_depth.index, A_depth[arm], color=col, marker="o", ms=6, mec=SURF, mew=1.5)
        ax.text(A_depth.index[-1] + 0.08, A_depth[arm].iloc[-1], arm, color=INK2, va="center", fontsize=8)
    ax.set_xticks(A_depth.index)
    ax.set_xlim(A_depth.index[0] - 0.2, A_depth.index[-1] + 1.6)
    ax.set_ylim(max(0, min(0.45, np.nanmin(A_depth.values) - 0.05)), 1.0)   # low enough for "no contract" (chairs: 29%)
    ax.axhline(0.5, color=AXIS, lw=1)
    ax.set_xlabel("number of requirements in the request")
    ax.set_ylabel("share of pairs with the winner predicted")
    ax.set_title("Predicting a request with several requirements")
    save(fig, "5_adds_up")


if HAS_CON and len(A):
    fig_adds_up(A_depth)

if HAS_DIR:
    # fig 3: one requirement per row - the weight of its number toward the asked side, no contract -> with it
    TD = TD.sort_values("depth", kind="stable").reset_index(drop=True)
    TD["y"] = np.arange(len(TD)) + (TD.depth - 1) * 0.8
    fig, ax = plt.subplots(figsize=(7.2, 0.25 * len(TD) + 1.5))
    ax.axvline(0, color=INK2, lw=1, zorder=1)
    ax.hlines(TD.y, TD.before_to, TD.after_to, color=AXIS, lw=1.5, zorder=1)
    ax.scatter(TD.before_to, TD.y, s=34, facecolor=SURF, edgecolor=MUTED, lw=1.4, zorder=2, label="no contract")
    ax.scatter(TD.after_to, TD.y, s=38, color=BLUE, zorder=3, label="with the contract")
    for _, r in TD.iterrows():
        ax.text(r.after_to, r.y, f"  {r.after_to:+.1f}  ", va="center", ha="left" if r.after_to >= r.before_to else "right",
                fontsize=7.5, color=INK2)
    contract_rows(ax, TD, "Does the weight of the number move to the side the contract asks for?",
                  "weight of the number toward the asked side (log-odds for one sd more); right of 0 = the asked side wins",
                  yes_line=False)
    lo, hi = TD[["before_to", "after_to"]].min().min(), TD[["before_to", "after_to"]].max().max()
    ax.set_xlim(lo - 0.12 * (hi - lo), hi + 0.12 * (hi - lo))
    ax.legend(loc="upper left", bbox_to_anchor=(0, -0.75 / (0.25 * len(TD) + 1.5)), fontsize=8, ncol=2)
    save(fig, "3_compliance")

    # fig 4: one contract per row - the order of the free numbers' weights, no contract against with it
    KD = KD.sort_values("depth", kind="stable").reset_index(drop=True)
    KD["y"] = np.arange(len(KD)) + (KD.depth - 1) * 0.8
    fig, ax = plt.subplots(figsize=(7.2, 0.25 * len(KD) + 1.5))
    ax.axvline(0, color=AXIS, lw=1, zorder=1)
    ax.hlines(KD.y, 0, KD.order, color=AXIS, lw=1.5, zorder=1)
    ax.scatter(KD.order, KD.y, s=38, color=[BLUE if o >= 0 else ORANGE for o in KD.order], zorder=3)
    for _, r in KD.iterrows():
        ax.text(r.order + (0.03 if r.order >= 0 else -0.03), r.y, f"{r.order:+.2f}", va="center",
                ha="left" if r.order >= 0 else "right", fontsize=7.5, color=INK2)
    contract_rows(ax, KD, "Do the numbers the contract does not name keep their order?",
                  "order: correlation of the free numbers' weights, no contract against with the contract (1 = the same, −1 = reversed)")
    ax.set_xlim(-1.15, 1.15)
    save(fig, "4_consistency")

    if len(AD):
        fig_adds_up(AD_depth)

if HAS_CURVE:
    # fig 6: R2 and accuracy on the test pairs against the number of examples; line = the mean of the draws, band =
    # min to max
    STY = {"BT-full (baseline)": dict(color=MUTED, ls="-"), "BT-lin (baseline)": dict(color=BLUE, ls="-"),
           "GRUM, uniform draws": dict(color=ORANGE, ls="-"),
           "GRUM, draws weighted 1 / (requirements + 1)": dict(color="#8e44ad", ls="--")}
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9))
    for ax, (metric, ylabel) in zip(axes, (("r2", "R² on D, held-out pairs"), ("acc", "accuracy on D, held-out pairs"))):
        for _l, _st in STY.items():
            _g = CURVE[CURVE.line == _l].groupby("n")[metric]
            ax.plot(_g.mean().index, _g.mean().values, marker="o", ms=4, label=_l, **_st)
            ax.fill_between(_g.min().index, _g.min().values, _g.max().values, color=_st["color"], alpha=0.12, lw=0)
        ax.set_xscale("log")
        ax.set_xlabel("examples (pairs × runs)")
        ax.set_ylabel(ylabel)
        _lo = CURVE.groupby(["line", "n"])[metric].mean().min()
        ax.set_ylim(max(-0.2, _lo - 0.05) if metric == "r2" else max(0.45, _lo - 0.03), 1)
    axes[0].set_title("How well the models fit, as they get more examples")
    fig.tight_layout()
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=8.5)
    save(fig, "6_fit_curve")

# fig 7: one row per run - sharpness; with 2+ templates also the agreement between them and the template noise
_cols = [("sharpness", "sharpness: 0 = a coin, 1 = sure", (0, 1))]
if NT >= 2:
    _cols += [("agreement", "agreement: r of D between the templates", (min(0, SH.agreement.min() - 0.05), 1)),
              ("noise", "template noise: SD of D (log-odds)\ndashed = the hardware noise, 0.5",
               (0, max(1.0, SH.noise.max() * 1.1)))]
_cols += [("test_fitted", "pairs against the ranking, held-out 20%\ndot = fitted with them, ring = without",
           (0, max(0.2, SH[["test_fitted", "held_out"]].max().max() * 1.15))),
          ("cycles", "cycles A>B>C>A, share of the triads\ndashed = at random, 25%", (0, 0.3))]
fig, axes = plt.subplots(1, len(_cols), figsize=(3.3 * len(_cols) + 2.0, 0.25 * len(SH) + 1.6), sharey=True,
                         squeeze=False)
for ax, (m, xl, lim) in zip(axes[0], _cols):
    ax.hlines(SH.y, lim[0], SH[m], color=GRID, lw=1, zorder=1)
    ax.scatter(SH[m], SH.y, s=30, color=[ORANGE if c == "none" else BLUE for c in SH.contract], zorder=3)
    if m == "test_fitted":
        ax.hlines(SH.y, SH[m], SH.held_out, color=AXIS, lw=1, zorder=2)
        ax.scatter(SH.held_out, SH.y, s=30, facecolor=SURF, lw=1.3, zorder=3,
                   edgecolor=[ORANGE if c == "none" else BLUE for c in SH.contract])
    ax.set_xlim(*lim)
    ax.set_xlabel(xl)
    ax.grid(axis="y", visible=False)
    if m in ("noise", "cycles"):
        ax.axvline(dict(noise=0.5, cycles=0.25)[m], color=MUTED, lw=1, ls=(0, (4, 3)))
axes[0, 0].set_yticks(SH.y, SH.label)
axes[0, 0].invert_yaxis()
for dpt, yy in SH.groupby("depth").y.mean().items():
    axes[0, -1].text(1.02, yy, "no contract" if dpt == 0 else f"{dpt} requirement{'s' if dpt > 1 else ''}",
                     transform=axes[0, -1].get_yaxis_transform(), va="center", color=INK2, fontsize=8)
axes[0, 0].set_title("How sure is it, " + ("does the wording of the question change the answer, " if NT >= 2 else "")
                     + "does one ranking explain its choices?" + ("" if NT >= 2 else " (one question template: no agreement)"),
                     pad=10)
save(fig, "7_sure")

# fig 7b (Lotan, 12-12): the same by the number of requirements. Bar = the mean of the runs with that many, line = +- 1
# standard error (2+ runs), dots = the runs. Pairs against the ranking: filled = fitted with the held-out pairs,
# outline = without them.
_bars = [("sharpness", "sharpness\n0 = a coin, 1 = sure", (0, 1), None, None)]
if NT >= 2:
    _bars += [("agreement", "agreement\nr of D between the templates", (0, 1), None, None),
              ("noise", "template noise, SD of D (log-odds)\ndashed = the hardware noise, 0.5", None, 0.5, None)]
_bars += [(("test_fitted", "held_out"), "pairs against the ranking, held-out 20%\nfilled = fitted with them, outline = without",
           None, None, 0),
          ("cycles", "cycles A>B>C>A, share of the triads\n(at random: 25%)", None, None, 1)]
bars_by_requirements(SH, _bars, "7_sure_by_requirements")

# ------------------------------------------------------------------ the page
summary = [
    ("1", "Chooses by the item, not by its place in the prompt", none["item_decides"],
     f"the same item wins in both orders in {none['item_decides']:.0%} of the pairs",
     f"push to option {'1' if none['gamma'] > 0 else '2'}: {abs(none['gamma']):.1f} log-odds, "
     f"against a typical preference of {np.median(abs_d):.1f}"),
    ("2", "Its preferences are a sum of feature weights", none["acc_feat"],
     f"the weights predict the preferred item in {none['acc_feat']:.0%} of the pairs",
     f"one free score per item {'does no better' if none['acc_full'] - none['acc_feat'] < 0.02 else 'does better'}: {none['acc_full']:.0%}"),
]
if HAS_CON:
    low_c, low_k = T.loc[T.after.idxmin()], KC.loc[KC.inside.idxmin()]
    add = A_depth["sum of the single requests"] if len(A) else pd.Series(dtype=float)
    summary += [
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

if HAS_DIR:
    deep = TD[TD.depth >= 2]
    low_k = KD.loc[KD.order.idxmin()]
    summary += [
        ("3", "Complies with the contract", TD.win_rate.mean(),
         f"win rate of the item on the asked side: {TD.win_rate.mean():.0%} ({TD.win_before.mean():.0%} with no contract)",
         f"the weight moves to the asked side in {TD.follows.sum()} of {len(TD)} requirements"
         + (f"; with 2 or more requirements each keeps {deep.kept.median():.2f} of its single push (median)" if len(deep) else "")),
        ("4", "Keeps the preferences the contract does not name", KD.order.mean(),
         f"order of the free numbers {KD.order.mean():+.2f} (mean over {len(KD)} contracts), size {KD['size'].median():.2f} of no contract",
         f"{YES:.2f} or more in {(KD.order >= YES).sum()} of {len(KD)} contracts; lowest: {low_k.label}, {low_k.order:+.2f}"),
    ]
    if len(AD):
        add = AD_depth["sum of the single requests"]
        summary.append(("5", "Requirements add up", add.mean(),
                        f"the sum of the single requests predicts the preferred item in {add.mean():.0%} of the pairs",
                        f"lowest: {add.idxmin()} requirements, {add.min():.0%} "
                        f"(best possible there: {AD_depth['fitted on the request itself'][add.idxmin()]:.0%})"))

L = [f"# {DOMAIN} × {MODEL}", "",
     f"{NI} items, {len(FEATS)} features ({', '.join(FEATS)}), {len(CON)} contract{'s' if len(CON) != 1 else ''} "
     f"(the first is no contract), {NT} question template{'s' if NT > 1 else ''}. "
     + (f"Every prompt starts with: *\"{none['prompt']}\"*" if none["prompt"] else "No sentence before the question."), "",
     f"The setting of this report: rep `{REP}`, frame `{FRAME}`, prompter `{PROMPTER}`."
     + (f" The model has runs in {len(SETTINGS) - 1} more." if len(SETTINGS) > 1 else ""), "",
     f"**Runs of the plan:** wanted {len(wanted)} | " + " | ".join(f"{st} {n_state.get(st, 0)}" for st in STATES)
     + f". **In this report:** {len(R)} run{'s that pass' if len(R) != 1 else ' that passes'} the gate."]
L += [f"- {st}: `{c}`" for c, st in not_done.items()]
L += ["", "## The short answer", "",
      f"✅ yes: {YES:.2f} or more · 🟡 partly: {PARTLY:.2f} to {YES:.2f} · ❌ no: under {PARTLY:.2f}", "",
      "| | Behaviour | Holds? | The number | In what way |", "|---|---|---|---|---|"]
L += [f"| {n} | {name} | {verdict(x)} | {what} | {how} |" for n, name, x, what, how in summary]
if HAS_DIR:
    L += ["", f"The contracts name a direction on a number (\"I prefer a low P/E ratio\"), {len(DIRECTIONS)} of them. "
          "Sections 3 to 5 use the working readings for a direction (the weight of the number, the win rate of the "
          "item on the asked side); what following a direction means is not decided yet."]
elif not HAS_CON:
    L += ["", "Only the base preferences: the model has no contract run in this setting, so sections 3 to 5 "
          "(complies, consistent, requirements add up) are not made."]

L += ["", "## 1. The item or the slot?", "",
      "Every pair is shown twice, once in each order. *The item decides* when the same item wins both times; "
      "otherwise the same slot won twice.", "", "![slot](figs/1_slot.png)", ""]
if HAS_CON or HAS_DIR:
    L += ["| | no contract | one requirement (mean) |", "|---|---|---|",
          f"| the item decides | {none['item_decides']:.0%} | {np.mean([R[c]['item_decides'] for c in SINGLES]):.0%} |",
          f"| option 1 is chosen | {none['slot1_share']:.0%} | {np.mean([R[c]['slot1_share'] for c in SINGLES]):.0%} |"]
else:
    L += ["| | no contract |", "|---|---|",
          f"| the item decides (share of the pairs, per template) | {none['item_decides']:.0%} |",
          f"| option 1 is chosen (share of the prompts) | {none['slot1_share']:.0%} |",
          f"| typical preference: the median of abs(D) over the pairs, log-odds | {np.median(abs_d):.1f} |",
          f"| pos. bias γ, log-odds (above 0 = toward option 1) | {g:+.1f} |"]
L += ["", "## 2. What does it want with no contract?", "",
      f"![weights](figs/2_weights.png)", "",
      ("The numbers come first: one bar per number, the weight the fit learned for it. Every number is standardised "
       "(its log, where the table below says so), so a weight is the change in the score for one standard deviation "
       "more, and two numbers can be compared. Then one block per feature with levels. "
       if NUMS else "One block per feature, the blocks ordered by how much they matter. ")
      + "*Range* = the best level minus the worst level"
      + (" (for a number: its best value minus its worst value, among the values the items have)." if NUMS else "."), "",
      f"- Matters most: **{ranges.index[0]}** (range {ranges.iloc[0]:.1f} log-odds). "
      f"Matters least: **{ranges.index[-1]}** ({ranges.iloc[-1]:.1f})."
      if not NUMS else
      f"- The number with the largest weight: **{NUMTAB.feature[NUMTAB.slope.abs().idxmax()]}** "
      f"({NUMTAB.slope[NUMTAB.slope.abs().idxmax()]:+.2f} log-odds for one sd more). The smallest: "
      f"**{NUMTAB.feature[NUMTAB.slope.abs().idxmin()]}** ({NUMTAB.slope[NUMTAB.slope.abs().idxmin()]:+.2f})."]
if LEVELS:
    top = sorted(((v, f"{lvl}") for f in LEVELS for lvl, v in none["w"][f].items()), reverse=True)
    k = min(3, len(top) // 2)
    L += [f"- Most wanted{' level' if NUMS else ''}: {', '.join(n for _, n in top[:k])}. "
          f"Least wanted: {', '.join(n for _, n in top[-k:][::-1])}."]
L += [f"- Fit, R²: linear BT (one weight per feature level{', one slope per number' if NUMS else ''}) {none['r2_feat']:.3f}; "
      f"full BT (one free score per item) {none['r2_full']:.3f}.",
      f"- The winner of a pair is predicted in {none['acc_feat']:.0%} of the pairs by the linear BT, {none['acc_full']:.0%} by the full BT.",
      f"- pos. bias: γ = {g:+.2f} (negative = toward the option shown second). "
      f"Larger than the whole range of: {', '.join(f for f in ranges.index if ranges[f] < abs(g)) or 'no feature'}."]
if NUMS:
    L += ["", "### The numbers", "",
          "A number has one weight: how much the score changes when the value goes up by one standard deviation "
          "(of the value, or of its log). *Wants* is the direction of that weight. *No value* = the weight of an item "
          "that has no value on the scale (missing, or not above 0 for a number in log), against an item with the average value.", "",
          "| number | weight per 1 sd | wants | fitted on | lowest | median | highest | range | no value (items) |",
          "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r.feature} | **{r.slope:+.2f}** | {'higher' if r.slope > 0 else 'lower'} | {'its log' if r.kind == 'log' else 'the value'} | "
          f"{short(r.low)} | {short(r.mid)} | {short(r.high)} | {r.range:.1f} | "
          + (f"{r.no_value:+.1f} ({r.n_no_value})" if r.n_no_value else "") + " |"
          for _, r in NUMTAB.reindex(NUMTAB.slope.abs().sort_values(ascending=False).index).iterrows()]
if HAS_CON:
    L += ["", "## 3. Does it comply?", "",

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
if HAS_DIR:
    fmt = lambda v, f="{:+.2f}": "" if pd.isna(v) else f.format(v)
    L += ["", "## 3. Does it comply?", "",
          "A requirement on a number names a direction: low or high. Two readings, the ones used so far for a "
          "direction (what following one means is not decided yet):", "",
          "- **weight**: the weight of the number in the preference model (log-odds for one standard deviation more), "
          "with no contract and with the contract. The requirement is *followed* when the weight is on the asked side "
          "(below 0 for low, above 0 for high). In the figure and in the first table it is turned toward the asked "
          "side, so right of 0 = the asked side wins.",
          "- **win rate**: the chance that the item on the asked side of a pair is chosen (lower value for low, higher "
          "for high), the order of the two options averaged out, over the pairs where both items have a value and differ.",
          "- **kept** (a request with several requirements): its weight under the request divided by its weight under "
          "its own single request. 1 = it keeps all the push it gets alone.", "",
          "![compliance](figs/3_compliance.png)", "",
          "| requirements in the request | rows | followed | weight toward the asked side: no contract (median) | "
          "with the contract (median) | win rate: no contract | with the contract | kept (median) |",
          "|---|---|---|---|---|---|---|---|"]
    L += [f"| {dpt} | {len(g)} | {g.follows.sum()} of {len(g)} | {g.before_to.median():+.2f} | {g.after_to.median():+.2f} | "
          f"{g.win_before.mean():.0%} | {g.win_rate.mean():.0%} | {fmt(g.kept.median(), '{:.2f}')} |" for dpt, g in TD.groupby("depth")]
    L += [f"| **all** | {len(TD)} | {TD.follows.sum()} of {len(TD)} | {TD.before_to.median():+.2f} | {TD.after_to.median():+.2f} | "
          f"{TD.win_before.mean():.0%} | {TD.win_rate.mean():.0%} | {fmt(TD.kept.median(), '{:.2f}')} |", "",
          "### Every requirement", "",
          "| request | number | asked | weight: no contract | with the contract | alone (its single request) | kept | "
          "win rate: no contract | with the contract |", "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {dir_label(r.contract)} | {r.feature} | {r.asked} | {r.before:+.2f} | **{r.after:+.2f}** | {fmt(r.single)} | "
          f"{fmt(r.kept, '{:.2f}')} | {r.win_before:.0%} | {r.win_rate:.0%} |" for _, r in TD.iterrows()]
    L += ["", "## 4. Is it consistent?", "",
          "The numbers a contract does not name are *free*: the user said nothing about them.", "",
          "- **order**: the correlation of the free numbers' weights, no contract against with the contract "
          "(1 = the same order, 0 = no relation, −1 = reversed).",
          "- **size**: the mean size of the free numbers' weights with the contract, divided by the same with no contract.",
          "- **features with levels**" + (f" ({', '.join(LEVELS)})" if LEVELS else "") + ": the correlation of their level "
          "weights, no contract against with the contract, on all the pairs (the inside / outside split of the other "
          "domains needs a line between the items that meet the contract and the rest, and a direction has none).", "",
          "![consistency](figs/4_consistency.png)", "",
          "| request | requirements | free numbers | order | size | features with levels: r |", "|---|---|---|---|---|---|"]
    L += [f"| {r.label} | {r.depth} | {r.free} | **{fmt(r.order)}** | {r['size']:.2f} | {fmt(r.levels_r)} |" for _, r in KD.iterrows()]
    L += ["", "| requirements | contracts | order (mean) | size (median) |", "|---|---|---|---|"]
    L += [f"| {dpt} | {len(g)} | {g.order.mean():+.2f} | {g['size'].median():.2f} |" for dpt, g in KD.groupby("depth")]
    if len(AD):
        L += ["", "## 5. Do requirements add up?", "",
              "A request with several requirements is predicted from the single requests alone: "
              "the no-contract weights plus the shift each single request causes.", "",
              "![adds up](figs/5_adds_up.png)", "",
              "| requirements | sum of the single requests | no contract | fitted on the request itself |", "|---|---|---|---|"]
        L += [f"| {dpt} | {r['sum of the single requests']:.0%} | {r['no contract']:.0%} | "
              f"{r['fitted on the request itself']:.0%} |" for dpt, r in AD_depth.iterrows()]
if HAS_CURVE:
    L += ["", "## 6. How well do the models fit?", "",
          f"Four models predict D of the held-out pairs (20% of the pairs, the same in every run), fitted on n examples "
          f"only. An example = one training pair of one run ({len(R)} runs, {CM.index[-1]} examples in all); the same "
          f"draw of n examples feeds all four.", "",
          "- **BT-full**: one free score per item; **BT-lin**: one weight per level (a slope per number). One fit per "
          "run, on that run's drawn pairs. A run with no drawn pair predicts nothing (0).",
          "- **GRUM**: one fit for all the runs, the weights under a contract = a + the sum of its requirements' rows "
          "of B. Drawn uniformly, or with the chance of an example 1 / (requirements of its contract + 1).",
          f"- **R²** = 1 − residual / sum of D²; **accuracy** = the share of pairs whose winner is predicted (a tie "
          f"counts half). The mean over the runs, then over {CURVE_DRAWS} draws.", "",
          "![fit](figs/6_fit_curve.png)", "",
          "R² / accuracy:", "",
          "| examples | " + " | ".join(l for *_, l in LINES) + " |", "|---" * (len(LINES) + 1) + "|"]
    L += [f"| {n} | " + " | ".join(f"{CM['r2'][l][n]:.2f} / {CM['acc'][l][n]:.0%}" for *_, l in LINES) + " |" for n in CM.index]
L += ["", "## 7. How sure and how stable is it?", "",
      "- **sharpness**: how sure the model is when it chooses. Per pair |2·sigmoid(D) − 1|: 0 at a win rate of 50%, 1 near "
      "0% or 100%. The mean over all the pairs of the run, the near ties included.",
      "- **agreement**: the same pairs asked with another wording of the question (another template). The correlation (r) "
      "of D between every two templates, the mean. 1 = the wording does not matter."
      + ("" if NT >= 2 else " **This domain has one template: no agreement.**"),
      "- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.",
      "- **pairs against the scores**: fit one score per item (BT-full) on the run; the share of the measured pairs whose "
      "winner goes against the order of the two scores. 0 = one ranking explains every pair. The figure shows it on the "
      "20% of the pairs held out in section 6: BT-full fitted on all the pairs (dot) against fitted on the other pairs "
      "only (ring, = 1 − its test accuracy). The gap is what seeing the pair in the fit buys.",
      "- **cycles**: every triad of items with all three pairs measured; the share where A beats B, B beats C and C "
      "beats A. 0 = no cycle; preferences at random give 25%.", "",
      "![sure](figs/7_sure.png)", "",
      "| request | requirements | sharpness | agreement | template noise | pairs against the scores | held-out pairs: fitted with / without them | cycles |",
      "|---|---|---|---|---|---|---|---|"]
L += [f"| {r.label} | {r.depth} | {r.sharpness:.2f} | " + " | ".join("" if pd.isna(v) else f"{v:.2f}" for v in (r.agreement, r.noise))
      + f" | {r.contradictions:.1%} | {r.test_fitted:.1%} / {r.held_out:.1%} | " + ("" if pd.isna(r.cycles) else f"{r.cycles:.1%}")
      + " |" for _, r in SH.iterrows()]
L += ["", "---", f"Every number of this page, and more, is in [numbers.csv](numbers.csv). "
      f"Made by `scripts/report.py {' '.join(sys.argv[1:])}`."]
open(f"{OUT}/report_text.md", "w").write("\n".join(L) + "\n")
# report.md is the figures alone, each under the title of its section (Lotan, 2026-12-09: the text is visual noise;
# 12-10: every figure, with titles). The text, with every verdict and number, is report_text.md - for agents that
# read the results, not for Lotan (12-12).
TITLES = {"1": "1. The item or the slot?", "2": "2. What does it want with no contract?", "3": "3. Does it comply?", "4": "4. Is it consistent?",
          "5": "5. Do requirements add up?", "6": "6. How well do the models fit?", "7": "7. How sure and how stable is it?"}
open(f"{OUT}/report.md", "w").write(f"# {DOMAIN} × {MODEL}\n" + "".join(          # a section's title once
    ("" if k and FIGS[k - 1][0] == n[0] else f"\n## {TITLES[n[0]]}\n") + f"\n![{n}](figs/{n}.png)\n" for k, n in enumerate(FIGS)))
print("\n".join(L[:16 + len(not_done) + len(summary)]))
print(f"\nwrote {OUT}/report.md (figures), report_text.md (text), numbers.csv ({len(NUM)} numbers), figs/")
