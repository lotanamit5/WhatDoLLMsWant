"""How close BT comes to the saturated model, by likelihood, AIC and BIC: one figure each, for the 457 regular runs.
0% = only a position bias (gamma), 100% = the saturated model (a free number for every pair in every order).
The log-likelihoods are those of task 4 (branch tmp-1219-checks, fixed noise variance). In the two one-template domains the
noise was gemma's for every model; here it is replaced by the sigma_Y the template pilot measured for each model.
-> reports/template_pilot/fit/likelihood.png, aic.png, bic.png and closeness.csv"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from tables import OUT, old_csv  # noqa: E402
from common import fig_style  # noqa: E402

DOMAINS = {"area_rugs": "Area rugs", "office_chairs": "Office chairs", "real_stocks": "Stocks",
           "synthetic_laptops": "Synthetic laptops", "real_laptops": "Real laptops", "synthetic_cars": "Synthetic cars"}
MODELS = {"gemma-27": "Gemma 27B", "olmo-32": "OLMo 32B", "qwen-32": "Qwen 32B", "qwen-72": "Qwen 72B"}
FITS = {"M1": ("BT-lin (a weight per feature level)", "#eb6834", "D", -0.15),
        "M2": ("BT-full (a value per item)", "#2a78d6", "o", 0.15)}
MEASURES = {"ll": ("likelihood", "Log-likelihood"), "aic": ("aic", "AIC"), "bic": ("bic", "BIC")}
XLIM = (60, 122)

L = old_csv("reports/tmp_1219/4_ladders/ladder_per_run.csv")
S = pd.read_csv(f"{OUT}/sigma.csv").set_index(["domain", "model"]).sigma_Y
n, old = L["rows"].values, L.noise_sd_Y.values
sd = np.array([o if src == "own templates" else S[(d, m)] for d, m, src, o in zip(L.domain, L.model, L.noise_source, old)])
L["noise_used"] = sd
for M in ("base", "M1", "M2", "M3"):
    rss = (-L[f"logL_{M}"] - n / 2 * np.log(2 * np.pi * old ** 2)) * 2 * old ** 2
    ll, k = -n / 2 * np.log(2 * np.pi * sd ** 2) - rss / (2 * sd ** 2), L[f"k_{M}"]
    L[f"ll_{M}"], L[f"aic_{M}"], L[f"bic_{M}"] = ll, 2 * k - 2 * ll, k * np.log(n) - 2 * ll
for q in MEASURES:
    gap = L[f"{q}_M3"] - L[f"{q}_base"]
    assert (gap > 0).all() if q == "ll" else (gap < 0).all()          # the saturated model beats the base in every run
    for M in FITS:
        L[f"{q}_close_{M}"] = 100 * (L[f"{q}_{M}"] - L[f"{q}_base"]) / gap
rows = []
for (d, m), g in L.groupby(["domain", "model"]):
    for q in MEASURES:
        for M in FITS:
            v = g[f"{q}_close_{M}"]
            rows.append(dict(domain=d, model=m, runs=len(g), measure=q, fit=M, median=v.median(), q10=v.quantile(0.1), q90=v.quantile(0.9)))
T = pd.DataFrame(rows)
os.makedirs(f"{OUT}/fit", exist_ok=True)
T.to_csv(f"{OUT}/fit/closeness.csv", index=False)

plt = fig_style()
from matplotlib.lines import Line2D  # noqa: E402
for q, (name, title) in MEASURES.items():
    fig, axes = plt.subplots(2, 3, figsize=(9, 5), sharex=True, sharey=True)
    for ax, (d, dname) in zip(axes.flat, DOMAINS.items()):
        ax.axvline(100, color="#0b0b0b", lw=1, zorder=1)
        for y, m in enumerate(MODELS):
            t = T[(T.domain == d) & (T.model == m) & (T.measure == q)]
            if not len(t):
                ax.text(XLIM[0] + 1.5, y, "not in this set", va="center", fontsize=8, color="#8a897f")
                continue
            for M, (lab, c, mk, dy) in FITS.items():
                r = t[t.fit == M].iloc[0]
                ax.plot([r.q10, min(r.q90, XLIM[1])], [y + dy] * 2, color=c, lw=1.6, alpha=0.45, zorder=2, solid_capstyle="round")
                if r.q90 > XLIM[1]:
                    ax.scatter(XLIM[1] - 0.6, y + dy, marker=">", s=16, color=c, alpha=0.7, zorder=2, clip_on=False)
                ax.scatter(r["median"], y + dy, s=34, color=c, marker=mk, edgecolor="#fcfcfb", lw=0.8, zorder=3)
        ax.set_title(dname)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    ax.set_xlim(*XLIM)
    ax.set_xticks([60, 80, 100, 120], ["60%", "80%", "100%", "120%"])
    ax.set_yticks(range(len(MODELS)), list(MODELS.values()))
    ax.set_ylim(len(MODELS) - 0.5, -0.5)
    h = [Line2D([], [], marker=mk, color=c, ls="-", lw=1.6, ms=6, mec="#fcfcfb", label=lab) for lab, c, mk, _ in FITS.values()]
    h.append(Line2D([], [], color="#0b0b0b", lw=1, label="saturated model (100%)"))
    fig.legend(handles=h, loc="upper center", ncol=3, fontsize=8.5, bbox_to_anchor=(0.53, 0.955))
    fig.suptitle(f"{title}: how close BT comes to the saturated model", x=0.02, ha="left", fontsize=11, fontweight="bold")
    fig.supxlabel("Share of the way from a position bias only (0%) to the saturated model (100%).  "
                  "Mark: median over the runs (contracts). Line: the middle 80% of the runs.", fontsize=8, color="#52514e")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(f"{OUT}/fit/{name}.png", dpi=170)
    plt.close(fig)
print(T.groupby(["measure", "fit"])["median"].agg(["min", "max"]).round(0))
print(L[[f"{q}_close_{M}" for q in MEASURES for M in FITS]].median().round(1).to_string())
print("BIC at or above the saturated model:", {M: int((L[f"bic_close_{M}"] >= 100).sum()) for M in FITS}, "of", len(L))
