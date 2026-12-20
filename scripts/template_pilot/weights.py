"""What the wording does to the learned model (section 8 of the README). BT-lin (FeatureBT on the features) is fitted once
per wording, and the SD of every weight over the wordings is its "move".
- weights.csv: every weight of every pilot run, and its move;
- weights_summary.csv: per run, with the regular one-wording run (options_1) on the same 200 pairs against the 25 wordings;
- contract_shifts.csv: the change of the weights under a contract, from the ORIGINAL templates (three_questions, options_5)
  of four other domains - the pilot has no contract run."""
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
from src.bt import FeatureBT  # noqa: E402

warnings.filterwarnings("ignore")
OTHER = ["area_rugs", "office_chairs", "real_stocks", "synthetic_laptops"]


def coefs(data, x):
    fs = list(data.features)
    b = FeatureBT(r2_warn=None).fit(x[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]], kinds=data.features)
    c = {(f, lvl): w for f, ws in (b.weights_ or {}).items() for lvl, w in ws.items()}
    c.update({(f, "slope per sd"): w for f, w in getattr(b, "slopes_", {}).items()})
    return pd.Series(c)


def per_wording(data, run):
    d = run["d"]
    return pd.DataFrame([coefs(data, d[d.template_idx == t]) for t in sorted(d.template_idx.unique())])


def with_features(data, d):
    """The old runs have no column for some features (price): taken from the item table."""
    d, items = d.copy(), data.items()
    for f in data.features:
        for s in "ab":
            if f"{s}_{f}" not in d:
                d[f"{s}_{f}"] = items[f].to_numpy()[d[f"i{s}"].astype(int)]
    return d


def importance(w):
    """The range of every feature's weights (a slope: its size), largest first."""
    g = w.groupby(level=0)
    return g.agg(lambda q: q.max() - q.min() if len(q) > 1 else abs(q.iloc[0])).sort_values(ascending=False).index


def into_weights(data, i, j, Dt):
    """The share of sigma^2 that lies in the space of the weights, and the share it would be with independent pairs."""
    items, X = data.items(), []
    for f, kind in data.features.items():
        if kind in ("number", "log"):
            z = pd.to_numeric(items[f], errors="coerce")
            z = np.log(z) if kind == "log" else z
            z = ((z - z.mean()) / z.std()).fillna(0).to_numpy()
            X.append(z[i] - z[j])
        else:
            v = items[f].astype(str)
            for lvl in sorted(v.unique()):
                q = (v == lvl).to_numpy().astype(float)
                X.append(q[i] - q[j])
    X = np.array(X).T
    H, E = X @ np.linalg.pinv(X), Dt - Dt.mean(0)
    return ((E @ H.T) ** 2).sum() / (E ** 2).sum(), np.linalg.matrix_rank(X) / len(i)


def pilot(args):
    dom, model = args
    data = A.DOMAINS[dom]
    runs, _ = A.load_runs(data, model=model, quiet=True)
    key = next(k for k in runs if k[4] == "none" and k[5] == "paraphrase_25")
    run, reg = runs[key], runs.get(key[:5] + ("options_1",))
    W = per_wording(data, run)
    w, sd = W.mean(), W.std(ddof=1)
    i, j, Dt, _ = A.halves(run["Mt"].astype(np.float64))
    order = importance(w)
    tops = [importance(W.iloc[t]) for t in range(len(W))]
    share, indep = into_weights(data, i, j, Dt)
    r = dict(domain=dom, model=model, weights=len(w), move_median=sd.median(), move_max=sd.max(),
             move_T10=sd.median() / 10 ** 0.5, largest=w.abs().max(), weak_T1=int((w.abs() < 2 * sd).sum()),
             weak_T10=int((w.abs() < 2 * sd / 10 ** 0.5).sum()), top_feature=order[0],
             same_top=np.mean([t[0] == order[0] for t in tops]), share_in_weights=share, share_if_independent=indep,
             r_one_wording=np.mean([np.corrcoef(W.iloc[t], w)[0, 1] for t in range(len(W))]))
    if reg is not None:
        R, D = reg["Mt"].mean(0).astype(np.float64), Dt.mean(0)
        Dr, P = (R[i, j] - R[j, i]) / 2, set(zip(i, j)) | set(zip(j, i))
        d = with_features(data, reg["d"])
        wr = coefs(data, d[[q in P for q in zip(d.ia.astype(int), d.ib.astype(int))]])[w.index]
        flip = np.sign(wr) != np.sign(w)
        r.update(reg_same_winner=(np.sign(Dr) == np.sign(D)).mean(), reg_r_weights=np.corrcoef(wr, w)[0, 1],
                 reg_diff_median=(wr - w).abs().median(), reg_scale=Dr @ D / (D @ D), reg_flips=int(flip.sum()),
                 reg_largest_flip=w.abs()[flip].max())
    L = pd.DataFrame(dict(domain=dom, model=model, feature=[k[0] for k in w.index], level=[k[1] for k in w.index],
                          weight=w.values, move=sd.values, flips=(np.sign(W) != np.sign(w)).mean().values))
    return r, L


def contracts(args):
    dom, model = args
    data, rows = A.DOMAINS[dom], []
    runs, _ = A.load_runs(data, model=model, quiet=True)
    for k0, r0 in runs.items():
        if k0[4] != "none" or k0[5] not in ("three_questions", "options_5"):
            continue
        W0 = per_wording(data, r0)
        for k, r in runs.items():
            if k[4] == "none" or k[:4] != k0[:4] or k[5] != k0[5]:
                continue
            W = per_wording(data, r)
            c = W0.columns.intersection(W.columns)
            X = W[c] - W0[c]                               # the same wording with and without the contract
            sd, sh = X.std(ddof=1), X.mean().abs()
            rows.append(dict(domain=dom, model=model, prompter=k[5], contract=k[4], weights=len(c), shift_median=sh.median(),
                             move_median=sd.median(), unsure_T1=(sh < 2 * sd).mean(), unsure_T10=(sh < 2 * sd / 10 ** 0.5).mean()))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    with Pool(6) as p:
        res = p.map(pilot, [(d, m) for d in A.DOMS for m in A.MODELS], chunksize=1)
        CON = pd.concat(p.map(contracts, [(d, m) for d in OTHER for m in A.MODELS], chunksize=1), ignore_index=True)
    S = pd.DataFrame([r for r, _ in res])
    L = pd.concat([x for _, x in res], ignore_index=True)
    S.to_csv(f"{A.OUT}/weights_summary.csv", index=False)
    L.to_csv(f"{A.OUT}/weights.csv", index=False)
    CON.to_csv(f"{A.OUT}/contract_shifts.csv", index=False)
    print(S.round(3).T.to_string())
    L["size"] = pd.cut(L.weight.abs(), [0, 0.5, 1, 2, 5, 100])
    print(L.assign(unsure=L.weight.abs() < 2 * L.move).groupby("size").agg(n=("flips", "size"), flips=("flips", "mean"),
                                                                        unsure=("unsure", "mean")).round(3))
    print(CON.groupby("prompter")[["shift_median", "move_median", "unsure_T1", "unsure_T10"]].median().round(3),
          CON.groupby("prompter").size())
