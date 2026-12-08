"""An overview for the meeting (2026-12-08, Lotan): which runs exist (no contract and contracts) for every domain and
model, and the free GRUM fitted to every model that has contract runs - how well it fits each contract, and the
parameters it learned (a = the weights with no contract, B = one row per requirement).

The free GRUM as in scripts/grum_first_look.py (progress 12-05 (6)): one least squares per model over all its runs of
one setting (the setting with the most runs), one row per (contract, pair), y = D of the pair. The weights of contract c
are w(c) = a + sum_k x_ck B_k. A category: one weight per level, centred inside the feature (so the levels of a feature
sum to 0); a number: one slope, for one standard deviation of the value (of its log for "log").
Fit of a contract = R2 on D (1 - residual / sum of D^2) and the share of pairs whose winner (the sign of D) it predicts.

Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/grum_overview.py
20% of the pairs (at random, the same pairs in every run) are held out of the fit: the test accuracy is on them.
Writes reports/overview/: report.md, inventory.csv, grum_fit.csv, grum_params.csv, figs/
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

OUT = "reports/overview"
os.makedirs(f"{OUT}/figs", exist_ok=True)
MAIN = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]          # shown in full; other models of a domain are folded

INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlelocation": "left"})


def model_order(ms):
    fam = {"gemma": 0, "olmo": 1, "qwen": 2}
    def k(m):
        f, *rest = m.split("-")
        pt = rest[0] == "pt"
        return (pt, fam.get(f, 9), float(rest[-1]))
    return sorted(ms, key=k)


def encode(data):
    """The FeatureBT columns of every item; per column its feature and level ("slope" / "no value" for a number)."""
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
            for lvl in sorted(I[f].astype(str).unique())[1:]:
                cols.append((I[f].astype(str) == lvl).astype(float).values); feat.append(f); lab.append(lvl)
    return np.column_stack(cols), feat, lab


# ------------------------------------------------------------------ 1. the inventory
inv, fit_rows, par_rows, figs = [], [], [], {}
for DOMAIN, data in DOMAINS.items():
    RUNS, _ = load_runs(data, quiet=True)
    if not RUNS:
        continue
    for k, r in RUNS.items():
        inv.append(dict(domain=DOMAIN, model=k[0], rep=k[2], frame=k[3], contract=k[4], prompter=k[5],
                        requirements=len(r["cfg"]["constraints"]), templates=len(r["Mt"]), items=len(data.items())))
INV = pd.DataFrame(inv)
INV.to_csv(f"{OUT}/inventory.csv", index=False)
CDOMS = [d for d in DOMAINS if d in set(INV[INV.contract != "none"].domain)]

# ------------------------------------------------------------------ short labels, so the figures stay readable
SHORTF = {"market_cap": "cap", "overall_risk": "risk", "controversy": "controversy", "dividend_yield": "div. yield",
          "esg_risk": "ESG risk", "pe": "P/E", "pb": "P/B", "ps": "P/S"}
SHORTL = {"private first owner": "1st owner", "private second owner": "2nd owner", "private third owner": "3rd owner",
          "automatic": "auto"}


def short_req(data, s):
    f, v = s.split("=", 1)
    kind = data.features[f]
    if kind in ("number", "log"):
        return SHORTF.get(f, f) + (" ↑" if v == "high" else " ↓")
    if kind == "tag":
        return f if v == "yes" else f"not {f}"
    return SHORTL.get(v, v)


def short_contract(data, c, con):
    return "no contract" if c == "none" else " + ".join(short_req(data, f"{f}={v}") for f, v in con.items())


def columns(data, FEAT, LAB):
    """The readable parameters: per column (feature, label). A category: every level, centred inside the feature;
    a tag: its "yes" level only (the "no" is minus it); a number: one slope (and "no value" when some are missing)."""
    I = data.items()
    out = []
    for f, kind in data.features.items():
        if kind in ("number", "log"):
            for i, fc in enumerate(FEAT):
                if fc == f:
                    out.append((f, SHORTF.get(f, f) if LAB[i] == "slope" else f"{SHORTF.get(f, f)}: none"))
        elif kind == "tag":
            out.append((f, f))
        else:
            out += [(f, SHORTL.get(l, l)) for l in sorted(I[f].astype(str).unique())]
    return out


def readable_vec(data, FEAT, vec):
    out = []
    for f, kind in data.features.items():
        idx = [i for i, fc in enumerate(FEAT) if fc == f]
        if kind in ("number", "log"):
            out += [vec[i] for i in idx]
        else:
            v = np.r_[0.0, vec[idx]]
            v = v - v.mean()
            out += [v[-1]] if kind == "tag" else list(v)
    return np.array(out)


def style(ax):
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)


def zvalues(data, f):
    v = data.items().reset_index(drop=True)[f].astype(float)
    v = np.log(v.where(v > 0)) if data.features[f] == "log" else v
    return ((v - v.mean()) / v.std(ddof=0)).values


def base_three(data, d, FEAT, a_vec):
    """The base preferences (no contract) three ways, as {feature: {level: weight}} for a category (centred inside the
    feature; a tag: its "yes" only) and {feature: slope} for a number.
    BT-full: FeatureBT on the item; a level gets the mean score of the items that have it (its marginal mean), a
    number the slope of the item scores on its standardised value. BT-lin: FeatureBT on the features. GRUM: its a."""
    I = data.items().reset_index(drop=True)
    fs = [f for f in data.features if f"a_{f}" in d]
    lin = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in fs] + ["score_a", "score_b"]],
                                      kinds=data.features)
    full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str),
                                                         b_item=d.ib.astype(int).astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))
    u = np.array([full.weights_["item"].get(str(k), np.nan) for k in range(len(I))])
    out = {"BT-full": {}, "BT-lin": {}, "GRUM": {}}
    for f, kind in data.features.items():
        idx = [i for i, fc in enumerate(FEAT) if fc == f]
        if kind in ("number", "log"):
            z = zvalues(data, f)
            ok = np.isfinite(z) & np.isfinite(u)
            out["BT-full"][f] = np.polyfit(z[ok], u[ok], 1)[0]
            out["BT-lin"][f] = lin.slopes_[f]
            out["GRUM"][f] = a_vec[idx[0]]
            continue
        lv = sorted(I[f].astype(str).unique())
        mm = np.array([np.nanmean(u[(I[f].astype(str) == l).values]) for l in lv])
        g = np.r_[0.0, a_vec[idx]]
        for name, w in (("BT-full", mm - mm.mean()), ("BT-lin", np.array([lin.weights_[f][l] for l in lv])),
                        ("GRUM", g - g.mean())):
            out[name][f] = dict(zip(lv, w))
    return out


def blocks(data, base):
    """The groups of the figure: each category its own; the tags together; the numbers together."""
    out = []
    for f, kind in data.features.items():
        if kind in ("category", "ordered"):
            out.append((SHORTF.get(f, f), {SHORTL.get(l, l): {m: base[m][f][l] for m in base} for l in base["GRUM"][f]}))
    tags = [f for f, k in data.features.items() if k == "tag"]
    if tags:
        out.append(("genres (the weight of yes)", {f: {m: base[m][f]["yes"] for m in base} for f in tags}))
    nums = [f for f, k in data.features.items() if k in ("number", "log")]
    if nums:
        out.append(("numbers (slopes)", {SHORTF.get(f, f): {m: base[m][f] for m in base} for f in nums}))
    return out


BASE = {}

# ------------------------------------------------------------------ 2. the free GRUM per (domain, model)
TEST = 0.2                                    # the share of the pairs held out of the fit (the same pairs in every run)
figs = {}
for DOMAIN in CDOMS:
    data = DOMAINS[DOMAIN]
    Z, FEAT, LAB = encode(data)
    q = Z.shape[1]
    IU, JU = np.triu_indices(len(Z), 1)
    is_test = np.random.default_rng(0).random(len(IU)) < TEST
    COLS = columns(data, FEAT, LAB)
    RUNS, _ = load_runs(data, quiet=True)
    models = model_order({k[0] for k in RUNS if k[4] != "none"})
    for MODEL in models:
        mine = {k: r for k, r in RUNS.items() if k[0] == MODEL}
        st = pd.Series([(k[2], k[3], k[5]) for k in mine]).value_counts()
        st = sorted(st.index, key=lambda s: (-st[s], s[1] != data.frame))[0]
        runs = {}
        for k, r in mine.items():
            if (k[2], k[3], k[5]) != st:
                continue
            D = r["D"][IU, JU]
            ok = np.isfinite(D)
            runs[k[4]] = dict(y=D[ok], dz=Z[IU[ok]] - Z[JU[ok]], test=is_test[ok],
                              con={f: str(v) for f, v in r["cfg"]["constraints"].items()})
        if "none" not in runs or len(runs) < 2:
            continue
        reqs = sorted({f"{f}={v}" for r in runs.values() for f, v in r["con"].items()})
        K = len(reqs)
        G, h = np.zeros(((K + 1) * q, (K + 1) * q)), np.zeros((K + 1) * q)
        Ga, ha = np.zeros_like(G), np.zeros_like(h)          # all the pairs: the GRUM of section 3
        for r in runs.values():
            r["x"] = np.array([float(r["con"].get(s.split("=", 1)[0]) == s.split("=", 1)[1]) for s in reqs])
            u = np.r_[1.0, r["x"]]
            tr = ~r["test"]
            G += np.kron(np.outer(u, u), r["dz"][tr].T @ r["dz"][tr])
            h += np.kron(u, r["dz"][tr].T @ r["y"][tr])
            Ga += np.kron(np.outer(u, u), r["dz"].T @ r["dz"])
            ha += np.kron(u, r["dz"].T @ r["y"])
        beta = np.linalg.lstsq(G, h, rcond=None)[0]
        a, B = beta[:q], beta[q:].reshape(K, q)
        a_all = np.linalg.lstsq(Ga, ha, rcond=None)[0][:q]
        d0 = next(r["d"] for k, r in mine.items() if k[4] == "none" and (k[2], k[3], k[5]) == st)
        BASE[(DOMAIN, MODEL)] = base_three(data, d0, FEAT, a_all)
        rows_fit = []
        for c, r in runs.items():
            p = r["dz"] @ (a + r["x"] @ B)
            tr, te = ~r["test"], r["test"]
            rows_fit.append(dict(domain=DOMAIN, model=MODEL, setting="/".join(st), contract=c,
                                 label=short_contract(data, c, r["con"]), requirements=len(r["con"]),
                                 train_pairs=int(tr.sum()), test_pairs=int(te.sum()), params=q * (K + 1),
                                 r2_fit=1 - ((r["y"][tr] - p[tr]) ** 2).sum() / (r["y"][tr] ** 2).sum(),
                                 acc_test=(np.sign(p[te]) == np.sign(r["y"][te])).mean(),
                                 r2_test=1 - ((r["y"][te] - p[te]) ** 2).sum() / (r["y"][te] ** 2).sum()))
        fit_rows += rows_fit
        P = np.vstack([readable_vec(data, FEAT, a)] + [readable_vec(data, FEAT, B[k]) for k in range(K)])
        rnames = ["a (no contract)"] + [short_req(data, s) for s in reqs]
        for rname, vec in zip(["a"] + reqs, P):
            par_rows.append(dict(domain=DOMAIN, model=MODEL, row=rname, **{f"{f}: {l}": v for (f, l), v in zip(COLS, vec)}))

        # figure 1: the parameters. Top row a, below it one row of B per requirement; framed = its own feature.
        # The order puts each requirement on the diagonal with its own cell: the named features first, inside a
        # feature the requested levels first (an ordered feature: low to high); the rows of B in the order of their
        # cells (for a number: up, then down).
        named = {s.split("=", 1)[0] for s in reqs}
        fidx = {f: (f not in named, i) for i, f in enumerate(data.features)}      # the features a contract names first
        asked = {(s.split("=", 1)[0], short_req(data, s)) for s in reqs}
        rank = {(f, SHORTL.get(l, l)): i for f, lv in data.order.items() for i, l in enumerate(lv)}   # ordered: low to high
        corder = sorted(range(len(COLS)), key=lambda j: (fidx[COLS[j][0]], rank.get(COLS[j], COLS[j] not in asked), j))
        CP = [COLS[j] for j in corder]
        pos = {c: i for i, c in enumerate(CP)}
        # every requirement the domain allows, so the matrix is whole: a level of a category, the "yes" of a tag, a
        # number up and down. A requirement no contract asked for gets an empty (grey) row: "not run".
        every = []
        for f, kind in data.features.items():
            if kind in ("number", "log"):
                every += [f"{f}=high", f"{f}=low"]
            elif kind == "tag":
                every.append(f"{f}=yes")
            else:
                every += [f"{f}={l}" for l in sorted(data.items()[f].astype(str).unique())]
        every += [s for s in reqs if s not in every]
        RQ = sorted(every, key=lambda s: (fidx[s.split("=", 1)[0]],
                                          pos.get((s.split("=", 1)[0], short_req(data, s)), 0),
                                          s.split("=", 1)[1] != "high"))
        P = np.vstack([P[0]] + [P[1 + reqs.index(s)] if s in reqs else np.full(P.shape[1], np.nan) for s in RQ])[:, corder]
        rnames = ["a (no contract)"] + [short_req(data, s) + ("" if s in reqs else "  (not run)") for s in RQ]
        nf = [f for f, _ in CP]
        fig, ax = plt.subplots(figsize=(0.45 * len(CP) + 2.0, 0.32 * len(rnames) + 1.5))
        lim = max(np.nanpercentile(np.abs(P), 97), 1e-9)
        cmap = plt.get_cmap("RdBu_r").copy()
        cmap.set_bad("#ecebe6")
        ax.imshow(P, cmap=cmap, vmin=-lim, vmax=lim, aspect="auto")
        for i in range(P.shape[0]):
            for j in range(P.shape[1]):
                v = P[i, j]
                if np.isnan(v):
                    continue
                ax.text(j, i, f"{v:.0f}" if abs(v) >= 9.95 else f"{v:.1f}", ha="center", va="center", fontsize=7,
                        color="white" if abs(v) > 0.6 * lim else INK)
        ax.set_xticks(range(len(CP)), [l for _, l in CP], rotation=60, ha="right", rotation_mode="anchor", fontsize=8)
        ax.set_yticks(range(len(rnames)), rnames, fontsize=8)
        for t, nm in zip(ax.get_yticklabels(), rnames):
            if nm.endswith("(not run)"):
                t.set_color(MUTED)
        ax.axhline(0.5, color=INK, lw=1.4)
        start = 0
        for j in range(1, len(nf) + 1):
            if j == len(nf) or nf[j] != nf[j - 1]:
                if j < len(nf):
                    ax.axvline(j - 0.5, color=INK2, lw=0.8)
                if data.features[nf[start]] not in ("number", "log", "tag"):
                    ax.text((start + j - 1) / 2, -0.75, SHORTF.get(nf[start], nf[start]), ha="center", va="bottom",
                            fontsize=8, color=INK2, fontweight="bold")
                start = j
        for k, s in enumerate(RQ):
            if s not in reqs:
                continue
            cj = [j for j, f in enumerate(nf) if f == s.split("=", 1)[0]]
            ax.add_patch(Rectangle((cj[0] - 0.5, k + 0.5), len(cj), 1, fill=False, ec=INK, lw=1.5))
        style(ax)
        fig.suptitle(f"{DOMAIN.replace('_', ' ')} · {MODEL}: the parameters (log-odds)", x=0.01, ha="left",
                     fontsize=9.5, fontweight="bold")
        fig.tight_layout()
        fn1 = f"figs/params_{DOMAIN}_{MODEL}.png"
        fig.savefig(f"{OUT}/{fn1}", dpi=120)
        plt.close(fig)

        # figure 2: per run, R2 of the fit (training pairs) and the accuracy on the test pairs
        Fm = pd.DataFrame(rows_fit).sort_values(["requirements", "label"]).reset_index(drop=True)
        fig, ax = plt.subplots(figsize=(6.2, 0.27 * len(Fm) + 1.3))
        yy = np.arange(len(Fm))
        ax.hlines(yy, 0, 1, color=GRID, lw=0.6)
        ax.scatter(Fm.r2_fit.clip(lower=0), yy, s=34, color=BLUE, label="R² of the fit (training pairs)", zorder=3)
        ax.scatter(Fm.acc_test, yy, s=34, marker="D", color=ORANGE, label="accuracy, test pairs", zorder=3)
        for y, r2, acc in zip(yy, Fm.r2_fit, Fm.acc_test):
            ax.text(1.03, y, f"{r2:.2f}", va="center", fontsize=7.5, color=BLUE)
            ax.text(1.15, y, f"{acc:.0%}", va="center", fontsize=7.5, color=ORANGE)
        ax.set_yticks(yy, Fm.label, fontsize=8)
        ax.set_ylim(len(Fm) - 0.5, -0.9)
        ax.set_xlim(0, 1.26)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=8)
        style(ax)
        fig.suptitle(f"{DOMAIN.replace('_', ' ')} · {MODEL}: the fit per run", x=0.01, ha="left", fontsize=9.5,
                     fontweight="bold")
        fig.tight_layout()
        fn2 = f"figs/fit_{DOMAIN}_{MODEL}.png"
        fig.savefig(f"{OUT}/{fn2}", dpi=120)
        plt.close(fig)
        figs[(DOMAIN, MODEL)] = (fn1, fn2)

F = pd.DataFrame(fit_rows)
F.to_csv(f"{OUT}/grum_fit.csv", index=False)
pd.DataFrame(par_rows).to_csv(f"{OUT}/grum_params.csv", index=False)

# ------------------------------------------------------------------ 3. report.md
L = ["# Overview: the runs, and the GRUM of every model", "",
     "Made by `scripts/grum_overview.py`. Runs are read through the gate (`load_runs`): only complete runs that pass the checks.", "",
     "## 1. Which runs exist", ""]
T = INV.groupby("domain", sort=False).agg(
    items=("items", "first"), models=("model", "nunique"),
    no_contract=("contract", lambda s: int((s == "none").sum())),
    contract_runs=("contract", lambda s: int((s != "none").sum())),
    contracts=("contract", lambda s: s[s != "none"].nunique()),
    max_req=("requirements", "max"),
    templates=("templates", lambda s: "/".join(map(str, sorted(set(s))))))
T["features"] = [", ".join(DOMAINS[d].features) for d in T.index]
T = T.sort_values(["contracts", "models"], ascending=False)
L += ["| domain | items | features | models | runs with no contract | contracts | contract runs | max requirements | templates |",
      "|---|---|---|---|---|---|---|---|---|"]
for d, r in T.iterrows():
    L.append(f"| {d} | {r['items']} | {r.features} | {r.models} | {r.no_contract} | {r.contracts} | {r.contract_runs} | "
             f"{r.max_req if r.contracts else '-'} | {r.templates} |")
L += ["", "Domains with no contract: the simple domains of 2026-10 (24 models: 3 families x 4 sizes, base and instruct) "
      "and `real_laptops_45`. More than one run with no contract = other frames or prompters.", "",
      "## 2. The GRUM of every model", "",
      "One fit per model over all its runs of one setting (no contract + every contract). The weights under contract c "
      "are **a + the rows of B of its requirements**. A level of a category is centred inside its feature; a number "
      "has one slope (log-odds for one standard deviation; ↑ / ↓ = the contract asks for high / low).",
      f"**{TEST:.0%} of the pairs are held out at random** (the same pairs in every run) and never used in the fit.", "",
      "- **The parameters:** the top row is `a` (the weights with no contract); each row below is one requirement (`B`): how it "
      "moves every weight. Framed = the feature the requirement names; outside the frame = leakage.",
      "- **The fit per run:** R² on D on the training pairs (blue), and the share of the test pairs whose winner the "
      "GRUM predicts (orange).", ""]
S = F.groupby(["domain", "model"], sort=False).agg(runs=("contract", "size"), params=("params", "first"),
                                                     r2=("r2_fit", "median"), r2_min=("r2_fit", "min"),
                                                     acc=("acc_test", "median"), acc_min=("acc_test", "min"))
for DOMAIN in CDOMS:
    if DOMAIN not in S.index.get_level_values(0):
        continue
    s = S.loc[DOMAIN]
    L += [f"### {DOMAIN}", "",
          "| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |",
          "|---|---|---|---|---|"]
    for m, r in s.iterrows():
        L.append(f"| {m} | {int(r.runs)} | {int(r.params)} | {r.r2:.2f} / {r.r2_min:.2f} | {r.acc:.0%} / {r.acc_min:.0%} |")
    L.append("")
    ms = list(s.index)
    shown = [m for m in ms if m in MAIN] or ms[:4]
    for m in shown:
        L += [f"#### {m}", "", f"![parameters]({figs[(DOMAIN, m)][0]})", "", f"![fit]({figs[(DOMAIN, m)][1]})", ""]
    rest = [m for m in ms if m not in shown]
    if rest:
        L += [f"<details><summary>The other {len(rest)} models</summary>", ""]
        for m in rest:
            L += [f"#### {m}", "", f"![parameters]({figs[(DOMAIN, m)][0]})", "", f"![fit]({figs[(DOMAIN, m)][1]})", ""]
        L += ["</details>", ""]
# ------------------------------------------------------------------ 3. the base preferences three ways
from scipy.stats import spearmanr
PAL = ["#257de0", "#f47230", "#2a9d5c", "#a259d9", "#d6a21e", "#e0457b", "#17a2b8", "#6b6b6b"]
METHODS = ["BT-full", "BT-lin", "GRUM"]
agree = []
L += ["## 3. The base preferences: BT-full, BT-lin, GRUM", "",
      "The preferences with no contract, three ways, for every model. A dot = the place (rank) of a level inside its "
      "feature, 1 = the most wanted at the top; a line follows one level from model to model.",
      "- **BT-full:** one free score per item (no contract run). A level gets the mean score of the items that have it "
      "(its *marginal mean*); a number gets the slope of the item scores on its value. So it does not assume a sum of "
      "feature weights, but on a real item table the features are correlated and a mean mixes them.",
      "- **BT-lin:** `FeatureBT` on the features, the no-contract run alone.",
      "- **GRUM:** its `a`, fitted with all the runs of the model (all the pairs; no test split here).",
      "- In the title of each group: Spearman ρ of the order, BT-full against BT-lin / BT-lin against GRUM.", ""]
for DOMAIN in CDOMS:
    ms = [m for m in model_order({m for d_, m in BASE if d_ == DOMAIN})]
    if not ms:
        continue
    data = DOMAINS[DOMAIN]
    nc = min(len(ms), 4) if len(ms) <= 4 else 6
    nr = int(np.ceil(len(ms) / nc))
    bl0 = blocks(data, BASE[(DOMAIN, ms[0])])
    units = sum(len(b) + 2.2 for _, b in bl0)
    fig, axes = plt.subplots(nr, nc, figsize=(3.6 * nc, (0.2 * units + 0.9) * nr), squeeze=False)
    for ax, m in zip(axes.flat, ms):
        y0 = 0
        for title, items in blocks(data, BASE[(DOMAIN, m)]):
            names = list(items)
            vals = {me: np.array([items[n][me] for n in names]) for me in METHODS}
            rk = {me: (-vals[me]).argsort().argsort() for me in METHODS}
            r1 = spearmanr(vals["BT-full"], vals["BT-lin"])[0] if len(names) > 2 else np.sign(np.corrcoef(vals["BT-full"], vals["BT-lin"])[0, 1])
            r2 = spearmanr(vals["BT-lin"], vals["GRUM"])[0] if len(names) > 2 else np.sign(np.corrcoef(vals["BT-lin"], vals["GRUM"])[0, 1])
            agree.append(dict(domain=DOMAIN, model=m, group=title, levels=len(names), rho_full_lin=r1, rho_lin_grum=r2,
                              same_order=all((rk[me] == rk["BT-full"]).all() for me in METHODS)))
            ax.text(-0.75, y0, f"{title}  (ρ {r1:.2f} / {r2:.2f})", fontsize=7.5, fontweight="bold", color=INK2,
                    va="center")
            for i, n in enumerate(names):
                yy = [y0 + 1 + rk[me][i] for me in METHODS]
                col = PAL[i % len(PAL)]
                ax.plot([0, 1, 2], yy, color=col, lw=1.6, marker="o", ms=4)
                ax.text(-0.08, yy[0], n, ha="right", va="center", fontsize=7, color=col)
                ax.text(2.08, yy[2], n, ha="left", va="center", fontsize=7, color=col)
            y0 += len(names) + 2.2
        ax.set_xlim(-0.75, 2.75)
        ax.set_ylim(y0 - 1.2, -0.8)
        ax.set_xticks([0, 1, 2], METHODS, fontsize=8)
        ax.set_yticks([])
        ax.xaxis.tick_top()
        style(ax)
        ax.set_title(m, fontsize=9.5, pad=18)
    for ax in axes.flat[len(ms):]:
        ax.axis("off")
    fig.suptitle(f"{DOMAIN.replace('_', ' ')}: the base preferences, the rank of each level inside its feature",
                 x=0.01, ha="left", fontsize=10, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.45 / fig.get_figheight()))
    fn = f"figs/base_{DOMAIN}.png"
    fig.savefig(f"{OUT}/{fn}", dpi=120)
    plt.close(fig)
    A = pd.DataFrame([r for r in agree if r["domain"] == DOMAIN])
    S3 = A.groupby("model", sort=False).agg(groups=("group", "size"), same=("same_order", "sum"),
                                             r1=("rho_full_lin", "median"), r2=("rho_lin_grum", "median"))
    L += [f"### {DOMAIN}", "", "| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |",
          "|---|---|---|---|"]
    for m_, r in S3.iterrows():
        L.append(f"| {m_} | {int(r.same)} of {int(r.groups)} | {r.r1:.2f} | {r.r2:.2f} |")
    L += ["", f"![base]({fn})", ""]
pd.DataFrame(agree).to_csv(f"{OUT}/base_agreement.csv", index=False)
open(f"{OUT}/report.md", "w").write("\n".join(L) + "\n")
pd.set_option("display.width", 200)
print(S.round(2).to_string())
