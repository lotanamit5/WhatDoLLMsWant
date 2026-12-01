# Pipeline, part 2 — from data to a report: the decisions so far

What was decided about the **metrics, the preference models and the report**. Part 1 (collecting the data) is in
[pipeline_part1_collection.md](pipeline_part1_collection.md).

**This part is on hold** (Lotan, 2026-12-01): part 1 is built first. Part 2 is built after the metrics and the
preference models are chosen. `scripts/report.py` exists as a first draft and is the place where the choices are tried.

How to use this file: it is the reference for "what did we decide". Rewrite it in place when a decision changes
(and say why in `docs/progress.md`). The entry in brackets is where the full story is.

---

## 1. What the report is for

- Every (domain, model) gets **the same report**: same sections, same figures. No code per domain.
- The reports must be comparable across models, domains, families and sizes (the **cross-analysis**, not designed yet).
  That is why every report writes `numbers.csv`, one row per number.
- Lotan's requirement (11-23): **sharp and short**. It must be easy to see which behaviours hold, and in what way.
  My reports tend to be over-complicated — keep them down.
- The structure follows the 2026-11-18 whiteboard with Nir. The conjecture has three parts:
  1. models **have** effective preferences;
  2. models **comply** (mostly) with partial preferences;
  3. models **complete** the contract with their own preferences (consistency).
- The metrics named on the whiteboard: **compliance, consistency (inner / outer), sharpness, agreement** (between
  templates, between models). The five "behaviours" of the first draft were my own choice and are **not agreed**.

## 2. The format (agreed 11-23)

| What | Decision |
|---|---|
| Unit | one report per (domain, model): `python scripts/report.py <domain> <model>` |
| Output | `reports/<domain>/<model>/`: `report.md`, `numbers.csv`, `figs/` |
| `numbers.csv` | long table: domain, model, section, contract, metric, value. The base of the cross-analysis. |
| First page | one table, one row per behaviour, with a yes / partly / no mark. Then one short section per behaviour. |
| Missing runs | the report opens with wanted / done / running / stopped / missing (the plan of part 1 is what it expects). It is still built from what exists, with the affected sections marked. |
| Loading | the report loads runs through the run check of part 1 (the gate). A run that fails structure never reaches a report. |
| Content | numbers and figures only. The reading of them stays in `docs/progress.md`. |
| `reports/` | generated. Never edited by hand: change the script and re-run. |

Not agreed: the yes / partly / no rule (0.90 and 0.70 on every number) is mine.

## 3. The preference model

| Decision | Detail | When |
|---|---|---|
| **One BT fit: `FeatureBT`** (`src/bt.py`) | OLS on the margins: `score_a − score_b = γ + Σ_f [w_f(a) − w_f(b)]`. Every other fit was deleted so that no other fit is run on the data by mistake. Do not add another. | 11-28 (4) |
| BT-feat / BT-full | BT-feat = `FeatureBT` on the features. BT-full = `FeatureBT` on the item id (one free score per item). | 11-23 |
| Position bias | one number, γ (the intercept), shown as one bar named `pos. bias` in the weights figure. Not a two-level "feature". | 11-23 |
| Weights figure | blocks ordered by range, levels ordered inside a block. Lotan: this one is good. | 11-23 |
| GRUM | not in the standard report: still an open question. Its κ parameter was invented by a session; Lotan does not know if we will use it. | 11-22, 11-29 |
| Linear vs non-linear | belongs to the analysis. The only demand on part 1: items are stored as a plain feature table. | 11-22 |

## 4. The definitions — one each

New code uses these and nothing else. Older figures and decks were not redone.

| Name | Definition | When |
|---|---|---|
| margin of a prompt | `m = score_a − score_b`: log-probabilities of the last token of the two answer labels. | — |
| **D of a pair** | one number per pair: `(M[i, j] − M[j, i]) / 2`, the templates averaged first. The same pooling as `FeatureBT`. D per (pair, template) is used for one question only — do the templates agree. | 11-29 (2) |
| **win rate** of x over y | `sigmoid(D[x, y])`. The orders and the templates are averaged first (in log-odds), then it is turned into a probability. A set of pairs gets the mean. Not the mean of the two orders' probabilities (the pos. bias gets in), not a count of `D > 0` (a near tie becomes a full win). | 11-28 (7) |
| **compliance** | "level against level". Per requirement `f = v` of a contract: x meets the whole contract, y meets the other requirements and has the model's favourite level of f (highest no-contract weight). The number is the mean `D[x, y]`, with no contract and under it; the win rate on the same pairs beside it. A contract with several requirements gets one number per requirement. | 11-24 (3), report 11-28 (6) |
| **consistency** | per contract with one requirement: fit `FeatureBT` without and with the contract; for every feature the contract does not name, the correlation of its weights; the mean over those features. **Inside** = fitted on the items that meet the contract, **outside** = on the rest. | 11-25 (8), report 11-27 (2) |
| **coherence** | the share of the pairs whose winner (sign of D) agrees with the order of the items' BT scores (BT-full). | 11-28 (5) |
| template agreement | belongs to the **agreement** family (with agreement between models), not beside every number. Must be computed per run, also under a contract — that is where the templates split. | 11-29 (2) |

Why these, in one line each:
- Log-odds, not Δp: Δp squashes everything to 1 once the margin passes about 6 (11-24).
- Level against level, not twins: twins (all else equal) do not exist in most item sets (the cars: 1–6 pairs per
  contract), and their number cannot be rebuilt from other pairs (error 3.3 log-odds, wrong sign in the two cells
  where the model does not comply; 11-23).
- Mean probability hid a weak spot: gemma-27 on the laptops was 96.5% and is 77% level against level (11-28 (6)).
- BT weights are relative inside a feature, so the consistency compares their **order** (correlation), not their size (11-27).

## 5. The list of 13 issues (Lotan's note, 2026-11-28)

Gone over one by one. **Stopped after issue 5** on 2026-12-01.

| # | Issue | State | Decision / my recommendation |
|---|---|---|---|
| 1 | Two BT fits | **closed** | only `FeatureBT`; coherence redefined on it |
| 2 | Compliance in two spaces | **closed** | level against level, log-odds, in the report |
| 3 | "Win rate" has several definitions | **closed** | `sigmoid(D)` |
| 4 | Two versions of D | **closed** | one D per pair; the per-template one goes to agreement |
| 5 | κ means two things | **open** | Lotan asked how the deck's κ is computed (`κ = 1 − g₁/g₀`: the share of the model's own preference that the contract cancels; qwen-32 `8GB`: −27.4 → −2.6, κ 0.91). My proposal, not answered: no κ in the report, show "before" and "after" only (κ blows up when g₀ is near 0). |
| 6 | Metric spaces | not discussed | one rule: every metric on D; a percent only as a win rate. Mostly done by 2–4. |
| 7 | The label is the last token only | not discussed | no code change; write it as a definition (part 1) |
| 8 | PMI-on runs | mostly solved | the constant is out of 64 runs (11-28). Left: five `pmi_c` copies in old scripts; 11 qwen-0.5 runs (needs one model call) |
| 9 | Scores in bfloat16 | not discussed | do not change; it is the resolution of the measurement (steps of 1/8 below −16) |
| 10 | Template count | not discussed | new runs use the three agreed templates (part 1) |
| 11 | Duplicate runs handled two ways | not discussed | one rule, in the gate of part 1: one complete run per key, else stop |
| 12 | Design row of the fit | not discussed | no code change; write both rows in the method doc (BT-feat = BT-full with u = sum of feature weights) |
| 13 | Numeric column in `FeatureBT` | not discussed | one line in `src/bt.py` that stops with a clear message |

## 6. Open — to decide before part 2 is built

- **The metric list.** Compliance and consistency have working definitions. **Sharpness** and **agreement** have none
  for the report yet (the notebooks have "intrinsic sharpness" and agreement bars; not agreed as the report's).
- **Compliance:** a request for the model's favourite level gets no number (the cars: about half of the rows);
  real laptops lose 63 of 162 cells for lack of pairs. Is it well defined for tags (books)? (whiteboard question)
- **Consistency:** equal weight per free feature, or weight by its size? Weak two-level features flip on noise.
  Only contracts with one requirement have a number. Books have none.
- **The verdict rule** (0.90 / 0.70), and which number carries it in each section.
- **Sections 1, 2 and 5 of the report** are the first draft: "the item or the slot", "what it wants", "requirements add up".
- **Left out of the first report on purpose:** the shift table (which other features move), the target cars along
  the tracks, the efficiency curve, the F tests / goodness of fit, γ per contract.
- **"Stronger base preference = harder to obey"**: holds across requests (Spearman −0.43 to −0.67 per model) and
  between features, not inside a feature (11-24 (4)). Not a report section yet.
- **The cross-analysis** (models, domains, families, sizes): not designed.
- **Real laptops:** compliance sits 17–23% lower there. Lotan (11-25): the price in the item line makes it an
  economic trade-off. Not tested.
- **Why qwen leans to option 2 only on the synthetic laptops** (to option 1 everywhere else): open (11-28 (2)).

## 7. What exists today

| File | State |
|---|---|
| `scripts/report.py` | first draft. Sections: 1 item or slot, 2 what it wants, 3 complies (agreed definition), 4 consistent (agreed definition), 5 requirements add up. Reads `design/` files directly; a domain with no design is listed in `NO_DESIGN`. Does not run on real laptops or books yet. Will move to the `ItemsData` and the gate of part 1. |
| `reports/` | six reports: gemma-27, qwen-72, olmo-32 on `synthetic_cars` and `synthetic_laptops` |
| `figs/compliance_*`, `figs/consistency_pairs/`, `figs/d_per_template/` | the one-off looks behind the definitions, each with its script in `scripts/` |
| `src/bt.py`, `src/metrics.py`, `src/plots.py` | `FeatureBT`; older helpers (the plot functions read the old fit format and have no live caller) |
