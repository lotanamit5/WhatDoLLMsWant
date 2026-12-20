"""Three more numbers for the README, from the same pilot runs (writes reports/template_pilot/extra.csv):
- sigma without templates 5 and 23 (the two that ask "option 1 or option 2"), and the T it needs;
- how much of sigma^2 is one factor per template (D_t = a_t * mean D: the wording makes all preferences sharper or flatter);
- the regular one-template run (options_1) on the same pairs, against the mean of the 25 wordings."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import analysis as A  # noqa: E402
from src.parts import PROMPTERS  # noqa: E402

NAMES = [5, 23]
rows = []
for (dom, model), run in sorted(A.pilot_runs().items()):
    i, j, Dt, St = A.halves(run["Mt"].astype(np.float64))
    D, s = Dt.mean(0), A.sigma_of(Dt)
    keep = np.delete(np.arange(A.NT), NAMES)
    s23 = A.sigma_of(Dt[keep])
    core = np.array([t for t in A.PREF if t not in NAMES])          # the 20 preference-framed wordings left
    s20 = A.sigma_of(Dt[core])
    a = Dt @ D / (D @ D)                                  # the factor of each template
    left = Dt - np.outer(a, D)
    r = dict(domain=dom, model=model, sigma=s, sigma_no_5_23=s23, T_05_no_5_23=A.t_needed(s23, 0.5),
             T_025_no_5_23=A.t_needed(s23, 0.25),
             sigma_20=s20, T_05_20=A.t_needed(s20, 0.5), T_025_20=A.t_needed(s20, 0.25), noise_T5_20=s20 / 5 ** 0.5,
             noise_T10_20=s20 / 10 ** 0.5, rel_T10_20=s20 / 10 ** 0.5 / np.median(np.abs(D)),
             scale_sd=a.std(ddof=1), scale_min=a.min(), scale_max=a.max(),
             sigma_after_scale=np.sqrt((left ** 2).sum(0).mean() / (A.NT - 1)))
    r["scale_share"] = 1 - (r["sigma_after_scale"] / s) ** 2
    reg = None                                            # the regular run: the same key, only the prompter differs
    runs, _ = A.load_runs(A.DOMAINS[dom], model=model, quiet=True)
    key = next(k for k, q in runs.items() if k[4] == "none" and k[5] == "paraphrase_25")
    reg = runs.get(key[:5] + ("options_1",))
    if reg is not None:
        R = reg["Mt"].mean(0)
        Dr = (R[i, j] - R[j, i]) / 2
        ok = np.isfinite(Dr)
        e = Dr[ok] - D[ok]
        r.update(reg_pairs=int(ok.sum()), reg_rms=np.sqrt((e ** 2).mean()), reg_mean_abs=np.abs(e).mean(),
                 reg_r=np.corrcoef(Dr[ok], D[ok])[0, 1], reg_same_winner=(np.sign(Dr[ok]) == np.sign(D[ok])).mean(),
                 reg_scale=Dr[ok] @ D[ok] / (D[ok] @ D[ok]))
    e0 = Dt[0] - D
    r.update(t0_rms=np.sqrt((e0 ** 2).mean()))
    rows.append(r)
E = pd.DataFrame(rows)
E.to_csv(os.path.join(A.OUT, "extra.csv"), index=False)
if __name__ == "__main__":
    print(repr(PROMPTERS["options_1"].templates[0]))
    print([repr(t.split("\n")[0] + " | " + t.split("\n")[-2]) for t in PROMPTERS["options_5"].templates])
    print(E.T.to_string())
