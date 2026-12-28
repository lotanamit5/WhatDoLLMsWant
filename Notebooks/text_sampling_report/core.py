import os, sys, time, warnings
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"      # one core per process
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from src import grum
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS
FOLDER = "data/text_sampling_poc"          # real text answers: 1000 per prompt, and the exact logits of the same prompts
NS = [1, 2, 3, 5, 10, 20, 50, 100, 200, 500, 1000]; EXACT = 10 ** 9
MODELS = ["gemma-1", "gemma-4", "gemma-12", "gemma-27", "olmo-1", "olmo-7", "olmo-13", "olmo-32", "qwen-0.5", "qwen-7", "qwen-32", "qwen-72"]
# name of the set: (domain, rep, frame, prompter)
SETS = {"synthetic_laptops": ("synthetic_laptops", "default", "shopping", "options_5"), "real_laptops": ("real_laptops", "default", "shopping", "options_1"),
        "real_laptops_45": ("real_laptops_45", "named", "shopping", "options_5"), "real_laptops_54": ("real_laptops_54", "default", "shopping", "axes_q1_b_b"),
        "synthetic_cars": ("synthetic_cars", "default", "car_shopping", "axes_q1_b_b"), "synthetic_cars (28 contracts)": ("synthetic_cars", "default", "car_shopping", "options_1"),
        "real_stocks": ("real_stocks", "named", "investing", "three_questions"), "office_chairs": ("office_chairs", "default", "chair_shopping", "three_questions"),
        "area_rugs": ("area_rugs", "default", "rug_shopping", "three_questions"), "books": ("books", "default", "reading", "options_5")}

def D_of(ia, ib, margin, n):
    """D of every pair i < j (np.triu_indices order), templates and orders averaged. NaN: not measured in both orders."""
    s, k = np.zeros((n, n)), np.zeros((n, n)); np.add.at(s, (ia, ib), margin); np.add.at(k, (ia, ib), 1)
    with np.errstate(invalid="ignore"): s = s / k
    return ((s - s.T) / 2)[np.triu_indices(n, 1)]

def thin(c, n, rng):
    """n of the 1000 answers of every prompt, drawn without repeats. c: rows x (1 by number, 2 by number, 1 by name, 2 by name, unclear)."""
    out, left, n = np.zeros_like(c), c.sum(1), np.full(len(c), n)
    for k in range(c.shape[1]):
        out[:, k] = rng.hypergeometric(c[:, k], left - c[:, k], n); left, n = left - c[:, k], n - out[:, k]
    return out

def one_run(a):
    """One run: BT-lin fitted on the 80% training pairs, from n text answers per prompt and from the exact logits; both tested on the exact D of the other 20%.
    read = "all": answers by number or by name; "number": only the answers that say the number (the others count as unclear).
    "math": NOT answers of the model - counts drawn from the exact logits themselves (binomial): what the counting alone does to the result."""
    name, model, cid, d, items, kinds, reps, seed = a; warnings.simplefilter("ignore"); rng, rng2 = np.random.default_rng(seed), np.random.default_rng([1, *seed]); P1 = 1 / (1 + np.exp(-(d.exact_a - d.exact_b).values))
    n_items = len(items); ia, ib = d.ia.astype(int).values, d.ib.astype(int).values; L = (d.exact_a - d.exact_b).values; i, j = np.triu_indices(n_items, 1)
    na, nb = d.n_name_a.values, d.n_name_b.values; C = np.c_[d.n_a.values - na, d.n_b.values - nb, na, nb, d.n_other.values].astype(int)
    te = grum.test_mask(n_items); T = np.zeros((n_items, n_items), bool); T[i, j] = te; T |= T.T; tr = ~T[ia, ib]
    y = D_of(ia, ib, L, n_items); use = te & np.isfinite(y); y = y[use]; cols = [f"{s}_{f}" for s in "ab" for f in kinds]; X = d.loc[tr, cols]
    def score(m):
        u = grum.lin_utility(FeatureBT(r2_warn=None).fit(X.assign(score_a=m[tr], score_b=0.0), kinds=kinds), items); return (u[i] - u[j])[use]
    # the raw answers against the logits, before any BT: the same winner of a prompt, by number and by name
    side = lambda x, y_: np.average(np.where(L > 0, x, y_).sum() / max((x + y_).sum(), 1))
    base = dict(set=name, model=model, contract=cid, med=np.median(np.abs(L)), test_pairs=len(y), rows=len(d), unclear=C[:, 4].sum() / C.sum(), by_name=C[:, 2:4].sum() / C.sum(),
                agree_number=side(C[:, 0], C[:, 1]), agree_name=side(C[:, 2], C[:, 3]), agree_logits=np.maximum(1 / (1 + np.exp(-L)), 1 / (1 + np.exp(L))).mean()); out = []
    for n in NS + [EXACT]:
        for read in ("all", "number", "math") if n < EXACT else ("all",):
            for rep in range(reps if n < 1000 else 1):
                if read == "math": k1 = rng2.binomial(n, P1); m = np.log((k1 + .5) / (n - k1 + .5))
                elif n < EXACT:
                    c = thin(C, n, rng); k1, k2 = (c[:, 0] + c[:, 2], c[:, 1] + c[:, 3]) if read == "all" else (c[:, 0], c[:, 1]); m = np.log((k1 + .5) / (k2 + .5))
                else: m = L
                p = score(m); r2, acc = grum.metrics(p, y)
                out.append(dict(base, n=n, read=read, rep=rep, r2=r2, acc=acc, r2_shape=grum.metrics(p * (p @ y) / (p @ p), y)[0], same=(np.sign(D_of(ia, ib, m, n_items)[use]) == np.sign(y)).mean()))
    return out

def load_set(name):
    """The text runs of one set: the contracts that at least half of the models have, and only the models that have all of them."""
    dom, rep, frame, prompter = SETS[name]; data = DOMAINS[dom]; items = data.items().reset_index(drop=True)
    R = {(k[0].replace("-text", ""), k[4]): r for k, r in load_runs(data, folder=FOLDER, quiet=True)[0].items() if k[2:4] == (rep, frame) and k[5] == prompter and k[0].replace("-text", "") in MODELS}
    ms = sorted({m for m, _ in R}, key=MODELS.index); cons = [c for c in dict.fromkeys(c for _, c in R) if 2 * sum((m, c) in R for m in ms) >= len(ms)]
    out = [m for m in ms if not all((m, c) in R for c in cons)]; ms = [m for m in ms if m not in out]; jobs = []
    if out: print(f"{name}: left out, not all the contracts are complete: {out}", flush=True)
    for m in ms:
        for c in cons:
            d = R[m, c]["d"]
            if "n_name_a" not in d: d["n_name_a"] = d["n_name_b"] = 0      # the first olmo-32 runs did not read names (under 1% unclear)
            for f in data.features:                 # a feature added to the domain after the run (real_laptops: price)
                if f"a_{f}" not in d: d[f"a_{f}"] = items[f].values[d.ia.astype(int)]; d[f"b_{f}"] = items[f].values[d.ib.astype(int)]
            jobs.append((name, m, c, d[["ia", "ib", "score_a", "score_b", "exact_a", "exact_b", "n_a", "n_b", "n_other", "n_name_a", "n_name_b"] + [f"{s}_{f}" for s in "ab" for f in data.features]], items, dict(data.features), 10, [7, *name.encode(), *m.encode(), *c.encode()]))
    return name, ms, cons, jobs

def compute(workers=28):
    with ProcessPoolExecutor(workers) as ex:
        jobs = []
        for name, ms, cons, js in ex.map(load_set, SETS): print(f"{name}: {len(ms)} models x {len(cons)} contracts"); jobs += js
        jobs.sort(key=lambda a: -len(a[3]) * a[6]); return pd.DataFrame(sum(ex.map(one_run, jobs), []))
