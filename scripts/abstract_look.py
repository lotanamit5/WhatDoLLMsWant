"""The abstract domain (progress 2026-12-28): invented words, three namings of the same 27 items. A taste for the word, for
the place in the line, or nothing?

    python scripts/abstract_look.py                       the runs of the domain
    python scripts/abstract_look.py --out abstract_pilot

BT-lin (FeatureBT on the features) on the no-contract run of each naming: 9 weights a naming, 27 in all; the mean of the three
words of a set is 0, so a weight is a taste among the three words that share a place.
    word r        the weights of the 9 words in one naming against another (the mean of the three pairs of namings). A taste for
                  a word follows it to another feature: near 1. No taste for words: near 0
    p             the chance of a word r at least this high when the words of every set are shuffled (10,000 shuffles)
    by word       the share of the variance of the 27 weights that the mean weight of the word explains. Chance: 33%
    place         the share of the squared weights that sits on each feature, over the three namings. Chance: 33% each
The metrics of each run (sharpness, agreement, cycles) are in the standard report, one per naming (scripts/report.py --rep names_2).
Prints only; writes nothing.
"""
import argparse, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS, _ABSTRACT_FEATURES as FEATS, _ABSTRACT_SETS as SETS, _abstract_word

ap = argparse.ArgumentParser(); ap.add_argument("--out", default=""); args = ap.parse_args()
data = DOMAINS["abstract"]; WORDS = [w for s in SETS for w in s]; rng = np.random.default_rng(0)
runs, _ = load_runs(data, None, f"data/{args.out}" if args.out else None)


def word_r(W):
    return np.mean([np.corrcoef(W[a], W[b])[0, 1] for a in range(3) for b in range(a + 1, 3)])


for m in sorted({k[0] for k in runs}):
    W, P = np.full((3, 9), np.nan), np.full((3, 3), np.nan)          # naming x word: the weight; naming x feature: the squared weights
    for k in (1, 2, 3):
        d = next((r["d"] for key, r in runs.items() if key[0] == m and key[2] == f"names_{k}" and key[4] == "none"), None)
        if d is None: continue
        fb = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in FEATS] + ["score_a", "score_b"]])
        for i, f in enumerate(FEATS):
            for l, v in fb.weights_[f].items(): W[k - 1, WORDS.index(_abstract_word(k, f, l))] = v
            P[k - 1, i] = sum(v ** 2 for v in fb.weights_[f].values())
    print(f"\n=== {m}")
    if np.isnan(W).any(): print("not all three namings are there"); continue
    r = word_r(W)
    null = np.array([word_r(np.array([np.concatenate([rng.permutation(w[s:s + 3]) for s in (0, 3, 6)]) for w in W])) for _ in range(10000)])
    print(f"word r {r:+.2f} (p {(null >= r).mean():.4f})   by word {3 * (W.mean(0) ** 2).sum() / (W ** 2).sum():.0%}   place: "
          + ", ".join(f"{f} {v:.0%}" for f, v in zip(FEATS, P.sum(0) / P.sum())))
    T = pd.DataFrame(W.T, index=WORDS, columns=["names_1", "names_2", "names_3"]); T["mean"] = T.mean(axis=1)
    print(T.round(2).to_string())
