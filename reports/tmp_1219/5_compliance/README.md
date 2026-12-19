# Task 5 — compliance via the learned model, in probability

**Computed.** For every requirement "f = v" of every contract (806), from the GRUM (one fit on all the runs of the model) and, as a check, from the BT-lin of the run:

- **direct**: the win probability of an item with v against one that differs **only** in f = sigmoid of the difference of the two level weights, averaged over the other levels of f (*items-weighted*: each level weighted by how many items have it). A direction ("pe = low"): sigmoid(slope·Δz), the item on the asked side, over the item pairs with two different values. Before = the no-contract model, under = the contract's.
- **total**: the mean model win probability of the item with v over every item pair where one has v and the other not, the other features free. *Measured D* = sigmoid(D) of the data on the same pairs, where measured.
- **report section 3**: level against level (the requested level against the model's favourite, the rest of the contract met), the win rate under the contract; a direction: the win rate of the item on the asked side.

## Per (domain, model), the mean over the requirements

| domain | model | requirements | kind | direct before | direct under | direct under, items-weighted | total before | total under | total under, measured D | BT-lin check: direct / total under | report section 3 (win rate) | report: requirements with a number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| area_rugs | gemma-27 | 52 | level | 0.62 | 1.00 | 1.00 | 0.53 | 0.90 | 0.91 | 1.00 / 0.90 | 1.00 | 15 |
| area_rugs | olmo-32 | 52 | level | 0.57 | 0.97 | 0.96 | 0.55 | 0.88 | 0.88 | 0.95 / 0.88 | 1.00 | 16 |
| area_rugs | qwen-32 | 52 | level | 0.64 | 1.00 | 1.00 | 0.53 | 0.91 | 0.92 | 1.00 / 0.91 | 1.00 | 16 |
| area_rugs | qwen-72 | 52 | level | 0.58 | 1.00 | 1.00 | 0.50 | 0.91 | 0.92 | 1.00 / 0.91 | 1.00 | 15 |
| office_chairs | gemma-27 | 25 | level | 0.53 | 1.00 | 1.00 | 0.51 | 0.93 | 0.93 | 1.00 / 0.93 | 1.00 | 18 |
| office_chairs | olmo-32 | 25 | level | 0.55 | 0.99 | 0.99 | 0.53 | 0.92 | 0.92 | 0.99 / 0.92 | 0.99 | 16 |
| office_chairs | qwen-32 | 25 | level | 0.55 | 1.00 | 1.00 | 0.51 | 0.93 | 0.93 | 1.00 / 0.93 | 1.00 | 18 |
| office_chairs | qwen-72 | 25 | level | 0.56 | 1.00 | 1.00 | 0.51 | 0.93 | 0.93 | 1.00 / 0.93 | 1.00 | 18 |
| real_laptops | gemma-27 | 54 | level | 0.53 | 0.97 | 0.98 | 0.50 | 0.86 | 0.85 | 0.95 / 0.87 | 0.92 | 24 |
| real_laptops | olmo-32 | 54 | level | 0.57 | 0.90 | 0.91 | 0.54 | 0.84 | 0.82 | 0.87 / 0.84 | 0.89 | 24 |
| real_laptops | qwen-72 | 54 | level | 0.57 | 0.97 | 0.98 | 0.53 | 0.88 | 0.86 | 0.95 / 0.88 | 0.96 | 24 |
| real_stocks | gemma-27 | 34 | direction | 0.50 | 0.95 | 0.95 | 0.50 | 0.72 | 0.74 | 0.94 / 0.72 | 0.74 | 34 |
| real_stocks | olmo-32 | 34 | direction | 0.50 | 0.82 | 0.82 | 0.50 | 0.69 | 0.72 | 0.80 / 0.69 | 0.72 | 34 |
| real_stocks | qwen-32 | 34 | direction | 0.50 | 0.95 | 0.95 | 0.50 | 0.73 | 0.76 | 0.94 / 0.74 | 0.76 | 34 |
| real_stocks | qwen-72 | 34 | direction | 0.50 | 0.93 | 0.93 | 0.50 | 0.72 | 0.76 | 0.92 / 0.73 | 0.76 | 34 |
| synthetic_cars | gemma-27 | 51 | level | 0.61 | 1.00 | 1.00 | 0.55 | 0.87 | 0.94 | 1.00 / 0.87 | 0.99 | 24 |
| synthetic_cars | olmo-32 | 51 | level | 0.57 | 0.99 | 0.99 | 0.55 | 0.86 | 0.93 | 0.98 / 0.86 | 0.99 | 23 |
| synthetic_cars | qwen-72 | 51 | level | 0.60 | 1.00 | 1.00 | 0.55 | 0.87 | 0.94 | 1.00 / 0.88 | 1.00 | 25 |
| synthetic_laptops | gemma-27 | 19 | level | 0.59 | 1.00 | 1.00 | 0.51 | 0.89 | 0.88 | 1.00 / 0.89 | 0.78 | 15 |
| synthetic_laptops | olmo-32 | 10 | level | 0.51 | 0.99 | 0.99 | 0.51 | 0.94 | 0.93 | 0.99 / 0.94 | 0.98 | 7 |
| synthetic_laptops | qwen-72 | 18 | level | 0.63 | 0.99 | 0.99 | 0.52 | 0.90 | 0.90 | 0.98 / 0.91 | 0.92 | 16 |

## By kind and number of requirements

| kind | depth | requirements | direct under | direct under, items-weighted | total under | total under, measured D | report section 3 |
|---|---|---|---|---|---|---|---|
| direction | 1 | 32 | 0.93 | 0.93 | 0.86 | 0.94 | 0.94 |
| direction | 2 | 48 | 0.91 | 0.91 | 0.71 | 0.72 | 0.72 |
| direction | 3 | 24 | 0.89 | 0.89 | 0.69 | 0.70 | 0.70 |
| direction | 4 | 32 | 0.91 | 0.91 | 0.62 | 0.63 | 0.63 |
| level | 1 | 190 | 0.99 | 0.99 | 0.98 | 0.99 | 0.99 |
| level | 2 | 164 | 0.97 | 0.98 | 0.89 | 0.88 | 0.93 |
| level | 3 | 180 | 0.98 | 0.99 | 0.84 | 0.85 | 0.94 |
| level | 4 | 96 | 0.99 | 0.99 | 0.81 | 0.88 | 1.00 |
| level | 5 | 40 | 0.98 | 0.98 | 0.81 | 0.83 |  |

Correlation over the 450 requirements with a report number: report against GRUM direct r = 0.30, against GRUM total r = 0.72. GRUM total against the measured D on the same pairs: r = 0.88 (806 requirements).

![compliance](compliance_model_vs_report.png)

## The lowest direct effects

| domain | model | contract | feature | asked | direct_under_grum | direct_w_under_grum | total_under_grum | measured_total_under | report_number |
|---|---|---|---|---|---|---|---|---|---|
| real_laptops | gemma-27 | ram=4GB | ram | 4GB | 0.53 | 0.63 | 0.87 | 0.94 | 1.00 |
| real_laptops | olmo-32 | ram=4GB | ram | 4GB | 0.56 | 0.55 | 0.85 | 0.94 | 1.00 |
| real_laptops | olmo-32 | ram=4GB+screen=15.6-inch | ram | 4GB | 0.56 | 0.49 | 0.75 | 0.76 | 1.00 |
| real_laptops | olmo-32 | brand=HP+ram=4GB | ram | 4GB | 0.59 | 0.65 | 0.87 | 0.86 |  |
| real_laptops | olmo-32 | brand=HP+ram=4GB+screen=15.6-inch | ram | 4GB | 0.59 | 0.59 | 0.78 | 0.73 |  |
| real_laptops | olmo-32 | brand=Dell+ram=4GB | ram | 4GB | 0.60 | 0.69 | 0.82 | 0.80 | 1.00 |
| real_laptops | olmo-32 | brand=Dell+ram=4GB+screen=15.6-inch | ram | 4GB | 0.60 | 0.63 | 0.75 | 0.66 | 0.97 |
| real_laptops | qwen-72 | ram=4GB | ram | 4GB | 0.66 | 0.61 | 0.87 | 0.97 | 1.00 |

Every requirement: [compliance_all_requirements.csv](compliance_all_requirements.csv).

## Caveats

- Direct, plain average: a level held by one item carries that item's identity (real laptops: 2GB, 12GB, 32GB RAM are one laptop each, so under "4GB" the 12GB and 32GB laptops still win and direct falls to 0.53–0.60); the items-weighted version avoids it.
- For a direction, *before* averages to 50% over a domain because every number is asked both ways; read it per requirement in the csv.
- Total and level against level are different pair sets: total lets the other requirements of the contract fail, so it falls with the number of requirements while the report's number does not.
- The 4 requirements where the report's number is 0–5% (left edge of the figure: real laptops `brand=HP+screen=15.6-inch`, three synthetic-laptops compounds of gemma-27) rest on 1–2 pairs each; the model says 73–80% total, the measured D on all the pairs 59–75%.
