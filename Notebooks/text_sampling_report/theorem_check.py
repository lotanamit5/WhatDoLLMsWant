"""Check of the theorem on the stored answers. Population of a run = its pairs, each with K versions (order x wording); p_q, and the chance of a clear answer r_q, = the shares in the 1000 stored answers.
Run from the repo root:  PYTHONPATH=. python Notebooks/text_sampling_report/theorem_check.py Notebooks/text_sampling_report/core.py Notebooks/text_sampling_report/calc.py <out.pkl>
Score of an answer: s = clear * x (Y - sigma(x'w*)).  V = E Cov(s|q), D = E delta delta', G2 = E delta_q delta_q' over two different versions of a pair, H = E r sigma' x x'.
Predicted: Cov(w) = H^-1 [V + D + (m-1) D + m (k-1) G2] H^-1 / B.  Measured: B answers drawn from the stored shares, n = B/(km) pairs drawn with replacement, k versions without, m answers."""
import sys; exec(open(sys.argv[2]).read().split('if __name__ == "__main__":')[0])
DES = [(1, 1), (1, 2), (1, 10), (2, 1), ("K", 1)]
def go(a):
    name, model, cid, d, items, kinds, *_ = a; warnings.simplefilter("ignore"); rng = np.random.default_rng([41, *name.encode(), *model.encode(), *cid.encode()]); N = len(items); Z = grum.encode(items, kinds)[0]
    ia, ib = d.ia.astype(int).values, d.ib.astype(int).values; C = d[["n_a", "n_b", "n_other"]].values.astype(float); C /= C.sum(1, keepdims=True); X = np.c_[np.ones(len(d)), Z[ia] - Z[ib]]
    U, sv, Vt = np.linalg.svd(X, full_matrices=False); X = X @ Vt[sv > 1e-8 * sv[0]].T; back = Vt[sv > 1e-8 * sv[0]].T           # collinear features: an equivalent basis of full rank
    pid = np.minimum(ia, ib) * N + np.maximum(ia, ib); rows = pd.Series(np.arange(len(d))).groupby(pid).apply(np.array); K = int(rows.map(len).median()); R = np.array([r for r in rows if len(r) == K]); q = R.ravel()
    Zc = Z - Z.mean(0); Sp = np.zeros((back.shape[0],) * 2); Sp[1:, 1:] = Zc.T @ Zc; Sp = back.T @ Sp @ back; i, j = np.triu_indices(N, 1); G = np.c_[np.zeros(len(i)), Z[i] - Z[j]] @ back
    out = []
    for B in (3000, 30000):                       # the weak prior of the fit is in the target too, at the same strength (as if B answers), and in H
        big = B / len(q); w = fit_counts(X[q], C[q, 0] * big, C[q, 1] * big, Sp); f = 1 / (1 + np.exp(-X @ w)); r = C[:, 0] + C[:, 1]; e = C[:, 0] - r * f
        dl = X * e[:, None]; mu = dl[q].mean(0); D = dl[q].T @ dl[q] / len(q); T = dl[R].sum(1); G2 = (T.T @ T / len(R) - K * D) / (K * (K - 1)); D, G2 = D - np.outer(mu, mu), G2 - np.outer(mu, mu); s2 = C[:, 0] * (1 - f) ** 2 + C[:, 1] * f ** 2 - e ** 2; V = (X[q] * s2[q, None]).T @ X[q] / len(q)
        H = (X[q] * (r * f * (1 - f))[q, None]).T @ X[q] / len(q) + PRIOR * Sp / B; Hi = np.linalg.inv(H); A = G @ Hi; q2 = lambda M: np.einsum("ij,jk,ik->i", A, M, A); v, dd, g = q2(V), q2(D), q2(G2)
        base = dict(set=name, model=model, contract=cid, K=K, npairs=len(R), rho=dd.mean() / (v + dd).mean(), gamma=g.mean() / (v + dd).mean(), gpos=(g > 0).mean(), gmin=(g / (v + dd)).min(), size=np.sqrt(((G @ w) ** 2).mean()))
        for k, m in DES:
            k = K if k == "K" else k; n = B // (k * m); se = []
            for rep in range(40):
                P = R[rng.integers(len(R), size=n)]; o = np.argsort(rng.random(P.shape), 1)[:, :k]; t = np.take_along_axis(P, o, 1).ravel(); c = rng.multinomial(m, C[t]); uw, inv = np.unique(t, return_inverse=True); W = np.zeros((len(uw), 2)); np.add.at(W, inv, c[:, :2]); b = fit_counts(X[uw], W[:, 0], W[:, 1], Sp); se.append((G @ (b - w)) ** 2)
            se = np.mean(se, 0); pred = (v + dd + (m - 1) * dd + m * (k - 1) * g) / (n * k * m); out.append(dict(base, B=B, k=k, m=m, full=k == K, n=n, mse=se.mean(), pred=pred.mean()))
    return out
if __name__ == "__main__":
    with ProcessPoolExecutor(28) as ex: J = [j for x in ex.map(load_set, DOMS) for j in x[3] if j[1] in MS]; J.sort(key=lambda a: -len(a[3])); R = pd.DataFrame(sum(ex.map(go, J), []))
    R.to_pickle(sys.argv[3]); one = R[(R.B == 3000) & (R.k == 1) & (R.m == 1)]; print(one[["set", "model", "contract", "K", "rho", "gamma", "gpos", "gmin", "size"]].round(3).to_string(index=False)); print(one.groupby("model")[["rho", "gamma"]].median().round(2)); print("gamma > 0:", (one.gamma > 0).sum(), "| rho median", one.rho.median())
    R["ratio"] = np.sqrt(R.mse / R.pred); R["des"] = np.where(R.full & (R.k > 2), "k=K", "k=" + R.k.astype(str)) + ", m=" + R.m.astype(str); print("measured / predicted error (root)"); print(R.groupby(["B", "des"]).ratio.describe(percentiles=[.1, .5, .9]).round(2).to_string())
    key = ["set", "model", "contract", "B"]; b = R[(R.k == 1) & (R.m == 1)].set_index(key)[["mse", "pred"]]; Q = R.join(b, on=key, rsuffix="1"); Q["infl"] = Q.mse / Q.mse1; Q["infl_pred"] = Q.pred / Q.pred1; print("variance against one answer per pair: measured and predicted (medians), and runs where it is worse"); print(Q.groupby(["B", "des"]).agg(measured=("infl", "median"), predicted=("infl_pred", "median"), worse=("infl", lambda x: (x > 1).sum()), n=("infl", "size")).round(2).to_string())
