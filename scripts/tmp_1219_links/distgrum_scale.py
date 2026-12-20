"""Are the reversed leakage coefficients reversed preferences, or one common factor? 2026-12-20, exploratory.

Under a distance only the ratio t / d matters when kappa d is large, so a request can multiply ALL the utilities by one number at almost no
cost in fit. That number then enters every coefficient of B. Here, per request k, over the features that nobody asked about (off):
    B_k,off = m_k a_off + C_k,    m_k = least squares over the items;   C_k = the leakage beyond a common factor
in every model and in every draw of the pair bootstrap (the same draws for all). Then the count of section 3 again, for B and for C.

    distgrum_scale.py boot     200 draws of plain GRUM (distgrum.py has only those of the cap and l1)
    distgrum_scale.py          the tables and scale_free.csv
"""
import os
import pickle
import sys
import time
import warnings
import zlib
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import distgrum as G  # noqa: E402  (sets the threads before numpy)
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import fit_all as F  # noqa: E402
from common import REPORTS, ROOT, md_table  # noqa: E402
from effects import coef_meta, coefs  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links", "distance")
REPS = [d for d in REPORTS if G.boots(d, "l1")]
rd = lambda *x: pickle.load(open(G.name(*x), "rb"))                                            # noqa: E731


def boot_plain(tk):
    dm, ch = tk
    fn = G.name("boot", dm, "identity", ch)
    if os.path.isfile(fn):
        return fn
    R = F.get(dm)
    S = G.Data(R)
    union, pos = np.unique(S.i * R["NI"] + S.j, return_inverse=True)
    rng = np.random.default_rng([G.SEED, zlib.crc32("/".join(dm).encode())])                   # the draws of distgrum.boot_task
    counts = rng.multinomial(len(union), np.full(len(union), 1 / len(union)), size=G.B)[ch::G.CHUNKS]
    b0, B = rd("fit", dm, "identity", "all")["full"]["beta"], []
    for cn in counts:
        B.append(G.min_norm(S, G.lm("identity", S, b0, 0.0, S.st["blocks"]["full"], w=cn[pos].astype(float), maxit=6)[0]))
    meta = coef_meta(S.st, R["items"], R["features"])
    G.save(fn, dict(est=np.array([coefs(S.st, b.ravel(), meta) for b in B]), phi=np.zeros(len(B)), a=np.array([b[0] for b in B])))
    return fn


def one(dm):
    R = F.get(dm)
    S = G.Data(R)
    meta = coef_meta(S.st, R["items"], R["features"])
    off = np.array([m["block"] == "off-diagonal" for m in meta])
    k = np.array([m["k"] for m in meta])
    M = pd.DataFrame(meta)[["requirement", "feature", "level", "block"]].assign(domain=dm[0], model=dm[1])
    ms = []
    for mod in ("identity", "tanh", "l1"):
        chunks = [rd("boot", dm, mod, c) for c in range(G.CHUNKS)]
        e, a = np.concatenate([c["est"] for c in chunks]), np.concatenate([c["a"] for c in chunks])
        full = rd("fit", dm, mod, "all")["full"]["beta"]
        e, a = np.vstack([coefs(S.st, full.ravel(), meta)[None], e]), np.vstack([full[:1], a])               # row 0 = the estimate
        w0 = np.array([coefs(S.st, np.tile(x, S.K + 1), meta) for x in a])                     # a, in the coordinates of the coefficients
        C, mk = e.copy(), np.zeros((len(a), S.K))
        for kk in range(S.K):
            sel = np.flatnonzero(off & (k == kk))
            D = np.zeros((len(S.Z), len(sel)))                                                 # items x coefficients of request kk
            for n, s in enumerate(sel):
                m = meta[s]
                D[:, n] = S.Z[:, np.atleast_1d(m["cols"])[0]] if m["how"] == "raw" else (R["items"][m["feature"]].astype(str) == str(m["level"])).values
            D = D - D.mean(0)
            ub, ua = e[:, sel] @ D.T, w0[:, sel] @ D.T
            mk[:, kk] = (ub * ua).sum(1) / (ua ** 2).sum(1)
            C[:, sel] = e[:, sel] - mk[:, [kk]] * w0[:, sel]
        for nm, v in (("B", e), ("C", C)):
            lo, hi = np.quantile(v[1:], [0.025, 0.975], axis=0)
            M[f"{mod}_{nm}"], M[f"{mod}_{nm}_lo"], M[f"{mod}_{nm}_hi"] = v[0], lo, hi
        ms += [dict(domain=dm[0], model=dm[1], dist=mod, requirement=next(m["requirement"] for m in meta if m["k"] == kk), m=mk[0, kk],
                    lo=np.quantile(mk[1:, kk], 0.025), hi=np.quantile(mk[1:, kk], 0.975)) for kk in range(S.K)]
    return M[off], ms


def count(M, nm, by=None):
    sg = {m: np.where(M[f"{m}_{nm}_lo"] > 0, 1, np.where(M[f"{m}_{nm}_hi"] < 0, -1, 0)) for m in ("identity", "tanh", "l1")}
    rows = []
    for m in ("tanh", "l1"):
        for g, ix in ([("all", np.arange(len(M)))] if by is None else M.reset_index(drop=True).groupby(by).indices.items()):
            a, b = sg["identity"][ix], sg[m][ix]
            rows.append(dict(what=nm, dist=m, group=g, coefs=len(ix), clear_plain=(a != 0).sum(), clear_new=(b != 0).sum(), kept=((a != 0) & (a == b)).sum(),
                             gone=((a != 0) & (b == 0)).sum(), reversed=(a * b < 0).sum()))
    d = pd.DataFrame(rows)
    return d.assign(**{f"{x}_pct": 100 * d[x] / d.clear_plain for x in ("kept", "gone", "reversed")})


if __name__ == "__main__":
    warnings.simplefilter("ignore")                       # lm warns about the column of phi, which is 0 in plain GRUM
    W = int(os.environ.get("WORKERS", 10))
    if "boot" in sys.argv:
        t0, size = time.time(), {"synthetic_cars": 0, "area_rugs": 1, "office_chairs": 2}
        with Pool(W) as p:
            n = sum(1 for _ in p.imap_unordered(boot_plain, [(d, c) for d in sorted(REPS, key=lambda d: size.get(d[0], 9)) for c in range(G.CHUNKS)], chunksize=1))
        print("boot done:", n, f"{time.time() - t0:.0f}s", flush=True)
    with Pool(W) as p:
        out = p.map(one, REPS, chunksize=1)
    M, ms = pd.concat([o[0] for o in out], ignore_index=True), pd.DataFrame([r for o in out for r in o[1]])
    M.to_csv(f"{OUT}/scale_free.csv", index=False, float_format="%.5g")
    ms.to_csv(f"{OUT}/common_factor.csv", index=False, float_format="%.5g")
    T1 = pd.concat([count(M, "B"), count(M, "C")])
    T2 = count(M, "C", "domain").query("dist == 'l1'")
    T3 = ms.assign(grows=ms.lo > 0, shrinks=ms.hi < 0).groupby("dist").agg(requests=("m", "size"), median=("m", "median"), q10=("m", lambda x: x.quantile(.1)),
                                                                          q90=("m", lambda x: x.quantile(.9)), grows=("grows", "sum"), shrinks=("shrinks", "sum")).reset_index()
    rev = (np.sign(M.identity_B) != np.sign(M.l1_B)) & (M.identity_B_lo * M.identity_B_hi > 0) & (M.l1_B_lo * M.l1_B_hi > 0)
    still = rev & (np.sign(M.identity_C) != np.sign(M.l1_C)) & (M.identity_C_lo * M.identity_C_hi > 0) & (M.l1_C_lo * M.l1_C_hi > 0)
    md = ["# Leakage beyond a common factor per request (written by scripts/tmp_1219_links/distgrum_scale.py)\n"]
    for t, d in (("Clear leakage coefficients of plain GRUM in the new model: B, and C = B without the common factor", T1), ("C by domain, Shubatt & Yang", T2),
                 ("The common factor m of the features nobody asked about (-0.3 = they count 30% less); grows / shrinks = 95% interval off 0", T3)):
        md.append(f"## {t}\n\n{md_table(d, '{:.2f}')}\n")
        print(f"\n## {t}\n{d.round(2).to_string()}")
    s = f"Of the {rev.sum()} coefficients reversed in B, {still.sum()} are still reversed in C."
    print("\n" + s)
    open(f"{OUT}/numbers_scale.md", "w").write("\n".join(md + [s, ""]))
