"""The GRUM with a distance between the items (a Moderate Utility Model), and whether leakage survives it. 2026-12-20,
exploratory; new fits of existing data, nothing collected. Fitted on D (gamma stays outside: S is the same in all).

    w(c) = a + sum_k x_ck B_k;   t = u_x - u_y = sum_f g_f,  g_f = the gap in utility on feature f under contract c
    identity  D = t                      tanh   D = c tanh(t / c)           (the cap, gamma outside)
    count     D = t / (1 + kappa d), d = the number of features that differ (= "mum" of linkfit.py)
    tv        the same with Tversky's elimination-by-aspects distance: d = sum over the features that differ of
              v_f(x) + v_f(y), v_f = the weight of the level above the worst level of f
    l1        the same with the distance of Shubatt & Yang (2024): d = sum_f |g_f|. (The "1 +" is ours: they use t / d.)
Every fit twice: "full" (a + B) and "diag" (a + only the blocks of the requirement's own feature: no leakage).
Levenberg-Marquardt on the block normal equations (D depends on the parameters only through w(c)).

    distgrum.py check                    Jacobians, and the identity / tanh / count fits against fit_all.py
    distgrum.py fit | boot | post        each skips what is in the cache
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import pickle  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import warnings  # noqa: E402
import zlib  # noqa: E402
from multiprocessing import Pool  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.linalg import solve as lin_solve  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit_all as F  # noqa: E402
from common import REPORTS, ROOT, triads  # noqa: E402
from effects import coef_meta, coefs  # noqa: E402
from triads import triad_stats  # noqa: E402
import grumfit  # noqa: E402

MODELS = ["identity", "tanh", "count", "tv", "l1"]
B, SEED, CHUNKS = 200, 20261220, 5
BOOT_TOL = 1e-5     # checked against 1e-8 on 3 reports: 95% of the coefficients move by < 0.03 of the spread of the draws


class Data:
    """The pairs of every run of one report, stacked, for one part (train / test / None = all)."""

    def __init__(self, R, part=None):
        st = self.st = grumfit.setup(R, part)
        rs = [st["runs"][c] for c in st["names"]]
        self.q, self.K, self.Z = st["q"], st["K"], st["Z"]
        self.U = np.stack([r["u"] for r in rs])
        self.X = np.concatenate([r["dz"] for r in rs])
        self.y = np.concatenate([r["y"] for r in rs])
        self.i, self.j = np.concatenate([r["i"] for r in rs]), np.concatenate([r["j"] for r in rs])
        self.cut = np.r_[0, np.cumsum([len(r["y"]) for r in rs])]
        self.run = np.repeat(np.arange(len(rs)), np.diff(self.cut))
        V = np.stack([R["items"][f].astype(str).values for f in R["features"]], 1)
        self.dif = V[self.i] != V[self.j]
        self.fcols = [np.array([k for k, f in enumerate(st["feat"]) if f == g], int) for g in R["features"]]


def predict(model, S, beta, phi, jac=False):
    """beta: (K+1) x q. D-hat (and t; with jac: dD/dw(c) per pair, dD/dphi)."""
    W = S.U @ beta
    X = S.X
    XW = X * W[S.run]
    t = XW.sum(1)
    if model == "identity":
        return (t, t, X, np.zeros(len(t))) if jac else (t, t)
    if model == "tanh":                                                         # phi = 1 / c
        th = np.tanh(phi * t)
        D = th / phi
        return (D, t, X * (1 - th ** 2)[:, None], t * (1 - th ** 2) / phi - th / phi ** 2) if jac else (D, t)
    d, dd = np.zeros(len(t)), np.zeros_like(X) if jac else None
    if model == "count":
        d = S.dif.sum(1).astype(float)
    elif model == "l1":
        for cg in S.fcols:
            g = XW[:, cg].sum(1)
            d += np.abs(g)
            if jac:
                dd[:, cg] = np.sign(g)[:, None] * X[:, cg]
    else:
        for c in range(len(W)):
            sl = slice(S.cut[c], S.cut[c + 1])
            i, j = S.i[sl], S.j[sl]
            for f, cg in enumerate(S.fcols):
                v = S.Z[:, cg] @ W[c, cg]
                b, on = int(v.argmin()), S.dif[sl, f]
                d[sl] += on * (v[i] + v[j] - 2 * v[b])
                if jac:
                    dd[sl.start:sl.stop, cg] = on[:, None] * (S.Z[i][:, cg] + S.Z[j][:, cg] - 2 * S.Z[b, cg])
    s = 1 + phi * d
    if not jac:
        return t / s, t
    return t / s, t, X / s[:, None] - (t * phi / s ** 2)[:, None] * dd, -t * d / s ** 2


def normal(S, r, J, Jp, w):
    """Normal equations in (beta, phi): sum over runs of kron(u u', J' W J)."""
    n1, q = S.K + 1, S.q
    G, h = np.zeros((n1 * q + 1,) * 2), np.zeros(n1 * q + 1)
    if w is not None:
        wr, wp = w * r, w * Jp
    else:
        wr, wp = r, Jp
    for c, u in enumerate(S.U):
        sl = slice(S.cut[c], S.cut[c + 1])
        Jc = J[sl]
        A = Jc.T @ (Jc if w is None else Jc * w[sl, None])
        b, m = Jc.T @ wr[sl], Jc.T @ wp[sl]
        for k in np.flatnonzero(u):
            kk = slice(k * q, (k + 1) * q)
            h[kk] += u[k] * b
            G[kk, -1] += u[k] * m
            for l in np.flatnonzero(u):
                G[kk, l * q:(l + 1) * q] += u[k] * u[l] * A
    G[-1, :-1] = G[:-1, -1]
    G[-1, -1], h[-1] = wp @ Jp, wp @ r
    return G, h


def lm(model, S, beta, phi, cols, w=None, maxit=300, tol=1e-10):
    """Weighted least squares of D from (beta, phi) over the columns `cols` (and phi >= 0)."""
    sse = lambda r: float(r @ r if w is None else (w * r) @ r)                                 # noqa: E731
    idx = np.r_[cols, (S.K + 1) * S.q]
    lam, small = 1e-3, 0
    Dh, _, J, Jp = predict(model, S, beta, phi, True)
    cur = sse(S.y - Dh)
    for it in range(maxit):
        G, h = normal(S, S.y - Dh, J, Jp, w)
        G, h = G[np.ix_(idx, idx)], h[idx]
        dg = np.maximum(np.diag(G), 1e-9 * max(np.diag(G)[:-1].max(), 1e-300))
        dg[-1] = max(G[-1, -1], 1e-300)
        for _ in range(25):
            step = np.zeros((S.K + 1) * S.q + 1)
            step[idx] = lin_solve(G + np.diag((lam + 1e-11) * dg), h, assume_a="pos", check_finite=False)
            b1, p1 = beta + step[:-1].reshape(beta.shape), phi + step[-1]
            p1 = max(p1, 1e-9 if model == "tanh" else 0.0)
            new = sse(S.y - predict(model, S, b1, p1)[0])
            if new < cur:
                break
            lam = max(lam, 1e-9) * 5
        else:
            break                                                                              # no step helps: done
        small = small + 1 if cur - new < tol * cur else 0
        beta, phi, cur, lam = b1, p1, new, lam / 5
        if small >= 3:
            break
        Dh, _, J, Jp = predict(model, S, beta, phi, True)
    return beta, phi, cur, it + 1


def min_norm(S, beta):
    """Requirements that never come apart in the contracts: the min-norm split, as the pinv of the identity fit."""
    return np.linalg.pinv(S.U) @ (S.U @ beta)


def ident(S, cols, y=None):
    st = S.st if y is None else S.st
    G, h, yy = grumfit.normal(st, y=None if y is None else {c: y[S.cut[k]:S.cut[k + 1]] for k, c in enumerate(st["names"])})
    return grumfit.solve(G, h, yy, cols)[0].reshape(S.K + 1, S.q)


def fit(model, S, block, extra=()):
    cols = S.st["blocks"][block]
    b0 = ident(S, cols)
    if model == "identity":
        return dict(beta=b0, phi=0.0, sse=float(((S.y - predict(model, S, b0, 0.0)[0]) ** 2).sum()), its=0)
    sc = max(float(np.quantile(np.abs(S.y), 0.95)), 0.05)
    ks = (0.03, 0.15, 0.5) if model == "count" else (0.5 / sc, 1 / sc, 2 / sc) if model == "tanh" else (0.1 / sc, 0.5 / sc, 1.5 / sc)
    starts = [(b0 * m, k) for k, m in zip(ks, (1.1, 1.5, 3.0))] + list(extra)
    tries = sorted((lm(model, S, b, p, cols, maxit=40) for b, p in starts), key=lambda x: x[2])
    b, p, s, it = lm(model, S, *tries[0][:2], cols, maxit=600)
    return dict(beta=min_norm(S, b) if block == "full" else b, phi=p, sse=s, its=it, spread=tries[-1][2] / s - 1)


def name(kind, dm, *x):
    return f"{F.RAW}/dist_{kind}__" + "__".join([*dm, *map(str, x)]) + ".pkl"


def save(fn, obj):
    pickle.dump(obj, open(fn + ".tmp", "wb"))
    os.replace(fn + ".tmp", fn)


def fit_task(tk):
    dm, model, part = tk
    fn = name("fit", dm, model, part or "all")
    if os.path.isfile(fn):
        return fn
    t0, R = time.time(), F.get(dm)
    S = Data(R, part)
    out = {"diag": fit(model, S, "diag")}
    out["full"] = fit(model, S, "full", [(out["diag"]["beta"], out["diag"]["phi"])])           # so full <= diag
    if part == "train":
        Te = Data(R, "test")
        for b in out.values():
            e = (Te.y - predict(model, Te, b["beta"], b["phi"])[0]) ** 2
            b.update(sse_test=float(e.sum()), sse_run=np.add.reduceat(e, Te.cut[:-1]), ss_test=float((Te.y ** 2).sum()),
                     n_test=len(e))
    save(fn, dict(**out, names=S.st["names"], reqs=S.st["reqs"], seconds=time.time() - t0))
    print(*dm, model, part or "all", f"{time.time() - t0:.0f}s", flush=True)
    return fn


def boot_task(tk):
    dm, model, ch = tk
    fn = name("boot", dm, model, ch)
    if os.path.isfile(fn):
        return fn
    t0, R = time.time(), F.get(dm)
    S = Data(R)
    f0 = pickle.load(open(name("fit", dm, model, "all"), "rb"))["full"]
    meta = coef_meta(S.st, R["items"], R["features"])
    union, pos = np.unique(S.i * R["NI"] + S.j, return_inverse=True)
    rng = np.random.default_rng([SEED, zlib.crc32("/".join(dm).encode())])                     # the same draws for all models
    counts = rng.multinomial(len(union), np.full(len(union), 1 / len(union)), size=B)[ch::CHUNKS]
    cols, est, phi, a = S.st["blocks"]["full"], [], [], []
    for cn in counts:
        b, p, _, _ = lm(model, S, f0["beta"], f0["phi"], cols, w=cn[pos].astype(float), maxit=60, tol=BOOT_TOL)
        b = min_norm(S, b)
        est.append(coefs(S.st, b.ravel(), meta))
        phi.append(p)
        a.append(b[0])
    save(fn, dict(est=np.array(est), phi=np.array(phi), a=np.array(a)))
    print("boot", *dm, model, ch, f"{time.time() - t0:.0f}s", flush=True)
    return fn


def post_task(dm):
    """Leakage read from the all-pairs fits; the leakage plain GRUM finds in a world without any; triangles and SST."""
    fn = name("post", dm)
    if os.path.isfile(fn):
        return fn
    R = F.get(dm)
    S = Data(R)
    meta = coef_meta(S.st, R["items"], R["features"])
    off = np.array([m["block"] == "off-diagonal" for m in meta])
    fits = {m: pickle.load(open(name("fit", dm, m, "all"), "rb")) for m in MODELS}
    rows, est, spur = [], {}, {}
    for m, f in fits.items():
        b = f["full"]["beta"]
        e = est[m] = coefs(S.st, b.ravel(), meta)
        b0 = np.vstack([b[:1], np.repeat(b[:1], S.K, 0)])
        w0 = coefs(S.st, b0.ravel(), meta)[off]
        lam = -(e[off] @ w0) / (w0 @ w0)
        row = dict(domain=dm[0], model=dm[1], dist=m, phi=f["full"]["phi"], leak_rel=np.sqrt((e[off] ** 2).mean() / (w0 ** 2).mean()),
                   shrink=lam, shrink_R2=1 - ((e[off] + lam * w0) ** 2).sum() / (e[off] ** 2).sum())
        if m != "identity":                       # data made by this model WITHOUT leakage, read by plain GRUM with leakage
            sy = predict(m, S, f["diag"]["beta"], f["diag"]["phi"])[0]
            s = spur[m] = coefs(S.st, ident(S, S.st["blocks"]["full"], sy).ravel(), meta)
            x, y = s[off], est["identity"][off]
            row.update(spur_r=np.corrcoef(x, y)[0, 1], spur_R2=1 - ((y - x) ** 2).sum() / (y ** 2).sum(), spur_size=np.sqrt((x ** 2).sum() / (y ** 2).sum()),
                       spur_sign=(np.sign(x) == np.sign(y)).mean())
        rows.append(row)
    t2 = pd.read_csv(f"{ROOT}/reports/tmp_1219/triads_all_runs.csv").set_index(["domain", "model", "contract"])
    rng = np.random.default_rng([SEED, 1, zlib.crc32("/".join(dm).encode())])
    tri_rows, n = [], R["NI"]
    pr = {m: predict(m, S, f["full"]["beta"], f["full"]["phi"]) for m, f in fits.items()}
    for k, c in enumerate(S.st["names"]):
        sl = slice(S.cut[k], S.cut[k + 1])
        i, j, y = S.i[sl], S.j[sl], S.y[sl]
        tri = triads(i, j, n)
        if not len(tri):
            continue
        idx = -np.ones((n, n), int)
        idx[i, j] = np.arange(len(i))
        ab, bc, ac = idx[tri[:, 0], tri[:, 1]], idx[tri[:, 1], tri[:, 2]], idx[tri[:, 0], tri[:, 2]]
        sh = lambda v: triad_stats(v[ab], v[bc], -v[ac])[0]                                    # noqa: E731
        o = sh(y)
        sd, Z = t2.loc[(*dm, c), "noise_sd_D"], rng.standard_normal((20, len(y)))
        for m, (Dh, t) in pr.items():
            sm = [sh(Dh[sl] + sd * z) for z in Z]
            tri_rows.append(dict(domain=dm[0], model=dm[1], contract=c, dist=m, obs_sst=o["sst"], obs_mst=o["mst"],
                                 sst=np.mean([s["sst"] for s in sm]), mst=np.mean([s["mst"] for s in sm]),
                                 **{f"after_{a}": v for a, v in F.tri_stats(t[sl] + y - Dh[sl], i, j, n, tri).items()}))
    save(fn, dict(rows=rows, tri=tri_rows, meta=meta, est=est, spur=spur))
    return fn


def boots(dm, model):
    """Not l1 in the stocks: there kappa d >> 1 (D = t / d / kappa, the original Shubatt & Yang form), so the scale of the
    utilities, and with it the size of B, is not identified."""
    return not (model == "l1" and dm[0] == "real_stocks")


def check():
    dm = ("synthetic_laptops", "gemma-27")
    R = F.get(dm)
    S, rng = Data(R), np.random.default_rng(0)
    for m in MODELS[1:]:
        b, p = rng.normal(0, 2, (S.K + 1, S.q)), 0.13
        _, _, J, Jp = predict(m, S, b, p, True)
        db, dp, h = rng.normal(size=b.shape), rng.normal(), 1e-6
        num = (predict(m, S, b + h * db, p + h * dp)[0] - predict(m, S, b - h * db, p - h * dp)[0]) / (2 * h)
        print(m, "Jacobian error", np.abs(num - (J * (S.U @ db)[S.run]).sum(1) - Jp * dp).max())
    old = {r["link"]: r for r in pickle.load(open(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl", "rb"))["rows"]}
    Tr, Te = Data(R, "train"), Data(R, "test")
    for m, l in (("identity", "identity"), ("tanh", "tanh"), ("count", "mum"), ("l1", None), ("tv", None)):
        t0, f = time.time(), fit(m, Tr, "full")
        te = ((Te.y - predict(m, Te, f["beta"], f["phi"])[0]) ** 2).sum()
        print(m, "train", round(f["sse"], 2), "held out", round(te, 2), "phi", round(f["phi"], 4), "its", f["its"], f"{time.time() - t0:.0f}s",
              "" if l is None else f"| fit_all.py: train {old[l]['sse_D_train']:.2f} held out {old[l]['sse_D_test']:.2f}")


if __name__ == "__main__":
    warnings.simplefilter("ignore")
    size = {"synthetic_cars": 0, "area_rugs": 1, "office_chairs": 2}
    reps = sorted(REPORTS, key=lambda d: size.get(d[0], 9))
    jobs = {"fit": (fit_task, [(d, m, p) for d in reps for m in MODELS[::-1] for p in ("train", None)]),
            "boot": (boot_task, [(d, m, c) for d in reps for m in ("l1", "tanh") for c in range(CHUNKS) if boots(d, m)]), "post": (post_task, reps)}
    if sys.argv[1] == "check":
        check()
    for what in [a for a in sys.argv[1:] if a in jobs]:
        fun, tasks = jobs[what]
        t0 = time.time()
        with Pool(int(os.environ.get("WORKERS", 18))) as p:
            for _ in p.imap_unordered(fun, tasks, chunksize=1):
                pass
        print(what, "done:", len(tasks), "tasks", f"{time.time() - t0:.0f}s", flush=True)
