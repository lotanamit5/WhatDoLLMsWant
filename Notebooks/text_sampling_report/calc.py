"""Numbers of the short report on text sampling. Ground truth = the exact logits, everywhere. Real stored answers only, drawn without repeats.
4 models x 6 domains x (no contract + one contract) = 48 runs. BT learned on the questions of 80% of the pairs, tested on the exact logits of the other 20%.
Run from the repo root:  PYTHONPATH=. python Notebooks/text_sampling_report/calc.py Notebooks/text_sampling_report/core.py <out folder>   (20 s, the project env)
Then figs.py <out folder> and build.py <out folder> <pdf>, in an env with matplotlib 3.11 and weasyprint (not the project env)."""
import sys; exec(open(sys.argv[1]).read())
from scipy.special import betainc; from scipy.stats import norm
from src.bt import fit_counts, PRIOR
DOMS = {"synthetic_laptops": "synthetic_laptops", "real_laptops": "real_laptops", "synthetic_cars (28 contracts)": "synthetic_cars", "office_chairs": "office_chairs", "area_rugs": "area_rugs", "books": "books"}
MS = ["olmo-32", "gemma-27", "qwen-32", "qwen-72"]
STEPS = np.unique(np.round(100 * 1.35 ** np.arange(20)).astype(int)); GRID = [300, 1000, 3000, 10000]; REPS = 10; CAP = 200
def spread_draw(C, n, rng):
    """n[r] of the stored answers of question r, without repeats. C: (option 1, option 2, unclear)."""
    out, left, n = np.zeros_like(C), C.sum(1), n.copy()
    for k in range(3): out[:, k] = rng.hypergeometric(C[:, k], left - C[:, k], n); left, n = left - C[:, k], n - out[:, k]
    return out
def until_sure(C, rng, level=.95, cap=CAP):
    """Ask every question until the leader is the winner with a chance of `level` (Beta(1,1)), at most cap answers -> counts at the stop."""
    left, got, on = C.copy(), np.zeros_like(C), np.ones(len(C), bool)
    for _ in range(cap):
        r = rng.random(len(C)) * left.sum(1); k = np.where(r < left[:, 0], 0, np.where(r < left[:, 0] + left[:, 1], 1, 2)); q = np.flatnonzero(on)
        left[q, k[q]] -= 1; got[q, k[q]] += 1; hi, lo = got[:, :2].max(1), got[:, :2].min(1); on &= betainc(lo + 1., hi + 1., .5) < level
        if not on.any(): break
    return got
def one(a):
    name, model, cid, d, items, kinds, *_ = a; warnings.simplefilter("ignore"); rng = np.random.default_rng([21, *name.encode(), *model.encode(), *cid.encode()]); n_it = len(items); Z = grum.encode(items, kinds)[0]
    ia, ib = d.ia.astype(int).values, d.ib.astype(int).values; L = (d.exact_a - d.exact_b).values; C = d[["n_a", "n_b", "n_other"]].values.astype(int); i, j = np.triu_indices(n_it, 1)
    te = grum.test_mask(n_it); T = np.zeros((n_it, n_it), bool); T[i, j] = te; T |= T.T; tr = np.flatnonzero(~T[ia, ib]); y = D_of(ia, ib, L, n_it); use = te & np.isfinite(y); y = y[use]
    X = np.c_[np.ones(len(d)), Z[ia] - Z[ib]]; Zc = Z - Z.mean(0); Sp = np.zeros((X.shape[1],) * 2); Sp[1:, 1:] = Zc.T @ Zc; G = np.c_[np.zeros(len(i)), Z[i] - Z[j]]; Gt = G[use]
    base = dict(set=DOMS[name], model=model, contract=cid, Q=len(tr), pairs=len(y), items=n_it, templates=d.template_idx.nunique() if "template_idx" in d else 0); out, stop = [], []
    P2 = 1 / (1 + np.exp(-y)); Pm = .5 + D_of(ia, ib, 1 / (1 + np.exp(-L)) - .5, n_it)[use]; near = np.maximum(P2, 1 - P2) < .75
    r2p = lambda T, p: 1 - ((T - p) ** 2).sum() / ((T - .5) ** 2).sum()
    def test(b):
        u = Gt @ b; r2, acc = grum.metrics(u, y); p = 1 / (1 + np.exp(-np.clip(u, -700, 700))); ok = np.where(u == 0, .5, np.sign(u) == np.sign(y))
        return dict(r2=r2, acc=acc, r2p=r2p(P2, p), r2pm=r2p(Pm, p), acc_near=ok[near].mean() if near.any() else np.nan, near=near.mean(), rmse=np.sqrt(((P2 - p) ** 2).mean()))
    ls = lambda rows, m: np.linalg.lstsq(X[rows], m, rcond=None)[0]
    classic = lambda rows, c: fit_counts(X[rows], c[:, 0].astype(float), c[:, 1].astype(float), Sp); logit = lambda c: np.log((c[:, 0] + .5) / (c[:, 1] + .5))
    P = 1 / (1 + np.exp(-L[tr])); out.append(dict(base, M=0, rep=0, how="logits", **test(ls(tr, L[tr])))); out.append(dict(base, M=0, rep=0, how="logits, classic", **test(fit_counts(X[tr], P, 1 - P, Sp))))
    yp = D_of(ia, ib, L, n_it); q = np.flatnonzero(~te & np.isfinite(yp)); Pq = 1 / (1 + np.exp(-yp[q]))
    out.append(dict(base, M=0, rep=0, how="logits, CE per question", **test(fit_counts(X[tr], 1000 * P, 1000 * (1 - P), Sp)))); out.append(dict(base, M=0, rep=0, how="logits, CE per pair", **test(fit_counts(G[q], 1000 * Pq, 1000 * (1 - Pq), Sp + 1e-9 * np.eye(len(Sp))))))
    out.append(dict(base, M=0, rep=0, how="logits, OLS per pair", **test(np.linalg.lstsq(G[q], yp[q], rcond=None)[0])))
    out.append(dict(base, M=1000 * len(tr), rep=0, how="all, classic", **test(classic(tr, C[tr])))); out.append(dict(base, M=1000 * len(tr), rep=0, how="all, logit", **test(ls(tr, logit(C[tr])))))
    for M in GRID:
        for rep in range(REPS):
            for m in (1, 10, 100):
                k = min(len(tr), M // m)
                if m > 1 and M // m > len(tr): continue
                rows = rng.choice(tr, k, replace=False); n = np.full(k, M // k); n[:M - n.sum()] += 1; c = spread_draw(C[rows], n, rng)
                out.append(dict(base, M=M, rep=rep, how=f"classic x{m}", k=k, **test(classic(rows, c)))); out.append(dict(base, M=M, rep=rep, how=f"logit x{m}", k=k, **test(ls(rows, logit(c)))))
            rows = rng.permutation(tr)[:M // 4 + 1]; c = until_sure(C[rows], rng); s = np.cumsum(c.sum(1)); k = max(1, np.searchsorted(s, M, "right")); rows, c = rows[:k], c[:k]
            out.append(dict(base, M=M, rep=rep, how="classic, stop per question", k=k, spent=s[k - 1], **test(classic(rows, c)))); out.append(dict(base, M=M, rep=rep, how="logit, stop per question", k=k, spent=s[k - 1], **test(ls(rows, logit(c)))))
    for rep in range(REPS):                       # the rule for the whole run: random questions, one answer each
        o = rng.permutation(tr); c1 = spread_draw(C[o], np.ones(len(o), int), rng)
        for M in (*STEPS[STEPS < len(o)], len(o)):
            c = c1[:M]; g = c[:, 2] == 0; x, w = X[o[:M]][g], c[g, 0].astype(float); b = fit_counts(x, w, 1 - w, Sp); q = 1 / (1 + np.exp(-np.clip(x @ b, -500, 500))); u = G @ b
            Hi = np.linalg.pinv((x * (q * (1 - q))[:, None]).T @ x + PRIOR * Sp, rcond=1e-10, hermitian=True); lev = np.einsum("ij,jk,ik->i", x, Hi, x) * q * (1 - q); s = x * ((w - q) / np.sqrt(np.clip(1 - lev, .05, 1)))[:, None]
            se = np.sqrt(np.einsum("ij,jk,ik->i", G, Hi @ (s.T @ s) @ Hi, G)); stop.append(dict(base, rep=rep, M=M, hat=norm.cdf(-np.abs(u) / np.maximum(se, 1e-9))[np.abs(u) > 1e-9].mean(), **test(b)))
    # one question: P of the logits against the share in the text; the winner with a fixed number and with the stop rule
    p = 1 / (1 + np.exp(-L)); n = C[:, 0] + C[:, 1]; named = (d.n_name_a + d.n_name_b).values; quest = []
    cal = pd.DataFrame(dict(p=p, t=C[:, 0] / np.maximum(n, 1), n=n, other=C[:, 2], named=named, same=np.sign(L) == np.sign(C[:, 0] - C[:, 1]))).assign(**{k: base[k] for k in ("set", "model", "contract")})
    r = rng.choice(len(d), min(len(d), 3000), replace=False); c0, l0 = C[r], L[r]; sure = np.maximum(p, 1 - p)[r]
    def win(c, rule, x): 
        h = .5 * (1 + np.sign(c[:, 0] - c[:, 1]) * np.sign(l0)); quest.append(pd.DataFrame(dict(sure=sure, wrong=1 - h, n=c.sum(1), refuse=c0[:, 2] / c0.sum(1))).assign(rule=rule, x=x, **{k: base[k] for k in ("set", "model", "contract")}))
    for m in (1, 3, 5, 7, 9, 11, 15, 21, 31, 51, 75, 101, 151, 201, 301, 501, 999): win(spread_draw(c0, np.full(len(r), m), rng), "fixed", m)
    for lv in (.8, .9, .95, .99): win(until_sure(c0, rng, lv), "stop", lv)
    return pd.DataFrame(out), pd.DataFrame(stop), cal, pd.concat(quest)
if __name__ == "__main__":
    t = time.time()
    with ProcessPoolExecutor(26) as ex:
        J = [j for x in ex.map(load_set, DOMS) for j in x[3] if j[1] in MS]; J.sort(key=lambda a: -len(a[3])); print(len(J), "runs", round(time.time() - t), "s", flush=True)
        R = list(ex.map(one, J))
    for k, n in enumerate(("methods", "stop", "cal", "quest")): pd.concat([r[k] for r in R], ignore_index=True).to_pickle(f"{sys.argv[2]}/{n}.pkl")
    print(round(time.time() - t), "s")
