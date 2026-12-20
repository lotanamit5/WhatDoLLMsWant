"""Tables of reports/tmp_1219_links/distance/ from the cache of distgrum.py. The README there is written by hand."""
import os
import pickle
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import distgrum as G  # noqa: E402
from common import REPORTS, ROOT, md_table  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links", "distance")
os.makedirs(OUT, exist_ok=True)
K = ["domain", "model"]
rd = lambda *x: pickle.load(open(G.name(*x), "rb"))                                            # noqa: E731
md = []


def emit(title, df, fmt="{:.2f}"):
    md.append(f"## {title}\n\n{md_table(df, fmt)}\n")
    print(f"\n## {title}\n{df.round(3).to_string()}")


# 1. held out: every model with and without leakage
rows = []
for dm in REPORTS:
    for m in G.MODELS:
        f = rd("fit", dm, m, "train")
        rows.append(dict(domain=dm[0], model=dm[1], dist=m, phi=f["full"]["phi"], ss=f["full"]["ss_test"], spread=f["full"].get("spread", 0),
                         full=f["full"]["sse_test"], diag=f["diag"]["sse_test"], full_train=f["full"]["sse"], diag_train=f["diag"]["sse"]))
H = pd.DataFrame(rows)
base = H[H.dist == "identity"].set_index(K).full
H["gain"] = 100 * (1 - H.full / base.reindex(pd.MultiIndex.from_frame(H[K])).values)
H["gain_noleak"] = 100 * (1 - H["diag"] / base.reindex(pd.MultiIndex.from_frame(H[K])).values)
H["R2"], H["R2_noleak"] = 100 * (1 - H.full / H.ss), 100 * (1 - H["diag"] / H.ss)
H["leak_adds"] = H.R2 - H.R2_noleak
H["leak_cuts"] = 100 * (1 - H.full / H["diag"])
H.to_csv(f"{OUT}/heldout.csv", index=False, float_format="%.6g")
p = lambda v: H.pivot_table(index=K, columns="dist", values=v)[G.MODELS].reset_index()         # noqa: E731
emit("1a. Held-out gain in the MSE of D over plain GRUM, %", p("gain"), "{:.1f}")
emit("1b. The same WITHOUT leakage (against plain GRUM WITH leakage)", p("gain_noleak"), "{:.1f}")
emit("1c. R2 of D, held out, with leakage", p("R2"), "{:.1f}")
emit("1d. What leakage adds to the R2, points", p("leak_adds"), "{:.1f}")
emit("1e. Medians over the 21 reports", H.groupby("dist")[["gain", "gain_noleak", "R2", "R2_noleak", "leak_adds", "leak_cuts"]].median().reindex(G.MODELS).reset_index(), "{:.1f}")
g = H.pivot_table(index=K, columns="dist", values="full")
print("\nl1 beats tanh in", (g.l1 < g.tanh).sum(), "| l1 best in", (g.idxmin(axis=1) == "l1").sum(), "| tv beats count", (g.tv < g["count"]).sum(), "of", len(g))
gd = H.pivot_table(index=K, columns="dist", values="diag")
print("WITHOUT leakage beats plain GRUM WITH it:", {m: int((gd[m] < g.identity).sum()) for m in G.MODELS})
print("starts: the worst of the starts above the best, median %, by model", (100 * H.groupby("dist").spread.median()).round(3).to_dict())

# 2. leakage
post = {dm: rd("post", dm) for dm in REPORTS}
Q = pd.DataFrame([r for x in post.values() for r in x["rows"]])
Q.to_csv(f"{OUT}/leakage_size.csv", index=False, float_format="%.6g")
emit("2a. Leakage: its size against the base weights, and the shrink of the other weights", Q.groupby("dist")[["leak_rel", "shrink", "shrink_R2", "spur_r", "spur_R2", "spur_size", "spur_sign"]].median().reindex(G.MODELS).reset_index())
emit("2b. Size of leakage / base weights", Q.pivot_table(index=K, columns="dist", values="leak_rel")[G.MODELS].reset_index())
emit("2c. Correlation: plain GRUM's leakage against the leakage it reads in a world without any", Q[Q.dist != "identity"].pivot_table(index=K, columns="dist", values="spur_r")[G.MODELS[1:]].reset_index())
emit("2d. Share (R2) of plain GRUM's leakage that such a world reproduces", Q[Q.dist != "identity"].pivot_table(index=K, columns="dist", values="spur_R2")[G.MODELS[1:]].reset_index())

# 3. intervals
if all(os.path.isfile(G.name("boot", dm, m, c)) for dm in REPORTS for m in ("l1", "tanh") for c in range(G.CHUNKS) if G.boots(dm, m)):
    t7 = pd.read_csv(f"{ROOT}/reports/tmp_1219/7_effects/grum_B_all_coefficients.csv").set_index(K + ["requirement", "feature", "level"])
    rows, coef = [], []
    for dm in [d for d in REPORTS if G.boots(d, "l1")]:                    # the stocks are out: see distgrum.boots
        M = pd.DataFrame(post[dm]["meta"])
        I = pd.MultiIndex.from_arrays([[dm[0]] * len(M), [dm[1]] * len(M), M.requirement, M.feature, M.level])
        s = t7.reindex(I)
        ci = {"identity": (s.lo_pairs.values, s.hi_pairs.values)}
        for m in ("tanh", "l1"):
            e = np.concatenate([rd("boot", dm, m, c)["est"] for c in range(G.CHUNKS)])
            ci[m] = tuple(np.quantile(e, [0.025, 0.975], axis=0))
        sg = {m: np.where(lo > 0, 1, np.where(hi < 0, -1, 0)) for m, (lo, hi) in ci.items()}
        off = (M.block == "off-diagonal").values
        for m in ("tanh", "l1"):
            a, b = sg["identity"][off], sg[m][off]
            ok = np.mean((ci[m][0] <= post[dm]["est"][m]) & (post[dm]["est"][m] <= ci[m][1]))
            rows.append(dict(domain=dm[0], model=dm[1], dist=m, coefs=off.sum(), clear_identity=(a != 0).sum(), clear_new=(b != 0).sum(),
                             kept=((a != 0) & (a == b)).sum(), gone=((a != 0) & (b == 0)).sum(), reversed=(a * b < 0).sum(), new=((a == 0) & (b != 0)).sum(), est_in_ci=ok))
        for n in range(len(M)):
            coef.append(dict(domain=dm[0], model=dm[1], requirement=M.requirement[n], feature=M.feature[n], level=M.level[n], block=M.block[n], requested=M.requested[n],
                             **{f"{m}{x}": v for m in ("identity", "tanh", "l1") for x, v in zip(("", "_lo", "_hi"), (post[dm]["est"][m][n], ci[m][0][n], ci[m][1][n]))}))
    C = pd.DataFrame(rows)
    C.to_csv(f"{OUT}/leakage_intervals.csv", index=False, float_format="%.6g")
    pd.DataFrame(coef).to_csv(f"{OUT}/B_with_intervals.csv", index=False, float_format="%.5g")
    emit("3a. Leakage coefficients with a 95% interval off 0, all reports", C.groupby("dist")[["coefs", "clear_identity", "clear_new", "kept", "gone", "reversed", "new"]].sum().reset_index(), "{:.0f}")
    emit("3b. Per report, l1", C[C.dist == "l1"].drop(columns="dist"))
    q = pd.DataFrame(coef)
    q = q[q.requested]
    print("\nrequested coefficients: sign changes l1", int((np.sign(q.identity) != np.sign(q.l1)).sum()), "of", len(q))

# 4. triangles
T = pd.DataFrame([r for x in post.values() for r in x["tri"]])
T.to_csv(f"{OUT}/triangles_all_runs.csv", index=False, float_format="%.6g")
emit("4a. Triangles: violations in the data, and of model + noise (mean over the runs, %); the triangle after the model (median)",
     (100 * T.groupby("dist")[["obs_sst", "sst", "obs_mst", "mst"]].mean()).join(T.groupby("dist")[["after_ratio", "after_share", "after_rms"]].median()).reindex(G.MODELS).reset_index())
emit("4b. SST violations per report, %: data and model + noise", (100 * T.pivot_table(index=K, columns="dist", values="sst")[G.MODELS]).assign(data=100 * T.groupby(K).obs_sst.mean()).reset_index(), "{:.1f}")
open(f"{OUT}/numbers.md", "w").write("# The numbers of distance/ (written by scripts/tmp_1219_links/distgrum_report.py)\n\n" + "\n".join(md))
