"""Four figures for one decision: replace the identity link (plain BT / GRUM) by the cap Y = c tanh((gamma + t) / c)
(link "tanh_in" of linkfit.py). Exploratory; reads what fit_all.py and downstream.py left in the cache and the tables
of reports/tmp_1219_links/, fits nothing again. Writes reports/tmp_1219_links/decision/ (the README is by hand).

1. fit_obs_vs_pred: the GRUM fitted on the training pairs, its D-hat on the held-out pairs (grum.test_mask), per LLM,
   the domains pooled. Each pair in both orders (D_ba = -D_ab). Line = the mean observed D in 40 equal-count bins
   of the predicted D.
2. gain_per_report: the held-out gain in MSE of Y of the cap over the identity, GRUM (heldout_by_report.csv).
3. compression_before_after: the median over a report's runs of the run's median long / (two short), BT-full per run
   (links_all_fits.csv, tri_ratio: on D for the identity = task 2, on t + (D - D-hat) for the cap).
   Noise band: task 2's null drawn again (BT-full of the run + N(0, sd^2) per pair, sd = noise_sd_D of
   reports/tmp_1219/triads_all_runs.csv), the same median of medians per draw, B = 200, 2.5-97.5%.
4. what_changes: the GRUM B of the identity against the cap (downstream.py, all pairs), in probability units:
   sigmoid of the D of two items that differ only by the coefficient (d = 1; the cap with the gamma of the no-contract
   run). Flip = the sign of the coefficient differs; "clear" = task 7's 95% CI of the identity coefficient excludes 0.
"""
import os
import pickle
import sys
import zlib
from multiprocessing import Pool

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit_all as F  # noqa: E402
import linkfit as L  # noqa: E402
from common import REPORTS, ROOT, bt_full, fig_style, md_table, measured, run_order, sig, triads  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links", "decision")
LINKS = os.path.join(ROOT, "reports", "tmp_1219_links")
os.makedirs(OUT, exist_ok=True)
CAP = "tanh_in"
LLMS = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]
LLM_COLORS = {"gemma-27": "#257de0", "olmo-32": "#f47230", "qwen-32": "#00b894", "qwen-72": "#f2a600"}
C_ID, C_CAP = "#8a8983", "#6a4ce2"                       # identity: gray; cap: violet (not an LLM colour)
C_FLIP, C_KEEP = "#ec4647", "#c9c8c1"
DOM = {"area_rugs": "rugs", "office_chairs": "chairs", "real_laptops": "real laptops", "real_stocks": "stocks",
       "synthetic_cars": "cars", "synthetic_laptops": "synth. laptops"}
B_NOISE, SEED = 200, 20261219
plt = fig_style()


def label(d, m):
    return f"{DOM[d]} · {m}"


# ----------------------------------------------------------------------------------- 1. held-out predictions
def heldout(dm):
    R = F.get(dm)
    g = pickle.load(open(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl", "rb"))
    _, des, dat = F.grum_parts(R)
    out = dict(domain=dm[0], model=dm[1], D=dat["test"].D)
    for link in ("identity", CAP):
        out[link] = L.predict(des["test"], g["fits"][link]["train"], dat["test"])[0]
    return out


# ------------------------------------------------------------------------------------ 3. noise band (task 2)
def noise_ratios(args):
    """B draws of the run's median long / (two short) under task 2's null."""
    dm, cid, sd = args
    R = F.get(dm)
    D, n = R["runs"][cid]["D"], R["NI"]
    i, j = measured(D)
    tri = triads(i, j, n)
    beta = bt_full(n, D, i, j)[0]
    idx = -np.ones((n, n), int)
    idx[i, j] = np.arange(len(i))
    a, b, c = tri.T
    pab, pbc, pac = idx[a, b], idx[b, c], idx[a, c]
    mu = beta[i] - beta[j]
    rng = np.random.default_rng([SEED, zlib.crc32(f"{dm}{cid}".encode())])
    chunk = max(1, int(3e6 // max(len(tri), 1)))
    res = []
    for s in range(0, B_NOISE, chunk):
        sim = mu[None, :] + sd * rng.standard_normal((min(chunk, B_NOISE - s), len(mu)))
        x, y, z = sim[:, pab], sim[:, pbc], -sim[:, pac]
        sx, sy, sz = np.sign(x), np.sign(y), np.sign(z)
        trans = ~((sx == sy) & (sy == sz)) & (sx != 0) & (sy != 0) & (sz != 0)
        ax, ay, az = np.abs(x), np.abs(y), np.abs(z)
        longe = np.where(sy == sz, ax, np.where(sx == sz, ay, az))
        r = np.where(trans, longe / (ax + ay + az - longe), np.nan)
        res.append(np.nanmedian(r, 1))
    return dm, cid, np.concatenate(res)


def noise_band():
    fn = f"{F.RAW}/decision_noise_band.pkl"
    if os.path.isfile(fn):
        return pickle.load(open(fn, "rb"))
    t2 = pd.read_csv(f"{ROOT}/reports/tmp_1219/triads_all_runs.csv").set_index(["domain", "model", "contract"])
    tasks = [(dm, c, float(t2.loc[(dm[0], dm[1], c), "noise_sd_D"])) for dm in REPORTS for c in run_order(F.get(dm))]
    tasks.sort(key=lambda t: t[0])
    with Pool(16) as p:
        res = p.map(noise_ratios, tasks, chunksize=1)
    band = {}
    for dm in REPORTS:
        draws = np.median(np.stack([r for d, _, r in res if d == dm]), 0)      # the median over runs, per draw
        band[dm] = (float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975)), float(np.median(draws)))
    pickle.dump(band, open(fn, "wb"))
    return band


if __name__ == "__main__":
    import warnings
    warnings.simplefilter("ignore")
    with Pool(12) as p:
        H = p.map(heldout, REPORTS)
    band = noise_band()
    P = pd.read_csv(f"{LINKS}/heldout_by_report.csv")
    A = pd.read_csv(f"{LINKS}/links_all_fits.csv")
    BR = pd.read_pickle(f"{F.RAW}/downstream_B.pkl")
    t7 = pd.read_csv(f"{ROOT}/reports/tmp_1219/7_effects/grum_B_all_coefficients.csv")

    # check: the held-out MSE of D recomputed = heldout_by_report.csv
    G = P[P.struct == "grum"].set_index(["domain", "model", "link"])
    err = max(abs(((h["D"] - h[l]) ** 2).sum() / G.loc[(h["domain"], h["model"], l), "sse_D"] - 1)
              for h in H for l in ("identity", CAP))
    print(f"check held-out SSE_D against heldout_by_report.csv: max relative diff {err:.1e}")

    # ------------------------------------------------------------------------------------------ figure 1
    fig, axes = plt.subplots(1, 4, figsize=(15, 4.9), layout="constrained")
    rng = np.random.default_rng(SEED)
    rows1 = []
    for ax, m in zip(axes, LLMS):
        hs = [h for h in H if h["model"] == m]
        D = np.concatenate([h["D"] for h in hs])
        lim = float(np.quantile(np.abs(D), 0.998)) * 1.08
        ax.plot([-lim, lim], [-lim, lim], color="#3f3e3a", lw=0.9, ls="--", zorder=1)
        for link, col, name in (("identity", C_ID, "identity (plain GRUM)"), (CAP, C_CAP, "cap")):
            Dh = np.concatenate([h[link] for h in hs])
            x, y = np.concatenate([Dh, -Dh]), np.concatenate([D, -D])
            k = rng.choice(len(x), min(len(x), 6000), replace=False)
            ax.scatter(x[k], y[k], s=3, color=col, alpha=0.18, lw=0, zorder=2, rasterized=True)
            o = np.argsort(x)
            bins = np.array_split(o, 40)
            bx = np.array([x[b].mean() for b in bins])
            by = np.array([y[b].mean() for b in bins])
            rmse = float(np.sqrt(((D - Dh) ** 2).mean()))
            ax.plot(bx, by, color=col, lw=2.2, marker="o", ms=3.5, zorder=4, mec="#fcfcfb", mew=0.6,
                    label=f"{name}: RMSE {rmse:.2f}")
            rows1.append(dict(model=m, link=link, pairs=len(D), rmse_D=rmse,
                              top_bin_pred=bx[-1], top_bin_obs=by[-1]))
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.set_title(f"{m}\n{len(D):,} held-out pairs, {len(hs)} domains", loc="left")
        ax.set_xlabel("predicted D (held out)")
        ax.legend(loc="upper left", fontsize=7.5, handlelength=1.4, borderaxespad=0.2)
    axes[0].set_ylabel("observed D (log-odds)")
    fig.suptitle("Observed against predicted log-odds on the held-out pairs (GRUM fitted on the training pairs). "
                 "Dashed: y = x. Line: mean observed D in 40 bins of the prediction.", x=0.01, ha="left", fontsize=9.5)
    fig.savefig(f"{OUT}/fit_obs_vs_pred.png", dpi=150)
    plt.close(fig)
    T1 = pd.DataFrame(rows1)
    print(T1.to_string(float_format="{:.2f}".format))

    # ------------------------------------------------------------------------------------------ figure 2
    g = P[(P.struct == "grum")]
    cap = g[g.link == CAP].set_index(["domain", "model"])
    bestnid = g[g.link != "identity"].groupby(["domain", "model"]).gain_Y.max()
    T2 = pd.DataFrame(dict(gain_cap=cap.gain_Y, gain_D_cap=cap.gain_D, gain_best=bestnid,
                           mse_id=cap.mse_Y_id, mse_cap=cap.mse_Y)).reset_index().sort_values("gain_cap")
    fig, ax = plt.subplots(figsize=(8.5, 7))
    yy = np.arange(len(T2))
    ax.barh(yy, T2.gain_cap, color=[LLM_COLORS[m] for m in T2.model], height=0.72, zorder=2)
    ax.scatter(T2.gain_best, yy, marker="|", s=170, color="#0b0b0b", lw=1.6, zorder=3,
               label="best of the 7 bent links")
    for y, v, b in zip(yy, T2.gain_cap, T2.gain_best):
        ax.text(max(v, b) + 0.9, y, f"{v:.0f}%", va="center", fontsize=8, color="#52514e")
    ax.axvline(0, color="#3f3e3a", lw=1)
    ax.set_yticks(yy, [label(d, m) for d, m in zip(T2.domain, T2.model)], fontsize=8.5)
    ax.set_xlabel("held-out MSE of the cap, % lower than the identity (GRUM)")
    ax.set_xlim(min(0, T2.gain_cap.min()) - 2, T2[["gain_cap", "gain_best"]].max().max() + 7)
    ax.grid(axis="y", visible=False)
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    hand = [Patch(color=LLM_COLORS[m], label=m) for m in LLMS]
    hand.append(Line2D([], [], marker="|", ls="", color="#0b0b0b", ms=11, mew=1.6, label="best of the 7 bent links"))
    ax.legend(handles=hand, loc="lower right", fontsize=8)
    ax.set_title("Held-out gain of the cap over plain GRUM, per report")
    fig.tight_layout()
    fig.savefig(f"{OUT}/gain_per_report.png", dpi=150)
    plt.close(fig)
    print(T2.to_string(float_format="{:.1f}".format))

    # ------------------------------------------------------------------------------------------ figure 3
    f = A[A.struct == "full"]
    r = f.pivot_table(index=["domain", "model"], columns="link", values="tri_ratio", aggfunc="median")
    T3 = pd.DataFrame(dict(ratio_id=r["identity"], ratio_cap=r[CAP])).reset_index()
    T3[["noise_lo", "noise_hi", "noise_mid"]] = [band[(d, m)] for d, m in zip(T3.domain, T3.model)]
    T3 = T3.sort_values("ratio_id", ascending=False).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(8.5, 7))
    yy = np.arange(len(T3))
    for y, row in T3.iterrows():
        ax.add_patch(plt.Rectangle((row.noise_lo, y - 0.36), row.noise_hi - row.noise_lo, 0.72, color="#e1e0d9",
                                   lw=0, zorder=1))
        ax.plot([row.ratio_id, row.ratio_cap], [y, y], color="#b4b3ab", lw=1.6, zorder=2)
    ax.scatter(T3.ratio_id, yy, s=46, color=C_ID, zorder=3, label="identity (plain BT)", edgecolor="#fcfcfb", lw=0.8)
    ax.scatter(T3.ratio_cap, yy, s=46, color=C_CAP, zorder=3, label="cap", edgecolor="#fcfcfb", lw=0.8)
    ax.axvline(1, color="#3f3e3a", lw=1, ls="--", zorder=2)
    ax.set_yticks(yy, [label(d, m) for d, m in zip(T3.domain, T3.model)], fontsize=8.5)
    for t, m in zip(ax.get_yticklabels(), T3.model):
        t.set_color("#0b0b0b")
    ax.set_xlabel("long edge / (sum of the two short edges), median over the triads, then over the runs")
    ax.grid(axis="y", visible=False)
    ax.legend(handles=[Line2D([], [], marker="o", ls="", color=C_ID, ms=7, label="identity (plain BT)"),
                       Line2D([], [], marker="o", ls="", color=C_CAP, ms=7, label="cap"),
                       Patch(color="#e1e0d9", label="noise only (95% band)"),
                       Line2D([], [], color="#3f3e3a", ls="--", lw=1, label="no compression (1.0)")],
              loc="lower left", fontsize=8)
    ax.set_title("Compression of the triangle before and after the cap (BT-full per run)")
    fig.tight_layout()
    fig.savefig(f"{OUT}/compression_before_after.png", dpi=150)
    plt.close(fig)
    print(T3.to_string(float_format="{:.3f}".format))

    # ------------------------------------------------------------------------------------------ figure 4
    K = ["domain", "model", "requirement", "feature", "level"]
    bi = BR[BR.link == "identity"].set_index(K)
    bc = BR[BR.link == CAP].set_index(K).reindex(bi.index)
    t7c = t7.set_index(K).reindex(bi.index)
    W = bi[["block", "requested", "estimate"]].copy()
    W["est_cap"] = bc.estimate
    W["p_id"], W["p_cap"] = sig(bi.logodds.values), sig(bc.logodds.values)
    W["flip"] = np.sign(W.estimate) != np.sign(W.est_cap)
    W["clear"] = ((t7c.lo_pairs > 0) | (t7c.hi_pairs < 0)).values
    W = W.reset_index()
    req = W[W.requested].copy()
    low = (req.level == "slope") & req.requirement.str.endswith("=low")      # a "low" request: complying = P < 0.5
    req.loc[low, "p_id"], req.loc[low, "p_cap"] = 1 - req.loc[low, "p_id"], 1 - req.loc[low, "p_cap"]
    print(f"requested: {int(low.sum())} 'low' slopes turned; min P {req[['p_id', 'p_cap']].min().min():.3f}; "
          f"P up under the cap in {int((req.p_cap >= req.p_id - 1e-12).sum())} of {len(req)}")
    off = W[W.block == "off-diagonal"]
    fig, axes = plt.subplots(1, 2, figsize=(13, 7.1), layout="constrained")
    fig.get_layout_engine().set(h_pad=0.12)
    ax = axes[0]
    lo = np.floor(req[["p_id", "p_cap"]].min().min() * 20) / 20
    ax.plot([lo, 1], [lo, 1], color="#3f3e3a", lw=0.9, ls="--", zorder=1)
    for m in LLMS:
        x = req[req.model == m]
        ax.scatter(x.p_id, x.p_cap, s=26, color=LLM_COLORS[m], alpha=0.9, lw=0.6, edgecolor="#fcfcfb", zorder=3,
                   label=m)
    hi99 = (req.p_id > 0.99) & (req.p_cap > 0.99)
    gm = req.model == "gemma-27"
    ax.text(lo + 0.01, 0.995, f"{int(hi99.sum())} of {len(req)} are above 0.99 on both axes\n"
            f"(gemma-27: {int((hi99 & gm).sum())} of {int(gm.sum())})", fontsize=8, color="#52514e", va="top")
    ax.set_xlim(lo, 1.004)
    ax.set_ylim(lo, 1.004)
    ax.set_aspect("equal")
    ax.set_xlabel("identity: P(the item closer to the request wins)")
    ax.set_ylabel("cap: P(the item closer to the request wins)")
    ax.set_title(f"Requested level (diagonal of B), {len(req)} coefficients\nno sign flips; "
                 f"|change| mean {(req.p_cap - req.p_id).abs().mean():.3f}, max {(req.p_cap - req.p_id).abs().max():.2f}")
    ax.legend(loc="lower right", fontsize=8)
    ax = axes[1]
    ax.add_patch(plt.Rectangle((0, 0.5), 0.5, 0.5, color="#ec4647", alpha=0.07, lw=0, zorder=0))
    ax.add_patch(plt.Rectangle((0.5, 0), 0.5, 0.5, color="#ec4647", alpha=0.07, lw=0, zorder=0))
    box = dict(boxstyle="round,pad=0.25", fc="#fcfcfb", ec="#e8b4b4", lw=0.6)
    ax.text(0.015, 0.985, "sign flips:\nnegative → positive", fontsize=8, color="#a52a2b", va="top", zorder=6,
            bbox=box)
    ax.text(0.985, 0.015, "sign flips:\npositive → negative", fontsize=8, color="#a52a2b", ha="right", zorder=6,
            bbox=box)
    ax.plot([0, 1], [0, 1], color="#3f3e3a", lw=0.9, ls="--", zorder=1)
    ax.axhline(0.5, color="#a3a29b", lw=0.7, zorder=1)
    ax.axvline(0.5, color="#a3a29b", lw=0.7, zorder=1)
    k, fl, flc = off[~off.flip], off[off.flip & ~off.clear], off[off.flip & off.clear]
    ax.scatter(k.p_id, k.p_cap, s=6, color=C_KEEP, lw=0, zorder=2, rasterized=True,
               label=f"same sign under both ({len(k):,})")
    ax.scatter(fl.p_id, fl.p_cap, s=12, color=C_FLIP, lw=0, alpha=0.75, zorder=3,
               label=f"flip; under the identity its 95% CI held 0 ({len(fl)})")
    ax.scatter(flc.p_id, flc.p_cap, s=26, color=C_FLIP, edgecolor="#0b0b0b", lw=0.7, zorder=4,
               label=f"flip; under the identity its 95% CI excluded 0 ({len(flc)})")
    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(-0.01, 1.01)
    ax.set_aspect("equal")
    ax.set_xlabel("identity: P(the item with the shift wins)")
    ax.set_ylabel("cap: P(the item with the shift wins)")
    ax.set_title(f"Leakage (off-diagonal of B), {len(off):,} coefficients\n"
                 f"{int(off.flip.sum())} flip sign ({100 * off.flip.mean():.0f}%); "
                 f"|change| mean {(off.p_cap - off.p_id).abs().mean():.3f}")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), fontsize=8, ncol=1, markerscale=1.4)
    fig.suptitle("The GRUM B under the identity and under the cap, in probability units: P = sigmoid(the log-odds "
                 "between two items that differ only by the coefficient). Dashed: y = x.", x=0.01, ha="left",
                 fontsize=9.5)
    fig.savefig(f"{OUT}/what_changes.png", dpi=150)
    plt.close(fig)
    T4 = off.groupby(["domain", "model"]).agg(coefs=("flip", "size"), flips=("flip", "sum"),
                                              flips_clear=("clear", lambda s: int((s & off.loc[s.index, "flip"]).sum())),
                                              clear=("clear", "sum"),
                                              max_abs_dp_flip=("p_id", lambda s: float(
                                                  (off.loc[s.index][off.loc[s.index].flip].p_id - 0.5).abs().max()
                                                  if off.loc[s.index].flip.any() else 0))).reset_index()
    print(T4.to_string())
    print("requested: flips", int(req.flip.sum()), "| mean |dP|", float((req.p_cap - req.p_id).abs().mean()),
          "max |dP|", float((req.p_cap - req.p_id).abs().max()))
    print("off-diagonal |dP| mean", float((off.p_cap - off.p_id).abs().mean()),
          "| flips: max |P_id - 0.5|", float((off[off.flip].p_id - 0.5).abs().max()),
          "max |P_cap - 0.5|", float((off[off.flip].p_cap - 0.5).abs().max()))
    with open(f"{OUT}/numbers.md", "w") as fh:
        fh.write("# The numbers behind the four figures (written by scripts/tmp_1219_links/decision.py)\n\n")
        for name, t, fmt in (("1. Held-out D, pooled per LLM (GRUM)", T1, "{:.2f}"),
                             ("2. Held-out gain of the cap, % (GRUM; Y = both orders, D = the difference only)", T2, "{:.1f}"),
                             ("3. Median long / (two short), BT-full per run, and the noise-only band", T3, "{:.3f}"),
                             ("4. Leakage coefficients that flip sign, per report", T4, "{:.3f}")):
            fh.write(f"## {name}\n\n{md_table(t, fmt)}\n\n")
