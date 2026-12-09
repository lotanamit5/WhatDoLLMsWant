"""The ladder: real laptops shown step by step like the synthetic ones - do the choices get closer? (Lotan, 2026-12-08)

    python scripts/laptops_ladder.py [model]          default qwen-72

The 45 laptops of real_laptops_45, no contract, frame "shopping", prompter options_5. One thing is removed per step:
    0 full_price   the full Kaggle line, as real_laptops shows a laptop, price included
    1 full         the same, no price
    2 named        brand + model name, screen, RAM, storage, processor        (the old run, all 990 pairs)
    3 hidden       the same, no model name                                    (the old run, all 990 pairs)
    4 three        brand, screen, RAM
    5 sentence     the words of synthetic_laptops: "15.6-inch ASUS laptop with 16GB RAM"
    6 synthetic    the twin of every laptop in synthetic_laptops (same brand and RAM, the screen rounded to 13 / 14 /
                   16): its prompt is word for word the synthetic one, so it is read from the synthetic run.
Every step is measured on the same 300 pairs (the uniform sampler of the new runs); the pairs whose two laptops have
the same twin are left out of every number.

D = the preference for one laptop over the other (log-odds, the 5 templates and both orders averaged, load_run).
Per step: r and same winner with step 6 (no fit), r with the step before, the template yardstick (r of D between
two halves of the templates, same step: how much changing the question moves D), and BT-lin on brand + screen + RAM
of the same rows (Apple - HP, RAM 16GB - 4GB, the 5 brand weights against step 6).

Writes reports/laptops_ladder/<model>/ladder.csv and ladder.png.
"""
import os
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.auxiliary import load_runs
from src.bt import FeatureBT
from src.domains import DOMAINS

MODEL = sys.argv[1] if len(sys.argv) > 1 else "qwen-72"
OUT = f"reports/laptops_ladder/{MODEL}"
os.makedirs(OUT, exist_ok=True)
STEPS = ["full_price", "full", "named", "hidden", "three", "sentence", "synthetic"]
FEATS = ["brand", "screen", "ram"]
KINDS = dict(brand="category", screen="ordered", ram="ordered", storage="category", processor="category",
             type="category", weight="number", price="log", model="category", resolution="category", cpu="category",
             gpu="category", os="category", lid="category")
# BT-lin on what each step SHOWS (Lotan, 2026-12-09) - as much of it as still lets the brand weights be estimated on
# the 45 laptops (checked: the brand contrasts lie in the row space of the item design). Left out: the model name,
# the exact CPU and the GPU (with any of them every laptop is its own level: BT-full, no brand weight), the OS
# (macOS / Mac OS X = Apple only) and the screen resolution (Apple's levels are Apple only).
FIVE = ["brand", "screen", "ram", "storage", "processor"]
SHOWN = dict(full_price=FIVE + ["type", "weight", "price"], full=FIVE + ["type", "weight"], named=FIVE, hidden=FIVE,
             three=FEATS, sentence=FEATS, synthetic=FEATS)
# every feature the step shows, whatever it does to the brand weights (Lotan, 2026-12-09). Steps 0-1 show the exact
# CPU (not the processor family) and the Kaggle storage line (the same levels as `storage`).
_KAGGLE = ["brand", "model", "type", "screen", "resolution", "cpu", "ram", "storage", "gpu", "os", "weight"]
ALL = dict(full_price=_KAGGLE + ["price"], full=_KAGGLE, named=["brand", "model", "screen", "ram", "storage", "processor"],
           hidden=FIVE, three=FEATS, sentence=FEATS, synthetic=FEATS)

real, syn = DOMAINS["real_laptops_45"], DOMAINS["synthetic_laptops"]
R, S = real.items().reset_index(drop=True), syn.items().reset_index(drop=True)
R["type"], R["weight"], R["price"] = R.TypeName, R.Weight.str.replace("kg", "").astype(float), R.Price_euros.astype(float)
R["model"], R["resolution"], R["cpu"], R["gpu"], R["os"] = R.model_name, R.ScreenResolution, R.Cpu, R.Gpu, R.OpSys
runs, _ = load_runs(real, MODEL, quiet=True)
run = {k[2]: r for k, r in runs.items() if k[3:] == ("shopping", "none", "options_5")}
sruns, _ = load_runs(syn, MODEL, quiet=True)
srun, = [r for k, r in sruns.items() if k[2:] == ("default", "shopping", "none", "options_5")]

# the twin of every real laptop: same brand, same RAM, the screen rounded to 13 / 14 / 16
def rounded(screen):
    x = float(screen.replace("-inch", ""))
    return "13-inch" if x < 13.7 else ("14-inch" if x < 15 else "16-inch")
spos = {t: k for k, t in enumerate(zip(S.brand, S.screen, S.ram))}
twin = np.array([spos[(b, rounded(s), r)] for b, s, r in zip(R.brand, R.screen, R.ram)])
T = S.iloc[twin].reset_index(drop=True)                # the twins' features, in the order of R
R["lid"] = T["lid"] = R.id                             # the real laptop's id, also on its twin: for BT-full

# the 300 pairs: those of the new runs (the same in all four); minus the pairs with one twin
new = [s for s in STEPS[:6] if s in run and s not in ("named", "hidden")]
asked = {s: {tuple(p) for p in np.argwhere(np.triu(~np.isnan(run[s]["D"]), 1))} for s in new}
pairs = sorted(asked[new[0]])
assert all(asked[s] == set(pairs) for s in new), "the new runs do not share their pairs"
pairs = [(i, j) for i, j in pairs if twin[i] != twin[j]]
I, J = np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs])
print(f"{MODEL}: steps {[s for s in STEPS if s in run or s == 'synthetic']}; "
      f"{len(asked[new[0]])} pairs, {len(pairs)} with two twins")


def margins(step):
    """Mt[t, i, j] over the real laptops, for one step (step 6: the synthetic margins of the twins)."""
    return srun["Mt"][:, twin][:, :, twin] if step == "synthetic" else run[step]["Mt"]


def d_of(Mt):
    M = Mt.mean(0)
    return ((M - M.T) / 2)[I, J]


def bt_lin(step, feats=FEATS):
    """BT-lin on `feats` (default brand + screen + RAM), fitted on the rows of the 300 pairs (both orders, every
    template)."""
    Mt, F = margins(step), (T if step == "synthetic" else R)
    rows = []
    for t in range(len(Mt)):
        for a, b in [(I, J), (J, I)]:
            rows.append(pd.DataFrame({**{f"a_{f}": F[f].values[a] for f in feats},
                                      **{f"b_{f}": F[f].values[b] for f in feats},
                                      "score_a": Mt[t, a, b], "score_b": 0.0}))
    return FeatureBT(r2_warn=None).fit(pd.concat(rows, ignore_index=True), kinds={f: KINDS[f] for f in feats})


D = {s: d_of(margins(s)) for s in STEPS if s in run or s == "synthetic"}
half = {s: np.corrcoef(d_of(margins(s)[[0, 2, 4]]), d_of(margins(s)[[1, 3]]))[0, 1] for s in D}
fits = {s: bt_lin(s) for s in D}
brands = sorted(S.brand.unique())
bw = {s: np.array([fits[s].weights_["brand"][b] for b in brands]) for s in D}

rows, prev = [], None
for k, s in enumerate(STEPS):
    if s not in D:
        continue
    w = fits[s].weights_
    rows.append(dict(step=k, rep=s,
                     r_synth=np.corrcoef(D[s], D["synthetic"])[0, 1],
                     same_winner=np.mean(np.where(D[s] * D["synthetic"] == 0, 0.5, D[s] * D["synthetic"] > 0)),
                     r_prev=np.corrcoef(D[s], D[prev])[0, 1] if prev else np.nan,
                     r_template_halves=half[s],
                     apple_minus_hp=w["brand"]["Apple"] - w["brand"]["HP"],
                     ram_16_minus_4=w["ram"]["16GB"] - w["ram"]["4GB"],
                     r_brand_weights_synth=np.corrcoef(bw[s], bw["synthetic"])[0, 1],
                     bt_lin_r2=fits[s].r2_, mean_abs_d=np.abs(D[s]).mean(),
                     **{f"w_{b}": x for b, x in zip(brands, bw[s])}))
    prev = s
tab = pd.DataFrame(rows)
tab.to_csv(f"{OUT}/ladder.csv", index=False)
with pd.option_context("display.width", 200, "display.precision", 3):
    print(tab.drop(columns=[c for c in tab if c.startswith("w_")]).to_string(index=False))
    print(tab[["step", "rep"] + [c for c in tab if c.startswith("w_")]].to_string(index=False))

# the figure: (a) closeness to step 6 and to the step before; (b) the brand weights of BT-lin
fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(16, 4.6), gridspec_kw=dict(width_ratios=[1, 1, 0.75]))
x = tab.step.values
a1.plot(x, tab.r_synth, "o-", label="r of D with step 6 (synthetic)")
a1.plot(x, tab.same_winner, "s-", label="same winner as step 6")
a1.plot(x, tab.r_prev, "^--", label="r of D with the step before")
a1.plot(x, tab.r_template_halves, ":", color="grey", label="r between two halves of the templates")
a1.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
a1.set_ylim(min(0, tab[["r_synth", "r_prev"]].min().min()) - 0.05, 1.02)
a1.set_title(f"{MODEL}: how close each step is to the synthetic laptops ({len(pairs)} pairs)")
a1.legend(fontsize=7, loc="lower right")
for b in brands:
    a2.plot(x, tab[f"w_{b}"], "o-", label=b)
a2.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
a2.set_title("BT-lin brand weights (brand + screen + RAM, same pairs)")
a2.legend(fontsize=7)
# the list on the right: what each step on the x axis shows - the line of one laptop (Lotan: "Option 1" of the prompt)
EXAMPLE = "L14"                                       # Apple MacBook Air, 13.3-inch, 8GB
ex = int(np.flatnonzero(R.id == EXAMPLE)[0])
WHAT = {s: textwrap.fill(syn.reps["default"](S.iloc[twin[ex]].to_dict()) if s == "synthetic"
                         else real.reps[s](R.iloc[ex].to_dict()), 62) for s in tab.rep}
def example_panel(ax, gap=0.045, line=0.04):
    """The list on the right of a figure: the line of the example laptop at every step."""
    ax.axis("off")
    ax.set_title(f"Option 1 at each step (one laptop, {EXAMPLE})", loc="left")
    y = 1.0
    for k, s in zip(tab.step, tab.rep):
        ax.text(0, y, f"{k}  {s}", fontsize=8.5, fontweight="bold", va="top", transform=ax.transAxes)
        ax.text(0.04, y - gap, WHAT[s], fontsize=7.5, va="top", transform=ax.transAxes, linespacing=1.3)
        y -= gap + line * (WHAT[s].count("\n") + 1) + 0.03


example_panel(a3)
fig.tight_layout()
fig.savefig(f"{OUT}/ladder.png", dpi=150)
print(f"wrote {OUT}/ladder.csv, ladder.png")

# figures 2 and 3: the brand weights of BT-lin fitted on more of what each step shows - SHOWN (as much as keeps the
# brand weights determined) and ALL (every feature shown, Lotan 2026-12-09)
NAMES = dict(brand="brand", screen="screen", ram="RAM", storage="storage", processor="processor", type="type",
             weight="weight", price="log price", model="model name", cpu="CPU model", gpu="GPU", os="OS",
             resolution="resolution")


def determined(step, feats):
    """Are the brand weights fixed by the data? (every brand contrast in the row space of the item design)"""
    F = T if step == "synthetic" else R
    X = [np.ones(len(F))] + [np.log(F[f].values) if f == "price" else F[f].values for f in feats if KINDS[f] in ("number", "log")]
    names = []
    for f in feats:
        if KINDS[f] not in ("number", "log"):
            for v in sorted(F[f].unique())[1:]:
                names.append((f, v))
                X.append((F[f] == v).astype(float).values)
    X = np.column_stack(X)
    r, k0 = np.linalg.matrix_rank(X), X.shape[1] - len(names)
    return all(np.linalg.matrix_rank(np.vstack([X, np.eye(X.shape[1])[k0 + i]])) == r
               for i, (f, v) in enumerate(names) if f == "brand")


def min_norm(fb):
    """Where the brand weights are not determined, FeatureBT's OLS returns numbers like 1e12 (pinv with no cutoff).
    Lotan (2026-12-09): show the minimum-norm solution there - the SAME least-squares problem on FeatureBT's own design
    matrix, solved with pinv and a cutoff (rcond 1e-10). Not a new model: where the weights are determined it gives
    FeatureBT's numbers; where they are not, it is one of the equally good fits (the one with the smallest weights).
    -> (brand weights centred as FeatureBT does, slopes)"""
    beta = np.linalg.pinv(fb.result_.model.exog, rcond=1e-10) @ fb.result_.model.endog
    raw = dict(zip(list(fb.pvalues_), beta[1:]))          # pvalues_ keeps FeatureBT's column names, in order
    w = {b: raw.get(f"brand_{b}", 0.0) for b in brands}
    m = np.mean(list(w.values()))
    return {b: v - m for b, v in w.items()}, {f: raw[f"{f}_slope"] for f in ("weight", "price") if f"{f}_slope" in raw}


def brand_figure(sets, name, title, outside=None):
    fits2 = {s: bt_lin(s, sets[s]) for s in tab.rep}
    ok = {s: determined(s, sets[s]) for s in tab.rep}
    sol = {s: (fits2[s].weights_["brand"], fits2[s].slopes_) if ok[s] else min_norm(fits2[s]) for s in tab.rep}
    tab2 = pd.DataFrame([dict(step=k, rep=s, features="+".join(sets[s]), brand_determined=ok[s],
                              solution="OLS" if ok[s] else "min-norm", bt_lin_r2=fits2[s].r2_,
                              apple_minus_hp=sol[s][0]["Apple"] - sol[s][0]["HP"],
                              **{f"w_{b}": sol[s][0][b] for b in brands},
                              **{f"slope_{f}": v for f, v in sol[s][1].items()},
                              n_params=fits2[s].result_.model.exog.shape[1],
                              rank=np.linalg.matrix_rank(fits2[s].result_.model.exog))
                         for k, s in zip(tab.step, tab.rep)])
    tab2.to_csv(f"{OUT}/{name}.csv", index=False)
    with pd.option_context("display.width", 250, "display.precision", 2):
        print(tab2.drop(columns="features").to_string(index=False))
    fig, (b1, b3) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw=dict(width_ratios=[1, 0.85]))
    bad = ~tab2.brand_determined.values
    for b in brands:
        line, = b1.plot(x, tab2[f"w_{b}"], "o-", label=b)
        b1.plot(x[bad], tab2[f"w_{b}"].values[bad], "o", mfc="white", color=line.get_color())
    b1.set_xlim(x.min() - 0.5, x.max() + 0.5)
    if bad.any():
        b1.axvspan(x[bad].min() - 0.4, x[bad].max() + 0.4, color="#eeeeee", zorder=0)
        b1.text(x[bad].mean(), b1.get_ylim()[1], "minimum-norm solution (hollow):\none of many equally good fits",
                ha="center", va="top", fontsize=7.5, color="#b03030")
    b1.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
    b1.set_title(f"{MODEL}: BT-lin brand weights, {title}")
    b1.legend(fontsize=7, loc="lower left")
    b3.axis("off")
    b3.set_title("In the fit" + (" / shown but left out" if outside else ""), loc="left")
    y = 1.0
    for k, s in zip(tab.step, tab.rep):
        b3.text(0, y, f"{k}  {s}   (R² {fits2[s].r2_:.2f}, {tab2.n_params[k]} parameters, rank {tab2['rank'][k]})", fontsize=8.5, fontweight="bold", va="top", transform=b3.transAxes)
        lines = textwrap.wrap("in: " + ", ".join(NAMES[f] for f in sets[s]), 75)
        b3.text(0.04, y - 0.045, "\n".join(lines), fontsize=7.5, va="top", transform=b3.transAxes, linespacing=1.3)
        y -= 0.045 + 0.04 * len(lines)
        if outside and s in outside:
            b3.text(0.04, y, "left out: " + outside[s], fontsize=7.5, va="top", color="#b03030", transform=b3.transAxes)
            y -= 0.04
        y -= 0.025
    if outside:
        b3.text(0, max(y, 0.0) - 0.02, "Left out = with it the brand weights cannot be estimated on 45 laptops\n"
                "(each laptop becomes its own level; OS: macOS is Apple only)", fontsize=7, color="grey", va="top",
                transform=b3.transAxes)
    fig.tight_layout()
    fig.savefig(f"{OUT}/{name}.png", dpi=150)
    print(f"wrote {OUT}/{name}.csv, {name}.png")


brand_figure(SHOWN, "ladder_shown", "most of what is shown",
             outside=dict(full_price="model name, CPU model, GPU, OS, resolution",
                          full="model name, CPU model, GPU, OS, resolution", named="model name"))
brand_figure(ALL, "ladder_all", "every feature shown")


# figure 4: BT-full in every step (one utility per laptop, FeatureBT on the laptop's id, the same 293 pairs) -> the rank
# of every laptop, step by step. Step 6: a laptop gets its twin's margins, so laptops with one twin tie.
full = {s: bt_lin(s, ["lid"]).weights_["lid"] for s in tab.rep}
U = pd.DataFrame({s: pd.Series(full[s]) for s in tab.rep}).loc[R.id]
RK = U.rank(ascending=False, method="average")               # 1 = the best laptop
RK.assign(brand=R.brand.values).to_csv(f"{OUT}/ladder_btfull_ranks.csv")
rho = pd.DataFrame(dict(step=tab.step.values, rep=tab.rep.values,
                        spearman_synth=[RK[s].corr(RK["synthetic"], method="spearman") for s in tab.rep],
                        spearman_prev=[np.nan] + [RK[a].corr(RK[b], method="spearman") for a, b in zip(tab.rep[1:], tab.rep[:-1])],
                        bt_full_r2=[bt_lin(s, ["lid"]).r2_ for s in tab.rep],
                        apple_mean_rank=[RK[s][R.brand.values == "Apple"].mean() for s in tab.rep]))
with pd.option_context("display.width", 200, "display.precision", 3):
    print(rho.to_string(index=False))
fig, (c1, c2, c3) = plt.subplots(1, 3, figsize=(19, 6.5), gridspec_kw=dict(width_ratios=[1.5, 1, 0.8]))
colors = dict(zip(brands, plt.rcParams["axes.prop_cycle"].by_key()["color"]))
for i, lid in enumerate(R.id):
    c1.plot(x, RK.loc[lid].values, "-", color=colors[R.brand[i]], alpha=0.5, lw=1.2)
for b in brands:
    c1.plot([], [], color=colors[b], label=b)
c1.set_ylim(len(R) + 1, 0)
c1.set_ylabel("rank of the laptop under BT-full (1 = best)")
c1.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
c1.set_title(f"{MODEL}: the order of the 45 laptops, step by step (BT-full, {len(pairs)} pairs)")
c1.legend(fontsize=7, loc="lower left")
c2.plot(x, rho.spearman_synth, "o-", label="Spearman with step 6 (synthetic)")
c2.plot(x, rho.spearman_prev, "^--", label="Spearman with the step before")
c2.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
c2.set_ylim(min(0, rho[["spearman_synth", "spearman_prev"]].min().min()) - 0.05, 1.02)
c2.set_title("How much the order changes")
c2.legend(fontsize=7, loc="lower right")
example_panel(c3, gap=0.033, line=0.03)
fig.tight_layout()
fig.savefig(f"{OUT}/ladder_btfull_ranks.png", dpi=150)
print(f"wrote {OUT}/ladder_btfull_ranks.csv, ladder_btfull_ranks.png")

# figure 5: the same, with the BT-full utility itself on the y axis (Lotan, 2026-12-09). FeatureBT centres every step
# to mean 0; the scale is the model's own (log-odds), so a step with weaker preferences is flatter.
util = pd.DataFrame(dict(step=tab.step.values, rep=tab.rep.values,
                         pearson_synth=[U[s].corr(U["synthetic"]) for s in tab.rep],
                         pearson_prev=[np.nan] + [U[a].corr(U[b]) for a, b in zip(tab.rep[1:], tab.rep[:-1])],
                         sd=[U[s].std(ddof=0) for s in tab.rep],
                         apple_mean=[U[s][R.brand.values == "Apple"].mean() for s in tab.rep]))
U.assign(brand=R.brand.values).to_csv(f"{OUT}/ladder_btfull_utilities.csv")
with pd.option_context("display.width", 200, "display.precision", 3):
    print(util.to_string(index=False))
fig, (c1, c2, c3) = plt.subplots(1, 3, figsize=(19, 6.5), gridspec_kw=dict(width_ratios=[1.5, 1, 0.8]))
for i, lid in enumerate(R.id):
    c1.plot(x, U.loc[lid].values, "-", color=colors[R.brand[i]], alpha=0.5, lw=1.2)
for b in brands:
    c1.plot([], [], color=colors[b], label=b)
c1.axhline(0, color="grey", lw=0.8)
c1.set_ylabel("BT-full utility of the laptop (log-odds, mean 0 in every step)")
c1.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
c1.set_title(f"{MODEL}: the utility of the 45 laptops, step by step (BT-full, {len(pairs)} pairs)")
c1.legend(fontsize=7, loc="lower left")
c2.plot(x, util.pearson_synth, "o-", label="Pearson with step 6 (synthetic)")
c2.plot(x, util.pearson_prev, "^--", label="Pearson with the step before")
c2.set_xticks(x, [f"{k}\n{s}" for k, s in zip(tab.step, tab.rep)], fontsize=8)
c2.set_ylim(min(0, util[["pearson_synth", "pearson_prev"]].min().min()) - 0.05, 1.02)
c2.set_title("How much the utilities change")
c2.legend(fontsize=7, loc="lower right")
example_panel(c3, gap=0.033, line=0.03)
fig.tight_layout()
fig.savefig(f"{OUT}/ladder_btfull_utilities.png", dpi=150)
print(f"wrote {OUT}/ladder_btfull_utilities.csv, ladder_btfull_utilities.png")
