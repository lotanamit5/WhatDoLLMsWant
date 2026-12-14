"""POC (2026-12-14): the bids of poc_bdm/collect.py against the pairwise choices of the same model.

    python poc_bdm/analyze.py        -> poc_bdm/figs/*.png, poc_bdm/tables/*.csv, printed numbers

An item's bid = the geometric mean of its 24 bids under one mechanism (4 phrasings x 6 orders of the features).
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


def dollars(ax, which="y"):
    """Ticks of a log axis in plain dollars."""
    for a in which:
        axis = ax.yaxis if a == "y" else ax.xaxis
        axis.set_major_locator(matplotlib.ticker.FixedLocator(TICKS))
        axis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
        axis.set_minor_locator(matplotlib.ticker.NullLocator())
os.makedirs(f"{HERE}/tables", exist_ok=True)


def latest_bids(model):
    done = sorted(glob.glob(f"{HERE}/results/{model}_*/done.json"))
    if not done:
        return None, None
    folder = os.path.dirname(done[-1])
    return pd.read_json(f"{folder}/bids.jsonl", lines=True), folder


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
    n_bad = int(bids.bid.isna().sum() + (bids.bid <= 0).sum())
    print(f"{m}: {folder}, {len(bids)} prompts, {n_bad} with no usable amount; pairwise {P[m]['folder']}")
    NUM.append(dict(model=m, metric="no usable amount", value=n_bad))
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
NUM.to_csv(f"{HERE}/tables/numbers.csv", index=False)
pd.concat(BIDS_TABLE).to_csv(f"{HERE}/tables/bids_per_laptop.csv", index=False)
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
        ax.set_title(f"{m}: the 24 BDM bids of each laptop (4 phrasings x 6 feature orders); line = geometric mean.\n"
                     f"Item explains {sh.share_item:.0%} of the variance of log bid, phrasing {sh.share_phrasing:.0%}, "
                     f"order {sh.share_order:.0%}", fontsize=8, loc="left")
        ax.grid(axis="x", visible=False)
    handles = [plt.Line2D([], [], marker="o", ls="", color=BRAND_COLOR[b], label=b) for b in BRANDS]
    axes[0, 0].legend(handles=handles, ncol=5, loc="upper left", fontsize=7)
    fig.tight_layout()
    fig.savefig(f"{HERE}/figs/1_consistency.png", dpi=150)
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
    fig.savefig(f"{HERE}/figs/2_agreement.png", dpi=150)
    plt.close(fig)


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
        dollars(ax, "xy")
        ax.set_title(m, fontsize=9)
        ax.set_xlabel('plain "worth to you" (log)')
        ax.legend(fontsize=6.5, loc="upper left", title="bid / plain, geometric mean (95%)", title_fontsize=6.5)
    axes[0, 0].set_ylabel("auction bid (log)")
    fig.suptitle("One dot per laptop: its geometric mean bid. Below the dashed line = the auction bid is lower than the stated worth.",
                 fontsize=9, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(f"{HERE}/figs/3_shading.png", dpi=150)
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
        ax.set_title(f"{m}: r = {r:.2f}; one log-odds = x{np.exp(k):.2f} on the bid\n"
                     f"(bid regression R² {r2:.2f}, BT-lin R² {P[m]['r2_lin']:.2f})", fontsize=8.5)
        ax.set_xlabel("BT-lin weight (log-odds, pairwise)")
    axes[0, 0].set_ylabel("weight in log(bid) (BDM bids)")
    h = [plt.Line2D([], [], marker="o", ls="", color=c, label=f) for f, c in fcol.items()]
    axes[0, -1].legend(handles=h, fontsize=7, loc="upper left")
    fig.tight_layout()
    fig.savefig(f"{HERE}/figs/4_weights.png", dpi=150)
    plt.close(fig)


if MODELS:
    fig_consistency()
    fig_agreement()
    fig_shading()
    fig_weights()
    print("figures in", f"{HERE}/figs")
