"""The tables of the template pilot, from the csvs of analysis.py (reports/template_pilot/). Imported by report.py;
`python scripts/template_pilot/tables.py` prints them, to read the numbers before the text is written."""
import io
import os
import subprocess
import sys

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "tmp_1219"))
OUT = os.path.join(ROOT, "reports", "template_pilot")
DOMS = ["real_laptops", "synthetic_cars"]
MODELS = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]
CHECK_SIGMA = {"real_laptops": 1.83, "synthetic_cars": 1.75}     # the old template check (gemma-27, 5 templates)


def old_csv(path):
    """A csv of the tmp-1219-checks branch (the results with the noise 0.35, and with the gemma check sigma)."""
    return pd.read_csv(io.StringIO(subprocess.check_output(["git", "show", f"tmp-1219-checks:{path}"], cwd=ROOT).decode()))


def order(df):
    return df.assign(_d=df.domain.map(DOMS.index), _m=df.model.map(MODELS.index)).sort_values(["_d", "_m"]).drop(columns=["_d", "_m"])


def load():
    M = order(pd.read_csv(f"{OUT}/sigma.csv"))
    PER = pd.read_csv(f"{OUT}/per_template.csv")
    SUB = pd.read_csv(f"{OUT}/subsampling_draws.csv")
    CH = order(pd.read_csv(f"{OUT}/choice_vs_preference.csv"))
    NEW = pd.read_csv(f"{OUT}/redo_tasks_1_2_9.csv") if os.path.isfile(f"{OUT}/redo_tasks_1_2_9.csv") else None
    return M, PER, SUB, CH, NEW


def t_sigma(M):
    t = M[["domain", "model", "pairs", "sigma", "sigma_lo", "sigma_hi", "median_abs_D", "sigma_rel", "agreement",
           "agreement_min", "same_winner_one_template", "T_05", "T_025", "sigma_S", "sigma_Y"]].copy()
    t["sigma 95% CI"] = [f"[{a:.2f}, {b:.2f}]" for a, b in zip(t.sigma_lo, t.sigma_hi)]
    return t.drop(columns=["sigma_lo", "sigma_hi"])


def t_outliers(PER):
    """Per template: the median over the 8 runs of its shift / the median shift of its run, and how many runs flag it."""
    P = PER.assign(rel=PER.mean_abs_shift / PER.groupby(["domain", "model"]).mean_abs_shift.transform("median"))
    g = P.groupby(["template", "question", "choice"]).agg(rel_median=("rel", "median"), rel_max=("rel", "max"),
                                                          flagged_runs=("flag", "sum"), r_median=("r_with_rest", "median"),
                                                          same_winner=("same_winner", "median"),
                                                          push_median=("push", "median")).reset_index()
    return g.sort_values("rel_median", ascending=False)


def t_sub(SUB, M):
    g = SUB.groupby(["domain", "model", "T"]).agg(rms_all=("rms_from_25", lambda x: np.sqrt((x ** 2).mean())),
                                                 rms_median=("rms_from_25", "median"),
                                                 rms_q95=("rms_from_25", lambda x: np.quantile(x, 0.95)),
                                                 same_winner_median=("same_winner", "median"),
                                                 same_winner_q05=("same_winner", lambda x: np.quantile(x, 0.05)),
                                                 sigma_hat_q05=("sigma_hat", lambda x: np.quantile(x, 0.05)),
                                                 sigma_hat_q95=("sigma_hat", lambda x: np.quantile(x, 0.95))).reset_index()
    g = g.merge(M[["domain", "model", "sigma"]], on=["domain", "model"])
    g["expected_rms"] = g.sigma / np.sqrt(g["T"]) * np.sqrt(1 - g["T"] / 25)     # without replacement, from 25
    return order(g)


def t_redo(NEW):
    """Tasks 1, 2 and 9 per (domain, model): the old null (0.35), the gemma template check, the pilot sigma."""
    OLD = old_csv("reports/tmp_1219/triads_all_runs.csv")
    CHK = old_csv("reports/tmp_1219/triads_t1_template_sigma.csv")
    POS = old_csv("reports/tmp_1219/9_position/position_all_runs.csv")
    k = ["domain", "model", "contract"]
    A = NEW.merge(OLD[k + ["exp_cycles", "lo_cycles", "hi_cycles", "exp_rms", "obs_bt_beyond"]], on=k, suffixes=("", "_old"))
    A = A.merge(CHK[k + ["exp_cycles", "lo_cycles", "hi_cycles", "noise_sd_D"]], on=k, suffixes=("", "_chk"))
    A = A.merge(POS[k + ["ratio"]].rename(columns={"ratio": "ratio_S_old"}), on=k)
    rows = []
    for (d, m), a in A.groupby(["domain", "model"]):
        rows.append(dict(domain=d, model=m, runs=len(a), sd_old=0.354, sd_check=a.noise_sd_D_chk.iloc[0],
                         sd_pilot=a.noise_sd_D.iloc[0],
                         obs_cycles=a.obs_cycles.mean() * 100,
                         exp_old=a.exp_cycles_old.mean() * 100, above_old=int((a.obs_cycles > a.hi_cycles_old).sum()),
                         below_old=int((a.obs_cycles < a.lo_cycles_old).sum()),
                         exp_check=a.exp_cycles_chk.mean() * 100, above_check=int((a.obs_cycles > a.hi_cycles_chk).sum()),
                         below_check=int((a.obs_cycles < a.lo_cycles_chk).sum()),
                         exp_pilot=a.exp_cycles.mean() * 100, above_pilot=int((a.obs_cycles > a.hi_cycles).sum()),
                         below_pilot=int((a.obs_cycles < a.lo_cycles).sum()),
                         rms_obs=a.obs_rms.median(), rms_null_old=a.exp_rms_old.median(), rms_null_pilot=a.exp_rms.median(),
                         ratio_old=(a.obs_rms / a.exp_rms_old).median(), ratio_pilot=(a.obs_rms / a.exp_rms).median(),
                         bt_beyond_old=a.obs_bt_beyond_old.mean() * 100, bt_beyond_pilot=a.obs_bt_beyond.mean() * 100,
                         sst_obs=a.obs_sst.mean() * 100, sst_null_pilot=a.exp_sst.mean() * 100,
                         noise_S_pilot=a.noise_S.iloc[0], ratio_S_old=a.ratio_S_old.median(), ratio_S_pilot=a.ratio_S.median()))
    return order(pd.DataFrame(rows)), A


if __name__ == "__main__":                       # writes reports/template_pilot/tables_draft.md (the numbers, no text)
    from common import md_table
    M, PER, SUB, CH, NEW = load()
    parts = ["# Template pilot: the tables so far (a draft; runs done: "
             + ", ".join(f"{d} {m}" for d, m in zip(M.domain, M.model)) + ")", "",
             "## 1, 2, 4. Sigma, agreement, T needed", "", md_table(t_sigma(M), "{:.3f}"), "",
             "## 3. The templates furthest from the rest (median over the runs)", "", md_table(t_outliers(PER).head(10), "{:.2f}"), "",
             "## 5. Subsampling: T templates at random, 200 draws", "", md_table(t_sub(SUB, M), "{:.3f}"), "",
             "## 6. Choice-framed (8, 16, 20) against preference-framed", "", md_table(CH, "{:.3f}"), ""]
    if NEW is not None:
        parts += ["## 7. Tasks 1, 2, 9 again, with the model's sigma", "", md_table(t_redo(NEW)[0], "{:.3f}"), ""]
    open(f"{OUT}/tables_draft.md", "w").write("\n".join(parts))
    print("wrote", f"{OUT}/tables_draft.md")
