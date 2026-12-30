"""The same number of answers: new pairs, or more versions (order x wording) of the same pairs, or the same question again? Tested on the exact logits of the held-out pairs."""
import sys; exec(open(sys.argv[2]).read().split('if __name__ == "__main__":')[0])      # calc.py; argv[1] = core.py
def go(a):
    name, model, cid, d, items, kinds, *_ = a; warnings.simplefilter("ignore"); rng = np.random.default_rng([31, *name.encode(), *model.encode(), *cid.encode()]); N = len(items); Z = grum.encode(items, kinds)[0]
    ia, ib = d.ia.astype(int).values, d.ib.astype(int).values; L = (d.exact_a - d.exact_b).values; C = d[["n_a", "n_b", "n_other"]].values.astype(int); i, j = np.triu_indices(N, 1)
    te = grum.test_mask(N); T = np.zeros((N, N), bool); T[i, j] = te; T |= T.T; tr = np.flatnonzero(~T[ia, ib]); y = D_of(ia, ib, L, N); use = te & np.isfinite(y); y = y[use]
    X = np.c_[np.ones(len(d)), Z[ia] - Z[ib]]; Zc = Z - Z.mean(0); Sp = np.zeros((X.shape[1],) * 2); Sp[1:, 1:] = Zc.T @ Zc; G = np.c_[np.zeros(len(i)), Z[i] - Z[j]][use]
    pid = (np.minimum(ia, ib) * N + np.maximum(ia, ib))[tr]; rows = pd.Series(tr).groupby(pid).apply(np.array); v = int(rows.map(len).median()); rows = [r for r in rows if len(r) == v]; out = []
    if v < 6: return []
    for M in (300, 600):
        for rep in range(20):
            o = rng.permutation(len(rows)); k = M // v; one_each = lambda ps: np.array([rng.choice(rows[p]) for p in ps])
            plans = {"new pairs, one version each": (one_each(o[:M]), 1), "random questions (the report)": (rng.choice(tr, M, replace=False), 1), "few pairs, all versions": (np.concatenate([rows[p] for p in o[:k]]), 1), "few questions, asked again": (one_each(o[:k]), v)}
            for h, (r, n) in plans.items():
                c = spread_draw(C[r], np.full(len(r), n), rng); u = G @ fit_counts(X[r], c[:, 0].astype(float), c[:, 1].astype(float), Sp); r2, acc = grum.metrics(u, y); sg = lambda x: 1 / (1 + np.exp(-np.clip(x, -700, 700))); r2p = 1 - ((sg(y) - sg(u)) ** 2).sum() / ((sg(y) - .5) ** 2).sum()
                out.append(dict(set=name, model=model, contract=cid, v=v, M=M, how=h, pairs=len(np.unique(np.minimum(ia, ib)[r] * N + np.maximum(ia, ib)[r])), questions=len(r), answers=n * len(r), acc=100 * acc, r2=r2, r2p=r2p))
    return out
if __name__ == "__main__":
    with ProcessPoolExecutor(26) as ex: J = [j for x in ex.map(load_set, DOMS) for j in x[3] if j[1] in MS]; R = pd.DataFrame(sum(ex.map(go, J), []))
    key = ["set", "model", "contract", "v", "M", "how"]; g = R.groupby(key)[["pairs", "questions", "answers", "acc", "r2", "r2p"]].mean().reset_index(); print(g.groupby(["set"]).agg(v=("v", "first"), n=("M", "size"))); print(g.groupby(["M", "how"])[["pairs", "questions", "answers", "acc", "r2", "r2p"]].mean().round(3).to_string()); print(g.groupby(["M", "how"]).size().iloc[0], "runs")
    for M, x in ((300, "acc"), (600, "acc"), (300, "r2p"), (600, "r2p")):
        W = g[g.M == M].pivot_table(index=["set", "model", "contract"], columns="how", values=x); b = W["few pairs, all versions"]; print(M, x, "new pairs > few pairs:", (W["new pairs, one version each"] > b).sum(), "| few pairs all versions > asked again:", (b > W["few questions, asked again"]).sum(), "of", len(W))
    print(g[g.M == 600].pivot_table(index="set", columns="how", values="acc").round(1).to_string())
