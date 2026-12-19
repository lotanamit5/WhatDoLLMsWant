"""Tasks 3, 4 and 5 of 2026-12-19 (exploratory): sharpness on the learned model, likelihood fit ladders, compliance
via the learned model in probability. Every run of the 21 regular reports (scripts/tmp_1219/common.py).

Task 4, the likelihood. Gaussian on the prompt rows Y with a FIXED noise variance s2 (so the saturated model does not
fit "exactly" for free): logL = -N/2 log(2 pi s2) - RSS / (2 s2). With both orders and T templates per pair,
    RSS_rows = W + 2T [ sum (S - gamma)^2 + sum (D - f)^2 ]        (common.py)
so every fit is OLS on D (the preference) and on S (the slot push). s2: T >= 2 = the run's own variance of Y inside a
cell (over its templates); T = 1 = sigma_Y^2 of the template check of the domain (task 8: gemma-27, 5 templates).
    base  gamma only (no preference)          M1  gamma + BT-lin (feature weights)
    M2    gamma + BT-full (a score per item)  M3  saturated: a free mean per ordered pair (RSS = W)
    share captured by M = (logL_M - logL_base) / (logL_M3 - logL_base)  (= the share of RSS_base - W it removes)
    held-out: fitted on the pairs outside grum.TEST, logL of the rows of the TEST pairs; there the ceiling is the
    true cell mean (RSS = W of the test pairs).
The GRUM ladder, one per (domain, model), all runs together (grumfit.py): bt (ignores the contract) -> diag
(compliance only) -> full GRUM (+ leakage) -> ceiling: a BT-lin per run. One shared gamma throughout; then one
shared gamma against a gamma per run (contract).

Task 3. Sharpness of a model = the mean over ALL item pairs of |2 sigmoid(u_a - u_b) - 1| = tanh(|u_a - u_b| / 2).
u from BT-lin and BT-full of the run, and from the GRUM (fitted on all the runs of the model). Beside it the
report's number (tanh(|D| / 2) over the measured pairs) and the same model over the measured pairs only.

Task 5. For every requirement "f = v" of every contract, from the GRUM (all runs) and from BT-lin per run:
    direct = the win probability of the item with v against an item that differs ONLY in f (= sigmoid of the
             difference of the two level weights), averaged over the other levels of f (direct_w: weighted by the
             number of items with that level - a level of one item carries that item's own identity). A direction on a number
             ("pe=low"): sigmoid(slope (z_x - z_y)), x on the asked side, averaged over the item pairs whose values
             differ.  Before = the no-contract model; under = the contract's.
    total  = the mean model win probability of the item with v over every item pair where one has v and the other
             not (the other features free). A direction: every item pair with two different values.
    measured total = the same pairs, sigmoid(D) of the data, where measured.
Next to the report's section-3 number (numbers.csv): level against level (win rate under the contract) for a level,
the win rate of the item on the asked side for a direction.
Writes reports/tmp_1219/{3_sharpness,4_ladders,5_compliance}/.
"""
import json
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import (CACHE, OUT, REPORTS, bt_full, bt_lin, encode, load, measured, run_order, sig)  # noqa: E402
import grumfit  # noqa: E402
from src import grum  # noqa: E402

SY = {d: v["sigma_Y"] for d, v in json.load(open(f"{OUT}/8_templates/template_check_noise.json")).items()}


def within(run, i, j):
    """W = the SS of Y around its cell mean, over the templates, for the pairs (i, j), both orders."""
    Mt = run["Mt"]
    if len(Mt) < 2:
        return 0.0
    a, b = Mt[:, i, j], Mt[:, j, i]
    return float(((a - a.mean(0)) ** 2).sum() + ((b - b.mean(0)) ** 2).sum())


def ll(rss, n, s2):
    return -n / 2 * np.log(2 * np.pi * s2) - rss / (2 * s2)


def per_run_ladder(R, cid, Z, TM):
    run = R["runs"][cid]
    D, S, T = run["D"], run["S"], len(run["Mt"])
    i, j = measured(D)
    P = len(i)
    W = within(run, i, j)
    s2 = W / (2 * P * (T - 1)) if T >= 2 else SY[R["domain"]] ** 2
    ssS = float(((S[i, j] - S[i, j].mean()) ** 2).sum())
    _, rl, kl = bt_lin(Z, D, i, j)
    _, rf, kf = bt_full(R["NI"], D, i, j)
    N = 2 * P * T
    rss = dict(base=W + 2 * T * (ssS + float((D[i, j] ** 2).sum())), M1=W + 2 * T * (ssS + rl),
               M2=W + 2 * T * (ssS + rf), M3=W)
    k = dict(base=1, M1=1 + kl, M2=1 + kf, M3=2 * P)
    row = dict(domain=R["domain"], model=R["model"], contract=cid, depth=run["depth"], T=T, pairs=P, rows=N,
               noise_sd_Y=np.sqrt(s2), noise_source="own templates" if T >= 2 else "template check (gemma-27)",
               slot_part=ssS / (ssS + float((D[i, j] ** 2).sum())))
    for m in rss:
        L = ll(rss[m], N, s2)
        row.update({f"logL_{m}": L, f"k_{m}": k[m], f"AIC_{m}": 2 * k[m] - 2 * L, f"BIC_{m}": k[m] * np.log(N) - 2 * L})
    for m in ("M1", "M2"):
        row[f"share_{m}"] = (rss["base"] - rss[m]) / (rss["base"] - rss["M3"])
        row[f"share_D_{m}"] = 1 - (rss[m] - W - 2 * T * ssS) / (2 * T * float((D[i, j] ** 2).sum()))
    row["best_AIC"] = min(rss, key=lambda m: row[f"AIC_{m}"])
    row["best_BIC"] = min(rss, key=lambda m: row[f"BIC_{m}"])
    if T == 1:                       # the same choice with s2 = 0.5^2
        row["best_BIC_s05"] = min(rss, key=lambda m: k[m] * np.log(N) - 2 * ll(rss[m], N, 0.25))
    # held out: the TEST pairs
    te = TM[i, j]
    ti, tj, vi, vj = i[~te], j[~te], i[te], j[te]
    g = S[ti, tj].mean()
    Wt = within(run, vi, vj)
    Nt = 2 * te.sum() * T
    Xl = Z[ti] - Z[tj]
    wl = np.linalg.lstsq(Xl, D[ti, tj], rcond=None)[0]
    bf, _, _ = bt_full(R["NI"], D, ti, tj)
    yt, st_ = D[vi, vj], float(((S[vi, vj] - g) ** 2).sum())
    pred = dict(base=np.zeros(te.sum()), M1=(Z[vi] - Z[vj]) @ wl, M2=bf[vi] - bf[vj])
    rt = {m: Wt + 2 * T * (st_ + float(((yt - p) ** 2).sum())) for m, p in pred.items()}
    for m in rt:
        row[f"test_logL_per_row_{m}"] = ll(rt[m], Nt, s2) / Nt
    for m in ("M1", "M2"):
        row[f"test_share_{m}"] = (rt["base"] - rt[m]) / (rt["base"] - Wt)
    return row


def grum_ladder(R):
    st = grumfit.setup(R)
    G, h, yy = grumfit.normal(st)
    fits = {m: grumfit.solve(G, h, yy, st["blocks"][m]) for m in ("bt", "diag", "full")}
    Z, T = st["Z"], R["NT"]
    W, ssS_shared, ssS_own, N, rl_sum, kl_sum, P_sum = 0.0, 0.0, 0.0, 0, 0.0, 0, 0
    allS = np.concatenate([r["s"] for r in st["runs"].values()])
    for c, r in st["runs"].items():
        run = R["runs"][c]
        W += within(run, r["i"], r["j"])
        ssS_shared += float(((r["s"] - allS.mean()) ** 2).sum())
        ssS_own += float(((r["s"] - r["s"].mean()) ** 2).sum())
        N += 2 * len(r["i"]) * T
        P_sum += len(r["i"])
        _, rl, kl = bt_lin(Z, run["D"], r["i"], r["j"])
        rl_sum += rl
        kl_sum += kl
    s2 = W / (2 * P_sum * (T - 1)) if T >= 2 else SY[R["domain"]] ** 2
    nr = len(st["runs"])
    rssD = dict(base=yy, bt=fits["bt"][1], diag=fits["diag"][1], full=fits["full"][1], per_run=rl_sum)
    kD = dict(base=0, bt=fits["bt"][2], diag=fits["diag"][2], full=fits["full"][2], per_run=kl_sum)
    out = dict(domain=R["domain"], model=R["model"], runs=nr, requirements=st["K"], q=st["q"], T=T, rows=N,
               noise_sd_Y=np.sqrt(s2))
    for m in rssD:
        rss = W + 2 * T * (ssS_shared + rssD[m])
        L = ll(rss, N, s2)
        out.update({f"logL_{m}": L, f"k_{m}": 1 + kD[m], f"AIC_{m}": 2 * (1 + kD[m]) - 2 * L,
                    f"BIC_{m}": (1 + kD[m]) * np.log(N) - 2 * L})
    L = ll(W, N, s2)
    out.update(logL_saturated=L, k_saturated=2 * P_sum, AIC_saturated=4 * P_sum - 2 * L,
               BIC_saturated=2 * P_sum * np.log(N) - 2 * L)
    gap = rssD["bt"] - rssD["per_run"]
    for m in ("diag", "full"):
        out[f"share_{m}"] = (rssD["bt"] - rssD[m]) / gap if gap > 0 else np.nan
    out["share_bt_of_all"] = (rssD["base"] - rssD["bt"]) / (rssD["base"] - rssD["per_run"])
    # gamma: one shared against one per run (contract); only the S part changes
    dL = (2 * T * (ssS_shared - ssS_own)) / (2 * s2)
    out.update(gamma_shared=float(allS.mean()), gamma_per_run_sd=float(np.std([r["s"].mean() for r in st["runs"].values()])),
               gamma_per_run_min=float(min(r["s"].mean() for r in st["runs"].values())),
               gamma_per_run_max=float(max(r["s"].mean() for r in st["runs"].values())),
               gamma_dlogL=dL, gamma_dk=nr - 1, gamma_dAIC=2 * (nr - 1) - 2 * dL, gamma_dBIC=(nr - 1) * np.log(N) - 2 * dL)
    # held out
    tr, te = grumfit.setup(R, "train"), grumfit.setup(R, "test")
    Gt, ht, yyt = grumfit.normal(tr)
    base_t = sum(float((r["y"] ** 2).sum()) for r in te["runs"].values())
    tr_rss = {}
    for m in ("bt", "diag", "full"):
        beta = grumfit.solve(Gt, ht, yyt, tr["blocks"][m])[0]
        tr_rss[m] = sum(float(((r["y"] - r["dz"] @ grumfit.weights_of(tr, beta, r["x"])) ** 2).sum())
                        for r in te["runs"].values())
    pr = 0.0
    for c, r in te["runs"].items():
        t = tr["runs"][c]
        w = np.linalg.lstsq(t["dz"], t["y"], rcond=None)[0]
        pr += float(((r["y"] - r["dz"] @ w) ** 2).sum())
    tr_rss["per_run"] = pr
    for m, v in tr_rss.items():
        out[f"test_R2_{m}"] = 1 - v / base_t
    g = tr_rss["bt"] - tr_rss["per_run"]
    for m in ("diag", "full"):
        out[f"test_share_{m}"] = (tr_rss["bt"] - tr_rss[m]) / g if g > 0 else np.nan
    return out, st, fits["full"][0]


def sharp(u, i=None, j=None):
    if i is None:
        i, j = np.triu_indices(len(u), 1)
    return float(np.tanh(np.abs(u[i] - u[j]) / 2).mean())


def compliance_rows(R, st, beta, lin_w):
    """Task 5. lin_w: {run: BT-lin weight vector in Z space}."""
    items, Z, feat, lab = R["items"], st["Z"], st["feat"], st["lab"]
    kinds = R["features"]
    none = R["runs"]["none"]
    w0_g = grumfit.weights_of(st, beta, grum.x_of({}, st["reqs"]))
    rows = []
    for cid in run_order(R):
        if cid == "none":
            continue
        con = R["runs"][cid]["con"]
        wc_g = grumfit.weights_of(st, beta, grum.x_of(con, st["reqs"]))
        for f, v in con.items():
            row = dict(domain=R["domain"], model=R["model"], contract=cid, depth=len(con), feature=f, asked=v,
                       kind="direction" if kinds[f] in ("number", "log") else "level")
            if row["kind"] == "level":
                fv = items[f].astype(str).values
                has = fv == v
                xi, yi = np.nonzero(has[:, None] & ~has[None, :])
                for src, w0, wc in (("grum", w0_g, wc_g), ("lin", lin_w["none"], lin_w[cid])):
                    l0, lc = grumfit.level_weights(st, w0, f, items), grumfit.level_weights(st, wc, f, items)
                    others = [l for l in l0 if l != v]
                    row[f"direct_before_{src}"] = np.mean([sig(l0[v] - l0[l]) for l in others])
                    row[f"direct_under_{src}"] = np.mean([sig(lc[v] - lc[l]) for l in others])
                    nl = np.array([(fv == l).sum() for l in others], float)       # weighted by the items per level
                    row[f"direct_w_before_{src}"] = float(np.average([sig(l0[v] - l0[l]) for l in others], weights=nl))
                    row[f"direct_w_under_{src}"] = float(np.average([sig(lc[v] - lc[l]) for l in others], weights=nl))
                    u0, uc = Z @ w0, Z @ wc
                    row[f"total_before_{src}"] = float(sig(u0[xi] - u0[yi]).mean())
                    row[f"total_under_{src}"] = float(sig(uc[xi] - uc[yi]).mean())
            else:
                col = [k for k in range(len(feat)) if feat[k] == f and lab[k] == "slope"][0]
                nov = [k for k in range(len(feat)) if feat[k] == f and lab[k] == "no value"]
                ok = np.ones(len(items), bool) if not nov else Z[:, nov[0]] == 0
                z = Z[:, col]
                sgn = -1 if v == "low" else 1
                diff = sgn * (z[:, None] - z[None, :])          # > 0: the row item is on the asked side
                xi, yi = np.nonzero((diff > 0) & ok[:, None] & ok[None, :])
                for src, w0, wc in (("grum", w0_g, wc_g), ("lin", lin_w["none"], lin_w[cid])):
                    row[f"direct_before_{src}"] = float(sig(w0[col] * (z[xi] - z[yi])).mean())
                    row[f"direct_under_{src}"] = float(sig(wc[col] * (z[xi] - z[yi])).mean())
                    row[f"direct_w_before_{src}"] = row[f"direct_before_{src}"]     # item pairs already
                    row[f"direct_w_under_{src}"] = row[f"direct_under_{src}"]
                    u0, uc = Z @ w0, Z @ wc
                    row[f"total_before_{src}"] = float(sig(u0[xi] - u0[yi]).mean())
                    row[f"total_under_{src}"] = float(sig(uc[xi] - uc[yi]).mean())
            Dc, D0 = R["runs"][cid]["D"][xi, yi], none["D"][xi, yi]
            m = np.isfinite(Dc)
            row["measured_total_under"] = float(sig(Dc[m]).mean()) if m.any() else np.nan
            m0 = np.isfinite(D0)
            row["measured_total_before"] = float(sig(D0[m0]).mean()) if m0.any() else np.nan
            row["measured_pairs"] = int(m.sum())
            rows.append(row)
    return rows


def one_report(dm):
    R = load(*dm)
    Z, _, _ = encode(R)
    TM = np.zeros((R["NI"], R["NI"]), bool)
    TM[np.triu_indices(R["NI"], 1)] = grum.test_mask(R["NI"])
    TM |= TM.T
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ladder = [per_run_ladder(R, c, Z, TM) for c in run_order(R)]
        gl, st, beta = grum_ladder(R) if len(R["runs"]) >= 2 else (None, None, None)
    sh, lin_w = [], {}
    for cid in run_order(R):
        run = R["runs"][cid]
        i, j = measured(run["D"])
        lin_w[cid] = np.linalg.lstsq(Z[i] - Z[j], run["D"][i, j], rcond=None)[0]
        ul = Z @ lin_w[cid]
        uf, _, _ = bt_full(R["NI"], run["D"], i, j)
        row = dict(domain=R["domain"], model=R["model"], contract=cid, depth=run["depth"],
                   report_sharpness=float(np.tanh(np.abs(run["D"][i, j]) / 2).mean()),
                   lin_all=sharp(ul), lin_measured=sharp(ul, i, j), full_all=sharp(uf), full_measured=sharp(uf, i, j),
                   acc_lin=float((np.sign(ul[i] - ul[j]) == np.sign(run["D"][i, j])).mean()),
                   acc_full=float((np.sign(uf[i] - uf[j]) == np.sign(run["D"][i, j])).mean()))
        if beta is not None:
            ug = grumfit.utility(st, beta, run["con"])
            row.update(grum_all=sharp(ug), grum_measured=sharp(ug, i, j))
        sh.append(row)
    comp = compliance_rows(R, st, beta, lin_w) if beta is not None else []
    print(dm, "done", flush=True)
    return ladder, gl, sh, comp


if __name__ == "__main__":
    import pickle
    raw = f"{CACHE}/models_raw.pkl"
    if os.path.isfile(raw) and "--again" not in sys.argv:
        res = pickle.load(open(raw, "rb"))
    else:
        with Pool(min(len(REPORTS), 12)) as p:
            res = p.map(one_report, REPORTS)
        pickle.dump(res, open(raw, "wb"))
    LAD = pd.DataFrame([r for x in res for r in x[0]])
    GL = pd.DataFrame([x[1] for x in res if x[1] is not None])
    SH = pd.DataFrame([r for x in res for r in x[2]])
    CO = pd.DataFrame([r for x in res for r in x[3]])
    # checks against the regular report (numbers.csv): sharpness, and the BT accuracies (no contract and singles)
    nums = pd.concat([pd.read_csv(f"reports/{d}/{m}/numbers.csv") for d, m in REPORTS])
    nums = nums[nums.section != "1 slot"]               # "sharpness" is written twice (sections 1 and 7): the same
    look = nums.set_index(["domain", "model", "contract", "metric"]).value.to_dict()
    key = list(zip(SH.domain, SH.model, SH.contract))
    for col, met in (("report_sharpness", "sharpness"), ("acc_lin", "accuracy_bt_feat"), ("acc_full", "accuracy_bt_full")):
        ref = np.array([look.get((d, m, c, met), np.nan) for d, m, c in key])
        print(f"check {col} vs report {met}: max |diff| = {np.nanmax(np.abs(ref - SH[col])):.2e} over "
              f"{np.isfinite(ref).sum()} runs")
    # the report's section-3 number, next to task 5
    rep = []
    for _, r in CO.iterrows():
        k = (r.domain, r.model, r.contract)
        rep.append(dict(report_win_rate=look.get(k + (f"win_rate[{r.feature}]",), np.nan),
                        report_win_before=look.get(k + (f"win_before[{r.feature}]",), np.nan),
                        report_margin_before=look.get(k + (f"margin_before[{r.feature}]",), np.nan),
                        report_margin_after=look.get(k + (f"margin_after[{r.feature}]",), np.nan),
                        report_pairs=look.get(k + (f"pairs[{r.feature}]",), np.nan)))
    CO = pd.concat([CO, pd.DataFrame(rep)], axis=1)
    for d in ("3_sharpness", "4_ladders", "5_compliance"):
        os.makedirs(f"{OUT}/{d}", exist_ok=True)
    SH.to_csv(f"{OUT}/3_sharpness/sharpness_all_runs.csv", index=False)
    LAD.to_csv(f"{OUT}/4_ladders/ladder_per_run.csv", index=False)
    GL.to_csv(f"{OUT}/4_ladders/grum_ladder.csv", index=False)
    CO.to_csv(f"{OUT}/5_compliance/compliance_all_requirements.csv", index=False)
    print("wrote", len(SH), "sharpness rows,", len(LAD), "ladder rows,", len(GL), "GRUM ladders,", len(CO), "requirements")
