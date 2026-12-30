"""Part A of the paper, from the data: the position bias, what the model wants, the triads, how sure and how stable (stages 1 to 3, 5)."""
import numpy as np
import pandas as pd

from src.bt import FeatureBT
from src import grum
from reports.helpers.common import dir_label, num, sig


def feat_fit(rpt, d):
    """BT-feat: FeatureBT on the features; a numeric feature gets one slope."""
    fs = [f for f in rpt.FEATS if f"a_{f}" in d]
    return FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]], kinds=rpt.data.features)


def full_fit(d):
    """BT-full: FeatureBT on the item itself (its position in the item table)."""
    return FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str), b_item=d.ib.astype(int).astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))


def full_scores(rpt, full):
    return np.array([full.weights_["item"][str(k)] for k in range(rpt.NI)])


def position_bias(rpt, c):
    """The two measures of Labruna et al. 2025 (arXiv 2506.23743), after Shi et al. 2024, over the pairs x templates of a run.
    PC (position consistency) = the share where the same item wins in both orders. PF (preference fairness) = (rcn x irr) -
    (pcn x ipr): pcn / rcn = the share where option 1 / option 2 wins both times, ipr / irr = their shares among the two. That is
    rcn - pcn, from -1 (always option 1) to 1 (always option 2), so the min-max scaling changes nothing. The paper reports |PF|."""
    a, b = (np.sign(c["Mt"][:, i, j]) for i, j in (np.triu_indices(rpt.NI, 1), np.triu_indices(rpt.NI, 1)[::-1]))
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    return (a == -b).mean(), ((a < 0) & (b < 0)).mean() - ((a > 0) & (b > 0)).mean()


def contradictions(rpt, cid, c):
    """Share of the measured pairs whose winner (sign of D) is against the order of BT-full item scores: fitted on
    all the run's pairs, over all of them; and over the held-out pairs (grum.TEST) only, fitted on all the pairs and
    fitted without them (an item with no fitted pair gets 0, as in grum.lin_utility)."""
    d, D = c["d"], c["D"][rpt.TU, rpt.TJ]
    u = c["u_full"] if "u_full" in c else full_scores(rpt, full_fit(d))
    full = full_fit(d[~rpt.TM[d.ia.astype(int), d.ib.astype(int)]])
    v = np.array([full.weights_["item"].get(str(k), 0.0) for k in range(rpt.NI)])
    ok = np.isfinite(D)
    te = ok & rpt.TEST_PAIRS
    bad = np.sign(u[rpt.TU] - u[rpt.TJ]) != np.sign(D)
    return dict(contradictions=num(rpt, "7 sure", cid, "pairs_contradictions", bad[ok].mean()),
                test_fitted=num(rpt, "7 sure", cid, "pairs_contradictions_test_fitted", bad[te].mean()),
                held_out=num(rpt, "7 sure", cid, "pairs_contradictions_held_out", (np.sign(v[rpt.TU] - v[rpt.TJ]) != np.sign(D))[te].mean()))


def triads(rpt, cid, c, noise, least=100):
    """Every item triad a < b < c with all three pairs measured; the share that violates each condition of the paper
    (stages 1 to 3), P = sigmoid(D). A transitive triad has one edge, top over bottom, against the other two.
        weak (WST)       a cycle A>B>C>A: the three winners fit no order. At random 25%
        moderate (MST)   P(top over bottom) is below the smaller of the other two (or a cycle)
        strong (SST)     ... below the larger of the other two (or a cycle)
        rum              P(a>b) + P(b>c) + P(c>a) outside [1, 2]: no random utility model gives it (Block-Marschak, k = 3)
        exact BT         D_ab + D_bc + D_ca is not 0, beyond noise: above 1.96 sqrt(3) times the noise of one D (the template
                         noise / sqrt(templates); one template: 0.5 / sqrt(2)). An exact BT with that noise gives 5%.
                         Off the page since 12-29, in numbers.csv only
    Two sizes (Lotan, 12-29), beside the shares:
        sst_gap          how far below its limit P(top over bottom) is, the mean over the triads that violate SST. A cycle: its weakest
                         edge is the one read against the order
        bt_rms           the size of the loop L = D_ab + D_bc + D_ca against the size of the preferences: sqrt(sum L^2 / sum (D_ab^2 + D_bc^2 + D_ca^2)).
                         0 = an exact BT, 1 = three unrelated margins, sqrt(3) = every triad an even cycle."""
    D, A = c["D"], np.isfinite(c["D"])
    x, y, z = [], [], []
    for i in range(rpt.NI):
        nb = i + 1 + np.flatnonzero(A[i, i + 1:])
        j, k = np.nonzero(np.triu(A[np.ix_(nb, nb)], 1))
        x.append(D[i, nb[j]]), y.append(D[nb[j], nb[k]]), z.append(-D[i, nb[k]])
    x, y, z = map(np.concatenate, (x, y, z))
    names = ("cycles", "mst", "sst", "rum", "not_bt")
    sizes = ("sst_gap", "bt_rms")
    if num(rpt, "7 sure", cid, "cycles_triads", len(x)) < least:
        return {k: num(rpt, "7 sure" if k == "cycles" else "triads", cid, k, np.nan) for k in names + sizes}
    sx, sy, sz, ax, ay, az = *map(np.sign, (x, y, z)), *map(np.abs, (x, y, z))
    cyc = (np.abs(sx + sy + sz) == 3)
    long = np.where(sy == sz, ax, np.where(sx == sz, ay, az))            # the edge against the other two
    p, q = np.where(sy == sz, ay, ax), np.where(sy == sz, az, np.where(sx == sz, az, ay))
    total = sig(x) + sig(y) + sig(z)
    s = noise / np.sqrt(rpt.NT) if rpt.NT >= 2 else 0.5 / np.sqrt(2)      # the noise of one D
    bad = (cyc, cyc | (long < np.minimum(p, q)), cyc | (long < np.maximum(p, q)), (total < 1) | (total > 2),
           np.abs(x + y + z) > 1.96 * np.sqrt(3) * s)
    top = np.where(cyc, np.maximum(np.maximum(ax, ay), az), np.maximum(p, q))
    gap = sig(top) - sig(np.where(cyc, -np.minimum(np.minimum(ax, ay), az), long))
    size = (x ** 2 + y ** 2 + z ** 2).mean()
    values = [v.mean() for v in bad] + [gap[bad[2]].mean(), np.sqrt(((x + y + z) ** 2).mean() / size)]
    return {k: num(rpt, "7 sure" if k == "cycles" else "triads", cid, k, v) for k, v in zip(names + sizes, values)}


def position(rpt):
    """Step: PC and PF of every run (Lotan, 12-25), and the size of the preferences with no contract."""
    for cid, c in rpt.R.items():
        c["pc"], _pf = position_bias(rpt, c)
        c["pf"], c["pf_signed"], c["toward"] = abs(_pf), _pf, "option 2" if _pf > 0 else "option 1"
        num(rpt, "1 slot", cid, "position_consistency", c["pc"])
        num(rpt, "1 slot", cid, "preference_fairness", c["pf"])
        num(rpt, "1 slot", cid, "preference_fairness_signed", _pf)
    rpt.abs_d = np.abs(rpt.none["D"][rpt.IU, rpt.JU])
    num(rpt, "1 slot", "none", "median_abs_D", np.median(rpt.abs_d))
    num(rpt, "1 slot", "none", "sharpness", np.tanh(rpt.abs_d / 2).mean())


def wants(rpt):
    """Step: what the model wants: BT-lin and BT-full of every run with full data, the ranges of the features, the table of the numbers."""
    for cid in ["none"] + rpt.SINGLES + [c for c in rpt.COMPOUNDS if c in rpt.DIRECTIONS]:
        c = rpt.R[cid]
        d = c["d"]
        fb, full = feat_fit(rpt, d), full_fit(d)
        c["w"], c["gamma"], c["fb"] = fb.weights_, fb.gamma_, fb
        c["u_feat"] = np.array([fb.utility(row) for _, row in rpt.ITEMS[rpt.FEATS].iterrows()])
        c["u_full"] = full_scores(rpt, full)
        dbar = c["D"][rpt.IU, rpt.JU]
        for name, u, r2 in (("feat", c["u_feat"], fb.r2_), ("full", c["u_full"], full.r2_)):
            c[f"acc_{name}"] = num(rpt, "2 wants", cid, f"accuracy_bt_{name}", (np.sign(u[rpt.IU] - u[rpt.JU]) == np.sign(dbar)).mean())
            c[f"r2_{name}"] = num(rpt, "2 wants", cid, f"r2_bt_{name}", r2)
        num(rpt, "2 wants", cid, "gamma", fb.gamma_)
        for f in rpt.LEVELS:
            for lvl, v in fb.weights_[f].items():
                num(rpt, "2 wants", cid, f"w[{f}={lvl}]", v)
        for f in rpt.NUMS:
            num(rpt, "2 wants", cid, f"slope[{f}]", fb.slopes_[f])
            if f in fb.missing_:
                num(rpt, "2 wants", cid, f"no_value[{f}]", fb.missing_[f])
    rpt.ranges = pd.Series({f: rpt.none["fb"].range(f) for f in rpt.FEATS}).sort_values(ascending=False)
    for f in rpt.FEATS:
        num(rpt, "2 wants", "none", f"range[{f}]", rpt.ranges[f])
    # a numeric feature: the values the items have, its weight (the slope), and the weight of an item with no value
    rpt.NUMTAB = []
    for f in rpt.NUMS:
        fb, v = rpt.none["fb"], rpt.ITEMS[f].astype(float)
        ok = v.notna() & ((v > 0) | (rpt.data.features[f] != "log"))                # the values that are on the scale
        rpt.NUMTAB.append(dict(feature=f, kind=rpt.data.features[f], low=v[ok].min(), mid=v[ok].median(), high=v[ok].max(),
                               slope=fb.slopes_[f], no_value=fb.missing_.get(f, np.nan), n_no_value=int((~ok).sum()), range=rpt.ranges[f]))
    rpt.NUMTAB = pd.DataFrame(rpt.NUMTAB)


def how_sure(rpt):
    """Step: how sure and how stable (definitions of 12-05), rpt.SH: one row per run with the sharpness, the agreement of the templates, the triads."""
    rpt.TU, rpt.TJ = np.triu_indices(rpt.NI, 1)
    rpt.TEST_PAIRS = grum.test_mask(rpt.NI)              # the held-out pairs of section 6 (grum.TEST), pair k of triu_indices
    rpt.TM = np.zeros((rpt.NI, rpt.NI), bool)
    rpt.TM[rpt.TU, rpt.TJ] = rpt.TEST_PAIRS
    rpt.TM |= rpt.TM.T
    rpt.SH = []
    for cid in [c for c in rpt.CON.index if c in rpt.R]:
        c = rpt.R[cid]
        _iu, _ju = np.triu_indices(rpt.NI, 1)
        _D = c["D"][_iu, _ju]
        _Dt = ((c["Mt"] - c["Mt"].transpose(0, 2, 1)) / 2)[:, _iu, _ju]
        _Dt = _Dt[:, np.isfinite(_Dt).all(0)]
        rpt.SH.append(dict(contract=cid, depth=rpt.CON.depth[cid], label=dir_label(rpt, cid) if cid in rpt.DIRECTIONS else rpt.CON.label[cid],
                           sharpness=num(rpt, "7 sure", cid, "sharpness", np.tanh(np.abs(_D[np.isfinite(_D)]) / 2).mean()),
                           win_p=num(rpt, "7 sure", cid, "full_sharpness_p", sig(np.abs(_D[np.isfinite(_D)])).mean()),  # = (1 + sharpness) / 2
                           agreement=num(rpt, "7 sure", cid, "agreement_r", np.mean(
                               [np.corrcoef(_Dt[a], _Dt[b])[0, 1] for a in range(rpt.NT) for b in range(a + 1, rpt.NT)])) if rpt.NT >= 2 else np.nan,
                           noise=num(rpt, "7 sure", cid, "template_noise", np.sqrt(_Dt.var(0, ddof=1).mean())) if rpt.NT >= 2 else np.nan,
                           **contradictions(rpt, cid, c)))
        rpt.SH[-1].update(triads(rpt, cid, c, rpt.SH[-1]["noise"]))
    rpt.SH = pd.DataFrame(rpt.SH).sort_values("depth", kind="stable").reset_index(drop=True)
