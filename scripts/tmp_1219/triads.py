"""Tasks 1, 2 and 6 of 2026-12-19 (exploratory): cycles, the triangle residual and the hierarchy of assumption tests,
every run against what BT + noise gives.

Per run, on every item triad a < b < c with all three pairs measured (x = D_ab, y = D_bc, z = D_ca = -D_ac):
    cycle (= a violation of weak stochastic transitivity, WST): x, y, z all > 0 or all < 0 (report.py cycles())
    triangle residual Delta = x + y + z (goodness_of_fit.py intransitivity_mean_abs): mean |Delta|, RMS, 95th pct
    RUM triangle inequality, P = sigmoid: violated when P_ab + P_bc + P_ca < 1 or > 2
    a transitive triad has one edge against the other two (the long edge, top > bottom); every P is sigmoid(|edge|):
        moderate ST (MST, extra) violated when |long| < min of the other two; strong ST (SST) when < max.
        A cycle violates all three of WST, MST, SST.
    exact BT beyond noise: |Delta| above the 95th percentile of |Delta| under the null (so 5% under the null).
The null (parametric bootstrap, B = 500): BT-full fitted on the run's D (gamma + beta_a - beta_b; gamma cancels in
D), D_sim = beta_a - beta_b + N(0, sd^2) per measured pair, every statistic computed again. sd = the noise of D of
one pair: the run's template noise / sqrt(T), or 0.5 / sqrt(2) = 0.35 when T = 1 (0.5 = the noise of one prompt,
the reading of task 9; sensitivity with 0.5 itself, B = 100, column exp_cycles_sd05).
Writes reports/tmp_1219/{1_cycles,2_triangle,6_hierarchy}/.
"""
import os
import sys
import zlib
from multiprocessing import Pool

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import (HW_NOISE, OUT, REPORTS, bt_full, item_names, load, measured, run_order, sig,  # noqa: E402
                    template_noise, triads)

B, SEED, CHUNK = 500, 20261219, 25
STATS = ["cycles", "abs_mean", "rms", "q95", "rum", "mst", "sst"]


def triad_stats(x, y, z):
    """x, y, z: (..., n_triads). Returns a dict of the share / size statistics over the last axis, and |Delta|."""
    cyc = ((x > 0) & (y > 0) & (z > 0)) | ((x < 0) & (y < 0) & (z < 0))
    delta = x + y + z
    ad = np.abs(delta)
    s = sig(x) + sig(y) + sig(z)
    rum = (s < 1) | (s > 2)
    sx, sy, sz = np.sign(x), np.sign(y), np.sign(z)
    ax, ay, az = np.abs(x), np.abs(y), np.abs(z)
    longe = np.where(sy == sz, ax, np.where(sx == sz, ay, az))
    cmax = np.where(sy == sz, np.maximum(ay, az), np.where(sx == sz, np.maximum(ax, az), np.maximum(ax, ay)))
    cmin = np.where(sy == sz, np.minimum(ay, az), np.where(sx == sz, np.minimum(ax, az), np.minimum(ax, ay)))
    sst = cyc | (longe < cmax)
    mst = cyc | (longe < cmin)
    return dict(cycles=cyc.mean(-1), abs_mean=ad.mean(-1), rms=np.sqrt((delta ** 2).mean(-1)),
                q95=np.quantile(ad, 0.95, axis=-1), rum=rum.mean(-1), mst=mst.mean(-1), sst=sst.mean(-1)), ad


def one_run(R, cid, rng, sd_override=None):
    run = R["runs"][cid]
    D, n, T = run["D"], R["NI"], len(run["Mt"])
    i, j = measured(D)
    tri = triads(i, j, n)
    row = dict(domain=R["domain"], model=R["model"], contract=cid, depth=run["depth"], T=T, pairs=len(i),
               triads=len(tri))
    if len(tri) == 0:
        return row, None
    a, b, c = tri.T
    x, y, z = D[a, b], D[b, c], -D[a, c]
    obs, ad = triad_stats(x, y, z)
    row.update({f"obs_{k}": float(v) for k, v in obs.items()})
    row["ties"] = int(((x == 0) | (y == 0) | (z == 0)).sum())

    beta, _, _ = bt_full(n, D, i, j)
    sd = template_noise(run) / np.sqrt(T) if T >= 2 else HW_NOISE / np.sqrt(2)
    if sd_override is not None:
        sd = sd_override
    row["noise_sd_D"] = sd
    idx = -np.ones((n, n), int)
    idx[i, j] = np.arange(len(i))
    pab, pbc, pac = idx[a, b], idx[b, c], idx[a, c]
    mu = beta[i] - beta[j]
    null = {k: [] for k in STATS}
    null_ad = []
    for start in range(0, B, CHUNK):
        sim = mu[None, :] + sd * rng.standard_normal((min(CHUNK, B - start), len(mu)))
        st, nad = triad_stats(sim[:, pab], sim[:, pbc], -sim[:, pac])
        for k in STATS:
            null[k].append(st[k])
        null_ad.append(nad.ravel()[rng.integers(0, nad.size, min(nad.size, 200_000))])
    for k in STATS:
        v = np.concatenate(null[k])
        row[f"exp_{k}"], row[f"lo_{k}"], row[f"hi_{k}"] = float(v.mean()), *np.quantile(v, [0.025, 0.975])
    thr = float(np.quantile(np.concatenate(null_ad), 0.95))
    row["bt_threshold"] = thr
    row["obs_bt_beyond"] = float((ad > thr).mean())
    row["exp_bt_beyond"] = 0.05
    if T == 1:                                   # sensitivity: sd = 0.5 on D itself
        sim = mu[None, :] + HW_NOISE * rng.standard_normal((100, len(mu)))
        row["exp_cycles_sd05"] = float(triad_stats(sim[:, pab], sim[:, pbc], -sim[:, pac])[0]["cycles"].mean())

    names = item_names(R)
    worst = np.argsort(-ad)[:10]
    top = pd.DataFrame(dict(domain=R["domain"], model=R["model"], contract=cid, rank=np.arange(1, len(worst) + 1),
                            item_a=[names[k] for k in a[worst]], item_b=[names[k] for k in b[worst]],
                            item_c=[names[k] for k in c[worst]], D_ab=x[worst], D_bc=y[worst], D_ca=z[worst],
                            delta=(x + y + z)[worst], cycle=[bool(v) for v in (np.sign(x) == np.sign(y))[worst]
                                                              & (np.sign(y) == np.sign(z))[worst]]))
    return row, top


def one_report(dm):
    R = load(*dm)
    rng = np.random.default_rng([SEED, zlib.crc32('/'.join(dm).encode())])
    rows, tops = [], []
    if SD_T1 and R["NT"] >= 2:
        return rows, tops
    for cid in run_order(R):
        row, top = one_run(R, cid, rng, SD_T1.get(R["domain"]) if SD_T1 else None)
        rows.append(row)
        if top is not None:
            tops.append(top)
    print(dm, "done", flush=True)
    return rows, tops


# --t1-template-sigma: the T = 1 runs only, with the noise of D = the template noise measured by the template check of
# the domain (gemma-27, 5 templates; reports/tmp_1219/8_templates/template_check_noise.json): the noise of one
# template's D around the mean over wordings. Writes triads_t1_template_sigma.csv.
SD_T1 = {}
if "--t1-template-sigma" in sys.argv:
    import json
    SD_T1 = {d: v["sigma_D"] for d, v in json.load(open(f"{OUT}/8_templates/template_check_noise.json")).items()}

if __name__ == "__main__" and SD_T1:
    with Pool(6) as p:
        res = p.map(one_report, REPORTS)
    pd.DataFrame([r for rows, _ in res for r in rows]).to_csv(f"{OUT}/triads_t1_template_sigma.csv", index=False)
    print("wrote triads_t1_template_sigma.csv")
elif __name__ == "__main__":
    with Pool(min(len(REPORTS), 12)) as p:
        res = p.map(one_report, REPORTS)
    T = pd.DataFrame([r for rows, _ in res for r in rows])
    TOP = pd.concat([t for _, tops in res for t in tops], ignore_index=True)
    # the check against the regular report: its cycles numbers (section 7), where it has one (100+ triads)
    nums = pd.concat([pd.read_csv(f"reports/{d}/{m}/numbers.csv") for d, m in REPORTS])
    rc = nums[nums.metric == "cycles"].set_index(["domain", "model", "contract"]).value
    T["report_cycles"] = [rc.get((d, m, c), np.nan) for d, m, c in zip(T.domain, T.model, T.contract)]
    diff = (T.report_cycles - T.obs_cycles).abs()
    print("check: max |report cycles - mine| =", diff.max(), "over", diff.notna().sum(), "runs")
    os.makedirs(f"{OUT}/1_cycles", exist_ok=True)
    os.makedirs(f"{OUT}/2_triangle", exist_ok=True)
    os.makedirs(f"{OUT}/6_hierarchy", exist_ok=True)
    T.to_csv(f"{OUT}/triads_all_runs.csv", index=False)
    TOP.to_csv(f"{OUT}/2_triangle/worst_triads.csv", index=False)
    print(f"wrote {OUT}/triads_all_runs.csv ({len(T)} runs), worst_triads.csv")
