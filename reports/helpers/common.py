"""The small functions that every part of the report uses. rpt = the report: one plain namespace with all that is known about one
(domain, model); load.load_report makes it, every step adds to it. The names it holds:
    data, ITEMS, NI, FEATS      the domain (ItemsData), its item table, the number of items, the features (NUMS = numbers, LEVELS = the others)
    R, none, CON                the runs {contract: run}, the run with no contract, the table of the contracts; run['D'][i, j] = the preference for i over j
    TU, TJ, TEST_PAIRS          every pair of items, and which of them are held out
    SH                          one row per run: sharpness, templates, triads (preferences.how_sure)
    Z, REQS, PAIRS, FIT, GP     the learned models: the coding of the items, the requirements, the measured pairs, the fit, the GRUM's parameters
    COMP, KT, SIDES, THREE      compliance, consistency, and the three numbers of their figures
    NUM, FIGS, OUT              the rows of numbers.csv, the figures made so far, the folder of the report"""
import numpy as np
import pandas as pd


MIN_LEVEL_ITEMS = 3


def meets(rpt, con):
    return rpt.data.meets(con)


def sig(x):
    return 1 / (1 + np.exp(-x))


def num(rpt, section, contract, metric, value):
    rpt.NUM.append(dict(domain=rpt.DOMAIN, model=rpt.MODEL, section=section, contract=contract, metric=metric, value=value))
    return value


def dir_label(rpt, cid):
    return " + ".join(f"{f}={v}" for f, v in rpt.CON.con[cid].items())


def short(v):
    """A value of an item, short enough for a label."""
    v = float(v)
    for big, unit in ((1e12, "T"), (1e9, "B"), (1e6, "M")):
        if abs(v) >= big:
            return f"{v / big:.3g}{unit}"
    return f"{v:.3g}"


def save_numbers(rpt):
    pd.DataFrame(rpt.NUM).to_csv(f"{rpt.OUT}/numbers.csv", index=False)
