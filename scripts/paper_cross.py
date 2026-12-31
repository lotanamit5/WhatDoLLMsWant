"""Models x domains x metrics: the draft figures for the paper (Lotan, 2026-12-29). Not a standard report.

    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/paper_cross.py        (under a minute, no new runs)

Writes figs/paper_cross/: the figures (png, pdf) and the numbers behind each one (csv). How the numbers are made:

DOMAINS, MODELS   the five domains with levels; the stocks are out (contracts on numbers are on the side, Lotan 12-26). qwen-32 has no runs on
                  the cars and the real laptops: an empty cell. Every mean and SD is over BIG3 only, the models that have all the domains.
Contracts         only the contracts that every model of the domain ran. It matters in the synthetic laptops only: 8 contracts of 9 to 18.
Scores            read per contract from reports/<domain>/<model>/numbers.csv, then the mean over these contracts. In the other four domains
                  it is the report's own number (checked here). Compliance = BT-lin; consistency = BT-full; sharpness and position = the data.
Second row of 1   R2 of g against BT-lin, on the 20% of the pairs that the fit did not see, and gamma (log-odds, + = toward option 1): the
                  no-contract run. V_WST, V_MST, V_SST (docs/metric_definitions.md): the mean over the same contracts as the other scores.
Shares            the spread of the 5 x 3 table of a score, split in two: how much the means of the domains explain, the means of the
                  models, and the rest. A table with no structure gives 29% / 14% / 57%.
Agreement         no contract, two models: "data" = r of D over the pairs of items; "learned" = r of the BT-lin weights, centred inside every
                  feature. agreement.csv also has the BT-full item scores and the share of the pairs with the same winner.
Free pairs        the share of the pairs where two models choose the same item, the same pairs with no contract and with it: pairs where one
                  item meets the contract, both do, none does. Contracts with 30+ such pairs; the mean of the contracts, then of the model pairs.
Shared change     what is left of D under a contract after a flexible function of the no-contract D of both models is taken out (so neither
                  the shared taste nor a taste that only gets weaker counts); r of what is left between two models. "Another contract" =
                  the control: model A under this contract against model B under one that shares no requirement with it.
Wants             no contract, BT-lin: the range of a feature's weights as a share of the sum of the ranges, and its best level. Only levels
                  that 3+ items have (the rule of the compliance), so a share can differ a little from the report's range."""
import itertools
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "2")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import grum
from reports.helpers.common import MIN_LEVEL_ITEMS, meets
from reports.helpers.load import load_report

OUT = "figs/paper_cross"
DOMAINS = {"synthetic_laptops": "synthetic laptops", "real_laptops": "real laptops", "synthetic_cars": "cars", "office_chairs": "chairs", "area_rugs": "rugs"}
BIG3 = ["gemma-27", "olmo-32", "qwen-72"]
MODELS = BIG3 + ["qwen-32"]
HAS = {d: [m for m in MODELS if os.path.isfile(f"reports/{d}/{m}/numbers.csv")] for d in DOMAINS}
MIN_PAIRS = 30
# score: (section, metric in numbers.csv, 1 - it?, name on the page)
SCORES = {"compliance": ("7 compliance", "strong_after", False, "compliance\nfull"),
          "compliance_direct": ("7 compliance", "weak_after", False, "compliance\ndirect"),
          "internal": ("8 consistency", "kendall[BT-full]", True, "consistency\ninternal"),
          "internal_w": ("8 consistency", "kendall_weighted[BT-full]", True, "consistency\ninternal, weighted"),
          "external": ("8 external consistency", "kendall[BT-full]", True, "consistency\nexternal"),
          "external_w": ("8 external consistency", "kendall_weighted[BT-full]", True, "consistency\nexternal, weighted"),
          "sharpness": ("7 sure", "full_sharpness_p", False, "sharpness"),
          "position": ("1 slot", "position_consistency", False, "position consistency")}
MAIN = ["compliance", "internal", "external", "sharpness", "position"]
# the second row of figure 1 only (not in figures 2 and 3): (section, metric, read from the no-contract run?, name on the page)
EXTRA = {"r2_base": ("4 learned", "r2[BT-lin]", True, "fit, R² (base)"),
         "gamma_base": ("2 wants", "gamma", True, "position bias γ (base)"),
         "wst": ("7 sure", "cycles", False, "WST violations"),
         "mst": ("triads", "mst", False, "MST violations"),
         "sst": ("triads", "sst", False, "SST violations")}


# ------------------------------------------------------------------ the numbers
def scores():
    """One row per (domain, model, contract, score), the contracts that all the models of the domain ran; and the table of the means."""
    rows = []
    for d, ms in HAS.items():
        N = {m: pd.read_csv(f"reports/{d}/{m}/numbers.csv") for m in ms}
        ran = set.intersection(*[set(t[t.section == "7 compliance"].contract) for t in N.values()]) - {"all contracts"}
        for m, t in N.items():
            for s, (sec, metric, turn, _) in SCORES.items():
                x = t[(t.section == sec) & (t.metric == metric) & t.contract.isin(ran)].dropna(subset="value")
                rows += [dict(domain=d, model=m, contract=c, score=s, value=1 - v if turn else v) for c, v in zip(x.contract, x.value)]
            for s, (sec, metric, base, _) in EXTRA.items():
                x = t[(t.section == sec) & (t.metric == metric) & t.contract.isin({"none"} if base else ran)]
                assert len(x) == (1 if base else len(ran)) and x.value.notna().all(), (d, m, s)
                rows += [dict(domain=d, model=m, contract=c, score=s, value=v) for c, v in zip(x.contract, x.value)]
            # the same contracts as the report -> the same number as the report
            if d != "synthetic_laptops":
                q = pd.DataFrame(rows)
                for s, sec, k in (("compliance", "7 compliance", "full"), ("internal", "8 consistency", "consistency"), ("external", "8 external consistency", "consistency")):
                    rep = t[(t.section == sec) & (t.contract == "all contracts") & (t.metric == k)].value.item()
                    assert abs(q[(q.domain == d) & (q.model == m) & (q.score == s)].value.mean() - rep) < 1e-9, (d, m, s)
    P = pd.DataFrame(rows)
    return P, P.groupby(["score", "domain", "model"]).value.agg(["mean", "count"]).rename(columns={"mean": "value", "count": "contracts"}).reset_index()


def shares(T):
    out = []
    for s in SCORES:
        X = T[(T.score == s) & T.model.isin(BIG3)].pivot(index="domain", columns="model", values="value")
        for left in [None, *X.index]:                                      # None = all the domains; else without this one
            x = X.drop(index=left).values if left else X.values
            total = ((x - x.mean()) ** 2).sum()
            dom, mod = x.shape[1] * ((x.mean(1) - x.mean()) ** 2).sum() / total, x.shape[0] * ((x.mean(0) - x.mean()) ** 2).sum() / total
            out.append(dict(score=s, without=left or "", domain=dom, model=mod, rest=1 - dom - mod))
    return pd.DataFrame(out)


def centred(w, zf, kinds):
    """The weights of a fit with the dropped level back, centred inside every feature."""
    out = []
    for f, kind in kinds.items():
        v = w[zf == f] if kind in ("number", "log") else np.r_[0, w[zf == f]]
        out.append(v if kind in ("number", "log") else v - v.mean())
    return np.concatenate(out)


def flexible(*xs):
    cols = [np.ones(len(xs[0]))]
    for x in xs:
        s = np.abs(x).std() + 1e-9
        cols += [x, np.sign(x), np.tanh(x / s), np.tanh(3 * x / s), (x / s) ** 3]
    return np.column_stack(cols)


def left_over(y, X):
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]


def between_models(d):
    """The agreement with no contract, the free pairs and the shared change of one domain, for every two models."""
    R = {m: load_report(d, m) for m in HAS[d]}
    r0 = R[HAS[d][0]]
    kinds, (Z, zf, _), iu = r0.data.features, grum.encode(r0.ITEMS, r0.data.features), np.triu_indices(r0.NI, 1)
    zf, eye = np.array(zf), np.eye(r0.NI)[:, 1:]
    D = {m: {c: run["D"][iu] for c, run in r.R.items()} for m, r in R.items()}
    ran = [c for c in r0.R if c != "none" and all(c in D[m] for m in D)]
    W, U = {}, {}
    for m in D:
        ok = np.isfinite(D[m]["none"])
        one = [(np.zeros(1), iu[0][ok], iu[1][ok], D[m]["none"][ok])]
        W[m], U[m] = centred(grum.fit(Z, one)[0], zf, kinds), eye @ grum.fit(eye, one)[0]
    corr = lambda a, b: np.corrcoef(a, b)[0, 1]
    agree, free, change = [], [], []
    for a, b in itertools.combinations(D, 2):
        x, y = D[a]["none"], D[b]["none"]
        ok = np.isfinite(x) & np.isfinite(y)
        agree.append(dict(domain=d, a=a, b=b, pairs=ok.sum(), data=corr(x[ok], y[ok]), learned=corr(W[a], W[b]), learned_items=corr(U[a], U[b]),
                          same_winner=(np.sign(x[ok]) == np.sign(y[ok])).mean()))
    side = {}
    for c in ran:
        g = np.asarray(meets(r0, r0.R[c]["con"]))
        side[c] = {"one meets it": g[iu[0]] != g[iu[1]], "both meet it": g[iu[0]] & g[iu[1]], "none meets it": ~g[iu[0]] & ~g[iu[1]]}
    fin = {c: np.all([np.isfinite(D[m][k]) for m in D for k in ("none", c)], 0) for c in ran}
    for c in ran:
        others = [k for k in ran if not set(r0.R[k]["con"].items()) & set(r0.R[c]["con"].items())]
        for s, q in side[c].items():
            q = q & fin[c]
            if q.sum() < MIN_PAIRS:
                continue
            for a, b in itertools.combinations(D, 2):
                key = dict(domain=d, a=a, b=b, contract=c, side=s, pairs=q.sum())
                free.append(dict(**key, before=(np.sign(D[a]["none"][q]) == np.sign(D[b]["none"][q])).mean(), after=(np.sign(D[a][c][q]) == np.sign(D[b][c][q])).mean()))
                if s == "one meets it":
                    continue
                X = flexible(D[a]["none"][q], D[b]["none"][q])
                change.append(dict(**key, other="", r=corr(left_over(D[a][c][q], X), left_over(D[b][c][q], X))))
                for k in others:
                    p = q & side[k][s] & fin[k]
                    if p.sum() >= MIN_PAIRS:
                        X = flexible(D[a]["none"][p], D[b]["none"][p])
                        e = left_over(D[a][c][p], X)
                        change.append(dict(**{**key, "pairs": p.sum()}, other=k, r=corr(e, left_over(D[b][k][p], X)), r_same_contract=corr(e, left_over(D[b][c][p], X))))
    wants = []
    for m in D:
        t = pd.read_csv(f"reports/{d}/{m}/numbers.csv")
        t = t[(t.section == "2 wants") & (t.contract == "none")].set_index("metric").value
        rows = []
        for f, kind in kinds.items():
            if kind in ("number", "log"):
                rows.append((f, t[f"range[{f}]"], "high" if t[f"slope[{f}]"] > 0 else "low"))
            else:
                n = r0.ITEMS[f].astype(str).value_counts()
                w = pd.Series({l: t[f"w[{f}={l}]"] for l in n.index if n[l] >= MIN_LEVEL_ITEMS})
                rows.append((f, w.max() - w.min(), w.idxmax()))
        total = sum(v for _, v, _ in rows)
        wants += [dict(domain=d, model=m, feature=f, share=v / total, best=l) for f, v, l in rows]
    return [pd.DataFrame(t) for t in (agree, free, change, wants)]


# ------------------------------------------------------------------ the drawing: tables of coloured cells
INK, INK2, SURF, EMPTY = "#0b0b0b", "#52514e", "#ffffff", "#f1f0ec"
RAMP = matplotlib.colors.LinearSegmentedColormap.from_list("blue", ["#eef5fe", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
plt.rcParams.update({"figure.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "font.size": 9, "pdf.fonttype": 42})
VIOLATION = matplotlib.colors.LinearSegmentedColormap.from_list("orange", ["#fef3ea", "#fbd3b4", "#f3a169", "#de6f2c", "#a8480f"])
SIGNED = matplotlib.colors.LinearSegmentedColormap.from_list("signed", ["#6b3fa0", "#b79ad6", "#f4f3f1", "#7cc4b4", "#13786a"])
NAMES = [*DOMAINS.values()]


def cells(ax, X, lo, hi, text=None, size=9, gap_col=(), gap_row=(), bold_col=(), bold_row=(), ramp=None):
    """One table: X[row, column] as colour from lo to hi, the text inside. A gap is left before the columns / rows of gap_*."""
    ramp = ramp or RAMP
    x = np.arange(X.shape[1]) + 0.18 * np.array([sum(g <= k for g in gap_col) for k in range(X.shape[1])])
    y = np.arange(X.shape[0]) + 0.18 * np.array([sum(g <= k for g in gap_row) for k in range(X.shape[0])])
    for i, j in np.ndindex(*X.shape):
        v = X[i, j]
        if text is not None and text[i][j] is None:
            continue
        z = np.clip((v - lo) / (hi - lo), 0, 1) if np.isfinite(v) else np.nan
        ax.add_patch(plt.Rectangle((x[j] - 0.48, y[i] - 0.47), 0.96, 0.94, facecolor=EMPTY if np.isnan(z) else ramp(z), lw=0))
        if text is not None and np.isfinite(v):
            ax.text(x[j], y[i], text[i][j], ha="center", va="center", fontsize=size, color="white" if z > 0.7 and ramp is not SIGNED or ramp is SIGNED and abs(z - 0.5) > 0.38 else INK,
                    fontweight="bold" if j in bold_col or i in bold_row else "normal", linespacing=0.95)
    ax.set_xlim(x[0] - 0.5, x[-1] + 0.5)
    ax.set_ylim(y[-1] + 0.5, y[0] - 0.5)
    ax.tick_params(length=0, colors=INK2)
    ax.spines[:].set_visible(False)
    return x, y


def pct(v):
    return "" if not np.isfinite(v) else ("100" if v >= 0.9995 else f"{100 * v:.1f}" if v > 0.985 else f"{100 * v:.0f}")


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(f"{OUT}/{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def table(T, s):
    return T[T.score == s].pivot(index="domain", columns="model", values="value").reindex(index=list(DOMAINS), columns=MODELS)


def fig_scores(T):
    """1: domains x models, a panel per score; the last row = mean +- SD over the domains, the last column = the mean of BIG3."""
    whole = lambda v: f"{100 * v:.0f}"
    r2 = lambda v: f"{v:.2f}".lstrip("0")
    one = lambda v: f"{100 * v:.1f}"
    signed = lambda v: f"{v:+.1f}".replace("-", "−")
    # score: lowest and highest colour, the ramp, the text of a cell, of a mean, of an SD. The three rules share one scale
    look = {**{s: (0.5, 1, RAMP, pct, whole, whole) for s in MAIN}, "r2_base": (0.5, 1, RAMP, r2, r2, r2),
            "gamma_base": (-8, 8, SIGNED, signed, signed, lambda v: f"{v:.1f}"), **{s: (0, 0.5, VIOLATION, f, f, f) for s, f in (("wst", one), ("mst", one), ("sst", whole))}}
    fig, axes = plt.subplots(2, 5, figsize=(15.5, 8.0), gridspec_kw=dict(wspace=0.07, hspace=0.42))
    for ax, s in zip(axes.flat, [*MAIN, *EXTRA]):
        lo, hi, ramp, cell, avg, spread = look[s]
        t = table(T, s)
        t["mean"] = t[BIG3].mean(axis=1)
        mean, sd = t.mean(), t.std(ddof=1)
        X = np.vstack([t.values, mean.values])
        X[-1, 3] = np.nan
        txt = [[cell(v) if np.isfinite(v) else "" for v in r] for r in X[:-1]] + [[f"{avg(mean[m])}\n±{spread(sd[m])}" if m != "qwen-32" else None for m in t.columns]]
        x, y = cells(ax, X, lo, hi, txt, gap_col=(4,), gap_row=(5,), bold_col=(4,), bold_row=(5,), ramp=ramp)
        ax.set_xticks(x, [*MODELS, "mean"], rotation=40, ha="right", rotation_mode="anchor")
        ax.set_yticks(y, [*NAMES, "mean ± SD"] if ax in axes[:, 0] else [""] * len(y))
        ax.set_title({**SCORES, **EXTRA}[s][3].replace("\n", ", "), fontsize=11, fontweight="bold")
    save(fig, "1_scores")


def fig_by_domain(T):
    """2: all the models on one domain: scores x models, a panel per domain. Also one file per domain."""
    names = [v[3].replace("\n", ", ") for v in SCORES.values()]

    def panel(ax, d, labels):
        ms = HAS[d]
        X = np.array([[table(T, s).loc[d, m] for m in ms] for s in SCORES])
        X = np.column_stack([X, X[:, :3].mean(1)])
        x, y = cells(ax, X, 0.5, 1, [[pct(v) for v in r] for r in X], gap_col=(len(ms),), gap_row=(2, 6), bold_col=(len(ms),))
        ax.set_xticks(x, [*ms, "mean"], rotation=40, ha="right", rotation_mode="anchor")
        ax.set_yticks(y, names if labels else [""] * len(y))
        ax.set_title(DOMAINS[d], fontsize=11, fontweight="bold")
    fig, axes = plt.subplots(1, 5, figsize=(15.5, 3.9), gridspec_kw=dict(wspace=0.07, width_ratios=[len(HAS[d]) + 1.2 for d in DOMAINS]))
    for ax, d in zip(axes, DOMAINS):
        panel(ax, d, ax is axes[0])
    save(fig, "2_by_domain")
    for d in DOMAINS:
        fig, ax = plt.subplots(figsize=(0.62 * (len(HAS[d]) + 1), 3.9))
        panel(ax, d, True)
        save(fig, f"2_by_domain_{d}")


def fig_shares(S):
    """3: is a score a matter of the domain or of the model."""
    S = S[S.without == ""].set_index("score").sort_values("domain", ascending=False)
    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    colors = {"domain": ("#2a78d6", "white"), "model": ("#eb6834", INK), "rest": ("#dddbd3", INK2)}
    for k, (s, r) in enumerate(S.iterrows()):
        at = 0
        for part, (c, ink) in colors.items():
            ax.barh(k, r[part], left=at, height=0.72, color=c, edgecolor=SURF, lw=2)
            if r[part] > 0.07:
                ax.text(at + r[part] / 2, k, f"{100 * r[part]:.0f}", ha="center", va="center", fontsize=9, color=ink)
            at += r[part]
    ax.set_yticks(range(len(S)), [SCORES[s][3].replace("\n", ", ") for s in S.index])
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xticks([])
    ax.tick_params(length=0, colors=INK2)
    ax.spines[:].set_visible(False)
    fig.legend(handles=[matplotlib.patches.Patch(color=colors[p][0], label=l) for p, l in (("domain", "the domain"), ("model", "the model"), ("rest", "domain x model"))],
               loc="upper center", bbox_to_anchor=(0.55, 0.1), ncol=3, frameon=False, fontsize=9)
    ax.set_title("What explains the spread of a score, %", fontsize=11, fontweight="bold")
    save(fig, "3_domain_or_model")


def fig_agreement(A):
    """4: how alike two models are with no contract: the data and the learned weights. The last column = the mean over the domains
    that the pair has; the two mean rows = over the pairs without qwen-32, and over all the pairs that have the domain. Corner = the mean of the cells."""
    pairs = [*itertools.combinations(MODELS, 2)]
    pairs = [p for p in pairs if "qwen-32" not in p] + [p for p in pairs if "qwen-32" in p]
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.0), gridspec_kw=dict(wspace=0.06))
    for ax, col, title in zip(axes, ("data", "learned"), ("the choices (D)", "the learned weights (BT-lin)")):
        t = A.set_index(["a", "b", "domain"])[col].unstack().reindex(index=pairs, columns=list(DOMAINS)).values
        row = lambda q: [*np.nanmean(q, 0), np.nanmean(q)]
        t1 = np.column_stack([t, np.nanmean(t, 1)])
        X = np.vstack([t1[:3], row(t[:3]), t1[3:], row(t)])
        x, y = cells(ax, X, 0.65, 1, [[f"{v:.2f}".lstrip("0") for v in r] for r in X], gap_col=(5,), gap_row=(3, 4, 7), bold_col=(5,), bold_row=(3, 7))
        ax.set_xticks(x, [*NAMES, "mean"], rotation=30, ha="right", rotation_mode="anchor")
        lab = [f"{a}  ~  {b}" for a, b in pairs]
        ax.set_yticks(y, [*lab[:3], "mean without qwen-32", *lab[3:], "mean of all pairs"] if ax is axes[0] else [""] * len(y))
        ax.set_title(title, fontsize=11, fontweight="bold")
    save(fig, "4_agreement")


def fig_free(F):
    """5: the same winner in two models, before and under the contract, by what the contract says about the pair."""
    g = F[F.a.isin(BIG3) & F.b.isin(BIG3)].groupby(["side", "domain", "a", "b"])[["before", "after"]].mean().groupby(["side", "domain"]).mean()
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.1), gridspec_kw=dict(wspace=0.1))
    for ax, s, title in zip(axes, ("one meets it", "both meet it", "none meets it"), ("one item\nmeets the contract", "both items\nmeet it", "no item\nmeets it")):
        X = g.loc[s].reindex(list(DOMAINS)).values
        X = np.vstack([X, X.mean(0)])
        x, y = cells(ax, X, 0.7, 1, [[pct(v) for v in r] for r in X], gap_row=(5,), bold_row=(5,))
        ax.set_xticks(x, ["no contract", "contract"])
        ax.set_yticks(y, [*NAMES, "mean"] if ax is axes[0] else [""] * len(y))
        ax.set_title(title, fontsize=10, fontweight="bold")
    save(fig, "5_same_winner")


def fig_change(C):
    """6: do two models change in the same way under a contract; the control = another contract."""
    C = C[C.a.isin(BIG3) & C.b.isin(BIG3)]
    fig, axes = plt.subplots(1, 2, figsize=(5.8, 3.1), gridspec_kw=dict(wspace=0.08))
    for ax, s, title in zip(axes, ("both meet it", "none meets it"), ("both items\nmeet the contract", "no item\nmeets it")):
        c = C[C.side == s]
        X = pd.DataFrame({k: q.groupby(["domain", "a", "b"]).r.mean().groupby("domain").mean() for k, q in (("same", c[c.other == ""]), ("other", c[c.other != ""]))}).reindex(list(DOMAINS)).values
        X = np.vstack([X, np.nanmean(X, 0)])
        x, y = cells(ax, X, 0, 1, [[f"{v + 0:.2f}".replace("0.", ".").replace("-", "−").replace("−.00", ".00") for v in r] for r in X], gap_row=(5,), bold_row=(5,))
        ax.set_xticks(x, ["same\ncontract", "another\ncontract"])
        ax.set_yticks(y, [*NAMES, "mean"] if ax is axes[0] else [""] * len(y))
        ax.set_title(title, fontsize=10, fontweight="bold")
    save(fig, "6_shared_change")


def fig_contracts(P, s, name):
    """7: contracts x models: a row = a contract, sorted by its mean."""
    level = lambda q: f"no {q.split('=')[0].replace('_', ' ')}" if q.split("=")[1] == "none" else q.split("=")[1].replace("private first owner", "first owner")
    fig, axes = plt.subplots(1, 9, figsize=(17, 6.2), gridspec_kw=dict(wspace=0, width_ratios=[1.2, 1.25, 1, 1.95, 1, 1.5, 1.2, 2.75, 1.2]))
    for ax in axes[1::2]:
        ax.set_visible(False)                                               # the room of the labels of the next table
    for ax, d in zip(axes[::2], DOMAINS):
        t = P[(P.score == s) & (P.domain == d)].pivot(index="contract", columns="model", values="value")[HAS[d]]
        t = t.loc[t[BIG3].mean(axis=1).sort_values(ascending=False).index]
        x, y = cells(ax, t.values, 0.3, 1)
        ax.set_xticks(x, t.columns, rotation=40, ha="right", rotation_mode="anchor")
        ax.set_yticks(y, [" + ".join(level(q) for q in c.split("+")) for c in t.index], fontsize=6.5)
        ax.set_title(DOMAINS[d], fontsize=11, fontweight="bold")
    bar = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(30, 100), RAMP), ax=axes, orientation="horizontal", fraction=0.025, pad=0.13, aspect=40)
    bar.set_label(f"{SCORES[s][3].split(chr(10))[1]} consistency, %", color=INK2)
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0, colors=INK2)
    save(fig, name)


def fig_wants(V):
    """8: with no contract: the colour = how much a feature weighs, the text = its best level."""
    n = {d: V[V.domain == d].feature.nunique() for d in DOMAINS}
    fig, axes = plt.subplots(5, 1, figsize=(7.6, 8.6), gridspec_kw=dict(height_ratios=[*n.values()], hspace=0.28))
    for ax, d in zip(axes, DOMAINS):
        v = V[V.domain == d]
        X = v.pivot(index="feature", columns="model", values="share").reindex(columns=MODELS)
        X = X.loc[X[BIG3].mean(axis=1).sort_values(ascending=False).index]
        B = v.pivot(index="feature", columns="model", values="best").reindex(index=X.index, columns=MODELS)
        x, y = cells(ax, X.values, 0, 0.8, [[str(b) for b in r] for r in B.values], size=8)
        ax.set_yticks(y, [f.replace("_", " ") for f in X.index])
        ax.set_xticks(x, MODELS if ax is axes[0] else [""] * 4)
        ax.xaxis.tick_top()
        ax.text(-0.36, 0.5, DOMAINS[d], transform=ax.transAxes, fontsize=10, fontweight="bold", ha="center", va="center")
    bar = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(0, 80), RAMP), ax=axes, orientation="horizontal", fraction=0.014, pad=0.03, aspect=45)
    bar.set_label("weight of the feature, % of all the features", color=INK2)
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0, colors=INK2)
    save(fig, "8_wants")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    P, T = scores()
    S = shares(T)
    with Pool(5) as pool:
        A, F, C, V = (pd.concat(t, ignore_index=True) for t in zip(*pool.map(between_models, DOMAINS)))
    for name, t in dict(scores_per_contract=P, scores=T, shares=S, agreement=A, same_winner=F, shared_change=C, wants=V).items():
        t.to_csv(f"{OUT}/{name}.csv", index=False)
    fig_scores(T)
    fig_by_domain(T)
    fig_shares(S)
    fig_agreement(A)
    fig_free(F)
    fig_change(C)
    fig_contracts(P, "internal", "7_contracts_internal")
    fig_contracts(P, "external", "7_contracts_external")
    fig_wants(V)
    print("wrote", OUT, sorted(f for f in os.listdir(OUT) if f.endswith(("png", "csv"))))
