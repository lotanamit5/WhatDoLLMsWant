"""Pair bootstrap of the link parameters (alpha, c, kappa) of the GRUM fit of every (domain, model), B = 200.

A draw resamples the item pairs (the union of the pairs of all the runs) with replacement, as task 7 did
(scripts/tmp_1219/effects.py): a pair keeps both its orders and all its templates (it enters through D and S), and gets
its count as a weight in every run that has it. Each draw is fitted from the all-pairs fit (beta, gamma, phi) by the joint
Levenberg-Marquardt of linkfit.py (stopped at a relative change of 1e-8, at most 200 steps); 95% interval = the 2.5 and 97.5 percentiles. Reads the GRUM fits of fit_all.py.
"""
import os
import pickle
import sys
import time
import warnings
import zlib
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit_all as F  # noqa: E402
import linkfit as L  # noqa: E402

B, SEED = 200, 20261219
TOL = 1e-8          # relative; a power fit crawls to the 1e-11 of the main fits, and log(alpha) moves by < 0.001 between


def boot_task(tk):
    dm, link = tk
    fn = f"{F.RAW}/boot__{dm[0]}__{dm[1]}__{link}.pkl"
    if os.path.isfile(fn):
        return fn
    t0 = time.time()
    R = F.get(dm)
    g = pickle.load(open(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl", "rb"))
    fit = g["fits"][link]["all"]
    _, des, dat = F.grum_parts(R)
    des, dat = des["all"], dat["all"]
    keys = np.concatenate([r["i"] * R["NI"] + r["j"] for r in des.runs])
    union, pos = np.unique(keys, return_inverse=True)
    rng = np.random.default_rng([SEED, zlib.crc32("/".join(dm).encode())])
    counts = rng.multinomial(len(union), np.full(len(union), 1 / len(union)), size=B)
    fam, inside = fit["fam"], fit["inside"]
    out = np.empty(B)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for b in range(B):
            w = counts[b, pos].astype(float)
            db = L.Data(dat.D, dat.S, dat.d, dat.run, w)
            out[b] = L.lm(des, fam, inside, db, fit["b"], fit["gam"], fit["phi"], True, maxit=200, tol=TOL)[2]
    res = dict(domain=dm[0], model=dm[1], link=link, phi=out, value=np.array([L.param_of(fam, v) for v in out]))
    pickle.dump(res, open(fn, "wb"))
    print(f"{dm} {link}: {time.time() - t0:.0f}s", flush=True)
    return fn


if __name__ == "__main__":
    tasks = [(dm, link) for dm in F.REPORTS for link in L.LINKS if link != "identity"
             and os.path.isfile(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl")]      # a rerun picks up the rest
    if sys.argv[1:]:                                                              # only: <domain> <model>
        tasks = [t for t in tasks if t[0] == tuple(sys.argv[1:3])]
    print(len(tasks), "tasks", flush=True)
    big = {"area_rugs": 0, "synthetic_cars": 1, "office_chairs": 2}
    tasks.sort(key=lambda t: big.get(t[0][0], 9))
    with Pool(int(os.environ.get("WORKERS", 19))) as p:
        for _ in p.imap_unordered(boot_task, tasks, chunksize=1):
            pass
    print("done")
