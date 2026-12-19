"""Task 9 of 2026-12-19 (exploratory): the position bias of every pair.

gamma_ab = S_ab = (M[a,b] + M[b,a]) / 2: the push toward option 1 in this one pair, the order averaged out
(M = Y averaged over the templates). gamma = its mean over the run's pairs (the OLS intercept).
Per run: the SD of S over the pairs, against the SD that noise alone gives:
    T >= 2: the noise of S from the run's own templates: per template, S_t minus its mean over the pairs (a template's
            own slot push is the same for every pair, so it is not noise between pairs); the root of the mean variance
            of that over the templates, / sqrt(T).
    T = 1:  0.5 / sqrt(2) = 0.35 (0.5 = the noise of one prompt); and, beside it, the same noise as above measured on
            the template check of the domain (gemma-27, 5 templates), which is what another wording would move.
excess SD = sqrt(SD^2 - noise^2): the part of the spread noise does not explain. r(|S - gamma|, |D|): is the slot push
smaller or larger in the pairs the model is sure about?
The 10 pairs with the largest |S - gamma|, with their features: every run in the csv, the no-contract runs on the page.
Writes reports/tmp_1219/9_position/.
"""
import os
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import (HW_NOISE, OUT, REPORTS, fig_style, item_feats, item_names, load, measured, md_table,  # noqa: E402
                    run_order)
from src.auxiliary import load_runs  # noqa: E402
from src.domains import DOMAINS  # noqa: E402

O = f"{OUT}/9_position"


def s_noise(Mt, i, j):
    """The noise of S averaged over the T templates: the per-template S, centred per template, its SD over templates."""
    St = (Mt[:, i, j] + Mt[:, j, i]) / 2
    St = St - St.mean(1, keepdims=True)
    return np.sqrt(St.var(0, ddof=1).mean()) / np.sqrt(len(Mt)), np.sqrt(St.var(0, ddof=1).mean())


# the template checks: the S noise of one template (sqrt(T) times the noise of the mean)
CHECK = {}
for dom, folder in (("real_laptops", "data/real_laptops_template_check"),
                    ("synthetic_cars", "data/synthetic_cars_template_check")):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        (run,) = load_runs(DOMAINS[dom], folder=folder, quiet=True)[0].values()
    M = run["Mt"].mean(0)
    i, j = measured((M - M.T) / 2)
    CHECK[dom] = s_noise(run["Mt"], i, j)[1]

rows, tops = [], []
for d, m in REPORTS:
    R = load(d, m)
    names = item_names(R)
    for cid in run_order(R):
        run = R["runs"][cid]
        i, j = measured(run["D"])
        S, D = run["S"][i, j], run["D"][i, j]
        T = len(run["Mt"])
        g, sd = S.mean(), S.std(ddof=1)
        noise = s_noise(run["Mt"], i, j)[0] if T >= 2 else HW_NOISE / np.sqrt(2)
        row = dict(domain=d, model=m, contract=cid, depth=run["depth"], T=T, pairs=len(i), gamma=g, sd_pairs=sd,
                   noise_sd=noise, noise_source="own templates" if T >= 2 else "0.5 / sqrt 2",
                   excess_sd=np.sqrt(max(sd ** 2 - noise ** 2, 0)), ratio=sd / noise,
                   noise_sd_template_check=CHECK.get(d, np.nan) if T == 1 else np.nan,
                   share_against_gamma=float((np.sign(S) != np.sign(g)).mean()),
                   r_abs_dev_abs_D=float(np.corrcoef(np.abs(S - g), np.abs(D))[0, 1]))
        rows.append(row)
        top = np.argsort(-np.abs(S - g))[:10]
        for rk, k in enumerate(top):
            tops.append(dict(domain=d, model=m, contract=cid, rank=rk + 1, item_a=names[i[k]], item_b=names[j[k]],
                             features_a=item_feats(R, i[k]), features_b=item_feats(R, j[k]),
                             gamma_ab=S[k], gamma=g, dev=S[k] - g, D_ab=D[k],
                             M_ab=run["S"][i[k], j[k]] + run["D"][i[k], j[k]], M_ba=run["S"][i[k], j[k]] - run["D"][i[k], j[k]]))
P = pd.DataFrame(rows)
TOP = pd.DataFrame(tops)
os.makedirs(O, exist_ok=True)
P.to_csv(f"{O}/position_all_runs.csv", index=False)
TOP.to_csv(f"{O}/top10_pairs_all_runs.csv", index=False)

# ------------------------------------------------------------------ figure: SD over pairs against the noise
from common import DOM_COLORS  # noqa: E402
plt = fig_style()
fig, ax = plt.subplots(figsize=(6.4, 4.2))
for dom, g in P.groupby("domain"):
    ax.scatter(g.noise_sd, g.sd_pairs, s=14, color=DOM_COLORS[dom], label=dom, alpha=0.8, edgecolor="none")
lim = [0.05, P.sd_pairs.max() * 1.3]
ax.plot(lim, lim, color="#898781", lw=1, ls=(0, (4, 3)))
ax.text(lim[1] * 0.7, lim[1] * 0.62, "SD = noise", color="#898781", fontsize=8, ha="right")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("SD that noise alone gives (log-odds)\nown templates / √T; T = 1: 0.5 / √2")
ax.set_ylabel("SD of the slot push γ_ab over the pairs")
ax.set_title("The slot push differs between pairs far more than noise")
ax.legend(fontsize=7.5, loc="upper left")
fig.tight_layout()
fig.savefig(f"{O}/sd_vs_noise.png", dpi=150)

# ------------------------------------------------------------------ the page
S = P.groupby(["domain", "model"]).agg(runs=("contract", "size"), T=("T", "first"), gamma_none=("gamma", "first"),
                                       sd_none=("sd_pairs", "first"), noise=("noise_sd", "median"),
                                       sd_median=("sd_pairs", "median"), ratio_median=("ratio", "median"),
                                       excess_median=("excess_sd", "median"),
                                       against=("share_against_gamma", "median"),
                                       r_dev_D=("r_abs_dev_abs_D", "median")).reset_index()
S["T=1: noise from the template check"] = [CHECK.get(d, np.nan) / np.sqrt(1) if t == 1 else np.nan
                                           for d, t in zip(S.domain, S["T"])]
NONE = TOP[TOP.contract == "none"]
L = ["# Task 9 — position bias per pair", "",
     "**Computed.** Per run, per measured pair: γ_ab = (M[a,b] + M[b,a]) / 2, the push toward option 1 in that pair "
     "(M averaged over the templates). γ = its mean (the OLS intercept). The SD of γ_ab over the pairs, against the SD "
     "noise alone gives: T ≥ 2: the run's own templates (each template's S centred first: a template's own push is the "
     "same for every pair) / √T; T = 1: 0.5 / √2 = 0.35. *Excess* = √(SD² − noise²). *Against γ* = the share of pairs "
     "whose push has the other sign. r = the correlation of |γ_ab − γ| with |D|.", "",
     "One row per (domain, model); *none* = the no-contract run, the rest = the median over all the runs (every run: "
     "[position_all_runs.csv](position_all_runs.csv)).", "",
     md_table(S.rename(columns={"gamma_none": "γ none", "sd_none": "SD over pairs, none", "noise": "noise SD",
                                "sd_median": "SD, all runs", "ratio_median": "SD / noise", "excess_median": "excess SD",
                                "against": "against γ", "r_dev_D": "r(|γ_ab−γ|, |D|)"}), "{:.2f}"),
     "", "![sd](sd_vs_noise.png)", "",
     "## The 10 pairs with the largest |γ_ab − γ|, no-contract runs", "",
     "Every run: [top10_pairs_all_runs.csv](top10_pairs_all_runs.csv). M_ab / M_ba = the log-odds for option 1 in "
     "each order.", ""]
for (d, m), g in NONE.groupby(["domain", "model"], sort=False):
    L += [f"<details><summary>{d} × {m} (γ = {g.gamma.iloc[0]:+.2f})</summary>", "",
          md_table(g[["rank", "item_a", "item_b", "gamma_ab", "dev", "D_ab", "M_ab", "M_ba", "features_a", "features_b"]],
                   "{:+.2f}"), "", "</details>", ""]
L += ["## Caveats", "",
      "- T = 1 (synthetic cars, real laptops): 0.35 is the hardware rule, not a measurement. Another wording moves S "
      f"far more: σ of S for one template in the gemma-27 template checks = "
      + ", ".join(f"{k} {v:.2f}" for k, v in CHECK.items()) + " (the last column of the table).",
      "- The noise from 3 templates is itself noisy (2 degrees of freedom per pair), but averaged over 1,000–2,000 "
      "pairs.",
      "- A large |γ_ab − γ| can be a ceiling effect: when the model is near-sure in one order, Y saturates and S moves "
      "with it (see r with |D|)."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")
print(S.round(3).to_string())
print(CHECK)
