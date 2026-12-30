"""A distribution over requests, learned from a table of real ones; the same code for every dataset of this folder.

A request is a table row: one column per feature, "" = nothing asked. Each value belongs to a STATE of its feature (RAM: none / a word /
8GB or less / 16GB or more); the models are about which states go together, and the value inside a state comes from a real request.

    independent           every feature on its own
    count_then_features   how many features, then which ones, then the state of each
    types_K               K kinds of users, features independent inside a kind
    pairs_R               one weight per state and one per pair of states (log-linear, exact over all combinations, ridge R)

The checks: held_out (which model gives new requests the highest probability) and tell_apart (can a classifier tell drawn requests from
real ones it was not fitted on: AUC 0.5 = no). A one-off analysis, not connected to the pipeline.
"""
import itertools

import numpy as np
import pandas as pd
import torch
from scipy.optimize import minimize
from scipy.special import logsumexp

torch.set_num_threads(2)
DEV = "cuda" if torch.cuda.is_available() else "cpu"


class Space:
    """The features, their states ("none" is always 0) and every combination of states."""

    def __init__(self, states, state_of):
        self.features, self.states, self.state_of = list(states), {f: ["none"] + list(s) for f, s in states.items()}, state_of
        self.size = [len(s) for s in self.states.values()]
        self.grid = np.stack(np.unravel_index(np.arange(np.prod(self.size)), self.size), 1).astype(np.int8)
        self.owner = np.concatenate([[j] * (k - 1) for j, k in enumerate(self.size)])
        self.H = torch.tensor(self.onehot(self.grid), device=DEV, dtype=torch.float64)

    def onehot(self, x):
        return np.concatenate([x[:, [j]] == np.arange(1, k) for j, k in enumerate(self.size)], 1).astype(float)

    def encode(self, d):
        return np.stack([[0 if v == "" else self.states[f].index(self.state_of[f](v)) for v in d[f]] for f in self.features], 1)

    def index(self, x):
        return np.ravel_multi_index(np.asarray(x).T, self.size)


# ---------------------------------------------------------------------- the models: states of real requests -> log P of every combination
def marginals(sp, x, a=0.5):
    return [(np.bincount(x[:, j], minlength=k) + a) / (len(x) + a * k) for j, k in enumerate(sp.size)]


def independent(sp, x):
    return sum(np.log(p)[sp.grid[:, j]] for j, p in enumerate(marginals(sp, x)))


def count_then_features(sp, x):
    J, m, g = len(sp.size), marginals(sp, x), (sp.grid > 0).sum(1)
    pk = (np.bincount((x > 0).sum(1), minlength=J + 1) + 0.5) / (len(x) + 0.5 * (J + 1))
    inside, w = sum(np.where(sp.grid[:, j] > 0, np.log(p / (1 - p[0]))[sp.grid[:, j]], 0) for j, p in enumerate(m)), np.zeros(J)
    masks = np.array(list(itertools.product([0, 1], repeat=J)))                   # the weights are found on the 2^J sets of features
    size, want = masks.sum(1), 1 - np.array([p[0] for p in m])
    for _ in range(300):
        s = masks @ w
        z = np.array([logsumexp(s[size == k]) for k in range(J + 1)])
        w += np.log(want / (np.exp(s - z[size]) * pk[size] @ masks))
    s = masks @ w
    z = np.array([logsumexp(s[size == k]) for k in range(J + 1)])
    return (sp.grid > 0) @ w + inside - z[g] + np.log(pk)[g]


def types(sp, x, K, seed=0, starts=5, a=0.5, parts=False):
    best, rng, H = None, np.random.default_rng(seed), [np.eye(k)[x[:, j]] for j, k in enumerate(sp.size)]
    for _ in range(starts):
        r = rng.dirichlet(np.ones(K), len(x))
        for _ in range(200):
            pi = (r.sum(0) + 1) / (len(x) + K)
            th = [(r.T @ h + a) / (r.sum(0)[:, None] + a * h.shape[1]) for h in H]
            l = np.log(pi) + sum(h @ np.log(t).T for h, t in zip(H, th))
            r = np.exp(l - logsumexp(l, axis=1, keepdims=True))
        ll = logsumexp(l, axis=1).sum()
        if best is None or ll > best[0]:
            best = ll, pi, th
    _, pi, th = best
    lp = logsumexp(np.log(pi) + sum(np.log(t).T[sp.grid[:, j]] for j, t in enumerate(th)), axis=1)
    return (lp, pi, th) if parts else lp


def pairs(sp, x, ridge, weights=False):
    M, n = len(sp.owner), len(x)
    a, b = np.triu_indices(M, 1)
    keep = sp.owner[a] != sp.owner[b]
    a, b, h = a[keep], b[keep], sp.onehot(x)
    mean = np.r_[h.mean(0), (h[:, a] * h[:, b]).mean(0)]
    pen = np.r_[np.full(M, 1e-2), np.full(len(a), ridge)] / n

    def energy(t):
        W = np.zeros((M, M))
        W[a, b] = t[M:]
        return sp.H @ torch.tensor(t[:M], device=DEV) + ((sp.H @ torch.tensor(W, device=DEV)) * sp.H).sum(1)

    def loss(t):
        e = energy(t)
        z = torch.logsumexp(e, 0)
        q = sp.H * torch.exp(e - z)[:, None]
        m2 = (q.T @ sp.H).cpu().numpy()
        return float(z) - mean @ t + (pen * t * t).sum() / 2, np.r_[np.diag(m2), m2[a, b]] - mean + pen * t
    t = minimize(loss, np.zeros(M + len(a)), jac=True, method="L-BFGS-B", options=dict(maxiter=300, ftol=1e-9)).x
    e = energy(t)
    lp = (e - torch.logsumexp(e, 0)).cpu().numpy()
    return (lp, t, a, b) if weights else lp


def fit(sp, x, name):
    kind, _, k = name.rpartition("_")
    return {"independent": independent, "count_then_features": count_then_features}[name](sp, x) if not k.isdigit() else \
        types(sp, x, int(k)) if kind == "types" else pairs(sp, x, float(k))


# ---------------------------------------------------------------------- the checks
MODELS = ["independent", "count_then_features", "types_2", "types_3", "types_4", "types_6", "pairs_1", "pairs_3", "pairs_10", "pairs_30"]


def held_out(sp, x, models=MODELS, folds=10, seed=0):
    """Mean log-likelihood of requests that the model was not fitted on, and the gain over `independent`, bootstrap over requests."""
    fold, L = np.random.default_rng(seed).permutation(len(x)) % folds, {m: np.zeros(len(x)) for m in models}
    for m in models:
        for k in range(folds):
            lp = fit(sp, x[fold != k], m)
            assert abs(np.exp(lp).sum() - 1) < 1e-6, m
            L[m][fold == k] = lp[sp.index(x[fold == k])]
    W = np.random.default_rng(1).multinomial(len(x), np.full(len(x), 1 / len(x)), 2000) / len(x)
    best = max(models, key=lambda m: L[m].mean())
    ci = lambda d: "{:+.3f} [{:+.3f}, {:+.3f}]".format(d.mean(), *np.percentile(W @ d, [2.5, 97.5]))
    return pd.DataFrame([dict(model=m, held_out=round(L[m].mean(), 3), gain_over_independent=ci(L[m] - L["independent"]), minus_best=ci(L[m] - L[best])) for m in models]), best


def draw_states(sp, lp, n, rng):
    p = np.exp(lp - lp.max())
    return sp.grid[np.searchsorted(np.cumsum(p) / p.sum(), rng.random(n))].astype(int)


def auc(score, y):
    r = pd.Series(score).rank().to_numpy()
    n1 = y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def classify(A, B, sp, folds=5, ridge=3.0, seed=0):
    """AUC of a logistic regression on the states and on every pair of states: A or B? Out of fold."""
    h = sp.onehot(np.r_[A, B])
    a, b = np.triu_indices(h.shape[1], 1)
    keep = sp.owner[a] != sp.owner[b]
    F = np.c_[h, h[:, a[keep]] * h[:, b[keep]], (h.sum(1)[:, None] == np.arange(8))]
    F = torch.tensor(F[:, F.sum(0) > 4], device=DEV)
    y = np.r_[np.zeros(len(A)), np.ones(len(B))]
    fold, s, Y = np.random.default_rng(seed).permutation(len(y)) % folds, np.zeros(len(y)), torch.tensor(y, device=DEV)
    for k in range(folds):
        tr, w = torch.tensor(fold != k, device=DEV), torch.zeros(F.shape[1] + 1, dtype=torch.float64, device=DEV)
        X, yt = torch.cat([F, torch.ones(len(F), 1, dtype=torch.float64, device=DEV)], 1), Y[tr]
        R = torch.full((X.shape[1],), ridge, dtype=torch.float64, device=DEV)
        R[-1] = 1e-6
        for _ in range(12):                                                       # Newton steps
            p = torch.sigmoid(X[tr] @ w)
            G = X[tr].T @ (p - yt) + R * w
            w = w - torch.linalg.solve((X[tr] * (p * (1 - p) + 1e-9)[:, None]).T @ X[tr] + torch.diag(R), G)
        s[fold == k] = (X[~tr] @ w).cpu().numpy()
    return auc(s, y)


def tell_apart(sp, x, models, reps=20):
    """Fit on half of the requests, draw as many as the other half, and try to tell the draw from that other half."""
    out, rng = {m: [] for m in ["real vs real"] + list(models)}, np.random.default_rng(0)
    for r in range(reps):
        o = rng.permutation(len(x))
        a, b = x[o[:len(x) // 2]], x[o[len(x) // 2:]]
        out["real vs real"].append(classify(a, b, sp, seed=r))
        for m in models:
            out[m].append(classify(draw_states(sp, fit(sp, a, m), len(b), rng), b, sp, seed=r))
    return pd.DataFrame([dict(drawn_by=m, auc=round(np.mean(v), 3), sd_over_splits=round(np.std(v), 3)) for m, v in out.items()])


# ---------------------------------------------------------------------- the sampler
def fill_values(sp, s, x, d, rng, allowed=None, together=()):
    """States -> values. A value is copied from a random real request that has the same state of the feature. The features of `together`
    are copied from one request as far as possible, so that 16GB stays with an i7. allowed[f]: the values that may be used."""
    V, J = d[sp.features].to_numpy(), len(sp.features)
    ok = x > 0 if allowed is None else np.array([[v in allowed[f] for f, v in zip(sp.features, row)] for row in V])
    out, group = np.full((len(s), J), "", object), [sp.features.index(f) for f in together]
    for j in set(range(J)) - set(group):
        for k in range(1, sp.size[j]):
            pool, at = V[(x[:, j] == k) & ok[:, j], j], np.flatnonzero(s[:, j] == k)
            if len(pool):
                out[at, j] = rng.choice(pool, len(at))
    for i in np.flatnonzero((s[:, group] > 0).any(1)) if group else []:
        left = np.array([j for j in group if s[i, j] > 0])
        while len(left):
            same = (x[:, left] == s[i, left]) & ok[:, left]
            k = same.sum(1)
            if k.max() == 0:                                                      # no allowed value for this state: nothing asked
                break
            r = rng.choice(np.flatnonzero(k == k.max()))
            out[i, left[same[r]]] = V[r, left[same[r]]]
            left = left[~same[r]]
    return pd.DataFrame(out, columns=sp.features)


def compare_tables(sp, real, drawn):
    """Shares in the real and in the drawn requests: number of conditions, features, pairs of features."""
    r, s = (real[sp.features] != "").to_numpy(), (drawn[sp.features] != "").to_numpy()
    rows = [("count", str(k), (r.sum(1) == k).mean(), (s.sum(1) == k).mean()) for k in range(9)]
    rows += [("feature", f, r[:, j].mean(), s[:, j].mean()) for j, f in enumerate(sp.features)]
    rows += [("pair", f"{sp.features[a]} + {sp.features[b]}", (r[:, a] & r[:, b]).mean(), (s[:, a] & s[:, b]).mean()) for a, b in itertools.combinations(range(len(sp.features)), 2)]
    for f in sp.features:
        v, u = real[f][real[f] != ""].value_counts() / len(real), drawn[f][drawn[f] != ""].value_counts() / len(drawn)
        rows += [("value", f"{f}={k}", v[k], u.get(k, 0)) for k in v.index if v[k] >= 0.005]
    t = pd.DataFrame(rows, columns=["what", "name", "real", "drawn"])
    t["z"] = (t.real - t.drawn) / np.sqrt(np.maximum(t.drawn * (1 - t.drawn), 1e-6) / len(real))
    return t.round(4)
