"""Link functions between the utility gap t = u_a - u_b and the measured log-odds (exploratory, 2026-12-19, branch
tmp-1219-links). Temporary: nothing in src/ or scripts/report.py depends on it. Builds on scripts/tmp_1219/ (the same
runs, the same loader, the same GRUM columns).

The data of one measured pair a < b of one run: M_ab = Y with a in slot 1 (score_a - score_b), averaged over the
templates; D = (M_ab - M_ba) / 2 (the preference), S = (M_ab + M_ba) / 2 (the slot push); d = the number of features on
which a and b differ.

The models. g is odd and increasing, and is the identity at one edge of its parameter.
    gamma outside   M_ab = gamma + g(t),  M_ba = gamma + g(-t)   ->  D = g(t), S = gamma
    gamma inside    M_ab = g(gamma + t),  M_ba = g(gamma - t)   ->  D = (g(gamma+t) - g(gamma-t)) / 2, S = (... + ...) / 2
    identity  g(t) = t
    power     g(t) = sign(t) |t|^alpha               alpha = 1 is the identity   (computed as t (t^2 + eps^2)^((alpha-1)/2))
    tanh      g(t) = c tanh(t / c)                   c = inf
    log       g(t) = sign(t) c log(1 + |t| / c)      c = inf
    mum       g(t) = t / (1 + kappa d_ab)            kappa = 0      (the Moderate Utility Model; gamma outside only)
Least squares on the cells (both orders of every pair, templates averaged). With gamma outside this splits exactly into
the D part (fitted with g) and the S part (gamma = the mean S of the run), so the fit of g is least squares on D, as in
scripts/tmp_1219. gamma is one per run (per contract in the GRUM), outside or inside.

The utility t comes from a "design" with t = X beta:
    Dense      BT-lin of one run: X = z_a - z_b (grum.encode columns)
    Incidence  BT-full of one run: beta = a score per item
    Grum       all the runs of one (domain, model): X of run c = kron(u_c, z_a - z_b), u_c = (1, x_c) (src/grum.py)
Fitting: Levenberg-Marquardt on the normal equations, which every design builds from blocks (so the GRUM never forms X).
The link parameter phi (internal scale below) is first profiled on a grid swept outward from the identity (warm starts),
then polished jointly with beta (and gamma); a second start from the identity fit rescaled, at the best grid value.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

EPS = 1e-3
FAMILY = dict(identity="identity", power="power", tanh="tanh", log="log", power_in="power", tanh_in="tanh",
              log_in="log", mum="mum")
INSIDE = {"power_in", "tanh_in", "log_in"}
LINKS = list(FAMILY)
# internal parameter phi: power log(alpha); tanh 1 / c^2; log 1 / c; mum kappa. phi = 0 is the identity in all four.
LOWER = dict(power=np.log(0.02), tanh=0.0, log=0.0, mum=0.0)
UPPER = dict(power=np.log(10.0), tanh=np.inf, log=np.inf, mum=np.inf)
STEP = dict(power=1.0, tanh=1e-3, log=1e-2, mum=1e-2)
PARAM = dict(power="alpha", tanh="c", log="c", mum="kappa")


def param_of(fam, phi):
    """The reported parameter: alpha, c or kappa."""
    if fam == "power":
        return float(np.exp(phi))
    if fam == "tanh":
        return float(1 / np.sqrt(phi)) if phi > 0 else np.inf
    if fam == "log":
        return float(1 / phi) if phi > 0 else np.inf
    if fam == "mum":
        return float(phi)
    return np.nan


def g_of(fam, phi, z, d):
    """g(z) and g'(z)."""
    if fam == "identity" or (phi == 0 and fam != "power"):
        return z, np.ones_like(z)
    if fam == "power":
        a = np.exp(phi)
        q = z * z + EPS ** 2
        return z * q ** ((a - 1) / 2), q ** ((a - 3) / 2) * (a * z * z + EPS ** 2)
    if fam == "tanh":
        s = np.sqrt(phi)
        th = np.tanh(s * z)
        return th / s, 1 - th * th
    if fam == "log":
        az = np.abs(z)
        return np.sign(z) * np.log1p(phi * az) / phi, 1 / (1 + phi * az)
    if fam == "mum":
        f = 1 / (1 + phi * d)
        return z * f, f
    raise ValueError(fam)


def gphi_of(fam, phi, z, d):
    """dg / dphi, by finite differences (one-sided at the lower bound)."""
    h = 1e-5 * (abs(phi) + STEP[fam])
    if phi - h < LOWER[fam]:
        return (g_of(fam, phi + h, z, d)[0] - g_of(fam, phi, z, d)[0]) / h
    return (g_of(fam, phi + h, z, d)[0] - g_of(fam, phi - h, z, d)[0]) / (2 * h)


# ---------------------------------------------------------------------------------------------------------- designs
class Dense:
    """BT-lin of one run."""

    def __init__(self, X):
        self.X, self.p, self.R = X, X.shape[1], 1

    def t(self, b):
        return self.X @ b

    def gram(self, w):
        return self.X.T @ (self.X * w[:, None])

    def rmat(self, v):
        return self.X.T @ v

    def rmat_runs(self, v):
        return (self.X.T @ v)[None]

    def rank(self):
        return int(np.linalg.matrix_rank(self.X)) if len(self.X) else 0


class Incidence:
    """BT-full of one run: a free score per item."""

    def __init__(self, i, j, n):
        self.i, self.j, self.p, self.R = i, j, n, 1

    def t(self, b):
        return b[self.i] - b[self.j]

    def gram(self, w):
        n = self.p
        L = np.zeros((n, n))
        L[self.i, self.j] = -w                  # every pair once (i < j)
        L[self.j, self.i] = -w
        L[np.arange(n), np.arange(n)] = np.bincount(self.i, w, n) + np.bincount(self.j, w, n)
        return L

    def rmat(self, v):
        return np.bincount(self.i, v, self.p) - np.bincount(self.j, v, self.p)

    def rmat_runs(self, v):
        return self.rmat(v)[None]

    def rank(self):
        used = np.unique(np.r_[self.i, self.j])
        A = coo_matrix((np.ones(len(self.i)), (self.i, self.j)), shape=(self.p, self.p))
        _, lab = connected_components(A, directed=False)
        return int(len(used) - len(np.unique(lab[used])))


class Grum:
    """All the runs of one (domain, model): t of run c = (z_a - z_b) . (a + sum_k x_ck B_k). runs: grumfit.setup runs,
    in order. Parameters [a (q), B_1 (q), ..., B_K (q)] as in grumfit."""

    def __init__(self, runs, q, K):
        self.runs, self.q, self.K = runs, q, K
        self.p, self.R = (K + 1) * q, len(runs)
        self.cut = np.cumsum([0] + [len(r["dz"]) for r in runs])

    def t(self, b):
        Bm = b.reshape(self.K + 1, self.q)
        return np.concatenate([r["dz"] @ (r["u"] @ Bm) for r in self.runs])

    def gram(self, w):
        q = self.q
        G = np.zeros((self.p, self.p))
        for c, r in enumerate(self.runs):
            ww = w[self.cut[c]:self.cut[c + 1]]
            A = r["dz"].T @ (r["dz"] * ww[:, None])
            u = r["u"]
            for k in r["sup"]:
                for l in r["sup"]:
                    G[k * q:(k + 1) * q, l * q:(l + 1) * q] += u[k] * u[l] * A
        return G

    def rmat_runs(self, v):
        q = self.q
        H = np.zeros((self.R, self.p))
        for c, r in enumerate(self.runs):
            bb = r["dz"].T @ v[self.cut[c]:self.cut[c + 1]]
            for k in r["sup"]:
                H[c, k * q:(k + 1) * q] += r["u"][k] * bb
        return H

    def rmat(self, v):
        return self.rmat_runs(v).sum(0)

    def rank(self):
        return pinv_sym(self.gram(np.ones(self.cut[-1])))[1]


def pinv_sym(G, rtol=1e-10):
    lam, V = np.linalg.eigh(G)
    keep = lam > rtol * max(lam.max(), 1e-300)
    return (V[:, keep] / lam[keep]) @ V[:, keep].T, int(keep.sum())


class Data:
    """Per pair, in the order of the design: D, S, d, the run index, a weight (bootstrap counts; 1 = plain)."""

    def __init__(self, D, S, d, run, w=None):
        self.D, self.S, self.d, self.run = D, S, d.astype(float), run
        self.w = np.ones(len(D)) if w is None else w
        self.R = int(run.max()) + 1 if len(run) else 0


# ---------------------------------------------------------------------------------------------------------- fitting
def gamma_mean(dat):
    return np.bincount(dat.run, dat.w * dat.S, dat.R) / np.bincount(dat.run, dat.w, dat.R)


def fit_identity(design, dat):
    P, rank = pinv_sym(design.gram(dat.w))
    b = P @ design.rmat(dat.w * dat.D)
    return dict(link="identity", fam="identity", inside=False, b=b, gam=gamma_mean(dat), phi=0.0, rank=rank)


def _state(design, fam, inside, dat, b, gam, phi):
    t = design.t(b)
    w = dat.w
    if not inside:
        g, gp = g_of(fam, phi, t, dat.d)
        r = dat.D - g
        return t, (gp, r), float((w * r * r).sum())
    z1, z2 = gam[dat.run] + t, gam[dat.run] - t
    g1, g1p = g_of(fam, phi, z1, dat.d)
    g2, g2p = g_of(fam, phi, z2, dat.d)
    r1, r2 = dat.S + dat.D - g1, dat.S - dat.D - g2
    return t, (z1, z2, g1p, g2p, r1, r2), float((w * (r1 * r1 + r2 * r2)).sum())


def _normal(design, fam, inside, dat, t, st, phi, fit_phi):
    """J^T W J and J^T W r for the parameters [beta, gamma (inside only), phi (fit_phi only)]."""
    w, run, R = dat.w, dat.run, dat.R
    if not inside:
        gp, r = st
        Hbb, jb = design.gram(w * gp * gp), design.rmat(w * gp * r)
        if not fit_phi:
            return Hbb, jb
        gf = gphi_of(fam, phi, t, dat.d)
        hbf = design.rmat(w * gp * gf)
        H = np.block([[Hbb, hbf[:, None]], [hbf[None], np.array([[float((w * gf * gf).sum())]])]])
        return H, np.r_[jb, float((w * gf * r).sum())]
    z1, z2, g1p, g2p, r1, r2 = st
    a, c = w * (g1p * g1p + g2p * g2p), w * (g1p * g1p - g2p * g2p)
    Hbb = design.gram(a)
    Hbg = design.rmat_runs(c).T
    Hgg = np.diag(np.bincount(run, a, R))
    jb = design.rmat(w * (g1p * r1 - g2p * r2))
    jg = np.bincount(run, w * (g1p * r1 + g2p * r2), R)
    if not fit_phi:
        return np.block([[Hbb, Hbg], [Hbg.T, Hgg]]), np.r_[jb, jg]
    f1, f2 = gphi_of(fam, phi, z1, dat.d), gphi_of(fam, phi, z2, dat.d)
    hbf = design.rmat(w * (g1p * f1 - g2p * f2))
    hgf = np.bincount(run, w * (g1p * f1 + g2p * f2), R)
    hff = float((w * (f1 * f1 + f2 * f2)).sum())
    H = np.block([[Hbb, Hbg, hbf[:, None]], [Hbg.T, Hgg, hgf[:, None]], [hbf[None], hgf[None], np.array([[hff]])]])
    return H, np.r_[jb, jg, float((w * (f1 * r1 + f2 * r2)).sum())]


def lm(design, fam, inside, dat, b, gam, phi, fit_phi, maxit=400, tol=1e-11):
    """Levenberg-Marquardt. Returns b, gam, phi, objective (weighted SS of D for gamma outside, of the cells inside),
    iterations."""
    p, R = design.p, dat.R
    b, gam = b.copy(), gam.copy()
    t, st, sse = _state(design, fam, inside, dat, b, gam, phi)
    mu, small, it = 1e-3, 0, 0
    lo, hi = LOWER.get(fam, -np.inf), UPPER.get(fam, np.inf)
    while it < maxit:
        it += 1
        H, jv = _normal(design, fam, inside, dat, t, st, phi, fit_phi)
        dg = np.diag(H).copy()
        dg = np.maximum(dg, 1e-12 * max(dg.max(), 1e-300))
        accepted = False
        while mu < 1e12:
            try:
                step = np.linalg.solve(H + mu * np.diag(dg), jv)
            except np.linalg.LinAlgError:
                step = np.linalg.lstsq(H + mu * np.diag(dg), jv, rcond=None)[0]
            nb = b + step[:p]
            ng = gam + step[p:p + R] if inside else gam
            nphi = float(np.clip(phi + step[-1], lo, hi)) if fit_phi else phi
            nt, nst, nsse = _state(design, fam, inside, dat, nb, ng, nphi)
            if np.isfinite(nsse) and nsse <= sse:
                accepted = True
                gain = sse - nsse
                b, gam, phi, t, st, sse = nb, ng, nphi, nt, nst, nsse
                mu = max(mu / 3, 1e-12)
                break
            mu *= 4
        if not accepted:
            break
        small = small + 1 if gain <= tol * max(sse, 1e-300) else 0
        if small >= 2:
            break
    return b, gam, phi, sse, it


def _grid(fam, scale):
    """The profile grid, as sweeps outward from the identity (phi = 0)."""
    if fam == "power":
        return [np.log([0.85, 0.7, 0.55, 0.45, 0.35, 0.25, 0.15, 0.08]), np.log([1.15, 1.3, 1.5, 1.8, 2.2, 3.0])]
    if fam in ("tanh", "log"):
        c = scale * np.array([40, 25, 16, 10, 6, 4, 2.5, 1.5, 1, 0.6, 0.4, 0.25, 0.15, 0.1, 0.06, 0.03])
        return [1 / c ** 2 if fam == "tanh" else 1 / c]
    if fam == "mum":
        return [np.array([0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1, 1.5, 2.5, 4, 7, 12, 25])]
    raise ValueError(fam)


def _rescaled_start(design, fam, inside, dat, b0, gam0, phi):
    """The identity fit times the best scalar, at phi (a cold start)."""
    best = (np.inf, b0)
    for s in np.exp(np.linspace(np.log(0.1), np.log(100), 31)):
        sse = _state(design, fam, inside, dat, s * b0, gam0, phi)[2]
        if sse < best[0]:
            best = (sse, s * b0)
    return best[1]


def fit_link(design, link, dat, ident=None, scale=None):
    """Fit one link. ident: the identity fit on the same data (made if None). scale: of |D| for the c grids."""
    if ident is None:
        ident = fit_identity(design, dat)
    if link == "identity":
        return ident
    fam, inside = FAMILY[link], link in INSIDE
    if scale is None:
        scale = max(float(np.quantile(np.abs(dat.D), 0.95)), 0.05)
    b0, g0 = ident["b"], ident["gam"]
    base = _state(design, fam, inside, dat, b0, g0, 0.0)[2]
    prof = [(base, 0.0, b0, g0)]
    for sweep in _grid(fam, scale):
        b, gam, worse, best = b0, g0, 0, base
        for phi in sweep:
            b, gam, _, sse, _ = lm(design, fam, inside, dat, b, gam, float(phi), False, maxit=60, tol=1e-8)
            prof.append((sse, float(phi), b, gam))
            if sse < best:
                best, worse = sse, 0
            else:
                worse += 1
                if worse >= 3:
                    break
    prof.sort(key=lambda x: x[0])
    sse0, phi0, b1, g1 = prof[0]
    starts = [(b1, g1)]
    if phi0 != 0.0:
        starts.append((_rescaled_start(design, fam, inside, dat, b0, g0, phi0), g0))
    best = None
    for bs, gs in starts:
        b, gam, phi, sse, it = lm(design, fam, inside, dat, bs, gs, phi0, True)
        if best is None or sse < best[3]:
            best = (b, gam, phi, sse, it)
    b, gam, phi, sse, it = best
    if not inside:
        gam = gamma_mean(dat)
    return dict(link=link, fam=fam, inside=inside, b=b, gam=gam, phi=float(phi), rank=ident["rank"],
                profile=[(float(s), float(f)) for s, f, _, _ in prof])


def predict(design, fit, dat):
    """D-hat, S-hat and t of every pair of dat (whose runs are those of the fit)."""
    t = design.t(fit["b"])
    fam, phi = fit["fam"], fit["phi"]
    if not fit["inside"]:
        return g_of(fam, phi, t, dat.d)[0], fit["gam"][dat.run], t
    g1 = g_of(fam, phi, fit["gam"][dat.run] + t, dat.d)[0]
    g2 = g_of(fam, phi, fit["gam"][dat.run] - t, dat.d)[0]
    return (g1 - g2) / 2, (g1 + g2) / 2, t


def dhat_of(fit, t, d, gam):
    """The predicted D of a utility gap t (array), with the pair's d and the run's gamma (used when gamma is inside)."""
    fam, phi = fit["fam"], fit["phi"]
    if not fit["inside"]:
        return g_of(fam, phi, t, d)[0]
    return (g_of(fam, phi, gam + t, d)[0] - g_of(fam, phi, gam - t, d)[0]) / 2
