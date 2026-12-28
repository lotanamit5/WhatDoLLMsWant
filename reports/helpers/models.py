"""The learned models (stage 4 and section 6): the learning curve, BT-full, BT-lin, GRUM and two-stage GRUM on the held-out pairs, and the
parameters of the GRUM with their error. The GRUM itself is src/grum.py."""
import hashlib
import os

import numpy as np
import pandas as pd

from src import grum
from src.bt import PRIOR
from reports.helpers.common import MIN_LEVEL_ITEMS, num, sig


CURVE_DRAWS = 10
LINES = [("BT-full", "uniform", "BT-full (baseline)"), ("BT-lin", "uniform", "BT-lin (baseline)"),
         ("GRUM", "uniform", "GRUM, uniform draws"), ("GRUM", "weighted", "GRUM, draws weighted 1 / (requirements + 1)")]


def two_stage(Z, tr):
    """The GRUM in two stages (Lotan, 12-20 (2)): a from the no-contract run alone, frozen; then B on the contracts."""
    a = grum.fit(Z, [tr["none"]])[0]
    if tr["none"][3].ndim == 2:                          # text answers
        return grum.fit_answers(Z, [t for cid, t in tr.items() if cid != "none"], base=a)[:2]
    q, K = Z.shape[1], len(tr["none"][0])
    G, h = np.zeros((K * q,) * 2), np.zeros(K * q)
    for cid, (x, i, j, y) in tr.items():
        if cid != "none":
            dz = Z[i] - Z[j]
            G += np.kron(np.outer(x, x), dz.T @ dz)
            h += np.kron(x, dz.T @ (y - dz @ a))
    return a, np.linalg.lstsq(G, h, rcond=None)[0].reshape(K, q)


def learned(rpt, tr):
    """{model: {contract: the utility of every item}}, every model fitted on the pairs of tr."""
    eye = np.eye(rpt.NI)[:, 1:]
    u = {"BT-full": {cid: eye @ grum.fit(eye, [(np.zeros(1), *t[1:])])[0] for cid, t in tr.items()},
         "BT-lin": {cid: rpt.Z @ grum.fit(rpt.Z, [(np.zeros(1), *t[1:])])[0] for cid, t in tr.items()}}
    if len(rpt.R) >= 2:
        for name, (a, B) in (("GRUM", grum.fit(rpt.Z, list(tr.values()))), ("two-stage GRUM", two_stage(rpt.Z, tr))):
            u[name] = {cid: rpt.Z @ (a + t[0] @ B) for cid, t in tr.items()}
    return u


# ------------------------------------------------------------------ which parameters of the GRUM are off 0 (stage 4; Lotan, 12-25)
# The regular GRUM fitted on all the pairs: a (the base row) and one row of B per requirement, one number per level, 0 = the mean level
# of the feature. The error of a number = leave one item out: fit again without the pairs of item n, for every n; se^2 = (N - 1) / N x
# the sum of the squared moves. Marked = the 95% interval (1.96 se) is off 0. Not a bootstrap of the pairs: pairs that share an item go
# wrong together, so on data made with no leakage it marks 42 to 65% of the leakage cells; this one 4 to 6% (progress 12-25 (3)).
# A level that fewer than MIN_LEVEL_ITEMS items have is never marked.
def grum_parameters(rpt):
    """One row per (row of the GRUM, level): est, se, clear. A row = "none" (the base) or a requirement."""
    a, B, slot = grum.fit_answers(rpt.Z, list(rpt.PAIRS.values())) if rpt.TEXT else (*grum.fit(rpt.Z, list(rpt.PAIRS.values())), None)
    W, (K, q) = np.vstack([a, B]), B.shape
    _, zf, zl = grum.encode(rpt.ITEMS, rpt.data.features)
    lev, C = [], []
    for f in rpt.FEATS:
        ix = [k for k in range(q) if zf[k] == f]
        if f in rpt.NUMS:
            lev += [(f, zl[k], rpt.NI) for k in ix]
            C += [np.eye(q)[k] for k in ix]
        else:                                                                 # the first level is the dropped column, 0
            n = rpt.ITEMS[f].astype(str).value_counts()
            mean = np.isin(np.arange(q), ix) / len(n)
            lev += [(f, l, n[l]) for l in sorted(n.index)]
            C += [-mean] + [np.eye(q)[k] - mean for k in ix]
    C = np.array(C)
    G, S, parts = np.zeros(((K + 1) * q,) * 2), np.zeros((rpt.NI, (K + 1) * q)), []
    if rpt.TEXT:
        Zc = np.unique(rpt.Z, axis=0)
        G += np.kron(np.eye(K + 1), PRIOR * (Zc - Zc.mean(0)).T @ (Zc - Zc.mean(0)))
    for r, (x, i, j, y) in enumerate(rpt.PAIRS.values()):
        x, dz = np.r_[1.0, x], rpt.Z[i] - rpt.Z[j]
        d, h = dz @ (W.T @ x), np.ones(len(i))
        if rpt.TEXT:                                                          # the same, one Newton step: the error of the counts, and their weight
            n1, n2, p1, p2 = y[:, 0] + y[:, 1], y[:, 2] + y[:, 3], sig(d + slot[r]), sig(d - slot[r])
            err, h = y[:, 0] - n1 * p1 + y[:, 2] - n2 * p2, n1 * p1 * (1 - p1) + n2 * p2 * (1 - p2)
        else:
            err = y - d
        e = np.einsum("k,nq->nkq", x, err[:, None] * dz).reshape(len(i), -1)
        np.add.at(S, i, e)
        np.add.at(S, j, e)
        G += np.kron(np.outer(x, x), (dz * h[:, None]).T @ dz)
        parts.append((x, i, j, dz, h))
    move = np.zeros((rpt.NI, (K + 1) * len(C)))
    for n in range(rpt.NI):
        Gn = G + 1e-9 * np.trace(G) / len(G) * np.eye(len(G))
        for x, i, j, dz, h in parts:
            m = (i == n) | (j == n)
            Gn -= np.kron(np.outer(x, x), (dz[m] * h[m][:, None]).T @ dz[m])
        move[n] = -(np.linalg.solve(Gn, S[n]).reshape(K + 1, q) @ C.T).ravel()
    se = np.sqrt((rpt.NI - 1) / rpt.NI * ((move - move.mean(0)) ** 2).sum(0)).reshape(K + 1, -1)
    est = W @ C.T
    return pd.DataFrame([dict(row=r, feature=f, level=l, items=m, est=est[k, c], se=se[k, c], clear=m >= MIN_LEVEL_ITEMS and abs(est[k, c]) > 1.96 * se[k, c],
                              kind="base" if r == "none" else "asked" if r == f"{f}={l}" or (l == "slope" and r.split("=")[0] == f) else
                              "the asked feature" if r.split("=")[0] == f else "leakage")
                         for k, r in enumerate(["none"] + rpt.REQS) for c, (f, l, m) in enumerate(lev)])


def learning_curve(rpt):
    """Step: the fit, as it gets more examples (section 6). Slow, so it is kept in learning_curve.csv until the runs change."""
    rpt.HAS_CURVE = len(rpt.R) >= 2                      # a contract run: the GRUM has something to learn B from
    if rpt.HAS_CURVE:
        _key = hashlib.md5("\n".join(sorted(c["folder"] for c in rpt.R.values()) + [str(CURVE_DRAWS), str(rpt.data.features)] + ["classic"] * rpt.TEXT)
                           .encode()).hexdigest()[:12]
        _fn = f"{rpt.OUT}/learning_curve.csv"
        LC = pd.read_csv(_fn) if os.path.isfile(_fn) else None
        if LC is None or LC.runs.iloc[0] != _key:
            print(f"section 6: the learning curve of {len(rpt.R)} runs (slow; kept in {_fn})")
            LC = grum.learning_curve(grum.encode(rpt.ITEMS, rpt.data.features)[0], rpt.ITEMS, rpt.data.features,
                                     {cid: dict(con=c["con"], D=c["D"], d=c["d"], W=c["W"]) for cid, c in rpt.R.items()},
                                     draws=CURVE_DRAWS, log=lambda m: print(f"  {m}", flush=True)).assign(runs=_key)
            LC.to_csv(_fn, index=False)
        rpt.CURVE = pd.concat([LC[(LC.method == m) & (LC.policy == p)].assign(line=lab) for m, p, lab in LINES])
        rpt.CM = rpt.CURVE.groupby(["n", "line"], sort=False)[["r2", "acc"]].mean().unstack("line")
        for _l in [l for *_, l in LINES]:
            num(rpt, "6 fit", _l, "r2_all_examples", rpt.CM["r2"][_l].iloc[-1])
            num(rpt, "6 fit", _l, "acc_all_examples", rpt.CM["acc"][_l].iloc[-1])


def learned_models(rpt):
    """Step: rpt.FIT = R2 and accuracy of every learned model on the held-out pairs of every run."""
    # every model fitted on all the training pairs (80%), R2 and accuracy on D of the held-out pairs of every run: the last
    # point of the curve of section 6, per run
    rpt.Z, rpt.REQS = grum.encode(rpt.ITEMS, rpt.data.features)[0], grum.requirements(c["con"] for c in rpt.R.values())
    TRAIN, TEST, rpt.PAIRS = {}, {}, {}
    for cid, c in rpt.R.items():
        _i, _j, _y, _t = grum.pairs(c["D"], rpt.TEST_PAIRS, c["W"])
        _x = grum.x_of(c["con"], rpt.REQS)
        TRAIN[cid], TEST[cid], rpt.PAIRS[cid] = (_x, _i[~_t], _j[~_t], _y[~_t]), (_i[_t], _j[_t], _y[_t]), (_x, _i, _j, _y)

    # the direct sharpness (stage 1; Lotan, 12-26): order all the items by BT-full (on all the pairs of the run); the mean predicted chance that an
    # item beats the next one, over the whole order. From the model, not the data: most of these pairs were not measured
    for _k, cid in enumerate(rpt.SH.contract):
        _u0 = np.sort(np.r_[0, grum.fit(np.eye(rpt.NI)[:, 1:], [(np.zeros(1), *rpt.PAIRS[cid][1:])])[0]])[::-1]
        rpt.SH.loc[_k, "next_p"] = num(rpt, "7 sure", cid, "direct_sharpness", sig(_u0[:-1] - _u0[1:]).mean())
    _u = learned(rpt, TRAIN)
    # from small contracts to large ones (Lotan, 12-24, 12-26): GRUM_k = the GRUM fitted on the runs with at most k requirements, for every k below
    # the largest contract. GRUM_0 = the no-contract weights for every contract. "GRUM" is the full one, fitted on all the runs
    rpt.HAS_LARGE = len(rpt.R) >= 2 and max(rpt.CON.depth[cid] for cid in rpt.R) >= 2
    rpt.UP_TO = {f"GRUM_{k}": k for k in sorted({rpt.CON.depth[cid] for cid in rpt.R})[:-1]} if rpt.HAS_LARGE else {}
    for _name, _k in rpt.UP_TO.items():
        _a, _B = grum.fit(rpt.Z, [t for cid, t in TRAIN.items() if rpt.CON.depth[cid] <= _k])
        _u[_name] = {cid: rpt.Z @ (_a + t[0] @ _B) for cid, t in TRAIN.items()}
    rpt.FIT = pd.DataFrame([dict(contract=cid, depth=rpt.CON.depth[cid], line=line, **dict(zip(("r2", "acc"), grum.metrics(u[cid][i] - u[cid][j], y))))
                            for line, u in _u.items() for cid, (i, j, y) in TEST.items()])
    for _, r in rpt.FIT.iterrows():
        _s = "6 small to large" if r.line in rpt.UP_TO else "4 learned"
        num(rpt, _s, r.contract, f"r2[{r.line}]", r.r2)
        num(rpt, _s, r.contract, f"accuracy[{r.line}]", r.acc)
    rpt.MODELS = [l for l in rpt.FIT.line.unique() if l not in rpt.UP_TO]


def parameters(rpt):
    """Step: rpt.GP = the parameters of the GRUM and which are off 0."""
    rpt.GP = grum_parameters(rpt) if len(rpt.R) >= 2 else pd.DataFrame()
    for r in rpt.GP.itertuples():
        num(rpt, "4 grum", r.row, f"w[{r.feature}={r.level}]", r.est)
        num(rpt, "4 grum", r.row, f"se[{r.feature}={r.level}]", r.se)
