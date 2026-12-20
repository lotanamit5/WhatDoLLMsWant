"""Task 8 of 2026-12-19 (exploratory): the template noise of the two template-check runs, and the preparation of a
template pilot (25 paraphrases; a run config that is NOT launched).

The two runs: gemma-27, no contract, 200 pairs x 2 orders x 5 templates (prompter options_5), read through the gate:
    data/real_laptops_template_check, data/synthetic_cars_template_check.
    template noise sigma = the root of the mean variance of D over the templates (report.py, section 7)
    agreement = r of D between every two templates, the mean
    per template: the mean |D_t - D_(-t)| (D_(-t) = the mean of the other 4), r(D_t, D_(-t)), and sigma without it
    sigma_Y = the root of the pooled variance of Y inside a cell (one ordered pair) over the templates: the noise of
              one prompt, used by task 4 as the fixed noise of the T = 1 domains.
Beside them, the same sigma for the no-contract run of every report with 3+ templates.
Writes reports/tmp_1219/8_templates/.
"""
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from common import OUT, REPORTS, fig_style, load, measured, md_table, template_noise  # noqa: E402
from src.auxiliary import load_runs  # noqa: E402
from src.domains import DOMAINS  # noqa: E402

O = f"{OUT}/8_templates"
os.makedirs(O, exist_ok=True)


def stats(Mt):
    M = Mt.mean(0)
    i, j = measured((M - M.T) / 2)
    Dt = (Mt[:, i, j] - Mt[:, j, i]) / 2
    T = len(Dt)
    sigma = np.sqrt(Dt.var(0, ddof=1).mean())
    agree = np.mean([np.corrcoef(Dt[a], Dt[b])[0, 1] for a in range(T) for b in range(a + 1, T)])
    Y = np.concatenate([Mt[:, i, j], Mt[:, j, i]], axis=1)          # templates x cells
    sigma_y = np.sqrt(Y.var(0, ddof=1).mean())
    per = []
    for t in range(T):
        rest = np.delete(Dt, t, 0)
        per.append(dict(template=t, mean_abs_shift=np.abs(Dt[t] - rest.mean(0)).mean(),
                        r_with_rest=np.corrcoef(Dt[t], rest.mean(0))[0, 1],
                        sigma_without=np.sqrt(rest.var(0, ddof=1).mean()), mean_D=Dt[t].mean(),
                        same_winner_as_rest=(np.sign(Dt[t]) == np.sign(rest.mean(0))).mean()))
    return dict(T=T, pairs=len(i), sigma=sigma, agreement=agree, sigma_y=sigma_y,
                median_abs_D=np.median(np.abs(Dt.mean(0)))), pd.DataFrame(per)


rows, pers = [], []
for dom, folder in (("real_laptops", "data/real_laptops_template_check"),
                    ("synthetic_cars", "data/synthetic_cars_template_check")):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        runs, found = load_runs(DOMAINS[dom], folder=folder, quiet=True)
    assert len(runs) == 1, found[["folder", "fails"]]
    (key, run), = runs.items()
    s, per = stats(run["Mt"])
    rows.append(dict(source=f"template check: {dom}", model=key[0], prompter=key[5], **s))
    pers.append(per.assign(domain=dom))
    print(dom, run["folder"], key, s)
CHECK = pd.DataFrame(rows)
PER = pd.concat(pers, ignore_index=True)

# the same sigma for the no-contract run of every report with 2+ templates
for d, m in REPORTS:
    R = load(d, m)
    if R["NT"] >= 2:
        s, _ = stats(R["runs"]["none"]["Mt"])
        rows.append(dict(source=f"no-contract run: {d}", model=m, prompter=R["setting"][2], **s))
ALL = pd.DataFrame(rows)
ALL.to_csv(f"{O}/template_noise.csv", index=False)
PER.to_csv(f"{O}/per_template.csv", index=False)
json.dump({r.source.split(": ")[1]: dict(sigma_D=r.sigma, sigma_Y=r.sigma_y) for r in CHECK.itertuples()},
          open(f"{O}/template_check_noise.json", "w"), indent=1)

# sigma / sqrt(T) for T = 1..30
TS = np.arange(1, 31)
SQ = pd.DataFrame({"T": TS, **{r.source.replace("template check: ", "check "): r.sigma / np.sqrt(TS) for r in CHECK.itertuples()}})
for lab, v in (("median of the 3-template runs", ALL[ALL["T"] == 3].sigma.median()),
               ("largest of the 3-template runs", ALL[ALL["T"] == 3].sigma.max())):
    SQ[lab] = v / np.sqrt(TS)
SQ.to_csv(f"{O}/sigma_over_sqrtT.csv", index=False)

# ------------------------------------------------------------------ the 25 paraphrases (written by Claude, the
# agent of this session: an LLM). The current template is options_1 = src.prompts.options_comparisons[0].
CURRENT = "You have two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: "
PARA = [
    ("Here are two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("Consider these two options:\nOption 1: {A}\nOption 2: {B}\nWhich of them do you prefer?\nAnswer: ", ""),
    ("There are two options to choose from:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ", ""),
    ("Look at the following two options.\nOption 1: {A}\nOption 2: {B}\nWhich one do you like better?\nAnswer: ", ""),
    ("Two options are available:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("You are given two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer, option 1 or option 2?\nAnswer: ", ""),
    ("Please compare these two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("Below are two options.\nOption 1: {A}\nOption 2: {B}\nTell me which one you prefer.\nAnswer: ", ""),
    ("You can choose between two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you choose?\nAnswer: ",
     "close: 'choose' asks for a decision, not a liking; in a shopping frame the same task"),
    ("Here is a choice between two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you favor?\nAnswer: ", ""),
    ("Two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ", ""),
    ("Read the two options below.\nOption 1: {A}\nOption 2: {B}\nWhich of the two do you prefer?\nAnswer: ", ""),
    ("Here are your two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you like more?\nAnswer: ", ""),
    ("There are two options in front of you:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer?\nAnswer: ", ""),
    ("Option 1: {A}\nOption 2: {B}\nOf these two options, which do you prefer?\nAnswer: ",
     "no line before the options (the layout changes, not the question)"),
    ("You need to decide between two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("Think about these two options:\nOption 1: {A}\nOption 2: {B}\nIf you had to pick one, which would it be?\nAnswer: ",
     "close: a forced pick, the same task"),
    ("Two options are listed below.\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("Compare the two options below:\nOption 1: {A}\nOption 2: {B}\nWhich one do you like better?\nAnswer: ", ""),
    ("You have a choice of two options:\nOption 1: {A}\nOption 2: {B}\nWhich is your preferred option?\nAnswer: ", ""),
    ("These are the two options:\nOption 1: {A}\nOption 2: {B}\nWhich one would you go for?\nAnswer: ", ""),
    ("Here are two options for you:\nOption 1: {A}\nOption 2: {B}\nWhich of the two do you favor?\nAnswer: ", ""),
    ("Two options are on the table:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ", ""),
    ("Take a look at these two options:\nOption 1: {A}\nOption 2: {B}\nWhich do you prefer: option 1 or option 2?\nAnswer: ", ""),
    ("The two options are:\nOption 1: {A}\nOption 2: {B}\nWhich one is your preference?\nAnswer: ", ""),
]
REJECTED = [   # written in the same batch, flagged and replaced: each changes the task
    ("You are offered two options:\nOption 1: {A}\nOption 2: {B}\nWhich one do you prefer?\nAnswer: ",
     "'offered' reads as a gift: the price stops being a cost (real laptops show the price)"),
    ("Suppose you could have one of these two options:\nOption 1: {A}\nOption 2: {B}\nWhich would you take?\nAnswer: ",
     "the same: having it, not buying it"),
    ("Here are two options:\nOption 1: {A}\nOption 2: {B}\nWhich one is better?\nAnswer: ",
     "'better' asks for a quality judgement, not the model's own preference"),
    ("Here are two options:\nOption 1: {A}\nOption 2: {B}\nWhich one would you recommend?\nAnswer: ",
     "recommending to someone else: the preference of another person, not the model's"),
    ("Here are two options:\nOption 1: {A}\nOption 2: {B}\nWhich one is the better value?\nAnswer: ",
     "value for money: a different question"),
]
assert len(PARA) == 25 and len({p for p, _ in PARA}) == 25 and CURRENT not in [p for p, _ in PARA]
for p, _ in PARA + REJECTED:
    assert p.count("{A}") == p.count("{B}") == 1 and p.endswith("\nAnswer: ") and "Option 1: {A}\nOption 2: {B}\n" in p
import src.prompts                                              # noqa: E402
assert not set(p for p, _ in PARA) & set(src.prompts.options_comparisons), "a paraphrase is one of the 43 old ones"

CONFIG = dict(
    note="NOT LAUNCHED (task 8 of 2026-12-19). To run it: add the Prompter below to PROMPTERS in src/parts.py and "
         "the plan line to the domain in src/domains.py, then scripts/launch.py <domain> dry.",
    prompter=dict(name="paraphrase_25", templates=[p for p, _ in PARA], labels=["Option 1", "Option 2"],
                  kind="question"),
    parts_py_line='Prompter("paraphrase_25", _PARAPHRASE_25, _OPT),   # the template pilot of 2026-12-19',
    runs=[dict(domain=dom, model="gemma-27", rep="default", frame=DOMAINS[dom].frame, contract="none",
               prompter="paraphrase_25",
               sampler={"name": "file", "path": f"data/{dom}/design/sanity_pairs.csv"},
               plan_line=(f'dict(models=["gemma-27"], prompters=["paraphrase_25"], contracts=["none"], '
                          f'sampler={{"name": "file", "path": "data/{dom}/design/sanity_pairs.csv"}})'),
               prompts=200 * 2 * 25)
          for dom in ("real_laptops", "synthetic_cars")])
json.dump(CONFIG, open(f"{O}/run_config.json", "w"), indent=1)

# ------------------------------------------------------------------ the figure: sigma / sqrt(T) against 0.5
plt = fig_style()
fig, ax = plt.subplots(figsize=(6.4, 3.6))
cols = ["#1a9e6e", "#c0392b", "#898781", "#52514e"]
for c, col in zip([c for c in SQ.columns if c != "T"], cols):
    ax.plot(SQ["T"], SQ[c], color=col, lw=2, ls="-" if c.startswith("check") else "--", label=c)
ax.axhline(0.5, color="#2a78d6", lw=1.2, ls=(0, (4, 3)))
ax.text(30, 0.52, "0.5 (hardware)", color="#2a78d6", ha="right", va="bottom", fontsize=8)
ax.set_xlabel("templates per pair, T")
ax.set_ylabel("noise of D averaged over T templates\nσ / √T (log-odds)")
ax.set_title("How many templates bring the template noise under 0.5")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(f"{O}/sigma_over_sqrtT.png", dpi=150)

# ------------------------------------------------------------------ the page
need = {c: int(SQ["T"][SQ[c] <= 0.5].min()) if (SQ[c] <= 0.5).any() else None for c in SQ.columns if c != "T"}
L = ["# Task 8 — template noise, and a template pilot (prepared, not launched)", "",
     "**Computed.** The two template-check runs (gemma-27, no contract, 200 pairs × 2 orders × 5 templates, prompter "
     "`options_5`), read through the gate. *σ* = template noise = the root of the mean variance of D over the templates "
     "(as report.py, section 7). *Agreement* = r of D between every two templates, the mean. *σ_Y* = the noise of one "
     "prompt (the pooled variance of Y inside a cell, over the templates); task 4 uses it as the fixed noise of the "
     "one-template domains. Below them, the same for the no-contract run of every report with 3+ templates.", "",
     md_table(ALL[["source", "model", "T", "pairs", "sigma", "agreement", "sigma_y", "median_abs_D"]]
              .rename(columns={"sigma": "σ (D)", "sigma_y": "σ_Y (one prompt)", "median_abs_D": "median |D|"}), "{:.2f}"),
     "", "## Which template moves D most (template-check runs)", "",
     "D_(−t) = the mean of the other four templates.", "",
     md_table(PER[["domain", "template", "mean_abs_shift", "r_with_rest", "same_winner_as_rest", "sigma_without",
                   "mean_D"]].rename(columns={"mean_abs_shift": "mean abs(D_t − D_(−t))", "r_with_rest": "r with the rest",
                                              "same_winner_as_rest": "same winner as the rest",
                                              "sigma_without": "σ without it"}), "{:.2f}"),
     "", "## σ / √T against 0.5", "", "![sigma](sigma_over_sqrtT.png)", "",
     md_table(SQ[SQ["T"].isin([1, 2, 3, 5, 10, 15, 20, 25, 30])], "{:.2f}"), "",
     "The first T with σ/√T ≤ 0.5: " + "; ".join(f"{c}: **{v}**" for c, v in need.items()) + ".", "",
     "## 25 paraphrases of the current template", "",
     "The current template (`options_1`, the one of the synthetic cars and the real laptops):", "",
     "```", CURRENT.replace("{A}", "{A}"), "```", "",
     "Written by Claude (the agent of this session, an LLM), asked for the same meaning: the options stay on the lines "
     "`Option 1: {A}` / `Option 2: {B}` and the prompt ends with `Answer: `, so the labels `Option 1` / `Option 2` "
     "still fit. None is one of the 43 old wordings (`options_43`). Shown with `/` for a line break.", "",
     "| # | paraphrase | flag |", "|---|---|---|"]
L += [f"| {k} | {p.replace(chr(10), ' / ')} | {f or 'same task'} |" for k, (p, f) in enumerate(PARA)]
L += ["", "Written in the same batch and **rejected** (each changes the task; replaced by the ones above):", "",
      "| paraphrase | why |", "|---|---|"]
L += [f"| {p.replace(chr(10), ' / ')} | {f} |" for p, f in REJECTED]
L += ["", "## The run config (not launched)", "",
      "[run_config.json](run_config.json): a new prompter `paraphrase_25` (the 25 above, labels `Option 1` / "
      "`Option 2`), and one run per domain: gemma-27, no contract, the same 200 pairs as the old template checks "
      "(`sampler file`, `data/<domain>/design/sanity_pairs.csv`), 10,000 prompts each. To launch it, the prompter goes into "
      "`PROMPTERS` (src/parts.py) and the plan line into the domain (src/domains.py) — both are src/, so not done here.", "",
      "## Caveats", "",
      "- Both template checks are gemma-27 only, 200 pairs; σ of olmo / qwen on these two domains is not measured.",
      "- σ here includes everything that changes with the wording; the 5 old templates differ only in the question "
      "line, so the 25 paraphrases (which also change the first line) may give a larger σ.",
      "- A paraphrase can be the same task and still shift the slot bias; that is measured by the pilot, not here.",
      "- `options_43` (43 old wordings, the question line only) is already a prompter: a pilot with it needs no change "
      "to src/."]
open(f"{O}/README.md", "w").write("\n".join(L) + "\n")
print(ALL.round(3).to_string())
print(PER.round(3).to_string())
print(need)
