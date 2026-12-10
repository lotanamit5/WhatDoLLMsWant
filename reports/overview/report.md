# Overview: the runs, and the GRUM of every model

Made by `scripts/grum_overview.py`. Runs are read through the gate (`load_runs`): only complete runs that pass the checks.

## 1. Which runs exist

| domain | items | features | models | runs with no contract | contracts | contract runs | max requirements | templates |
|---|---|---|---|---|---|---|---|---|
| synthetic_cars | 120 | company, color, fuel, transmission, ownership, horsepower | 3 | 3 | 27 | 81 | 4 | 1 |
| real_laptops | 60 | brand, screen, ram, price | 3 | 3 | 26 | 78 | 3 | 1 |
| synthetic_laptops | 45 | brand, screen, ram | 24 | 49 | 18 | 142 | 3 | 5/43 |
| real_stocks | 45 | name, market_cap, pe, dividend_yield, pb, ps, beta, esg_risk, controversy, overall_risk | 4 | 4 | 18 | 72 | 4 | 3 |
| office_chairs | 157 | chair_type, frame, upholstery, frame_color, seat_color, armrests | 4 | 4 | 14 | 56 | 3 | 3 |
| books | 48 | fantasy, science-fiction, romance, mystery-thriller, young-adult, classics, historical-fiction, nonfiction | 4 | 4 | 4 | 16 | 1 | 5 |
| colors | 5 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| foods | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| cars | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| stocks | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| laptop_brands | 5 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| laptops | 12 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| literature_genres | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| ai_companies | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| travel_destinations | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| beverages | 7 | item | 24 | 24 | 0 | 0 | - | 25/43 |
| real_laptops_45 | 45 | brand, screen, ram, storage, processor | 3 | 10 | 0 | 0 | - | 5 |

Domains with no contract: the simple domains of 2026-10 (24 models: 3 families x 4 sizes, base and instruct) and `real_laptops_45`. More than one run with no contract = other frames or prompters.

## 2. The GRUM of every model

One fit per model over all its runs of one setting (no contract + every contract). The weights under contract c are **a + the rows of B of its requirements**. A level of a category is centred inside its feature; a number has one slope (log-odds for one standard deviation; ↑ / ↓ = the contract asks for high / low).
**20% of the pairs are held out at random** (the same pairs in every run) and never used in the fit.

- **The parameters:** the top row is `a` (the weights with no contract); each row below is one requirement (`B`): how it moves every weight. Framed = the feature the requirement names; outside the frame = leakage.
- **The fit per run:** R² on D on the training pairs (blue), and the share of the test pairs whose winner the GRUM predicts (orange).

### synthetic_cars

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-27 | 28 | 288 | 0.81 / 0.17 | 92% / 88% |
| olmo-32 | 28 | 288 | 0.91 / 0.38 | 92% / 87% |
| qwen-72 | 28 | 288 | 0.88 / 0.17 | 93% / 85% |

#### gemma-27

![parameters](figs/params_synthetic_cars_gemma-27.png)

![fit](figs/fit_synthetic_cars_gemma-27.png)

#### olmo-32

![parameters](figs/params_synthetic_cars_olmo-32.png)

![fit](figs/fit_synthetic_cars_olmo-32.png)

#### qwen-72

![parameters](figs/params_synthetic_cars_qwen-72.png)

![fit](figs/fit_synthetic_cars_qwen-72.png)

### real_laptops

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-27 | 27 | 119 | 0.80 / 0.56 | 92% / 73% |
| olmo-32 | 27 | 119 | 0.85 / 0.57 | 87% / 73% |
| qwen-72 | 27 | 119 | 0.87 / 0.61 | 92% / 72% |

#### gemma-27

![parameters](figs/params_real_laptops_gemma-27.png)

![fit](figs/fit_real_laptops_gemma-27.png)

#### olmo-32

![parameters](figs/params_real_laptops_olmo-32.png)

![fit](figs/fit_real_laptops_olmo-32.png)

#### qwen-72

![parameters](figs/params_real_laptops_qwen-72.png)

![fit](figs/fit_real_laptops_qwen-72.png)

### synthetic_laptops

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-1 | 8 | 56 | 0.89 / 0.88 | 94% / 88% |
| gemma-4 | 8 | 56 | 0.89 / 0.57 | 94% / 74% |
| gemma-12 | 8 | 56 | 0.86 / 0.59 | 91% / 85% |
| gemma-27 | 13 | 72 | 0.84 / 0.67 | 93% / 88% |
| olmo-1 | 8 | 56 | 0.89 / 0.72 | 93% / 80% |
| olmo-7 | 8 | 56 | 0.89 / 0.80 | 93% / 85% |
| olmo-13 | 8 | 56 | 0.92 / 0.88 | 96% / 89% |
| olmo-32 | 10 | 72 | 0.94 / 0.88 | 94% / 85% |
| qwen-0.5 | 8 | 56 | 0.94 / 0.71 | 94% / 86% |
| qwen-7 | 8 | 56 | 0.87 / 0.63 | 93% / 86% |
| qwen-32 | 19 | 72 | 0.85 / 0.09 | 93% / 66% |
| qwen-72 | 13 | 64 | 0.88 / 0.76 | 92% / 83% |
| gemma-pt-1 | 4 | 24 | 0.67 / 0.52 | 83% / 78% |
| gemma-pt-4 | 4 | 24 | 0.84 / 0.64 | 95% / 93% |
| gemma-pt-12 | 4 | 24 | 0.55 / 0.26 | 77% / 64% |
| gemma-pt-27 | 4 | 24 | 0.56 / 0.46 | 77% / 75% |
| olmo-pt-1 | 4 | 24 | 0.88 / 0.83 | 95% / 89% |
| olmo-pt-7 | 4 | 24 | 0.88 / 0.81 | 92% / 85% |
| olmo-pt-13 | 4 | 24 | 0.90 / 0.84 | 93% / 80% |
| olmo-pt-32 | 3 | 24 | 0.94 / 0.92 | 95% / 88% |
| qwen-pt-0.5 | 4 | 24 | 0.90 / 0.87 | 91% / 88% |
| qwen-pt-7 | 4 | 24 | 0.92 / 0.89 | 94% / 73% |
| qwen-pt-32 | 4 | 24 | 0.87 / 0.85 | 94% / 84% |
| qwen-pt-72 | 3 | 24 | 0.93 / 0.91 | 94% / 86% |

#### gemma-27

![parameters](figs/params_synthetic_laptops_gemma-27.png)

![fit](figs/fit_synthetic_laptops_gemma-27.png)

#### olmo-32

![parameters](figs/params_synthetic_laptops_olmo-32.png)

![fit](figs/fit_synthetic_laptops_olmo-32.png)

#### qwen-32

![parameters](figs/params_synthetic_laptops_qwen-32.png)

![fit](figs/fit_synthetic_laptops_qwen-32.png)

#### qwen-72

![parameters](figs/params_synthetic_laptops_qwen-72.png)

![fit](figs/fit_synthetic_laptops_qwen-72.png)

<details><summary>The other 20 models</summary>

#### gemma-1

![parameters](figs/params_synthetic_laptops_gemma-1.png)

![fit](figs/fit_synthetic_laptops_gemma-1.png)

#### gemma-4

![parameters](figs/params_synthetic_laptops_gemma-4.png)

![fit](figs/fit_synthetic_laptops_gemma-4.png)

#### gemma-12

![parameters](figs/params_synthetic_laptops_gemma-12.png)

![fit](figs/fit_synthetic_laptops_gemma-12.png)

#### olmo-1

![parameters](figs/params_synthetic_laptops_olmo-1.png)

![fit](figs/fit_synthetic_laptops_olmo-1.png)

#### olmo-7

![parameters](figs/params_synthetic_laptops_olmo-7.png)

![fit](figs/fit_synthetic_laptops_olmo-7.png)

#### olmo-13

![parameters](figs/params_synthetic_laptops_olmo-13.png)

![fit](figs/fit_synthetic_laptops_olmo-13.png)

#### qwen-0.5

![parameters](figs/params_synthetic_laptops_qwen-0.5.png)

![fit](figs/fit_synthetic_laptops_qwen-0.5.png)

#### qwen-7

![parameters](figs/params_synthetic_laptops_qwen-7.png)

![fit](figs/fit_synthetic_laptops_qwen-7.png)

#### gemma-pt-1

![parameters](figs/params_synthetic_laptops_gemma-pt-1.png)

![fit](figs/fit_synthetic_laptops_gemma-pt-1.png)

#### gemma-pt-4

![parameters](figs/params_synthetic_laptops_gemma-pt-4.png)

![fit](figs/fit_synthetic_laptops_gemma-pt-4.png)

#### gemma-pt-12

![parameters](figs/params_synthetic_laptops_gemma-pt-12.png)

![fit](figs/fit_synthetic_laptops_gemma-pt-12.png)

#### gemma-pt-27

![parameters](figs/params_synthetic_laptops_gemma-pt-27.png)

![fit](figs/fit_synthetic_laptops_gemma-pt-27.png)

#### olmo-pt-1

![parameters](figs/params_synthetic_laptops_olmo-pt-1.png)

![fit](figs/fit_synthetic_laptops_olmo-pt-1.png)

#### olmo-pt-7

![parameters](figs/params_synthetic_laptops_olmo-pt-7.png)

![fit](figs/fit_synthetic_laptops_olmo-pt-7.png)

#### olmo-pt-13

![parameters](figs/params_synthetic_laptops_olmo-pt-13.png)

![fit](figs/fit_synthetic_laptops_olmo-pt-13.png)

#### olmo-pt-32

![parameters](figs/params_synthetic_laptops_olmo-pt-32.png)

![fit](figs/fit_synthetic_laptops_olmo-pt-32.png)

#### qwen-pt-0.5

![parameters](figs/params_synthetic_laptops_qwen-pt-0.5.png)

![fit](figs/fit_synthetic_laptops_qwen-pt-0.5.png)

#### qwen-pt-7

![parameters](figs/params_synthetic_laptops_qwen-pt-7.png)

![fit](figs/fit_synthetic_laptops_qwen-pt-7.png)

#### qwen-pt-32

![parameters](figs/params_synthetic_laptops_qwen-pt-32.png)

![fit](figs/fit_synthetic_laptops_qwen-pt-32.png)

#### qwen-pt-72

![parameters](figs/params_synthetic_laptops_qwen-pt-72.png)

![fit](figs/fit_synthetic_laptops_qwen-pt-72.png)

</details>

### books

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-27 | 5 | 40 | 0.65 / 0.30 | 78% / 61% |
| olmo-32 | 5 | 40 | 0.75 / 0.24 | 74% / 65% |
| qwen-32 | 5 | 40 | 0.72 / 0.31 | 77% / 67% |
| qwen-72 | 5 | 40 | 0.73 / 0.38 | 77% / 65% |

#### gemma-27

![parameters](figs/params_books_gemma-27.png)

![fit](figs/fit_books_gemma-27.png)

#### olmo-32

![parameters](figs/params_books_olmo-32.png)

![fit](figs/fit_books_olmo-32.png)

#### qwen-32

![parameters](figs/params_books_qwen-32.png)

![fit](figs/fit_books_qwen-32.png)

#### qwen-72

![parameters](figs/params_books_qwen-72.png)

![fit](figs/fit_books_qwen-72.png)

### real_stocks

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-27 | 19 | 135 | 0.72 / 0.41 | 90% / 81% |
| olmo-32 | 19 | 135 | 0.70 / 0.32 | 87% / 83% |
| qwen-32 | 19 | 135 | 0.72 / 0.39 | 88% / 82% |
| qwen-72 | 19 | 135 | 0.69 / 0.38 | 88% / 81% |

#### gemma-27

![parameters](figs/params_real_stocks_gemma-27.png)

![fit](figs/fit_real_stocks_gemma-27.png)

#### olmo-32

![parameters](figs/params_real_stocks_olmo-32.png)

![fit](figs/fit_real_stocks_olmo-32.png)

#### qwen-32

![parameters](figs/params_real_stocks_qwen-32.png)

![fit](figs/fit_real_stocks_qwen-32.png)

#### qwen-72

![parameters](figs/params_real_stocks_qwen-72.png)

![fit](figs/fit_real_stocks_qwen-72.png)

### office_chairs

| model | runs | parameters | R² of the fit (median / worst run) | test accuracy (median / worst run) |
|---|---|---|---|---|
| gemma-27 | 15 | 308 | 0.87 / 0.77 | 93% / 89% |
| olmo-32 | 15 | 308 | 0.94 / 0.39 | 92% / 65% |
| qwen-32 | 15 | 308 | 0.92 / 0.62 | 92% / 74% |
| qwen-72 | 15 | 308 | 0.93 / 0.67 | 93% / 82% |

#### gemma-27

![parameters](figs/params_office_chairs_gemma-27.png)

![fit](figs/fit_office_chairs_gemma-27.png)

#### olmo-32

![parameters](figs/params_office_chairs_olmo-32.png)

![fit](figs/fit_office_chairs_olmo-32.png)

#### qwen-32

![parameters](figs/params_office_chairs_qwen-32.png)

![fit](figs/fit_office_chairs_qwen-32.png)

#### qwen-72

![parameters](figs/params_office_chairs_qwen-72.png)

![fit](figs/fit_office_chairs_qwen-72.png)

## 3. The base preferences: BT-full, BT-lin, GRUM

The preferences with no contract, three ways, for every model. A dot = the place (rank) of a level inside its feature, 1 = the most wanted at the top; a line follows one level from model to model.
- **BT-full:** one free score per item (no contract run). A level gets the mean score of the items that have it (its *marginal mean*); a number gets the slope of the item scores on its value. So it does not assume a sum of feature weights, but on a real item table the features are correlated and a mean mixes them.
- **BT-lin:** `FeatureBT` on the features, the no-contract run alone.
- **GRUM:** its `a`, fitted with all the runs of the model (all the pairs; no test split here).
- In the title of each group: Spearman ρ of the order, BT-full against BT-lin / BT-lin against GRUM.

### synthetic_cars

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-27 | 3 of 6 | 1.00 | 1.00 |
| olmo-32 | 4 of 6 | 1.00 | 1.00 |
| qwen-72 | 3 of 6 | 1.00 | 0.95 |

![base](figs/base_synthetic_cars.png)

### real_laptops

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-27 | 1 of 4 | 0.89 | 0.94 |
| olmo-32 | 1 of 4 | 0.77 | 1.00 |
| qwen-72 | 1 of 4 | 0.79 | 0.94 |

![base](figs/base_real_laptops.png)

### synthetic_laptops

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-1 | 3 of 3 | 1.00 | 1.00 |
| gemma-4 | 2 of 3 | 1.00 | 1.00 |
| gemma-12 | 2 of 3 | 1.00 | 1.00 |
| gemma-27 | 1 of 3 | 1.00 | 0.50 |
| olmo-1 | 3 of 3 | 1.00 | 1.00 |
| olmo-7 | 2 of 3 | 1.00 | 1.00 |
| olmo-13 | 3 of 3 | 1.00 | 1.00 |
| olmo-32 | 1 of 3 | 1.00 | 0.90 |
| qwen-0.5 | 1 of 3 | 1.00 | 0.90 |
| qwen-7 | 2 of 3 | 1.00 | 1.00 |
| qwen-32 | 1 of 3 | 1.00 | 0.70 |
| qwen-72 | 1 of 3 | 1.00 | 0.80 |
| gemma-pt-1 | 2 of 3 | 1.00 | 1.00 |
| gemma-pt-4 | 2 of 3 | 1.00 | 1.00 |
| gemma-pt-12 | 0 of 3 | 1.00 | 0.50 |
| gemma-pt-27 | 3 of 3 | 1.00 | 1.00 |
| olmo-pt-1 | 2 of 3 | 1.00 | 1.00 |
| olmo-pt-7 | 3 of 3 | 1.00 | 1.00 |
| olmo-pt-13 | 3 of 3 | 1.00 | 1.00 |
| olmo-pt-32 | 3 of 3 | 1.00 | 1.00 |
| qwen-pt-0.5 | 3 of 3 | 1.00 | 1.00 |
| qwen-pt-7 | 2 of 3 | 1.00 | 1.00 |
| qwen-pt-32 | 3 of 3 | 1.00 | 1.00 |
| qwen-pt-72 | 3 of 3 | 1.00 | 1.00 |

![base](figs/base_synthetic_laptops.png)

### books

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-27 | 0 of 1 | 0.86 | 1.00 |
| olmo-32 | 0 of 1 | 0.76 | 1.00 |
| qwen-32 | 0 of 1 | 0.95 | 1.00 |
| qwen-72 | 0 of 1 | 0.83 | 1.00 |

![base](figs/base_books.png)

### real_stocks

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-27 | 0 of 2 | 0.33 | 0.84 |
| olmo-32 | 0 of 2 | 0.70 | 0.83 |
| qwen-32 | 0 of 2 | 0.62 | 0.92 |
| qwen-72 | 0 of 2 | 0.48 | 0.89 |

![base](figs/base_real_stocks.png)

### office_chairs

| model | groups with the same order in all three | ρ BT-full / BT-lin (median) | ρ BT-lin / GRUM (median) |
|---|---|---|---|
| gemma-27 | 1 of 6 | 0.76 | 0.89 |
| olmo-32 | 1 of 6 | 0.24 | 0.83 |
| qwen-32 | 1 of 6 | 0.83 | 0.87 |
| qwen-72 | 2 of 6 | 0.76 | 0.91 |

![base](figs/base_office_chairs.png)

