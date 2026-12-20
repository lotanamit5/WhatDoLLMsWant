"""The template pilot of 2026-12-19 (branch template-pilot): the template noise of every model, from 25 wordings.

The runs: prompter paraphrase_25 (25 paraphrases of the one-template wording, src/parts.py), no contract, the 200 pairs
of design/sanity_pairs.csv, real_laptops and synthetic_cars, gemma-27 / olmo-32 / qwen-32 / qwen-72. Per run, per
pair and template t: D_t = (Y(a in slot 1) - Y(b in slot 1)) / 2 and S_t = the mean of the two (the slot push).

    1  sigma = the root of the mean over pairs of the variance of D over the templates (report.py section 7), with a
       pair bootstrap 95% CI (B = 1000); sigma / the median |D| (D = the mean over the 25 templates)
    2  agreement = the mean r of D between every two templates
    3  per template: mean |D_t - D_(-t)|, r(D_t, D_(-t)), sigma without it; flagged when its shift is > 2 x the median
    4  sigma / sqrt(T), T = 1..25; the smallest T with sigma / sqrt(T) <= 0.5 and <= 0.25
    5  subsampling: T = 1, 3, 5, 10, 15 templates drawn at random (200 draws): how far the mean D of T templates is from
       the mean of all 25, how often it picks the same winner, and how much the sigma estimated from them moves
    6  the choice-framed templates (8, 16, 20) against the 22 preference-framed ones, beside random groups of 3
    7  tasks 1, 2 and 9 of tmp-1219-checks again, for the regular runs of the two domains (one template), with the noise
       of D = the sigma of the model measured here, in place of 0.5 / sqrt 2 = 0.35 (scripts/tmp_1219/triads.py)
Writes reports/template_pilot/.   --folder <data/...>: read the runs of that folder (to test on a small pilot).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import io  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import warnings  # noqa: E402
import zlib  # noqa: E402
os.environ["NUMPY_MADVISE_HUGEPAGE"] = "0"                 # with it the redo spent 98% of its time in the kernel (12-20)
from multiprocessing import Pool  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts", "tmp_1219"))
import triads as TR  # noqa: E402
from common import HW_NOISE, fig_style, load, measured, md_table, run_order  # noqa: E402
from src.auxiliary import load_runs  # noqa: E402
from src.domains import DOMAINS  # noqa: E402
from src.parts import PROMPTERS  # noqa: E402

OUT = os.path.join(ROOT, "reports", "template_pilot")
DOMS = ["real_laptops", "synthetic_cars"]
MODELS = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]
BIG3 = ["gemma-27", "olmo-32", "qwen-72"]                 # the models of the regular runs of the two domains
COLORS = {"gemma-27": "#2a78d6", "olmo-32": "#eb6834", "qwen-32": "#8e44ad", "qwen-72": "#1a9e6e"}
DNAME = {"real_laptops": "real laptops", "synthetic_cars": "synthetic cars"}
TEMPLATES = PROMPTERS["paraphrase_25"].templates
NT = len(TEMPLATES)
CHOICE = [8, 16, 20]                                      # "Which one do you choose?", "If you had to pick one...",
PREF = [t for t in range(NT) if t not in CHOICE]          # "Which one would you go for?"
B, SEED = 1000, 20261219
FOLDER = sys.argv[sys.argv.index("--folder") + 1] if "--folder" in sys.argv else None


def question(t):
    return TEMPLATES[t].split("\n")[-2]


# ------------------------------------------------------------------ the pilot runs
def pilot_runs():
    out = {}
    for dom in DOMS:
        if FOLDER and dom not in FOLDER:
            continue
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            runs, found = load_runs(DOMAINS[dom], folder=FOLDER, quiet=True)
        for key, run in runs.items():
            if key[5] == "paraphrase_25" and key[4] == "none":
                out[(dom, key[0])] = run
        bad = found[np.array([k[5] == "paraphrase_25" for k in found.key]) & (found.fails != "").to_numpy()]
        for _, r in bad.iterrows():
            print("NOT USED:", r.folder, r.fails)
    return out


def halves(Mt):
    M = Mt.mean(0)
    i, j = measured((M - M.T) / 2)
    Dt = (Mt[:, i, j] - Mt[:, j, i]) / 2                  # templates x pairs
    St = (Mt[:, i, j] + Mt[:, j, i]) / 2
    assert np.isfinite(Dt).all() and len(Dt) == NT
    return i, j, Dt, St


def sigma_of(Dt):
    return float(np.sqrt(Dt.var(0, ddof=1).mean()))


def t_needed(sigma, level):
    return int(np.ceil((sigma / level) ** 2))


def analyse(dom, model, run, rng):
    i, j, Dt, St = halves(run["Mt"].astype(np.float64))
    P = Dt.shape[1]
    D = Dt.mean(0)
    v = Dt.var(0, ddof=1)
    boot = np.sqrt(v[rng.integers(0, P, (B, P))].mean(1))
    sigma = sigma_of(Dt)
    C = np.corrcoef(Dt)
    Sc = St - St.mean(1, keepdims=True)                   # a template's own push is the same for every pair
    Y = np.concatenate([run["Mt"][:, i, j], run["Mt"][:, j, i]], axis=1).astype(np.float64)
    row = dict(domain=dom, model=model, pairs=P, sigma=sigma, sigma_lo=np.quantile(boot, 0.025),
               sigma_hi=np.quantile(boot, 0.975), median_abs_D=float(np.median(np.abs(D))),
               sigma_rel=sigma / np.median(np.abs(D)), agreement=float(C[np.triu_indices(NT, 1)].mean()),
               agreement_min=float(C[np.triu_indices(NT, 1)].min()),
               sigma_S=float(np.sqrt(Sc.var(0, ddof=1).mean())), gamma=float(St.mean()),
               gamma_sd_templates=float(St.mean(1).std(ddof=1)), sigma_Y=float(np.sqrt(Y.var(0, ddof=1).mean())),
               T_05=t_needed(sigma, 0.5), T_025=t_needed(sigma, 0.25),
               same_winner_one_template=float(np.mean([(np.sign(Dt[t]) == np.sign(D)).mean() for t in range(NT)])))

    per = []                                                           # 3: every template against the rest
    for t in range(NT):
        rest = np.delete(Dt, t, 0)
        per.append(dict(domain=dom, model=model, template=t, question=question(t), choice=t in CHOICE,
                        mean_abs_shift=float(np.abs(Dt[t] - rest.mean(0)).mean()),
                        mean_shift_toward_winner=float(((Dt[t] - rest.mean(0)) * np.sign(rest.mean(0))).mean()),
                        r_with_rest=float(np.corrcoef(Dt[t], rest.mean(0))[0, 1]),
                        same_winner=float((np.sign(Dt[t]) == np.sign(rest.mean(0))).mean()),
                        sigma_without=sigma_of(rest), push=float(St[t].mean())))
    per = pd.DataFrame(per)
    per["flag"] = per.mean_abs_shift > 2 * per.mean_abs_shift.median()

    sub = []                                                           # 5: a few templates at random
    for T in (1, 3, 5, 10, 15):
        for _ in range(200):
            idx = rng.choice(NT, T, replace=False)
            DT = Dt[idx].mean(0)
            sub.append(dict(domain=dom, model=model, T=T, rms_from_25=float(np.sqrt(((DT - D) ** 2).mean())),
                            same_winner=float((np.sign(DT) == np.sign(D)).mean()),
                            sigma_hat=sigma_of(Dt[idx]) if T >= 2 else np.nan))
    sub = pd.DataFrame(sub)

    Dc, Dp = Dt[CHOICE].mean(0), Dt[PREF].mean(0)                     # 6: choice-framed against preference-framed
    base = []
    for _ in range(500):
        g = rng.choice(PREF, 3, replace=False)
        rest = [t for t in PREF if t not in g]
        base.append(np.abs(Dt[g].mean(0) - Dt[rest].mean(0)).mean())
    base = np.array(base)
    ch = dict(domain=dom, model=model, mean_abs_diff=float(np.abs(Dc - Dp).mean()),
              base_median=float(np.median(base)), base_q95=float(np.quantile(base, 0.95)),
              base_pct=float((base < np.abs(Dc - Dp).mean()).mean()),
              r=float(np.corrcoef(Dc, Dp)[0, 1]), sharper=float((np.abs(Dc) - np.abs(Dp)).mean()),
              same_winner=float((np.sign(Dc) == np.sign(Dp)).mean()),
              push_choice=float(St[CHOICE].mean()), push_pref=float(St[PREF].mean()),
              sigma_choice=sigma_of(Dt[CHOICE]), sigma_pref=sigma_of(Dt[PREF]))
    return row, per, sub, ch


# ------------------------------------------------------------------ 7: tasks 1, 2 and 9 with the measured sigma
def redo(args):
    dom, model, sd_D, sd_S = args
    R = load(dom, model)
    rng = np.random.default_rng([SEED, zlib.crc32(f"{dom}/{model}".encode())])
    rows = []
    for cid in run_order(R):
        row, _ = TR.one_run(R, cid, rng, sd_override=sd_D)
        run = R["runs"][cid]
        i, j = measured(run["D"])
        S = run["S"][i, j]
        row.update(sd_S_pairs=float(S.std(ddof=1)), noise_S=sd_S, ratio_S=float(S.std(ddof=1) / sd_S))
        rows.append(row)
    print(dom, model, "redone", flush=True)
    return rows


def old_csv(path):
    """A csv of the tmp-1219-checks branch (the results with 0.35)."""
    return pd.read_csv(io.StringIO(subprocess.check_output(["git", "show", f"tmp-1219-checks:{path}"], cwd=ROOT).decode()))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    RUNS = pilot_runs()
    print("pilot runs:", sorted(RUNS))
    rng = np.random.default_rng(SEED)
    res = [analyse(d, m, RUNS[(d, m)], rng) for d in DOMS for m in MODELS if (d, m) in RUNS]
    MAIN = pd.DataFrame([r[0] for r in res])
    PER = pd.concat([r[1] for r in res], ignore_index=True)
    SUB = pd.concat([r[2] for r in res], ignore_index=True)
    CH = pd.DataFrame([r[3] for r in res])
    MAIN.to_csv(f"{OUT}/sigma.csv", index=False)
    PER.to_csv(f"{OUT}/per_template.csv", index=False)
    SUB.to_csv(f"{OUT}/subsampling_draws.csv", index=False)
    CH.to_csv(f"{OUT}/choice_vs_preference.csv", index=False)
    TS = np.arange(1, NT + 1)
    CURVE = pd.DataFrame([dict(domain=r.domain, model=r.model, T=T, sigma_over_sqrtT=r.sigma / np.sqrt(T))
                          for r in MAIN.itertuples() for T in TS])
    CURVE.to_csv(f"{OUT}/sigma_over_sqrtT.csv", index=False)

    plt = fig_style()                                                   # the main figure: sigma / sqrt(T)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, dom in zip(axes, DOMS):
        for r in MAIN[MAIN.domain == dom].itertuples():
            ax.plot(TS, r.sigma / np.sqrt(TS), color=COLORS[r.model], lw=2, label=f"{r.model} (sigma {r.sigma:.2f})")
        for lvl, ls in ((0.5, "--"), (0.25, ":")):
            ax.axhline(lvl, color="#52514e", ls=ls, lw=1)
            ax.text(25.4, lvl * 1.02, f"{lvl}", va="bottom", ha="left", color="#52514e", fontsize=8)
        ax.axhline(HW_NOISE / np.sqrt(2), color="#c0392b", lw=1, alpha=0.6)
        ax.text(25.4, HW_NOISE / np.sqrt(2) * 1.02, "0.35", color="#c0392b", fontsize=8, va="bottom")
        ax.set_yscale("log")
        ax.set_yticks([0.2, 0.5, 1, 2], ["0.2", "0.5", "1", "2"])
        ax.minorticks_off()
        ax.set_xlim(0, 27.5)
        ax.set_xlabel("templates T")
        ax.set_title(DNAME[dom])
        ax.legend(loc="upper right", fontsize=8)
    axes[0].set_ylabel("noise of the mean D over T templates (sigma / sqrt T)")
    fig.tight_layout()
    fig.savefig(f"{OUT}/sigma_over_sqrtT.png", dpi=150)

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)        # per-template shift
    for ax, dom in zip(axes, DOMS):
        for m in MODELS:
            p = PER[(PER.domain == dom) & (PER.model == m)]
            if len(p):
                ax.plot(p.template, p.mean_abs_shift / p.mean_abs_shift.median(), "o-", color=COLORS[m], lw=1.2,
                        ms=4, label=m)
        for t in CHOICE:
            ax.axvspan(t - 0.4, t + 0.4, color="#e1e0d9", zorder=0)
        ax.axhline(2, color="#52514e", ls="--", lw=1)
        ax.set_title(f"{DNAME[dom]}: how far each template's D is from the rest (1 = the median template)")
        ax.set_ylabel("shift / median shift")
        ax.legend(fontsize=8, ncol=4)
    axes[1].set_xlabel("template (grey: choice-framed, 8 / 16 / 20)")
    axes[1].set_xticks(range(NT))
    fig.tight_layout()
    fig.savefig(f"{OUT}/per_template_shift.png", dpi=150)

    # 7: the regular runs again, with the measured sigma of the model
    todo = [(d, m, float(MAIN[(MAIN.domain == d) & (MAIN.model == m)].sigma.iloc[0]),
             float(MAIN[(MAIN.domain == d) & (MAIN.model == m)].sigma_S.iloc[0]))
            for d in DOMS for m in BIG3 if ((MAIN.domain == d) & (MAIN.model == m)).any()]
    if todo and "--no-redo" not in sys.argv:
        with Pool(len(todo)) as p:
            NEW = pd.DataFrame([r for rows in p.map(redo, todo) for r in rows])
        NEW.to_csv(f"{OUT}/redo_tasks_1_2_9.csv", index=False)
    print("done")
