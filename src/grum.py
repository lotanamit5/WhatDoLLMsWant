"""The GRUM fitted on runs already collected (docs/grum_formalization.md; progress 2026-12-05 (6) and 2026-12-09).

One model for all the runs of one (model, setting). The weights under contract c are w(c) = a + sum_k x_ck B_k, where
x_ck = 1 when c asks for requirement k ("f=v"). The utility of item i under c is z_i . w(c). The fit is least squares
on D of every measured pair of every run (D = the preference with the order of the two options averaged out, so the
position bias is not in it). With fewer examples than parameters it is the min-norm solution.
Text answers (a closed model; Lotan, 2026-12-28): the same model, fitted by maximum likelihood on the choices, as the classic
Bradley-Terry (src/bt.py, fit_counts): P(option 1) = sigmoid(gamma_run + z . w(c)), one position bias per run. Then y, everywhere
in this file, is not D but 4 counts per pair (pairs), and fit does the right thing by itself.
z_i (encode): a category = one 0/1 column per level, the first sorted level dropped; a number = its value (its log for
"log") standardised over the items, and a 0/1 "no value" column when some items have none.
20% of the pairs (test_mask: at random, the same pairs in every run and every script) are held out of the fits.

learning_curve is an offline simulation on data already collected, not the pipeline Sampler: how well the GRUM,
BT-lin and BT-full predict the test pairs when they are fitted on n examples only. An example = one training pair of
one run. One draw of n examples (without replacement) feeds all three:
    GRUM      one fit on all the drawn examples
    BT-lin    one FeatureBT per run, on the rows (both orders, every template) of that run's drawn pairs
    BT-full   the same on the item id
A run with no drawn pair, a level or an item never drawn: weight 0 (no preference). Measured on the test pairs of
every run, R2 and accuracy on D (metrics), the mean over the runs. Two ways to draw:
    uniform    every example has the same chance
    weighted   the chance of an example is 1 / (number of requirements of its contract + 1)
"""
import warnings

import numpy as np
import pandas as pd

from src.bt import FeatureBT, fit_counts

TEST = 0.2
BUDGETS = [100, 200, 500, 1000, 2000, 5000, 10000]           # and always all the examples


def encode(items, kinds):
    """Z (items x columns), and per column its feature and its label (the level; "slope" / "no value" for a number).
    items: the item table with index 0..n-1; kinds: {feature: kind}."""
    cols, feat, lab = [], [], []
    for f, kind in kinds.items():
        if kind in ("number", "log"):
            v = items[f].astype(float)
            v = np.log(v.where(v > 0)) if kind == "log" else v
            cols.append(((v - v.mean()) / v.std(ddof=0)).fillna(0.0).values); feat.append(f); lab.append("slope")
            if v.isna().any():
                cols.append(v.isna().astype(float).values); feat.append(f); lab.append("no value")
        else:
            for lvl in sorted(items[f].astype(str).unique())[1:]:
                cols.append((items[f].astype(str) == lvl).astype(float).values); feat.append(f); lab.append(lvl)
    return np.column_stack(cols), feat, lab


def test_mask(n, share=TEST):
    """The held-out pairs: one bool per pair of np.triu_indices(n, 1)."""
    return np.random.default_rng(0).random(n * (n - 1) // 2) < share


def pairs(D, test, W=None):
    """The measured pairs of one run: i < j, y = D[i, j], te = held out.
    W (load_run; None = exact logits): y = the answers of the pair instead: for i and for j when i was option 1, then for i and
    for j when i was option 2."""
    IU, JU = np.triu_indices(len(D), 1)
    y = D[IU, JU]
    ok = np.isfinite(y)
    if W is not None:
        y = np.c_[W[IU, JU], W[JU, IU][:, ::-1]]
    return IU[ok], JU[ok], y[ok], test[ok]


def requirements(cons):
    """Every requirement "f=v" of the contracts, sorted. cons: {feature: level} per run."""
    return sorted({f"{f}={v}" for con in cons for f, v in con.items()})


def x_of(con, reqs):
    return np.array([float(con.get(s.split("=", 1)[0]) == s.split("=", 1)[1]) for s in reqs])


def fit_answers(Z, runs, base=None):
    """fit, for text answers (y = 4 counts per pair). base: a is given and frozen, only B is fitted. Returns a, B, and the
    position bias of every run (above 0 = option 1)."""
    q, K, R = Z.shape[1], len(runs[0][0]), len(runs)
    X, won, lost, off = [], [], [], []
    for r, (x, i, j, y) in enumerate(runs):
        dz, slot = Z[i] - Z[j], np.zeros((len(i), R))
        slot[:, r] = 1.0
        row = np.einsum("k,nq->nkq", np.r_[1.0, x], dz).reshape(len(dz), -1)
        X += [np.c_[row, slot], np.c_[row, -slot]]
        won += [y[:, 0], y[:, 2]]
        lost += [y[:, 1], y[:, 3]]
        off += [dz @ base] * 2 if base is not None else [np.zeros(len(dz))] * 2
    Zc = np.unique(Z, axis=0)
    Zc = Zc - Zc.mean(0)
    spread = np.zeros(((K + 1) * q + R,) * 2)
    spread[:-R, :-R] = np.kron(np.eye(K + 1), Zc.T @ Zc)
    X, s = np.vstack(X), slice(q if base is not None else 0, None)
    beta = fit_counts(X[:, s], np.concatenate(won), np.concatenate(lost), spread[s, s], np.concatenate(off))
    a = base if base is not None else beta[:q]
    return a, beta[-(K * q + R):-R].reshape(K, q), beta[-R:]


def fit(Z, runs):
    """runs: (x, i, j, y) per run - its requirement vector, and the pairs to fit and their y (pairs). Returns a, B (K x q)."""
    if runs[0][3].ndim == 2:
        return fit_answers(Z, runs)[:2]
    q, K = Z.shape[1], len(runs[0][0])
    G, h = np.zeros(((K + 1) * q,) * 2), np.zeros((K + 1) * q)
    for x, i, j, y in runs:
        u, dz = np.r_[1.0, x], Z[i] - Z[j]
        G += np.kron(np.outer(u, u), dz.T @ dz)
        h += np.kron(u, dz.T @ y)
    beta = np.linalg.lstsq(G, h, rcond=None)[0]
    return beta[:q], beta[q:].reshape(K, q)


def metrics(p, y):
    """R2 = 1 - residual / sum of y^2 (around 0, not the mean), and the share of pairs whose winner (the sign of y) p
    predicts; a predicted tie (p = 0) counts half.
    y = answers (pairs): the winner = the item with more answers, a pair with as many for both is left out. R2 is nan: the exact
    size of the preference is not known, and a D made from a few answers is too small."""
    if y.ndim == 2:
        lead = y[:, 0] + y[:, 2] - y[:, 1] - y[:, 3]
        p, lead = p[lead != 0], lead[lead != 0]
        return np.nan, (np.sign(p) == np.sign(lead)).mean() + 0.5 * (p == 0).mean()
    return 1 - ((y - p) ** 2).sum() / (y ** 2).sum(), (np.sign(p) == np.sign(y)).mean() + 0.5 * (p == 0).mean()


def draw(rng, pool, n, w=None):
    """n of the pool's examples, without replacement; w = the weight of every example (None: uniform)."""
    return rng.choice(pool, n, replace=False, p=None if w is None else w / w.sum())


def lin_utility(fb, items):
    """The utility of every item under a BT-lin fit. A level, or a missing number, that the fit never saw: 0."""
    u = np.zeros(len(items))
    for f in fb.features_:
        if f in fb.slopes_:
            kind = fb.scale_[f][0]
            u += items[f].map(lambda v, f=f: fb.missing_.get(f, 0.0) if pd.isna(v) or (kind == "log" and float(v) <= 0)
                              else fb.z(f, v)).values
        else:
            u += items[f].astype(str).map(lambda v, f=f: fb.weights_[f].get(v, 0.0)).values
    return u


def learning_curve(Z, items, kinds, runs, draws=10, budgets=BUDGETS, bt=("uniform",), log=None):
    """The table of the curve: policy, method, n, draw, r2, acc (r2 and acc: the mean over the runs).
    runs: {name: dict(con, D, d, W)} - its contract {feature: level}, its D (items x items), its rows (ia, ib,
    score_a, score_b, a_<f>, b_<f>) and its answers (W of load_run; None or missing = exact logits). bt: the policies the two BT forms are fitted on (they need no draw of their own)."""
    n_items, q = Z.shape
    test = test_mask(n_items)
    T = np.zeros((n_items, n_items), bool)
    T[np.triu_indices(n_items, 1)] = test
    T |= T.T
    names = list(runs)
    reqs = requirements(runs[c]["con"] for c in names)
    K = len(reqs)
    P, X, Y, W, RUN, KEY = {}, [], [], [], [], []
    for ri, c in enumerate(names):
        r = runs[c]
        i, j, y, te = pairs(r["D"], test, r.get("W"))
        x = x_of(r["con"], reqs)
        d = r["d"]
        a, b = d.ia.astype(int).values, d.ib.astype(int).values
        tr_rows = ~T[a, b]
        P[c] = dict(x=x, i=i[te], j=j[te], y=y[te], d=d[tr_rows],
                    row_key=np.minimum(a, b)[tr_rows] * n_items + np.maximum(a, b)[tr_rows],
                    feats=[f for f in kinds if f"a_{f}" in d])
        dz = Z[i[~te]] - Z[j[~te]]
        X.append(np.einsum("k,nq->nkq", np.r_[1.0, x], dz).reshape(len(dz), -1))
        Y.append(y[~te])
        W.append(np.full(len(dz), 1 / (len(r["con"]) + 1)))
        RUN.append(np.full(len(dz), ri))
        KEY.append(i[~te] * n_items + j[~te])
    text = Y[0].ndim == 2
    counts = ["n_a", "n_b"] if text else []
    X, Y, W, RUN, KEY = np.vstack(X), np.concatenate(Y), np.concatenate(W), np.concatenate(RUN), np.concatenate(KEY)

    def fit_grum(s):
        if not text:
            beta = np.linalg.lstsq(X[s], Y[s], rcond=None)[0]
            return beta[:q], beta[q:].reshape(K, q)
        return fit(Z, [(P[c]["x"], KEY[k] // n_items, KEY[k] % n_items, Y[k])
                       for ri, c in enumerate(names) if len(k := s[RUN[s] == ri])])

    def score_grum(a, B):
        return np.mean([metrics(Z[P[c]["i"]] @ (a + P[c]["x"] @ B) - Z[P[c]["j"]] @ (a + P[c]["x"] @ B), P[c]["y"])
                        for c in names], axis=0)

    def score_bt(s):
        lin, full = [], []
        for ri, c in enumerate(names):
            p = P[c]
            rows = p["d"][np.isin(p["row_key"], KEY[s][RUN[s] == ri])]
            if len(rows) == 0:
                lin.append(metrics(np.zeros_like(p["y"]), p["y"]))
                full.append(metrics(np.zeros_like(p["y"]), p["y"]))
                continue
            fb = FeatureBT(r2_warn=None).fit(rows[[f"{s_}_{f}" for s_ in "ab" for f in p["feats"]] + ["score_a", "score_b"] + counts],
                                             kinds=kinds)
            u = lin_utility(fb, items)
            lin.append(metrics(u[p["i"]] - u[p["j"]], p["y"]))
            fu = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=rows.ia.astype(int).astype(str),
                                                               b_item=rows.ib.astype(int).astype(str),
                                                               score_a=rows.score_a, score_b=rows.score_b,
                                                               **{c: rows[c] for c in counts})))
            u = np.array([fu.weights_["item"].get(str(k), 0.0) for k in range(n_items)])
            full.append(metrics(u[p["i"]] - u[p["j"]], p["y"]))
        return np.mean(lin, axis=0), np.mean(full, axis=0)

    out = []
    rng = np.random.default_rng(1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")      # FeatureBT on a handful of rows warns; the min-norm fit is meant
        for n in [b for b in budgets if b < len(Y)] + [len(Y)]:
            for policy, w in (("uniform", None), ("weighted", W)):
                for k in range(draws if n < len(Y) else 1):
                    s = draw(rng, len(Y), n, w)
                    res = {"GRUM": score_grum(*fit_grum(s))}
                    if policy in bt:
                        res["BT-lin"], res["BT-full"] = score_bt(s)
                    for m, (r2, acc) in res.items():
                        out.append(dict(policy=policy, method=m, n=n, draw=k, r2=r2, acc=acc))
            if log:
                log(f"n = {n} of {len(Y)} done")
    return pd.DataFrame(out)
