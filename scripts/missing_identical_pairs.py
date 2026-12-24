"""The identical pairs that were not measured: two items that differ in one feature only, a feature the contract asks
for, one meets the contract and the other does not (Lotan, 2026-12-24: the pairs of the direct compliance).

    python scripts/missing_identical_pairs.py office_chairs area_rugs

Writes data/<domain>_identical/pairs/<contract id>.csv (two columns of item ids). To measure them:
    python scripts/launch.py <domain> dry --out <domain>_identical --pairs data/<domain>_identical/pairs --models ...
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from compliance_full_vs_direct_look import identical_pairs, pick
from src.auxiliary import load_runs
from src.domains import DOMAINS

MODELS = ["gemma-27", "olmo-32", "qwen-32", "qwen-72"]

for dom in sys.argv[1:]:
    data = DOMAINS[dom]; ids = data.items().id.values; out = f"data/{dom}_identical/pairs"
    missing = {}
    for m in MODELS:
        R, _ = load_runs(data, m, quiet=True); wording, keys = pick(R); twins = identical_pairs(data, wording[0])
        for k in keys:
            con = R[k]["cfg"]["constraints"]; ok = np.asarray(data.meets(con), bool)
            T = ok[:, None] & ~ok[None, :] & np.logical_or.reduce([twins[f] for f in con])
            new = list(zip(*np.where(T & ~np.isfinite(np.array(R[k]["D"], float)))))
            assert missing.setdefault(k[4], new) == new, f"{k[4]}: {m} measured other pairs than {MODELS[0]}"
            if m == MODELS[0]: print(f"{dom:14} {k[4]:75} exist {T.sum():4} missing {len(new):4}")
    os.makedirs(out, exist_ok=True)
    assert not os.listdir(out), f"{out} is not empty: the pairs were already written, and runs may point at them"
    for c, new in missing.items():
        if new: pd.DataFrame([(ids[i], ids[j]) for i, j in new], columns=["a", "b"]).to_csv(f"{out}/{c}.csv", index=False)
    print(f"{dom}: {sum(map(len, missing.values()))} pairs in {len(os.listdir(out))} contracts -> {out}\n")
