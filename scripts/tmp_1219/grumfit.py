"""The GRUM and its restricted forms, fitted on D of every measured pair of every run of one (domain, model), by least
squares (as src/grum.py fit; this copy adds pair weights, column subsets and the residual SS, which the checks of
2026-12-19 need; src/ is not changed).

w(c) = a + sum_k x_ck B_k, u_c(i) = z_i . w(c). The parameters, in one vector: [a (q), B_1 (q), ..., B_K (q)].
    "bt"   one weight vector for every run: a only (BT that ignores the contract)
    "diag" a + for each requirement k ("f=v") only the columns of its own feature f: the diagonal blocks of B,
           compliance (docs/grum_formalization.md, "B splits into blocks")
    "full" a + B: the GRUM of the report (leakage = the off-diagonal blocks)
Z = grum.encode (a category: one 0/1 column per level, the first sorted level dropped; a number: its standardised
value (log for "log"), and a "no value" column when some items have none).
"""
import numpy as np

from common import encode, measured
from src import grum


def setup(R, test=None):
    """Everything the fits need. test: None = every measured pair; "train" / "test" = only the pairs outside / inside
    grum.TEST (the 20% held out, the same pairs in every run)."""
    Z, feat, lab = encode(R)
    q = Z.shape[1]
    names = list(R["runs"])
    reqs = grum.requirements(R["runs"][c]["con"] for c in names)
    K = len(reqs)
    tm = grum.test_mask(R["NI"])
    TM = np.zeros((R["NI"], R["NI"]), bool)
    TM[np.triu_indices(R["NI"], 1)] = tm
    runs = {}
    for c in names:
        run = R["runs"][c]
        i, j = measured(run["D"])
        if test is not None:
            keep = TM[i, j] if test == "test" else ~TM[i, j]
            i, j = i[keep], j[keep]
        x = grum.x_of(run["con"], reqs)
        runs[c] = dict(i=i, j=j, y=run["D"][i, j], s=run["S"][i, j], x=x, u=np.r_[1.0, x],
                       sup=np.flatnonzero(np.r_[1.0, x]), dz=Z[i] - Z[j])
    blocks = {"bt": np.arange(q)}
    diag = [np.arange(q)]
    for k, r in enumerate(reqs):
        f = r.split("=", 1)[0]
        diag.append(q * (k + 1) + np.array([c for c in range(q) if feat[c] == f], int))
    blocks["diag"] = np.concatenate(diag)
    blocks["full"] = np.arange((K + 1) * q)
    return dict(Z=Z, feat=feat, lab=lab, q=q, K=K, reqs=reqs, runs=runs, blocks=blocks, names=names)


def normal(st, w=None, y=None):
    """G, h, yy of the full GRUM: sum over runs of kron(u u^T, dz^T W dz), kron(u, dz^T W y), y^T W y.
    w: {run: weight per pair} (None = 1); y: {run: D per pair} (None = the run's own)."""
    q, K = st["q"], st["K"]
    G, h, yy = np.zeros(((K + 1) * q,) * 2), np.zeros((K + 1) * q), 0.0
    for c, r in st["runs"].items():
        dz = r["dz"]
        wy = r["y"] if y is None else y[c]
        if w is not None:
            ww = w[c]
            A, b, yy_ = dz.T @ (dz * ww[:, None]), dz.T @ (ww * wy), float((ww * wy ** 2).sum())
        else:
            A, b, yy_ = dz.T @ dz, dz.T @ wy, float((wy ** 2).sum())
        u = r["u"]
        for k in r["sup"]:
            h[k * q:(k + 1) * q] += u[k] * b
            for l in r["sup"]:
                G[k * q:(k + 1) * q, l * q:(l + 1) * q] += u[k] * u[l] * A
        yy += yy_
    return G, h, yy


def pinv_sym(G, rtol=1e-10):
    lam, V = np.linalg.eigh(G)
    keep = lam > rtol * max(lam.max(), 1e-300)
    return (V[:, keep] / lam[keep]) @ V[:, keep].T, int(keep.sum())


def solve(G, h, yy, cols):
    """The min-norm least-squares fit on the columns `cols`. Returns the full parameter vector (0 off cols), the
    residual SS and the rank (= the number of free parameters)."""
    P, rank = pinv_sym(G[np.ix_(cols, cols)])
    b = P @ h[cols]
    beta = np.zeros(len(h))
    beta[cols] = b
    rss = yy - 2 * b @ h[cols] + b @ G[np.ix_(cols, cols)] @ b
    return beta, float(rss), rank


def weights_of(st, beta, x):
    q = st["q"]
    return beta[:q] + x @ beta[q:].reshape(st["K"], q)


def utility(st, beta, con):
    """u of every item under contract con."""
    return st["Z"] @ weights_of(st, beta, grum.x_of(con, st["reqs"]))


def level_weights(st, w, f, items):
    """The weight of every level of a category f (the dropped first level = 0), as {level: weight}."""
    levels = sorted(items[f].astype(str).unique())
    out = {levels[0]: 0.0}
    for c, (ff, lb) in enumerate(zip(st["feat"], st["lab"])):
        if ff == f:
            out[lb] = float(w[c])
    return out
