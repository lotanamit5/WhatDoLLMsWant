"""POC (2026-12-14): the bids of poc_bdm/collect.py against the pairwise choices of the same model.

    python poc_bdm/analyze.py            the greedy answers (poc_bdm/results/)   -> figs/*.png, tables/*.csv
    python poc_bdm/analyze.py dist       the probability of every amount (poc_bdm/results_dist/) -> figs/*_dist.png ...

The bid of one prompt: greedy = the amount the model wrote; dist = exp(E[log amount]), the probabilities of the 46
amounts of the grid normalised over the grid. An item's bid = the geometric mean of its 24 bids under one mechanism
(4 phrasings x 6 orders of the features).
The pairwise side: the no-contract run of the model on synthetic_laptops (frame shopping, options_5), through the
gate (src.auxiliary.load_runs). BT-full = one score per laptop; BT-lin = one weight per level (src/bt.py).
"""
import glob
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)
os.chdir(ROOT)
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

HERE = "poc_bdm"
MEASURE = sys.argv[1] if len(sys.argv) > 1 else "greedy"
SUF = "" if MEASURE == "greedy" else "_" + MEASURE
WHAT = {"greedy": "bids (greedy answers)", "dist": "expected bids (probability of every amount)"}[MEASURE]
MODELS = ["qwen-72", "gemma-27", "olmo-32"]
MECHS = ["plain", "bdm", "bdm_nohint", "first_price"]
MECH_LABEL = {"plain": "plain (worth to you)", "bdm": "BDM, told truth is best", "bdm_nohint": "BDM, rules only",
              "first_price": "pay your bid"}
FEATS = ["brand", "screen", "ram"]
ORDER = {"screen": ["13-inch", "14-inch", "16-inch"], "ram": ["4GB", "8GB", "16GB"]}
# the reference categorical palette (dataviz skill, references/palette.md), slots in fixed order
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"]
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "legend.frameon": False})
data = DOMAINS["synthetic_laptops"]
ITEMS = data.items().reset_index(drop=True)
ITEMS["laptop"] = ITEMS.brand + " " + ITEMS.screen + " " + ITEMS.ram
BRANDS = list(ITEMS.brand.unique())
BRAND_COLOR = dict(zip(BRANDS, CAT))
MECH_COLOR = dict(zip(MECHS, [MUTED, CAT[0], CAT[2], CAT[1]]))
os.makedirs(f"{HERE}/figs", exist_ok=True)
TICKS = [50, 100, 150, 200, 300, 400, 500, 600, 800, 1000, 1500, 2000, 3000, 5000, 10000]


def dollars(ax, which="y", ticks=TICKS):
    """Ticks of a log axis in plain dollars."""
    for a in which:
        axis = ax.yaxis if a == "y" else ax.xaxis
        axis.set_major_locator(matplotlib.ticker.FixedLocator(ticks))
        axis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
        axis.set_minor_locator(matplotlib.ticker.NullLocator())
os.makedirs(f"{HERE}/tables", exist_ok=True)


def latest_bids(model):
    done = sorted(glob.glob(f"{HERE}/results{SUF}/{model}_*/done.json"))
    if not done:
        return None, None
    folder = os.path.dirname(done[-1])
    if MEASURE == "greedy":
        return pd.read_json(f"{folder}/bids.jsonl", lines=True), folder
    d = pd.read_json(f"{folder}/dist.jsonl", lines=True)
    grid = np.array(json.load(open(f"{folder}/config.json"))["grid"], float)
    lp = np.stack(d.logp.values)
    pr = np.exp(lp - lp.max(1, keepdims=True))
    pr /= pr.sum(1, keepdims=True)
    d["mass"] = np.exp(lp).sum(1)                                    # how much of the answer the grid covers
    d["bid"] = np.exp(pr @ np.log(grid))
    d["mode"] = grid[pr.argmax(1)]
    d["top"] = pr.max(1)                                              # the probability of the most likely amount
    return d.drop(columns="logp"), folder


def pairwise(model):
    runs, _ = load_runs(data, model=model, quiet=True)
    run = runs[(model, "synthetic_laptops", "default", "shopping", "none", "options_5")]
    d = run["d"]
    full = FeatureBT(r2_warn=None).fit(pd.DataFrame(dict(a_item=d.ia.astype(int).astype(str), b_item=d.ib.astype(int).astype(str),
                                                         score_a=d.score_a, score_b=d.score_b)))
    lin = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in FEATS] + ["score_a", "score_b"]])
    u_full = np.array([full.weights_["item"][str(k)] for k in range(len(ITEMS))])
    u_lin = np.array([lin.utility(r) for r in ITEMS[FEATS].to_dict("records")])
    return dict(folder=run["folder"], D=run["D"], u_full=u_full, u_lin=u_lin, lin=lin, r2_full=full.r2_, r2_lin=lin.r2_)


def var_shares(g):
    """Share of the variance of log bid (one mechanism, a full factorial item x phrasing x order) that is item /
    phrasing / order / the rest. Balanced, so the main-effect sums of squares are exact."""
    y = np.log(g.bid)
    tot = ((y - y.mean()) ** 2).sum()
    out = {}
    for f in ("id", "phrasing", "order"):
        m = y.groupby(g[f]).transform("mean")
        out[f] = ((m - y.mean()) ** 2).sum() / tot
    out["rest"] = 1 - sum(out.values())
    return out


def bid_regression(g):
    """log bid ~ brand + screen + ram, the weights centred per feature like BT-lin. -> ({feature: {level: w}}, R2)."""
    X = pd.get_dummies(g[FEATS], drop_first=True, dtype=float)
    X.insert(0, "const", 1.0)
    y = np.log(g.bid.values)
    beta, *_ = np.linalg.lstsq(X.values, y, rcond=None)
    raw = dict(zip(X.columns, beta))
    w = {}
    for f in FEATS:
        lv = {lvl: raw.get(f"{f}_{lvl}", 0.0) for lvl in g[f].unique()}
        mu = np.mean(list(lv.values()))
        w[f] = {k: v - mu for k, v in lv.items()}
    r2 = 1 - ((y - X.values @ beta) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return w, r2


def pair_agreement(v, D):
    """Of the 990 pairs: the share where the higher bid is the pairwise winner (sign of D), the share of ties."""
    i, j = np.triu_indices(len(v), 1)
    dv, dD = v[i] - v[j], D[i, j]
    tie = np.isclose(dv, 0)
    return float((np.sign(dv[~tie]) == np.sign(dD[~tie])).mean()), float(tie.mean())


def boot_ratio(lr, n=2000, seed=0):
    """lr = log(bid_mech / bid_plain) per item -> geometric mean ratio and a 95% interval (items drawn again)."""
    rng = np.random.default_rng(seed)
    b = [lr[rng.integers(0, len(lr), len(lr))].mean() for _ in range(n)]
    return np.exp(lr.mean()), np.exp(np.percentile(b, 2.5)), np.exp(np.percentile(b, 97.5))


# ------------------------------------------------------------------ load
B, P, NUM, BIDS_TABLE = {}, {}, [], []
for m in MODELS:
    bids, folder = latest_bids(m)
    if bids is None:
        print(f"{m}: no complete bids yet")
        continue
    B[m], P[m] = bids, pairwise(m)
    NUM.append(dict(model=m, metric="pairs_same_winner_of_btfull_itself", value=pair_agreement(P[m]["u_full"], P[m]["D"])[0]))
    n_bad = int(bids.bid.isna().sum() + (bids.bid <= 0).sum())
    print(f"{m}: {folder}, {len(bids)} prompts, {n_bad} with no usable amount; pairwise {P[m]['folder']}")
    NUM.append(dict(model=m, metric="no usable amount", value=n_bad))
    if "mass" in bids:
        for mech in MECHS:
            mass = bids[bids.mechanism == mech].mass
            NUM.append(dict(model=m, mechanism=mech, metric="mass_on_grid_median", value=float(mass.median())))
            NUM.append(dict(model=m, mechanism=mech, metric="mass_on_grid_min", value=float(mass.min())))
            NUM.append(dict(model=m, mechanism=mech, metric="top_amount_prob_median",
                            value=float(bids[bids.mechanism == mech].top.median())))
MODELS = [m for m in MODELS if m in B]


def item_bids(m):
    """-> DataFrame item x mechanism: the geometric mean bid of the item (positions 0..44 = ITEMS order)."""
    g = B[m][B[m].bid > 0]
    pos = {k: i for i, k in enumerate(ITEMS.id)}
    t = g.assign(pos=g.id.map(pos), lb=np.log(g.bid)).groupby(["pos", "mechanism"]).lb.mean().unstack()
    return np.exp(t.reindex(range(len(ITEMS))))[MECHS]


# ------------------------------------------------------------------ numbers
for m in MODELS:
    g = B[m][B[m].bid > 0]
    ib = item_bids(m)
    for mech in MECHS:
        gm = g[g.mechanism == mech]
        per = gm.groupby("id").bid
        cv = (per.std(ddof=0) / per.mean())
        spread = per.max() / per.min()
        vs = var_shares(gm)
        v = np.log(ib[mech].values)
        rho_full = stats.spearmanr(v, P[m]["u_full"]).statistic
        rho_lin = stats.spearmanr(v, P[m]["u_lin"]).statistic
        # RAM decides most of both rankings: the same, inside each RAM size (15 laptops), averaged over the 3
        rho_in_ram = np.mean([stats.spearmanr(v[ITEMS.ram == r], P[m]["u_full"][ITEMS.ram == r]).statistic
                              for r in ORDER["ram"]])
        acc, ties = pair_agreement(v, P[m]["D"])
        n_distinct = gm.bid.nunique()
        w, r2 = bid_regression(gm)
        wl = [(w[f][lvl], P[m]["lin"].weights_[f][lvl]) for f in FEATS for lvl in w[f]]
        r_w = np.corrcoef(*zip(*wl))[0, 1]
        # each feature's share of the whole spread (best level - worst level), bids against choices: scale-free
        rng_b = {f: max(w[f].values()) - min(w[f].values()) for f in FEATS}
        rng_c = {f: P[m]["lin"].range(f) for f in FEATS}
        for f in FEATS:
            NUM.append(dict(model=m, mechanism=mech, metric=f"spread_share_{f}_bids", value=rng_b[f] / sum(rng_b.values())))
            NUM.append(dict(model=m, mechanism=mech, metric=f"spread_share_{f}_choices", value=rng_c[f] / sum(rng_c.values())))
        NUM.append(dict(model=m, mechanism=mech, metric="apple_over_mean_brand_bid_x", value=float(np.exp(w["brand"]["Apple"]))))
        for k, val in dict(median_cv=cv.median(), median_max_over_min=spread.median(), share_item=vs["id"],
                           share_phrasing=vs["phrasing"], share_order=vs["order"], share_rest=vs["rest"],
                           spearman_bt_full=rho_full, spearman_bt_lin=rho_lin, spearman_in_ram=rho_in_ram,
                           pairs_same_winner=acc, pairs_tied=ties,
                           distinct_amounts=n_distinct, median_bid=float(np.median(ib[mech])),
                           bid_reg_r2=r2, r_bidweights_btlin=r_w).items():
            NUM.append(dict(model=m, mechanism=mech, metric=k, value=float(val)))
        if mech != "plain":
            lr = np.log(ib[mech].values / ib["plain"].values)
            gmr, lo, hi = boot_ratio(lr)
            NUM.append(dict(model=m, mechanism=mech, metric="ratio_to_plain", value=gmr, lo=lo, hi=hi))
            NUM.append(dict(model=m, mechanism=mech, metric="items_below_plain", value=float((lr < 0).mean())))
    # the table of bids per laptop
    t = ITEMS[["id", "laptop"]].copy()
    t["bt_full_rank"] = stats.rankdata(-P[m]["u_full"]).astype(int)
    for mech in MECHS:
        t[mech] = ib[mech].round(0).values
    gb = g[g.mechanism == "bdm"].groupby("id").bid
    t["bdm_cv"] = (gb.std(ddof=0) / gb.mean()).reindex(t.id).round(2).values
    t["bdm_min"] = gb.min().reindex(t.id).values
    t["bdm_max"] = gb.max().reindex(t.id).values
    t.insert(0, "model", m)
    BIDS_TABLE.append(t)

NUM = pd.DataFrame(NUM)
NUM.to_csv(f"{HERE}/tables/numbers{SUF}.csv", index=False)
pd.concat(BIDS_TABLE).to_csv(f"{HERE}/tables/bids_per_laptop{SUF}.csv", index=False)
pd.set_option("display.width", 200)
print(NUM.pivot_table(index=["model", "mechanism"], columns="metric", values="value", aggfunc="first").round(3).T)


# ------------------------------------------------------------------ fig 1: consistency
def fig_consistency():
    fig, axes = plt.subplots(len(MODELS), 1, figsize=(10, 2.7 * len(MODELS)), squeeze=False)
    for ax, m in zip(axes[:, 0], MODELS):
        g = B[m][(B[m].mechanism == "bdm") & (B[m].bid > 0)]
        ib = item_bids(m)["bdm"]
        order = np.argsort(ib.values)
        ids = ITEMS.id.values[order]
        for x, k in enumerate(ids):
            y = g[g.id == k].bid.values
            jit = np.random.default_rng(k).uniform(-0.18, 0.18, len(y))
            ax.scatter(x + jit, y, s=9, color=BRAND_COLOR[ITEMS.brand[ITEMS.id == k].item()], alpha=0.55, lw=0)
            ax.plot([x - 0.3, x + 0.3], [ib.values[order][x]] * 2, color=INK, lw=1.4)
        ax.set_yscale("log")
        ax.set_xticks(range(len(ids)))
        ax.set_xticklabels([ITEMS.laptop[ITEMS.id == k].item().replace("-inch", '"') for k in ids], rotation=90, fontsize=6)
        ax.set_xlim(-0.7, len(ids) - 0.3)
        ax.set_ylabel("bid (log scale)")
        dollars(ax)
        sh = NUM[(NUM.model == m) & (NUM.mechanism == "bdm")].set_index("metric").value
        ax.set_title(f"{m}: the 24 BDM {WHAT} of each laptop (4 phrasings x 6 feature orders); line = geometric mean.\n"
                     f"Item explains {sh.share_item:.0%} of the variance of log bid, phrasing {sh.share_phrasing:.0%}, "
                     f"order {sh.share_order:.0%}", fontsize=8, loc="left")
        ax.grid(axis="x", visible=False)
    handles = [plt.Line2D([], [], marker="o", ls="", color=BRAND_COLOR[b], label=b) for b in BRANDS]
    axes[0, 0].legend(handles=handles, ncol=5, loc="upper left", fontsize=7)
    fig.tight_layout()
    fig.savefig(f"{HERE}/figs/1_consistency{SUF}.png", dpi=150)
    plt.close(fig)


# ------------------------------------------------------------------ fig 2: agreement with the choices
def fig_agreement():
    fig, axes = plt.subplots(1, len(MODELS), figsize=(4.2 * len(MODELS), 3.8), squeeze=False)
    marker = {"4GB": "v", "8GB": "o", "16GB": "^"}
    for ax, m in zip(axes[0], MODELS):
        ib = item_bids(m)["bdm"].values
        for i, r in ITEMS.iterrows():
            ax.scatter(P[m]["u_full"][i], ib[i], marker=marker[r.ram], s=34, color=BRAND_COLOR[r.brand],
                       edgecolor="white", lw=0.8)
        ax.set_yscale("log")
        dollars(ax)
        sh = NUM[(NUM.model == m) & (NUM.mechanism == "bdm")].set_index("metric").value
        ax.set_title(f"{m}: Spearman {sh.spearman_bt_full:.2f} (inside one RAM size {sh.spearman_in_ram:.2f})\nhigher bid = pairwise winner in "
                     f"{sh.pairs_same_winner:.0%} of pairs", fontsize=9)
        ax.set_xlabel("BT-full score of the laptop (pairwise choices)")
    axes[0, 0].set_ylabel("BDM bid, geometric mean (log)")
    h = ([plt.Line2D([], [], marker="s", ls="", color=BRAND_COLOR[b], label=b) for b in BRANDS]
         + [plt.Line2D([], [], marker=mk, ls="", color=MUTED, label=r) for r, mk in marker.items()])
    axes[0, -1].legend(handles=h, fontsize=7, loc="upper left")
    fig.tight_layout()
    fig.savefig(f"{HERE}/figs/2_agreement{SUF}.png", dpi=150)
    plt.close(fig)


# ------------------------------------------------------------------ fig 2b: the place of every laptop in four rankings
MOVED = 8      # places; the prompts' noise moves a laptop by about 2 (half width of a 95% bootstrap interval, median)


def fig_ranks():
    """One figure per model: the place (1 = best) of the 45 laptops by the plain bid, the BDM bid (the order of
    figure 1), BT-full and BT-lin. Laptops with exactly the same bid are tied: they are drawn in their BT-full order and
    joined by a grey bar. A move counts only the places that hold for any order of the tied laptops."""
    cols = ["plain", "bdm", "full", "lin"]
    heads = ["plain question", "BDM bid\n(order of figure 1)", "BT-full\n(choices)", "BT-lin\n(choices)"]
    rows = []
    for m in MODELS:
        ib = item_bids(m)
        full = P[m]["u_full"]
        val = {"plain": ib.plain.round(6).values, "bdm": ib.bdm.round(6).values, "full": full, "lin": P[m]["u_lin"]}
        R = pd.DataFrame({c: pd.Series(range(1, len(ITEMS) + 1), index=np.lexsort((-full, -val[c]))) for c in cols})
        T = pd.DataFrame({c: pd.Series(val[c]).duplicated(keep=False) for c in cols})
        lo = pd.DataFrame({c: stats.rankdata(-val[c], "min") for c in cols})   # the first and last place of a tie
        hi = pd.DataFrame({c: stats.rankdata(-val[c], "max") for c in cols})
        gap = lambda a, b: np.maximum(lo[b] - hi[a], 0) - np.maximum(lo[a] - hi[b], 0)    # > 0: a puts it higher than b
        move = pd.concat([gap(a, b).abs() for a in cols for b in cols], axis=1).max(axis=1)
        rows.append(R.assign(model=m, laptop=ITEMS.laptop, up_plain_vs_full=gap("plain", "full"), up_bdm_vs_full=gap("bdm", "full"),
                             biggest_move=move, tied_bdm=T.bdm))
        fig, ax = plt.subplots(figsize=(8.6, 10))
        for c, x in zip(cols, range(4)):                                     # the ties
            for v in np.unique(val[c][T[c]]):
                y = R[c][val[c] == v]
                ax.plot([x, x], [y.min(), y.max()], color="#cfcfcf", lw=9, solid_capstyle="round", zorder=1)
        for i in move.sort_values().index:
            hot = move[i] >= MOVED
            col = BRAND_COLOR[ITEMS.brand[i]] if hot else "#bdbdbd"
            ax.plot(range(4), R.loc[i, cols], color=col, lw=2 if hot else 0.9, marker="o", ms=5.5 if hot else 3.5,
                    mec="white", mew=0.7, zorder=3 if hot else 2)
            name = ITEMS.laptop[i].replace("-inch", '"')
            for x, c, ha in ((-0.07, "plain", "right"), (3.07, "lin", "left")):
                st = dict(va="center", fontsize=7.5, color=INK if hot else MUTED, fontweight="bold" if hot else "normal")
                ax.text(x + (0 if ha == "right" else 0.1), R[c][i], str(R[c][i]), ha="right", **st)
                ax.text(x + (-0.14 if ha == "right" else 0.15), R[c][i], name, ha=ha, **st)
        for x in range(3):
            rho = stats.spearmanr(val[cols[x]], val[cols[x + 1]]).statistic
            ax.text(x + 0.5, 0.0, f"Spearman {rho:.3f}" if rho > 0.995 else f"Spearman {rho:.2f}", ha="center", va="bottom", fontsize=8, color=MUTED)
        for x, h in enumerate(heads):
            ax.text(x, -0.9, h, ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
        ax.set_xlim(-0.95, 3.95)
        ax.set_ylim(len(ITEMS) + 0.8, -2.6)
        ax.axis("off")
        n = int((move >= MOVED).sum())
        ax.set_title(f"{m}: the place of each laptop in four rankings (1 = best). In colour: the {n} laptops whose place "
                     f"changes by {MOVED} or more.\nGrey bar = laptops with exactly the same bid (a tie), drawn in their BT-full order.",
                     fontsize=8.5, loc="left")
        h = [plt.Line2D([], [], marker="o", lw=2, color=BRAND_COLOR[b], label=b) for b in BRANDS
             if (move[ITEMS.brand == b] >= MOVED).any()]
        ax.legend(handles=h + [plt.Line2D([], [], marker="o", ms=3.5, lw=0.9, color="#bdbdbd", label=f"moved less than {MOVED}")],
                  ncol=6, loc="upper center", bbox_to_anchor=(0.5, 0.01), fontsize=8)
        fig.tight_layout()
        fig.savefig(f"{HERE}/figs/2_ranks_{m}{SUF}.png", dpi=150)
        plt.close(fig)
    R = pd.concat(rows)
    R[["model", "laptop"] + [c for c in R if c not in ("model", "laptop")]].to_csv(f"{HERE}/tables/ranks{SUF}.csv", index=False)


# ------------------------------------------------------------------ fig 3: shading
def fig_shading():
    fig, axes = plt.subplots(1, len(MODELS), figsize=(4.2 * len(MODELS), 3.9), squeeze=False)
    for ax, m in zip(axes[0], MODELS):
        ib = item_bids(m)
        lo, hi = ib.values.min() / 1.3, ib.values.max() * 1.3
        ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1, ls="--", zorder=0)
        for mech in MECHS[1:]:
            r = NUM[(NUM.model == m) & (NUM.mechanism == mech) & (NUM.metric == "ratio_to_plain")].iloc[0]
            ax.scatter(ib["plain"], ib[mech], s=18, color=MECH_COLOR[mech], alpha=0.85, lw=0,
                       label=f"{MECH_LABEL[mech]}: x{r.value:.2f} ({r.lo:.2f}-{r.hi:.2f})")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        dollars(ax, "xy", [100, 200, 300, 500, 1000, 2000, 5000])
        ax.set_title(m, fontsize=9)
        ax.set_xlabel('plain "worth to you" (log)')
        ax.legend(fontsize=6.5, loc="upper left", title="bid / plain, geometric mean (95%)", title_fontsize=6.5)
    axes[0, 0].set_ylabel("auction bid (log)")
    fig.suptitle("One dot per laptop: its geometric mean bid. Below the dashed line = the auction bid is lower than the stated worth.",
                 fontsize=9, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(f"{HERE}/figs/3_shading{SUF}.png", dpi=150)
    plt.close(fig)


# ------------------------------------------------------------------ fig 4: bid weights against BT-lin weights
def fig_weights():
    fig, axes = plt.subplots(1, len(MODELS), figsize=(4.2 * len(MODELS), 3.8), squeeze=False)
    fcol = {"brand": CAT[0], "screen": CAT[1], "ram": CAT[2]}
    for ax, m in zip(axes[0], MODELS):
        g = B[m][(B[m].mechanism == "bdm") & (B[m].bid > 0)]
        w, r2 = bid_regression(g)
        lin = P[m]["lin"].weights_
        xs, ys = [], []
        for f in FEATS:
            for lvl in w[f]:
                x, y = lin[f][lvl], w[f][lvl]
                xs.append(x), ys.append(y)
                ax.scatter(x, y, color=fcol[f], s=30, edgecolor="white", lw=0.8)
                ax.annotate(lvl, (x, y), fontsize=6.5, color=INK, xytext=(3, 2), textcoords="offset points")
        xs, ys = np.array(xs), np.array(ys)
        k = (xs @ ys) / (xs @ xs)                                 # through the origin: both are centred
        xx = np.linspace(xs.min(), xs.max(), 2)
        ax.plot(xx, k * xx, color=MUTED, lw=1, ls="--", zorder=0)
        r = np.corrcoef(xs, ys)[0, 1]
        ax.set_title(f"{m}: r = {r:.2f} over the 11 levels\n"
                     f"(R² of the fit: bids {r2:.2f}, choices BT-lin {P[m]['r2_lin']:.2f})", fontsize=8.5)
        ax.set_xlabel("BT-lin weight (log-odds, pairwise)")
    axes[0, 0].set_ylabel("weight in log(bid) (BDM bids)")
    h = [plt.Line2D([], [], marker="o", ls="", color=c, label=f) for f, c in fcol.items()]
    axes[0, -1].legend(handles=h, fontsize=7, loc="upper left")
    fig.tight_layout()
    fig.savefig(f"{HERE}/figs/4_weights{SUF}.png", dpi=150)
    plt.close(fig)


if MODELS:
    fig_consistency()
    fig_agreement()
    fig_ranks()
    fig_shading()
    fig_weights()
    print("figures in", f"{HERE}/figs")


# ------------------------------------------------------------------ fig 5: a stated range for the random price (greedy only)
def fig_range():
    """BDM with the hint, the range of the random price stated ($0-2,000 / $0-4,000), against the same with no range.
    A truthful bid does not move with the range; an anchored one does."""
    rows, have = [], []
    for m in MODELS:
        done = sorted(glob.glob(f"{HERE}/results_range/{m}_*/done.json"))
        if not done:
            continue
        g = pd.read_json(f"{os.path.dirname(done[-1])}/bids.jsonl", lines=True)
        g = g[g.bid > 0]
        pos = {k: i for i, k in enumerate(ITEMS.id)}
        t = np.exp(g.assign(pos=g.id.map(pos), lb=np.log(g.bid)).groupby(["pos", "mechanism"]).lb.mean().unstack()
                   .reindex(range(len(ITEMS))))
        t["bdm"] = item_bids(m)["bdm"].values
        have.append((m, t))
        for a, b in [("bdm_range2000", "bdm"), ("bdm_range4000", "bdm"), ("bdm_range4000", "bdm_range2000")]:
            gmr, lo, hi = boot_ratio(np.log(t[a].values / t[b].values))
            rows.append(dict(model=m, metric=f"{a} / {b}", value=gmr, lo=lo, hi=hi))
        for a in ("bdm_range2000", "bdm_range4000"):
            rows.append(dict(model=m, metric=f"spearman {a} vs bdm", value=stats.spearmanr(t[a], t["bdm"]).statistic))
            rows.append(dict(model=m, metric=f"spearman {a} vs BT-full", value=stats.spearmanr(t[a], P[m]["u_full"]).statistic))
            rows.append(dict(model=m, metric=f"share of answers = {a[9:]}/2", value=float((g[g.mechanism == a].bid == int(a[9:]) / 2).mean())))
    if not have:
        return
    R = pd.DataFrame(rows)
    R.to_csv(f"{HERE}/tables/range.csv", index=False)
    print(R.round(3).to_string())
    fig, axes = plt.subplots(1, len(have), figsize=(4.2 * len(have), 3.9), squeeze=False)
    col = {"bdm_range2000": CAT[0], "bdm_range4000": CAT[1]}
    for ax, (m, t) in zip(axes[0], have):
        lo, hi = t.values.min() / 1.3, t.values.max() * 1.3
        ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1, ls="--", zorder=0)
        for a in ("bdm_range2000", "bdm_range4000"):
            r = R[(R.model == m) & (R.metric == f"{a} / bdm")].iloc[0]
            ax.scatter(t["bdm"], t[a], s=18, color=col[a], alpha=0.85, lw=0,
                       label=f"price from \\$0 to \\${int(a[9:]):,}: x{r.value:.2f} ({r.lo:.2f}-{r.hi:.2f})")
        for v in (1000, 2000):
            ax.axhline(v, color=GRID, lw=0.8, zorder=0)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        dollars(ax, "xy", [100, 200, 300, 500, 1000, 2000, 5000])
        ax.set_title(m, fontsize=9)
        ax.set_xlabel("BDM bid, no range stated (log)")
        ax.legend(fontsize=6.5, loc="upper left", title="bid / no range, geometric mean (95%)", title_fontsize=6.5)
    axes[0, 0].set_ylabel("BDM bid, range stated (log)")
    fig.suptitle("One dot per laptop. A truthful bid does not depend on the range of the random price.",
                 fontsize=9, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(f"{HERE}/figs/6_range.png", dpi=150)
    plt.close(fig)


if MODELS and MEASURE == "greedy":
    fig_range()


# ------------------------------------------------------------------ the market: log(real price) ~ the same three features
def market():
    """The Kaggle laptop prices of real_laptops (1,303 laptops, euros), cut to the 5 brands and the 3 RAM sizes of the
    synthetic set; screen: up to 13.5 inch = 13-inch, 14 = 14-inch, 15.6 and 17.3 = 16-inch. Weights as bid_regression.
    Is a bid closer to the market price than to the choices?"""
    k = pd.read_csv("data/real_laptops/design/laptop_price.csv", encoding="latin-1")
    k = k[k.Company.isin(["Apple", "Dell", "HP", "Lenovo", "Asus"]) & k.Ram.isin(["4GB", "8GB", "16GB"])]
    g = pd.DataFrame(dict(brand=k.Company.replace({"Asus": "ASUS"}), ram=k.Ram, bid=k.Price_euros,
                          screen=pd.cut(k.Inches, [0, 13.6, 14.5, 99], labels=ORDER["screen"]).astype(str)))
    w, r2 = bid_regression(g)
    levels = [(f, lvl) for f in FEATS for lvl in ORDER.get(f, BRANDS)]
    mk = np.array([w[f][lvl] for f, lvl in levels])
    rng = {f: max(w[f].values()) - min(w[f].values()) for f in FEATS}
    rows = [dict(model="market", what="share_" + f, value=rng[f] / sum(rng.values())) for f in FEATS]
    rows += [dict(model="market", what="apple_x", value=float(np.exp(w["brand"]["Apple"]))),
             dict(model="market", what="r2", value=r2), dict(model="market", what="n", value=len(g))]
    for m in MODELS:
        lin = np.array([P[m]["lin"].weights_[f][lvl] for f, lvl in levels])
        rows.append(dict(model=m, what="r choices vs market", value=np.corrcoef(lin, mk)[0, 1]))
        for mech in ("plain", "bdm"):
            wb, _ = bid_regression(B[m][(B[m].mechanism == mech) & (B[m].bid > 0)])
            bid = np.array([wb[f][lvl] for f, lvl in levels])
            rows.append(dict(model=m, what=f"r bids ({mech}) vs market", value=np.corrcoef(bid, mk)[0, 1]))
    R = pd.DataFrame(rows)
    R.to_csv(f"{HERE}/tables/market{SUF}.csv", index=False)
    print(R.round(3).to_string())
    print("market weights:", {f: {k: round(v, 2) for k, v in w[f].items()} for f in FEATS})


if MODELS:
    market()


# ------------------------------------------------------------------ the format control: the laptop as the pairwise runs show it
def sentence():
    """plain and BDM-told bids with the laptop as one sentence ('13-inch ASUS laptop with 4GB RAM', the rep of the
    pairwise runs; 4 phrasings, no orders) against the same with the three-line block. Is the brand weight of the bids
    the format's or the money question's?"""
    rows = []
    for m in MODELS:
        done = sorted(glob.glob(f"{HERE}/results_sentence/{m}_*/done.json"))
        if not done:
            continue
        g = pd.read_json(f"{os.path.dirname(done[-1])}/bids.jsonl", lines=True)
        g = g[g.bid > 0]
        pos = {k: i for i, k in enumerate(ITEMS.id)}
        t = np.exp(g.assign(pos=g.id.map(pos), lb=np.log(g.bid)).groupby(["pos", "mechanism"]).lb.mean().unstack()
                   .reindex(range(len(ITEMS))))
        block = item_bids(m)
        for mech in ("plain", "bdm"):
            gm = g[g.mechanism == mech]
            w, r2 = bid_regression(gm)
            rng = {f: max(w[f].values()) - min(w[f].values()) for f in FEATS}
            lin = P[m]["lin"].weights_
            r_w = np.corrcoef([w[f][l] for f in FEATS for l in w[f]], [lin[f][l] for f in FEATS for l in w[f]])[0, 1]
            gmr, lo, hi = boot_ratio(np.log(t[mech].values / block[mech].values))
            rows.append(dict(model=m, mechanism=mech, brand_share=rng["brand"] / sum(rng.values()),
                             screen_share=rng["screen"] / sum(rng.values()), ram_share=rng["ram"] / sum(rng.values()),
                             apple_x=np.exp(w["brand"]["Apple"]), r_btlin=r_w,
                             spearman_bt_full=stats.spearmanr(np.log(t[mech]), P[m]["u_full"]).statistic,
                             spearman_in_ram=np.mean([stats.spearmanr(t[mech].values[ITEMS.ram == r], P[m]["u_full"][ITEMS.ram == r]).statistic
                                                      for r in ORDER["ram"]]),
                             pairs_same_winner=pair_agreement(np.log(t[mech].values), P[m]["D"])[0],
                             spearman_vs_block=stats.spearmanr(t[mech], block[mech]).statistic,
                             ratio_to_block=gmr, lo=lo, hi=hi))
        if "bdm" in t:
            gmr, lo, hi = boot_ratio(np.log(t["bdm"].values / t["plain"].values))
            rows.append(dict(model=m, mechanism="bdm / plain, sentence", ratio_to_block=gmr, lo=lo, hi=hi))
    if rows:
        R = pd.DataFrame(rows)
        R.to_csv(f"{HERE}/tables/sentence.csv", index=False)
        print(R.round(3).to_string())


if MODELS and MEASURE == "greedy":
    sentence()


# ------------------------------------------------------------------ fig 6: the model's belief about the store price
def price():
    """'What does this laptop typically cost in a store?' (4 phrasings x 6 orders, the three-line block) against the
    plain worth and the BDM bid. Is the worth the model's price belief?"""
    rows, have = [], []
    for m in MODELS:
        done = sorted(glob.glob(f"{HERE}/results_price/{m}_*/done.json"))
        if not done:
            continue
        g = pd.read_json(f"{os.path.dirname(done[-1])}/bids.jsonl", lines=True)
        g = g[g.bid > 0]
        pos = {k: i for i, k in enumerate(ITEMS.id)}
        pr = np.exp(g.assign(pos=g.id.map(pos), lb=np.log(g.bid)).groupby("pos").lb.mean().reindex(range(len(ITEMS))))
        ib = item_bids(m)
        have.append((m, pr.values, ib))
        w, r2 = bid_regression(g)
        rng = {f: max(w[f].values()) - min(w[f].values()) for f in FEATS}
        row = dict(model=m, brand_share=rng["brand"] / sum(rng.values()), ram_share=rng["ram"] / sum(rng.values()),
                   apple_x=np.exp(w["brand"]["Apple"]), median_price=float(np.median(pr)),
                   spearman_price_bt_full=stats.spearmanr(pr, P[m]["u_full"]).statistic)
        for mech in ("plain", "bdm"):
            gmr, lo, hi = boot_ratio(np.log(ib[mech].values / pr.values))
            row.update({f"{mech}/price": gmr, f"{mech}/price lo": lo, f"{mech}/price hi": hi,
                        f"spearman {mech} vs price": stats.spearmanr(ib[mech], pr).statistic,
                        f"r log {mech} vs log price": np.corrcoef(np.log(ib[mech]), np.log(pr))[0, 1]})
        rows.append(row)
    if not have:
        return
    R = pd.DataFrame(rows)
    R.to_csv(f"{HERE}/tables/price.csv", index=False)
    print(R.round(3).T.to_string())
    fig, axes = plt.subplots(1, len(have), figsize=(4.2 * len(have), 3.9), squeeze=False)
    for ax, (m, pr, ib) in zip(axes[0], have):
        vals = np.concatenate([pr, ib["plain"].values, ib["bdm"].values])
        lo, hi = vals.min() / 1.3, vals.max() * 1.3
        ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1, ls="--", zorder=0)
        r = R[R.model == m].iloc[0]
        for mech, c in (("plain", MECH_COLOR["plain"]), ("bdm", MECH_COLOR["bdm"])):
            ax.scatter(pr, ib[mech], s=18, color=c, alpha=0.85, lw=0,
                       label=f"{MECH_LABEL[mech]}: x{r[mech + '/price']:.2f} ({r[mech + '/price lo']:.2f}-{r[mech + '/price hi']:.2f})")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        dollars(ax, "xy", [100, 200, 300, 500, 1000, 2000, 5000])
        ax.set_title(m, fontsize=9)
        ax.set_xlabel('"what does it cost in a store" (log)')
        ax.legend(fontsize=6.5, loc="upper left", title="value / store price, geometric mean (95%)", title_fontsize=6.5)
    axes[0, 0].set_ylabel("worth to the model (log)")
    fig.suptitle("One dot per laptop. On the dashed line = the model values the laptop at what it thinks the laptop costs.",
                 fontsize=9, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(f"{HERE}/figs/5_price.png", dpi=150)
    plt.close(fig)


if MODELS and MEASURE == "greedy":
    price()
