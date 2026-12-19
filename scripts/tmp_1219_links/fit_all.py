"""Fit every link (linkfit.py) on every run of the 21 regular reports: BT-lin and BT-full per run, and the GRUM per
(domain, model). Each fit twice: on the training pairs (outside grum.TEST; for held-out MSE / R^2 and AIC / BIC) and on
all the measured pairs (for the fitted parameters, the triangle residual after the model, and what changes downstream).

Held out (the 20% of pairs in grum.TEST, the same pairs in every run):
    MSE of Y = the mean squared error of a cell (one order of a pair, templates averaged) = mean (S - S^)^2 + (D - D^)^2
    MSE of D = the mean (D - D^)^2;  R^2 of D = 1 - SSE_D / sum D^2 (around 0, as src/grum.metrics)
    R^2 of Y = 1 - SSE_Y / SSE_Y of gamma only (S^ = the run's gamma on the training pairs, D^ = 0)
AIC / BIC on the training pairs, the noise variance estimated per fit: the pair is the unit (its two orders share the
slot push, so they are not independent), with S and D independent Gaussians, each with its own variance (the MLE of the
fit): logL = -P/2 (log(2 pi SSE_S / P) + 1) - P/2 (log(2 pi SSE_D / P) + 1); n = 2P values; k = gamma (one per run)
+ the rank of the utility design + 1 for the link parameter + 2 variances.
Triangle residual after a model (all pairs): every edge = the model's utility gap + its residual, D' = t + (D - D^).
Then the stats of task 2 on D' (RMS of D'_ab + D'_bc + D'_ca = RMS of the summed residuals, the compressed share and
the median long / (two short) of the transitive triads). For the identity D' = D: task 2's numbers. Also the same
stats on the model's own D^ (how much compression the model itself predicts).
Writes the raw results to the cache (one pickle per task, so a rerun skips what is done); assemble.py makes the tables.
"""
import os
import pickle
import sys
import time
import warnings
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tmp_1219"))
sys.path.insert(0, HERE)
from common import CACHE, REPORTS, encode, load, measured, run_order, triads  # noqa: E402
import grumfit  # noqa: E402
import linkfit as L  # noqa: E402
from src import grum  # noqa: E402

RAW = os.path.join(CACHE, "links_raw")
_R = {}


def get(dm):
    if dm not in _R:
        R = load(*dm)
        V = np.stack([R["items"][f].astype(str).values for f in R["features"]], 1)
        R["dmat"] = (V[:, None, :] != V[None, :, :]).sum(2)
        R["Z"] = encode(R)[0]
        TM = np.zeros((R["NI"], R["NI"]), bool)
        TM[np.triu_indices(R["NI"], 1)] = grum.test_mask(R["NI"])
        R["TM"] = TM | TM.T
        _R.clear()
        _R[dm] = R
    return _R[dm]


def tri_stats(v, i, j, n, tri):
    """Task 2's statistics for edge values v on the pairs (i, j): RMS of the triangle residual, compressed share and
    median long / (two short) over the transitive triads."""
    if len(tri) == 0:
        return dict(rms=np.nan, share=np.nan, ratio=np.nan)
    M = np.full((n, n), np.nan)
    M[i, j], M[j, i] = v, -v
    a, b, c = tri.T
    x, y, z = M[a, b], M[b, c], -M[a, c]
    sx, sy, sz = np.sign(x), np.sign(y), np.sign(z)
    trans = ~((sx == sy) & (sy == sz)) & (sx != 0) & (sy != 0) & (sz != 0)
    ax, ay, az = np.abs(x), np.abs(y), np.abs(z)
    longe = np.where(sy == sz, ax, np.where(sx == sz, ay, az))
    chain = ax + ay + az - longe
    cm = (chain - longe)[trans]
    return dict(rms=float(np.sqrt(((x + y + z) ** 2).mean())), share=float((cm > 0).mean()),
                ratio=float(np.median(longe[trans] / chain[trans])))


def loglik(sse_s, sse_d, P):
    f = lambda s: -P / 2 * (np.log(2 * np.pi * max(s, 1e-300) / P) + 1)        # noqa: E731
    return f(sse_s) + f(sse_d)


def evaluate(link, f_tr, f_all, des, dat, k0):
    """des, dat: dict train / test / all. k0: gamma count + the rank of the design. One result row (no keys)."""
    Dtr, Str, _ = L.predict(des["train"], f_tr, dat["train"])
    Dte, Ste, _ = L.predict(des["test"], f_tr, dat["test"])
    tr, te = dat["train"], dat["test"]
    P = len(tr.D)
    sS, sD = float(((tr.S - Str) ** 2).sum()), float(((tr.D - Dtr) ** 2).sum())
    k = k0 + (link != "identity") + 2
    lg = loglik(sS, sD, P)
    fam = L.FAMILY[link]
    return dict(link=link, param=L.PARAM.get(fam, ""), value_train=L.param_of(fam, f_tr["phi"]),
                value=L.param_of(fam, f_all["phi"]), phi=f_all["phi"],
                n_train=P, sse_S_train=sS, sse_D_train=sD, k=k, logL=lg, AIC=2 * k - 2 * lg, BIC=k * np.log(2 * P) - 2 * lg,
                n_test=len(te.D), sse_S_test=float(((te.S - Ste) ** 2).sum()), sse_D_test=float(((te.D - Dte) ** 2).sum()),
                ss_D_test=float((te.D ** 2).sum()))


def run_task(dm, cid):
    R = get(dm)
    run = R["runs"][cid]
    n, Z = R["NI"], R["Z"]
    i, j = measured(run["D"])
    te = R["TM"][i, j]
    D, S, d = run["D"][i, j], run["S"][i, j], R["dmat"][i, j]
    tri = triads(i, j, n)
    parts = dict(train=~te, test=te, all=np.ones(len(i), bool))
    out = []
    for struct in ("lin", "full"):
        des, dat = {}, {}
        for p, m in parts.items():
            des[p] = L.Dense(Z[i[m]] - Z[j[m]]) if struct == "lin" else L.Incidence(i[m], j[m], n)
            dat[p] = L.Data(D[m], S[m], d[m], np.zeros(m.sum(), int))
        id_tr, id_all = L.fit_identity(des["train"], dat["train"]), L.fit_identity(des["all"], dat["all"])
        scale = max(float(np.quantile(np.abs(dat["train"].D), 0.95)), 0.05)
        g_tr = id_tr["gam"]
        ss_S0 = float(((dat["test"].S - g_tr[0]) ** 2).sum())
        for link in L.LINKS:
            f_tr = L.fit_link(des["train"], link, dat["train"], id_tr, scale)
            f_all = L.fit_link(des["all"], link, dat["all"], id_all, scale)
            row = dict(domain=dm[0], model=dm[1], contract=cid, depth=run["depth"], T=len(run["Mt"]), struct=struct)
            row.update(evaluate(link, f_tr, f_all, des, dat, 1 + id_tr["rank"]))
            row["ss_S0_test"] = ss_S0
            Dh, _, t = L.predict(des["all"], f_all, dat["all"])
            row.update({f"tri_{k}": v for k, v in tri_stats(t + (D - Dh), i, j, n, tri).items()})
            row.update({f"model_{k}": v for k, v in tri_stats(Dh, i, j, n, tri).items()})
            row["triads"] = len(tri)
            out.append(row)
    return out


def grum_parts(R):
    sts = dict(train=grumfit.setup(R, "train"), test=grumfit.setup(R, "test"), all=grumfit.setup(R))
    des, dat = {}, {}
    for p, st in sts.items():
        runs = [st["runs"][c] for c in st["names"]]
        des[p] = L.Grum(runs, st["q"], st["K"])
        dat[p] = L.Data(np.concatenate([r["y"] for r in runs]), np.concatenate([r["s"] for r in runs]),
                        np.concatenate([R["dmat"][r["i"], r["j"]] for r in runs]),
                        np.concatenate([np.full(len(r["y"]), k) for k, r in enumerate(runs)]))
    return sts, des, dat


def grum_task(dm):
    R = get(dm)
    sts, des, dat = grum_parts(R)
    id_tr, id_all = L.fit_identity(des["train"], dat["train"]), L.fit_identity(des["all"], dat["all"])
    scale = max(float(np.quantile(np.abs(dat["train"].D), 0.95)), 0.05)
    g_tr = id_tr["gam"]
    ss_S0 = float(((dat["test"].S - g_tr[dat["test"].run]) ** 2).sum())
    rows, fits = [], {}
    for link in L.LINKS:
        t0 = time.time()
        f_tr = L.fit_link(des["train"], link, dat["train"], id_tr, scale)
        f_all = L.fit_link(des["all"], link, dat["all"], id_all, scale)
        row = dict(domain=dm[0], model=dm[1], contract="GRUM", depth=np.nan, T=R["NT"], struct="grum",
                   runs=len(sts["all"]["names"]))
        row.update(evaluate(link, f_tr, f_all, des, dat, dat["train"].R + id_tr["rank"]))
        row["ss_S0_test"] = ss_S0
        row["seconds"] = time.time() - t0
        rows.append(row)
        fits[link] = dict(train=f_tr, all=f_all)
    return dict(rows=rows, fits=fits, names=sts["all"]["names"], reqs=sts["all"]["reqs"])


def task(tk):
    dm, cid = tk
    fn = f"{RAW}/{dm[0]}__{dm[1]}__{cid}.pkl"
    if os.path.isfile(fn):
        return fn
    t0 = time.time()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = grum_task(dm) if cid == "__GRUM__" else run_task(dm, cid)
    pickle.dump(res, open(fn + ".tmp", "wb"))
    os.replace(fn + ".tmp", fn)
    print(f"{dm[0]} {dm[1]} {cid}: {time.time() - t0:.0f}s", flush=True)
    return fn


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    only = sys.argv[1:]
    tasks, gtasks = [], []
    for dm in REPORTS:
        if only and dm[0] not in only:
            continue
        R = load(*dm)
        gtasks.append((dm, "__GRUM__"))
        tasks += [(dm, c) for c in run_order(R)]
    tasks = gtasks + tasks                       # the GRUM fits are the longest: first
    print(len(tasks), "tasks", flush=True)
    with Pool(19) as p:
        for _ in p.imap_unordered(task, tasks, chunksize=1):
            pass
    print("done")
