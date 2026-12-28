"""The start of a report: the domain, the runs of the model through the gate, the setting, the contracts, the plan."""
import os
from types import SimpleNamespace

import numpy as np
import pandas as pd

from src.auxiliary import load_runs, run_status
from src.domains import DOMAINS
from src.parts import contract_id


def load_report(domain, model, rep="", frame="", prompter=""):
    """rpt, the namespace that all the other steps read and fill. rep / frame / prompter: "" = the setting with the most runs."""
    rpt = SimpleNamespace(DOMAIN=domain, MODEL=model, data=DOMAINS[domain])
    # ------------------------------------------------------------------ the domain
    rpt.ITEMS = rpt.data.items().reset_index(drop=True)
    rpt.NI = len(rpt.ITEMS)
    rpt.FEATS = list(rpt.data.features)
    rpt.NUMS = [f for f in rpt.FEATS if rpt.data.features[f] in ("number", "log")]      # one slope each
    rpt.LEVELS = [f for f in rpt.FEATS if f not in rpt.NUMS]                            # one weight per level
    rpt.IU, rpt.JU = np.triu_indices(rpt.NI, 1)

    # ------------------------------------------------------------------ the runs of the model, through the gate
    RUNS, found = load_runs(rpt.data, rpt.MODEL, quiet=True)
    assert RUNS, f"no run of {rpt.MODEL} on {rpt.DOMAIN} passes the gate"
    _n = pd.Series([(k[2], k[3], k[5]) for k in RUNS]).value_counts()
    rpt.SETTINGS = sorted(_n.index, key=lambda st: (-_n[st], st[1] != rpt.data.frame, st))        # most runs first
    SETTING = next(st for st in rpt.SETTINGS if all(a in ("", b) for a, b in zip((rep, frame, prompter), st)))
    rpt.REP, rpt.FRAME, rpt.PROMPTER = SETTING
    rpt.OUT = f"reports/{rpt.DOMAIN}/{rpt.MODEL}" + ("" if SETTING == rpt.SETTINGS[0] else "__" + "__".join(SETTING))
    os.makedirs(f"{rpt.OUT}/figs", exist_ok=True)

    rpt.R = {}                                       # constraints_id -> the run of this setting
    for key, run in RUNS.items():
        if (key[2], key[3], key[5]) == SETTING:
            for f in rpt.FEATS:                      # a feature added to the domain after the run (real_laptops: price)
                if f"a_{f}" not in run["d"]:
                    run["d"][f"a_{f}"] = rpt.ITEMS[f].values[run["d"].ia.astype(int)]
                    run["d"][f"b_{f}"] = rpt.ITEMS[f].values[run["d"].ib.astype(int)]
            assert run["cfg"].get("answers", {}).get("temperature", 1) == 1, "the classic fit is for answers at temperature 1"
            rpt.R[key[4]] = dict(d=run["d"], Mt=run["Mt"], D=run["D"], W=run["W"], con={f: str(v) for f, v in run["cfg"]["constraints"].items()},
                                 prompt=run["cfg"]["prompt_prefix"], folder=run["folder"])
    assert "none" in rpt.R, "the no-contract run is missing - nothing to compare against"
    # the identical pairs that a random design missed, measured on their own (scripts/missing_identical_pairs.py; {} for a domain with none).
    # They enter the measured rivals of the compliance only; every fit and every other number stays on the pairs of R (Lotan, 12-24)
    rpt.IDENTICAL = {key[4]: run["D"] for key, run in load_runs(rpt.data, rpt.MODEL, folder=f"data/{rpt.DOMAIN}_identical", quiet=True)[0].items()
                     if (key[2], key[3], key[5]) == SETTING}
    rpt.none = rpt.R["none"]
    rpt.TEXT = rpt.none["W"] is not None             # a closed model: the runs are text answers, every fit is the classic one (src/bt.py)
    assert all((c["W"] is not None) == rpt.TEXT for c in rpt.R.values()), "text answers and exact logits in one report"
    _m = np.isfinite(rpt.none["D"][rpt.IU, rpt.JU])          # a sampled design (`uniform`): only the pairs that were measured
    rpt.IU, rpt.JU = rpt.IU[_m], rpt.JU[_m]
    rpt.NT = {len(c["Mt"]) for c in rpt.R.values()}
    assert len(rpt.NT) == 1, "runs with a different number of templates"
    rpt.NT, = rpt.NT

    # the contracts: the domain's list, and after it whatever was run and is not in the list
    _cons = {contract_id(c): c for c in rpt.data.contracts()}
    _cons.update({cid: c["con"] for cid, c in rpt.R.items() if cid not in _cons})
    rpt.CON = pd.DataFrame([dict(constraints_id=k, con=c, depth=len(c), label=" + ".join(c.values()) or "no contract")
                            for k, c in _cons.items()]).set_index("constraints_id")
    _sh = rpt.data.design("compound_pairs.csv")      # the pairs every request with 2+ requirements was scored on
    if os.path.isfile(_sh):
        _sh = pd.read_csv(_sh)
        if "id_x" in _sh:                        # real laptops: the items by their catalog id, not by their row
            _row = pd.Series(rpt.ITEMS.index, index=rpt.ITEMS["id"])
            _sh = np.c_[_row[_sh.id_x].values, _row[_sh.id_y].values]
        else:
            _sh = _sh.values - 1
        SH_I, SH_J = _sh.min(1), _sh.max(1)
    else:
        SH_I, SH_J = rpt.IU, rpt.JU                      # every run has every pair

    # the plan against data/, for this model and this setting
    rpt.wanted, _ = run_status(rpt.data, None, found)
    rpt.wanted = rpt.wanted[[k[0] == rpt.MODEL and (k[2], k[3], k[5]) == SETTING for k in rpt.wanted.key]]
    rpt.n_state = rpt.wanted.state.value_counts()
    rpt.not_done = {k[4]: st for k, st in zip(rpt.wanted.key, rpt.wanted.state) if st != "done"}
    rpt.SINGLES = [c for c in rpt.CON.index if rpt.CON.depth[c] == 1 and c in rpt.R]
    rpt.COMPOUNDS = [c for c in rpt.CON.index if rpt.CON.depth[c] >= 2 and c in rpt.R]
    # a contract that names a direction on a number ("pe=low"): its runs are fitted like the others, but sections 6 to 8
    # wait - what following a direction means is not defined yet (docs/pipeline_part2_reports.md, section 6)
    rpt.DIRECTIONS = [c for c in rpt.SINGLES + rpt.COMPOUNDS if any(rpt.data.features.get(f) in ("number", "log") for f in rpt.CON.con[c])]
    rpt.HAS_CON = bool(rpt.SINGLES) and not rpt.DIRECTIONS   # sections 6 to 8 are made only when there are contract runs
    rpt.HAS_DIR = bool(rpt.DIRECTIONS)                   # their own sections 6 to 8, with the working readings (2026-12-03)
    rpt.NUM = []                                     # numbers.csv: one row per number
    rpt.FIGS = []                                # the figures of this run, in order: what report.md shows
    return rpt
