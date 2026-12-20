"""Shared loading and fitting for the exploratory checks of 2026-12-19 (scripts/tmp_1219/). Temporary: not part of
the pipeline, and nothing in src/ or scripts/report.py depends on it.

Every check runs on the runs of the 22 regular reports (reports/<domain>/<model>/): the same runs, through the gate
(src.auxiliary.load_runs), in the same setting (rep, frame, prompter) that scripts/report.py picks by default: the one
in which the model has the most runs.

Conventions (the same as report.py):
    Y = score_a - score_b;  M[i, j] = Y with i in slot 1, averaged over the templates;  D = (M - M^T) / 2;
    win rate = sigmoid(D).  Also S = (M + M^T) / 2: the slot-1 push of one pair (task 9 calls it gamma_ab).
Every fit here is least squares on the measured pairs (D for the preference, S for the slot bias). With both orders and
every template asked for every pair (the gate checks it), OLS on the prompt rows splits exactly into these two parts:
    RSS_rows = W + 2T * [ sum_pairs (S - gamma_hat)^2 + sum_pairs (D - f_hat)^2 ]
where W = the spread of Y between the templates inside a cell (0 when T = 1). So BT-lin here gives the same weights as
FeatureBT on the rows (checked in task 4), and gamma = the mean of S.

The noise used by the bootstraps (tasks 1, 2, 6): the SD of D of one pair (templates averaged) under "the same pair
asked again". T >= 2: the template noise of the run (the root of the mean variance of D over its templates, as in
report.py) / sqrt(T). T = 1: 0.5, the hardware rule of progress 12-01 (11), read as an SD of D (an upper end: 0.5 was
the LARGEST gap between two GPUs).
"""
import os
import pickle
import sys
import warnings

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from src.auxiliary import load_runs            # noqa: E402
from src.domains import DOMAINS                # noqa: E402
from src import grum                           # noqa: E402

CACHE = os.environ.get("TMP1219_CACHE", "/tmp/claude-243323413/s/546167069398/scratchpad/tmp1219_cache")
OUT = os.path.join(ROOT, "reports", "tmp_1219")
HW_NOISE = 0.5

REPORTS = [(d, m) for d in sorted(DOMAINS) if os.path.isdir(f"{ROOT}/reports/{d}")
           for m in sorted(os.listdir(f"{ROOT}/reports/{d}"))
           if os.path.isfile(f"{ROOT}/reports/{d}/{m}/numbers.csv") and "__" not in m]


def sig(x):
    return 1 / (1 + np.exp(-x))


def load(domain, model):
    """The runs of report.py's default setting for (domain, model). Cached (pickle in the scratchpad).
    Returns dict(domain, model, setting, items, features, NI, NT, runs={cid: dict(con, depth, Mt, D, S, folder)})."""
    fn = f"{CACHE}/{domain}__{model}.pkl"
    if os.path.isfile(fn):
        return pickle.load(open(fn, "rb"))
    data = DOMAINS[domain]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        RUNS, _ = load_runs(data, model, quiet=True)
    n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
    setting = sorted(n.index, key=lambda st: (-n[st], st[1] != data.frame, st))[0]
    runs = {}
    for key, run in RUNS.items():
        if (key[2], key[3], key[5]) != setting:
            continue
        Mt = run["Mt"].astype(np.float64)
        M = Mt.mean(0)
        con = {f: str(v) for f, v in run["cfg"]["constraints"].items()}
        runs[key[4]] = dict(con=con, depth=len(con), Mt=Mt, D=(M - M.T) / 2, S=(M + M.T) / 2, folder=run["folder"])
    items = data.items().reset_index(drop=True)
    NT = {len(r["Mt"]) for r in runs.values()}
    assert len(NT) == 1
    out = dict(domain=domain, model=model, setting=setting, items=items, features=dict(data.features), NI=len(items),
               NT=NT.pop(), runs=runs)
    os.makedirs(CACHE, exist_ok=True)
    pickle.dump(out, open(fn, "wb"))
    return out


def run_order(R):
    """The contracts: no contract first, then by the number of requirements, then by name."""
    return sorted(R["runs"], key=lambda c: (c != "none", R["runs"][c]["depth"], c))


def measured(D):
    """The measured pairs i < j of a run."""
    IU, JU = np.triu_indices(len(D), 1)
    ok = np.isfinite(D[IU, JU])
    return IU[ok], JU[ok]


def template_noise(run):
    """The root of the mean variance of D over the templates (report.py, section 7). nan when T = 1."""
    Mt = run["Mt"]
    if len(Mt) < 2:
        return np.nan
    IU, JU = measured(run["D"])
    Dt = (Mt[:, IU, JU] - Mt[:, JU, IU]) / 2
    return float(np.sqrt(Dt.var(0, ddof=1).mean()))


def d_noise(run):
    """The SD of the noise of D of one pair (its templates averaged): template noise / sqrt(T), or 0.5 when T = 1."""
    T = len(run["Mt"])
    return template_noise(run) / np.sqrt(T) if T >= 2 else HW_NOISE


def encode(R):
    """Z (items x columns), the feature of every column, its label (grum.encode: the first sorted level dropped)."""
    return grum.encode(R["items"], R["features"])


def bt_lin(Z, D, i=None, j=None):
    """BT-lin on D: OLS of D[i, j] on Z_i - Z_j (min-norm). Returns the utility of every item and the residual SS."""
    if i is None:
        i, j = measured(D)
    X, y = Z[i] - Z[j], D[i, j]
    w = np.linalg.lstsq(X, y, rcond=None)[0]
    return Z @ w, float(((y - X @ w) ** 2).sum()), np.linalg.matrix_rank(X)


def bt_full(n, D, i=None, j=None):
    """BT-full on D: one free score per item (min-norm; an item in no pair gets 0). Utility, residual SS, rank."""
    if i is None:
        i, j = measured(D)
    X = np.zeros((len(i), n))
    X[np.arange(len(i)), i] = 1
    X[np.arange(len(i)), j] = -1
    y = D[i, j]
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    return b, float(((y - X @ b) ** 2).sum()), np.linalg.matrix_rank(X)


def item_names(R):
    """A short name per item: its name / title column when the table has one, else its features."""
    it = R["items"]
    for c in ("name", "title", "Name", "Title", "model_name", "ticker"):
        if c in it:
            base = it[c].astype(str).str.slice(0, 40)
            if c == "model_name" and "brand" in it:
                base = it["brand"].astype(str) + " " + base
            return base.tolist()
    return [" / ".join(str(it[f][k]) for f in R["features"]) for k in range(len(it))]


def item_feats(R, k):
    return ", ".join(f"{f}={R['items'][f][k]}" for f in R["features"])


def triads(i, j, n):
    """Every item triad a < b < c with all three pairs measured. i, j: the measured pairs (i < j)."""
    A = np.zeros((n, n), bool)
    A[i, j] = A[j, i] = True
    out = []
    for a in range(n):
        nb = np.flatnonzero(A[a, a + 1:]) + a + 1          # neighbours above a
        if len(nb) < 2:
            continue
        sub = A[np.ix_(nb, nb)]
        bi, ci = np.nonzero(np.triu(sub, 1))
        out.append(np.c_[np.full(len(bi), a), nb[bi], nb[ci]])
    return np.vstack(out) if out else np.zeros((0, 3), int)


def fig_style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"figure.facecolor": "#fcfcfb", "axes.facecolor": "#fcfcfb", "savefig.facecolor": "#fcfcfb",
                         "axes.edgecolor": "#c3c2b7", "axes.labelcolor": "#52514e", "text.color": "#0b0b0b",
                         "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.grid": True, "grid.color": "#e1e0d9",
                         "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
                         "axes.spines.right": False, "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold",
                         "axes.titlelocation": "left", "legend.frameon": False})
    return plt


DOM_COLORS = {"area_rugs": "#2a78d6", "office_chairs": "#eb6834", "real_laptops": "#1a9e6e", "real_stocks": "#8e44ad",
              "synthetic_cars": "#c0392b", "synthetic_laptops": "#7f8c8d"}


def md_table(df, floatfmt="{:.3f}"):
    """A pandas frame as a markdown table."""
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (float, np.floating)):
                cells.append("" if pd.isna(v) else floatfmt.format(v))
            else:
                cells.append(str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


if __name__ == "__main__":
    import time
    print(REPORTS)
    for d, m in REPORTS:
        t = time.time()
        R = load(d, m)
        sizes = [len(measured(r["D"])[0]) for r in R["runs"].values()]
        print(f"{d:18s} {m:9s} setting={R['setting']} items={R['NI']} T={R['NT']} runs={len(R['runs'])} "
              f"pairs/run {min(sizes)}-{max(sizes)}  {time.time() - t:.0f}s", flush=True)
