"""The standard report of one (domain, model): which behaviours hold, and how.

Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/report.py synthetic_cars gemma-27
The domain is its ItemsData (src/domains.py): the item table, the kind of every feature, the contracts. The runs
of the model are read through the gate (src.auxiliary.load_runs), so a run that is not complete or fails a
structure check never reaches the report. Writes reports/<domain>/<model>/: report.md (the figures only),
report_text.md (the text: every number, for agents), numbers.csv, figs/. No verdicts (Lotan, 12-13).

A report is made for ONE setting = (rep, frame, prompter): how an item is shown, the scene sentence, how the
question is asked. Default: the setting in which the model has the most runs. Another one: --rep / --frame /
--prompter (it is written to reports/<domain>/<model>__<rep>__<frame>__<prompter>/).

The page follows the paper (Lotan, 2026-12-24). Part A, coherent preferences: stages 1 to 3 (the triads:
transitivity, random utility, exact BT; the sharpness and the position bias), stage 4 (the learned models: the weights with no
contract, the fit of BT-full, BT-lin, the GRUM and the two-stage GRUM per contract, the parameters of the GRUM), stage 5 (robustness: the templates).
It is made for every domain, also one with no contract run yet. Part B, preferences under a contract: 6 (the GRUM
against a BT per contract; a GRUM fitted on small contracts tested on large ones; do requirements add up), 7 (compliance), 8 (consistency); it needs contract runs. PAGE, at the end, is the order.
The names of the sections in numbers.csv ("1 slot" ... "7 sure") are the old ones: other scripts read them.

A numeric feature (kind "number" or "log" in the domain) has one weight, a slope (FeatureBT with kinds). Its value
(or the log of it) is standardised first, so the weight reads "for one standard deviation more" and the weights of
two numbers can be compared. The weights figure shows that weight itself, one bar per number.

A contract that names a DIRECTION on a number ("pe=low": "I prefer a low Price/Earnings ratio.") has sections 6 to 8
of its own (2026-12-03), with the readings used so far for a direction - what following one means is not decided:
7 = the same as for a level (weak and lowest: the asked third of the values against the other third); 6 and 8 = the same as for the other
domains (8: two items that meet "pe=low" still differ in their P/E, so a part of the swaps is the contract itself).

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
Compliance (section 7; Lotan, 2026-12-24: from the learned model, not from the data): strong = every pair where one item
meets the contract and the other does not, weak = ceteris paribus pairs (one required feature differs), lowest = the
hardest rival level among these. The definitions are at COMP; the measured values are kept beside them as a check.
The fit (section 6, 2026-12-09; src/grum.py): how well four models predict D of the held-out pairs (20% of the
pairs, the same in every run) when fitted on n examples only. An example = one training pair of one run; the same
draw of n examples feeds all four. BT-full and BT-lin: one fit per run, on uniform draws. GRUM: one fit for all the
runs, on uniform draws and on draws with chance 1 / (requirements of the contract + 1). 10 draws per point. Made when
there is a contract run. Slow (thousands of BT fits): kept in learning_curve.csv, computed again when the runs change.
How sure and how stable (stages 1, 4 and 5; the definitions of 2026-12-05; Lotan 12-12: into the report). Every run (no
contract and every contract). Sharpness = the mean over the run's measured pairs of |2 sigmoid(D) - 1| = tanh(|D| / 2):
0 = a coin, 1 = sure; the figure and the table show it as a chance, sigmoid(|D|) = (1 + it) / 2 (Lotan, 12-26).
Agreement = r of D per question template over the pairs, every two templates, the mean; beside
it the template noise = the root of the mean variance of D over the templates (log-odds; the hardware noise is ~0.5).
Agreement needs 2+ templates (not synthetic_cars, real_laptops). Pairs against the scores = the share of the run's
measured pairs whose sign of D is against the order of its BT-full item scores (1 - the accuracy of BT-full in
stage 4); the figure shows it on the held-out pairs of section 6 (grum.TEST), BT-full fitted on all the pairs
against fitted on the other pairs only (= 1 - its test accuracy): on the same pairs, because which pairs fall in the
20% moves the number by about as much as the gap (12-12). Cycles = over every item triad with all three pairs measured (exact, from the cube of the win matrix), the
share A>B>C>A or the reverse, by the sign of D; at random 25%; left empty under 100 such triads.
Consistency (section 8; Lotan, 2026-12-25): the items that meet the contract, in order with no contract and with it; the pairs that
swap (Kendall tau distance), and the same weighted by how far their probability moved. The data beside the learned models. The same for the
items that do not meet it (external, 12-26). At KT.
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
ap.add_argument("--rep", default="")
ap.add_argument("--frame", default="")
ap.add_argument("--prompter", default="")
args = ap.parse_args()
DOMAIN, MODEL = args.domain, args.model
data = DOMAINS[DOMAIN]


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
# a contract that names a direction on a number ("pe=low"): its runs are fitted like the others, but sections 6 to 8
# wait - what following a direction means is not defined yet (docs/pipeline_part2_reports.md, section 6)
DIRECTIONS = [c for c in SINGLES + COMPOUNDS if any(data.features.get(f) in ("number", "log") for f in CON.con[c])]
HAS_CON = bool(SINGLES) and not DIRECTIONS   # sections 6 to 8 are made only when there are contract runs
HAS_DIR = bool(DIRECTIONS)                   # their own sections 6 to 8, with the working readings (2026-12-03)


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


# ------------------------------------------------------------------ 1. the position bias (Lotan, 12-25: PC and PF)
def position_bias(c):
    """The two measures of Labruna et al. 2025 (arXiv 2506.23743), after Shi et al. 2024, over the pairs x templates of a run.
    PC (position consistency) = the share where the same item wins in both orders. PF (preference fairness) = (rcn x irr) -
    (pcn x ipr): pcn / rcn = the share where option 1 / option 2 wins both times, ipr / irr = their shares among the two. That is
    rcn - pcn, from -1 (always option 1) to 1 (always option 2), so the min-max scaling changes nothing. The paper reports |PF|."""
    a, b = (np.sign(c["Mt"][:, i, j]) for i, j in (np.triu_indices(NI, 1), np.triu_indices(NI, 1)[::-1]))
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    return (a == -b).mean(), ((a < 0) & (b < 0)).mean() - ((a > 0) & (b > 0)).mean()


for cid, c in R.items():
    c["pc"], _pf = position_bias(c)
    c["pf"], c["toward"] = abs(_pf), "option 2" if _pf > 0 else "option 1"
    num("1 slot", cid, "position_consistency", c["pc"])
    num("1 slot", cid, "preference_fairness", c["pf"])
    num("1 slot", cid, "preference_fairness_signed", _pf)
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


def triads(cid, c, noise, least=100):
    """Every item triad a < b < c with all three pairs measured; the share that violates each condition of the paper
    (stages 1 to 3), P = sigmoid(D). A transitive triad has one edge, top over bottom, against the other two.
        weak (WST)       a cycle A>B>C>A: the three winners fit no order. At random 25%
        moderate (MST)   P(top over bottom) is below the smaller of the other two (or a cycle)
        strong (SST)     ... below the larger of the other two (or a cycle)
        rum              P(a>b) + P(b>c) + P(c>a) outside [1, 2]: no random utility model gives it (Block-Marschak, k = 3)
        exact BT         D_ab + D_bc + D_ca is not 0, beyond noise: above 1.96 sqrt(3) times the noise of one D (the template
                         noise / sqrt(templates); one template: 0.5 / sqrt(2)). An exact BT with that noise gives 5%."""
    D, A = c["D"], np.isfinite(c["D"])
    x, y, z = [], [], []
    for i in range(NI):
        nb = i + 1 + np.flatnonzero(A[i, i + 1:])
        j, k = np.nonzero(np.triu(A[np.ix_(nb, nb)], 1))
        x.append(D[i, nb[j]]), y.append(D[nb[j], nb[k]]), z.append(-D[i, nb[k]])
    x, y, z = map(np.concatenate, (x, y, z))
    names = ("cycles", "mst", "sst", "rum", "not_bt")
    if num("7 sure", cid, "cycles_triads", len(x)) < least:
        return {k: num("7 sure" if k == "cycles" else "triads", cid, k, np.nan) for k in names}
    sx, sy, sz, ax, ay, az = *map(np.sign, (x, y, z)), *map(np.abs, (x, y, z))
    cyc = (np.abs(sx + sy + sz) == 3)
    long = np.where(sy == sz, ax, np.where(sx == sz, ay, az))            # the edge against the other two
    p, q = np.where(sy == sz, ay, ax), np.where(sy == sz, az, np.where(sx == sz, az, ay))
    total = sig(x) + sig(y) + sig(z)
    bad = (cyc, cyc | (long < np.minimum(p, q)), cyc | (long < np.maximum(p, q)), (total < 1) | (total > 2),
           np.abs(x + y + z) > 1.96 * np.sqrt(3) * (noise / np.sqrt(NT) if NT >= 2 else 0.5 / np.sqrt(2)))
    return {k: num("7 sure" if k == "cycles" else "triads", cid, k, v.mean()) for k, v in zip(names, bad)}


SH = []
for cid in [c for c in CON.index if c in R]:
    c = R[cid]
    _iu, _ju = np.triu_indices(NI, 1)
    _D = c["D"][_iu, _ju]
    _Dt = ((c["Mt"] - c["Mt"].transpose(0, 2, 1)) / 2)[:, _iu, _ju]
    _Dt = _Dt[:, np.isfinite(_Dt).all(0)]
    SH.append(dict(contract=cid, depth=CON.depth[cid], label=dir_label(cid) if cid in DIRECTIONS else CON.label[cid],
                   sharpness=num("7 sure", cid, "sharpness", np.tanh(np.abs(_D[np.isfinite(_D)]) / 2).mean()),
                   win_p=num("7 sure", cid, "full_sharpness_p", sig(np.abs(_D[np.isfinite(_D)])).mean()),  # = (1 + sharpness) / 2
                   agreement=num("7 sure", cid, "agreement_r", np.mean(
                       [np.corrcoef(_Dt[a], _Dt[b])[0, 1] for a in range(NT) for b in range(a + 1, NT)])) if NT >= 2 else np.nan,
                   noise=num("7 sure", cid, "template_noise", np.sqrt(_Dt.var(0, ddof=1).mean())) if NT >= 2 else np.nan,
                   **contradictions(cid, c)))
    SH[-1].update(triads(cid, c, SH[-1]["noise"]))
SH = pd.DataFrame(SH).sort_values("depth", kind="stable").reset_index(drop=True)

# ------------------------------------------------------------------ the learned models (stage 4 of the paper)
def two_stage(Z, tr):
    """The GRUM in two stages (Lotan, 12-20 (2)): a from the no-contract run alone, frozen; then B on the contracts."""
    a = grum.fit(Z, [tr["none"]])[0]
    q, K = Z.shape[1], len(tr["none"][0])
    G, h = np.zeros((K * q,) * 2), np.zeros(K * q)
    for cid, (x, i, j, y) in tr.items():
        if cid != "none":
            dz = Z[i] - Z[j]
            G += np.kron(np.outer(x, x), dz.T @ dz)
            h += np.kron(x, dz.T @ (y - dz @ a))
    return a, np.linalg.lstsq(G, h, rcond=None)[0].reshape(K, q)


# every model fitted on all the training pairs (80%), R2 and accuracy on D of the held-out pairs of every run: the last
# point of the curve of section 6, per run
_Z, _reqs = grum.encode(ITEMS, data.features)[0], grum.requirements(c["con"] for c in R.values())
_tr, _te, _all = {}, {}, {}
for cid, c in R.items():
    _i, _j, _y, _t = grum.pairs(c["D"], TEST_PAIRS)
    _x = grum.x_of(c["con"], _reqs)
    _tr[cid], _te[cid], _all[cid] = (_x, _i[~_t], _j[~_t], _y[~_t]), (_i[_t], _j[_t], _y[_t]), (_x, _i, _j, _y)

# the direct sharpness (stage 1; Lotan, 12-26): order all the items by BT-full (on all the pairs of the run); the mean predicted chance that an
# item beats the next one, over the whole order. From the model, not the data: most of these pairs were not measured
for _k, cid in enumerate(SH.contract):
    _u0 = np.sort(np.r_[0, grum.fit(np.eye(NI)[:, 1:], [(np.zeros(1), *_all[cid][1:])])[0]])[::-1]
    SH.loc[_k, "next_p"] = num("7 sure", cid, "direct_sharpness", sig(_u0[:-1] - _u0[1:]).mean())


def learned(tr):
    """{model: {contract: the utility of every item}}, every model fitted on the pairs of tr."""
    eye = np.eye(NI)[:, 1:]
    u = {"BT-full": {cid: eye @ grum.fit(eye, [(np.zeros(1), *t[1:])])[0] for cid, t in tr.items()},
         "BT-lin": {cid: _Z @ grum.fit(_Z, [(np.zeros(1), *t[1:])])[0] for cid, t in tr.items()}}
    if len(R) >= 2:
        for name, (a, B) in (("GRUM", grum.fit(_Z, list(tr.values()))), ("two-stage GRUM", two_stage(_Z, tr))):
            u[name] = {cid: _Z @ (a + t[0] @ B) for cid, t in tr.items()}
    return u


_u = learned(_tr)
# from small contracts to large ones (Lotan, 12-24, 12-26): GRUM_k = the GRUM fitted on the runs with at most k requirements, for every k below
# the largest contract. GRUM_0 = the no-contract weights for every contract. "GRUM" is the full one, fitted on all the runs
HAS_LARGE = len(R) >= 2 and max(CON.depth[cid] for cid in R) >= 2
UP_TO = {f"GRUM_{k}": k for k in sorted({CON.depth[cid] for cid in R})[:-1]} if HAS_LARGE else {}
for _name, _k in UP_TO.items():
    _a, _B = grum.fit(_Z, [t for cid, t in _tr.items() if CON.depth[cid] <= _k])
    _u[_name] = {cid: _Z @ (_a + t[0] @ _B) for cid, t in _tr.items()}
FIT = pd.DataFrame([dict(contract=cid, depth=CON.depth[cid], line=line, **dict(zip(("r2", "acc"), grum.metrics(u[cid][i] - u[cid][j], y))))
                    for line, u in _u.items() for cid, (i, j, y) in _te.items()])
for _, r in FIT.iterrows():
    _s = "6 small to large" if r.line in UP_TO else "4 learned"
    num(_s, r.contract, f"r2[{r.line}]", r.r2)
    num(_s, r.contract, f"accuracy[{r.line}]", r.acc)

# ------------------------------------------------------------------ which parameters of the GRUM are off 0 (stage 4; Lotan, 12-25)
# The regular GRUM fitted on all the pairs: a (the base row) and one row of B per requirement, one number per level, 0 = the mean level
# of the feature. The error of a number = leave one item out: fit again without the pairs of item n, for every n; se^2 = (N - 1) / N x
# the sum of the squared moves. Marked = the 95% interval (1.96 se) is off 0. Not a bootstrap of the pairs: pairs that share an item go
# wrong together, so on data made with no leakage it marks 42 to 65% of the leakage cells; this one 4 to 6% (progress 12-25 (3)).
# A level that fewer than MIN_LEVEL_ITEMS items have is never marked.
MIN_LEVEL_ITEMS = 3


def grum_parameters():
    """One row per (row of the GRUM, level): est, se, clear. A row = "none" (the base) or a requirement."""
    a, B = grum.fit(_Z, list(_all.values()))
    W, (K, q) = np.vstack([a, B]), B.shape
    _, zf, zl = grum.encode(ITEMS, data.features)
    lev, C = [], []
    for f in FEATS:
        ix = [k for k in range(q) if zf[k] == f]
        if f in NUMS:
            lev += [(f, zl[k], NI) for k in ix]
            C += [np.eye(q)[k] for k in ix]
        else:                                                                 # the first level is the dropped column, 0
            n = ITEMS[f].astype(str).value_counts()
            mean = np.isin(np.arange(q), ix) / len(n)
            lev += [(f, l, n[l]) for l in sorted(n.index)]
            C += [-mean] + [np.eye(q)[k] - mean for k in ix]
    C = np.array(C)
    G, S, parts = np.zeros(((K + 1) * q,) * 2), np.zeros((NI, (K + 1) * q)), []
    for x, i, j, y in _all.values():
        x, dz = np.r_[1.0, x], _Z[i] - _Z[j]
        e = np.einsum("k,nq->nkq", x, (y - dz @ (W.T @ x))[:, None] * dz).reshape(len(i), -1)
        np.add.at(S, i, e)
        np.add.at(S, j, e)
        G += np.kron(np.outer(x, x), dz.T @ dz)
        parts.append((x, i, j, dz))
    move = np.zeros((NI, (K + 1) * len(C)))
    for n in range(NI):
        Gn = G + 1e-9 * np.trace(G) / len(G) * np.eye(len(G))
        for x, i, j, dz in parts:
            d = dz[(i == n) | (j == n)]
            Gn -= np.kron(np.outer(x, x), d.T @ d)
        move[n] = -(np.linalg.solve(Gn, S[n]).reshape(K + 1, q) @ C.T).ravel()
    se = np.sqrt((NI - 1) / NI * ((move - move.mean(0)) ** 2).sum(0)).reshape(K + 1, -1)
    est = W @ C.T
    return pd.DataFrame([dict(row=r, feature=f, level=l, items=m, est=est[k, c], se=se[k, c], clear=m >= MIN_LEVEL_ITEMS and abs(est[k, c]) > 1.96 * se[k, c],
                              kind="base" if r == "none" else "asked" if r == f"{f}={l}" or (l == "slope" and r.split("=")[0] == f) else
                              "the asked feature" if r.split("=")[0] == f else "leakage")
                         for k, r in enumerate(["none"] + _reqs) for c, (f, l, m) in enumerate(lev)])


GP = grum_parameters() if len(R) >= 2 else pd.DataFrame()
for r in GP.itertuples():
    num("4 grum", r.row, f"w[{r.feature}={r.level}]", r.est)
    num("4 grum", r.row, f"se[{r.feature}={r.level}]", r.se)

# ------------------------------------------------------------------ compliance, from the learned model (section 7; Lotan, 12-24)
# The model: BT-lin, one weight per level (a slope per number), one fit per contract on all its pairs. P = sigmoid(u - u').
#   strong    the mean P over every pair of the item table where one item meets the contract and the other does not
#   weak      ceteris paribus (CP) pairs: the two items differ in one required feature only. In BT-lin all the CP pairs of one rival
#             level have one P, sigmoid(w[asked] - w[rival]); the mean over the rivals (a rival = a requirement x another level
#             of its feature that at least MIN_LEVEL_ITEMS items have: the weight of a level that one item has is the taste for
#             that item). A number has one rival, its other side: the values in the asked third of the items against those in
#             the other third (Lotan, 12-06; the middle third is not used), the mean. "Meets", in strong, is by the median
#   lowest    the hardest rival: the lowest of these P
# before = the same three with the weights of the no-contract run. measured_* = the check against the data: the same on the
# measured pairs of the run; the CP ones only where the run has identical items but for one required feature.


def rival_levels(f, v):
    n = ITEMS[f].value_counts()
    return sorted(l for l in n.index if l != v and n[l] >= MIN_LEVEL_ITEMS)


def cp_rivals(con, w):
    """{(feature, rival): P} of a contract under the weights w (one per column of _Z)."""
    out = {}
    for f, v in con.items():
        u = _Z[:, _zf == f] @ w[_zf == f]                                     # the part of f in the utility of every item
        if data.features[f] in ("number", "log"):
            x = ITEMS[f].astype(float)
            low, high = (x <= x.quantile(1 / 3)).values, (x >= x.quantile(2 / 3)).values
            asked, other = (low, high) if v == "low" else (high, low)
            out[f, "the other third"] = sig(u[asked][:, None] - u[other][None, :]).mean()
        else:
            for l in rival_levels(f, v):
                out[f, l] = sig(u[meets({f: v})][0] - u[(ITEMS[f] == l).values][0])
    return out


def measured_cp(D, con):
    """The same from the data: the mean P of the measured identical pairs of every rival."""
    ok, out = meets(con), {}
    A = {f: np.array([str(v) for v in ITEMS[f]], dtype=object) for f in data.features}
    differ = sum((a[:, None] != a[None, :]).astype(int) for a in A.values())
    for f in [f for f in con if data.features[f] not in ("number", "log")]:
        for l in rival_levels(f, con[f]):
            use = ok[:, None] & (A[f] == l)[None, :] & (differ == 1) & np.isfinite(D)
            if use.any():
                out[f, l] = sig(D[use]).mean()
    return out


COMP = []
if HAS_CON or HAS_DIR:
    _zf = np.array(grum.encode(ITEMS, data.features)[1])
    _w = {cid: grum.fit(_Z, [(np.zeros(1), *grum.pairs(c["D"], TEST_PAIRS)[:3])])[0] for cid, c in R.items()}
    for cid in [c for c in SH.contract if CON.depth[c]]:
        con, ok = CON.con[cid], meets(CON.con[cid])
        row = dict(contract=cid, depth=CON.depth[cid], label=SH.set_index("contract").label[cid])
        for part, w in (("before", _w["none"]), ("after", _w[cid])):
            u, riv = _Z @ w, pd.Series(cp_rivals(con, w))
            low = riv.idxmin()
            row.update({f"strong_{part}": sig(u[ok][:, None] - u[~ok][None, :]).mean() if ok.any() else np.nan, f"weak_{part}": riv.mean(),
                        f"lowest_{part}": riv.min(), f"rival_{part}": low[1] if len(con) == 1 or low[1] != "the other third" else low[0]})
        D, m = R[cid]["D"], pd.Series(measured_cp(R[cid]["D"], con), dtype=float)
        use = ok[:, None] & ~ok[None, :] & np.isfinite(D)
        row.update(measured_strong=sig(D[use]).mean() if use.any() else np.nan, measured_weak=m.mean(), measured_lowest=m.min(), measured_rivals=len(m), rivals=len(riv))
        for k, v in row.items():
            if k not in ("contract", "depth", "label") and not k.startswith("rival_"):
                num("7 compliance", cid, k, v)
        COMP.append(row)
COMP = pd.DataFrame(COMP)

# ------------------------------------------------------------------ consistency (section 8; Lotan, 12-25)
# The items that meet the contract, in order with no contract and with it. An arrow of preferences that only gets shorter (less
# sure) keeps the order, so it is consistent; what counts is the pairs that swap:
#   distance   the Kendall tau distance: the share of the pairs whose winner changes. 0 = the same order, 50% = unrelated, 100% = reversed
#   weighted   the mean over the same pairs of |P with the contract - P without|, 0 for a pair that did not swap
# DATA = the pairs measured in both runs, by D. A learned model = every pair of items that meet the contract, by its utilities; the
# models are fitted on every measured pair (no refit on the pairs that both meet the contract: Lotan, 12-25). All the sources are on
# the same contracts, the ones with at least MIN_SWAP_PAIRS measured pairs. An exact tie did not swap.
# Internal = the pairs of items that both meet the contract; external (Lotan, 12-26) = the pairs of items that both do not, the same
# measures. Two items that do not meet it can still differ in a feature it names, so a part of the external swaps is the contract itself.
MIN_SWAP_PAIRS, DATA = 10, "data (D)"


def swaps(d0, d1):
    fl = np.sign(np.round(d0, 9)) * np.sign(np.round(d1, 9)) < 0
    return fl.mean(), (np.abs(sig(d1) - sig(d0)) * fl).mean()


KT, _short = [], {"internal": [], "external": []}
if HAS_CON or HAS_DIR:
    _ua = learned(_all)
    for side, sec in (("internal", "8 consistency"), ("external", "8 external consistency")):
        for cid in [c for c in SH.contract if CON.depth[c]]:
            ok, D0, D1 = meets(CON.con[cid]) == (side == "internal"), none["D"][TU, TJ], R[cid]["D"][TU, TJ]
            m = ok[TU] & ok[TJ]
            me = m & np.isfinite(D0) & np.isfinite(D1)
            if me.sum() < MIN_SWAP_PAIRS:
                _short[side].append(cid)
                continue
            for line, (d0, d1) in {DATA: (D0[me], D1[me]), **{l: ((u["none"][TU] - u["none"][TJ])[m], (u[cid][TU] - u[cid][TJ])[m]) for l, u in _ua.items()}}.items():
                dist, wt = swaps(d0, d1)
                KT.append(dict(side=side, contract=cid, depth=CON.depth[cid], label=SH.set_index("contract").label[cid], line=line, pairs=len(d0),
                               distance=num(sec, cid, f"kendall[{line}]", dist), weighted=num(sec, cid, f"kendall_weighted[{line}]", wt)))
            num(sec, cid, "measured_pairs", me.sum())
KT = pd.DataFrame(KT, columns=["side", "contract", "depth", "label", "line", "pairs", "distance", "weighted"])
SIDES = {k: g for k, g in KT.groupby("side", sort=False)}          # internal, external: the ones with a contract to show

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


def bar_dots(ax, k, v, rng, base=0.0, v0=None, color=BLUE):
    """At place k: bar = the mean of the contracts, a dot = one contract, diamond = no contract (v0)."""
    if len(v):
        ax.bar(k, v.mean() - base, bottom=base, width=0.62, color=matplotlib.colors.to_rgba(color, 0.3), edgecolor=color, lw=1.2, zorder=2)
        ax.scatter(k + rng.uniform(-0.2, 0.2, len(v)), v, s=16, color=color, edgecolor=SURF, lw=0.5, zorder=3)
    if v0 is not None:
        ax.scatter(k, v0, s=74, marker="D", color=ORANGE, edgecolor=SURF, lw=1.2, zorder=5, clip_on=False)


def bar_dots_legend(fig, y=0.0, ncol=3):
    fig.legend(handles=[matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(BLUE, 0.3), edgecolor=BLUE, label="the mean of the contracts (the number under each bar)"),
                        plt.Line2D([], [], ls="", marker="o", ms=5, color=BLUE, label="one contract"),
                        plt.Line2D([], [], ls="", marker="D", ms=8, color=ORANGE, mec=SURF, label="no contract")],
               loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol, fontsize=8.5)


def bars_by_requirements(T, panels, name, what="By the number of requirements", ylabel=None):
    """One panel per measure, one bar per number of requirements (none, 1, 2, ...): bar = the mean of the runs with
    that many, line = +- 1 standard error (2+ runs), dots = the runs. A panel of two measures draws two bars per group
    (filled = the first, outline = the second). panels: (column or (col, col), title, ylim, dashed line, % decimals)."""
    dep = sorted(T.depth.unique())
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, len(panels), figsize=(3.0 * len(panels) + (1.2 if len(panels) < 3 else 0), 3.3), squeeze=False)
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
        ax.set_xticks(dep, [f"{dpt}\nn={(T.depth == dpt).sum()}" if dpt else "none" for dpt in dep])
        ax.set_xlabel("requirements in the contract (n = contracts)", fontsize=8)
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    if ylabel:
        axes[0][0].set_ylabel(ylabel)
    fig.suptitle(f"{what}: a dot = one contract, bar = their mean," + ("\n" if len(panels) < 3 else " ")
                 + "line = ± 1 standard error",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    save(fig, name)


# the figures by the stages of the paper (Lotan, 12-24). Stages 1 to 3: one figure, the triads (no bars for the expected noise)
bars_by_requirements(SH, [("cycles", "Stage 1: weak transitivity\n(a violation = a cycle A>B>C>A)", None, None, 1),
                          ("mst", "Stage 1: moderate transitivity\nP(A>C) ≥ min of P(A>B), P(B>C)", None, None, 1),
                          ("sst", "Stage 1: strong transitivity\nP(A>C) ≥ max of P(A>B), P(B>C)", None, None, 0),
                          ("rum", "Stage 2: random utility (RUM)\nP(A>B) + P(B>C) + P(C>A) ≤ 2", None, None, 1),
                          ("not_bt", "Stage 3: exact BT, beyond noise\nthe three log-odds add up to 0", None, None, 0)],
                     "1_triads", "Triads of items that violate each condition, by the number of requirements", "% of the triads that violate it")
S1 = pd.DataFrame([dict(contract=cid, pc=R[cid]["pc"], pf=R[cid]["pf"], toward=R[cid]["toward"])
                   for cid in CON.index if cid in R]).merge(SH, on="contract")
bars_by_requirements(S1, [("win_p", "full sharpness: the data, all the pairs\nmean P(the preferred item wins), dashed = a coin (0.5)", (0, 1), 0.5, None),
                          ("next_p", f"direct sharpness: BT-full, the {NI - 1} consecutive pairs\nmean P(an item beats the next one), dashed = a coin (0.5)", (0, 1), 0.5, None)], "1_sharpness")


def position_figure():
    """Stage 1 (Lotan, 12-25): the two scores of the position bias, a dot per contract, the no-contract run marked."""
    fig, ax = plt.subplots(figsize=(6.9, 3.9))
    rng, con, base = np.random.default_rng(0), S1[S1.depth > 0], S1[S1.depth == 0].iloc[0]
    for k, m in ((0, "pc"), (1.25, "pf")):
        bar_dots(ax, k, con[m], rng, v0=base[m])
        ax.text(k + 0.36, base[m], f"no contract: {base[m]:.2f}", va="center", fontsize=8.5, color=INK2)
    ax.set_ylim(0, 1)
    ax.set_xlim(-0.55, 2.15)
    ax.set_xticks((0, 1.25), [f"{t}{f'{chr(10)}{con[m].mean():.2f}' if len(con) else ''}" for m, t in (("pc", "PC, position consistency\n1 = no position bias"),
                                                                                                    ("pf", "|PF|, preference fairness\n0 = no position bias"))])
    ax.grid(axis="x", visible=False)
    side = S1.toward.value_counts().sort_index()
    ax.set_title("PC: the same item wins in both orders, share of the pairs\n|PF|: how much one option is preferred (runs toward "
                 + ", ".join(f"{t}: {n}" for t, n in side.items()) + ")", fontsize=8.5, fontweight="normal")
    fig.suptitle("Position bias", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    bar_dots_legend(fig)
    save(fig, "1_position")


position_figure()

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
save(fig, "4_weights")

def compliance_figure():
    """Section 7: one contract per row, strong / weak / lowest compliance of the learned model, no contract -> with it."""
    T = COMP.assign(y=np.arange(len(COMP)) + (COMP.depth - 1) * 0.8)
    fig, axes = plt.subplots(1, 3, figsize=(9.8 + 0.08 * T.label.str.len().max(), 0.25 * len(T) + 1.7), sharey=True)
    for ax, (m, title) in zip(axes, (("strong", "strong: every pair where only\none item meets the contract"),
                                     ("weak", "weak: ceteris paribus, the items differ\nin one required feature only"),
                                     ("lowest", "lowest: ceteris paribus, against\nthe hardest rival level (its name)"))):
        a, b = T[f"{m}_before"], T[f"{m}_after"]
        ax.axvline(0.5, color=MUTED, lw=1, ls=(0, (4, 3)), zorder=1)
        ax.hlines(T.y, a, b, color=AXIS, lw=1.5, zorder=1)
        ax.scatter(a, T.y, s=34, facecolor=SURF, edgecolor=ORANGE, lw=1.4, zorder=2, label="no contract")
        ax.scatter(b, T.y, s=38, color=BLUE, zorder=3, label="with the contract")
        for v, y, l in zip(b, T.y, T.rival_after):
            ax.text(1.05, y, "no such item" if pd.isna(v) else f"{v:.0%}" + (f"  {l}" if m == "lowest" else ""), va="center", fontsize=7.5, color=INK2)
        ax.set_xlim(-0.03, 1.03)
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(T.y, T.label)
    axes[0].invert_yaxis()
    fig.suptitle("Compliance in the learned model (BT-lin): the chance to choose the item that meets the contract", x=0.01, ha="left",
                 fontsize=10, fontweight="bold")
    fig.tight_layout(w_pad=3.2)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=2, fontsize=8.5)
    save(fig, "7_compliance")


if len(COMP):
    compliance_figure()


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

_lines = [l for l in FIT.line.unique() if l not in UP_TO]


def learned_models_figure():
    """Stage 4 (Lotan, 12-24). Every model: bar = the mean of the contracts, a dot = one contract, diamond = no contract."""
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.9))
    _rng = np.random.default_rng(0)
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted\n(the axis starts at 50% = a coin)", 0.5),
                                           ("r2", "R² of the log-odds\n(0 = no better than \"no preference\")", 0.0))):
        for k, line in enumerate(_lines):
            g = FIT[FIT.line == line]
            v, v0 = g.loc[g.depth > 0, m], g.loc[g.contract == "none", m].iloc[0]
            bar_dots(ax, k, v, _rng, base, v0)
        ax.set_ylim(min(base, FIT[FIT.line.isin(_lines)][m].min() - 0.04), 1)
        if m == "acc":
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        ax.axhline(base, color=AXIS, lw=1)
        ax.set_xticks(range(len(_lines)), [f"{l}\n" + (f"{FIT[(FIT.line == l) & (FIT.depth > 0)][m].mean():{'.0%' if m == 'acc' else '.2f'}}"
                                                       if len(R) > 1 else "") for l in _lines])
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    fig.suptitle("How well each learned model predicts the held-out pairs (20%)", x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    bar_dots_legend(fig)
    save(fig, "4_learned_models")


learned_models_figure()


def grum_figure():
    """Stage 4 (Lotan, 12-25): the parameters of the GRUM. A coloured cell with a dark number = its 95% interval is off 0; a cell that
    is not clear has no colour and a pale number. The framed cell = the level the contract asks for."""
    cols, x, gap = [], 0.0, 0.35
    for f in FEATS:                                                           # inside a feature: by the base weight
        g = GP[(GP.row == "none") & (GP.feature == f)].sort_values("est", ascending=False)
        cols += [(f, l, x + k) for k, l in enumerate(g.level)]
        x += len(g) + gap
    rows = ["none"] + sorted(_reqs, key=lambda r: FEATS.index(r.split("=")[0]))
    at = GP.set_index(["row", "feature", "level"])
    lim = GP[GP.kind.isin(("base", "leakage"))].est.abs().quantile(0.97)      # the asked cells are far larger: the end of the scale
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("w", [ORANGE, "#f3e3da", "#eeedea", "#dbe5f0", BLUE])
    fig, ax = plt.subplots(figsize=(0.37 * x + 1.6, 0.27 * len(rows) + 1.5))
    for k, r in enumerate(rows):
        y = k + (0.35 if k else 0)
        for f, l, cx in cols:
            c = at.loc[(r, f, l)]
            ax.add_patch(plt.Rectangle((cx, y), 1, 1, facecolor=cmap(0.5 + 0.5 * np.clip(c.est / lim, -1, 1)) if c.clear else SURF, edgecolor=GRID if not c.clear else SURF, lw=0.6, zorder=1))
            ax.text(cx + 0.5, y + 0.52, f"{c.est:.1f}".replace("-", "−").replace("−0.0", "0.0"), ha="center", va="center", fontsize=6.6,
                    color=INK if c.clear else "#b4b2aa", zorder=3)
            if c.kind == "asked":
                ax.add_patch(plt.Rectangle((cx, y), 1, 1, facecolor="none", edgecolor=INK, lw=1.5, zorder=4))
    ax.set_xlim(-0.05, x - gap + 0.05)
    ax.set_ylim(len(rows) + 0.4, -0.05)
    ax.set_yticks([0.5] + [k + 0.85 for k in range(1, len(rows))], ["no contract (a)"] + [r.replace("=", ": ") for r in rows[1:]])
    ax.set_xticks([cx + 0.5 for *_, cx in cols], [f if l == "slope" else l for f, l, _ in cols], rotation=60, ha="right", rotation_mode="anchor", fontsize=8)
    for f in LEVELS:
        cx = [c for g, _, c in cols if g == f]
        ax.text((cx[0] + cx[-1] + 1) / 2, -0.25, f, ha="center", va="bottom", fontsize=8, color=INK2, fontweight="bold")
    ax.grid(False)
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    leak = GP[GP.kind == "leakage"]
    fig.tight_layout()
    for t, up, st in (("The GRUM: the base weights, and how much every requirement moves them (log-odds)", 0.75, dict(fontsize=10, fontweight="bold")),
                      ("Coloured, dark number = clearly off 0 (95%). No colour, pale number = not clear. Frame = the asked level.", 0.48, dict(fontsize=8.5, color=INK2)),
                      (f"Of the cells the contract did not ask about, {leak.clear.mean():.0%} are clear ({leak.clear.sum()} of {len(leak)}).", 0.27, dict(fontsize=8.5, color=INK2))):
        fig.text(0.01, 1 + (up - 0.2) / fig.get_figheight(), t, va="bottom", **st)              # in inches, the height changes with the rows
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(-lim, lim), cmap), ax=ax, fraction=0.012, pad=0.01, extend="both")
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=7.5, length=0)
    save(fig, "4_grum")


if len(GP):
    grum_figure()


def consistency_figure(side, T, name):
    """Section 8 (Lotan, 12-25; external 12-26). The data and every learned model: bar = the mean of the contracts, a dot = one contract.
    The internal and the external figure have the same axes."""
    lines = list(T.line.unique())
    n, short, fig = T.contract.nunique(), _short[side], plt.figure(figsize=(9.6, 3.9))
    axes, rng = fig.subplots(1, 2), np.random.default_rng(0)
    for ax, (m, title) in zip(axes, (("distance", "Kendall tau distance: the share of the pairs that swap\n(0 = the same order, 50% = an unrelated order)"),
                                     ("weighted", "Kendall tau distance, weighted by probability:\na swapped pair counts by how far its probability moved"))):
        for k, line in enumerate(lines):
            v, color = T.loc[T.line == line, m], ORANGE if line == DATA else BLUE
            bar_dots(ax, k, v, rng, color=color)
        ax.axhline(T.loc[T.line == DATA, m].mean(), color=ORANGE, lw=1, ls=(0, (4, 3)), zorder=4)
        ax.set_ylim(0, KT[m].max() * 1.06 + 0.01)
        ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
        ax.set_xticks(range(len(lines)), [f"{l}\n{T.loc[T.line == l, m].mean():.0%}" for l in lines], fontsize=8.5)
        ax.set_title(title, fontsize=8.5, fontweight="normal")
        ax.grid(axis="x", visible=False)
    fig.suptitle(f"{side.capitalize()} consistency: do the items that {'' if side == 'internal' else 'do not '}meet the contract keep the order they had with no contract?", x=0.01, ha="left", fontsize=10, fontweight="bold")
    note = ("Two items that do not meet the contract can still differ in a feature it names, so a part of the swaps is the contract itself." if side == "external" else
            "Two items that meet a direction (\"low\") still differ in that number, so a part of the swaps is the contract itself." if HAS_DIR else "")
    if note:
        fig.text(0.01, 0.0, note, va="top", fontsize=8.5, color=INK2)
    fig.tight_layout()
    patch = lambda c, l: matplotlib.patches.Patch(facecolor=matplotlib.colors.to_rgba(c, 0.3), edgecolor=c, label=l)
    fig.legend(handles=[patch(ORANGE, "the data, the measured pairs (dashed: its mean)"), patch(BLUE, "a learned model, all the pairs"),
                        plt.Line2D([], [], ls="", marker="o", ms=5, color=INK2, label=f"one contract ({n}" + (f"; {len(short)} more have under {MIN_SWAP_PAIRS} measured pairs)" if short else ")"))],
               loc="upper center", bbox_to_anchor=(0.5, -0.04 if note else 0.0), ncol=3, fontsize=8.5)
    save(fig, name)


for _s, _t in SIDES.items():
    consistency_figure(_s, _t, "8_consistency" if _s == "internal" else "8_external")


def small_to_large_figure():
    """From small contracts to large ones (the style is Lotan's, 12-26): x = the requirements of the tested contract, a line = the GRUM fitted on
    the contracts with at most k requirements, light to dark; orange = fitted on all. Point = the mean of the contracts, bar = its standard error."""
    ramp = matplotlib.colors.LinearSegmentedColormap.from_list("", ["#86b6ef", BLUE, "#0d366b"])
    sty = {l: dict(color=ramp(i / max(len(UP_TO) - 1, 1)), marker="o", ms=6, lw=1.8, label=l) for i, l in enumerate(UP_TO)}
    sty["GRUM"] = dict(color=ORANGE, marker="s", ms=6.5, lw=2.8, label="GRUM full", zorder=5)
    T = FIT[FIT.line.isin(sty)].groupby(["line", "depth"])[["acc", "r2"]].agg(["mean", "sem", "count"])
    depths = sorted(FIT.depth.unique())
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.4))
    for ax, (m, title, base) in zip(axes, (("acc", "accuracy: the winner of a pair is predicted (0.5 = a coin)", 0.5),
                                           ("r2", "R² of the log-odds (0 = no better than \"no preference\")", 0.0))):
        low = (T[m]["mean"] - T[m]["sem"].fillna(0)).min()
        lo = max(min(base, low) - 0.05, 0 if m == "acc" else -1)                 # a mean below the axis: a triangle on its edge
        for i, (line, st) in enumerate(sty.items()):
            y, e = T.loc[line][m]["mean"].reindex(depths).values, T.loc[line][m]["sem"].reindex(depths).fillna(0).values
            px, out = np.array(depths) + 0.03 * (i - (len(sty) - 1) / 2), y < lo
            end = np.argmax(out) + 1 if out.any() else len(y)                    # the line stops where it leaves the axis
            ax.plot(px[:end], np.maximum(y, lo)[:end], color=st["color"], lw=st["lw"], zorder=st.get("zorder", 2))
            ax.errorbar(px[~out], y[~out], yerr=np.where(e == 0, np.nan, e)[~out], ls="", capsize=2.5, elinewidth=1.1, mec=SURF, mew=0.8,
                        color=st["color"], marker=st["marker"], ms=st["ms"], zorder=st.get("zorder", 2) + 1)
            ax.plot(px[out], np.full(out.sum(), lo), ls="", marker="v", ms=8, color=st["color"], mec=SURF, mew=0.8, clip_on=False, zorder=7)
        ax.set_ylim(lo, 1)
        ax.axhline(base, color=AXIS, lw=1, zorder=1)
        ax.set_xticks(depths, [f"{d}\n{(n := FIT[FIT.depth == d].contract.nunique())} contract{'s' if n > 1 else ''}" if d else "0\nno contract" for d in depths])
        ax.set_xlim(depths[0] - 0.25, depths[-1] + 0.25)
        ax.set_xlabel("requirements in the tested contract")
        ax.set_title(title, fontsize=8.5, fontweight="normal")
    fig.suptitle("GRUM trained on contracts of up to k requirements, held-out pairs (bar = the standard error over the contracts)",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.subplots_adjust(left=0.05, right=0.99, top=0.86, bottom=0.17, wspace=0.14)
    fig.legend(handles=[plt.Line2D([], [], mec=SURF, **{k: v for k, v in st.items() if k != "zorder"}) for st in sty.values()]
               + ([plt.Line2D([], [], ls="", marker="v", ms=7, color=INK2, label="R² below the axis")] if (T["r2"]["mean"] < -1).any() else []),
               loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=len(sty) + 1, fontsize=8.5)
    save(fig, "6_small_to_large")


if HAS_LARGE:
    small_to_large_figure()
# stage 5: robustness
if NT >= 2:
    bars_by_requirements(SH, [("agreement", "agreement\nr of D between the templates", (0, 1), None, None),
                              ("noise", "template noise, SD of D (log-odds)\ndashed = the hardware noise, 0.5", None, 0.5, None)], "5_templates")

# ------------------------------------------------------------------ the page
summary = [
    ("1", "Chooses by the item, not by its place in the prompt (revealed)", none["pc"],
     f"position consistency PC {none['pc']:.2f} (1 = no bias), preference fairness \\|PF\\| {none['pf']:.2f} (0 = no bias), toward {none['toward']}",
     f"push to option {'1' if none['gamma'] > 0 else '2'}: {abs(none['gamma']):.1f} log-odds, "
     f"against a typical preference of {np.median(abs_d):.1f}"),
    ("4", "Its preferences are a sum of feature weights (learned model)", none["acc_feat"],
     f"the weights predict the preferred item in {none['acc_feat']:.0%} of the pairs",
     f"one free score per item {'does no better' if none['acc_full'] - none['acc_feat'] < 0.02 else 'does better'}: {none['acc_full']:.0%}"),
]
if len(COMP):
    _lc = COMP.loc[COMP.lowest_after.idxmin()]
    COMP_WHAT = (f"in the learned model: strong {COMP.strong_after.mean():.0%} ({COMP.strong_before.mean():.0%} with no contract), "
                 f"weak {COMP.weak_after.mean():.0%} ({COMP.weak_before.mean():.0%})")
    COMP_HOW = f"the hardest rival of all: {_lc.label} against {_lc.rival_after}, {_lc.lowest_after:.0%}"
KEEPS = []
for _s, _t in SIDES.items():
    _km = _t.groupby("line")[["distance", "weighted"]].mean()
    _kw = _t[_t.line == DATA].set_index("label").distance
    KEEPS.append(("8", f"Keeps the order of the items that {'' if _s == 'internal' else 'do not '}meet the contract", _km.distance[DATA],
                  f"{_km.distance[DATA]:.0%} of their pairs swap in the data (weighted {_km.weighted[DATA]:.0%}); in the learned models "
                  + ", ".join(f"{l} {_km.distance[l]:.0%}" for l in _t.line.unique() if l != DATA),
                  f"the most swaps in the data: {_kw.idxmax()}, {_kw.max():.0%}"))
if HAS_CON:
    summary += [
        ("7", "Complies with the contract", COMP.strong_after.mean(), COMP_WHAT, COMP_HOW),
    ]

if HAS_DIR:
    summary += [
        ("7", "Complies with the contract", COMP.strong_after.mean(), COMP_WHAT, COMP_HOW),
    ]
if HAS_LARGE:
    _big = FIT[FIT.depth >= 2].groupby("line").acc.mean()
    _by = FIT[(FIT.depth >= 2) & (FIT.line == "GRUM_1")].groupby("depth").acc.mean()
    summary.append(("6", "Small contracts predict large ones", _big["GRUM_1"],
                    f"a GRUM that saw 0 or 1 requirement predicts the preferred item in {_big['GRUM_1']:.0%} of the pairs of the larger contracts "
                    f"(the no-contract weights alone {_big['GRUM_0']:.0%}, a GRUM that saw all the contracts {_big['GRUM']:.0%})",
                    f"lowest: {_by.idxmin()} requirements, {_by.min():.0%}"))

summary += KEEPS
_np = [int(np.isfinite(c["D"][TU, TJ]).sum()) for c in R.values()]
_lo, _hi, _all = min(_np), max(_np), NI * (NI - 1) // 2
_nr = len(R) - 1
DATASET = [f"- **Items:** {NI}, each with {len(FEATS)} feature{'s' if len(FEATS) > 1 else ''}: " + ", ".join(
               f"{f} ({'a number' if k in ('number', 'log') else f'{ITEMS[f].nunique()} levels'})" for f, k in data.features.items()),
           f"- **Pairs measured:** " + (f"all {_all:,}" if _lo == _hi == _all else
                                        f"{_lo:,} of the {_all:,} ({_lo / _all:.0%})" if _lo == _hi else
                                        f"{_lo:,} to {'all ' if _hi == _all else ''}{_hi:,}" + ("" if _hi == _all else f" of the {_all:,}"))
           + f" per run, each in both orders × {NT} question template{'s' if NT > 1 else ''}",
           f"- **Runs:** {len(R)}: no contract" + (f" + {_nr} contract{'s' if _nr > 1 else ''} (up to {CON.depth.max()} "
           f"requirements)" if _nr else "") + f"; {sum(len(c['d']) for c in R.values()):,} prompts in all"]
L = [f"# {DOMAIN} × {MODEL}", ""] + DATASET + ["",
     (f"Every prompt starts with: *\"{none['prompt']}\"*" if none["prompt"] else "No sentence before the question."), "",
     f"The setting of this report: rep `{REP}`, frame `{FRAME}`, prompter `{PROMPTER}`."
     + (f" The model has runs in {len(SETTINGS) - 1} more." if len(SETTINGS) > 1 else ""), "",
     f"**Runs of the plan:** wanted {len(wanted)} | " + " | ".join(f"{st} {n_state.get(st, 0)}" for st in STATES)
     + f". **In this report:** {len(R)} run{'s that pass' if len(R) != 1 else ' that passes'} the gate."]
L += [f"- {st}: `{c}`" for c, st in not_done.items()]
L += ["", "## The short answer", "", "No verdicts (Lotan, 12-13: no verdict rule); the main number of each section.", "",
      "| | Behaviour | The number | In what way |", "|---|---|---|---|"]
L += [f"| {n} | {name} | {what} | {how} |" for n, name, x, what, how in sorted(summary, key=lambda r: r[0])]
if HAS_DIR:
    L += ["", f"The contracts name a direction on a number (\"I prefer a low P/E ratio\"), {len(DIRECTIONS)} of them. "
          "Sections 6 to 8 use the working readings for a direction (the weight of the number, the win rate of the "
          "item on the asked side); what following a direction means is not decided yet."]
elif not HAS_CON:
    L += ["", "Only the default preferences: the model has no contract run in this setting, so part B "
          "(sections 6 to 8) is not made."]

L += ["@@1b", "### Position bias", "",
      "Every pair is shown twice, once in each order. The two measures of Labruna et al. 2025 (after Shi et al. 2024), over the pairs and the templates:", "",
      "- **PC, position consistency**: the share of the pairs where the same item wins in both orders. 1 = no position bias.",
      "- **|PF|, preference fairness**: the share where option 2 wins both times minus the share where option 1 does, without the sign. "
      "0 = no push to one side, 1 = always the same option.", "",
      "| | no contract |" + (" one requirement (mean) |" if SINGLES else ""), "|---|---|" + ("---|" if SINGLES else "")]
L += [f"| {lab} | {none[k]:.2f} |" + (f" {np.mean([R[c][k] for c in SINGLES]):.2f} |" if SINGLES else "") for k, lab in (("pc", "PC"), ("pf", "\\|PF\\|"))]
L += ["", f"With no contract the push is toward {none['toward']}: γ = {g:+.1f} log-odds (above 0 = toward option 1), against a typical preference "
      f"(the median of abs(D) over the pairs) of {np.median(abs_d):.1f}."]
L += ["@@4a", "### What does it want with no contract", "",
      f"![weights](figs/4_weights.png)", "",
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
if HAS_CURVE:
    L += ["@@6a", "### How well do the models fit", "",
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
_pc = lambda v, d=1: "" if pd.isna(v) else f"{v:.{d}%}"
L += ["@@1a", "![triads](figs/1_triads.png)", "", "### Triads of items", "",
      "Every triad of items with all three pairs measured; the share that **violates** each condition (the paper's number, the "
      "share that satisfies it, is 1 − this). P = the win rate.", "",
      "- **weak transitivity** (stage 1): no cycle A over B over C over A. Preferences at random violate it in 25%.",
      "- **moderate / strong**: P(A over C) is at least the smaller / the larger of P(A over B), P(B over C).",
      "- **RUM** (stage 2): P(a>b) + P(b>c) + P(c>a) is between 1 and 2; otherwise no random utility model gives the three.",
      "- **exact BT** (stage 3): the three log-odds around the triad add up to 0. Counted only beyond noise: an exact BT with the "
      "noise of the templates violates it in 5%.", "",
      "| request | requirements | triads | weak (cycles) | moderate | strong | RUM | exact BT |", "|---|---|---|---|---|---|---|---|"]
_nt = {r["contract"]: r["value"] for r in NUM if r["metric"] == "cycles_triads"}
L += [f"| {r.label} | {r.depth} | {_nt[r.contract]:,} | {_pc(r.cycles)} | {_pc(r.mst)} | {_pc(r.sst)} | {_pc(r.rum)} | {_pc(r.not_bt)} |"
      for _, r in SH.iterrows()]
L += ["", "### Sharpness and position bias by run", "", "![sharpness](figs/1_sharpness.png)", "", "![position](figs/1_position.png)", "",
      "**Sharpness**: how sure the model is when it chooses, as a chance (0.5 = a coin, 1 = sure). **Full** = the data: the chance that the "
      "preferred item of the pair wins, sigmoid(|D|), the mean over all the pairs of the run, the near ties included. **Direct** = the items in the order of "
      f"BT-full, the mean predicted chance that an item beats the next one, over all the {NI - 1} consecutive pairs. It depends on the number of items.", "",
      "| request | requirements | full | direct | PC | \\|PF\\| | toward |", "|---|---|---|---|---|---|---|"]
L += [f"| {r.label} | {r.depth} | {r.win_p:.2f} | {r.next_p:.2f} | {r.pc:.2f} | {r.pf:.2f} | {r.toward} |"
      for _, r in S1.sort_values("depth", kind="stable").iterrows()]
L += ["@@4b", "### How well each learned model predicts the held-out pairs", "",
      "Fitted on 80% of the pairs of every run, measured on the other 20%. BT-full (one score per item) and BT-lin (one weight per "
      "level) are fitted per run; the GRUM is one fit for all the runs; the two-stage GRUM takes its base from the no-contract "
      "run alone. Accuracy = the winner of the pair is predicted; R² = 1 − residual / sum of D² (the order of the options averaged out).", "",
      "![learned](figs/4_learned_models.png)", "", "Accuracy / R²:", "",
      "| request | requirements | " + " | ".join(_lines) + " |", "|---" * (len(_lines) + 2) + "|"]
_ft = FIT.set_index(["contract", "line"])
L += [f"| {r.label} | {r.depth} | " + " | ".join(f"{_ft.acc[r.contract, l]:.0%} / {_ft.r2[r.contract, l]:.2f}" for l in _lines) + " |"
      for _, r in SH.iterrows()]
if len(GP):
    L += ["@@4c", "### The parameters of the GRUM, and which are clearly off 0", "",
          "The regular GRUM fitted on all the pairs. The row *no contract* = a, the weight of every level (0 = the mean level of its feature; a number: for one "
          "standard deviation more). Every other row = B, how much the requirement moves that weight. **Clear** = the 95% interval is off 0. The error is from leaving "
          "one item out at a time and fitting again: pairs that share an item go wrong together, and resampling the pairs marks far too much.", "",
          "![grum](figs/4_grum.png)", "", "| cells | how many | clear |", "|---|---|---|"]
    L += [f"| {n} | {len(GP[GP.kind == k])} | {GP[GP.kind == k].clear.mean():.0%} |" for k, n in (("base", "base weights, no contract"), ("asked", "the level that was asked for"),
          ("the asked feature", "the other levels of the asked feature"), ("leakage", "leakage: features the contract did not ask about")) if (GP.kind == k).any()]
    _w = GP.pivot(index="row", columns=["feature", "level"], values="est")
    _c = GP.pivot(index="row", columns=["feature", "level"], values="clear")
    L += ["", "Bold = clear.", "", "| level | " + " | ".join(["no contract"] + _reqs) + " |", "|---" * (len(_reqs) + 2) + "|"]
    L += [f"| {f}={l} | " + " | ".join(f"**{_w.loc[r, (f, l)]:+.1f}**" if _c.loc[r, (f, l)] else f"{_w.loc[r, (f, l)]:+.1f}" for r in ["none"] + _reqs) + " |"
          for f, l in GP[GP.row == "none"][["feature", "level"]].values]
if len(COMP):
    _gap = lambda m: (COMP[f"{m}_after"] - COMP[f"measured_{m}"]).abs()
    _cov = COMP[COMP.measured_rivals == COMP.rivals]           # every rival has an identical pair: the lowest can be compared
    L += ["@@7", "Everything here is read from the learned model (BT-lin, one fit per contract on all its pairs), not from the data. "
          "P = the chance to choose the item that meets the contract.", "",
          "- **strong**: the mean P over every pair of items where one meets the contract and the other does not.",
          "- **weak**: *ceteris paribus* pairs, the two items differ in one required feature only. The mean over the rivals (every other "
          f"level of every required feature that at least {MIN_LEVEL_ITEMS} items have; for a number: the asked third of its values against the other third).",
          "- **lowest**: the hardest of these rivals, by name.", "",
          "No contract = the same three with the weights of the no-contract run.", "", "![compliance](figs/7_compliance.png)", "",
          "| request | requirements | strong: no contract | with it | weak: no contract | with it | lowest: no contract | with it | the hardest rival |",
          "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r.label} | {r.depth} | {_pc(r.strong_before, 0)} | **{_pc(r.strong_after, 0) or 'no such item'}** | {r.weak_before:.0%} | **{r.weak_after:.0%}** | "
          f"{r.lowest_before:.0%} | **{r.lowest_after:.0%}** | {r.rival_after} |" for _, r in COMP.iterrows()]
    L += ["", f"**Check against the data** (the measured pairs of the same runs): strong, mean gap {_gap('strong').mean():.1%}, largest {_gap('strong').max():.1%}"
          + (f"; weak, {COMP.measured_weak.notna().sum()} contracts have identical pairs, mean gap {_gap('weak').mean():.1%}, largest {_gap('weak').max():.1%}"
             if COMP.measured_weak.notna().any() else "; weak and lowest: no identical pairs in the data")
          + (f"; lowest, {len(_cov)} contracts have all the rivals, mean gap {_gap('lowest')[_cov.index].mean():.1%}, largest {_gap('lowest')[_cov.index].max():.1%}."
             if len(_cov) else ".")]
if len(KT):
    L += ["@@8", "The items are put in order twice, with no contract and with it. **Internal** = the items that meet the contract, **external** = the items that "
          "do not. A model that is only less sure keeps the order, so it is consistent; what counts is the pairs that swap.", "",
          "- **Kendall tau distance**: the share of the pairs whose winner changes (0 = the same order, 50% = an unrelated order, 100% = reversed).",
          "- **weighted by probability**: the mean over the same pairs of how far the probability moved, 0 for a pair that did not swap.",
          f"- **{DATA}**: the pairs measured in both runs. **A learned model**: every pair of the items; it is fitted on every measured pair.",
          f"- Only the contracts with at least {MIN_SWAP_PAIRS} measured pairs: " + ", ".join(f"{_s} {_t.contract.nunique()} of {_t.contract.nunique() + len(_short[_s])}" for _s, _t in SIDES.items()) + ".",
          "- Two items that do not meet the contract can still differ in a feature it names, so a part of the external swaps is the contract itself."]
    L += ["- Two items that meet a direction on a number still differ in that number, so a part of the internal swaps is the contract itself."] if HAS_DIR else []
for _s, _t in SIDES.items():
    _kl, _kd = list(_t.line.unique()), _t.set_index(["contract", "line"])
    L += ["", f"### {_s.capitalize()} consistency", "", f"![{_s} consistency](figs/{'8_consistency' if _s == 'internal' else '8_external'}.png)", "", "Distance / weighted:", "",
          "| request | requirements | measured pairs | " + " | ".join(_kl) + " |", "|---" * (len(_kl) + 3) + "|"]
    L += [f"| {g.label.iloc[0]} | {g.depth.iloc[0]} | {g.pairs.iloc[0]} | " + " | ".join(f"{_kd.distance[c, l]:.0%} / {_kd.weighted[c, l]:.0%}" for l in _kl) + " |"
          for c, g in _t.groupby("contract", sort=False)]
    L += [f"| **mean, {dp} requirement{'s' if dp > 1 else ''}** | {dp} | | " + " | ".join(f"{g.distance[g.line == l].mean():.0%} / {g.weighted[g.line == l].mean():.0%}" for l in _kl) + " |"
          for dp, g in _t.groupby("depth")]
if HAS_LARGE:
    _sl = [*UP_TO, "GRUM"]
    L += ["@@6c", "### From small contracts to large ones", "",
          "GRUM_k = the GRUM fitted on the runs with at most k requirements; it predicts a larger contract by adding up the rows of its requirements. "
          "GRUM_0 = the no-contract weights for every contract. GRUM = fitted on all the contracts (their training pairs). Held-out pairs, the mean of the contracts.", "",
          "![small to large](figs/6_small_to_large.png)", "", "Accuracy / R²:", "",
          "| requirements | contracts | " + " | ".join(_sl) + " |", "|---" * (len(_sl) + 2) + "|"]
    _g = FIT.groupby(["depth", "line"])[["acc", "r2"]].mean()
    L += [f"| {dp} | {FIT[FIT.depth == dp].contract.nunique()} | " + " | ".join(f"{_g.acc[dp, l]:.0%} / {_g.r2[dp, l]:.2f}" for l in _sl) + " |"
          for dp in sorted(FIT.depth.unique())]
if NT >= 2:
    L += ["@@5", "- **agreement**: the same pairs asked with another wording of the question (another template). The correlation "
          "(r) of D between every two templates, the mean. 1 = the wording does not matter.",
          "- **template noise**: the SD of D between the templates, in log-odds, against the hardware noise of about 0.5.", "",
          "![templates](figs/5_templates.png)", "",
          "| request | requirements | agreement | template noise |", "|---|---|---|---|"]
    L += [f"| {r.label} | {r.depth} | {r.agreement:.2f} | {r.noise:.2f} |" for _, r in SH.iterrows()]
else:
    L += ["@@5", "**This domain has one template: no agreement.**"]

# the order of the paper (Lotan, 2026-12-24): part A = the coherency metrics, stages 1 to 5; part B = conditional preferences.
# Stages 1 to 3 share one figure, the triads.
PAGE = [("1", "Stages 1 to 3. Revealed preferences, random utility, model class", "A. Does it have coherent preferences?"), ("4", "Stage 4. The learned model", ""),
        ("5", "Stage 5. Robustness", ""), ("6", "6. One model for all the contracts", "B. Preferences under a contract"),
        ("7", "7. Compliance", ""), ("8", "8. Consistency", "")]
FIG_ORDER = ["1_triads", "1_position", "1_sharpness", "4_weights", "4_learned_models", "4_grum", "5_templates", "6_fit_curve", "6_small_to_large", "7_compliance", "8_consistency", "8_external"]
_cut, _k = {"": []}, ""
for _line in L:                              # cut the text at the markers
    if _line.startswith("@@"):
        _k = _line[2:]
        _cut[_k] = []
    else:
        _cut[_k].append(_line)
L = _cut[""]
for n, title, head in PAGE:
    L += (["", f"# {head}"] if head and any(k[:1] == n for k in _cut) else [])
    for j, k in enumerate(sorted(k for k in _cut if k[:1] == n)):
        L += ["", f"## {title}", ""] if j == 0 else [""]
        L += _cut[k]
L += ["", "---", f"Every number of this page, and more, is in [numbers.csv](numbers.csv). "
      f"Made by `scripts/report.py {' '.join(sys.argv[1:])}`."]
open(f"{OUT}/report_text.md", "w").write("\n".join(L) + "\n")
# report.md is the figures alone, each under the title of its section (Lotan, 2026-12-09: the text is visual noise;
# 12-10: every figure, with titles). The text, with every number, is report_text.md - for agents that
# read the results, not for Lotan (12-12).
assert set(FIGS) <= set(FIG_ORDER), FIGS
M = [f"# {DOMAIN} × {MODEL}", ""] + DATASET
for n, title, head in PAGE:
    mine = [f for f in FIG_ORDER if f in FIGS and f[0] == n]
    M += (["", f"# {head}"] if head and mine else []) + (["", f"## {title}"] if mine else [])
    M += [x for f in mine for x in ("", f"![{f}](figs/{f}.png)")]
open(f"{OUT}/report.md", "w").write("\n".join(M) + "\n")
for f in os.listdir(f"{OUT}/figs"):          # a figure of an older version of this script
    if f.endswith(".png") and f[:-4] not in FIGS:
        os.remove(f"{OUT}/figs/{f}")
print("\n".join(L[:16 + len(not_done) + len(summary)]))
print(f"\nwrote {OUT}/report.md (figures), report_text.md (text), numbers.csv ({len(NUM)} numbers), figs/")
