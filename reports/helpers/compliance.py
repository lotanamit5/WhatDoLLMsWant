"""Section 7: does the model choose the item that meets the contract."""
import numpy as np
import pandas as pd

from src import grum
from reports.helpers.common import MIN_LEVEL_ITEMS, meets, num, sig


# ------------------------------------------------------------------ compliance, from the learned model (section 7; Lotan, 12-24)
# The model: BT-lin, one weight per level (a slope per number), one fit per contract on all its pairs. P = sigmoid(u - u').
#   strong    the mean P over every pair of the item table where one item meets the contract and the other does not
#   weak      ceteris paribus (CP) pairs: the two items differ in one required feature only. In BT-lin all the CP pairs of one rival
#             level have one P, sigmoid(w[asked] - w[rival]); the mean over the rivals (a rival = a requirement x another level
#             of its feature that at least MIN_LEVEL_ITEMS items have: the weight of a level that one item has is the taste for
#             that item). A number has one rival, its other side: the values in the asked third of the items against those in
#             the other third (Lotan, 12-06; the middle third is not used), the mean. "Meets", in strong, is by the median
#   lowest    the hardest rival: the lowest of these P
# before = the same three with the weights of the no-contract run. measured_* = the check against the data: the same on the
# measured pairs of the run; the CP ones only where the run has identical items but for one required feature.


def rival_levels(rpt, f, v):
    n = rpt.ITEMS[f].value_counts()
    return sorted(l for l in n.index if l != v and n[l] >= MIN_LEVEL_ITEMS)


def cp_rivals(rpt, con, w):
    """{(feature, rival): P} of a contract under the weights w (one per column of Z)."""
    out = {}
    for f, v in con.items():
        u = rpt.Z[:, rpt.ZF == f] @ w[rpt.ZF == f]                                     # the part of f in the utility of every item
        if rpt.data.features[f] in ("number", "log"):
            x = rpt.ITEMS[f].astype(float)
            low, high = (x <= x.quantile(1 / 3)).values, (x >= x.quantile(2 / 3)).values
            asked, other = (low, high) if v == "low" else (high, low)
            out[f, "the other third"] = sig(u[asked][:, None] - u[other][None, :]).mean()
        else:
            for l in rival_levels(rpt, f, v):
                out[f, l] = sig(u[meets(rpt, {f: v})][0] - u[(rpt.ITEMS[f] == l).values][0])
    return out


def measured_cp(rpt, D, con):
    """The same from the data: the mean P of the measured identical pairs of every rival."""
    ok, out = meets(rpt, con), {}
    for f in [f for f in con if rpt.data.features[f] not in ("number", "log")]:
        for l in rival_levels(rpt, f, con[f]):
            use = ok[:, None] & (rpt.ITEM_STR[f] == l)[None, :] & (rpt.DIFFER == 1) & np.isfinite(D)
            if use.any():
                out[f, l] = sig(D[use]).mean()
    return out


def compliance(rpt):
    """Step: rpt.COMP = one row per contract."""
    rpt.ITEM_STR = {f: np.array([str(v) for v in rpt.ITEMS[f]], dtype=object) for f in rpt.data.features}
    rpt.DIFFER = sum((a[:, None] != a[None, :]).astype(int) for a in rpt.ITEM_STR.values())      # item x item: in how many features they differ
    rpt.COMP = []
    if rpt.HAS_CON or rpt.HAS_DIR:
        rpt.ZF = np.array(grum.encode(rpt.ITEMS, rpt.data.features)[1])
        _w = {cid: grum.fit(rpt.Z, [(np.zeros(1), *grum.pairs(c["D"], rpt.TEST_PAIRS, c["W"])[:3])])[0] for cid, c in rpt.R.items()}
        for cid in [c for c in rpt.SH.contract if rpt.CON.depth[c]]:
            con, ok = rpt.CON.con[cid], meets(rpt, rpt.CON.con[cid])
            row = dict(contract=cid, depth=rpt.CON.depth[cid], label=rpt.SH.set_index("contract").label[cid])
            for part, w in (("before", _w["none"]), ("after", _w[cid])):
                u, riv = rpt.Z @ w, pd.Series(cp_rivals(rpt, con, w))
                low = riv.idxmin()
                row.update({f"strong_{part}": sig(u[ok][:, None] - u[~ok][None, :]).mean() if ok.any() else np.nan, f"weak_{part}": riv.mean(),
                            f"lowest_{part}": riv.min(), f"rival_{part}": low[1] if len(con) == 1 or low[1] != "the other third" else low[0]})
            D = rpt.R[cid]["D"]
            m = pd.Series(measured_cp(rpt, np.where(np.isfinite(D), D, rpt.IDENTICAL[cid]) if cid in rpt.IDENTICAL else D, con), dtype=float)
            use = ok[:, None] & ~ok[None, :] & np.isfinite(D)
            row.update(measured_strong=sig(D[use]).mean() if use.any() else np.nan, measured_weak=m.mean(), measured_lowest=m.min(), measured_rivals=len(m), rivals=len(riv),
                       rival_measured=m.idxmin()[1] if len(m) else None)
            for k, v in row.items():
                if k not in ("contract", "depth", "label") and not k.startswith("rival_"):
                    num(rpt, "7 compliance", cid, k, v)
            rpt.COMP.append(row)
    rpt.COMP = pd.DataFrame(rpt.COMP)
