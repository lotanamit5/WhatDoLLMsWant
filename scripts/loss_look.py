"""Squared error on the log-odds (OLS, what the project does) against cross entropy on the probabilities (the classical BT loss), for
Nir's question of 2026-12-29. A look beside the report: it reads data/ through the gate and writes figs/loss_look/ only. FeatureBT and
src/grum.py stay the fits of the project; the cross entropy fit lives here, for the comparison only.

Same data for both losses: D of a pair (orders and templates averaged), P = sigmoid(D). Fitted on 80% of the pairs, measured on the
other 20% (grum.TEST), the mean over the runs of a report. Three models: BT-full, BT-lin (one per contract), GRUM (one for all).
    acc        the winner (P > 0.5) is predicted                          r2_logodds   1 - sum (D - u)^2 / sum D^2
    acc_near   the same, pairs with P of the winner below .75             r2_prob      1 - sum (P - p)^2 / sum (P - 1/2)^2
    acc_far    the same, the others                                       ce_expl      1 - sum KL(P, p) / sum KL(P, 1/2)
Also noise.csv: by the size of the predicted log-odds, the RMS residual of BT-full and the SD between the templates.

    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/loss_look.py
"""
import os
import sys
import time
import warnings
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "4")
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src import grum
from src.auxiliary import load_runs
from src.domains import DOMAINS

OUT = "figs/loss_look"
REPORTS = [(d, m) for d in sorted(DOMAINS) if os.path.isdir(f"reports/{d}") for m in sorted(os.listdir(f"reports/{d}"))
           if os.path.isfile(f"reports/{d}/{m}/numbers.csv") and "__" not in m]
sig = lambda x: 1 / (1 + np.exp(-np.clip(x, -700, 700)))
soft = lambda x: np.logaddexp(0, x)
BANDS = [0, 1, 2, 4, 6, 8, 12, 99]


def kl(y, u):
    """KL(sigmoid(y) || sigmoid(u)) = the cross entropy minus the part no model can remove. A Bregman divergence of softplus."""
    return np.maximum(soft(u) - soft(y) - sig(y) * (u - y), 0)


def runs_of(domain, model):
    data = DOMAINS[domain]
    RUNS, _ = load_runs(data, model, quiet=True)
    n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
    setting = sorted(n.index, key=lambda s: (-n[s], s[1] != data.frame, s))[0]
    items = data.items().reset_index(drop=True)
    test = grum.test_mask(len(items))
    R = {k[4]: r for k, r in RUNS.items() if (k[2], k[3], k[5]) == setting}
    cons = {c: {f: str(v) for f, v in r["cfg"]["constraints"].items()} for c, r in R.items()}
    reqs = grum.requirements(cons.values())
    out = {}
    for c, r in R.items():
        i, j, y, t = grum.pairs(r["D"], test)
        g = (r["Mt"] - r["Mt"].transpose(0, 2, 1)) / 2
        out[c] = (grum.x_of(cons[c], reqs), i, j, y, t, g[:, i, j].std(0, ddof=1) if len(g) > 1 else np.full(len(i), np.nan))
    return grum.encode(items, data.features)[0], out


def loss_ce(Z, runs, W):
    return sum(kl(y, (Z[i] - Z[j]) @ (np.r_[1.0, x] @ W)).sum() for x, i, j, y in runs)


def fit_ce(Z, runs, W, steps=1000, tol=1e-8):
    """Cross entropy by damped Newton (Levenberg-Marquardt), from W (rows: base, then one per requirement). Convex: one minimum. The
    damping is needed: with nearly all the pairs at P = 0 or 1 the Hessian is almost singular and a plain Newton step gets stuck.
    Returns W, the number of steps, and the largest entry of the gradient per pair (0 at the minimum)."""
    K, q = W.shape
    L, N, mu = loss_ce(Z, runs, W), sum(len(r[1]) for r in runs), 1e-4
    new = True
    for s in range(steps):
        if new:
            H, g = np.zeros((K * q,) * 2), np.zeros(K * q)
            for x, i, j, y in runs:
                x, dz = np.r_[1.0, x], Z[i] - Z[j]
                p = sig(dz @ (x @ W))
                H += np.kron(np.outer(x, x), dz.T @ (dz * (p * (1 - p))[:, None]))
                g += np.kron(x, dz.T @ (p - sig(y)))
            if np.abs(g).max() / N < tol:
                break
        step = np.linalg.solve(H + mu * np.eye(len(H)), g).reshape(K, q)
        L2 = loss_ce(Z, runs, W - step)
        new = L2 < L
        if new:
            W, L, mu = W - step, L2, max(mu / 10, 1e-10)
        else:
            mu *= 4
            if mu > 1e8:
                break
    return W, s, np.abs(g).max() / N


def measure(y, u):
    P, p, near = sig(y), sig(u), sig(np.abs(y)) < .75
    ok = np.where(u == 0, .5, np.sign(u) == np.sign(y))
    return dict(acc=ok.mean(), acc_near=ok[near].mean() if near.any() else np.nan, acc_far=ok[~near].mean() if (~near).any() else np.nan,
                r2_logodds=1 - ((y - u) ** 2).sum() / (y ** 2).sum(), r2_prob=1 - ((P - p) ** 2).sum() / ((P - .5) ** 2).sum(),
                ce_expl=1 - kl(y, u).sum() / kl(y, 0 * y).sum(), near_share=near.mean())


def one(dm):
    warnings.simplefilter("ignore")
    Z, runs = runs_of(*dm)
    tr = {c: (x, i[~t], j[~t], y[~t]) for c, (x, i, j, y, t, _) in runs.items()}
    eye, rows, noise, sec = np.eye(len(Z))[:, 1:], [], [], dict(ols=0.0, ce=0.0)
    zero = np.zeros(0)
    U = {}
    for name, A, group in ([("BT-full", eye, {c: [c]}) for c in runs] + [("BT-lin", Z, {c: [c]}) for c in runs] + [("GRUM", Z, {"all": list(runs)})]):
        for _, cs in group.items():
            data = [(tr[c][0] if name == "GRUM" else zero, *tr[c][1:]) for c in cs]
            if name == "GRUM":
                t0 = time.time(); a, B = grum.fit(A, data); W = np.vstack([a, B]); sec["ols"] += time.time() - t0
            else:
                t0 = time.time(); a, _ = grum.fit(A, [(np.zeros(1), *d[1:]) for d in data]); W = a[None]; sec["ols"] += time.time() - t0
            t0 = time.time(); V, steps, grad = fit_ce(A, data, W); sec["ce"] += time.time() - t0
            for d, c in zip(data, cs):
                for loss, w in (("squared, log-odds", W), ("cross entropy", V)):
                    U[name, loss, c] = A @ (np.r_[1.0, d[0]] @ w)
                rows += [dict(model=name, loss=loss, contract=c, steps=steps, grad=grad,
                              **measure(runs[c][3][runs[c][4]], (U[name, loss, c][runs[c][1]] - U[name, loss, c][runs[c][2]])[runs[c][4]]))
                         for loss in ("squared, log-odds", "cross entropy")]
    for c, (x, i, j, y, t, sd) in runs.items():
        for loss in ("squared, log-odds", "cross entropy"):
            u = (U["BT-full", loss, c][i] - U["BT-full", loss, c][j])
            noise.append(pd.DataFrame(dict(fit=loss, contract=c, band=np.digitize(np.abs(u[t]), BANDS) - 1, res2=(y - u)[t] ** 2, sd2=sd[t] ** 2, v=(sig(u) * sig(-u))[t])))
    # do the two losses rank the items alike? Spearman of the item utilities, BT-full and BT-lin
    sp = {n: np.mean([pd.Series(U[n, "squared, log-odds", c]).corr(pd.Series(U[n, "cross entropy", c]), method="spearman") for c in runs]) for n in ("BT-full", "BT-lin")}
    print(*dm, len(runs), "runs", {k: round(v, 1) for k, v in sec.items()}, {k: round(v, 3) for k, v in sp.items()}, flush=True)
    tag = dict(domain=dm[0], llm=dm[1])
    return (pd.DataFrame(rows).assign(**tag), pd.concat(noise).groupby(["fit", "band"]).agg(n=("res2", "size"), res2=("res2", "mean"), sd2=("sd2", "mean"), v=("v", "mean")).reset_index().assign(**tag),
            dict(**tag, **{f"spearman {k}": v for k, v in sp.items()}, **{f"seconds {k}": v for k, v in sec.items()}))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(6) as p:
        A, B, C = zip(*p.map(one, REPORTS, chunksize=1))
    pd.concat(A).round(5).to_csv(f"{OUT}/fit_runs.csv", index=False)
    pd.concat(B).round(5).to_csv(f"{OUT}/noise.csv", index=False)
    pd.DataFrame(C).round(4).to_csv(f"{OUT}/reports.csv", index=False)
