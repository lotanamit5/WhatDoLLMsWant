"""The three figures of reports/tmp_1219_links/distance/, from the cache of distgrum.py and its csv tables."""
import os
import pickle
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import distgrum as G  # noqa: E402
from common import REPORTS, ROOT, fig_style  # noqa: E402

OUT = os.path.join(ROOT, "reports", "tmp_1219_links", "distance")
plt = fig_style()
DOM = {"area_rugs": "rugs", "office_chairs": "chairs", "real_laptops": "real laptops", "real_stocks": "stocks",
       "synthetic_cars": "cars", "synthetic_laptops": "synth. laptops"}
C = {"identity": "#8a8983", "tanh": "#6a4ce2", "l1": "#008a17"}
NAME = {"identity": "plain GRUM", "tanh": "cap (tanh)", "l1": "distance (Shubatt & Yang)"}

# 1. held-out error with and without leakage
H = pd.read_csv(f"{OUT}/heldout.csv")
g = H.pivot_table(index=["domain", "model"], columns="dist", values=["full", "diag"])
b = g[("full", "identity")]
T = pd.DataFrame({"id_no": g[("diag", "identity")] / b, "l1_no": g[("diag", "l1")] / b, "l1": g[("full", "l1")] / b}).mul(100).sort_values("l1_no", ascending=False)
fig, ax = plt.subplots(figsize=(9, 7.2), layout="constrained")
y = np.arange(len(T))
ax.hlines(y, T.l1, T.l1_no, color=C["l1"], lw=2, alpha=0.45, zorder=2)
ax.hlines(y, 100, T.id_no, color=C["identity"], lw=2, alpha=0.45, zorder=2)
ax.scatter(T.id_no, y, s=48, facecolor="#fcfcfb", edgecolor=C["identity"], lw=1.8, zorder=3, label="plain GRUM, no leakage allowed")
ax.scatter(np.full(len(T), 100), y, s=48, color=C["identity"], zorder=3, label="plain GRUM, with leakage (= 100)")
ax.scatter(T.l1_no, y, s=48, facecolor="#fcfcfb", edgecolor=C["l1"], lw=1.8, zorder=4, label="distance, no leakage allowed")
ax.scatter(T.l1, y, s=48, color=C["l1"], zorder=4, label="distance, with leakage")
ax.set_yticks(y, [f"{DOM[d]} · {m}" for d, m in T.index], fontsize=8.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel("held-out squared error of D (plain GRUM with leakage = 100; lower is better)")
ax.set_title(f"Distance WITHOUT leakage beats plain GRUM WITH leakage in {int((T.l1_no < 100).sum())} of {len(T)} reports")
fig.legend(loc="outside lower center", ncol=2, fontsize=8.5)
fig.savefig(f"{OUT}/with_without_leakage.png", dpi=150)

# 2. the leakage plain GRUM reads in a world without leakage
post = {dm: pickle.load(open(G.name("post", dm), "rb")) for dm in REPORTS}
fig, axes = plt.subplots(2, 3, figsize=(11.5, 7.8), layout="constrained")
for ax, d in zip(axes.flat, DOM):
    xs, ys = [], []
    for dm, p in post.items():
        if dm[0] == d:
            off = np.array([m["block"] == "off-diagonal" for m in p["meta"]])
            xs.append(p["spur"]["l1"][off])
            ys.append(p["est"]["identity"][off])
    r2 = [1 - ((v - u) ** 2).sum() / (v ** 2).sum() for u, v in zip(xs, ys)]
    x, v = np.concatenate(xs), np.concatenate(ys)
    lim = np.quantile(np.abs(np.r_[x, v]), 0.995) * 1.1
    ax.plot([-lim, lim], [-lim, lim], color="#3f3e3a", lw=0.9, ls="--")
    ax.axhline(0, color="#c3c2b7", lw=0.8)
    ax.axvline(0, color="#c3c2b7", lw=0.8)
    ax.scatter(x, v, s=10, color=C["l1"], alpha=0.45, lw=0)
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal")
    ax.set_title(f"{DOM[d]}: {100 * min(r2):.0f}–{100 * max(r2):.0f}% reproduced")
fig.supxlabel("leakage plain GRUM reads in simulated data WITHOUT leakage (log-odds)", fontsize=9.5, color="#52514e")
fig.supylabel("leakage plain GRUM reads in the real data (log-odds)", fontsize=9.5, color="#52514e")
fig.suptitle("How much of plain GRUM's leakage appears with no leakage at all? Each point is one coefficient; dashed: all of it. "
             "Range: over the LLMs.", x=0.01, ha="left", fontsize=10)
fig.savefig(f"{OUT}/leakage_without_leakage.png", dpi=150)

# 3. SST violations
S = pd.read_csv(f"{OUT}/triangles_all_runs.csv").groupby(["domain", "model", "dist"])[["obs_sst", "sst"]].mean().mul(100).reset_index()
fig, ax = plt.subplots(figsize=(6.6, 6.3), layout="constrained")
ax.plot([0, 48], [0, 48], color="#3f3e3a", lw=0.9, ls="--", zorder=1)
for m, mk in (("identity", "o"), ("tanh", "s"), ("l1", "^")):
    s = S[S.dist == m]
    ax.scatter(s.obs_sst, s.sst, s=52, color=C[m], marker=mk, edgecolor="#fcfcfb", lw=0.8, zorder=3, label=f"{NAME[m]}: mean {s.sst.mean():.0f}%")
ax.set(xlim=(0, 48), ylim=(0, 48), aspect="equal", xlabel="triads that violate SST in the data, %", ylabel="the same from the fitted model + noise, %")
ax.set_title(f"Violations of strong transitivity, per report (data: mean {S[S.dist == 'l1'].obs_sst.mean():.0f}%)")
ax.legend(loc="upper left", fontsize=8.5)
fig.savefig(f"{OUT}/sst_violations.png", dpi=150)
print("figures written")
