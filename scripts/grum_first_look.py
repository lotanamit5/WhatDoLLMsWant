"""The GRUM, a first look (2026-12-05, Lotan: "build it"): the free GRUM of 12-02 on the cars and the stocks.
The second level of 12-02, "no leakage", was taken out the same day (Lotan: it gives us nothing); the leakage is read
from B itself: the share of B (sum of squares) outside the feature the requirement names.

All the runs of a model are fitted together. One row per (contract, unordered pair): y = D of the pair under that
contract (the templates and the two orders averaged; the position bias cancels in D, so no gamma is needed).
dz = the feature vector of item i minus that of item j, the encoding of FeatureBT (a category: one column per level,
the first level dropped; a number: its standardised value, its log for "log", and a column for "no value").

    one fit per contract   w(c) free for every contract                    (= FeatureBT on each run alone)
    free GRUM              w(c) = a + sum_k x_ck B_k                       one row B_k per requirement k

x_ck = 1 when requirement k ("pe=low", "company=BMW") is in contract c. Least squares; the design of contract c is
[dz, x_c1 dz, ..., x_cK dz], so X'X = sum_c (u_c u_c') kron (dz_c' dz_c) with u_c = [1, x_c] - small and exact.

Prediction of contracts that were not fitted: (a) from the no-contract run and the single requests only, (b) leave one
contract out. Score = the share of pairs whose winner (the sign of D) the fit predicts, and R2 on D.

Writes figs/grum_first_look/: B_<domain>.png, summary.csv, per_contract.csv, weights_<domain>.csv, leakage.csv,
forms.csv, forms.png
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd
from scipy import stats

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS
from src.parts import contract_id

# the tracks: one requirement added at a time (the cars have none in their domain; these are the orders they were run in)
TRACKS = {"synthetic_cars": {"luxury": ["company=BMW", "transmission=automatic", "horsepower=200 hp", "color=black"],
                             "economy": ["fuel=petrol", "transmission=manual", "horsepower=100 hp", "company=Honda"],
                             "family": ["ownership=private first owner", "transmission=automatic", "company=Toyota",
                                        "color=white"],
                             "work": ["fuel=diesel", "horsepower=150 hp", "company=Ford", "ownership=ex-lease"]},
          "real_stocks": {k: DOMAINS["real_stocks"].tracks[k] for k in ("with_base", "against_base")}}
SETS = {"synthetic_cars": ["gemma-27", "olmo-32", "qwen-72"],
        "real_stocks": ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]}
OUT = "figs/grum_first_look"
os.makedirs(OUT, exist_ok=True)


def encode(data):
    """One row per item: the columns of FeatureBT. Returns Z (items x columns), the column names, the feature of each
    column, and the level (or "slope" / "no value") of each column."""
    I = data.items().reset_index(drop=True)
    cols, feat, lab = [], [], []
    for f, kind in data.features.items():
        if kind in ("number", "log"):
            v = I[f].astype(float)
            v = np.log(v.where(v > 0)) if kind == "log" else v
            cols.append(((v - v.mean()) / v.std(ddof=0)).fillna(0.0).values); feat.append(f); lab.append("slope")
            if v.isna().any():
                cols.append(v.isna().astype(float).values); feat.append(f); lab.append("no value")
        else:
            for lvl in sorted(I[f].unique())[1:]:                       # the first level is dropped, as FeatureBT
                cols.append((I[f] == lvl).astype(float).values); feat.append(f); lab.append(lvl)
    return np.column_stack(cols), feat, lab


def solve(G, h, keep):
    k = np.flatnonzero(keep)
    beta = np.zeros(len(h))
    beta[k] = np.linalg.lstsq(G[np.ix_(k, k)], h[k], rcond=None)[0]
    return beta


def grum(runs, reqs, q, fit_on):
    """Least squares over the contracts in fit_on. Returns a (q,) and B (K x q)."""
    K = len(reqs)
    G, h = np.zeros(((K + 1) * q, (K + 1) * q)), np.zeros((K + 1) * q)
    for cid in fit_on:
        r = runs[cid]
        u = np.r_[1.0, r["x"]]
        G += np.kron(np.outer(u, u), r["G"])
        h += np.kron(u, r["h"])
    keep = np.ones((K + 1) * q, bool)
    used = np.zeros(K, bool)
    for cid in fit_on:
        used |= runs[cid]["x"].astype(bool)
    for k in range(K):
        blk = slice((k + 1) * q, (k + 2) * q)
        if not used[k]:
            keep[blk] = False
    beta = solve(G, h, keep)
    return beta[:q], beta[q:].reshape(K, q)


def score(y, p):
    return (np.sign(p) == np.sign(y)).mean(), 1 - ((y - p) ** 2).sum() / (y ** 2).sum()


summary, per_contract, compare, leak_rows, form_runs, shrink = [], [], [], [], [], []
for DOMAIN, MODELS in SETS.items():
    data = DOMAINS[DOMAIN]
    Z, FEAT, LAB = encode(data)
    q = Z.shape[1]
    NI = len(Z)
    IU, JU = np.triu_indices(NI, 1)
    panels = []
    # a category: the dropped level is put back at 0 and every level centred inside its feature (as FeatureBT)
    names, groups = [], []
    for f, kind in data.features.items():
        idx = [i for i, fc in enumerate(FEAT) if fc == f]
        if kind in ("number", "log"):
            names += [f if LAB[i] == "slope" else f"{f}: no value" for i in idx]
        else:
            lv = sorted(data.items()[f].unique())
            names += [f"{f}: {l}" for l in lv]
        groups.append((f, len(names)))

    def full(vec):
        out = []
        for f, kind in data.features.items():
            idx = [i for i, fc in enumerate(FEAT) if fc == f]
            if kind in ("number", "log"):
                out += [vec[i] for i in idx]
            else:
                v = np.r_[0.0, vec[idx]]
                out += list(v - v.mean())
        return np.array(out)
    for MODEL in MODELS:
        RUNS, _ = load_runs(data, MODEL, quiet=True)
        st = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts().index[0]     # the setting with most runs
        runs = {}
        for key, run in RUNS.items():
            if (key[2], key[3], key[5]) != st:
                continue
            D = run["D"][IU, JU]
            ok = np.isfinite(D)
            dz = Z[IU[ok]] - Z[JU[ok]]
            Dt = (run["Mt"] - run["Mt"].transpose(0, 2, 1))[:, IU, JU][:, ok] / 2      # templates x pairs
            runs[key[4]] = dict(y=D[ok], dz=dz, G=dz.T @ dz, h=dz.T @ D[ok], i=IU[ok], j=JU[ok], pid=np.flatnonzero(ok),
                                noise=Dt.var(0, ddof=1) / len(Dt) if len(Dt) > 1 else np.full(ok.sum(), np.nan),
                                con={f: str(v) for f, v in run["cfg"]["constraints"].items()}, d=run["d"])
        reqs = sorted({f"{f}={v}" for r in runs.values() for f, v in r["con"].items()})
        K = len(reqs)
        for r in runs.values():
            r["x"] = np.array([float(f"{f}={v}" in reqs and r["con"].get(f) == v) for f, v in (s.split("=", 1) for s in reqs)])
        cids = list(runs)
        singles = [c for c in cids if runs[c]["x"].sum() <= 1]
        compounds = [c for c in cids if runs[c]["x"].sum() >= 2]

        # check: the one-fit-per-contract weights against FeatureBT on the no-contract run
        own = {c: solve(runs[c]["G"], runs[c]["h"], np.ones(q, bool)) for c in cids}
        fb = FeatureBT(r2_warn=None).fit(runs["none"]["d"][[c for c in runs["none"]["d"] if c[:2] in ("a_", "b_") and
                                                           c[2:] in data.features] + ["score_a", "score_b"]],
                                         kinds=data.features)
        I = data.items().reset_index(drop=True)
        u_fb = np.array([fb.utility(row) for _, row in I[list(data.features)].iterrows()])
        u_me = Z @ own["none"]
        num_check = np.abs((u_fb - u_fb.mean()) - (u_me - u_me.mean())).max()   # the item scores, up to a constant

        fits = {"one fit per contract": None,
                "free GRUM": grum(runs, reqs, q, cids)}
        npar = {"one fit per contract": q * len(cids), "free GRUM": q * (K + 1)}

        def w_of(fit, c):
            if fit is None:
                return own[c]
            a, B = fit
            return a + runs[c]["x"] @ B

        for name, fit in fits.items():
            ys, ps = [], []
            for c in cids:
                p = runs[c]["dz"] @ w_of(fit, c)
                acc, r2 = score(runs[c]["y"], p)
                per_contract.append(dict(domain=DOMAIN, model=MODEL, fit=name, contract=c, depth=int(runs[c]["x"].sum()),
                                         accuracy=acc, r2=r2))
                ys.append(runs[c]["y"]); ps.append(p)
            acc, r2 = score(np.concatenate(ys), np.concatenate(ps))
            summary.append(dict(domain=DOMAIN, model=MODEL, fit=name, params=npar[name], contracts=len(cids),
                                accuracy=acc, r2=r2, check_vs_featurebt=num_check))

        # contracts that were not fitted: the compounds, (a) from the singles only, (b) leave one out
        for name, how in (("predicted from the singles", "singles"), ("predicted, leave one out", "loo")):
            for lab in ("free GRUM",):
                ys, ps = [], []
                for c in compounds:
                    fit_on = singles if how == "singles" else [d for d in cids if d != c]
                    a, B = grum(runs, reqs, q, fit_on)
                    p = runs[c]["dz"] @ (a + runs[c]["x"] @ B)
                    acc, r2 = score(runs[c]["y"], p)
                    per_contract.append(dict(domain=DOMAIN, model=MODEL, fit=f"{lab}, {name}", contract=c,
                                             depth=int(runs[c]["x"].sum()), accuracy=acc, r2=r2))
                    ys.append(runs[c]["y"]); ps.append(p)
                acc, r2 = score(np.concatenate(ys), np.concatenate(ps))
                summary.append(dict(domain=DOMAIN, model=MODEL, fit=f"{lab}, {name}", params=np.nan,
                                    contracts=len(compounds), accuracy=acc, r2=r2, check_vs_featurebt=np.nan))
        # the ceiling for the compounds: their own fits
        ys = np.concatenate([runs[c]["y"] for c in compounds])
        ps = np.concatenate([runs[c]["dz"] @ own[c] for c in compounds])
        acc, r2 = score(ys, ps)
        summary.append(dict(domain=DOMAIN, model=MODEL, fit="compounds, their own fits (ceiling)", params=np.nan,
                            contracts=len(compounds), accuracy=acc, r2=r2, check_vs_featurebt=np.nan))
        panels.append((MODEL, fits["free GRUM"], reqs))

        # ------------------------------------------------------------------ the shrink (Lotan 12-06: show it)
        # Along a track, how much of the base taste is left in the features the track never names: the slope (through 0)
        # of their weights under the contract on their weights with no contract. 1 = all of it, 0 = none, < 0 = reversed.
        # measured = the run's own fit; sum of the singles = no contract + the change of each single request alone
        # (what a + sum B says when a is the no-contract fit); free GRUM = its a + sum B.
        aG, BG = fits["free GRUM"]
        for tname, treqs in TRACKS[DOMAIN].items():
            named = {r.split("=", 1)[0] for r in treqs}
            mask = np.array([nm.split(":")[0] not in named and "no value" not in nm for nm in names])
            base = full(own["none"])[mask]
            for k in range(len(treqs) + 1):
                cid = "none" if k == 0 else contract_id(dict(r.split("=", 1) for r in treqs[:k]))
                if cid not in runs:
                    continue
                singles_k = [contract_id(dict([r.split("=", 1)])) for r in treqs[:k]]
                vs = {"measured": own[cid],
                      "sum of the singles": own["none"] + sum((own[s1] - own["none"] for s1 in singles_k), np.zeros(q)),
                      "free GRUM": aG + runs[cid]["x"] @ BG}
                for kind, v in vs.items():
                    v = full(v)[mask]
                    shrink.append(dict(domain=DOMAIN, model=MODEL, track=tname, requirements=k, kind=kind,
                                       left=v @ base / (base @ base)))

        # ------------------------------------------------------------------ the four forms side by side (Lotan 12-05)
        # BT-full per contract > BT-feat per contract > free GRUM: each is the one before it with
        # a constraint, all on the same rows. In-sample: R2, winners, BIC, an F test of each constraint. Held out: 5
        # folds over the pairs (a held-out pair is out of every contract), winners and R2 of the held-out predictions.
        def fit_predict(form, masks):
            """masks: contract -> the rows to fit on. Returns contract -> the prediction of every row, and the rank."""
            pred = {}
            if form in ("BT-full", "BT-feat"):
                rank = 0
                for c in cids:
                    r, m = runs[c], masks[c]
                    if form == "BT-full":
                        X = np.zeros((len(r["y"]), NI))
                        X[np.arange(len(r["y"])), r["i"]] = 1
                        X[np.arange(len(r["y"])), r["j"]] -= 1
                        X = X[:, 1:]                                   # one item pinned to 0
                    else:
                        X = r["dz"]
                    b = np.linalg.lstsq(X[m], r["y"][m], rcond=None)[0]
                    pred[c] = X @ b
                    rank += np.linalg.matrix_rank(X[m].T @ X[m])
                return pred, rank
            K = len(reqs)
            G, h = np.zeros(((K + 1) * q, (K + 1) * q)), np.zeros((K + 1) * q)
            for c in cids:
                r, m = runs[c], masks[c]
                u = np.r_[1.0, r["x"]]
                G += np.kron(np.outer(u, u), r["dz"][m].T @ r["dz"][m])
                h += np.kron(u, r["dz"][m].T @ r["y"][m])
            keep = np.ones((K + 1) * q, bool)
            beta = solve(G, h, keep)
            a, B = beta[:q], beta[q:].reshape(K, q)
            for c in cids:
                pred[c] = runs[c]["dz"] @ (a + runs[c]["x"] @ B)
            return pred, np.linalg.matrix_rank(G[np.ix_(keep, keep)])

        FORMS = ["BT-full", "BT-feat", "free GRUM"]
        y_all = np.concatenate([runs[c]["y"] for c in cids])
        n = len(y_all)
        noise = np.nanmean(np.concatenate([runs[c]["noise"] for c in cids]))
        allrows = {c: np.ones(len(runs[c]["y"]), bool) for c in cids}
        fold = np.random.default_rng(0).permutation(len(IU)) % 5          # the fold of every pair
        res = {}
        for form in FORMS:
            pred, rank = fit_predict(form, allrows)
            p_all = np.concatenate([pred[c] for c in cids])
            rss = ((y_all - p_all) ** 2).sum()
            held = {c: np.zeros(len(runs[c]["y"])) for c in cids}
            for k in range(5):
                pk, _ = fit_predict(form, {c: fold[runs[c]["pid"]] != k for c in cids})
                for c in cids:
                    out = fold[runs[c]["pid"]] == k
                    held[c][out] = pk[c][out]
            h_all = np.concatenate([held[c] for c in cids])
            for c in cids:                                     # one R2 per contract run (Lotan 12-06: the figure r2)
                y = runs[c]["y"]
                row = dict(domain=DOMAIN, model=MODEL, form=form, contract=c, depth=int(runs[c]["x"].sum()),
                           r2=1 - ((y - pred[c]) ** 2).sum() / (y ** 2).sum(),
                           heldout_r2=1 - ((y - held[c]) ** 2).sum() / (y ** 2).sum())
                # the same R2 on three groups of pairs (Lotan 12-06): both items meet the contract (inside), both
                # miss it, one meets. data.meets: a level, or for a number the side of the median (a first rule).
                if c != "none":
                    mt = data.meets(runs[c]["con"])
                    mi, mj = mt[runs[c]["i"]], mt[runs[c]["j"]]
                    for part, sel in (("inside", mi & mj), ("both_miss", ~mi & ~mj), ("one_meets", mi != mj)):
                        row[f"pairs_{part}"] = int(sel.sum())
                        row[f"r2_{part}"] = (1 - ((y[sel] - pred[c][sel]) ** 2).sum() / (y[sel] ** 2).sum()
                                               if sel.sum() >= 30 else np.nan)
                form_runs.append(row)
            res[form] = dict(rank=rank, rss=rss)
            compare.append(dict(domain=DOMAIN, model=MODEL, form=form, params=rank, rows=n,
                                r2=1 - rss / (y_all ** 2).sum(), winners=(np.sign(p_all) == np.sign(y_all)).mean(),
                                heldout_r2=1 - ((y_all - h_all) ** 2).sum() / (y_all ** 2).sum(),
                                heldout_winners=(np.sign(h_all) == np.sign(y_all)).mean(),
                                bic=n * np.log(rss / n) + rank * np.log(n),
                                misfit_vs_template_noise=(rss / (n - rank)) / noise))
        for c in cids:                                     # a BT-feat fitted on the inside pairs alone (12-06)
            if c == "none":
                continue
            r = runs[c]
            mt = data.meets(r["con"])
            ins = mt[r["i"]] & mt[r["j"]]
            if ins.sum() >= 30:
                w_in = np.linalg.lstsq(r["dz"][ins], r["y"][ins], rcond=None)[0]
                form_runs.append(dict(domain=DOMAIN, model=MODEL, form="BT-feat, inside pairs only", contract=c,
                                      depth=int(r["x"].sum()), pairs_inside=int(ins.sum()),
                                      r2_inside=1 - ((r["y"][ins] - r["dz"][ins] @ w_in) ** 2).sum() / (r["y"][ins] ** 2).sum()))
        for small, big in zip(FORMS[1:], FORMS[:-1]):      # the F test of each constraint, against the form above it
            s_, b_ = res[small], res[big]
            dfn, dfd = b_["rank"] - s_["rank"], n - b_["rank"]
            F = ((s_["rss"] - b_["rss"]) / dfn) / (b_["rss"] / dfd)
            row = next(r for r in compare if r["domain"] == DOMAIN and r["model"] == MODEL and r["form"] == small)
            row.update(F_vs_form_above=F, F_df=f"{dfn}, {dfd}", F_p=stats.f.sf(F, dfn, dfd),
                       share_of_explained_lost=(s_["rss"] - b_["rss"]) / ((y_all ** 2).sum() - b_["rss"]))

    # ------------------------------------------------------------------ the weights: a, and B of the free GRUM

    rows = []
    for MODEL, (a, B), reqs in panels:
        rows.append(dict(model=MODEL, row="no contract (a)", **dict(zip(names, full(a)))))
        for k, s in enumerate(reqs):
            rows.append(dict(model=MODEL, row=s, **dict(zip(names, full(B[k])))))
    W = pd.DataFrame(rows)
    W.to_csv(f"{OUT}/weights_{DOMAIN}.csv", index=False)
    # the leakage: the share of B (sum of squares) outside the feature that the requirement names
    for MODEL, _, reqs in panels:
        Bm = W[(W.model == MODEL) & (W.row != "no contract (a)")]
        own_f = np.array([[nm.split(":")[0] == r.split("=", 1)[0] for nm in names] for r in Bm.row])
        V = Bm[names].values
        leak_rows.append(dict(domain=DOMAIN, model=MODEL, leakage_share=(V[~own_f] ** 2).sum() / (V ** 2).sum()))

    n = len(panels)
    tall = len(panels[0][2]) + 1
    fig, axes = plt.subplots(1, n, figsize=(0.32 * len(names) * n + 2.5, 0.32 * tall + 2.6), squeeze=False)
    for ax, (MODEL, _, reqs) in zip(axes[0], panels):
        M = W[W.model == MODEL][names].values
        lim = np.nanpercentile(np.abs(M), 97)    # a few cells (the 2 stocks with no P/E) would wash out the rest
        ax.imshow(M, cmap="RdBu_r", vmin=-lim, vmax=lim, aspect="auto")
        ax.set_xticks(range(len(names)), names, rotation=90, fontsize=7)
        ax.set_yticks(range(tall), ["no contract (a)"] + reqs, fontsize=7)
        ax.axhline(0.5, color="#0b0b0b", lw=1.2)
        start = 0
        for f, end in groups:
            ax.axvline(end - 0.5, color="#898781", lw=0.6)
            for k, s in enumerate(reqs):          # the block on the diagonal: the requirement and its own feature
                if s.split("=", 1)[0] == f:
                    ax.add_patch(Rectangle((start - 0.5, k + 0.5), end - start, 1, fill=False, ec="#0b0b0b", lw=1.4))
            start = end
        ax.set_title(f"{MODEL}   (colours to ±{lim:.1f} log-odds, the top 3% of cells clipped)", fontsize=9, loc="left", fontweight="bold")
        ax.grid(False)
    fig.suptitle(f"{DOMAIN}: the free GRUM.  Top row: the weights with no contract (a).  Below: one row per requirement "
                 f"(B) - how it moves every weight.  Framed: its own feature (compliance); the rest is leakage.",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{OUT}/B_{DOMAIN}.png", dpi=150)
    plt.close(fig)

S = pd.DataFrame(summary)
S.to_csv(f"{OUT}/summary.csv", index=False)
pd.DataFrame(per_contract).to_csv(f"{OUT}/per_contract.csv", index=False)
pd.set_option("display.width", 220)
print(S.round(3).to_string(index=False))

pd.DataFrame(leak_rows).to_csv(f"{OUT}/leakage.csv", index=False)
print(pd.DataFrame(leak_rows).round(2).to_string(index=False))

C = pd.DataFrame(compare)
C["delta_bic"] = C.bic - C.groupby(["domain", "model"]).bic.transform("min")
C.to_csv(f"{OUT}/forms.csv", index=False)
print(C.drop(columns=["bic", "rows"]).round(3).to_string(index=False))

# the figure: the four forms of every model, the parameters against the winners of the held-out pairs
COL = {"gemma-27": "#257de0", "olmo-32": "#f47230", "qwen-32": "#00b894", "qwen-72": "#f2a600"}
MARK = {"BT-full": "o", "BT-feat": "s", "free GRUM": "D"}
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
for ax, (dom, g) in zip(axes, C.groupby("domain", sort=False)):
    for m, gm in g.groupby("model"):
        gm = gm.set_index("form").loc[list(MARK)]
        ax.plot(gm.params, gm.heldout_winners, color=COL[m], lw=1.5, label=m, zorder=2)
        ax.plot(gm.params, gm.winners, color=COL[m], lw=0.8, ls=":", zorder=1)
        for f, r in gm.iterrows():
            ax.scatter(r.params, r.heldout_winners, marker=MARK[f], s=50, color=COL[m], edgecolor="white", lw=1.2, zorder=3)
    ax.set_xscale("log")
    ax.set(xlabel="parameters (log scale)", ylabel="winner predicted, share of pairs")
    ax.set_title(dom, loc="left", fontweight="bold")
    hs = [plt.Line2D([], [], color="#52514e", marker=mk, ls="", label=f) for f, mk in MARK.items()]
    ax.legend(handles=ax.get_legend_handles_labels()[0] + hs, fontsize=7, frameon=False, loc="lower right")
fig.suptitle("The three forms, each the one before it with a constraint: BT-full > BT-feat > free GRUM\n"
             "solid = held-out pairs (5 folds), dotted = the pairs it was fitted on",
             x=0.01, ha="left", fontsize=10, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/forms.png", dpi=150)

# the figure r2: one dot per contract run - R2 on D of that run, for each form (narrow to wide, left to right)
FR = pd.DataFrame(form_runs)
FR.to_csv(f"{OUT}/forms_per_run.csv", index=False)
ORDER = ["free GRUM", "BT-feat", "BT-full"]
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
rng = np.random.default_rng(1)
for ax, (dom, g) in zip(axes, FR.groupby("domain", sort=False)):
    ms = [m for m in COL if m in set(g.model)]
    width = 0.8 / len(ms)
    for xi, form in enumerate(ORDER):
        for mi, m in enumerate(ms):
            r = g[(g.form == form) & (g.model == m)]
            x0 = xi - 0.4 + width * (mi + 0.5)
            nc = r.contract == "none"
            ax.scatter(x0 + rng.uniform(-width / 4, width / 4, (~nc).sum()), r.r2[~nc], s=16, color=COL[m], alpha=0.75,
                       lw=0, label=m if xi == 0 else None, zorder=2)
            ax.scatter([x0], r.r2[nc], s=60, color=COL[m], marker="D", edgecolor="#0b0b0b", lw=0.8, zorder=3)
            ax.plot([x0 - width / 3, x0 + width / 3], [r.r2.median()] * 2, color="#0b0b0b", lw=1.5, zorder=4)
    ax.set_xticks(range(len(ORDER)), ORDER)
    ax.set(ylabel="R² on D of one run", xlim=(-0.5, len(ORDER) - 0.5))
    ax.set_title(dom, loc="left", fontweight="bold")
    hs = [plt.Line2D([], [], color="#52514e", marker="D", ls="", markeredgecolor="#0b0b0b", label="no contract"),
          plt.Line2D([], [], color="#0b0b0b", lw=1.5, label="median of the runs")]
    ax.legend(handles=ax.get_legend_handles_labels()[0] + hs, fontsize=7, frameon=False, loc="lower right")
fig.suptitle("R² of every run under each form - from the narrowest (left) to the widest (right). A dot = one contract run.\n"
             "BT-feat and BT-full are fitted on each run alone; the GRUM is one fit for all the runs of a model.",
             x=0.01, ha="left", fontsize=10, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/r2_per_run.png", dpi=150)

# the figure inside: R2 on the inside pairs (both items meet the contract) against R2 on all the pairs, single requests
FI = pd.DataFrame(form_runs)
FI = FI[FI.depth == 1]
ORDER_I = ["free GRUM", "BT-feat", "BT-full", "BT-feat, inside pairs only"]
fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
rng = np.random.default_rng(2)
for ax, (dom, g) in zip(axes, FI.groupby("domain", sort=False)):
    for xi, form in enumerate(ORDER_I):
        r = g[g.form == form]
        for col, val, dx, lab in (("r2", "#898781", -0.17, "all pairs"), ("r2_inside", "#257de0", 0.17, "inside pairs only")):
            v = r[col].dropna()
            if v.empty:
                continue
            ax.scatter(xi + dx + rng.uniform(-0.07, 0.07, len(v)), v, s=14, color=val, alpha=0.7, lw=0,
                       label=lab if xi == 0 else None, zorder=2)
            ax.plot([xi + dx - 0.11, xi + dx + 0.11], [v.median()] * 2, color="#0b0b0b", lw=1.6, zorder=3)
            ax.annotate(f"{v.median():.2f}", (xi + dx, v.median()), xytext=(0, 6), textcoords="offset points",
                        ha="center", fontsize=8, color="#0b0b0b")
    ax.axvline(2.5, color="#c3c2b7", lw=1, ls="--")
    ax.set_xticks(range(len(ORDER_I)), ["free GRUM", "BT-feat", "BT-full", "BT-feat\nfitted on the\ninside pairs alone"])
    ax.set_title(f"{dom}  (single requests; a dot = a run)", loc="left", fontweight="bold")
    ax.set_ylabel("R² on D")
    ax.legend(fontsize=8, frameon=False, loc="lower right")
fig.suptitle("Where the fits fail: R² on all the pairs (grey) and on the inside pairs only (blue) - both items meet the "
             "contract,\nso the contract does not decide and the model completes it with its own taste. Black line = the "
             "median. Stocks: 'meets' = the median rule (not agreed).", x=0.01, ha="left", fontsize=10, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/r2_inside.png", dpi=150)

# the figure shrink: one model, every track
SH = pd.DataFrame(shrink)
SH.to_csv(f"{OUT}/shrink.csv", index=False)
KCOL = {"measured": "#0b0b0b", "sum of the singles": "#f47230", "free GRUM": "#257de0"}
SHOW = "gemma-27"
ncol = max(len(t) for t in TRACKS.values())
fig, axes = plt.subplots(len(TRACKS), ncol, figsize=(3.4 * ncol, 3.3 * len(TRACKS)), squeeze=False, sharey="row")
for ri, (dom, tracks) in enumerate(TRACKS.items()):
    for ci in range(ncol):
        ax = axes[ri, ci]
        if ci >= len(tracks):
            ax.axis("off")
            continue
        tname = list(tracks)[ci]
        g = SH[(SH.domain == dom) & (SH.model == SHOW) & (SH.track == tname)]
        ax.axhline(1, color="#c3c2b7", lw=1); ax.axhline(0, color="#898781", lw=1)
        for kind, col in KCOL.items():
            r = g[g.kind == kind].sort_values("requirements")
            ax.plot(r.requirements, r.left, color=col, lw=2, marker="o", ms=5, label=kind)
        ax.set_xticks(range(len(tracks[tname]) + 1))
        ax.set_title(f"{dom}: {tname}", fontsize=9, loc="left", fontweight="bold")
        ax.set_xlabel("requirements in the contract", fontsize=8)
        if ci == 0:
            ax.set_ylabel("share of the base taste left\n(features the track does not name)", fontsize=8)
axes[0, 0].legend(fontsize=8, frameon=False, loc="lower left")
fig.suptitle(f"{SHOW}: what a contract does to the taste it does not name. 1 = untouched, 0 = gone, below 0 = reversed.\n"
             "Black = measured (each run's own fit).  Orange = the sum of what each single request does alone.  "
             "Blue = the free GRUM (one fit, a + ΣB).", x=0.01, ha="left", fontsize=10, fontweight="bold")
fig.tight_layout()
fig.savefig(f"{OUT}/shrink.png", dpi=150)
print(SH[SH.requirements.isin([0, 1, 4])].pivot_table(index=["domain", "model", "track", "requirements"], columns="kind",
                                                      values="left").round(2).to_string())
FR = FR[FR.form.isin(ORDER)]                    # the figure r2 and its print: the three forms fitted on all pairs
print(FR.groupby(["domain", "model", "form"]).r2.agg(["min", "median", "max"]).round(2).to_string())
print(FR[FR.contract != "none"].assign(depth=FR.depth.clip(upper=2)).groupby(["domain", "form", "depth"])[["pairs_inside", "r2_inside", "r2_both_miss", "r2_one_meets", "r2"]].median().round(2).to_string())
print(FR[FR.contract != "none"].groupby(["domain", "depth"]).r2_inside.apply(lambda v: v.notna().sum()).to_string())
print(FR[FR.contract == "none"].pivot_table(index=["domain", "model"], columns="form", values="r2").round(2).to_string())
