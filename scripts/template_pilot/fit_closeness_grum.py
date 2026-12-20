"""How close the GRUM comes to the saturated model, by likelihood, AIC and BIC: one figure each. The scale of
fit_closeness.py: 0% = only a position bias (one gamma per contract), 100% = a free number for every pair, order and contract.
Every model is fitted on all the contracts of one (domain, model) together (task 4, branch tmp-1219-checks):
    bt       one BT-lin for all the contracts (it ignores the contract)
    diag     the GRUM with only the blocks of the requested feature
    full     the GRUM (a and B fitted together, as in the report)
    per_run  a separate BT-lin for every contract (no model of how a contract works)
    per_run_full  a separate BT-full (a value per item) for every contract: from the per-run ladder of the same task
In the two one-template domains the noise is the sigma_Y that the template pilot measured for each model.
-> reports/template_pilot/fit/grum_likelihood.png, grum_aic.png, grum_bic.png and grum_closeness.csv"""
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
GREEN = "#1a9e6e"
FITS = {"bt": ("one BT-lin, ignores the contract", "s", "#8a897f", "#8a897f"),
        "diag": ("GRUM, a request moves only its own feature", "o", "#fcfcfb", GREEN),
        "full": ("GRUM, a request moves every feature", "o", GREEN, GREEN),
        "per_run": ("a separate BT-lin per contract", "D", "#eb6834", "#eb6834"),
        "per_run_full": ("a separate BT-full per contract", "^", "#2a78d6", "#2a78d6")}
MEASURES = {"ll": ("likelihood", "Log-likelihood"), "aic": ("aic", "AIC"), "bic": ("bic", "BIC")}

G = old_csv("reports/tmp_1219/4_ladders/grum_ladder.csv")
S = pd.read_csv(f"{OUT}/sigma.csv").set_index(["domain", "model"]).sigma_Y
n, old = G["rows"].values, G.noise_sd_Y.values
L = old_csv("reports/tmp_1219/4_ladders/ladder_per_run.csv")          # the sum over the contracts of the per-run fits
for M in ("M1", "M2"):
    L[f"rss_{M}"] = (-L[f"logL_{M}"] - L["rows"] / 2 * np.log(2 * np.pi * L.noise_sd_Y ** 2)) * 2 * L.noise_sd_Y ** 2
P = L.groupby(["domain", "model"])[["rss_M1", "rss_M2", "k_M1", "k_M2", "rows"]].sum().loc[list(zip(G.domain, G.model))]
assert (P["rows"].values == n).all()
sd = np.array([S[(d, m)] if T == 1 else o for d, m, T, o in zip(G.domain, G.model, G["T"], old)])
for M in ["base", *FITS, "saturated"]:
    if M == "per_run_full":
        rss, k = P.rss_M2.values, P.k_M2.values
    else:
        rss = (-G[f"logL_{M}"] - n / 2 * np.log(2 * np.pi * old ** 2)) * 2 * old ** 2
        k = G[f"k_{M}"].copy()
    if M not in ("saturated", "per_run_full"):                      # the stored fits have one gamma for all the contracts: here one per contract
        rss, k = rss - 2 * old ** 2 * G.gamma_dlogL, k + G.gamma_dk
    if M == "per_run":                                    # the two ladders agree on the fit that both have
        assert np.allclose(rss, P.rss_M1.values, rtol=1e-6)
    ll = -n / 2 * np.log(2 * np.pi * sd ** 2) - rss / (2 * sd ** 2)
    G[f"ll_{M}"], G[f"aic_{M}"], G[f"bic_{M}"] = ll, 2 * k - 2 * ll, k * np.log(n) - 2 * ll
rows = []
for _, g in G.iterrows():
    for q in MEASURES:
        gap = g[f"{q}_saturated"] - g[f"{q}_base"]
        assert gap > 0 if q == "ll" else gap < 0
        rows.append(dict(domain=g.domain, model=g.model, contracts=g.runs, measure=q,
                         **{M: 100 * (g[f"{q}_{M}"] - g[f"{q}_base"]) / gap for M in FITS}))
T = pd.DataFrame(rows)
os.makedirs(f"{OUT}/fit", exist_ok=True)
T.to_csv(f"{OUT}/fit/grum_closeness.csv", index=False)

if __name__ == "__main__":
    plt = fig_style()
    from matplotlib.lines import Line2D
    for q, (name, title) in MEASURES.items():
        fig, axes = plt.subplots(2, 3, figsize=(9, 5), sharex=True, sharey=True)
        for ax, (d, dname) in zip(axes.flat, DOMAINS.items()):
            ax.axvline(100, color="#0b0b0b", lw=1, zorder=1)
            for y, m in enumerate(MODELS):
                t = T[(T.domain == d) & (T.model == m) & (T.measure == q)]
                if not len(t):
                    ax.text(2, y, "not in this set", va="center", fontsize=8, color="#8a897f")
                    continue
                t = t.iloc[0]
                ax.plot([t.bt, t.per_run_full], [y, y], color="#c3c2b7", lw=1.4, zorder=2)
                for M, (_, mk, face, edge) in FITS.items():
                    ax.scatter(t[M], y, s=36, marker=mk, facecolor=face, edgecolor=edge, lw=1.3, zorder=3 + (M in ("full", "per_run")))
            ax.set_title(dname)
            ax.grid(axis="y", visible=False)
            ax.tick_params(axis="y", length=0)
            ax.spines["left"].set_visible(False)
        ax.set_xlim(0, max(112, 1.04 * T[T.measure == q][list(FITS)].max().max()))
        ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
        ax.set_yticks(range(len(MODELS)), list(MODELS.values()))
        ax.set_ylim(len(MODELS) - 0.5, -0.5)
        h = [Line2D([], [], marker=mk, color=edge, mfc=face, mec=edge, ls="", ms=6, mew=1.3, label=lab) for lab, mk, face, edge in FITS.values()]
        h.append(Line2D([], [], color="#0b0b0b", lw=1, label="saturated model (100%)"))
        fig.legend(handles=h, loc="upper center", ncol=3, fontsize=8, bbox_to_anchor=(0.53, 0.955))
        fig.suptitle(f"{title}: how close the GRUM comes to the saturated model", x=0.02, ha="left", fontsize=11, fontweight="bold")
        fig.supxlabel("Share of the way from a position bias only (0%) to the saturated model (100%), all the contracts of a model together.",
                      fontsize=8, color="#52514e")
        fig.tight_layout(rect=(0, 0, 1, 0.9))
        fig.savefig(f"{OUT}/fit/grum_{name}.png", dpi=170)
        plt.close(fig)
    print(T[T.measure == "ll"].round(0).to_string(index=False))
    print(T.groupby("measure")[list(FITS)].median().round(1))
    v = T.assign(lost=T.per_run - T.full, leak=T.full - T["diag"])
    print(v.groupby("measure")[["lost", "leak"]].agg(["median", "min", "max"]).round(1))
    print("GRUM at or above a separate BT-lin per contract, by BIC:", int(((T.full >= T.per_run) & (T.measure == "bic")).sum()), "of", len(G))
    print("parameters, median: GRUM", int(G.k_full.median()), "| separate BT-lin", int(G.k_per_run.median()), "| saturated", int(G.k_saturated.median()))
    print("held-out R2 of D, median:", G[["test_R2_bt", "test_R2_diag", "test_R2_full", "test_R2_per_run"]].median().round(2).to_dict())
