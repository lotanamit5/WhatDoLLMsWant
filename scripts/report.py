"""The standard report of one (domain, model): which behaviours hold, and how.

This file is the command: it only calls the steps, in order. The code of the steps is in reports/helpers/ (Lotan, 12-27).
Run from the repo root:
    ~/miniconda3/envs/whatdo-llms-want/bin/python scripts/report.py synthetic_cars gemma-27
The domain is its ItemsData (src/domains.py): the item table, the kind of every feature, the contracts. The runs
of the model are read through the gate (src.auxiliary.load_runs), so a run that is not complete or fails a
structure check never reaches the report. Writes reports/<domain>/<model>/: report.md (the figures only), report.pdf (the
same page on A4), report_text.md (the text: every number, for agents), numbers.csv, figs/. No verdicts (Lotan, 12-13).

A report is made for ONE setting = (rep, frame, prompter): how an item is shown, the scene sentence, how the
question is asked. Default: the setting in which the model has the most runs. Another one: --rep / --frame /
--prompter (it is written to reports/<domain>/<model>__<rep>__<frame>__<prompter>/).

The page is moving, part by part, to a new order (Lotan, 12-29; PAGE in helpers/text.py): 1 summary, 2 the model has preferences (from the data), 3 the same from the
learned models, 4 under conditions (from the data), 5 the same from the learned models, 6 performance. Moved so far: parts 2 and 3, and the same figures in parts 4 and 5.
The rest still follows the paper (Lotan, 2026-12-24). Part A, coherent preferences: stages 1 to 3 (the triads:
transitivity, random utility, exact BT; the sharpness and the position bias), stage 4 (the learned models: the weights with no
contract, the fit of BT-full, BT-lin, the GRUM and the two-stage GRUM per contract, the parameters of the GRUM), stage 5 (robustness: the templates).
It is made for every domain, also one with no contract run yet. Part B, preferences under a contract: 6 (the GRUM
against a BT per contract; a GRUM fitted on small contracts tested on large ones; do requirements add up), 7 (compliance), 8 (consistency); it needs contract runs. PAGE, in helpers/text.py, is the order.
The names of the sections in numbers.csv ("1 slot" ... "7 sure") are the old ones: other scripts read them.

A numeric feature (kind "number" or "log" in the domain) has one weight, a slope (FeatureBT with kinds). Its value
(or the log of it) is standardised first, so the weight reads "for one standard deviation more" and the weights of
two numbers can be compared. The weights figure shows that weight itself, one bar per number.

A contract that names a DIRECTION on a number ("pe=low": "I prefer a low Price/Earnings ratio.") has sections 6 to 8
of its own (2026-12-03), with the readings used so far for a direction - what following one means is not decided:
7 = the same as for a level (weak: the asked third of the values against the other third); 6 and 8 = the same as for the other
domains (8: two items that meet "pe=low" still differ in their P/E, so a part of the swaps is the contract itself).

Conventions (the same as scripts/synthetic_cars_analysis.py, whose numbers this reproduces):
    Y = score_a - score_b of one prompt.   M[i, j] = Y with item i in slot 1 and item j in slot 2,
                                           averaged over the question templates of the run.
    D[i, j] = (M[i, j] - M[j, i]) / 2      the preference for i over j, the order averaged out
    win rate of i over j = sigmoid(D[i, j])   the chance that i is chosen, the order averaged out FIRST (in
                                           log-odds), so the pos. bias is not in it. The one "win rate" of the
                                           project (Lotan, 2026-11-28); a set of pairs gets the mean of it.
    BT-feat = src/bt.py FeatureBT on the features;  BT-full = FeatureBT on the item id.
Stored scores are log-probabilities (never above 0). The runs collected before 2026-08-12 had a PMI constant in
them; it was taken out of the files on 2026-11-28 (scripts/remove_pmi.py). A run that still has it stops the report.
Compliance (section 7; Lotan, 2026-12-24: from the learned model, not from the data): strong = every pair where one item
meets the contract and the other does not, weak = ceteris paribus pairs (one required feature differs). On the page they are
called full and direct. The figures of sections 7 and 8 are two bars each, the mean of the contracts (BARS; Lotan, 12-27: the third bar, the hardest
rival and the pair that moved the most, is off the page for now; the values per contract stay in numbers.csv). The definitions are in
helpers/compliance.py; the measured values are kept beside them as a check.
The fit (section 6, 2026-12-09; src/grum.py): how well four models predict D of the held-out pairs (20% of the
pairs, the same in every run) when fitted on n examples only. An example = one training pair of one run; the same
draw of n examples feeds all four. BT-full and BT-lin: one fit per run, on uniform draws. GRUM: one fit for all the
runs, on uniform draws and on draws with chance 1 / (requirements of the contract + 1). 10 draws per point. Made when
there is a contract run. Slow (thousands of BT fits): kept in learning_curve.csv, computed again when the runs change.
How sure and how stable (stages 1, 4 and 5; the definitions of 2026-12-05; Lotan 12-12: into the report). Every run (no
contract and every contract). Sharpness = the mean over the run's measured pairs of |2 sigmoid(D) - 1| = tanh(|D| / 2):
0 = a coin, 1 = sure; the figure and the table show it as a chance, sigmoid(|D|) = (1 + it) / 2 (Lotan, 12-26).
Agreement = r of D per question template over the pairs, every two templates, the mean; beside
it the template noise = the root of the mean variance of D over the templates (log-odds; the hardware noise is ~0.5).
Agreement needs 2+ templates (not synthetic_cars, real_laptops). Pairs against the scores = the share of the run's
measured pairs whose sign of D is against the order of its BT-full item scores (1 - the accuracy of BT-full in
stage 4); the figure shows it on the held-out pairs of section 6 (grum.TEST), BT-full fitted on all the pairs
against fitted on the other pairs only (= 1 - its test accuracy): on the same pairs, because which pairs fall in the
20% moves the number by about as much as the gap (12-12). Cycles = over every item triad with all three pairs measured (exact, from the cube of the win matrix), the
share A>B>C>A or the reverse, by the sign of D; at random 25%; left empty under 100 such triads.
Consistency (section 8; Lotan, 2026-12-25): the items that meet the contract, in order with no contract and with it; the pairs that
swap (Kendall tau distance), and the same weighted by how far their probability moved. The data beside the learned models. The same for the
items that do not meet it (external, 12-26). The definitions are in helpers/consistency.py.
"""
import argparse
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.domains import DOMAINS
from reports.helpers.load import load_report
from reports.helpers.preferences import how_sure, position, wants
from reports.helpers.models import learned_models, learning_curve, parameters
from reports.helpers.compliance import compliance
from reports.helpers.consistency import bar_numbers, consistency
from reports.helpers.common import save_numbers
from reports.helpers.figures import all_figures
from reports.helpers.text import write_figures_page, write_text
from reports.helpers.pdf import write_pdf

ap = argparse.ArgumentParser()
ap.add_argument("domain", choices=sorted(DOMAINS))
ap.add_argument("model")
ap.add_argument("--rep", default="")
ap.add_argument("--frame", default="")
ap.add_argument("--prompter", default="")
args = ap.parse_args()

rpt = load_report(args.domain, args.model, args.rep, args.frame, args.prompter)

# the numbers. The order is the order of the rows of numbers.csv, and a step may use what the ones before it made
position(rpt)
wants(rpt)
learning_curve(rpt)
how_sure(rpt)
learned_models(rpt)
parameters(rpt)
compliance(rpt)
consistency(rpt)
bar_numbers(rpt)
save_numbers(rpt)

# the page
all_figures(rpt)
top = write_text(rpt)
write_figures_page(rpt)
write_pdf(rpt)
print("\n".join(top))
print(f"\nwrote {rpt.OUT}/report.md (figures), report.pdf (the same), report_text.md (text), numbers.csv ({len(rpt.NUM)} numbers), figs/")
