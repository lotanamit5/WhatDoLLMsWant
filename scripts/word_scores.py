"""How probable is a word of the abstract domain for the model, and does that explain the taste for it (Lotan, 2026-12-28)?
A score = the log-probability the model gives to the word itself (the sum over its two tokens). No question, no pairs.

    python scripts/word_scores.py score <model> [cache folder]     one GPU of 96 GB; qwen-72 leaves a part on the CPU
    python scripts/word_scores.py look                             the scores against the BT-lin weights of data/abstract

Three scores, in figs/abstract/word_scores_<model>.csv:
    alone    the word at the start of a text, nothing before it
    chat     the word as the whole message of the user, in the chat template of the model
    place    the word where it stands in the item, inside the prompt of the experiment ("Option 1: nerut: temof, ..."); the mean of
             the three question templates and of the 9 items that have it. One number per naming and word (27)
    line     the same for the whole line of an item: one number per naming and item (81)
A weight is known only against the two other words of its set, so the scores are centred in each set of three too.
"""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "4")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT); os.chdir(ROOT)
import itertools
import numpy as np, pandas as pd
from src.domains import DOMAINS, _ABSTRACT_FEATURES as FEATS, _ABSTRACT_SETS as SETS, _abstract_word
from src.parts import PROMPTERS

OUT, WORDS, data = "figs/abstract", [w for s in SETS for w in s], DOMAINS["abstract"]
IDS = {"gemma-27": "google/gemma-3-27b-it", "olmo-32": "allenai/OLMo-2-0325-32B-Instruct", "qwen-72": "Qwen/Qwen2.5-72B-instruct"}


def score(model, cache):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from src.agent import InstructedHFAgent
    tok = AutoTokenizer.from_pretrained(IDS[model], cache_dir=cache)
    net = AutoModelForCausalLM.from_pretrained(IDS[model], cache_dir=cache, dtype=torch.bfloat16, device_map="auto",
                                               max_memory={0: "84GiB", "cpu": "120GiB"}).eval()
    agent = InstructedHFAgent.with_model(net, tok); tok.padding_side = "right"; tok.pad_token = tok.pad_token or tok.eos_token
    start = tok.bos_token or "<|endoftext|>"; assert len(tok.encode(start, add_special_tokens=False)) == 1

    def spans(texts, wanted):
        "wanted[i] = [(name, from, to)], characters of texts[i] -> [{name: the summed log-probability of these characters}]"
        out = []
        for b in range(0, len(texts), 27):
            enc = tok(texts[b:b + 27], return_tensors="pt", padding=True, add_special_tokens=False, return_offsets_mapping=True)
            off = enc.pop("offset_mapping"); ids = enc["input_ids"]
            with torch.no_grad(): lp = net(**enc.to(net.device)).logits[:, :-1].float().log_softmax(-1).cpu()
            lp = lp.gather(-1, ids[:, 1:, None])[..., 0]
            for i, want in enumerate(wanted[b:b + 27]):
                row = {}
                for name, x, y in want:
                    t = [k for k, (p, q) in enumerate(off[i].tolist()) if q > x and p < y and q > p]
                    assert off[i][t[0]][0] in (x, x - 1) and off[i][t[-1]][1] == y, (name, texts[b + i][x:y], off[i][t].tolist())
                    row[name], row[name + "_n"] = float(lp[i, [k - 1 for k in t]].sum()), len(t)
                out.append(row)
        return out

    rows = []
    r = spans([f"{start} {w}" for w in WORDS + FEATS], [[("s", len(start) + 1, len(start) + 1 + len(w))] for w in WORDS + FEATS])
    rows += [dict(kind="alone", what=w, score=x["s"], tokens=x["s_n"]) for w, x in zip(WORDS + FEATS, r)]
    T = [agent._convert_to_chat_template(w) for w in WORDS + FEATS]
    r = spans(T, [[("s", t.rindex(w), t.rindex(w) + len(w))] for t, w in zip(T, WORDS + FEATS)])
    rows += [dict(kind="chat", what=w, score=x["s"], tokens=x["s_n"]) for w, x in zip(WORDS + FEATS, r)]
    items, p = data.items().to_dict("records"), PROMPTERS["three_questions"]
    for k in (1, 2, 3):
        T, W = [], []
        for t in range(3):
            for i, a in enumerate(items):
                x = agent._convert_to_chat_template(p.build(data, f"names_{k}", "bare", {}, a, items[(i + 1) % 27], (t, 0))[0])
                at = x.index("Option 1: " + a[f"text_{k}"]) + len("Option 1: "); T.append(x)
                W.append([("line", at, at + len(a[f"text_{k}"]))]
                         + [(f, (s := x.index(f"{f}: ", at) + len(f) + 2), s + 5) for f in FEATS])
        r = pd.DataFrame(spans(T, W)); r["id"] = [a["id"] for _ in range(3) for a in items]
        for f in FEATS:
            r["w"] = [_abstract_word(k, f, a[f]) for _ in range(3) for a in items]
            rows += [dict(kind="place", naming=k, feature=f, what=w, score=v, tokens=r[f + "_n"].max()) for w, v in r.groupby("w")[f].mean().items()]
        rows += [dict(kind="line", naming=k, what=i, score=v, tokens=r.line_n.max()) for i, v in r.groupby("id").line.mean().items()]
    os.makedirs(OUT, exist_ok=True); pd.DataFrame(rows).to_csv(f"{OUT}/word_scores_{model}.csv", index=False)
    print(pd.DataFrame(rows).query("kind in ('alone', 'chat')").pivot(index="what", columns="kind", values="score").round(1).to_string())


def look():
    from src.auxiliary import load_runs
    from src.bt import FeatureBT
    runs, _ = load_runs(data); rng = np.random.default_rng(0); perms = np.array(list(itertools.permutations(range(3))))
    cen = lambda x: x - x.mean(-1, keepdims=True)                       # the last axis = the three words of one set
    r_of = lambda a, b: np.corrcoef(cen(a).ravel(), cen(b).ravel())[0, 1]

    def p_of(a, b, n=20000):                                            # both sides: shuffle the three words of every set
        r = abs(r_of(a, b)); sh = a.reshape(-1, 3)
        return np.mean([abs(r_of(np.take_along_axis(sh, perms[rng.integers(6, size=len(sh))], 1), b.reshape(-1, 3))) >= r - 1e-12 for _ in range(n)])

    for m in IDS:
        if not os.path.isfile(f"{OUT}/word_scores_{m}.csv"): continue
        S = pd.read_csv(f"{OUT}/word_scores_{m}.csv"); W, U = np.full((3, 3, 3), np.nan), np.full((3, 27), np.nan)    # naming, set, word
        for k in (1, 2, 3):
            run = runs.get((m, "abstract", f"names_{k}", "bare", "none", "three_questions"))
            if run is None: continue
            d = run["d"]; fb = FeatureBT(r2_warn=None).fit(d[[f"{p}_{f}" for p in "ab" for f in FEATS] + ["score_a", "score_b"]])
            for f in FEATS:
                for l, v in fb.weights_[f].items():
                    n = WORDS.index(_abstract_word(k, f, l)); W[k - 1, n // 3, n % 3] = v
            D = run["D"]; U[k - 1] = np.nanmean(np.where(np.eye(27, dtype=bool), np.nan, D), 1)
        if np.isnan(W).any(): print(f"\n=== {m}: not all three namings are there"); continue
        print(f"\n=== {m}"); taste = W.mean(0)
        one = {c: S[S.kind == c].set_index("what").score.astype(float).loc[WORDS].values.reshape(3, 3) for c in ("alone", "chat")}
        pl = S[S.kind == "place"]; place = np.array([[[pl[(pl.naming == k) & (pl.what == w)].score.iloc[0] for w in s] for s in SETS] for k in (1, 2, 3)])
        for c, x in one.items(): print(f"{c:6} against the taste for the word (9 words): r {r_of(x, taste):+.2f}  p {p_of(x, taste):.3f}")
        print(f"place  against the mean taste (9 words):             r {r_of(place.mean(0), taste):+.2f}  p {p_of(place.mean(0), taste):.3f}")
        print(f"place  against the weight in that place (27):        r {r_of(place, W):+.2f}  p {p_of(place, W):.3f}   per naming "
              + ", ".join(f"{r_of(place[k], W[k]):+.2f}" for k in range(3)))
        ln = S[S.kind == "line"]; L = np.array([ln[ln.naming == k].sort_values("what", key=lambda x: x.astype(int)).score.values for k in (1, 2, 3)])
        print("line   against the score of the item (27 items):     r per naming " + ", ".join(f"{np.corrcoef(L[k], U[k])[0, 1]:+.2f}" for k in range(3)))
        T = pd.DataFrame(dict(set=np.repeat([1, 2, 3], 3), alone=one["alone"].ravel(), chat=one["chat"].ravel(), place=place.mean(0).ravel(), taste=taste.ravel()), index=WORDS)
        print(T.round(2).to_string())


if __name__ == "__main__":
    score(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None) if sys.argv[1] == "score" else look()
