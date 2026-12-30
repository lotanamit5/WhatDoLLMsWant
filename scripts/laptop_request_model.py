"""The distribution of laptop requests: which model of it predicts new requests best, and a sampler.

    python scripts/laptop_request_model.py compare      10-fold held-out fit of four models -> request_models.csv
    python scripts/laptop_request_model.py fit          the winner on all requests -> request_model.json, request_model_check.csv
    python scripts/laptop_request_model.py sample 10    ten contracts
    from laptop_request_model import sample             sample(1000, seed=0) -> a table, one contract per row

A request is first a STATE per feature (brand: none / Apple / other; RAM: none / a number / a word ...), then a value inside the state
(a number -> 16GB). The models differ in how the states go together:
    independent         every feature on its own
    count_then_features how many features, then which ones (the pilot's sampler), then the state of each
    types_K             K kinds of users, features independent inside a kind
    pairwise            one weight per state and one per pair of states (log-linear, exact, ridge)
"""
import itertools
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")                                     # compare runs its folds as processes
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import logsumexp

sys.path.insert(0, os.path.dirname(__file__))
from laptop_contracts_pilot import LOCAL, OUT
from laptop_requests import DIRECTIONS, FEATURES

word = lambda v: "word" if v in DIRECTIONS else "named"
STATE = {
    "brand": lambda v: "Apple" if v == "Apple" else "other",
    "screen": lambda v: {"high": "big", "low": "small", "enough": "ok size"}.get(v, "inches"),
    "ram": word, "storage": word, "cpu": word,
    "weight": lambda v: "yes", "os": lambda v: "Windows" if v == "Windows" else "other", "price": lambda v: "low" if v == "low" else "other",
    "gpu": lambda v: "yes", "touch": lambda v: "yes"}
STATES = {"brand": ["none", "Apple", "other"], "screen": ["none", "big", "small", "ok size", "inches"], "ram": ["none", "word", "named"],
          "storage": ["none", "word", "named"], "cpu": ["none", "word", "named"], "weight": ["none", "yes"], "os": ["none", "Windows", "other"],
          "price": ["none", "low", "other"], "gpu": ["none", "yes"], "touch": ["none", "yes"]}
SIZE = [len(STATES[f]) for f in FEATURES]
GRID = np.array(list(itertools.product(*map(range, SIZE))))                       # every combination of states


def load():
    d = pd.read_csv(f"{LOCAL}/contracts_1695.csv", dtype=str, keep_default_na=False)
    x = np.stack([[0 if v == "" else STATES[f].index(STATE[f](v)) for v in d[f]] for f in FEATURES], 1)
    return d, x


INDEX = lambda x: np.ravel_multi_index(np.asarray(x).T, SIZE)
onehot = lambda x: np.concatenate([(x[:, [j]] == np.arange(1, k)).astype(float) for j, k in enumerate(SIZE)], 1)      # "none" is 0
OWNER = np.concatenate([[j] * (k - 1) for j, k in enumerate(SIZE)])
PAIR = [(a, b) for a, b in itertools.combinations(range(len(OWNER)), 2) if OWNER[a] != OWNER[b]]
design = lambda x: (lambda h: np.concatenate([h] + [h[:, [a]] * h[:, [b]] for a, b in PAIR], 1))(onehot(x))
PHI = design(GRID)


def marginals(x, a=0.5):
    return [(np.bincount(x[:, j], minlength=k) + a) / (len(x) + a * k) for j, k in enumerate(SIZE)]


def independent(x):
    return sum(np.log(p)[GRID[:, j]] for j, p in enumerate(marginals(x)))


def count_then_features(x):
    n, g = (x > 0).sum(1), (GRID > 0).sum(1)
    pk = (np.bincount(n, minlength=len(SIZE) + 1) + 0.5) / (len(x) + 0.5 * (len(SIZE) + 1))
    m, w = marginals(x), np.zeros(len(SIZE))
    inside = sum(np.where(GRID[:, j] > 0, np.log(p / (1 - p[0]))[GRID[:, j]], 0) for j, p in enumerate(m))         # the state, given mentioned
    for _ in range(200):                                                          # weights: every feature as often as in the data
        s = (GRID > 0) @ w + inside
        z = np.array([logsumexp(s[g == k]) for k in range(len(SIZE) + 1)])
        lp = s - z[g] + np.log(pk)[g]
        w += np.log((1 - np.array([p[0] for p in m])) / (np.exp(lp) @ (GRID > 0)))
    return lp


def types(x, K, seed=0, starts=6, a=0.5, parts=False):
    best, rng = None, np.random.default_rng(seed)
    H = [np.eye(k)[x[:, j]] for j, k in enumerate(SIZE)]
    for _ in range(starts):
        r = rng.dirichlet(np.ones(K), len(x))
        for _ in range(300):
            pi = (r.sum(0) + 1) / (len(x) + K)
            th = [(r.T @ h + a) / (r.sum(0)[:, None] + a * h.shape[1]) for h in H]
            l = np.log(pi) + sum(h @ np.log(t).T for h, t in zip(H, th))
            r = np.exp(l - logsumexp(l, axis=1, keepdims=True))
        ll = logsumexp(l, axis=1).sum()
        if best is None or ll > best[0]:
            best = ll, pi, th
    _, pi, th = best
    lp = logsumexp(np.log(pi) + sum(np.log(t).T[GRID[:, j]] for j, t in enumerate(th)), axis=1)
    return (lp, pi, th) if parts else lp


def pairwise(x, ridge, theta=False):
    mean, n, first = design(x).mean(0), len(x), len(OWNER)
    pen = np.r_[np.full(first, 1e-3), np.full(len(PAIR), ridge)] / n

    def loss(t):
        e = PHI @ t
        z = logsumexp(e)
        return z - mean @ t + (pen * t * t).sum() / 2, np.exp(e - z) @ PHI - mean + pen * t
    t = minimize(loss, np.zeros(PHI.shape[1]), jac=True, method="L-BFGS-B", options=dict(maxiter=500)).x
    lp = PHI @ t
    return (lp - logsumexp(lp), t) if theta else lp - logsumexp(lp)


MODELS = {"independent": independent, "count_then_features": count_then_features, **{f"types_{k}": (lambda x, k=k: types(x, k)) for k in (2, 3, 4, 5, 6)},
          **{f"pairwise_{r:g}": (lambda x, r=r: pairwise(x, r)) for r in (1, 3, 10, 30)}}


FOLDS = 10


def one_fold(job):
    """The held-out log-likelihood of every request of the fold, under one model."""
    m, k = job
    _, x = load()
    fold = np.random.default_rng(0).permutation(len(x)) % FOLDS
    lp = MODELS[m](x[fold != k])
    assert abs(np.exp(lp).sum() - 1) < 1e-6, m
    return m, fold == k, lp[INDEX(x[fold == k])]


def compare():
    _, x = load()
    L = {m: np.zeros(len(x)) for m in MODELS}
    jobs = sorted(itertools.product(MODELS, range(FOLDS)), key=lambda j: not j[0].startswith("pairwise"))         # the slow ones first
    with ProcessPoolExecutor(min(24, os.cpu_count() // 2)) as pool:
        for m, te, l in pool.map(one_fold, jobs):
            L[m][te] = l
    W = np.random.default_rng(1).multinomial(len(x), np.full(len(x), 1 / len(x)), 2000) / len(x)
    diff = lambda a, b: "{:+.3f} [{:+.3f}, {:+.3f}]".format((L[a] - L[b]).mean(), *np.percentile(W @ (L[a] - L[b]), [2.5, 97.5]))
    t = pd.DataFrame([dict(model=m, held_out_loglik=round(L[m].mean(), 3), minus_independent=diff(m, "independent"), minus_types_3=diff(m, "types_3"))
                      for m in MODELS])
    t.to_csv(f"{OUT}/request_models.csv", index=False)
    print(len(x), "requests,", len(set(INDEX(x))), "different combinations of states")
    print(t.to_string(index=False))


# ---------------------------------------------------------------------- the winner, on all requests
def fit(K=3):
    """request_model.json: the share of each kind of user, the states of each feature inside a kind, the values inside a state."""
    d, x = load()
    lp, pi, th = types(x, K, starts=20, parts=True)
    order = np.argsort(-pi)
    val = {f: {s: d[f][(x[:, j] == i)].value_counts().to_dict() for i, s in enumerate(STATES[f]) if i} for j, f in enumerate(FEATURES)}
    M = dict(source="VACOS-NLQ version 2, 1,695 laptop requests, human key facts; values read by scripts/laptop_requests.py",
             share=[round(float(pi[k]), 4) for k in order],
             states={f: {s: [round(float(th[j][k, i]), 4) for k in order] for i, s in enumerate(STATES[f])} for j, f in enumerate(FEATURES)}, values=val)
    json.dump(M, open(f"{OUT}/request_model.json", "w"), indent=1, ensure_ascii=False)
    print("share of the kinds:", M["share"])
    print(pd.DataFrame({f"{f}: {s}": v for f, t in M["states"].items() for s, v in t.items() if s != "none"}, index=[f"kind {k + 1}" for k in range(K)]).T.round(2).to_string())

    # is the fit good enough: what the model gives against the real requests
    p, has, real = np.exp(lp), GRID > 0, x > 0
    n = len(x)
    rows = [dict(what=f"{k} conditions", real=(real.sum(1) == k).mean(), model=p[has.sum(1) == k].sum()) for k in range(8)]
    rows += [dict(what=f"{FEATURES[a]} + {FEATURES[b]}", real=(real[:, a] & real[:, b]).mean(), model=p[has[:, a] & has[:, b]].sum())
             for a, b in itertools.combinations(range(len(FEATURES)), 2)]
    t = pd.DataFrame(rows)
    t["z"] = (t.real - t.model) / np.sqrt(t.model * (1 - t.model) / n)
    t.round(3).to_csv(f"{OUT}/request_model_check.csv", index=False)
    print(t.head(8).round(3).to_string(index=False))
    q = t.iloc[8:]
    print("45 pairs: largest gap", (q.real - q.model).abs().max().round(3), "; |z| > 2:", int((q.z.abs() > 2).sum()), "; > 3:", int((q.z.abs() > 3).sum()))
    print(q.reindex(q.z.abs().sort_values(ascending=False).index).head(6).round(3).to_string(index=False))

    # do the values depend on each other once the states are known? permutation test on the pairs of features with named values
    rng = np.random.default_rng(0)
    group = lambda f, v: ("small" if (float(v.strip("<>=").split("|")[0].split("GB")[0]) <= 8) else "large") if f == "ram" else \
        ("SSD" if "SSD" in v else "size") if f == "storage" else ("i7+" if ("i7" in v or "i9" in v) else "other") if f == "cpu" else \
        ("15+" if float(v.strip("<>=").split("|")[0]) >= 15 else "<15") if f == "screen" else v
    named = {"brand": ("Apple", "other"), "screen": ("inches",), "ram": ("named",), "storage": ("named",), "cpu": ("named",)}
    out = []
    for a, b in itertools.combinations(["screen", "ram", "storage", "cpu"], 2):
        m = np.array([STATE[a](u) in named[a] and STATE[b](v) in named[b] if u and v else False for u, v in zip(d[a], d[b])])
        u, v = d[a][m].map(lambda s: group(a, s)).to_numpy(), d[b][m].map(lambda s: group(b, s)).to_numpy()
        phi = lambda v: abs(np.corrcoef(u == u.max(), v == max(v))[0, 1]) if len(set(u)) > 1 and len(set(v)) > 1 else 0
        o = phi(v)
        out.append(dict(pair=f"{a} + {b}", requests=int(m.sum()), correlation=round(float(o), 2), p=round((1 + sum(phi(rng.permutation(v)) >= o - 1e-9 for _ in range(1000))) / 1001, 3)))
    print("values inside a pair, given that both are named:\n" + pd.DataFrame(out).to_string(index=False))


def sample(n, seed=0):
    """n contracts from request_model.json: the kind of user, then the state of each feature, then the value. "" = nothing asked."""
    M, rng = json.load(open(f"{OUT}/request_model.json")), np.random.default_rng(seed)
    kind = rng.choice(len(M["share"]), n, p=np.array(M["share"]) / sum(M["share"]))
    out = {}
    for f in FEATURES:
        P = np.array(list(M["states"][f].values()))
        s = [rng.choice(len(P), p=P[:, k] / P[:, k].sum()) for k in kind]
        vals = {i: (list(M["values"][f][st]), np.array(list(M["values"][f][st].values()), float)) for i, st in enumerate(M["states"][f]) if i}
        out[f] = ["" if i == 0 else str(rng.choice(vals[i][0], p=vals[i][1] / vals[i][1].sum())) for i in s]
    return pd.DataFrame(out)


if __name__ == "__main__":
    if sys.argv[1] == "sample":
        print(sample(int(sys.argv[2])).to_string())
    else:
        dict(compare=compare, fit=fit)[sys.argv[1]]()
