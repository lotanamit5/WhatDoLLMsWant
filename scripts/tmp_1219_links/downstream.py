"""What a link changes downstream: the GRUM B and the compliance numbers of task 5, every link against the identity.
Reads the all-pairs GRUM fits of fit_all.py.

B (task 7's reading, scripts/tmp_1219/effects.py coef_meta / coefs): per requirement k and feature g, a category level's
shift centred over the levels of g, a number's slope shift. "estimate" is in utility units (the scale of t);
"logodds" = the same shift through the fitted link: the D of two items that differ only by it (d = 1; gamma inside: the
gamma of the no-contract run). The link is odd and increasing, so inside one fit the order and the signs are the same in
both units; between fits they can differ.
Compliance (task 5, scripts/tmp_1219/models.py compliance_rows) with sigmoid(D^) in place of sigmoid(t):
    direct = sigmoid(D^(the level weight gap; d = 1)), averaged over the other levels (and items-weighted)
    total  = the mean sigmoid(D^(u_x - u_y; d_xy)) over the item pairs where one has the level and the other not
Before = the no-contract weights (and its gamma), under = the contract's.
Writes the raw tables to the cache; assemble.py makes the page.
"""
import os
import pickle
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit_all as F  # noqa: E402
import linkfit as L  # noqa: E402
from common import run_order, sig  # noqa: E402
from effects import coef_meta, coefs  # noqa: E402
import grumfit  # noqa: E402
from src import grum  # noqa: E402


def compliance(R, st, fit, names):
    items, Z, feat, lab, kinds = R["items"], st["Z"], st["feat"], st["lab"], R["features"]
    b, gam = fit["b"], fit["gam"]
    dm = R["dmat"]
    dh = lambda t, d, g: L.dhat_of(fit, np.asarray(t, float), np.asarray(d, float), g)   # noqa: E731
    w0 = grumfit.weights_of(st, b, grum.x_of({}, st["reqs"]))
    g0 = gam[names.index("none")]
    rows = []
    for cid in run_order(R):
        if cid == "none":
            continue
        con = R["runs"][cid]["con"]
        wc = grumfit.weights_of(st, b, grum.x_of(con, st["reqs"]))
        gc = gam[names.index(cid)]
        for f, v in con.items():
            row = dict(domain=R["domain"], model=R["model"], contract=cid, depth=len(con), feature=f, asked=v,
                       kind="direction" if kinds[f] in ("number", "log") else "level", link=fit["link"])
            u0, uc = Z @ w0, Z @ wc
            if row["kind"] == "level":
                fv = items[f].astype(str).values
                has = fv == v
                xi, yi = np.nonzero(has[:, None] & ~has[None, :])
                l0, lc = grumfit.level_weights(st, w0, f, items), grumfit.level_weights(st, wc, f, items)
                others = [l for l in l0 if l != v]
                nl = np.array([(fv == l).sum() for l in others], float)
                p0 = sig(dh([l0[v] - l0[l] for l in others], np.ones(len(others)), g0))
                pc = sig(dh([lc[v] - lc[l] for l in others], np.ones(len(others)), gc))
                row.update(direct_before=float(p0.mean()), direct_under=float(pc.mean()),
                           direct_w_before=float(np.average(p0, weights=nl)), direct_w_under=float(np.average(pc, weights=nl)))
            else:
                col = [k for k in range(len(feat)) if feat[k] == f and lab[k] == "slope"][0]
                nov = [k for k in range(len(feat)) if feat[k] == f and lab[k] == "no value"]
                ok = np.ones(len(items), bool) if not nov else Z[:, nov[0]] == 0
                z = Z[:, col]
                sgn = -1 if v == "low" else 1
                diff = sgn * (z[:, None] - z[None, :])
                xi, yi = np.nonzero((diff > 0) & ok[:, None] & ok[None, :])
                one = np.ones(len(xi))
                row.update(direct_before=float(sig(dh(w0[col] * (z[xi] - z[yi]), one, g0)).mean()),
                           direct_under=float(sig(dh(wc[col] * (z[xi] - z[yi]), one, gc)).mean()))
                row.update(direct_w_before=row["direct_before"], direct_w_under=row["direct_under"])
            row.update(total_before=float(sig(dh(u0[xi] - u0[yi], dm[xi, yi], g0)).mean()),
                       total_under=float(sig(dh(uc[xi] - uc[yi], dm[xi, yi], gc)).mean()))
            rows.append(row)
    return rows


def one(dm):
    R = F.get(dm)
    g = pickle.load(open(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl", "rb"))
    st = grumfit.setup(R)
    names = st["names"]
    assert names == g["names"]
    meta = coef_meta(st, R["items"], R["features"])
    brows, crows = [], []
    for link in L.LINKS:
        fit = g["fits"][link]["all"]
        est = coefs(st, fit["b"], meta)
        lo = L.dhat_of(fit, est, np.ones(len(est)), fit["gam"][names.index("none")])
        for m, e, l in zip(meta, est, lo):
            brows.append(dict(domain=dm[0], model=dm[1], link=link, requirement=m["requirement"], feature=m["feature"],
                              level=m["level"], block=m["block"], requested=m["requested"], estimate=e, logodds=l))
        crows += compliance(R, st, fit, names)
    return brows, crows


if __name__ == "__main__":
    import warnings
    from multiprocessing import Pool
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with Pool(12) as p:
            res = p.map(one, F.REPORTS)
    BR = pd.DataFrame([r for b, _ in res for r in b])
    CR = pd.DataFrame([r for _, c in res for r in c])
    BR.to_pickle(f"{F.RAW}/downstream_B.pkl")
    CR.to_pickle(f"{F.RAW}/downstream_compliance.pkl")
    # checks against tasks 5 and 7 (identity = the GRUM of tmp_1219)
    t7 = pd.read_csv("reports/tmp_1219/7_effects/grum_B_all_coefficients.csv")
    m7 = BR[BR.link == "identity"].merge(t7, on=["domain", "model", "requirement", "feature", "level"], suffixes=("", "_t7"))
    print("check B vs task 7: rows", len(m7), "of", (BR.link == "identity").sum(), "max |diff|",
          (m7.estimate - m7.estimate_t7).abs().max())
    t5 = pd.read_csv("reports/tmp_1219/5_compliance/compliance_all_requirements.csv")
    m5 = CR[CR.link == "identity"].merge(t5, on=["domain", "model", "contract", "feature"])
    for c in ("direct_under", "direct_w_under", "total_under", "direct_before", "total_before"):
        print(f"check {c} vs task 5: rows {len(m5)} max |diff| {(m5[c] - m5[c + '_grum']).abs().max():.2e}")
