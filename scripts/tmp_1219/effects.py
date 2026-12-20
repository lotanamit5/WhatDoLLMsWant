"""Task 7 of 2026-12-19 (exploratory): effect sizes with confidence intervals, for gamma and for the GRUM B.

gamma of a run = the mean of S = (M_ab + M_ba) / 2 over its measured pairs (the OLS intercept on the rows).
    In probability: between two items of equal utility, option 1 is chosen sigmoid(gamma).
The GRUM (grumfit.py, the full form, all runs of one (domain, model), fitted on D). Its B, read per requirement k
("f=v") and per feature g, gauge-free:
    a category g: the shift of every level's weight under k, centred over the levels of g (0 = the mean level)
    a number g:   the shift of its slope (log-odds for one sd more), and of its "no value" weight
    diagonal = g is the feature k names (compliance); the requested level itself is marked. Off-diagonal = leakage.
    In probability: an otherwise equal item that gets the shift wins sigmoid(shift) instead of 50% (for a level:
    against an item with a level of mean weight; for a slope: against an item one sd lower).
95% intervals, B = 500, percentile:
    pairs      resample the item pairs (the union of the pairs of all the runs) with replacement; a pair keeps both
               its orders and all its templates (it enters through D and S), and its weight in every run that has it
    templates  T >= 2 only: resample the templates with replacement (the same draw in every run), D and S again
p (two-sided, pairs bootstrap) = 2 min(share of draws <= 0, share >= 0); 0 is shown as < 0.002.
Writes reports/tmp_1219/7_effects/.
"""
import os
import sys
import zlib
from multiprocessing import Pool

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import OUT, REPORTS, fig_style, load, md_table, run_order, sig  # noqa: E402
import grumfit  # noqa: E402

B, SEED = 500, 20261219
O = f"{OUT}/7_effects"


def coef_meta(st, items, kinds):
    """One row per reported coefficient: (requirement k, feature g, label, the columns it reads, how)."""
    rows = []
    for k, req in enumerate(st["reqs"]):
        f, v = req.split("=", 1)
        for g in kinds:
            cols = [c for c in range(st["q"]) if st["feat"][c] == g]
            if kinds[g] in ("number", "log"):
                for c in cols:
                    rows.append(dict(requirement=req, feature=g, level=st["lab"][c], block="diagonal" if g == f else "off-diagonal",
                                     requested=g == f and st["lab"][c] == "slope", k=k, cols=[c], how="raw"))
            else:
                levels = sorted(items[g].astype(str).unique())
                for li, l in enumerate(levels):
                    rows.append(dict(requirement=req, feature=g, level=l, block="diagonal" if g == f else "off-diagonal",
                                     requested=g == f and l == v, k=k, cols=cols, li=li, how="centred"))
    return rows


def coefs(st, beta, meta):
    q, K = st["q"], st["K"]
    Bm = beta[q:].reshape(K, q)
    out = np.empty(len(meta))
    for n, m in enumerate(meta):
        b = Bm[m["k"], m["cols"]]
        if m["how"] == "raw":
            out[n] = b[0]
        else:
            full = np.r_[0.0, b]                          # the dropped first level = 0
            out[n] = full[m["li"]] - full.mean()
    return out


def one_report(dm):
    R = load(*dm)
    rng = np.random.default_rng([SEED, zlib.crc32("/".join(dm).encode())])
    names = run_order(R)
    T = R["NT"]
    # ---------------------------------------------------------------- gamma per run
    gam = []
    st = grumfit.setup(R)
    keys = {c: r["i"] * R["NI"] + r["j"] for c, r in st["runs"].items()}
    union = np.unique(np.concatenate(list(keys.values())))
    pos = {c: np.searchsorted(union, k) for c, k in keys.items()}
    counts = rng.multinomial(len(union), np.full(len(union), 1 / len(union)), size=B)       # B x union
    tdraw = rng.integers(0, T, size=(B, T)) if T >= 2 else None
    for c in names:
        r = st["runs"][c]
        g = r["s"].mean()
        w = counts[:, pos[c]]
        gb = (w * r["s"]).sum(1) / w.sum(1)
        row = dict(domain=R["domain"], model=R["model"], contract=c, depth=R["runs"][c]["depth"], gamma=g,
                   p_slot1=sig(g), lo_pairs=np.quantile(gb, 0.025), hi_pairs=np.quantile(gb, 0.975),
                   p_value=min(1.0, 2 * min((gb <= 0).mean(), (gb >= 0).mean())))
        if T >= 2:
            Mt = R["runs"][c]["Mt"]
            St = (Mt[:, r["i"], r["j"]] + Mt[:, r["j"], r["i"]]) / 2              # templates x pairs
            gt = St[tdraw].mean(1).mean(1)
            row.update(lo_templates=np.quantile(gt, 0.025), hi_templates=np.quantile(gt, 0.975))
        gam.append(row)
    # ---------------------------------------------------------------- the GRUM B
    if len(names) < 2:
        return gam, []
    meta = coef_meta(st, R["items"], R["features"])
    cols = st["blocks"]["full"]
    G, h, yy = grumfit.normal(st)
    beta = grumfit.solve(G, h, yy, cols)[0]
    est = coefs(st, beta, meta)
    bp = np.empty((B, len(meta)))
    for b in range(B):
        w = {c: counts[b, pos[c]].astype(float) for c in st["runs"]}
        Gb, hb, yyb = grumfit.normal(st, w=w)
        bp[b] = coefs(st, grumfit.solve(Gb, hb, yyb, cols)[0], meta)
    bt = None
    if T >= 2:
        P, _ = grumfit.pinv_sym(G)
        bt = np.empty((B, len(meta)))
        for b in range(B):
            y = {}
            for c, r in st["runs"].items():
                Mt = R["runs"][c]["Mt"][tdraw[b]]
                y[c] = (Mt[:, r["i"], r["j"]] - Mt[:, r["j"], r["i"]]).mean(0) / 2
            _, hb, _ = grumfit.normal(st, y=y)
            bt[b] = coefs(st, P @ hb, meta)
    rows = []
    for n, m in enumerate(meta):
        row = dict(domain=R["domain"], model=R["model"], requirement=m["requirement"], feature=m["feature"],
                   level=m["level"], block=m["block"], requested=m["requested"], estimate=est[n],
                   p_win=sig(est[n]), lo_pairs=np.quantile(bp[:, n], 0.025), hi_pairs=np.quantile(bp[:, n], 0.975),
                   se_pairs=bp[:, n].std(), p_value=min(1.0, 2 * min((bp[:, n] <= 0).mean(), (bp[:, n] >= 0).mean())))
        if bt is not None:
            row.update(lo_templates=np.quantile(bt[:, n], 0.025), hi_templates=np.quantile(bt[:, n], 0.975),
                       se_templates=bt[:, n].std())
        rows.append(row)
    print(dm, "done", flush=True)
    return gam, rows


def ci(lo, hi, f="{:+.2f}"):
    return "" if pd.isna(lo) else f"[{f.format(lo)}, {f.format(hi)}]"


def pfmt(p):
    return "< 0.002" if p == 0 else f"{p:.3f}"


if __name__ == "__main__":
    os.makedirs(O, exist_ok=True)
    with Pool(min(len(REPORTS), 12)) as p:
        res = p.map(one_report, REPORTS)
    GAM = pd.DataFrame([r for g, _ in res for r in g])
    BC = pd.DataFrame([r for _, b in res for r in b])
    GAM.to_csv(f"{O}/gamma_all_runs.csv", index=False)
    BC.to_csv(f"{O}/grum_B_all_coefficients.csv", index=False)
    print("wrote", len(GAM), "gammas,", len(BC), "B coefficients")
