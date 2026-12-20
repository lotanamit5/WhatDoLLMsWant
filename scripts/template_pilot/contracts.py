"""The contract runs of the pilot (25 wordings x 3 contracts, real laptops): how much a request moves the weights of BT-lin,
against how much the wording moves that change. One BT-lin per wording, on the same 200 pairs, with and without the request.
-> reports/template_pilot/contract_wordings.csv"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import weights as W  # noqa: E402
from paper_contracts import CONTRACTS, DOM, MODELS, half  # noqa: E402

A = W.A


def regular_weights(data, run, pairs, cols):
    d = W.with_features(data, run["d"])
    return W.coefs(data, d[[p in pairs for p in zip(d.ia.astype(int), d.ib.astype(int))]])[cols]


if __name__ == "__main__":
    data, rows = A.DOMAINS[DOM], []
    for m in MODELS:
        runs, _ = A.load_runs(data, model=m, quiet=True)
        get = lambda c, p: runs[next(k for k in runs if k[2:] == ("default", "shopping", c, p))]
        base = get("none", "paraphrase_25")
        W0 = W.per_wording(data, base)
        i, j, D0, _ = A.halves(base["Mt"].astype(np.float64))
        pairs = set(zip(i, j)) | set(zip(j, i))
        r0 = regular_weights(data, get("none", "options_1"), pairs, W0.columns)
        for c in CONTRACTS:
            run, q = get(c, "paraphrase_25"), tuple(c.split("="))
            D = half(run["Mt"].astype(np.float64), i, j)
            X = W.per_wording(data, run)[W0.columns] - W0                  # the change of every weight, once per wording
            change, move = X.mean(), X.std(ddof=1)
            reg = regular_weights(data, get(c, "options_1"), pairs, W0.columns) - r0
            rows.append(dict(model=m, contract=c, sigma_without=A.sigma_of(D0), sigma_with=A.sigma_of(D), median_absD=np.median(abs(D.mean(0))),
                             asked_change=change[q], asked_min=X[q].min(), asked_max=X[q].max(), asked_regular=reg[q],
                             change_median=change.abs().median(), move_median=move.median(), weights=len(change),
                             unsure_T1=int((change.abs() < 2 * move).sum()), unsure_T10=int((change.abs() < 2 * move / 10 ** .5).sum()),
                             r_regular=np.corrcoef(reg, change)[0, 1]))
    R = pd.DataFrame(rows)
    R.to_csv(f"{A.OUT}/contract_wordings.csv", index=False)
    print(R.round(2).T.to_string())
