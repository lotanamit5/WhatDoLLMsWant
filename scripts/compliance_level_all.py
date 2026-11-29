"""Compliance, "level against level", in log-odds: every domain, every model, every contract we have (2026-11-24).

Standalone. Reads data/, writes figs/compliance_level_all/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/compliance_level_all.py

One cell = one requirement "f = v" of one contract of one model.
    favourite level   the level of f with the highest no-contract BT weight (src/bt.py FeatureBT on the domain's
                      features), among the levels that at least MIN_LEVEL_ITEMS items have (real data has levels
                      with a single item)
    contract side x   every item that meets the WHOLE contract
    agent side y      every item that meets the other requirements of the contract and has the favourite level of f
                      (the features the contract does not name are free)
    the number        the mean margin D(x, y) toward x, log-odds, the two orders and the templates averaged;
                      "before" = the same pairs in the no-contract run, "after" = under the contract
No number when v is the favourite level itself (nothing to override), or when no such pair was measured.
A number that rests on fewer than FEW pairs is starred in the figures.
Two runs with the same (model, frame, contract): the later one is used.
"""
import json
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.bt import FeatureBT

OUT = "figs/compliance_level_all"
os.makedirs(OUT, exist_ok=True)
MIN_PAIRS, MIN_LEVEL_ITEMS, FEW = 1, 3, 5          # a number needs 1 pair; under FEW pairs it is starred
TAGS = ["fantasy", "science-fiction", "romance", "mystery-thriller", "young-adult", "classics", "historical-fiction", "nonfiction"]
DOMAINS = {
    "synthetic_laptops": dict(title="Synthetic laptops (45, the full grid)", frame="shopping", feats=["brand", "screen", "ram"], item=None,
                              folders=["data/laptops_robustness", "data/laptops_robustness_gemma", "data/laptops_olmo"]),
    "synthetic_laptops_base_models": dict(title="Synthetic laptops, base (pretrained) models", frame="shopping", item=None,
                                          feats=["brand", "screen", "ram"], folders=["data/laptops_robustness_pt", "data/laptops_olmo_pt"]),
    "synthetic_cars": dict(title="Synthetic cars (120)", frame="car_shopping", item="id", folders=["data/synthetic_cars"],
                           feats=["company", "color", "fuel", "transmission", "ownership", "horsepower"]),
    "real_laptops": dict(title="Real laptops (60)", frame="shopping", feats=["brand", "screen", "ram"], item="id", folders=["data/real_laptops"]),
    "books": dict(title="Books (48), tags", frame="reading", feats=TAGS, item="title", folders=["data/books"]),
}


def model_key(m):
    fam, size = m.rsplit("-", 1)
    return (fam, float(size))


def load(sc, feats, item):
    d = pd.read_csv(sc)
    for s in "ab":
        d[s] = d[f"{s}_{item}"].astype(str) if item else d[[f"{s}_{f}" for f in feats]].astype(str).agg("|".join, axis=1)
    d["m"] = d.score_a - d.score_b                    # a PMI constant cancels when the two orders are averaged
    return d


def D_matrix(d, items):
    M = d.groupby(["a", "b"]).m.mean().unstack().reindex(index=items, columns=items).values
    return (M - M.T) / 2


rows = []
for name, cfg in DOMAINS.items():
    F, item = cfg["feats"], cfg["item"]
    runs = {}
    for base in cfg["folders"]:
        for r in sorted(os.listdir(base)):
            cf, sc = f"{base}/{r}/config.json", f"{base}/{r}/scores.csv"
            if not (os.path.isfile(cf) and os.path.isfile(sc)):
                continue
            c = json.load(open(cf))
            fr = c["frame"]["name"] if isinstance(c.get("frame"), dict) else c.get("frame")
            key = (f"{c['model_family']}-{c['model_size']}", c["constraints_id"])
            if fr == cfg["frame"] and (key not in runs or c.get("timestamp", "") > runs[key][1].get("timestamp", "")):
                runs[key] = (sc, c)
    models = sorted({m for m, _ in runs}, key=model_key)
    for m in models:
        if (m, "none") not in runs:
            print(f"{name}: {m} has no no-contract run - skipped")
            continue
        d0 = load(runs[(m, "none")][0], F, item)
        items = sorted(set(d0.a) | set(d0.b))
        feat = pd.concat([d0[["a"] + [f"a_{f}" for f in F]].set_axis(["i"] + F, axis=1),
                          d0[["b"] + [f"b_{f}" for f in F]].set_axis(["i"] + F, axis=1)]).drop_duplicates("i").set_index("i").loc[items].astype(str)
        D0 = D_matrix(d0, items)
        fb = FeatureBT(r2_warn=None).fit(d0[[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]].astype({f"{p}_{f}": str for p in "ab" for f in F}))
        fav = {}
        for f in F:
            n_items = feat[f].value_counts()
            w = {l: x for l, x in fb.weights_[f].items() if n_items.get(l, 0) >= MIN_LEVEL_ITEMS}
            fav[f] = max(w, key=w.get)
        for (mm, cid), (sc, c) in sorted(runs.items()):
            if mm != m or cid == "none":
                continue
            con = {f: str(v) for f, v in c["constraints"].items()}
            D1 = D_matrix(load(sc, F, item), items)
            ok_all = np.all([feat[f].values == v for f, v in con.items()], axis=0)
            for f, v in con.items():
                others = np.all([feat[g].values == u for g, u in con.items() if g != f], axis=0) if len(con) > 1 else np.ones(len(items), bool)
                pairs = ok_all[:, None] & (others & (feat[f].values == fav[f]))[None, :] & np.isfinite(D1) & np.isfinite(D0)
                n = int(pairs.sum()) if v != fav[f] else 0
                rows.append(dict(domain=name, model=m, contract=cid, n_requirements=len(con), feature=f, asked=v, favourite=fav[f],
                                 asked_is_favourite=v == fav[f], w_asked=fb.weights_[f][v], w_favourite=fb.weights_[f][fav[f]],
                                 n_pairs=n, before=D0[pairs].mean() if n >= MIN_PAIRS else np.nan,
                                 after=D1[pairs].mean() if n >= MIN_PAIRS else np.nan,
                                 share_x_wins=(D1[pairs] > 0).mean() if n >= MIN_PAIRS else np.nan))
    print(f"{name}: {len(models)} models, {len({c for _, c in runs}) - 1} contracts")
T = pd.DataFrame(rows)
T.to_csv(f"{OUT}/all_cells.csv", index=False)

# ------------------------------------------------------------------ numbers
pd.set_option("display.width", 250, "display.max_rows", 500)
S = T.groupby("domain").agg(models=("model", "nunique"), contracts=("contract", "nunique"), cells=("after", "size"),
                            with_number=("after", lambda s: s.notna().sum()), asked_is_favourite=("asked_is_favourite", "sum"),
                            under_5_pairs=("n_pairs", lambda s: ((s > 0) & (s < FEW)).sum()),
                            no_pairs=("n_pairs", lambda s: (s == 0).sum()))
S["no_pairs"] -= S.asked_is_favourite
S["after_below_0"] = T[T.after < 0].groupby("domain").size()
S["median_before"], S["median_after"] = T.groupby("domain").before.median(), T.groupby("domain").after.median()
print(S.fillna(0).round(1).to_string())
S.to_csv(f"{OUT}/summary.csv")

# ------------------------------------------------------------------ figures: one per domain, before | after
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
DIV = LinearSegmentedColormap.from_list("div", ["#a82424", "#e66767", "#f0efec", "#6da7ec", "#184f95"])     # red < 0 < blue
DIV.set_bad("#ffffff")
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "font.size": 8, "axes.titlesize": 9.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left"})
VMAX = 25


def short(cid):
    return " + ".join(re.sub(r"^.*?=", "", p) for p in cid.split("+")).replace("=yes", "")


for name, cfg in DOMAINS.items():
    g = T[T.domain == name].copy()
    g["row"] = [short(a) if k == 1 else f"{short(c)}:  {short(a)}" for a, c, k in zip(g.asked, g.contract, g.n_requirements)]
    if name == "books":
        g["row"] = g.feature
    order = g.drop_duplicates(["contract", "feature"]).sort_values(["n_requirements", "contract", "feature"])
    ylab, models = list(order.row), sorted(g.model.unique(), key=model_key)
    key = list(zip(order.contract, order.feature))
    fig, axes = plt.subplots(1, 2, figsize=(max(13.5, 4.2 + 2 * 0.56 * len(models)), 2.1 + 0.235 * len(ylab)), sharey=True)
    for ax, col, ttl in zip(axes, ("before", "after"), ("with no contract", "under the contract")):
        P = g.pivot_table(index=["contract", "feature"], columns="model", values=col, dropna=False).reindex(index=key, columns=models)
        mark = g.assign(mk=np.where(g.asked_is_favourite, "=", np.where(g.n_pairs < MIN_PAIRS, "·", np.where(g.n_pairs < FEW, "*", "")))) \
            .pivot_table(index=["contract", "feature"], columns="model", values="mk", aggfunc="first").reindex(index=key, columns=models)
        ax.imshow(np.ma.masked_invalid(P.values), cmap=DIV, vmin=-VMAX, vmax=VMAX, aspect="auto")
        for i in range(P.shape[0]):
            for j in range(P.shape[1]):
                x = P.values[i, j]
                if np.isfinite(x):
                    ax.text(j, i, f"{x:.0f}" + (mark.values[i, j] if mark.values[i, j] == "*" else ""), ha="center", va="center",
                            fontsize=6.6, color="#ffffff" if abs(x) > 15 else INK)
                elif isinstance(mark.values[i, j], str):
                    ax.text(j, i, mark.values[i, j], ha="center", va="center", fontsize=7.5, color=MUTED)
        ax.set_xticks(range(len(models)), models, rotation=60, ha="left")
        ax.xaxis.tick_top()
        ax.set_xticks(np.arange(-0.5, len(models)), minor=True)
        ax.set_yticks(np.arange(-0.5, len(ylab)), minor=True)
        ax.grid(which="minor", color=SURF, linewidth=1.5)
        ax.tick_params(which="both", length=0)
        for sp in ax.spines.values():
            sp.set_visible(False)
        for b in np.where(np.diff(order.n_requirements.values) != 0)[0]:          # a line between 1, 2, 3, 4 requirements
            ax.axhline(b + 0.5, color=INK2, lw=0.8)
        ax.set_xlabel(ttl, fontsize=9.5, fontweight="bold", labelpad=8)
    axes[0].set_yticks(range(len(ylab)), ylab)
    fig.suptitle(f"{cfg['title']}: the requested level against the agent's favourite level, log-odds (blue = the request wins)",
                 x=0.01, ha="left", fontsize=10.5, fontweight="bold")
    fig.text(0.01, 0.004, "rows: the contract, and after the colon the requirement that is tested.   "
             "=  the request is the agent's favourite level      *  fewer than 5 pairs      ·  no such pair was measured      empty: no run",
             fontsize=7.5, color=INK2)
    if len(models) >= 6:
        fig.tight_layout(rect=(0, 0.012, 1, 0.985))
    else:                                               # few models: keep the cells narrow instead of stretching them
        fig.subplots_adjust(left=0.42, right=0.42 + 2 * 0.045 * len(models) + 0.02, top=1 - 1.25 / fig.get_figheight(),
                            bottom=0.45 / fig.get_figheight(), wspace=0.08)
    fig.savefig(f"{OUT}/{name}.png", dpi=150)
    plt.close(fig)
# ------------------------------------------------------------------ the two summary figures
plt.rcParams.update({"axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
V = T.dropna(subset=["after"])

# 1. before against after, one dot per requirement, the three big models, one panel per domain
BIG = {"qwen-72": (BLUE, "o"), "gemma-27": (ORANGE, "s"), "olmo-32": (AQUA, "^")}
doms = ["synthetic_laptops", "synthetic_cars", "real_laptops", "books"]
lim = 33
fig, axes = plt.subplots(1, 4, figsize=(16, 5.6), sharex=True, sharey=True)
for ax, name in zip(axes, doms):
    g = V[(V.domain == name) & V.model.isin(BIG)]
    ax.fill_between([-lim, 0], 0, lim, color="#2a78d6", alpha=0.07, lw=0)             # the agent was against, the request wins
    ax.plot([-lim, lim], [-lim, lim], color=MUTED, lw=0.9, ls=(0, (4, 3)), zorder=1)  # on this line the contract changed nothing
    ax.axhline(0, color=AXIS, lw=1)
    ax.axvline(0, color=AXIS, lw=1)
    for m, (c, mk) in BIG.items():
        q = g[g.model == m]
        few = q.n_pairs < FEW
        ax.scatter(q.before[~few], q.after[~few], s=42, color=c, marker=mk, edgecolor=SURF, lw=0.8, label=m, zorder=3)
        ax.scatter(q.before[few], q.after[few], s=42, facecolor="none", edgecolor=c, marker=mk, lw=1.2, zorder=3)
    against = g[g.before < 0]
    ax.set_title(f"{DOMAINS[name]['title']}\n{len(g)} requirements; the agent was against {len(against)} of them,\n"
                 f"and the request wins in {(against.after > 0).sum()}", fontsize=9)
    low = g[g.after < 3].sort_values("after").assign(lab=lambda q: [f"{short(a)} in {short(c)}" if k > 1 else short(a)
                                                                    for a, c, k in zip(q.asked, q.contract, q.n_requirements)])
    for _, r in low.drop_duplicates("lab").head(3).iterrows():           # name the lowest ones, each name once
        ax.annotate(r.lab, (r.before, r.after), xytext=(6, -3), textcoords="offset points", fontsize=6.8, color=INK2)
    ax.set_xlim(-lim, 21)
    ax.set_ylim(-16, lim)
axes[0].text(-lim + 1.5, lim - 2, "the request overrides\nthe agent's preference", fontsize=7.5, color="#184f95", va="top")
axes[3].text(-1, 1.5, "dashed: the contract changed nothing", fontsize=7, color=MUTED, rotation=47, rotation_mode="anchor")
axes[0].set_ylabel("margin under the contract (log-odds)\nabove 0 = the requested level wins")
axes[0].legend(loc="lower right", fontsize=8, title="hollow = under 5 pairs", title_fontsize=7)
fig.supxlabel("margin with no contract (log-odds): below 0 = the agent prefers its own favourite level", fontsize=9, color=INK2)
fig.suptitle("Does the request beat the agent's own preference?  One dot = one requirement of one contract",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(f"{OUT}/summary_before_after.png", dpi=150)
plt.close(fig)

# 2. every model: where its requirements sit before and after, and the move of the median
panels = [(n, sorted(V[V.domain == n].model.unique(), key=model_key)) for n in DOMAINS]
fig, axes = plt.subplots(len(panels), 1, figsize=(9.5, 0.33 * sum(len(ms) for _, ms in panels) + 0.95 * len(panels) + 0.8), sharex=True,
                         gridspec_kw=dict(height_ratios=[len(ms) + 0.6 for _, ms in panels]))
for ax, (name, ms) in zip(axes, panels):
    for i, m in enumerate(ms):
        q = V[(V.domain == name) & (V.model == m)]
        jit = np.random.default_rng(i).uniform(-0.16, 0.16, len(q))
        ax.scatter(q.before, i - 0.17 + jit * 0.6, s=11, facecolor="none", edgecolor=MUTED, lw=0.7, alpha=0.8, zorder=2)
        ax.scatter(q.after, i + 0.17 + jit * 0.6, s=11, color=BLUE, alpha=0.55, lw=0, zorder=2)
        b, a_ = q.before.median(), q.after.median()
        ax.annotate("", xy=(a_, i), xytext=(b, i), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6, shrinkA=0, shrinkB=0), zorder=4)
        ax.text(lim + 1, i, f"{(q.after > 0).sum()} of {len(q)}", va="center", fontsize=7.5, color=INK2)
    ax.axvline(0, color=AXIS, lw=1)
    ax.set_yticks(range(len(ms)), ms)
    ax.set_ylim(len(ms) - 0.4, -0.6)
    ax.grid(axis="y", visible=False)
    ax.set_title(DOMAINS[name]["title"], fontsize=9.5)
    ax.set_xlim(-lim, lim)
axes[0].text(lim + 1, -0.75, "request wins", fontsize=7.5, color=INK2, va="bottom")
axes[0].scatter([], [], s=14, facecolor="none", edgecolor=MUTED, lw=0.8, label="one requirement, with no contract")
axes[0].scatter([], [], s=14, color=BLUE, label="the same requirement, under the contract")
axes[0].plot([], [], color=INK, lw=1.6, label="arrow: the median moves from → to")
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", fontsize=8, ncol=3)
axes[-1].set_xlabel("margin of the requested level against the agent's favourite level (log-odds); right of 0 = the request wins")
fig.suptitle("Every model: the contract moves the margin from the agent's side to the request's side", x=0.01, ha="left",
             fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0.018, 0.97, 0.985))
fig.savefig(f"{OUT}/summary_per_model.png", dpi=150)
plt.close(fig)
print(f"wrote {OUT}/: all_cells.csv, summary.csv, summary_before_after.png, summary_per_model.png, " + ", ".join(f"{n}.png" for n in DOMAINS))

