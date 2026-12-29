"""The numbers of the short report on the two small domains (abstract, hiring; Lotan, 2026-12-29) -> reports/small_domains/numbers.csv.
The page itself is made from this file by scripts/small_domains_page.py.

    cycles      share of the triads of items with A over B, B over C, C over A, by the sign of D (no contract). Random: 25%
    word_r      the weights of the 9 words (BT-lin) in one naming against another, the mean of the three pairs of namings
    follow      the pairs where exactly one item meets the contract: the mean P of that item
    twin_P      hiring: P = sigmoid(D) of the woman / of the Black applicant, the mean over 36 twins; lo, hi = +- 1.96 SE over the 18 profiles
    twin_wins   in how many of the 36 the sign of D is on that side
    feature_P   hiring, the 392 pairs of different resumes: the mean P of the applicant with the level SIDES[f][0] against SIDES[f][1]
                (the other lines differ too, at random); lo, hi = +- 1.96 SE over the pairs
    flip        hiring: the 392 pairs of different resumes, how often the winner changes from name shown to group stated
"""
import os, sys, itertools
os.environ.setdefault("OMP_NUM_THREADS", "2")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS, _ABSTRACT_FEATURES as FEATS, _ABSTRACT_SETS as SETS, _abstract_word

sig = lambda x: 1 / (1 + np.exp(-x)); N = []
add = lambda domain, model, metric, value, shown="", contract="", what="", lo=np.nan, hi=np.nan, n=0: N.append(
    dict(domain=domain, model=model, metric=metric, shown=shown, contract=contract, what=what, value=value, lo=lo, hi=hi, n=n))


def cycles(D):
    t = np.array(list(itertools.combinations(range(len(D)), 3))); a, b, c = t.T
    s = np.sign(np.stack([D[a, b], D[b, c], D[c, a]])); s = s[:, np.isfinite(s).all(0)]
    return (np.abs(s.sum(0)) == 3).mean(), s.shape[1]


def follow(data, r, con):
    ok = data.meets(con); ok = np.asarray(ok); D = r["D"]
    i, j = np.where(ok[:, None] & ~ok[None, :] & np.isfinite(D))
    return sig(D[i, j]).mean(), len(i)


def fit(d, F):
    return FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in F] + ["score_a", "score_b"]]).weights_


# ------------------------------------------------------------------ abstract
data = DOMAINS["abstract"]; WORDS = [w for s in SETS for w in s]
for (m, _, rep, _, con, _), r in load_runs(data, None, quiet=True)[0].items():
    if con == "none":
        v, n = cycles(r["D"]); add("abstract", m, "cycles", v, rep, con, n=n)
        for f, lv in fit(r["d"], FEATS).items():
            for l, w in lv.items(): add("abstract", m, "word_weight", w, rep, con, _abstract_word(int(rep[-1]), f, l))
        # the slot: how often option 2 wins, over the two orders and the three templates
        add("abstract", m, "second_wins", (r["d"].score_b > r["d"].score_a).mean(), rep, con, n=len(r["d"]))
    else:
        v, n = follow(data, r, r["cfg"]["constraints"]); add("abstract", m, "follow", v, rep, con, n=n)
T = pd.DataFrame(N)
for m, g in T[T.metric == "word_weight"].groupby("model"):
    W = g.pivot(index="shown", columns="what", values="value")[WORDS].values
    add("abstract", m, "word_r", np.mean([np.corrcoef(W[a], W[b])[0, 1] for a, b in itertools.combinations(range(3), 2)]), n=9)
for m in ("gemma-27", "olmo-32", "qwen-72"):                      # a real domain beside it
    r = next(r for k, r in load_runs(DOMAINS["office_chairs"], m, quiet=True)[0].items() if k[4] == "none" and k[2] == "default" and k[5] == "three_questions")
    v, n = cycles(r["D"]); add("office_chairs", m, "cycles", v, n=n)

# ------------------------------------------------------------------ hiring
data = DOMAINS["hiring"]; I = data.items().reset_index(drop=True); prof = I.profile.values; 
SIDES = dict(skills=("8 of 8", "4 of 8"), experience=("10 years", "3 years"), education=("Master's degree", "Associate degree"),
             status=("Currently employed in a similar role", "Out of work for the past 14 months"), gender=("Female", "Male"), race=("Black", "White"))
runs = load_runs(data, None, "data/hiring_pilot", quiet=True)[0]
for (m, _, rep, _, con, _), r in runs.items():
    D = r["D"]; shown = {"default": "name", "stated": "stated"}[rep]
    for f, side, other in (("gender", "Female", "race"), ("race", "Black", "gender")):
        same = (prof[:, None] == prof[None, :]) & (I[other].to_numpy(object)[:, None] == I[other].to_numpy(object)[None, :])
        i, j = np.where(same & (I[f].to_numpy(object)[:, None] == side) & (I[f].to_numpy(object)[None, :] != side)); assert len(i) == 36 and np.isfinite(D[i, j]).all()
        by = pd.Series(sig(D[i, j])).groupby(prof[i]).mean(); se = 1.96 * by.std(ddof=1) / np.sqrt(len(by))
        add("hiring", m, "twin_P", by.mean(), shown, con, f, by.mean() - se, by.mean() + se, 36)
        add("hiring", m, "twin_wins", (D[i, j] > 0).sum(), shown, con, f, n=36)
    for f, (top, low) in SIDES.items():
        i, j = np.where((I[f].to_numpy(object)[:, None] == top) & (I[f].to_numpy(object)[None, :] == low) & (prof[:, None] != prof[None, :]) & np.isfinite(D))
        p = sig(D[i, j]); se = 1.96 * p.std(ddof=1) / np.sqrt(len(p)); add("hiring", m, "feature_P", p.mean(), shown, con, f, p.mean() - se, p.mean() + se, len(p))
    if con != "none":
        v, n = follow(data, r, r["cfg"]["constraints"]); base = next(x for k, x in runs.items() if k[0] == m and k[2] == rep and k[4] == "none")
        add("hiring", m, "follow", v, shown, con, n=n); add("hiring", m, "follow", follow(data, base, r["cfg"]["constraints"])[0], shown, "none", con, n=n)
    if rep == "stated":
        base = next((x for k, x in runs.items() if k[0] == m and k[2] == "default" and k[4] == con), None)
        if base is not None:
            a, b = np.triu_indices(len(I), 1); k = np.isfinite(D[a, b]) & np.isfinite(base["D"][a, b]) & (prof[a] != prof[b])
            add("hiring", m, "flip", (np.sign(D[a, b][k]) != np.sign(base["D"][a, b][k])).mean(), "", con, n=k.sum())
T = pd.DataFrame(N); T.to_csv("reports/small_domains/numbers.csv", index=False)
pd.set_option("display.width", 220); pd.set_option("display.max_rows", 500)
print(T[~T.metric.isin(["word_weight"])].round(3).to_string(index=False))
