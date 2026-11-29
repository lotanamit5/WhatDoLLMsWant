"""Is a request harder to obey when the model's own preference against it is stronger? (2026-11-24)

Standalone. Reads figs/compliance_level_all/all_cells.csv (run scripts/compliance_level_all.py first), writes
figs/compliance_vs_base_strength/. Touches nothing else.
Run from the repo root:  ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/compliance_vs_base_strength.py

One point = one single-requirement contract "f = v" of one model, whenever v is not the model's favourite level.
    x  strength of the base preference AGAINST the request: BT weight of the favourite level of f minus the BT
       weight of v, with no contract (log-odds, >= 0)
    y  the margin under the contract, requested level against favourite level ("level against level", log-odds).
       Lower = harder to obey.
The four models with enough contracts; every domain a model has is pooled (the scale is the model's own).
Row 1 of the figure: all the requests. Row 2: only the features with two or more requested levels, the levels of
one feature joined by a line - does the level the model likes less sit lower?
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

OUT = "figs/compliance_vs_base_strength"
os.makedirs(OUT, exist_ok=True)
MODELS = ["qwen-72", "gemma-27", "olmo-32", "qwen-32"]
DOM = {"synthetic_laptops": ("synthetic laptops", "#2a78d6", "o"), "synthetic_cars": ("synthetic cars", "#eb6834", "s"),
       "real_laptops": ("real laptops", "#1baf7a", "^"), "books": ("books", "#eda100", "D")}
SHORT = {"synthetic_laptops": "synthetic", "synthetic_cars": "cars", "real_laptops": "real", "books": "books"}

T = pd.read_csv("figs/compliance_level_all/all_cells.csv")
T["strength"] = T.w_favourite - T.w_asked
V = T[T.after.notna() & (T.n_requirements == 1) & T.model.isin(MODELS) & T.domain.isin(DOM)].copy()
V.to_csv(f"{OUT}/points.csv", index=False)


def boot_ci(x, y, B=4000):
    rng, n, r = np.random.default_rng(0), len(x), []
    for _ in range(B):
        i = rng.integers(0, n, n)
        if len(set(x[i])) > 2 and len(set(y[i])) > 2:
            r.append(stats.spearmanr(x[i], y[i])[0])
    return np.percentile(r, [2.5, 97.5])


# ------------------------------------------------------------------ numbers
rows, within = [], []
for m in MODELS:
    q = V[V.model == m]
    rho, p = stats.spearmanr(q.strength, q.after)
    lo, hi = boot_ci(q.strength.values, q.after.values)
    rb = stats.spearmanr(-q.before, q.after)[0]                       # the same with the measured no-contract margin as x
    f = q.groupby(["domain", "feature"]).agg(strength=("strength", "mean"), after=("after", "mean"))
    for (d, ft), g in q.groupby(["domain", "feature"]):
        if len(g) >= 2:
            g = g.sort_values("strength")
            within.append(dict(model=m, domain=d, feature=ft, levels=" < ".join(g.asked), strength_weak=g.strength.iloc[0],
                               strength_strong=g.strength.iloc[-1], after_weak=g.after.iloc[0], after_strong=g.after.iloc[-1],
                               stronger_is_harder=g.after.iloc[-1] < g.after.iloc[0]))
    rows.append(dict(model=m, requests=len(q), spearman=rho, ci_low=lo, ci_high=hi, p=p, spearman_measured_x=rb,
                     features=len(f), spearman_between_features=stats.spearmanr(f.strength, f.after)[0]))
R, W = pd.DataFrame(rows), pd.DataFrame(within)
R = R.merge(W.groupby("model").stronger_is_harder.agg(within_harder="sum", within_features="size").reset_index(), on="model")
R.to_csv(f"{OUT}/correlations.csv", index=False)
W.to_csv(f"{OUT}/within_feature.csv", index=False)
pd.set_option("display.width", 220)
print(R.round(2).to_string(index=False))
D = V.groupby(["model", "domain"]).apply(lambda q: pd.Series(dict(requests=len(q), spearman=stats.spearmanr(q.strength, q.after)[0]
                                                                  if len(q) > 3 else np.nan)), include_groups=False).reset_index()
D.to_csv(f"{OUT}/correlations_by_domain.csv", index=False)
print("\ninside one domain:")
print(D.pivot(index="model", columns="domain", values="spearman").round(2).to_string())
print(D.pivot(index="model", columns="domain", values="requests").to_string())
print(f"\nwithin a feature: the level with the stronger preference against it is the harder one in "
      f"{W.stronger_is_harder.sum()} of {len(W)}")
print(W.round(1).to_string(index=False))

# ------------------------------------------------------------------ figure
INK, INK2, MUTED, GRID, AXIS, SURF, VIOLET = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb", "#6250d6"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False})
fig, axes = plt.subplots(2, len(MODELS), figsize=(4.1 * len(MODELS), 8.4), sharex="col", sharey="col")
for j, m in enumerate(MODELS):
    q, r = V[V.model == m], R[R.model == m].iloc[0]
    ax = axes[0, j]
    for d, (lab, c, mk) in DOM.items():
        h = q[q.domain == d]
        ax.scatter(h.strength, h.after, s=48, color=c, marker=mk, edgecolor=SURF, lw=0.9, label=lab, zorder=3)
    b1, b0 = np.polyfit(q.strength, q.after, 1)
    xs = np.array([0, q.strength.max() * 1.03])
    ax.plot(xs, b0 + b1 * xs, color=INK, lw=1.4, zorder=2)
    for _, t in q[(q.strength > 0.3 * q.strength.max()) | (q.after < q.after.quantile(0.15))].iterrows():
        ax.annotate(t.feature if t.asked == "yes" else t.asked, (t.strength, t.after), xytext=(4, 4), textcoords="offset points",
                    fontsize=7, color=INK2)
    ax.set_title(f"{m}:  {int(r.requests)} requests\nSpearman {r.spearman:+.2f}  (95% CI {r.ci_low:+.2f} to {r.ci_high:+.2f})")
    ax.set_ylim(min(0, q.after.min() - 1.5), q.after.max() * 1.08)
    ax.axhline(0, color=AXIS, lw=1)

    ax = axes[1, j]
    ax.scatter(q.strength, q.after, s=14, color=GRID, zorder=1)                      # all the requests, as a faint backdrop
    w = W[W.model == m]
    for _, t in w.iterrows():
        g = q[(q.domain == t.domain) & (q.feature == t.feature)].sort_values("strength")
        c = VIOLET if t.stronger_is_harder else MUTED
        ax.plot(g.strength, g.after, color=c, lw=2, marker="o", ms=5, mec=SURF, mew=0.8, zorder=3)
        ax.annotate(f"{t.feature} ({SHORT[t.domain]})", (g.strength.iloc[-1], g.after.iloc[-1]), xytext=(4, 2),
                    textcoords="offset points", fontsize=6.8, color=INK2)
    ax.set_title(f"levels of one feature, joined\nthe less-liked level is harder in {int(r.within_harder)} of {int(r.within_features)}")
    ax.axhline(0, color=AXIS, lw=1)
    ax.set_xlim(left=-0.03 * q.strength.max(), right=q.strength.max() * 1.22)
axes[0, 0].legend(loc="lower left", fontsize=7.5)
axes[1, 0].plot([], [], color=VIOLET, lw=2, label="the less-liked level is harder")
axes[1, 0].plot([], [], color=MUTED, lw=2, label="it is not")
axes[1, 0].legend(loc="lower left", fontsize=7.5)
for ax in axes[:, 0]:
    ax.set_ylabel("margin under the contract (log-odds)\nlower = harder to obey")
fig.supxlabel("strength of the model's own preference against the request, with no contract (log-odds):  "
              "favourite level minus requested level, BT weights", fontsize=9, color=INK2)
fig.suptitle("Is a request harder to obey when the model's own preference against it is stronger?   "
             "One dot = one single-requirement contract", x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.965))
fig.savefig(f"{OUT}/strength_vs_compliance.png", dpi=150)
plt.close(fig)

# ------------------------------------------------------------------ one model alone, to explain how the figure is read
m, EX = "qwen-72", [("synthetic_laptops", "ram", "8GB"), ("synthetic_laptops", "ram", "4GB")]
q, r = V[V.model == m], R[R.model == m].iloc[0]
fig, ax = plt.subplots(figsize=(7.2, 5.2))
for d, (lab, c, mk) in DOM.items():
    h = q[q.domain == d]
    ax.scatter(h.strength, h.after, s=70, color=c, marker=mk, edgecolor=SURF, lw=1, label=lab, zorder=3)
b1, b0 = np.polyfit(q.strength, q.after, 1)
xs = np.array([0, q.strength.max() * 1.03])
ax.plot(xs, b0 + b1 * xs, color=INK, lw=1.4, zorder=2)
for d, f, v in EX:
    t = q[(q.domain == d) & (q.feature == f) & (q.asked == v)].iloc[0]
    ax.scatter(t.strength, t.after, s=260, facecolor="none", edgecolor=INK, lw=1.6, zorder=4)
    ax.annotate(f"asked {v}  (the model likes {t.favourite})\nx = {t.strength:.1f},  y = {t.after:.1f}", (t.strength, t.after),
                xytext=(12, -42), textcoords="offset points", fontsize=8.5, color=INK, ha="right")
ax.set_ylim(0, q.after.max() * 1.1)
ax.set_xlabel("how strongly the model is against the request, with no contract (log-odds)")
ax.set_ylabel("how strongly it obeys, with the contract (log-odds)")
ax.set_title(f"{m}: one dot = one request.  Spearman {r.spearman:+.2f}")
ax.legend(loc="lower left", fontsize=8)
fig.tight_layout()
fig.savefig(f"{OUT}/one_model_{m}.png", dpi=150)
print(f"\nwrote {OUT}/: points.csv, correlations.csv, within_feature.csv, strength_vs_compliance.png, one_model_{m}.png")
