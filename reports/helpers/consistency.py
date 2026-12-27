"""Section 8: does the contract change the order of the items. And the three numbers of the figures of sections 7 and 8."""
import numpy as np
import pandas as pd

from reports.helpers.common import meets, num, sig
from reports.helpers.models import learned


# ------------------------------------------------------------------ consistency (section 8; Lotan, 12-25)
# The items that meet the contract, in order with no contract and with it. An arrow of preferences that only gets shorter (less
# sure) keeps the order, so it is consistent; what counts is the pairs that swap:
#   distance   the Kendall tau distance: the share of the pairs whose winner changes. 0 = the same order, 50% = unrelated, 100% = reversed
#   weighted   the mean over the same pairs of |P with the contract - P without|, 0 for a pair that did not swap
# DATA = the pairs measured in both runs, by D. A learned model = every pair of items that meet the contract, by its utilities; the
# models are fitted on every measured pair (no refit on the pairs that both meet the contract: Lotan, 12-25). All the sources are on
# the same contracts, the ones with at least MIN_SWAP_PAIRS measured pairs. An exact tie did not swap.
# Internal = the pairs of items that both meet the contract; external (Lotan, 12-26) = the pairs of items that both do not, the same
# measures. Two items that do not meet it can still differ in a feature it names, so a part of the external swaps is the contract itself.
#   largest    the farthest that one pair moved, |P with the contract - P without|, among the pairs that swapped (Lotan, 12-27)
# On the page every one of them is turned around, 1 - it, so 1 = consistent and 0 = not, like the compliance (Lotan, 12-27): kept, kept_w,
# kept_low. numbers.csv keeps the three above per contract (kendall, kendall_weighted, largest_move), and has the turned ones for "all contracts".
# The figure (Lotan, 12-27) is these three numbers, all from ORDER_MODEL, the learned model closest to the data: kept and kept_w = the mean
# of the contracts, kept_low = the lowest of any pair under any contract. An unrelated order gives kept = 50%, a reversed one 0.
MIN_SWAP_PAIRS, DATA, ORDER_MODEL = 10, "data (D)", "BT-full"


def swaps(d0, d1):
    """For every pair: did it swap, and how far its P moved (0 if it did not swap)."""
    fl = np.sign(np.round(d0, 9)) * np.sign(np.round(d1, 9)) < 0
    return fl, np.abs(sig(d1) - sig(d0)) * fl


def consistency(rpt):
    """Step: rpt.KT = one row per contract, side (internal, external) and source (the data, a learned model)."""
    rpt.KT, rpt.TOO_FEW = [], {"internal": [], "external": []}
    if rpt.HAS_CON or rpt.HAS_DIR:
        _ua = learned(rpt, rpt.PAIRS)
        for side, sec in (("internal", "8 consistency"), ("external", "8 external consistency")):
            for cid in [c for c in rpt.SH.contract if rpt.CON.depth[c]]:
                ok, D0, D1 = meets(rpt, rpt.CON.con[cid]) == (side == "internal"), rpt.none["D"][rpt.TU, rpt.TJ], rpt.R[cid]["D"][rpt.TU, rpt.TJ]
                m = ok[rpt.TU] & ok[rpt.TJ]
                me = m & np.isfinite(D0) & np.isfinite(D1)
                if me.sum() < MIN_SWAP_PAIRS:
                    rpt.TOO_FEW[side].append(cid)
                    continue
                for line, (use, d0, d1) in {DATA: (me, D0[me], D1[me]),
                                            **{l: (m, (u["none"][rpt.TU] - u["none"][rpt.TJ])[m], (u[cid][rpt.TU] - u[cid][rpt.TJ])[m]) for l, u in _ua.items()}}.items():
                    fl, move = swaps(d0, d1)
                    k = move.argmax()
                    i, j, a, b = rpt.TU[use][k], rpt.TJ[use][k], sig(d0[k]), sig(d1[k])          # the pair that moved the farthest; i = the one preferred with no contract
                    i, j, a, b = (i, j, a, b) if a >= 0.5 else (j, i, 1 - a, 1 - b)
                    rpt.KT.append(dict(side=side, contract=cid, depth=rpt.CON.depth[cid], label=rpt.SH.set_index("contract").label[cid], line=line, pairs=len(d0),
                                       kept=1 - num(rpt, sec, cid, f"kendall[{line}]", fl.mean()), kept_w=1 - num(rpt, sec, cid, f"kendall_weighted[{line}]", move.mean()),
                                       kept_low=1 - num(rpt, sec, cid, f"largest_move[{line}]", move.max()), i=i, j=j, before=a, after=b))
                num(rpt, sec, cid, "measured_pairs", me.sum())
    rpt.KT = pd.DataFrame(rpt.KT, columns=["side", "contract", "depth", "label", "line", "pairs", "kept", "kept_w", "kept_low", "i", "j", "before", "after"])
    rpt.SIDES = {k: g for k, g in rpt.KT.groupby("side", sort=False)}          # internal, external: the ones with a contract to show


def three_numbers(rpt):
    """Step: compliance and consistency as three single numbers each (Lotan, 12-27), what the bars of their figures show.
    rpt.THREE = {figure: (two measures of every contract, the one extreme value, its name)}."""
    rpt.THREE = {}
    if len(rpt.COMP):
        # the hardest rival of all comes from the data, over the rivals that have measured identical pairs (Lotan, 12-27: BT-lin misses real
        # losses); a domain with no identical pairs at all (real laptops, stocks) keeps the one of the learned model
        rpt.LOW_DATA = rpt.COMP.measured_rivals.sum() > 0
        _r = rpt.COMP.loc[rpt.COMP.measured_lowest.idxmin() if rpt.LOW_DATA else rpt.COMP.lowest_after.idxmin()]
        rpt.LOW, rpt.LOW_WHO = (_r.measured_lowest, f"{_r.label}\nagainst {_r.rival_measured}") if rpt.LOW_DATA else (_r.lowest_after, f"{_r.label}\nagainst {_r.rival_after}")
        rpt.LOW_FROM = f"{rpt.COMP.measured_rivals.sum()} of {rpt.COMP.rivals.sum()} rivals have such pairs" if rpt.LOW_DATA else "no identical pairs in the data"
        rpt.THREE["7_compliance"] = (rpt.COMP.strong_after.dropna(), rpt.COMP.weak_after.dropna(), rpt.LOW, f"{rpt.LOW_WHO}\n({rpt.LOW_FROM})")
        num(rpt, "7 compliance", "all contracts", "lowest[BT-lin]", rpt.COMP.lowest_after.min())
    for _s, _t in rpt.SIDES.items():
        _t = _t[_t.line == ORDER_MODEL]
        _r = _t.loc[_t.kept_low.idxmin()]
        rpt.THREE["8_consistency" if _s == "internal" else "8_external"] = (_t.kept, _t.kept_w, _r.kept_low, f"{_r.label}\n{_r.before:.0%} → {_r.after:.0%}")
    for _n, _sec, _ks in (("7_compliance", "7 compliance", ("full", "direct", "lowest")), ("8_consistency", "8 consistency", ("consistency", "consistency_weighted", "consistency_lowest")),
                          ("8_external", "8 external consistency", ("consistency", "consistency_weighted", "consistency_lowest"))):
        if _n in rpt.THREE:
            for _k, _v in zip(_ks, (rpt.THREE[_n][0].mean(), rpt.THREE[_n][1].mean(), rpt.THREE[_n][2])):
                num(rpt, _sec, "all contracts", _k, _v)
