"""Tables and figures of reports/tmp_1219_links/ from the raw results of fit_all.py, boot.py and downstream.py.
The README text is written by hand from what this prints (numbers.md)."""
import glob
import os
import pickle
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fit_all as F  # noqa: E402
import linkfit as L  # noqa: E402
from common import REPORTS, ROOT, fig_style, md_table  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links")
os.makedirs(OUT, exist_ok=True)
plt = fig_style()
LLM_COLORS = {"gemma-27": "#257de0", "olmo-32": "#f47230", "qwen-32": "#00b894", "qwen-72": "#f2a600"}
LINK_COLORS = {"power": "#257de0", "tanh": "#f47230", "log": "#00b894", "mum": "#f2a600"}
NONID = [l for l in L.LINKS if l != "identity"]
DOMS = sorted({d for d, _ in REPORTS})
LLMS = sorted({m for _, m in REPORTS})
md = []                                                 # numbers.md: every table, for writing the README


def emit(title, df, fmt="{:.3f}"):
    md.append(f"## {title}\n\n{md_table(df, fmt)}\n")


# ------------------------------------------------------------------------------------------------------ load
rows, grows = [], []
for fn in glob.glob(f"{F.RAW}/*.pkl"):
    b = os.path.basename(fn)
    if b.startswith("boot__") or b.startswith("downstream"):
        continue
    r = pickle.load(open(fn, "rb"))
    if b.endswith("____GRUM__.pkl"):
        grows += r["rows"]
    else:
        rows += r
A = pd.concat([pd.DataFrame(rows), pd.DataFrame(grows)], ignore_index=True)
A["mse_Y"] = (A.sse_S_test + A.sse_D_test) / A.n_test
A["mse_D"] = A.sse_D_test / A.n_test
A["R2_D"] = 1 - A.sse_D_test / A.ss_D_test
A["R2_Y"] = 1 - (A.sse_S_test + A.sse_D_test) / (A.ss_S0_test + A.ss_D_test)
KEY = ["domain", "model", "struct", "contract"]
idn = A[A.link == "identity"].set_index(KEY)
for c in ("mse_Y", "mse_D", "AIC", "BIC"):
    A[f"{c}_id"] = idn[c].reindex(pd.MultiIndex.from_frame(A[KEY])).values
A["gain_Y"] = 100 * (A.mse_Y_id - A.mse_Y) / A.mse_Y_id
A["gain_D"] = 100 * (A.mse_D_id - A.mse_D) / A.mse_D_id
A["dAIC"], A["dBIC"] = A.AIC - A.AIC_id, A.BIC - A.BIC_id
A = A.sort_values(["domain", "model", "struct", "contract", "link"]).reset_index(drop=True)
A.drop(columns=["phi"]).to_csv(f"{OUT}/links_all_fits.csv", index=False, float_format="%.6g")
print(len(A), "fit rows;", A.groupby("struct").contract.nunique().to_dict())

# pooled held-out per (domain, model, struct, link): the per-run fits summed over the runs
P = A.groupby(["domain", "model", "struct", "link"]).agg(
    runs=("contract", "nunique"), n_test=("n_test", "sum"), sse_S=("sse_S_test", "sum"), sse_D=("sse_D_test", "sum"),
    ss_D=("ss_D_test", "sum"), ss_S0=("ss_S0_test", "sum"), AIC=("AIC", "sum"), BIC=("BIC", "sum")).reset_index()
P["mse_Y"], P["mse_D"] = (P.sse_S + P.sse_D) / P.n_test, P.sse_D / P.n_test
P["R2_D"], P["R2_Y"] = 1 - P.sse_D / P.ss_D, 1 - (P.sse_S + P.sse_D) / (P.ss_S0 + P.ss_D)
pid = P[P.link == "identity"].set_index(["domain", "model", "struct"])
ix = pd.MultiIndex.from_frame(P[["domain", "model", "struct"]])
for c in ("mse_Y", "mse_D", "AIC", "BIC"):
    P[f"{c}_id"] = pid[c].reindex(ix).values
P["gain_Y"] = 100 * (P.mse_Y_id - P.mse_Y) / P.mse_Y_id
P["gain_D"] = 100 * (P.mse_D_id - P.mse_D) / P.mse_D_id
P["dAIC"], P["dBIC"] = P.AIC - P.AIC_id, P.BIC - P.BIC_id
P.to_csv(f"{OUT}/heldout_by_report.csv", index=False, float_format="%.6g")

# --------------------------------------------------------------------------------------- 1. held out, GRUM
G = P[P.struct == "grum"]
best = G.loc[G.groupby(["domain", "model"]).mse_Y.idxmin(), ["domain", "model", "link"]].rename(columns={"link": "best"})
t1 = G.pivot_table(index=["domain", "model"], columns="link", values="gain_Y")[NONID].reset_index()
t1 = t1.merge(G[G.link == "identity"][["domain", "model", "mse_Y", "R2_Y", "R2_D"]], on=["domain", "model"])
t1 = t1.merge(best, on=["domain", "model"])
t1["R2_D best"] = [G[(G.domain == d) & (G.model == m) & (G.link == b)].R2_D.iloc[0] for d, m, b in zip(t1.domain, t1.model, t1.best)]
t1["R2_Y best"] = [G[(G.domain == d) & (G.model == m) & (G.link == b)].R2_Y.iloc[0] for d, m, b in zip(t1.domain, t1.model, t1.best)]
t1 = t1[["domain", "model", "mse_Y", "R2_Y", "R2_D"] + NONID + ["best", "R2_Y best", "R2_D best"]]
t1.columns = ["domain", "model", "MSE of Y, identity", "R2 Y, identity", "R2 D, identity"] + \
    [f"gain {l} %" for l in NONID] + ["best", "R2 Y, best", "R2 D, best"]
emit("1. Held-out gain in MSE of Y over the identity, GRUM (%)", t1, "{:.2f}")
for s in ("lin", "full"):
    S = P[P.struct == s]
    tt = S.pivot_table(index=["domain", "model"], columns="link", values="gain_Y")[NONID].reset_index()
    bb = S.loc[S.groupby(["domain", "model"]).mse_Y.idxmin(), ["domain", "model", "link"]].rename(columns={"link": "best"})
    tt = tt.merge(bb, on=["domain", "model"])
    emit(f"1. Held-out gain in MSE of Y, BT-{s} per run, pooled over the runs (%)", tt, "{:.2f}")
    # per run: the share of runs where each link is best held out
    R1 = A[A.struct == s]
    w = R1.loc[R1.groupby(["domain", "model", "contract"]).mse_Y.idxmin()]
    md.append(f"BT-{s}, runs where each link has the lowest held-out MSE of Y: "
              f"{w.link.value_counts().to_dict()} (of {len(w)})\n")
    md.append(f"BT-{s}, median gain over runs per link: "
              f"{R1[R1.link != 'identity'].groupby('link').gain_Y.median().round(1).to_dict()}\n")
D1 = G.pivot_table(index=["domain", "model"], columns="link", values="gain_D")[NONID].reset_index()
emit("1. Held-out gain in MSE of D only, GRUM (%)", D1, "{:.2f}")

# --------------------------------------------------------------------------------------- 2. AIC / BIC
t2 = G.pivot_table(index=["domain", "model"], columns="link", values="dBIC")[NONID].reset_index()
t2["best BIC"] = G.loc[G.groupby(["domain", "model"]).BIC.idxmin()].link.values
t2["best AIC"] = G.loc[G.groupby(["domain", "model"]).AIC.idxmin()].link.values
emit("2. BIC of each link minus BIC of the identity, GRUM on the training pairs (negative = better)", t2, "{:.0f}")
t2a = G.pivot_table(index=["domain", "model"], columns="link", values="dAIC")[NONID].reset_index()
emit("2. AIC minus the identity's, GRUM", t2a, "{:.0f}")
for s in ("lin", "full"):
    R1 = A[A.struct == s]
    for c in ("AIC", "BIC"):
        w = R1.loc[R1.groupby(["domain", "model", "contract"])[c].idxmin()]
        md.append(f"BT-{s}, runs where each link has the lowest {c}: {w.link.value_counts().to_dict()} (of {len(w)})\n")
    md.append(f"BT-{s}, share of runs where the link beats the identity by BIC: "
              f"{(R1[R1.link != 'identity'].groupby('link').dBIC.apply(lambda v: (v < 0).mean())).round(2).to_dict()}\n")

# --------------------------------------------------------------------------------------- 3. parameters + CI
boot = {}
for fn in glob.glob(f"{F.RAW}/boot__*.pkl"):
    r = pickle.load(open(fn, "rb"))
    boot[(r["domain"], r["model"], r["link"])] = r["value"]
gv = A[A.struct == "grum"].set_index(["domain", "model", "link"])
prow = []
for d, m in REPORTS:
    row = dict(domain=d, model=m)
    for l in NONID:
        v = gv.loc[(d, m, l), "value"]
        bv = boot.get((d, m, l))
        lo, hi = (np.nanpercentile(bv, 2.5), np.nanpercentile(bv, 97.5)) if bv is not None else (np.nan, np.nan)
        row.update({l: v, f"{l}_lo": lo, f"{l}_hi": hi})
    prow.append(row)
PR = pd.DataFrame(prow)
PR.to_csv(f"{OUT}/link_parameters_grum_ci.csv", index=False, float_format="%.6g")


def civ(v, lo, hi, f="{:.2f}"):
    s = lambda x: "inf" if np.isinf(x) else f.format(x)          # noqa: E731
    return s(v) if pd.isna(lo) else f"{s(v)} [{s(lo)}, {s(hi)}]"


t3 = pd.DataFrame(dict(domain=PR.domain, model=PR.model,
                       **{f"{l} ({L.PARAM[L.FAMILY[l]]})": [civ(r[l], r[f"{l}_lo"], r[f"{l}_hi"]) for _, r in PR.iterrows()]
                          for l in NONID}))
emit("3. Fitted link parameters of the GRUM, all pairs, with the pair-bootstrap 95% interval (B = 200)", t3)
bt_rows = []
for _, r in best.iterrows():
    g = G[(G.domain == r.domain) & (G.model == r.model)].set_index("link")
    p = PR[(PR.domain == r.domain) & (PR.model == r.model)].iloc[0]
    b = r.best
    bt_rows.append({"domain": r.domain, "model": r.model, "best link": b,
                    "parameter": f"{L.PARAM[L.FAMILY[b]]} = " + civ(p[b], p[f"{b}_lo"], p[f"{b}_hi"]),
                    "gain in MSE of Y %": g.loc[b, "gain_Y"], "gain in MSE of D %": g.loc[b, "gain_D"],
                    "R2 of D: identity": g.loc["identity", "R2_D"], "R2 of D: best": g.loc[b, "R2_D"],
                    "tanh_in: c": civ(p["tanh_in"], p["tanh_in_lo"], p["tanh_in_hi"]), "tanh_in: gain %": g.loc["tanh_in", "gain_Y"],
                    "power: alpha": civ(p["power"], p["power_lo"], p["power_hi"])})
BT = pd.DataFrame(bt_rows)
BT.to_csv(f"{OUT}/best_link_per_report.csv", index=False, float_format="%.6g")
emit("0. The best link per (domain, model): GRUM, the lowest held-out MSE of Y", BT, "{:.2f}")
for s in ("lin", "full"):
    R1 = A[(A.struct == s) & (A.link != "identity")]
    q = R1.groupby(["domain", "model", "link"]).value.agg(
        lambda v: f"{np.nanmedian(v):.2f} ({np.nanpercentile(v, 25):.2f}-{np.nanpercentile(v, 75):.2f})").unstack()
    emit(f"3. The parameter per run, BT-{s}: median (quartiles) over the runs", q[NONID].reset_index())

# --------------------------------------------------------------------------------------- 4. triangle after
T = A[A.struct.isin(["lin", "full"])]
tr_rows = []
noise = pd.read_csv(f"{ROOT}/reports/tmp_1219/triads_all_runs.csv").set_index(["domain", "model", "contract"])
for (d, m), g in T[T.struct == "full"].groupby(["domain", "model"]):
    b = best[(best.domain == d) & (best.model == m)].best.iloc[0]
    row = dict(domain=d, model=m, best=b)
    for l in ("identity", "power", "tanh", "log", "mum", b):
        x = g[g.link == l]
        row[f"rms {l}"] = x.tri_rms.median()
        row[f"share {l}"] = x.tri_share.median()
        row[f"ratio {l}"] = x.tri_ratio.median()
    row["model ratio, best"] = g[g.link == b].model_ratio.median()
    row["noise rms"] = noise.loc[(d, m)].exp_rms.median()
    tr_rows.append(row)
TR = pd.DataFrame(tr_rows)
TR.to_csv(f"{OUT}/triangle_after_links.csv", index=False, float_format="%.6g")
cols = ["domain", "model", "best", "noise rms", "rms identity", "rms best", "rms best / noise", "share identity", "share best",
        "ratio identity", "ratio best", "model ratio, best"]
TRb = TR.copy()
TRb["rms best"] = [r[f"rms {r.best}"] for _, r in TR.iterrows()]
TRb["share best"] = [r[f"share {r.best}"] for _, r in TR.iterrows()]
TRb["ratio best"] = [r[f"ratio {r.best}"] for _, r in TR.iterrows()]
TRb["rms best / noise"] = TRb["rms best"] / TRb["noise rms"]
emit("4. Triangle residual after the model, BT-full per run, median over the runs", TRb[cols], "{:.2f}")
emit("4. All links, median over runs (BT-full): compressed share",
     TR[["domain", "model"] + [f"share {l}" for l in ("identity", "power", "tanh", "log", "mum")]], "{:.2f}")
emit("4. All links, median over runs (BT-full): long / (two short)",
     TR[["domain", "model"] + [f"ratio {l}" for l in ("identity", "power", "tanh", "log", "mum")]], "{:.2f}")
emit("4. All links, median over runs (BT-full): RMS of the triangle residual",
     TR[["domain", "model"] + [f"rms {l}" for l in ("identity", "power", "tanh", "log", "mum")]], "{:.2f}")
# the no-contract runs, against task 2's table
nn = T[(T.struct == "full") & (T.contract == "none") & (T.link == "identity")].set_index(["domain", "model"])
chk = noise.xs("none", level="contract")
md.append("check vs task 2 (none, identity): max |rms - obs_rms| = "
          f"{(nn.tri_rms - chk.obs_rms.reindex(nn.index)).abs().max():.2e}, share {(nn.tri_share - chk.compressed_share.reindex(nn.index)).abs().max():.2e}, "
          f"ratio {(nn.tri_ratio - chk.long_over_chain.reindex(nn.index)).abs().max():.2e}\n")
# all links incl. inside, all runs, BT-lin too
for s in ("lin", "full"):
    q = T[T.struct == s].groupby("link")[["tri_rms", "tri_share", "tri_ratio", "model_ratio"]].median()
    emit(f"4. Over all runs and reports, BT-{s}: median", q.reset_index(), "{:.3f}")

# --------------------------------------------------------------------------------------- 5. downstream
fits_all = {dm: pickle.load(open(f"{F.RAW}/{dm[0]}__{dm[1]}____GRUM__.pkl", "rb")) for dm in REPORTS}
if os.path.isfile(f"{F.RAW}/downstream_B.pkl"):
    BR = pd.read_pickle(f"{F.RAW}/downstream_B.pkl")
    CR = pd.read_pickle(f"{F.RAW}/downstream_compliance.pkl")
    t7 = pd.read_csv(f"{ROOT}/reports/tmp_1219/7_effects/grum_B_all_coefficients.csv")
    t7["clear"] = (t7.lo_pairs > 0) | (t7.hi_pairs < 0)
    t7c = {k: g.set_index(["requirement", "feature", "level"]).clear for k, g in t7.groupby(["domain", "model"])}
    drows, top_rows = [], []
    for _, r in best.iterrows():
        d, m, b = r.domain, r.model, r.best
        Bi = BR[(BR.domain == d) & (BR.model == m) & (BR.link == "identity")].reset_index(drop=True)
        Bb = BR[(BR.domain == d) & (BR.model == m) & (BR.link == b)].reset_index(drop=True)
        assert (Bi.requirement == Bb.requirement).all() and (Bi.level == Bb.level).all()
        rq = Bi.requested.values
        off = (Bi.block == "off-diagonal").values
        big = np.abs(Bi.estimate.values) > 0.5
        flips = np.sign(Bi.estimate.values) != np.sign(Bb.estimate.values)
        clear = t7c.get((d, m))
        clear = clear.reindex(pd.MultiIndex.from_frame(Bi[["requirement", "feature", "level"]])).values.astype(bool)
        ti = set(np.argsort(-np.abs(np.where(off, Bi.estimate.values, 0)))[:10])
        tb = set(np.argsort(-np.abs(np.where(off, Bb.estimate.values, 0)))[:10])
        Ci = CR[(CR.domain == d) & (CR.model == m) & (CR.link == "identity")].reset_index(drop=True)
        Cb = CR[(CR.domain == d) & (CR.model == m) & (CR.link == b)].reset_index(drop=True)
        row = dict(domain=d, model=m, best=b,
                   rho_requested=spearmanr(Bi.estimate[rq], Bb.estimate[rq])[0] if b != "identity" else 1.0,
                   rho_offdiag=spearmanr(Bi.estimate[off], Bb.estimate[off])[0] if b != "identity" else 1.0,
                   sign_flips=int(flips.sum()), sign_flips_big=int((flips & big).sum()),
                   sign_flips_clear=int((flips & clear).sum()), clear_in_task7=int(clear.sum()), coefficients=len(Bi),
                   top10_overlap=len(ti & tb), top10_flips=int(flips[sorted(ti | tb)].sum()),
                   direct_id=Ci.direct_w_under.mean(), direct_best=Cb.direct_w_under.mean(),
                   total_id=Ci.total_under.mean(), total_best=Cb.total_under.mean(),
                   total_max_change=(Cb.total_under - Ci.total_under).abs().max(),
                   rho_total=spearmanr(Ci.total_under, Cb.total_under)[0] if b != "identity" else 1.0,
                   requested_logodds_id=Bi.logodds[rq].median(), requested_logodds_best=Bb.logodds[rq].median())
        drows.append(row)
        for tag, Bx, tops in (("identity", Bi, ti), (b, Bb, tb)):
            for k in sorted(tops, key=lambda k: -abs(Bx.estimate[k])):
                top_rows.append(dict(domain=d, model=m, fit=tag, requirement=Bx.requirement[k], feature=Bx.feature[k],
                                     level=Bx.level[k], estimate=Bx.estimate[k], logodds=Bx.logodds[k],
                                     identity_estimate=Bi.estimate[k], in_other_top10=k in (tb if tag == "identity" else ti)))
    DR = pd.DataFrame(drows)
    # how much of the leakage is "every other weight shrinks": off-diagonal shift = -lambda * the no-contract weight
    # (read the same way, centred), one lambda per fit; R2 = the share of the off-diagonal sum of squares it explains
    import grumfit
    from effects import coef_meta, coefs
    for k, r in DR.iterrows():
        Rr = F.get((r.domain, r.model))
        st = grumfit.setup(Rr)
        meta = coef_meta(st, Rr["items"], Rr["features"])
        off = np.array([x["block"] == "off-diagonal" for x in meta])
        for tag, l in (("id", "identity"), ("best", r.best)):
            b = fits_all[(r.domain, r.model)]["fits"][l]["all"]["b"]
            b0 = b.copy()
            b0[st["q"]:] = np.tile(b[:st["q"]], st["K"])
            s_, w_ = coefs(st, b, meta)[off], coefs(st, b0, meta)[off]
            lam = -(s_ @ w_) / (w_ @ w_)
            DR.loc[k, f"shrink_{tag}"] = lam
            DR.loc[k, f"shrink_R2_{tag}"] = 1 - ((s_ + lam * w_) ** 2).sum() / (s_ ** 2).sum()
    DR.to_csv(f"{OUT}/downstream_best_vs_identity.csv", index=False, float_format="%.6g")
    pd.DataFrame(top_rows).to_csv(f"{OUT}/top10_leakage_best_vs_identity.csv", index=False, float_format="%.6g")
    emit("5. Downstream, the best link (GRUM, held out) against the identity", DR, "{:.3f}")
    # compliance by kind and depth, identity vs best, pooled
    CB = pd.concat([CR[(CR.domain == r.domain) & (CR.model == r.model) & (CR.link.isin(["identity", r.best]))]
                   .assign(which=lambda x: np.where(x.link == "identity", "identity", "best")) for _, r in best.iterrows()])
    q = CB.pivot_table(index=["kind", "depth"], columns="which", values=["direct_w_under", "total_under"], aggfunc="mean")
    q.columns = [f"{a} {b}" for a, b in q.columns]
    emit("5. Compliance by kind and number of requirements, identity vs best link (mean over requirements)", q.reset_index())
    # every link, mean total / direct under per report
    q = CR.pivot_table(index=["domain", "model"], columns="link", values="total_under", aggfunc="mean")[L.LINKS]
    emit("5. Total effect under the contract (mean over requirements), every link", q.reset_index())
    BR.to_csv(f"{OUT}/grum_B_every_link.csv", index=False, float_format="%.6g")
    CR.to_csv(f"{OUT}/compliance_every_link.csv", index=False, float_format="%.6g")

open(f"{OUT}/numbers.md", "w").write("# Every table (generated by assemble.py; the README cites these)\n\n" + "\n".join(md))
print("wrote numbers.md")

# --------------------------------------------------------------------------------------- figures
# 6. the fitted g of every (domain, model), GRUM all pairs. Every link on its own range, scaled to 0-1:
# x = t / t99 (t99 = the 99th percentile of |t| of that fit), y = D^(t) / D^(t99). The identity is the diagonal.
fits = fits_all
fig, axes = plt.subplots(len(DOMS), len(LLMS), figsize=(3.0 * len(LLMS), 2.75 * len(DOMS)), squeeze=False)
for a, d in enumerate(DOMS):
    for b, m in enumerate(LLMS):
        ax = axes[a, b]
        if (d, m) not in fits:
            ax.axis("off")
            continue
        R = F.get((d, m))
        sts, des, dat = F.grum_parts(R)
        g0i = sts["all"]["names"].index("none")
        bl = best[(best.domain == d) & (best.model == m)].best.iloc[0]
        ax.plot([0, 1], [0, 1], ls="--", color="#8a8984", lw=1, label="identity")
        for l in ("power", "tanh", "log", "power_in", "tanh_in", "log_in"):
            f = fits[(d, m)]["fits"][l]["all"]
            tm = float(np.quantile(np.abs(des["all"].t(f["b"])), 0.99))
            x = np.linspace(0, tm, 200)
            y = L.dhat_of(f, x, np.ones_like(x), f["gam"][g0i])
            par = L.param_of(f["fam"], f["phi"])
            lab = f"{l} {L.PARAM[f['fam']]}={'inf' if np.isinf(par) else f'{par:.2f}'}, top {y[-1]:.0f}"
            ax.plot(x / tm, y / y[-1], color=LINK_COLORS[f["fam"]], ls=":" if f["inside"] else "-",
                    lw=2.8 if l == bl else 1.3, label=lab + (" (best)" if l == bl else ""))
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1.02)
        ax.set_title(f"{d} · {m}", fontsize=8.5)
        ax.legend(fontsize=5.6, loc="lower right", handlelength=1.6)
        if b == 0:
            ax.set_ylabel("D^ / D^ at the top")
        if a == len(DOMS) - 1:
            ax.set_xlabel("t / its 99th percentile")
fig.suptitle("Fitted links of the GRUM (all pairs), each on its own range scaled to 0-1; dashed diagonal: the identity. "
             "Solid: gamma outside; dotted: gamma inside (at the no-contract gamma). Thick: the best link held out. "
             "'top' = the log-odds at the 99th percentile of |t|. MUM is a straight line in t (its bend is over d): not drawn.",
             fontsize=8.5, x=0.01, ha="left", wrap=True)
fig.tight_layout(rect=(0, 0, 1, 0.975))
fig.savefig(f"{OUT}/link_functions.png", dpi=130)
plt.close(fig)

# 3. the link parameters with CIs
if boot:
    labs = [f"{d} · {m}" for d, m in REPORTS]
    y = np.arange(len(REPORTS))[::-1]
    panels = [("power", "alpha (power)", 1.0, False), ("tanh", "c (tanh)", None, True), ("log", "c (log)", None, True),
              ("mum", "kappa (MUM)", 0.0, False)]
    fig, axes = plt.subplots(1, 4, figsize=(14, 6.5), sharey=True)
    for ax, (l, name, ref, logx) in zip(axes, panels):
        for k, (d, m) in enumerate(REPORTS):
            r = PR[(PR.domain == d) & (PR.model == m)].iloc[0]
            v, lo, hi = r[l], r[f"{l}_lo"], r[f"{l}_hi"]
            cap = 1e3
            v, lo, hi = [min(x, cap) for x in (v, lo, hi)]
            ax.plot([lo, hi], [y[k]] * 2, color=LLM_COLORS[m], lw=2)
            ax.plot([v], [y[k]], "o", color=LLM_COLORS[m], ms=5, mec="#fcfcfb", mew=1)
        if ref is not None:
            ax.axvline(ref, color="#8a8984", ls="--", lw=1)
        if logx:
            from matplotlib.ticker import FixedLocator, NullFormatter, NullLocator, ScalarFormatter
            ax.set_xscale("log")
            ax.xaxis.set_major_locator(FixedLocator([2, 3, 5, 10, 20, 30, 50]))
            ax.xaxis.set_major_formatter(ScalarFormatter())
            ax.xaxis.set_minor_locator(NullLocator())
            ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_title(name)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(labs, fontsize=7.5)
    for m, c in LLM_COLORS.items():
        axes[-1].plot([], [], "o-", color=c, label=m)
    axes[-1].legend(fontsize=7, loc="lower right")
    fig.suptitle("Link parameters of the GRUM (gamma outside), all pairs; bars = pair-bootstrap 95% interval (B = 200), "
                 "mostly narrower than the dot. Dashed: the identity (alpha = 1, kappa = 0; for c it is c = inf)",
                 fontsize=9, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(f"{OUT}/link_parameters_ci.png", dpi=130)
    plt.close(fig)

# 4. compression before / after
fig, axes = plt.subplots(1, 2, figsize=(11, 6), sharey=True)
y = np.arange(len(TRb))[::-1]
labs = [f"{r.domain} · {r.model}" for _, r in TRb.iterrows()]
for ax, (a, b, name, ref) in zip(axes, [("share identity", "share best", "compressed share of the transitive triads", 0.5),
                                         ("ratio identity", "ratio best", "median long / (two short)", 1.0)]):
    for k, (_, r) in enumerate(TRb.iterrows()):
        ax.plot([r[a], r[b]], [y[k]] * 2, color="#c3c2b7", lw=1.5)
        ax.plot([r[a]], [y[k]], "o", color="#8a8984", ms=5)
        ax.plot([r[b]], [y[k]], "o", color=LLM_COLORS[r.model], ms=6, mec="#fcfcfb", mew=1)
    ax.axvline(ref, color="#8a8984", ls="--", lw=1)
    ax.set_title(name)
axes[0].set_yticks(y)
axes[0].set_yticklabels(labs, fontsize=7.5)
axes[0].plot([], [], "o", color="#8a8984", label="identity (task 2)")
axes[0].plot([], [], "o", color="#257de0", label="after the best link (colour = model)")
axes[0].legend(fontsize=7, loc="lower left")
fig.suptitle("Compression before and after the best link (BT-full per run, median over the runs). "
             "Dashed: no compression (noise gives 50% and a ratio near 1)", fontsize=9, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(f"{OUT}/compression_after.png", dpi=130)
plt.close(fig)
print("figures written")
