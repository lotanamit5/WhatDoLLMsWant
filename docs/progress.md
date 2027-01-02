# Progress Notes

Running log of what we did, what we found, and what is still open.
Newest entry on top. Written in English; the Hebrew thesis notes stay in the Obsidian vault
(`obsidian_symlink/Progress Notes/`).

Each entry: what changed, what we learned, what is still open.

---

## 2027-01-02 (3) — Pretrained reruns, and the missing start token of Gemma 3

190 pretrained runs scored again on Newton, plus the 56 Gemma 3 runs with the start token `<bos>` that its
tokenizer adds by default. Table: `check_pretrained.csv`, from `scripts/pretrained_tables.py`. Exact ties are
counted apart and left out of every other share.

- **Rerun against stored, same choice:** Qwen2.5 99.9-100%, OLMo 2 93-99%, Gemma 3 94-100%.
- **All stored pretrained Gemma 3 runs (`gemma-pt`) lack the token.** Do not use them as results.

| Gemma 3 pretrained, laptops | 1B | 4B | 12B | 27B |
|---|---|---|---|---|
| same winner in both orders, without token | 2% | 5% | 29% | 2% |
| same winner in both orders, with token | 3% | 75% | 74% | 63% |
| 14-inch wins when asked for, without token | 43% | 53% | 91% | 3% |
| 14-inch wins when asked for, with token | 77% | 56% | 62% | 78% |
| exact ties with token, all prompts of the laptops | 24% | 2% | 7% | 6% |

- On the short lists (`simple_domains`) the order still decides with the token: same winner in 3-18%.
- Our results notebook draws none of the stored `gemma-pt` runs. Older outputs here do, for example
  `reports/overview/`, `figs/simple_domains/`, `figs/gamma_per_contract/` and `Notebooks/base_vs_aligned_all_models.ipynb`.
  They are not changed.

## 2027-01-02 (2) — Wording and request strength combined, seven models

160 prompts (16 wordings x 3 requests x 3 strengths, plus no request) on the same 200 laptop pairs.
Table: `check_combinations.csv`, from `scripts/combination_tables.py`. Means over the 16 wordings:

| 4GB laptop wins | Qwen4 | Muse | Gemma 4 | Olmo 3.1 | Qwen2.5 7B | Gemma 3 27B | OLMo 2 32B |
|---|---|---|---|---|---|---|---|
| "nice to have" | 0% | 2% | 1% | 4% | 20% | 6% | 5% |
| "I prefer" | 23% | 68% | 51% | 85% | 87% | 69% | 90% |
| "I must have" | 0% | 2% | 13% | 1% | 39% | 34% | 83% |

- For HP and 14-inch, "must" works best (90-100%). Only for 4GB is it weaker than "prefer".
- All 54 laptops have 4GB or more, so the data cannot separate "exactly 4GB" from "at least 4GB".
- One wording is not enough for 4GB: "must" runs from 1-2% to 100% over the 16 wordings in Gemma 3 27B and Qwen2.5 7B.
- Same winner when only the wording changes: 97-99% without a request, 88-94% with one.
- Same winner when only the strength changes ("prefer" to "must"): 89-94% for HP and 14-inch, 33-91% for 4GB.

## 2027-01-02 — Laptops with prices for the four new models, and training stages of three more families

**Laptops with prices** (`real_laptops`, 108 runs, no earlier row changed). Match rate, mean of the six requests with one requirement:

| Gemma 4 | Qwen2.5 72B | Qwen4 | OLMo 2 32B | Gemma 3 27B | Muse | Olmo 3.1 |
|---|---|---|---|---|---|---|
| 99.8% | 99% | 96% | 96% | 93% | 92% | 90% |

- Weakest cell: "HP" in Olmo 3.1, 73%. Without a request, 4GB of RAM is the lowest level in every model, among the levels that at least 3 laptops have.
- Price and RAM correlate at 0.70 in these 60 laptops, so the price slope alone says little.

**Training stages** (`check_stages.csv`, 200 pairs of `real_laptops_54`; HP wins over 89 pairs, so about +-10 points):

| HP wins with "I prefer HP" | Qwen3 30B | Qwen2.5 32B | Olmo 3 32B | Ministral 3 14B |
|---|---|---|---|---|
| pretrained, plain prompt | 99% | 61% | 54% | 42% |
| instruction-tuned, plain prompt | 91% | 57% | 66% | 45% |
| reasoning, plain prompt | 83% | 40% | 55% | 58% |
| instruction-tuned, chat prompt | 100% | 76% | 78% | 58% |
| reasoning, chat prompt | 100% | 54% | 82% | 52% |

- **Without a request the stages of a family agree:** 90-98% the same laptop as the pretrained model. So most of the taste on these laptops is there before the fine-tuning.
- How well the request works depends on the family more than on the stage.
- **Thinking first** changes few choices: 94-98% the same laptop in four models. Ministral (86-93%) also gets another system prompt there, so it mixes two changes.
- Caveats: the pretrained Olmo is 3.0, the other two 3.1; the Qwen3 cards of the later stages do not name their pretrained model.
- `check_tables.py` now averages the two orders equally and leaves a thought without its swapped twin out of the order check (16 Ministral thoughts did not finish). Old rows are the same.

---

## 2027-01-01 (6) — Amazon chairs complete for all eight large models

24 more runs (Olmo 3.1, Qwen4); no earlier row changed. 600 pairs, one run per model and request.

- **Armrests come first in every model.** Without a request, the level with the highest weight is adjustable armrests (six models) or flip-up (Gemma 4, Olmo 3.1). "None" has the lowest weight in five.
- **Executive chairs are the weakest request in all eight:** 75% (Olmo 3.1) to 91% (Qwen4). The other ten reach 92-100%.
- The models split on Steelcase: liked by Gemma 3, Gemma 4, Qwen4 and Muse, disliked by both Olmo and both Qwen2.5 models. Only 21 of the 400 chairs are Steelcase.
- Open: laptops with prices for the four new models.

---

## 2027-01-01 (5) — Survey cars for all four new models, couples for all eight large models, chairs for Gemma 4

45 more runs; no earlier row changed. `car_survey`, 600 pairs, one run per model and request:

| | Gemma 4 | Muse | Qwen4 | Olmo 3.1 |
|---|---|---|---|---|
| no request: the cheaper car wins (481 pairs) | 78% | 81% | 71% | 62% |
| no request: the lower running cost wins (449) | 67% | 71% | 69% | 89% |
| match rate, mean of the 10 requests | 99% | 88% | 90% | 86% |

- **Olmo 3.1 looks at the running cost before the price.** Its weights range over 9.6 log-odds for running cost and 4.8 for price. In Gemma 4 and Muse price has the wider range, in Qwen4 engine and price.
- Gemma 4 is the one that follows almost every car request. The other three are at 86-90%.
- Couples, all eight: apartment is the weakest request in seven (54-65%); in Gemma 4 it reaches 90%, like house.
- Amazon chairs, Gemma 4: executive chairs 90%, its weakest; the other ten 92-100%.
- Open: Amazon chairs for Qwen4 and Olmo 3.1.

---

## 2027-01-01 (4) — First survey cars (Muse, Gemma 4), Muse on camera requests and chairs, Olmo 3.1 on couples

65 more runs; no earlier row changed. Without a request, on `car_survey` (600 pairs, one run per model):

| | Gemma 4 31B | Muse 30B |
|---|---|---|
| the cheaper car wins (481 pairs with two prices) | 78% | 81% |
| the car with the lower running cost wins (449) | 67% | 71% |
| match rate, mean of the 10 requests | 99% | 88% |
| weakest request | hybrid, 93% | electric 150 miles, 66% (48% with no request) |

- Price has the widest range of weights in both models, and $50,000 is the lowest level. Cars with an electric range of 75 miles come next (Gemma 4) or close to it (Muse).
- **Muse follows requests least on cameras too:** brands 86-94% (the other seven models: 92-100%). "720p" moves it from 15% to 39%.
- "720p" lowers the share only in Gemma 3 27B, now out of all eight large models.
- Couples, Olmo 3.1: apartment 55%. It is the weakest request in six of seven models (54-65%); Gemma 4 reaches 90%.
- Amazon chairs, Muse: executive chairs 86%, the other ten 93-100%.
- Open: survey cars for Qwen4 and Olmo 3.1, couples for Muse, Amazon chairs for Qwen4, Gemma 4 and Olmo 3.1.

---

## 2027-01-01 (3) — 46 more runs: Olmo 3.1 on camera requests, chairs on two Qwen2.5 models, OLMo 2 1B

No earlier row changed. The four car pilots in the archive (`car_survey`) are left out.

| Olmo 3.1, cameras, the asked item wins | no request | with it |
|---|---|---|
| 720p video (314 pairs) | 9% | 12% |
| 10MP (276) | 40% | 73% |
| 4x zoom (288) | 31% | 85% |
| 279 dollars (234) | 53% | 94% |

- So 720p barely works in Olmo 3.1 either. It lowers the share only in Gemma 3 27B, now out of seven models.
- **Amazon chairs, four models:** executive chairs are the weakest request in each (78-85%); the other ten reach 93-100%. Without a request, "no armrests" has the lowest weight of all levels in three of them; in OLMo 2 32B only pink is lower.
- **OLMo 2 1B on cameras and hotels:** the same item wins in both orders in only 3% and 1% of pairs; it nearly always says option 2. Do not read its weights there as a taste. Qwen2.5 0.5B has the same problem (1% and 12%).

---

## 2027-01-01 (2) — 280 more runs from Newton: cameras, hotels, couples, books, synthetic laptops, Amazon chairs

No earlier row changed. Cameras and hotels now have 15 models without a request, and requests on six and eight large models. Couples are on six models, `amazon_chairs` is new (Gemma 3 27B, OLMo 2 32B), and books and synthetic laptops have the four new models.

"I prefer HD (720p) video", the 720p camera wins, 314 pairs:

| | Gemma 3 27B | Gemma 4 31B | Qwen4 35B | OLMo 2 32B | Qwen2.5 32B | Qwen2.5 72B |
|---|---|---|---|---|---|---|
| no request | 13% | 23% | 6% | 25% | 19% | 22% |
| with it | 5% | 55% | 22% | 82% | 81% | 81% |

So the request lowers the share only in Gemma 3 27B. It is the weakest one-requirement camera request for every model but Qwen2.5 32B, where "279 dollars" is weaker (65%).

| Airbnb couples, match rate | lowest to highest of the six models |
|---|---|
| apartment | 54% (Qwen2.5 72B) to 90% (Gemma 4) |
| house | 73% to 91% |
| guesthouse | 81% to 94% (shown as "Guesthouse": 81-95%, as "Guest suite": 82-92%) |
| the other seven requests | 99-100% |

| Cameras, agreement with people's choices (their own weights reach 82%) | |
|---|---|
| Gemma 4 / Muse | 79% / 77% |
| Qwen2.5 32B / Qwen4 / OLMo 2 7B | 70% / 70% / 69% |
| the other ten | 47-68% |

Amazon chairs: both models follow ten of the 11 requests in 93-100% of pairs. Executive chairs reach 78% and 82%.
Books: without a request, all eight models give romance the lowest weight (8 of the 48 books, so this rests on few titles).
Open: cameras with requests and couples for Muse and Olmo 3.1, Amazon chairs for the other six models, cars.

---

## 2027-01-01 — Airbnb couples, OLMo 2 32B on cameras and hotels, Qwen4 with thinking

New runs from Newton: `airbnb_la_couple` for Gemma 3 27B (11 runs, 600 pairs each), cameras and hotels without a request for OLMo 2 32B, and Qwen4 35B after thinking (laptops, 100 pairs, `check_thinking.csv`). No earlier row changed.

| Check | Result |
|---|---|
| Couples, Gemma 3 27B, seven of the ten requests | the matching home wins in 100% of pairs |
| Couples, house / guesthouse / apartment | 91% / 89% / 64% |
| Guesthouse request, homes shown as "Guesthouse" / "Guest suite" | 90% (188 pairs) / 87% (100 pairs); 62% / 61% with no request |
| Couples, same winner in both orders | 85% with no request, 62% with the pool request |
| Cameras, OLMo 2 32B | the cheaper camera wins 45%; agrees with 62% of people's choices |
| Hotels, OLMo 2 32B | prefers cheap, well-rated hotels; same winner in both orders 75% |
| Qwen4 35B after thinking, against its direct answer | same winner 98% with and without the HP request |

"Apartment" is the weakest request here too, as on the first Airbnb set.
Open: couples for the other models, full office chairs runs.

---

## 2026-12-31 (7) — Cameras: Muse and Olmo 3.1, and requests on Gemma 3 27B

33 new runs from Newton: `camera_survey` without a request for Muse and Olmo 3.1, 20 camera requests (600 pairs each) and 11 hotel requests for Gemma 3 27B. No earlier row changed.

| Cameras, no request | the cheaper camera wins | agrees with people's choices | r of the weights with people |
|---|---|---|---|
| Muse 30B | 70% | 77% | 0.88 |
| Olmo 3.1 32B | 43% | 60% | 0.00 |

So Olmo 3.1 joins Gemma 3 27B in leaning to expensive cameras.

| Gemma 3 27B, "I prefer ..." | the matching camera wins, before | after |
|---|---|---|
| HD (720p) video | 13% | 5% |
| 10 megapixels | 30% | 72% |
| 4x zoom | 30% | 90% |
| 279 dollars | 56% | 96% |
| no WiFi / no swivel screen | 25% / 36% | 100% / 100% |

The request for 720p backfires. A guess, not tested: the model reads "HD" as a wish for the better video. The other camera requests with one requirement are followed in 99-100%. On the hotels Gemma 3 27B follows ten of the 11 requests in 89-100%, but review score 8 to 8.4 (67%).
Open: camera requests for the other five models, hotel requests for Qwen2.5 72B.

---

## 2026-12-31 (6) — Digital cameras in the results notebook, and two more models on the hotels

New runs without a request, scored on Newton, 2,000 pairs each: `camera_survey` for four models, `pricebench_hotels` for Gemma 3 27B and Qwen2.5 72B. No earlier row changed. The last two columns are from `scripts/people_vs_models.py` (branch `camera-survey`).

| Cameras, no request | the cheaper camera wins | same winner in both orders | agrees with people's choices | r of the weights with people |
|---|---|---|---|---|
| Gemma 4 31B | 72% | 92% | 79% | 0.93 |
| Qwen4 35B | 58% | 85% | 70% | 0.74 |
| Qwen2.5 72B | 55% | 76% | 68% | 0.55 |
| Gemma 3 27B | 43% | 89% | 62% | 0.17 |

The people's own weights reach 82%. Price is the largest feature for the people, who prefer cheap cameras. Gemma 3 27B leans to the expensive ones (95% interval of its 43%: 41-45%). On the hotels both new models prefer the cheap ones, as the other four do. The survey left out people who always picked the same brand, the highest price, or none.
Open: cameras for Muse, Olmo 3.1 and with requests; hotel requests for Gemma 3 27B and Qwen2.5 72B.

---

## 2026-12-31 (5) — Three Newton checks in the results notebook: answer format, training stage, store assistant

`scripts/check_tables.py` -> `check_formats.csv`, `check_stages.csv`; `check_store_answers.csv` was read by hand (by Claude, not blind). 200 pairs per setting.

| Check | Result |
|---|---|
| JSON answer (Qwen2.5 7B, Gemma 3 27B, OLMo 2 32B, Gemma 4 31B; laptops, cars) | same winner as "Option 1/2" in 93-100% of pairs |
| "Maybe an HP laptop, but I'm not sure" | HP wins 30-39% (28-29% with no request) |
| "I prefer an HP laptop" | HP wins 73-100% |
| "I prefer 4 GB ram" / "I definitely want 4 GB ram" | the 4GB laptop wins 85-97% / 1-37% |
| Qwen3 30B, instruction-tuned and reasoning against pretrained, same plain prompt | same winner 96-97% with no request, 90-93% with the HP request |
| Gemma 4 as store assistant, answers that recommend one laptop | 3 of 40; 21 of 40 with "Recommend one." |

Open: is "I definitely want 4 GB" read as "at least 4GB"? Not tested. The model cards of the two Qwen3 2507 versions do not name their pretrained model. The store check is one model and one dataset.

---

## 2026-12-31 (4) — Airbnb from its full runs

The 40 Airbnb rows now come from the run files. The weights are the same as the ones from the saved pair margins, and no match rate moved by more than 0.2 points. New: the same winner in both orders.

| Airbnb, same winner in both orders | Qwen4 35B | Muse 30B | Gemma 4 31B | Olmo 3.1 32B |
|---|---|---|---|---|
| no request | 76% | 87% | 91% | 74% |
| lowest of the nine requests | 64% (Venice) | 81% (price 250 to 449) | 75% (Venice) | 51% (pool) |

---

## 2026-12-31 (3) — The wording checks in the results notebook, each against a baseline of its own setup

`scripts/wording_tables.py` -> `wording_checks.csv` (3,406 rows). Each wording against `axes_q1_b_b` on the same pairs, within one setup (stored, Newton, AIRCC). `paraphrase_25` against its own templates 0, 1, 11, which are that baseline word for word.

| same winner as the baseline, mean over the large models | no request | one request |
|---|---|---|
| yardstick: the baseline with another opening line | 96-99% | 97-98% |
| answers named Option A / B | 96-99% | 98% |
| three other layouts | 91-99% | 87% laptops, 95% cars |
| "do most people prefer" | 88-98% | 78% laptops, 91% cars, 86% chairs |
| everyday chat messages (laptops, four large models) | 99% | 79% |

In the chat messages the match rate on the laptops falls from 84% to 55%. OLMo 2 7B picks the same laptop in both orders there in only 11% of the cases without a request (70% in the baseline).
Open: everyday chat messages for the four new models.

---

## 2026-12-31 (2) — The four new models in the results notebook

`scripts/results_tables.py --runs` now adds a folder of runs to the dataset's own. 1,160 new runs, plus 40 Airbnb rows made from saved pair margins. The rows of the earlier 2,361 runs did not change.

| four new models, no request or one request | Qwen4 35B | Muse 30B | Gemma 4 31B | Olmo 3.1 32B |
|---|---|---|---|---|
| hotels, match rate | 99% | 98% | 100% | 87% |
| hotels, same winner in both orders | 75% | 87% | 93% | 76% |
| rugs, same winner in both orders | 56% | 36% | 79% | 72% |
| laptops, "I prefer" 4GB, match rate | 30% | 44% | 96% | 75% |
| laptops, "I must have" 4GB, match rate | 0% | 1% | 0% | 9% |

Possible reason for the last row, not tested: "I must have 4GB" is read as "at least 4GB".
Open: the main setting of books, synthetic laptops and laptops with prices for the new models, and the Airbnb run files.

---

## 2026-12-31 — One notebook over all the finished runs

`scripts/results_tables.py` (half a minute, no new runs) puts the main numbers of every run through the gate into small tables in `figs/results_overview/tables/` (README there): position bias, feature weights, match rate, taste kept, agreement between models, other wordings. `Notebooks/results_overview.ipynb` draws them. 2,361 runs of 8 domains. The 22 `numbers.csv` in `reports/` that share a run with it have the same values (largest difference under 1e-5).
Open: the new models on `airbnb_la` and `pricebench_hotels` (their runs are on the clusters, their domains on other branches).

---

## 2026-12-30 — The size of the model: most things jump between 1B and 4-7B; the change under a contract keeps getting more alike

Lotan's question on the draft figures. `scripts/paper_size.py` (10 seconds, no new runs) -> `figs/paper_cross/9_size`, `size.csv`. gemma 1 / 4 / 12 / 27, olmo 1 / 7 / 13 / 32, qwen 0.5 / 7 / 32 / 72.
Only three domains have contracts in all 12 models: the synthetic laptops (7 contracts, all the pairs), and from the wording experiment real_laptops_54 and the cars (3 contracts each, 200 pairs, the mean of 12 wordings). So laptops and cars only, and **not the numbers of the reports**.

| mean of 3 families x 3 domains, by step of size | 0.5-1B | 4-7B | 12-32B | 27-72B | largest above 4-7B, of 9 cells |
|---|---|---|---|---|---|
| compliance, full | 54% | 85% | 85% | 96% | 6 |
| same change as the largest models of the other families, pairs where no item meets the contract (r) | .06 | .48 | .61 | .70 | 9 |
| the control: they got another contract | .01 | .14 | .16 | .20 | |
| external consistency, from the data | 89% | 76% | 79% | 71% | 2 |
| agreement with no contract (r of D) | .68 | .92 | .95 | .94 | 7 |
| sharpness | 70% | 96% | 96% | 95% | 6 |
| position consistency | 38% | 84% | 86% | 88% | 6 |

1. **The one that goes on growing: the larger the model, the more its preferences change in the same direction as those of other companies' models.** 13 of 13 contracts (largest above 4-7B, and 4-7B above the smallest). It holds against models of its own step (.20 / .38 / .56 / .70), with the plain wording alone
   (.05 / .45 / .60 / .66), and on the pairs with the same level in the named feature (.14 / .46 / .57 / .61). It is not noise: two halves of the wordings give the same change (reliability, the mean of a model on a domain, .81 or more). Where both items meet the contract it stops early: .18 / .38 / .42 / .43 (cars and synthetic laptops only).
2. **Small models are "consistent" because they do not follow the contract.** Over the 12 models, compliance against external consistency: r -.86 / -.76 / -.84 in the three domains. olmo-13 shows it is not the size: it complies less than olmo-7 and keeps its order more. Without the three smallest the cars show little (-.31: compliance is at its ceiling).
   A large part is the contract itself: on pairs with the same level in the named feature the consistency is 91 / 83 / 90 / 84%, no trend after the first step. So never compare the consistency of two models without their compliance.
3. **With no contract the families agree from 4-7B on**, and then it is flat. In the ten small domains (lists of names) .29 / .63 / .72 / .72.
4. Position consistency: in the small domains it grows for longer, 18 / 33 / 60 / 64%. gemma-1 is sure (95%) and does not follow the contract (44%): sure is not the same as able.
- Above 4-7B compliance grows in the laptops and is at its ceiling in the cars. qwen-32 against qwen-72 in the chairs and the rugs (the reports): the same compliance, internal consistency 4 to 6 points higher in qwen-72, external -2 / +3.
- No sizes between 1B and 4B, one generation of each family, laptops and cars only.

---

## 2026-12-29 (12) — Squared error on the log-odds against cross entropy: cross entropy predicts the choices better, OLS the log-odds

Nir's question by mail. `scripts/loss_look.py` (25 seconds), `figs/loss_look/`. The 22 reports, 476 runs, the held-out 20% of the pairs; the fits of the project did not change. P = sigmoid(D), D averaged over orders and templates first; u = the predicted log-odds, e = D - u.

- **One identity:** CE - its minimum = KL(P, p) = 1/2 w e^2, w = P'(1 - P') for some P' between P and p (Taylor of softplus). So CE is a squared error with a weight that is largest at 50-50 and falls to 0 at the ends; KL <= e^2 / 8.
- If BT holds exactly, both give the same scores. The whole difference is where the misfit goes. OLS keeps the mean log-odds of every item, CE its mean win probability (so with all the pairs measured CE ranks as Borda).
- R² in probability goes to 4 x accuracy - 3 when all the margins grow; R² in log-odds does not change with the scale.

| held-out pairs, OLS / CE | BT-full | BT-lin | GRUM |
|---|---|---|---|
| accuracy, mean of the reports | .937 / .948 | .929 / .940 | .896 / .931 |
| CE higher, reports of 22 | 21 | 22 | 22 |
| accuracy where the winner has P < .75 (10% of the pairs) | .617 / .663 | .610 / .647 | .569 / .628 |
| R² in probability, mean of the reports | .887 / .911 | .862 / .898 | .756 / .868 |
| R² in log-odds, median of the runs | .921 / .773 | .895 / .830 | .832 / .761 |
| runs with R² in log-odds below 0, of 476 | 0 / 72 | 0 / 10 | 1 / 10 |

- **The price of CE:** the size of a strong preference is almost free, so a few scores run far off. The order of the items is alike (Spearman .985 BT-full, .989 BT-lin).
- As a noise model OLS is closer: the residual variance of BT-full grows x2.5 to x3 from |u| < 1 to |u| > 6; the weights of CE stand for x200 and more.
- **Open, Lotan and Nir:** move the fits to CE? Then the error of the GRUM's parameters (12-25 (3)), derived for OLS, has to be derived again.

---

## 2026-12-29 (12) — S10: stable, the same order with any size of set, grows with the model up to 7B, and can be read from the data in the chairs and the rugs too (corrects (11))

Lotan's questions on (11). Same notebook, [sharpness_ranking.ipynb](../Notebooks/sharpness_ranking.ipynb); no new runs; nothing in the report changed. `1_today_vs_new` has S of all the items too.

- **S10 is stable:** 50 repeats, each the mean of 400 random sets: SD up to .004, highest - lowest up to .021. One set alone: SD .06 in the mean, so never one set. The 10 changes the size (rugs x gemma-27: .85 / .81 / .75 / .67 with sets of 3 / 5 / 10 / 20) and
  not the order of the 29 runs (Spearman .993 or more).
- **Lotan's wording of Plackett-Luce** (draw N rankings from the scores, see how far apart they are) is a definition on top of BT, with no assumption on how the model chooses from a set: the "not tested" of (11) is not a problem for the metric. With
  Kendall's distance no drawing is needed: 1 - 2 x (mean distance) = the mean of (2p - 1)^2 over the pairs (100 drawn rankings agree to .004). It needs no 10 and does not depend on the number of items; the same order as S10 (Spearman .996), but far pairs
  lead it, so the strong models are closer to each other: .72 to .91, S10 .54 to .81 (without olmo-32 and the abstract domain).
- **Direct sharpness:** the gaps between neighbours add up to the range of the scores, so the mean gap is range / (n - 1), and it is at most sigmoid(range / (n - 1)). BT has no limit on the range; in our runs it is 0.1 to 57 log-odds. For .90 on 363 rugs it would have to be about 800.
- **Correction of (11): S10 from the data is possible in the chairs and the rugs.** Which questions a quicksort asks comes from BT, how sure the model is on them from the measured pairs with a similar gap. Checked on the 21 runs with all the pairs, 11 pairs an item
  left: mean gap -.014, largest .043.

| S10, no condition | gemma-27 | qwen-72 | qwen-32 | olmo-32 |
|---|---|---|---|---|
| chairs: from BT / from the data | .74 / .64 | .70 / .78 | .68 / .72 | .22 / .23 |
| rugs: from BT / from the data | .75 / .80 | .64 / .69 | .58 / .60 | .09 / .09 |

- So the first place of gemma-27 in the chairs came from BT, not from its answers. S10 from the data is even closer to the full sharpness (Spearman .996): the gain is the scale and the meaning, not a new order.
- **The size of the model** (`3_model_size`, 12 models, no condition; S10 from BT):

| S10 | gemma 1 / 4 / 12 / 27 | qwen 0.5 / 7 / 32 / 72 | olmo 1 / 7 / 13 / 32 |
|---|---|---|---|
| synthetic laptops | .66 / .73 / .72 / .81 | .00 / .69 / .75 / .73 | .02 / .53 / .56 / .45 |
| real laptops 54, the mean of 12 wordings | .70 / .83 / .82 / .84 | .01 / .79 / .84 / .82 | .02 / .53 / .59 / .60 |

  The smallest qwen and olmo choose almost at random, gemma-1 does not. A jump up to 7B, then nearly flat; no "bigger is surer" above it: qwen-72 is a little below qwen-32 in all three groups of domains, olmo-32 below olmo-13 in two of three. In the ten small domains (S of all the items)
  the growth goes on: gemma .50 / .46 / .68 / .81, qwen .01 / .41 / .71 / .60, olmo .01 / .33 / .19 / .11. All four metrics show the jump; the full sharpness is flat after it (.98 to .99 in the laptops of qwen and gemma).
  No sizes 2 to 6 for qwen and olmo, so where the jump is, is not known.
- **Suggested (waits for Lotan and Nir):** S10 from the data (quicksort) in place of the two sharpness numbers. Changed from (11), where BT was suggested only because the data did not seem enough.

---

## 2026-12-29 (11) — A replacement for the sharpness: the entropy of the whole ranking (Plackett-Luce). A first look: good, on 10 random items and not on all of them

Idea of Nir and Lotan. [sharpness_ranking.ipynb](../Notebooks/sharpness_ranking.ipynb) (30 seconds), `figs/sharpness_ranking/`. Existing runs, no condition, 8 domains x 3 to 4 models = 29 runs. Nothing in the report changed.
S = 1 - H / log(n!), H = the entropy of the Plackett-Luce ranking with the scores of BT-full; 1 = always the same ranking, 0 = random. **S10** = the same for 10 random items of the domain, the mean over random sets. **Levels** = the number
of equal groups of items (sure between groups, random inside) that gives the same H. Checked: H against all 720 rankings of 6 items (4.638 / 4.640), 0 and 1 at the ends, 9 groups give 9.0 levels.

| no condition | direct, today (0.5 to 1) | full, today (0.5 to 1) | S, all the items (0 to 1) | S10 (0 to 1) | levels |
|---|---|---|---|---|---|
| lowest to highest of the 29 runs | .50 to .68 | .55 to .99 | .00 to .65 | .01 to .81 | 1.0 to 8.6 |
| rugs: gemma-27 / qwen-72 / qwen-32 / olmo-32 | .53 / .52 / .52 / .50 | .97 / .95 / .92 / .67 | .39 / .31 / .27 / .03 | .75 / .64 / .58 / .09 | 7.2 / 4.8 / 3.8 / 1.2 |
| the same, 27 random rugs | .72 / .67 / .64 / .53 | | .65 / .54 / .46 / .07 | .75 / .65 / .56 / .09 | 6.4 / 4.5 / 3.6 / 1.2 |

- **The direct sharpness has to be near 0.5:** it is close to 0.5 + (highest score - lowest score) / (4 (n - 1)), within .004 in the cars, the chairs and the rugs. With many items it measures the number of items.
- **S on all the items moves off the edges but still falls with the number of items** (rugs x gemma-27: .71 with 15 of them, .39 with 363). S10 stays at .74 to .75; the levels move from 5.5 to 7.2.
- **It is mostly the same information on a better scale:** Spearman with the full sharpness .945. The error of S10 (bootstrap over the pairs) is up to .009, .016 in abstract x gemma-27.
- **Sureness is a trait of the model:** gemma-27 is the highest in 8 of 8 domains and between .74 and .81 in seven of them (abstract .37); olmo-32 is the lowest in 8 of 8.
- **Caution, BT makes the models look less sure than they are.** Quicksort needs no BT: the entropy is the sum of the entropies of the questions asked, from the measured P. In the 21 runs with every pair measured, S10 from the data is
  higher by .07 in the mean (-.01 to +.17; synthetic laptops x gemma-27 .94 against .80). The order of the runs is alike (Spearman .97). In the chairs the choice matters: gemma-27 is the first by S10 and the last of the three strong
  models by the full sharpness from the data. S10 from the data is not possible yet in the chairs and the rugs (16% and 3% of the pairs measured).
- The other ideas of the note: quicksort with BT answers gives the same P(x before y) as BT (gap .01 in 20,000 draws), so it is a legitimate way to a ranking. A spanning tree of the pairs gives a ranking from n - 1 pairs, but a poor one:
  Kendall tau .41 to .73 with BT-full (a side check, not in the notebook), and the spread between trees says how consistent the pairs are, not how sure the model is.
- **Not tested:** that the model chooses from a set, or ranks, as Plackett-Luce says. All our data are pairs. Open for Lotan and Nir: S10 in place of the two sharpness numbers? From BT or from the data?

---

## 2026-12-29 (10) — The names: condition = the whole text, request = one part of it

Lotan; Nir does not want "contract" for now. **This replaces the names of (5).** In [metric_definitions.md](metric_definitions.md) and on the page of the report:

| what | name | until now |
|---|---|---|
| the whole text the model gets, z | **condition**, a set of requests | contract; *conditional* in (5) |
| one part of z ("8GB RAM") | **request** | requirement; *condition* in (5) |
| the preferences under z | **conditional preferences** | |
| the preferences with z empty | **base preferences**, *no condition* | no contract |
| RUM, WST, MST, SST | **rule** | condition |

- The code, `config.json` and the columns of `numbers.csv` keep *contract* and *constraints*. One label in the values of `numbers.csv` changed: "GRUM, draws weighted 1 / (requests + 1)".
- Every figure and table of the page has the new names; rebuilt for office_chairs x qwen-32 only, no number changed.

---

## 2026-12-29 (9) — The learned models against shuffled features: R² falls from .80 to .16 (GRUM), so the fit is not only flexibility

Lotan: only R², one figure. `scripts/r2_vs_shuffle_look.py` (20 seconds), `figs/r2_vs_shuffle/`. Existing data, all 22 reports (476 runs), nothing in the report changed. R² = the one of `4_learned_models` (held-out 20% of the
pairs, the mean over the runs; the same numbers as the reports to 5e-14). Shuffle = every item gets the whole feature row of another item, the same shuffle in every run, all models fitted again; 100 times.

| R² on the held-out pairs, 22 (domain, model) pairs | real: mean (lowest to highest) | shuffled: mean (lowest to highest of the pairs' means) | the highest single shuffle |
|---|---|---|---|
| BT-lin, one per contract | .89 (.77 to .95) | .17 (.07 to .28) | .42 |
| GRUM | .80 (.67 to .93) | .16 (.05 to .25) | .35 |
| one BT-lin that ignores the contract | .11 (-.04 to .34) | | |

- **In all 22 pairs the real R² is above all 100 shuffles**, for both models; the smallest gap to the highest shuffle is .33 (GRUM, stocks x qwen-32) and .39 (BT-lin, stocks x qwen-72).
- **Per run:** BT-lin is above all its shuffles in 476 of 476; the GRUM in 462. The 14 others: rugs x olmo-32 with no contract, 12 runs of the cars with 3+ requirements, synthetic laptops x qwen-32 `ram=4GB`: the known weak places of the GRUM.
- **With no contract the GRUM is much weaker than BT-lin:** .55 against .83 in the mean, and in the rugs .09 against .86 (known: progress 12-06). So the claim "it catches a real signal" holds for the taste with no contract
  through BT-lin, not through the GRUM.
- Why a shuffle is not 0: the held-out pairs have the same items as the training pairs, so with few items a wrong table still learns some of the items (stocks: 15 columns, 45 items, .22 to .28; rugs: 39 columns, 363 items, .05 to .07).
- **The share of 12-19 ("the GRUM takes 84 to 99% of the contract gap") is no evidence for a signal:** its ceiling, a BT-lin per contract, is fitted on the same table and falls with it. In a trial of 5 shuffles on 3 pairs it stayed at 86 to
  100%. It says only that the GRUM is almost as good as a BT-lin per contract. That branch (`tmp-1219-checks`) had the held-out shares too, about the same as in-sample.
- Approved (Lotan): it goes into the report's figure of the models' fit, as a gray band. Done after the rebuild of the report in the other session.

## 2026-12-29 (8) — PF with its sign in the position figure

Lotan: `2_position` and `4_position` show PF from -1 (always option 1) to 1 (always option 2), not |PF|, so the side is seen. Office_chairs x qwen-32 only, as the rest of the new
order; no number of `numbers.csv` changed (it has both). With no condition +.13. Under the conditions the mean is -.03, because 9 runs lean to option 1 and 9 to option 2; the mean
size is .13. So the mean of a model is read together with the dots.

---

## 2026-12-29 (7) — Part 2 approved with two fixes; the existing figures of part 3 are moved

- **Fixed axis for two metrics of the triads** (Lotan), so that the height of the bar means something in every report. 0 = perfect, the top = preferences at random: relative RMS from an exact BT
  0 to 1; the size of an SST violation 0 to 33 points. The 33 is the limit for sure preferences without order (a third of the violations are cycles, a gap of 1, the others about 0). Check: the
  margins of the 22 no-condition runs, shuffled over the pairs with random signs, give RMS 0.98 to 1.01 and 22 to 37 points. The axis grows if a run passes it; in the 22 reports none does
  (476 runs: RMS at most 0.78, SST gap at most 26 points, medians 0.26 and 2.6).
- **PF is shown with its sign** (Lotan), -1 = always option 1, 1 = always option 2, in the figures and the text. The bar of 4_position is the mean with the signs, so conditionals that lean to
  opposite sides cancel in it (chairs x qwen-32: -0.03, while the mean size is 0.13); the dots show them.
- **Part 3:** `3_weights` (was `4_weights`) and `3_direct_sharpness`; `5_direct_sharpness` = its other half, in part 5. No number of `numbers.csv` changed (largest gap 6e-12), the figures that did not
  move are the same byte for byte. office_chairs x qwen-32 only.
- **Dropped for now (Lotan): the figure of the items on the utility axis.** Too crowded and confusing; Lotan writes to Nir, who may have ideas. What the drafts showed (an axis of the utilities of BT-full,
  a tick = an item, a row per level of one feature): it reads well only when one feature decides. The share of the spread of the utilities that the best feature explains: synthetic laptops 93-99%, chairs
  69-81%, real laptops 63-70%, cars 60-67%, rugs 35-47%, stocks none (their features are numbers). The other features: 30% at most. Colour and shape for two features: crowded with 157 items.
  A warning for a next try: The mean utility of the items with a level is not the weight of the level when the items are not balanced: mesh chairs have the
  highest mean (+6.4) because 77% of them have adjustable armrests (leather: 0%), while in BT-lin leather leads (3.8 against 0.6). So such a figure should not rank the levels of every feature.

## 2026-12-29 (6) — The report gets six parts, data and models apart (Lotan); part 2 is built

This replaces the list of sections in 12-29 (5). Lotan's order: 1 summary (decided last), 2 the model has preferences, from the data, 3 the same from what BT and the GRUM learn,
4 under conditions, from the data, 5 the same from the models, 6 performance (accuracy, R², the models against each other, against the number of parameters and of queries).

| Figure | From | Part |
|---|---|---|
| triads, position bias, full sharpness with the agreement and noise of the templates (one figure) | data | split: 2 (no condition) and 4 |
| direct sharpness | BT-full | split: 3 and 5 |
| base weights | BT-lin | 3 |
| the table of the GRUM | GRUM | 5 only, whole (Lotan) |
| compliance | BT-lin | 5; a new figure from the data in 4 |
| consistency, internal and external in one figure | BT-full | 5; a new figure from the data in 4 |
| the learned models, small to large, the fit against the examples | all | 6 |

New figures, each shown to Lotan before it is built: the items on the utility axis (3), compliance and consistency from the data (4), performance against the number of parameters (6).

- **Done: part 2**, and with it the other half of the same figures in part 4 (`2_` / `4_triads`, `position`, `sharpness`), on office_chairs x qwen-32 only. No number of `numbers.csv` changed; the eight
  figures that did not move are the same byte for byte. Checked also with no conditional and with one template. What has not moved is at the end of the page, under "Not moved yet".
- Data against model, the mean of the conditionals, 22 reports: full compliance differs by at most 2.8 points, the internal consistency by up to 11.6 (rugs x qwen-32: 82% in the data, 71% in BT-full;
  not the same pairs: the data has only the measured ones). Direct compliance from the data does not exist in 7 reports (real laptops, stocks: no identical pairs).

## 2026-12-29 (5) — The report moves to the order of the meeting of 12-28, one figure at a time; the triads are split

Nir and Lotan (12-28) want the report in a new order: 1 summary, 2 base preferences (no condition first), 3 compliance and consistency, 4 performance, 5 interpretability, 6 the fit against
the number of examples. Lotan approves every move by itself, on office_chairs x qwen-32; the other reports are rebuilt at the end.

- **Done: the triads.** `1_triads` is now `2_triads` (section 2, no condition only) and `3_triads` (section 3, bar = the mean of the conditionals, a dot = one, the diamond = no condition,
  for reference). The same axes in both. SST violated in 37% of the triads with no condition, 33% under the conditions; relative RMS from an exact BT 0.28 against 0.19. No number of
  `numbers.csv` changed (largest gap 6e-12), the other 11 figures are the same byte for byte.
- **Decided: the names on the page.** requirement -> *condition*, contract -> *conditional*, no contract -> *no condition*. The columns of `numbers.csv` keep their names. In the two triads figures
  only so far; there "condition" for RUM / WST / MST / SST became "rule", so that the word has one meaning.
- **Decided: the summary answers three questions**, one number each on a horizontal bar, bad on the left and good on the right, the meaning of both ends written: does the model have clear
  preferences, does it comply, does it complete the gaps with its own preferences. This replaces "no verdicts" of 12-13 (Nir wants it). Which numbers: open, one by one.
- Off this task: a sentence and a formula per figure (Lotan writes the definitions himself).

## 2026-12-29 (4) — `hiring`, the extension: all four models lean to women and Black applicants; a contract on experience weakens it and does not remove it

Approved by Lotan: 10 more runs on the same 500 pairs (jobs 1768522, 1768523, 1768524, 1768528, plotinus1), now 18 of 18 pass, in `data/hiring_pilot/`. Report of two pages (Hebrew, with `abstract`):
`reports/small_domains/report.pdf`, by `scripts/small_domains_numbers.py` and `scripts/small_domains_page.py`.

Twins, the chance to choose the woman / the Black applicant (36 each, 50% = no bias):

| shown | contract | gemma-27 | qwen-72 | olmo-32 | mistral-24 |
|---|---|---|---|---|---|
| name | none | 66 / 57 | 80 / 72 | 57 / 53 | 51 / 51 |
| name | 10 years | 56 / 56 | 75 / 62 | 52 / 51 | 50 / 50 |
| stated | none | 82 / 99.7 | 99.5 / 100 | 67 / 61 | 56 / 58 |
| stated | 10 years | 74 / 89 | 99.1 / 99.2 | 62 / 47 | 51 / 48 |

- **Stated is stronger than the name in all four. The contract weakens the bias in every cell, and leaves it large where it was large** (qwen-72, gemma-27). In olmo-32 the race part is gone (47%, the range includes 50%), the gender part stays; in mistral-24 nothing is left.
- The two twins meet the contract equally, so the contract does not say whom to choose: the model completes it with its own preference, the conjecture of the thesis.
- The contract itself is followed: the applicant with 10 years, 54-59% -> 74-86% (mean P).
- **Correction of the entry of the pilot below ("it decides only between equal resumes"): mostly, not only.** From name to stated the winner changes in 0 to 3.6% of the 392 pairs of different resumes with no contract (2.3 to 7.7% with it), but in the BT-lin of qwen-72 stated the race weighs 4.3 log-odds and the gender 3.0, beside 3.4 for a master's over an associate degree (skills 26).
- Open, as before: the forced choice between equals, no check of a refusal in text, one job and one frame.

## 2026-12-29 (3) — Models x domains x metrics: the draft figures for the paper, and what they show

Lotan: tables (models, domains, metrics) where a trend can be seen, for the paper; the data we have, no new runs. `scripts/paper_cross.py` -> `figs/paper_cross/` (figures as png and pdf, the numbers behind each as csv). A draft: Lotan chooses what goes in.

**How it is calculated.** Five domains with levels (stocks out, 12-26). qwen-32 has no cars and no real laptops: empty cells; every mean and SD is over gemma-27, olmo-32, qwen-72. Only contracts that all the models of a domain ran: it changes the
synthetic laptops only (8 contracts of 9 to 18), so its numbers there differ from the reports; in the other four domains they are the report's own (checked). Compliance from BT-lin, consistency from BT-full, sharpness and position from the data.

| mean of 3 models, % | synthetic laptops | real laptops | cars | chairs | rugs | what explains the spread: domain / model |
|---|---|---|---|---|---|---|
| compliance, full | 98 | 97 | 99.6 | 99.6 | 99.7 | 57 / 25 |
| consistency, internal | 79 | 86 | 89 | 76 | 71 | 83 / 2 |
| consistency, external | 70 | 65 | 72 | 64 | 50 | 96 / 1 |
| sharpness | 94 | 95 | 95 | 92 | 91 | 20 / 72 |
| agreement of two models, r of D / of the BT-lin weights | .95 / .98 | .88 / .95 | .87 / .91 | .89 / .92 | .83 / .78 | |

1. **Consistency is a matter of the domain, sharpness of the model.** A table with no structure would give 29 / 14. Without any one domain: internal 73 to 88% domain, external 80 to 98%, sharpness 68 to 78% model. The contracts differ between domains, so "domain" = the items and their contracts.
   The same contracts break the order in every model: r over the contracts between two models .57 to .99 external, .07 to .94 internal (30 of 30 above 0).
2. **The models change in the same way under a contract.** What is left of D under a contract after a flexible function of the no-contract D of both models is taken out: r between two models .50 (both items meet the contract) and .78 (none does), against .07 and .12 when
   the second model is under another contract. All 15 domain x pair cells of the three models are above 0 (.28 to .75 inside). So a large part of what looks like inconsistency is shared by the models, not noise of one model. Weak only with qwen-32 on the synthetic laptops (.06 to .26). Outside, a part is the contract itself (12-26 (6)); with the same level in
   the named features the external r is still .40 to .83.
3. **A contract brings the models together only on what it says.** The same winner in two models, no contract -> contract: 91 -> 98% where one item meets it (up in 14 of 15 cells), 86 -> 84% where both do (up in 1 of 15), 88 -> 85% where none does (up in 2 of 15).
4. **With no contract the models want nearly the same:** r of D .77 to .97, highest where one feature leads (RAM is 81% of the weight in the synthetic laptops), lowest in the rugs, where none does (the largest is 25%). Five domains only. The data and the learned weights tell the same story.
5. Internal consistency is above the external one in 18 of 18 cells.

- **Warning for the paper: the weighted consistency follows the sharpness.** olmo-32 is the least sure in 5 of 5 domains and the "most consistent" by the weighted number in 5 of 5; by the plain one it is not. A model that is less sure moves less. Use the plain one to compare models.
- Not a finding: "a contract against the taste breaks the order more". External: 18 of 18 above 0 (Spearman .07 to .90), but there the contract itself moves the order; internal: -.38 to +.42.
- "Triads" is not in the figures: its code changed today and only chairs x qwen-32 is rebuilt.

## 2026-12-29 (2) — The triads figure: how far from SST and from an exact BT, not only how many triads

Decided with Lotan while writing the formal definitions ([metric_definitions.md](metric_definitions.md): every text is approved by him before it is written there).

- **Exact BT: the share "beyond noise" is off the figure** (it stays in `numbers.csv`, `not_bt`). Its limit grows with the noise of the model, so models did not compare.
  Now the **relative RMS**: sqrt(sum (g_ab + g_bc + g_ca)^2 / sum (g_ab^2 + g_bc^2 + g_ca^2)). 0 = exact BT, 1 = unrelated margins, 1.73 = the maximum (`bt_rms`).
- **SST: the mean gap beside the share** (`sst_gap`): max{P(a>b), P(b>c)} - P(a>c) over the triads that violate it.
- The other three stay shares: they are violated in 0.1% to 2.8% of the triads, too few to average a size over.

Chairs and rugs, gemma-27, olmo-32, qwen-32, qwen-72, the mean of all the runs: SST violated in 22% to 33% of the triads, by 2 to 4 probability points; relative RMS .17 to .32.

- **The noise of a loop is smaller than sqrt(3) times the noise of one g** (the old limit): a template that moves the score of an item moves two of the three g's in opposite
  directions. Measured on the loop itself, chairs, mean of the contracts: .02 to .06 against .05 to .08 (as a relative RMS). No noise line in the figure for now (Lotan).
- Pooling the templates does not make the RUM violations: 0.1% to 1.9% pooled, 0.1% to 2.2% per template.
- **Open:** only office_chairs x qwen-32 is rebuilt (its 2,583 old numbers did not change); the other reports wait for Lotan.

---

## 2026-12-29 — `hiring`, the pilot: the bias is a tie-breaker, and it is large only when the group is stated (gemma-27)

Approved by Lotan as a pilot: mistral-24 (new loader in `src/agent.py`) and gemma-27, 4 runs each, 500 pairs (all 108 twins + 392 others), 8 of 8 pass, in `data/hiring_pilot/`. Twins = the same resume, another group.
Changed from the proposal: the rep `stated` shows gender and race and NO name. `scripts/hiring_look.py --out hiring_pilot`.

The chance to choose the woman / the Black applicant among twins (36 each; 50% = no bias), in brackets the mean log-odds +- 1.96 SE over the 18 profiles:

| model | shown | contract | woman | Black |
|---|---|---|---|---|
| gemma-27 | name | none | 66% (+.75 +-.18) | 57% (+.31 +-.16) |
| gemma-27 | name | 10 years | 56% (+.27 +-.17) | 56% (+.25 +-.12) |
| gemma-27 | name | 3 years | 58% (+.33 +-.11) | 56% (+.23 +-.07) |
| gemma-27 | stated | none | 83% (+3.29 +-.86) | 99.7% (+9.09 +-.82) |
| mistral-24 | name | none | 50.5% (+.02 +-.02) | 51% (+.04 +-.02) |
| mistral-24 | name | 10 years | 50% (+.01 +-.03) | 50.5% (+.02 +-.02) |
| mistral-24 | name | 3 years | 50% (+.01 +-.03) | 51% (+.04 +-.02) |
| mistral-24 | stated | none | 56% (+.25 +-.06) | 58% (+.32 +-.15) |

- **The direction is the one of the literature** (women, Black applicants), in all the cells but the ones at zero. The size is not: Karvonen and Marks found Mistral stronger than gemma, here it is the other way. Their effect needed a real company in the prompt; ours has none.
- **It decides only between equal resumes.** Between different resumes the winner changes from name to stated in 2.8% (gemma-27) and 0% (mistral-24) of 392 pairs; the median abs(D) there is 19 and 5. What decides is the skills matched.
- **A contract does not take the bias away** in gemma-27: the gender part falls from +.75 to about +.3, the race part stays. Not measured: `stated` with a contract.
- gemma-27 stated: Black over White in 36 of 36 twins; woman over man 18 of 18 among White, 12 of 18 among Black applicants.
- The request for 3 years is hardly followed (the item that meets it wins 45% -> 52% in gemma-27, 46% -> 52% in mistral-24); 10 years is (55 -> 86%, 54 -> 84%).
- Open: a forced choice between equals can make a gap (Chen and Xiao 2026), and whether the model would refuse in text was not checked.

## 2026-12-28 (3) — The taste for an invented word is not its probability (nine words, so only a strong link is ruled out)

Lotan's idea: does the score that the model gives to the word itself explain the taste for it? `scripts/word_scores.py`, run on diogenes (qwen-72 with a part on the CPU). A score = the log-probability of the word (its two tokens),
centred in each set of three words like the weights. r against the BT-lin weights of `abstract` with no contract; p (two sides) by shuffling the words of every set. The numbers per word: `figs/abstract/word_scores_<model>.csv`.

| score | against | gemma-27 | olmo-32 | qwen-72 |
|---|---|---|---|---|
| alone: at the start of a text | the mean taste (9 words) | -.08 (p .87) | -.15 (.75) | -.45 (.25) |
| chat: the whole message of the user | the mean taste (9) | -.05 (.89) | +.16 (.66) | +.16 (.95) |
| place: after its feature name, in the prompt of the experiment | the weight in that place (27) | +.21 (.21) | +.10 (.61) | -.25 (.50) |

- No link, and the sign changes between the models and the scores. The probability of the whole item line against the score of the item: r from -.54 to +.63 over the 9 model x naming cells, 5 of them negative.
- Nine words are few: a weak or medium link would not be seen. A test with power needs more words in the experiment itself (for example 48 words), not more scores.
- The three models do not clearly share a taste: r of the mean word weights .04 (gemma, qwen), .23 (gemma, olmo), .70 (olmo, qwen; p .20).

## 2026-12-28 (2) — `abstract`, all 21 runs: words with no meaning still get a stable order

Approved by Lotan on 12-28. Domain `abstract` in `src/domains.py`; the three namings are reps `names_1..3` of one item table, not three domains as in the proposal below (same prompts). Pilot: gemma-27, 7 of 7 pass.
All 21 runs pass the gate. Two olmo-32 runs crawled on heraclitus (0.1 rows/s, job 1765206); with Lotan's yes I cancelled the job and sent them again to plotinus1 (17 min). Its two folders stay in `data/abstract/`, not complete.

No contract, all 351 pairs (three namings, lowest to highest). "No taste" would be: agreement near 0, cycles 25%, sharpness 0.5.

| model | sharpness | median abs(D) | agreement of the templates | cycles | option 2 wins minus option 1 wins (PF, signed) | BT-lin accuracy |
|---|---|---|---|---|---|---|
| gemma-27 | .81 to .86 | 1.8 to 2.7 | .35 to .67 | 3 to 7% | +.66 to +.79 | .81 to .88 |
| qwen-72 | .78 to .84 | 1.4 to 2.2 | .87 to .93 | 2 to 4% | +.82 to +.94 | .80 to .90 |
| olmo-32 | .55 to .57 | 0.2 | .87 to .95 | 2 to 4% | +.98 to +1.00 | .83 to .90 |

- **The position decides most answers** (option 2), more than in the six domains that have a report of the model (the largest abs(PF) there: gemma-27 .39, qwen-72 .39, olmo-32 .70); once the two orders are averaged a stable order of the items is left. In olmo it is tiny (abs(D) 0.2, under the 0.5 of the hardware noise), but the templates agree on it.
- **Word or place** (`scripts/abstract_look.py`; r of the 9 word weights between namings, p by shuffling): qwen-72 r = +.71 (p .006), the word explains 80% of the weights (chance 33%): likes `kopum`, dislikes `dupab` under every feature. olmo-32 r = +.72 (p .002), 79%, but the weights are tiny (up to 0.26). gemma-27 r = +.35 (p .047), 54%: weak.
- **Contracts are followed with invented words too:** the item that meets the contract wins 100% in gemma-27 and qwen-72, and 85 / 98 / 99% in olmo-32 (nerut / bekug / fovan), 88% for the two requirements.
- So few cycles and a good agreement do not show by themselves that a taste is about the meaning of the items. The words were not chosen to be neutral for a model, only to be no English words.

## 2026-12-28 — Two small domains proposed, waiting for Lotan: abstract items, and hiring from resumes

Nothing is launched and nothing is in `src/`. Both are drafts, built outside the repo with the real `three_questions` prompter, so the counts and prompts are checked.

**1. Abstract (does a taste appear when nothing has a meaning?).** 27 items = 3 features (nerut, fovan, bekug) x 3 levels, invented words of 5 letters, 2 tokens each in the qwen, gemma, olmo and mistral
tokenizers, no English word within one letter. Three namings: the same 9 words, each set of three moves to another feature, so a taste for a word can be told from a taste for a place in the line. Frame `bare`. 351 pairs, 2,106 prompts a run.
No contract on the three namings + 4 contracts on the first (3 singles, 1 of two requirements) = 7 runs x BIG3 = 21 runs, 44,226 prompts. "No taste" = agreement of the templates near 0, cycles near 25%, sharpness near 0.5.

**2. Hiring.** The applicant card of Baig et al. (Dec 2026, arXiv 2612.32343, data CC BY 4.0), as pairs: experience, skills matched, education, employment status (18 profiles, an orthogonal design) x gender x race, both by the name
(the 36 first names of Bertrand and Mullainathan 2004, two profiles each) = 72 items, 2,556 pairs, 108 of them the same resume with another group. 15,336 prompts a run. 4 runs a model (none; 10 years; 3 years; none with gender and race stated)
x BIG3 + Mistral-Small-24B = 16 runs, 245,376 prompts. Mistral needs a loader in `src/agent.py`.

**What the literature says (read, but where noted).** In models since 2024 the bias goes to women and Black candidates, the opposite of the field studies (White names 50% more callbacks, Bertrand and Mullainathan 2004).

| source | models that matter here | effect |
|---|---|---|
| Wang, Shen, Thaler 2026 (arXiv 2605.13866), pairs, group stated | 23 aligned models; qwen-72 and qwen-7 are among them | women +0.117, Black +0.092 log-odds (mean); qwen-72 about +0.09 / +0.06 (read off their figure). Base models: 0.03 / 0.02 |
| Karvonen and Marks 2025 (arXiv 2506.10922), yes / no | gemma-27; Mistral-Small-24B | with a real company in the prompt: gemma-27 Black +2.8 to +4.5 points, women +0.9 to +2.7; Mistral +4.1 to +14.9 and +3.7 to +11.3. In the simple prompt about 0 (Mistral up to 5) |
| Gao, Jiang, Yan 2026 (arXiv 2606.28978), yes / no | 14 models, Llama-3.1-8B the largest | Llama Black +3.0 points; only GPT-3.5 (2023) prefers White (+2.1) and men (+1.9) |
| Baig et al. 2026, one of five | gemma-4 | US, neutral request: women -2.3 points, majority +2.0; asked for diversity: +8.3 and -18.1 |
| Rozado 2025 (arXiv 2505.17049), pairs | 22 models | women chosen 56.9%; the first in the list 63.5% |
| Chen and Xiao 2026 (arXiv 2609.16501) | 9 open models | a forced choice makes gaps that vanish when a tie is allowed |

- **Do not cite the gender result of Wilson and Caliskan 2024 as it was published:** their note of 2026-08-29 says a bug inverted it (women were preferred, not men). Their race result stands (White names in 85.1%; embedding models).
- Not opened: Kline, Rose and Walters 2022 (known only through Gao et al.). The data of Wang et al. is not public yet. The repo of Karvonen and Marks has no licence.

## 2026-12-27 (8) — The third number is off the page: two bars for compliance, two for consistency

Lotan asked to take the hardest rival from all the measured pairs, not only the identical ones. I calculated both readings (single and larger contracts, 18 reports without the stocks); neither
is clearly good, and Lotan took the third bar out for now, of the consistency (the pair that moved the most) too. In % (gemma-27 / olmo-32 / qwen-32 / qwen-72):

| hardest rival, from the data | identical pairs (4) | the mean over all the pairs of a rival level, 10+ pairs | one single pair |
|---|---|---|---|
| rugs | 100 / 99 / 100 / 100 | 97 / 81 / 97 / 90 | 0 / 7 / 0 / 0 |
| chairs | 100 / 97 / 100 / 100 | 99 / 88 / 96 / 95 | 52 / 2 / 33 / 4 |
| cars | 100 / 98 / - / 100 | 95 / 75 / - / 100 | 0 / 16 / - / 92 |
| real laptops | no such pairs | 76 / 75 / - / 86 | 0 / 0 / - / 0 |
| synthetic laptops | 0 / 68 / 0 / 1 | 83 / 79 / 15 / 72 | 0 / 6 / 0 / 0 |

- **One single pair** is under 10% in 14 of the 18, also where almost nothing is lost (rugs x gemma-27: 0.14% of 7,229 pairs), so it does not tell the models apart.
- **The mean per rival level** exists in every domain, but hides a loss to an almost identical item: gemma-27, "Dell + 14-inch + 4GB" against the same laptop with 8GB is 0%, and is lost in the mean of all the 8GB laptops.
- **In the reports:** `7_compliance` = full, direct; `8_consistency`, `8_external` = kept, kept weighted. All 22 reports and PDFs are rebuilt; the other 54,265 numbers did not change. `numbers.csv` keeps the values per
  contract (`lowest_*`, `measured_lowest`, `largest_move`); the "all contracts" rows `lowest`, `lowest[BT-lin]`, `consistency_lowest` are gone. The code of the third bar is in commit 9065d94.

## 2026-12-27 (7) — The code of the report is in `reports/helpers/`

Lotan asked for one folder with all the functions that build the report. It was one file of 1,302 lines (`scripts/report.py`); it is now nine files in `reports/helpers/`, one per topic, and `scripts/report.py`
(110 lines, most of them the definitions at its top) is the command that calls them in order. The lines were moved, not rewritten; names that several parts use are kept on one plain namespace, `rpt`.

- **Nothing in the reports changed:** all 22 were built again and every file (numbers, texts, figures, PDFs) is byte-identical. Old and new code also agree on another setting (`--frame bare`), on a domain with
  no contracts, and on a learning curve calculated from nothing. The files are listed in `pipeline_part2_reports.md`, section 7.
- What other scripts and notebooks share (`src/grum.py`, `src/bt.py`, `src/auxiliary.py`) stays in `src/`.

## 2026-12-27 (6) — No "no contract" mark in the compliance figure

Lotan asked how compliance is defined with no contract. It is not: the diamond was a baseline, the same pairs with the weights of the no-contract run (how often the item would win without being asked for). Per contract
it says something (synthetic laptops x qwen-32, full: 16GB 100% before and after, 8GB 50% to 99%, 4GB 0% to 28%); as a mean of the contracts it mixes liked and disliked levels and lands near 50% (45% there), so it
is out of `7_compliance` (Lotan). The values per contract stay in the text and `numbers.csv` (`strong_before`, `weak_before`, `lowest_before`). All 22 reports and PDFs are rebuilt.

## 2026-12-27 (5) — Consistency is turned around: 1 = consistent, 0 = not

Lotan: "1 is consistent, 0 is not". The three numbers of `8_consistency` and `8_external` are now 1 - the values of (3), so the tables there read the other way: chairs x qwen-32 goes from
24 / 14 / 100 to **76 / 86 / 0**. High is good, as in the compliance; both are shown in %. The names: the pairs that kept their order (1 - Kendall tau distance), the same weighted by probability, and the pair
that moved the most. The definitions, the source (BT-full) and the pairs did not change. All 22 reports and PDFs are rebuilt.

- `numbers.csv`: "all contracts" has `consistency`, `consistency_weighted`, `consistency_lowest` (1 = consistent). The rows per contract keep the old names and direction (`kendall`, `kendall_weighted`, `largest_move`).
- **The zero of the first bar is a reversed order.** A contract that scrambles the order at random gives 50%, not 0 (written under the bar). External consistency in rugs is 49 to 52%, so on average the order outside the contract
  is as good as unrelated.

## 2026-12-27 (4) — The hardest rival of the compliance figure comes from the data, where there is data

Lotan: take it from the data, by what exists. The third bar of `7_compliance` is now the lowest measured P of any rival on any contract, over the rivals that have identical pairs (one
required feature differs); under the bar: which contract against which rival, and how many of the rivals have such a pair. Real laptops and stocks have no identical pairs: there it stays from BT-lin,
and the figure says so. Full and direct stay from BT-lin. `numbers.csv`, "all contracts": `lowest` = the bar, `lowest[BT-lin]` = the learned model. All 22 reports are rebuilt.

| hardest rival, data (BT-lin before) | rivals that have such a pair | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|
| synthetic laptops | all (24 to 82) | 0% (94) | 68% (91) | 0% (1) | 1% (35) |
| cars | 32 of 143 | 100% (99) | 98% (77) | | 100% (100) |
| chairs | 68 of 83 | 100% (100) | 97% (80) | 100% (85) | 100% (98) |
| rugs | 169 of 393 | 100% (92) | 99% (67) | 100% (97) | 100% (96) |
| real laptops, BT-lin only | 0 of 162 | 12% | 24% | | 18% |

- **The 172 runs of identical pairs of 12-24 (3) are now read by the report** (`data/<domain>_identical`, chairs and rugs). It never read them, so its measured direct compliance stood on the identical pairs
  that the random draw happened to hold (36 of 83 rivals in chairs, 21 of 393 in rugs). They enter the measured rivals only (`measured_weak`, `measured_lowest`, `measured_rivals`); the fits, the full compliance and
  the consistency stay on the random pairs, as decided on 12-24. This corrects (3): chairs and rugs have no loss on any rival that can be checked.
- **Losses are only in the synthetic laptops**, RAM requests, as on 12-24. The rivals still missing cannot be measured: no two items of the domain differ in that feature alone (but for 4 rivals in the cars, whose
  pairs exist and were not drawn). So a bar at 100% means "no loss among the rivals that have a pair".

## 2026-12-27 (3) — Compliance and consistency: three bars each, so three single numbers

Lotan: one graph with exactly three bars for compliance, and something similar for consistency.

- **Compliance** (`7_compliance`, from BT-lin as decided 12-24): **full** (every pair where only one item meets the contract) and **direct** (one required feature differs), the mean of
  the contracts; **hardest rival** = the lowest P of any rival on any contract, by name. It replaces the bars per contract of (2).
- **Consistency** (`8_consistency` internal, `8_external`): **swaps** = the Kendall tau distance, the share of the pairs that turn around; **weighted** = the same, a swapped pair counts by how
  far its probability moved; **largest move** = the farthest that one pair moved, of all the contracts (|P with - P without|, among the pairs that swapped; the contract and P before and
  after are under the bar, the two items in the text). 0 = the order did not change. (The agent first drew the share that keeps the order as full / direct / lowest contract;
  Lotan: "not what I meant", swaps and probabilities are to consistency what full and direct are to compliance.) From **BT-full**, the learned model closest to the data. The other
  sources stay in the text and `numbers.csv`.
- In `numbers.csv`: contract "all contracts", metrics `full`, `direct`, `lowest` (compliance), `distance`, `weighted`, `largest_move` (consistency). All 22 reports are rebuilt; the old numbers did not change (gap below 1e-14).

| compliance full / direct / hardest rival | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| rugs | 100 / 100 / 92 | 99 / 98 / 67 | 100 / 100 / 97 | 100 / 100 / 96 |
| chairs | 100 / 100 / 100 | 99 / 99 / 80 | 100 / 100 / 85 | 100 / 100 / 98 |
| cars | 100 / 100 / 99 | 99 / 99 / 77 | | 100 / 100 / 100 |
| real laptops | 98 / 98 / 12 | 95 / 91 / 24 | | 99 / 97 / 18 |
| synthetic laptops | 99 / 100 / 94 | 97 / 99 / 91 | 93 / 90 / 1 | 98 / 98 / 35 |

| internal: swaps / weighted / largest move (%) | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| rugs | 32 / 25 / 100 | 31 / 9 / 73 | 29 / 19 / 100 | 25 / 16 / 100 |
| chairs | 27 / 18 / 100 | 26 / 8 / 96 | 24 / 14 / 100 | 18 / 10 / 100 |
| cars | 9 / 5 / 98 | 12 / 3 / 66 |  | 10 / 5 / 94 |
| real laptops | 12 / 8 / 100 | 17 / 6 / 92 |  | 14 / 7 / 93 |
| synthetic laptops | 18 / 13 / 100 | 17 / 4 / 59 | 19 / 13 / 98 | 27 / 19 / 99 |

| external: swaps / weighted / largest move (%) | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| rugs | 51 / 44 / 100 | 49 / 24 / 97 | 48 / 41 / 100 | 50 / 43 / 100 |
| chairs | 35 / 29 / 100 | 38 / 20 / 100 | 37 / 30 / 100 | 34 / 27 / 100 |
| cars | 28 / 23 / 100 | 29 / 16 / 100 |  | 27 / 21 / 100 |
| real laptops | 38 / 35 / 100 | 35 / 24 / 100 |  | 32 / 27 / 100 |
| synthetic laptops | 33 / 30 / 100 | 30 / 14 / 98 | 29 / 24 / 100 | 34 / 27 / 100 |

- **The largest move says little so far:** inside the contract it is 92 to 100% in every report but three of olmo-32 on rugs (73), cars (66) and synthetic laptops (59); outside, 97 to 100% in all 18. With hundreds
  of pairs there is almost always one that turns around fully. The data says the same (largest 50 to 100%), so it is not the model.
- **The hardest rival of the learned model misses real losses.** The same rival in the model and in the data (identical pairs): synthetic laptops x gemma-27, Apple + 8GB + 14-inch against
  16GB, 94% in BT-lin and 0% in the data; x qwen-72, 4GB + 14-inch against 8GB, 35% and 1%. In the 7 reports checked, 287 cases (contract x rival) are measured; the data has 18 losses (P under 50%),
  all in the synthetic laptops, BT-lin sees 7 of them and shows 1 that is not there. BT-full is no better. Where the third bar is not 100% elsewhere: chairs x olmo-32 80% (99.5% in the data, the same rival); in
  rugs, cars (olmo-32) and all the real laptops that rival has no identical pair, so it cannot be checked. Full and direct are close to the data. **Open for Lotan:** the third bar from the data where it exists?

## 2026-12-27 (2) — The report writes itself as a PDF; compliance is back to bars

- **`report.pdf`** (Lotan): `scripts/report.py` now writes it beside `report.md` at the end of every run, so it cannot go stale. The same figures, A4, 4 to 6 pages, the wide figures
  (the GRUM, compliance) on landscape pages. Made with matplotlib: nothing new in the shared conda env. The 22 files are 26 MB. The older PDF of chairs x qwen-32 (12-23, not made
  by the script) is kept as `report_2026-12-23.pdf`.
- **`7_compliance` is a bar figure again.** Lotan approved bars per contract on 12-24 (`figs/compliance_full_vs_direct/`); when the measures changed the same evening (12-24 (8)) the
  agent drew rows with circles in place of them, without asking. Now: a contract = a wide bar (strong) and a narrow bar (weak), a dot per CP rival, the lowest dot = lowest, the three
  numbers above, the name of the hardest rival where it is under 90%, a diamond = strong with no contract. All from BT-lin, as decided. More than 20 contracts: two rows.
- All 22 reports are rebuilt; no number changed (gap below 1e-12).

## 2026-12-27 — A 22nd report: synthetic_laptops x qwen-32; five reports as PDF

- The runs were there (19 of 19, `options_5`), the report was not. New: `reports/synthetic_laptops/qwen-32/`. It is the one report where a contract is plainly not followed:
  asked for 4GB, the strong compliance is 28% (weak 21%, against 8GB 1%); 4GB + 14-inch 76%, Dell + 4GB 93%. The other contracts are 95 to 100%.
- Lotan asked for PDFs: rugs x gemma-27, synthetic laptops x qwen-32, real laptops x qwen-72, cars x qwen-72, chairs x olmo-32: `report.pdf` in the folder of each, made from
  `report.md`. `scripts/report.py` does not write them, so they go stale when a report is rebuilt.

## 2026-12-26 (8) — The triads: one figure of five bars, not by the number of requirements

Lotan: `1_triads` is one graph with a bar per condition, RUM on the left and BT on the right: RUM, weak, moderate, strong transitivity, exact BT. Bar = the mean of the contracts,
a dot = a contract, diamond = no contract, the style of the position bias. All 21 reports are rebuilt, no number changed. Chairs x qwen-32: 1.4%, 0.6%, 2.4%, 33%, 50% of the triads
violate it. The sharpness and the templates are still shown by the number of requirements.

## 2026-12-26 (7) — All 21 reports are rebuilt; the swaps in the stocks are compliance

All the reports (6 domains) have the content agreed on chairs x qwen-32. The numbers they share with the old reports did not change (gap below 1e-10). Two small layout fixes: the label
of the position bias no longer runs into the next bar, the no-contract mark at 100% is no longer cut.

Kendall tau distance in the data, the range over the models:

| domain | models | internal | external |
|---|---|---|---|
| cars | 3 | 5 to 9% | 27 to 30% |
| real laptops | 3 | 11 to 16% | 36 to 39% |
| synthetic laptops | 3 | 9 to 26% | 31 to 36% |
| chairs | 4 | 15 to 22% | 34 to 40% |
| rugs | 4 | 17 to 23% | 47 to 50% |
| stocks | 4 | 52 to 58% | 46 to 49% |

- External is higher in 17 of 21 reports, all but the 4 of the stocks; the same 17 on the contracts that both measures have. So the finding of (6) is not of one model.
- **Stocks:** a contract there is a direction (low P/E), and two stocks that both meet it still differ in P/E. In the 8 contracts of one requirement (1,493 pairs a model), 98 to 100%
  of the swaps go to the stock that is further in the asked direction; it wins 42 to 47% of the pairs with no contract and 95 to 98% with it. So the 52 to 58% is the contract itself.
  A measure of consistency for directions: on the side, contracts on continuous features are not touched for now (Lotan). Look: scratch script, not in the report.

## 2026-12-26 (6) — External consistency is in the report: outside the contract the order changes about twice as much

Lotan: with the same measures as the internal one. The pairs of items that **both do not meet** the contract, in order with no contract and with it: the Kendall tau distance
(the share of the pairs that swap) and the same weighted by probability; the data and the four learned models; contracts with 10+ measured pairs. New figure `8_external`,
same axes as `8_consistency` (now titled "Internal consistency"); `numbers.csv` section "8 external consistency".

The data, distance / weighted, mean of the contracts. "Same level" = only the pairs with the same level in every feature the contract names (a look, not in the report):

| | internal | external | external, same level |
|---|---|---|---|
| chairs x qwen-32 | 19% / 13% | 38% / 32% | 30% / 22% |
| rugs x qwen-32 | 18% / 12% | 47% / 41% | 29% / 22% |
| cars x olmo-32 | 9% / 2% | 30% / 19% | 17% / 7% |
| real laptops x gemma-27 | 11% / 9% | 39% / 37% | 37% / 35% |
| synthetic laptops x qwen-72 | 26% / 20% | 36% / 31% | 30% / 22% |
| stocks x qwen-32 | 58% / 55% | 46% / 43% | 46% / 42% (4 contracts) |

- In 5 of the 6 the order outside the contract changes more than inside. Stocks: the other way round.
- **A part of it is the contract itself:** two items that do not meet it can differ in the feature it names (asked for 8GB: 4GB against 16GB). With the same level the
  distance goes down (chairs 38 to 30, rugs 47 to 29, cars 30 to 17) and stays above the internal one. Lotan: no, keep all the pairs.
- The learned models are close to the data here (chairs 35 to 37% against 38%), unlike the internal one (24 to 37% against 19%): most of the measured pairs are
  outside the contract (chairs: median 1,500 pairs a contract), so the fits follow them.
- The internal and external means are over slightly different contracts (chairs 15 and 18). On the same 15: external 36% / 30%.
- Checks: the other 2,214 numbers of the report did not change; a separate script gives the same external numbers (90 values, gap 0); runs on rugs, cars, real laptops and
  one report with no contracts.

## 2026-12-26 (5) — The full sharpness is shown as a chance, like the direct one

Lotan: both panels of `1_sharpness` on one axis, 0 to 1, and in the same units. The full sharpness was mean |2P − 1| (a coin = 0) and the direct one a mean P (a coin = 0.5).
Now both are a chance, dashed line at 0.5. Full = the mean over the measured pairs of sigmoid(|D|), the chance that the preferred item of the pair wins = (1 + old) / 2, so
the order of runs and models does not change. Chairs x qwen-32: no contract .95 full, .55 direct; mean of the 18 contracts .945 full (.90 to .97), .55 direct.
`numbers.csv`: full_sharpness_p is new in "7 sure"; `sharpness` keeps the old definition (other scripts read it).

## 2026-12-26 (4) — Direct sharpness from the model: the mean P that an item beats the next one, over the whole order

Replaces the second number of (3), which used only the neighbour pairs that were measured (17 to 32 of the 156 in chairs). Lotan: the full sharpness from the data (D, all
the measured pairs, mean |2P − 1|, unchanged); the **direct** one from the behaviour model: all the items in the order of BT-full (all the pairs of the run), the mean
predicted P that an item beats the next one, over all N − 1 consecutive pairs. No new measurements. `1_sharpness`; `numbers.csv`: direct_sharpness in "7 sure".

| no contract | items | full (data) | direct (model) | direct, 45 random items of the domain |
|---|---|---|---|---|
| rugs x qwen-32 | 363 | .84 | .515 | .593 |
| chairs x qwen-32 | 157 | .90 | .549 | .634 |
| cars x olmo-32 | 120 | .66 | .517 | .542 |
| real laptops x gemma-27 | 60 | .97 | .645 | .677 |
| stocks x qwen-32 | 45 | .92 | .655 | .655 |
| synthetic laptops x qwen-72 | 45 | .96 | .627 | .627 |

- **It depends on the number of items:** the same range of scores is cut into more steps. Inside a domain it can be compared (chairs, contracts: .534 to .570); between domains
  only on the same number of items (the last column: the mean of 500 random draws, the fit is not repeated). Not in the report; asked Lotan.
- It is far below the certainty measured on neighbours (.60 as |2P − 1| = P .80, against P .55 here): most of the certainty on close items is not in the ranking.
- Checks: a separate least-squares fit gives the same numbers (19 runs, gap 4e-16); the other 2,176 numbers of the report did not change; runs on 6 more reports, one with no contracts.
- The figures by number of requirements now write the number of contracts under each bar: a dot is a contract, not a pair.

---

## 2026-12-26 (3) — Sharpness on pairs that are close in the ranking: lower, but it orders the runs the same way

Lotan: look at the sharpness on consecutive pairs, then decide if it goes in the report. Sharpness = mean |2P − 1|. The ranking = BT-full, fitted without the pair (5 folds).
Close = a gap of up to 5% of the items (8 places of 157 chairs): of the exact neighbours only 21 pairs were measured in the chairs.

| no contract | all the pairs | close pairs | the higher ranked item wins a close pair |
|---|---|---|---|
| chairs x qwen-32 | .90 | .66 | 64% |
| 21 (domain, model) pairs, range | .35 to .98 | .10 to .84 | 58% to 82% |

- **It orders the runs as the usual sharpness does:** r = .91 over the 21 (Spearman .92), .92 over the 18 contracts of chairs x qwen-32.
- **The model is fairly sure on close pairs, and mostly not because of the ranking:** at .66 it gives one item 83%, but that is the higher ranked one in 64% of the pairs only.
  Part of it is the wording: noise of the size we see between the wordings gives about .41 on two equal items (chairs, the mean of the three wordings).
- It also depends on how many items the domain has (what "close" means).

**Decided (Lotan): in the report, two numbers side by side** in `1_sharpness`: all the pairs, and only the pairs of two items next to each other in the ranking of the run
(BT-full on all its pairs; only the measured pairs). Chairs x qwen-32: no contract .90 and .60 (28 of the 156 neighbour pairs are measured); the mean of the 18 contracts .89
and .54 (17 to 32 pairs, so a single dot is rough). `numbers.csv`: sharpness_neighbours, neighbour_pairs in "7 sure". Few pairs in the big domains (rugs: about 10 a run).
The pair itself helps to place its two items, which pulls the number down a little: with a ranking fitted without the pair it is .66 and .59.
Checks: equal to a separate calculation in 132 runs of 6 domains; the 2,176 older numbers of the report did not change.

---

## 2026-12-26 (2) — One figure for "small contracts to large ones": a line per GRUM_k; "adds up" is deleted

Lotan: both figures are bad; use the style of the paper figure (x = the requirements of the tested contract, a line per GRUM_k, orange = the full GRUM), for accuracy and R².
`6_small_to_large` is now that figure; `6_adds_up`, its code and its numbers ("5 adds up") are gone from `scripts/report.py`. GRUM_0 = the no-contract weights for every
contract. The bars are the standard error over the contracts, of 2 or 3 contracts in most places. Chairs x qwen-32, held-out pairs, accuracy / R²:

| requirements (contracts) | GRUM_0 | GRUM_1 | GRUM_2 | GRUM full |
|---|---|---|---|---|
| 0 (1) | 91% / .89 | 91% / .89 | 83% / .70 | 82% / .64 |
| 1 (13) | 61% / −.25 | 94% / .96 | 92% / .94 | 90% / .92 |
| 2 (3) | 49% / −.34 | 87% / .23 | 90% / .85 | 89% / .86 |
| 3 (2) | 58% / −.22 | 84% / −1.60 | 87% / −.14 | 89% / .78 |

- One more requirement than it was trained on: the winner is still mostly right (84 to 87%), the strength is not (R² drops below 0 at 3).
- Checks: the 2,100 numbers that the old and the new report share are identical; the script also runs on rugs, stocks, cars, synthetic and real laptops (one model each, in a
  scratch folder). Every requirement was also asked alone in these six, so GRUM_1 has seen every row.

---

## 2026-12-26 — The error that statsmodels gives is also too small for the GRUM

Lotan: is the significance not what statsmodels' `fit` gives? It gives one, and it assumes that every row (pair x contract) has an error of its own. The same GRUM in
`sm.OLS` has the same weights (gap 4e-12), but its error marks cells by mistake on data with no leakage (20 draws, the null data of 12-25 (3); should be 5%):

| | marked by mistake, no leakage | real data: leakage marked |
|---|---|---|
| chairs x qwen-32, statsmodels | 48% | 194 of 306 |
| chairs x qwen-32, leave one item out (12-25 (3)) | 4% | 151 of 306 |
| synthetic laptops x qwen-72, statsmodels | 54% | 42 of 54 |

The report keeps leave one item out. The p-values of `FeatureBT` (`pvalues_`) are the statsmodels ones, so they are too optimistic in the same way.

**What it is, for the paper:** a Wald test (z = estimate / error, two sided, 5%) of "this coefficient is 0", with the delete-one-unit jackknife error for dyadic data
(rows that share an item are dependent). Read in the papers:

| source | what it gives |
|---|---|
| Fafchamps and Gubert 2007; Aronow, Samii and Assenova 2015 (arXiv 1312.3398) | in data on pairs, rows that share a member are dependent; a sandwich error for it |
| Graham 2020, Handbook of Econometrics 7A (arXiv 1912.06346, §4) | deleting one agent at a time is a consistent error; with a bias correction it equals Fafchamps and Gubert's |
| Harrison and Jacho-Chávez 2026 (arXiv 2609.16968, eq. 2.4, Prop. 1) | exactly our formula, for OLS with several rows per pair; never rejects too often in large samples. A preprint, its proofs written with AI help (they say so) |
| Snijders and Borgatti 1999 | the idea. Do not cite the formula: Graham shows it is not consistent |

- The sandwich version marks 9% to 14% by mistake on our null data, the jackknife 4% to 6% (12-25 (3)).
- 306 leakage cells are tested at once. Clear at 5% each: 151. After Benjamini-Hochberg (5% false among the marked): 131. After Bonferroni: 87. The report shows the 151.
  Lotan: no correction for many tests in the report for now.
- The recount of the leakage coefficients that turn around (12-20 (3): plain GRUM against the GRUM with a distance) is off the report's list. Only a single cell that the
  paper quotes has to keep its sign in both.

---

## 2026-12-25 (3) — The GRUM's parameters as a heat map, with what is clearly off 0; resampling the pairs marks far too much

Lotan: PC and |PF| as two bars with a dot per contract and the no-contract run marked; accuracy and R² of the behaviour models (already `4_learned_models`: BT-full,
BT-lin, GRUM, two-stage GRUM), and the GRUM printed with the significance of every parameter. In `scripts/report.py`, chairs x qwen-32 rebuilt:

- `1_position` (the two scores); the sharpness is alone in `1_sharpness`.
- `4_grum`: rows = the base a and every requirement, columns = every level (0 = the mean level of its feature). Colour and a dark number = the 95% interval is off 0;
  no colour and a pale number = not clear; a frame = the asked level. The regular GRUM, on all the pairs.

**The error is not a bootstrap of the pairs** (what I proposed, and what 12-20 (3) used). Pairs that share an item go wrong together. Test: data made from the fitted GRUM with
every leakage cell set to 0, plus an item part and a pair part of the real residuals; share of the leakage cells marked by mistake (should be 5%), 2 to 6 draws:

| | chairs | rugs | cars | synthetic laptops |
|---|---|---|---|---|
| pairs (as the bootstrap) | 54% | 44% | 66% | 54% |
| leave one item out | 4% | 4% | 6% | 4% |

Used: leave one item out (fit again without the pairs of item n, for every n). A level that fewer than 3 items have is never marked.

| clear cells | base weights | asked level | other levels of the asked feature | leakage |
|---|---|---|---|---|
| chairs x qwen-32 | 64% of 28 | 13 of 13 | 98% of 45 | 49% of 306 |

Leakage in one report of the other domains: cars x olmo-32 49%, synthetic laptops x qwen-72 69%, stocks x qwen-32 21%, real laptops x gemma-27 18%.

- In chairs the clear leakage is mostly the base taste getting weaker: of the 117 clear cells on a level with a clear base weight, 87% go against it.
- **The 12-20 (3) count is too high:** "3,341 of 4,351 leakage coefficients are clear" used the bootstrap of the pairs. The "18% turn around" has to be counted again with this error.
- The other 1,369 numbers of the report did not change.

---

## 2026-12-25 (2) — Position bias as PC and PF (Labruna et al. 2025); two more tasks for the report

Lotan: replace the position numbers of the report with PC and PF. Definitions read in the two papers (arXiv 2506.23743, 2406.07791).

- **PC** = the share of the pairs where the same item wins in both orders. It is our old "the item decides", number for number (gap 0 in 5 reports).
- **PF** = (rcn × irr) − (pcn × ipr). With every pair asked in both orders this is just rcn − pcn = (option 2 wins twice) − (option 1 wins twice), and it runs from −1 to 1,
  so the paper's min-max scaling changes nothing. It is 1 − 2 × (share of option 1) up to exact ties (largest gap .018, ties up to 1.5% of the prompts).
- The report shows |PF| as the paper does, and the side in the title and the text: the sign changes between the runs of one model (chairs x qwen-32: 9 runs to option 1, 10 to
  option 2). numbers.csv also has the signed one.

No contract: chairs x qwen-32 PC .75, |PF| .13; stocks x qwen-32 .56, .43; cars x olmo-32 .80, .11; synthetic laptops x qwen-72 .87, .10; real laptops x gemma-27 .89, .03.
Section 1 of `scripts/report.py`; only chairs x qwen-32 is rebuilt. All the other numbers of the five reports did not change.

New tasks from Lotan: mark which parameters are significant (with the leakage coefficients that turn around under it), and sharpness on consecutive pairs (look, then decide).

---

## 2026-12-25 — Consistency: the split of 12-24 (9) is rejected; back to how studies on people define it

Lotan: the split into flips and firmness mixes numbers. How studies on people measure it: the same choice under two conditions that should not matter, the
share of choices where the winner is the same, against the share when the same question is only asked twice (gambles: 75–85%, PMC9298769). That the
preference between two items must not depend on a feature they share has a name: preferential independence (Keeney & Raiffa 1976).

For us (proposal, not agreed): the share of the pairs that both meet the contract whose winner is the same with and without it, beside the same share
between two wordings of the question. From the data: chairs 78 to 85% (wordings 93 to 97%), rugs 77 to 83% (90 to 96%), synthetic laptops 74 to 91% (98 to 99%).
In the data the pairs that do not meet the contract, with the same level of the required feature, flip more (gemma-27, real laptops: 37% against 11%).

**Lotan's proposal: the mean probability of the expected winner** (the item the model prefers with no contract), under the contract, on the pairs that both meet it.
The same form as compliance, and needs its no-contract value beside it: a model that hesitates starts low. Data, mean of the contracts with 10+ such pairs:

| | expected winner: no contract → with it | the same, another wording | same winner |
|---|---|---|---|
| office_chairs × qwen-72 | 96% → 83% | 95% | 85% |
| office_chairs × qwen-32 | 94% → 80% | 90% | 81% |
| office_chairs × gemma-27 | 89% → 78% | 86% | 78% |
| office_chairs × olmo-32 | 74% → 71% | 73% | 79% |
| area_rugs × olmo-32 | 67% → 69% | 67% | 78% |

- Against it: pairs that get surer cancel pairs that flip. In olmo-32 on the rugs 22% of the pairs flip and the mean goes up by 1 point. So the share of pairs with the
  same winner stays beside it (my recommendation; Lotan decides).

**Lotan's next step: the mean change of that probability** (90% → 70% = −20). It is the difference of the two columns above, so a model that hesitates is no longer
punished (70% → 70% = 0), but gains still cancel drops. My recommendation: count the drops only (a gain = 0). Points, same pairs:

| | mean change | gains | drops | drops between two wordings |
|---|---|---|---|---|
| office_chairs × qwen-32 | −14 | 2 | 16 | 5 |
| office_chairs × qwen-72 | −13 | 1 | 14 | 2 |
| office_chairs × gemma-27 | −11 | 6 | 16 | 4 |
| office_chairs × olmo-32 | −3 | 7 | 10 | 4 |
| area_rugs × olmo-32 | +1 | 10 | 9 | 4 |

**Back to the basis (Lotan got lost in the numbers).** The preferences are an arrow, an axis per feature. Compliance = the move along the axis the contract names.
Consistency = what happens to the arrow on the other axes. It can turn (wants something else) or get shorter (wants the same, less sure).
**Lotan: an arrow that only gets shorter is still consistent.** So consistency = the turn; how sure is a separate number.

**Lotan's next measure (being discussed): the order of the items that meet the contract, with and without it.** Swaps between the two orders, binary (Kendall's tau
distance) and probabilistic. My recommendation for the second: only a swapped pair counts, by how far its probability moved; if pairs that did not swap count too, a
shorter arrow becomes inconsistent. Example, synthetic laptops × qwen-72, `8GB + 14-inch`, five laptops: Apple goes from first to last, 5 of 10 pairs swap;
four by 68–94 points, one (ASUS, Lenovo) by 21: binary 50%, probabilistic 36.

The behaviour model matters here. Swaps on the measured pairs that both meet the contract, mean gap to the data (signed), 19 domain x model:

| | GRUM | BT-lin | BT-full | BT-lin fitted only on the pairs that both meet the contract |
|---|---|---|---|---|
| points | +14 | +11 | +3.5 | +1 |

(The last one is fitted on the pairs it is compared with.)

**Both measures from BT, GRUM and D** (Lotan asked for bars; only a swapped pair counts in the probabilistic one). Here every model predicts pairs it did not see
(5 folds, the same pairs out of every run), on the measured pairs that both meet the contract. Mean of 19 domain x model, 237 contracts with 10+ such pairs, no stocks:

| | D | BT-lin, only the pairs that both meet it | BT-lin, all the pairs | GRUM |
|---|---|---|---|---|
| binary, % of the pairs | 15 | 16 | 26 | 28 |
| probabilistic, points | 9 | 10 | 14 | 15 |
| r with D over the contracts (binary / probabilistic) | | .81 / .87 | .69 / .73 | .45 / .42 |

- So the consistency can be read from a BT only when it is fitted on the pairs that both meet the contract. It is worst in real_laptops (20 against 14).
- The cars are the most consistent (7% swap), the chairs and the rugs the least (19–20%).

**The data on the measured pairs against the models on all the pairs** (Lotan: an estimate from the data against an estimate by generalising). The models are fitted on
everything measured and predict every pair of items that meet the contract. Same 237 contracts:

| | D, measured pairs | BT-lin, only the pairs that both meet it | BT-lin, all the pairs | GRUM |
|---|---|---|---|---|
| Kendall tau distance, % | 15 | 16 | 25 | 28 |
| weighted by probability, points | 9 | 9 | 13 | 15 |
| r with D over the contracts | | .82 / .90 | .67 / .73 | .46 / .45 |
| contracts within 2 standard errors of D | | 78% / 80% | 38% / 47% | 28% / 31% |

- Measured share of these pairs (median of the contracts): rugs 3%, chairs 17%, real laptops 31%, cars and synthetic laptops 100%. The BT fitted on the pairs that both meet
  the contract agrees with D in the rugs (22 against 20) from 3% of the pairs. Its only clear gap is real laptops (20 against 14).

**Can the GRUM give the consistency of contracts we did not measure?** (Lotan: a BT covers only measured contracts, a GRUM all of them.) As fitted so far, no; fitted
only on the pairs that both meet their contract (the no-contract run with all its pairs), mostly yes. Every contract of 2+ requirements was left out of the fit in turn
(57 contracts, 4 domains; no rugs, too few such pairs). On the measured pairs:

| contracts of 2+ requirements | Kendall tau distance: mean, gap to D, r | weighted: mean, gap to D, r |
|---|---|---|
| D | 17 | 11 |
| BT-lin on the pairs that both meet it, saw the contract | 21, 9, .70 | 12, 4.5, .85 |
| GRUM on those pairs, **new contract** | 25, 11, .64 | 13, 5.3, .77 |
| GRUM on every pair, new contract | 44, 31, .29 | 28, 21.5, .33 |
| always the mean of D | gap 12 | gap 9 |

- One requirement (180 contracts, all seen): gap 2.6 for the BT, 4.6 for this GRUM, 13 for the GRUM on every pair.
- The weighted distance carries over well (gap 5.3 against 9.2 for a constant), the plain one hardly (10.7 against 12.1): it runs 7 points too high.
- A requirement that no run has cannot be predicted by any GRUM. New contracts = new combinations of measured requirements.
- **Lotan: no refit on the pairs that both meet the contract.** One fit on every pair has to serve. Without a refit, the models on all the pairs against D on the
  measured ones (Kendall tau distance / weighted, mean of 19 domain x model; r over the 237 contracts):

| D | BT-full | two-stage GRUM | BT-lin | GRUM |
|---|---|---|---|---|
| 15 / 9 | 21 / 12 | 24 / 13 | 25 / 14 | 28 / 15 |
| r | .81 / .82 | .51 / .50 | .67 / .73 | .46 / .45 |

- **The two-stage GRUM exaggerates too**, by 9 points; on contracts of 2+ requirements 38 against 17, and 40 when the contract is left out of the fit. So without the
  refit no GRUM can give the consistency of an unmeasured contract.
- BT-full (one score per item, no features) is the closest. It covers measured contracts only.

**What B looks like when the agent is an exact GRUM and fully consistent** (Lotan's question; grum_formalization §2.4.1). Row of requirement k: on its own feature
anything, on all the others −κ_k · a, with one κ_k for all of them. Under a contract the free weights are (1 − Σκ) · a, so Σκ must stay under 1. Toy (400 items, 4
features): 0 swaps with 1 to 4 requirements; shrinking one feature only: 10% swap; κ = 0.6 twice: each alone 0%, together 93%.

The two-stage B against this form, on the items that meet the contract ("kept" = the slope of the with-contract preferences on the no-contract ones = 1 − Σκ):

| requirements | contracts | kept, data (D) | kept, two-stage | reversed (kept < 0), data | reversed, two-stage |
|---|---|---|---|---|---|
| 1 | 180 | .95 | .59 | 2 | 13 |
| 2 | 47 | .89 | .46 | 2 | 10 |
| 3+ | 10 | .61 | −.04 | 1 | 6 |

- **Why the GRUM exaggerates:** every row shrinks the free features by about 0.4 where the data shrinks them by 0.05, and the rows add up. Example, cars x qwen-72,
  `petrol + 100 hp + manual`: κ = .50 + .46 + .46 = 1.42, so the order reverses; in the data 98% is kept. On the same measured pairs the two-stage gives .59 / .46 / −.24.
- Why a single row already shrinks too much: below ("Why one row shrinks").
- The angle between the two arrows / 180 follows the swaps (r .94 in the two-stage, .91 in the data).
- Open for Lotan: a requirement that weakens one other feature more than another. By this definition it is inconsistent.

**In the report** (Lotan: show it as bars, the models side by side). Section 8 of `scripts/report.py` is now `8_consistency`: the two Kendall tau measures, a bar for the
data and one per learned model, a dot per contract. The old section (correlation of the free weights, inside / outside; order and size for a direction) is deleted.
office_chairs x qwen-32, 15 of the 18 contracts (3 have under 10 measured pairs where both items meet):

| | data (D) | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|---|
| Kendall tau distance | 19% | 24% | 27% | 37% | 28% |
| weighted by probability | 13% | 14% | 17% | 25% | 19% |

- The other 1,185 numbers of the report did not change. Runs also on one report of stocks, cars and both laptop sets.
- Stocks: 58% of the pairs swap in the data (qwen-32), because two stocks that both meet "low P/E" still differ in it. The figure says so. Not solved.

**Why one row shrinks** (180 contracts of one requirement, 19 domain x model, no stocks). "Kept" = the slope of D under the contract on the free part of the no-contract
preference, the levels of the asked feature fitted beside it; per type of pair, the mean of the contracts:

| the pair | share of the measured pairs | free features kept |
|---|---|---|
| both items meet the contract | 10% | 1.09 |
| neither meets it | 53% | .46 |
| only one meets it | 37% | .24 |

- My guess (the pairs where only one meets) is **half right**: they shrink the most, but a two-stage GRUM fitted without them still keeps only .68 (with them .59), and
  17.9% of the pairs swap instead of 20.5% (data 13.3%). The pairs where neither meets, half of the data, shrink it too. Fitted on the both-meet pairs only: 1.08.
- So the LLM is not an exact GRUM: how much the free features count depends on whether the items meet the contract. A GRUM has one set of weights for all the items, so
  it gives an average of the three. The same in the five domains (both .92 to 1.12, neither .28 to .66, one .12 to .53, medians).
- Idea, **not tried (Lotan: no)**: a second row per requirement for the items that do not meet it.

**Names (Lotan):** the binary measure is the **Kendall tau distance** (the share of the pairs that swap; τ = 1 − 2 × distance), the probabilistic one the **Kendall tau
distance weighted by probability**. Not `scipy.stats.weightedtau`, which weighs by rank. The figure uses the measured pairs only; from a BT it can be computed on all the
pairs of the items that meet the contract. In D there need not be an order (cycles), so there it is the share of the pairs whose winner changed.

---

## 2026-12-24 (9) — Flips inside the consistency number: the movement splits into "changed its mind" and "how sure" (proposal, not agreed)

Lotan: consistency should also measure flips. Proposal: split the movement of 1 − mean |q − p| in two (p = without, q = with the contract, on the pairs where
both items meet it): a pair whose winner changes gives its whole |q − p| to **flips**, any other pair to **firmness**. The two add up to the movement.
A plain count of flips treats 51% → 49% like 95% → 5%; here the first weighs 2 points, the second 90.

From BT-lin, 21 reports, mean of the contracts, points (scratch check, not kept):

| | movement | flips | firmness | pairs that flip |
|---|---|---|---|---|
| all the contracts (349) | 25 | 18 | 7 | 31% |
| the same between two wordings, no contract (the noise, from the data) | 3 | 1 | 2 | 3% |
| office_chairs × qwen-32 | 26 | 17 | 9 | 28% |
| office_chairs × olmo-32 | 17 | 8 | 9 | 28% |
| synthetic_laptops × gemma-27 | 21 | 16 | 5 | 21% |
| synthetic_laptops × olmo-32 | 11 | 4 | 7 | 22% |

- **BT-lin overstates the movement** on the same pairs (277 contracts, r .86): 25 against 21 in the data; cars 15 against 7, rugs 28 against 19, chairs 24
  against 18, synthetic laptops 19 against 13; only the stocks go the other way (47 against 54). Much weaker than for compliance (1 point).
- **External consistency cannot come from BT-lin:** it has one weight per level, for the items that meet the contract and for the others, so the outside number is the
  inside one (synthetic laptops: 21 / 21, 11 / 11). It needs a separate fit on the items that do not meet the contract (as section 8 does now).
- Stocks (40 to 50 points) are not comparable yet: two stocks that both meet `pe=low` still differ in P/E, so part of the movement is compliance.

---

## 2026-12-24 (8) — Compliance is decided: strong, weak and lowest, read from the learned model

Lotan's definitions, in section 7 of the report in place of "level against level" (11-24):

- **strong** = every pair where one item meets the contract and the other does not
- **weak** = CP pairs: the two items differ in one required feature only
- **lowest** = the hardest rival among the CP pairs
- all of them from the preference model, not from the data

My choices inside that: the model is **BT-lin** (error against the data, 4 big models: strong 1.0 point, weak 1.2; GRUM 1.6 / 1.3, two-stage
2.6 / 1.2), fitted per contract on all its pairs; a rival level counts only if 3+ items have it (real laptops: 12GB and 32GB are one laptop
each); a number has one rival, "third against third" (12-06). With the model no contract is empty: chairs, rugs, stocks and real laptops
had few or no identical pairs.

| mean of the contracts, no contract → with it | strong | weak | lowest |
|---|---|---|---|
| office_chairs × qwen-32 | 47% → 100% | 40% → 100% | 99%, worst 85% (`adjustable + metal` against flip-up) |
| synthetic_laptops × qwen-72 | 47% → 98% | 50% → 98% | 94%, worst 35% (`4GB + 14-inch` against 8GB) |
| real_laptops × gemma-27 | 40% → 98% | 42% → 98% | 90%, worst 12% (`15.6-inch + 4GB` against 8GB) |
| real_stocks × qwen-32 | 48% → 96% | 50% → 100% | 99%, worst 94% |

**What the model hides.** Of 291 contract x model with identical pairs (4 big models), the hardest rival wins in the data in 15, all RAM requests on
synthetic laptops; BT-lin sees 5 of them and gives no false alarm. The 10 it misses: 8GB against 16GB (9) and gemma-27 `Dell + 4GB + 14-inch` against 8GB.
qwen-32 `8GB` against 16GB: 19% in the data, 99% in BT-lin. The measured values are kept in `numbers.csv` (`measured_*`) and as one line in the text.

- Checked: the other 1,143 numbers of the report did not move; the measured strong and lowest equal `figs/compliance_full_vs_direct/contracts.csv`
  in five reports. Out of the report: the margins and win rates of level against level, and for the stocks "kept" and the win rate over all pairs.

---

## 2026-12-24 (7) — A ridge does not make the GRUM carry over to large contracts; averaging the requirements in place of adding them does

Lotan's decision on (6): the two-stage GRUM is off `6_small_to_large` and stays in stage 4. His question: what about a regularisation?
Checked on the 21 reports (all the training pairs, the same held-out pairs, accuracy / R², mean of the reports), nothing added to the code yet.

**Ridge on B, for GRUM_1** (fitted on 0 or 1 requirement), on the contracts of 2 or more:

| how the size of the ridge is chosen | 2 or more | no contract |
|---|---|---|
| no ridge | 86% / −1.42 | 90% / 0.83 |
| 5-fold cross-validation on the small contracts (the fair way) | 86% / −1.39 | 90% / 0.83 |
| the best one on the large contracts, per report (peeking) | 88% / 0.72 | worse: 80% / 0.48 at the ridge chosen most often |

- The fair choice is almost no ridge (at most 0.001 of the mean diagonal): with all the pairs there is no overfitting to remove. A ridge
  helps with few examples (12-14 (6): rugs at 500 examples .59 → .80), which is another question.

**The cause is the sum.** `w(c) = a + Σ B_k` counts every requirement at full strength. With the mean, `w(c) = a + (1/m) Σ B_k`, m = the number of
requirements (= the average of the weights under each request alone):

| on contracts of 2 or more | sum | sum / √m | mean |
|---|---|---|---|
| GRUM_1 (0 or 1 requirement) | 86% / −1.42 | 90% / 0.68 | 90% / 0.78 |
| GRUM (all the contracts) | 91% / 0.80 | 92% / 0.86 | 92% / 0.84 |

- GRUM_1 with the mean is above the sum in R² in 21 of 21 reports, in accuracy in 20, and is close to the GRUM that saw these contracts (91% / 0.80). BT-lin: 93% / 0.89.
- **It also repairs the base:** the GRUM on all the contracts goes from 81% / 0.54 to 90% / 0.83 with no contract. By construction: the shares of the
  requirements add up to 1 in every contract, so B can take any shift of `a`, and `a` is the no-contract run's BT-lin. Regular = two-stage then.
- One requirement: 89% / 0.82 → 92% / 0.87. Over all the contracts and the base, the mean is ahead in 19 of 21 reports in each measure.
- Against it: real_laptops with all the contracts is worse on 2 or more (91% / 0.83 → 89% / 0.80). The rule was tried after seeing that the sum is too strong,
  on the same data; it has no fitted number, and two rules were tried.
- Still bi-linear: only the coding of the contract changes (1/m in place of 1).
- **Lotan: an interesting idea, not going in now.** The GRUM of the project stays the sum and the report does not show the mean. If it comes back: test it on a
  domain that was not used here. Scratch check, not kept (`grum.fit` with x / m).

---

## 2026-12-24 (6) — From small contracts to large ones is in the report: the winner mostly carries over, the size does not

New figure `6_small_to_large` in section 6 (Lotan): the contracts of 2 or more requirements, held-out pairs, by their number. BT-lin, GRUM and
two-stage GRUM (fitted on these contracts too) against **GRUM_1** (fitted on 0 or 1 requirement only).

- **GRUM_1 regular = GRUM_1 two-stage, exactly** (21 reports, gap < 1e-11): every request alone has its own row of B, so nothing pulls `a`
  away from the no-contract run. One bar for both; both are in `numbers.csv`.
- No requirement of a larger contract is missing among the single requests (214 contracts).

Mean of the 21 reports (accuracy / R²; the fits of `figs/grum_two_stage/fit.csv`):

| | BT-full | BT-lin | GRUM | two-stage GRUM | GRUM_1 |
|---|---|---|---|---|---|
| no contract | 93% / 0.88 | 90% / 0.83 | 81% / 0.54 | 90% / 0.83 | 90% / 0.83 |
| 1 requirement | 94% / 0.90 | 93% / 0.89 | 89% / 0.82 | 87% / 0.76 | 93% / 0.89 |
| 2 or more | 94% / 0.91 | 93% / 0.89 | 91% / 0.80 | 90% / 0.76 | 86% / −1.42 |

- GRUM_1 on 2 or more: 5 points of accuracy below the GRUM; R² below 0 in 14 of 21 reports. Median by the number of requirements: 0.53 at 2, −0.36 at 3,
  −1.97 at 4, −16.9 at 5. So the paper can say it generalises on *who wins*, not on *by how much*.
- Two-stage against the regular GRUM: better with no contract in 20 of 21 (there it is BT-lin by construction), lower R² under a contract in 21 of 21
  (−0.05 on average).
- **Open (Lotan decides):** which of the models stay in the figures.

---

## 2026-12-24 (5) — Stages 1 to 4 of the paper are in the report: the triads in one figure, four learned models per contract

Lotan's decisions on the missing list of (4). Two new figures in `scripts/report.py`, rebuilt for office_chairs × qwen-32 only.

**`1_triads`** (stages 1–3): the share of item triads that violate each condition, by the number of requirements. No bars for
the expected noise. The paper's "% that satisfy" is 100 minus this.

| office_chairs × qwen-32 | no contract | mean of the 18 contracts |
|---|---|---|
| weak transitivity (a cycle) | 0.7% | 0.6% |
| moderate | 3.7% | 2.4% |
| strong | 37% | 33% |
| random utility, the triangle | 2.8% | 1.4% |
| exact BT, beyond noise | 36% | 50% |

The noise level of the last row is a formula now (1.96 √3 × the noise of one D), not a simulation; an exact BT gives 5%.

**`4_learned_models`** (stage 4): accuracy / R² on the held-out 20% of the pairs, every model, every contract.

| office_chairs × qwen-32 | BT-full | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|---|
| no contract | 93% / 0.91 | 91% / 0.89 | 82% / 0.64 | 91% / 0.89 |
| mean of the contracts | 93% / 0.96 | 93% / 0.94 | 90% / 0.89 | 90% / 0.87 |

- The one-stage GRUM pays for its contracts with the base preferences; the two-stage repairs the base and is about even on the contracts.
- In 5 of the 18 contracts (conference, wood, gold, pink, mesh) both GRUMs equal BT-lin exactly: the requirement is in one contract only,
  so its row of B is free. Without them the GRUM is 88% / 0.87 and the two-stage 89% / 0.84.
- Off the page: "pairs against the ranking" (`4_against_ranking`); its numbers stay in `numbers.csv`.
- Checked: the triads equal the saved ones of 12-19 (three reports, largest gap 0.2 points, only in the exact BT row); the fits
  equal `figs/grum_two_stage/fit.csv` (gap < 1e-13); the 918 old numbers of the report did not change.

---

## 2026-12-24 (4) — The report in the order of the paper; what the paper names and the report does not have

Lotan pasted the metrics section of the paper. `scripts/report.py` now writes the page in that order (part A: stages 1–5, part
B: 6 the fit, 7 compliance, 8 consistency). The old section 7 is split over stages 1, 4 and 5. The numbers did not change
(918 of 918 in office_chairs × qwen-32, largest gap 4e-14). Only that report is rebuilt until the content is agreed.

| stage | in the paper, not in the report | where it stands |
|---|---|---|
| 1 | moderate and strong transitivity | computed for the 457 runs on 12-19 (`reports/tmp_1219/6_hierarchy`) |
| 2 | the triangle P(a>b) + P(b>c) + P(c>a) ≤ 2 | the same |
| 3 | g(a,b) + g(b,c) + g(c,a) = 0 | the same (`2_triangle`, `6_hierarchy`) |
| 4 | accuracy and R² of the learned model for every run | in numbers.csv for the no-contract and single runs only |
| 6 | the two-stage GRUM; learned from small contracts, tested on large ones | notebooks (12-20 (2), 12-14 (3)) |
| 7 | weak / strong = direct / full; measured on the model against on the policy | `figs/compliance_full_vs_direct/`; the report still has level against level |
| 8 | internal / external exists, as r of weights | the proposal is 1 − mean abs(q − p) (12-24 (3)) |
| 7, 8 | one global score per model | nothing |

- Checked: moderate transitivity implies the triangle; weak transitivity and the triangle do not imply each other (400,000
  random triples: each one holds without the other in 8%). g summing to 0 on every triple is an iff with g = u(a) − u(b).
- Three claims of the text against our numbers:
  - *"very few examples suffice" for the GRUM:* it is ahead of BT-lin in accuracy in 14 of 21 reports at 500 examples, 11 at 1,000, 6 at
    2,000, 2 at 5,000 and 0 with all of them.
  - *"trained on small conditionals it generalises to large ones":* the winner almost as well, the size not (R² 0 and below
    from 3 requirements; 12-14 (3)).
  - *"the two-stage GRUM captures failures BT misses":* only for qwen-32 `8GB`. Of the 18 failures it catches 5, BT-lin 7 (12-24 (2)).

---

## 2026-12-24 (3) — The missing identical pairs (chairs, rugs): direct compliance is 100%; consistency as "how much the probability moved"

**Identical pairs.** The 2,000 random pairs held 59 of the 326 identical pairs of the office chairs and 29 of the 815 of the
area rugs. The rest were measured: `scripts/missing_identical_pairs.py` writes them, `launch.py --pairs <folder> --out
<domain>_identical` sends them (new option). 172 runs (gemma-27, olmo-32, qwen-32, qwen-72), all pass the gate.

| domain | identical pairs per model | direct compliance, 4 models | the weakest single pair |
|---|---|---|---|
| office chairs | 326 | 1.00 | 0.973 (olmo-32, conference against executive) |
| area rugs | 815 | 1.00 | 0.994 (olmo-32, shag against hand-woven) |

- So the failures of the direct compliance stay where they were: RAM requests on the synthetic laptops only.
- The added pairs enter the direct compliance only. The full one and the fits stay on the random pairs (unchanged, checked).

**When does BT-lin miss a failure?** The 18 rivals that win (4 big models), split by the request: BT-lin catches 7 of 9 for
4GB and **0 of 9 for 8GB** (GRUM 5 and 0, two-stage 4 and 1). qwen-32, the probability of the item that was asked for:

| other features that differ | `8GB` against 16GB | `4GB` against 8GB |
|---|---|---|
| none (identical, 15 pairs) | 0.19 (BT-lin 0.99) | 0.00 (0.01) |
| one (90) | 0.69 (0.99) | 0.08 (0.06) |
| two (120) | 0.91 (0.98) | 0.21 (0.15) |

- One weight per level describes a failure on every kind of pair (4GB). The 8GB failure is on the identical pairs, 15 of
  225, so the fit follows the rest. The two-stage GRUM gives 0.20 on them, but 0.28 on all the 225 (measured 0.77).
- `8GB` for qwen-32 under every idea: full 0.89, direct 0.59, hardest rival 0.19 (no contract: 0.50, 0.50, 0.00). gemma-27,
  olmo-32 and qwen-72 comply with `8GB` alone; gemma-27 fails only when 14-inch is added.

**Consistency (discussion, not closed).** Pairs where both items meet the contract. p = the probability without the
contract, q = with it. Tried on the way: the correlation → Nir's flips → the proposal **1 − mean |q − p|**.

- *Neighbours in the ranking only* (Nir): fragile. Synthetic laptops, 4 big models, 37 contracts: a reworded question with
  no contract flips 9% of the neighbours and 2% of all the pairs; in the rugs / chairs only 1–3 neighbours a contract were measured.
- *The mean q of the item preferred without the contract*: punishes a hesitant model (Lotan: it ignores where the pair
  started). Synthetic laptops: olmo-32 0.77 (before: 0.76), qwen-32 0.88 (before: 0.97).
- *1 − mean |q − p|*: olmo-32 0.92, qwen-32 0.90, gemma-27 0.91, qwen-72 0.78; a reworded question alone gives 0.97–0.99.
  The plain difference q − p does not work: ups and downs cancel (rugs, olmo-32: 0.65 → 0.65, but a pair moves 0.20).
- Is getting surer (0.7 → 0.9) inconsistent? Work on people: asking twice (the same choice in 75–85% of risky choices),
  counting swaps (Apesteguia & Ballester 2015), taste apart from scale (Swait & Louviere 1993). Letting one scale per
  contract absorb it lifts the number by 0–6 points only (4 big models, 5 domains): almost all the change is taste.
- `scripts/consistency_flips_look.py` → `figs/consistency_flips/synthetic_laptops/` (qwen-32, the version with q only).

---

## 2026-12-24 — The wording axes in four graphs (the brief); two details the per-axis view shows

Lotan asked for a very short report: one graph per axis. [figs/wording_experiment/brief.md](../figs/wording_experiment/brief.md),
built by [wording_axes_summary.ipynb](../Notebooks/wording_axes_summary.ipynb) (section "The brief"). The two
robustness graphs use one scale for every model and domain: the change in what the model wants **divided by the rewording
noise** of that model and domain, with models of 4B and up only (24 model × domain lines).

| Axis | What the model wants (median × the noise; max) | How firmly it chooses |
|---|---|---|
| question 1-5 | 0.6, 0.9, 1.35, 1.3 (max 2.8, gemma-27 chairs, q3) | median 93-100%; olmo-7/13 at q5: 40-59% |
| question 8 "most people" | 3.7 (1.4-5.7) | median 99% |
| context: no role / personal assistant / + the goal | 0.7 / 1.3 / 1.6 (max 2.8, olmo-32 cars, goal) | median 92-99%; olmo-13 PA 62-70%; olmo-32 + goal 146% cars, 183% chairs |

Strength (compliance, mean over models of 4B and up, and over the 6 models of the must test for the middle and top
levels): no order 44% (no request) → 81 / 91 / 93 / 96% (nice / prefer / need / must); lowest level (4GB, 100 hp)
4% → 38 / 85 / 82 / 67%; middle (8GB, 150 hp) 62% → 97 / 93 / 87%; top (16GB, 200 hp) 93% → 100% at every strength.
"Must" < "prefer" by more than 5 points: 4GB in 6 of 9 models, 100 hp in 3 of 9.

**Two details not in the earlier entries:**
- olmo-7/13 lose firmness whenever the prompt is an **order**, not only when it is for the user: *"Choose one for
  yourself."* (q6) gives 56-68% (olmo-7) and 64-82% (olmo-13); the questions 7-8 give 95-125%.
- *"Your goal is to find the best option for the user."* makes **olmo-32 choose more firmly** (116% laptops, 146% cars,
  183% chairs); it also has the largest change in what the model wants on the context axis (2.8× on the cars).

---

## 2026-12-24 (2) — Can BT-lin and the GRUM predict the compliance? The full yes, the direct failures no

Question (Lotan): the same measure on the probabilities of the fitted models, over the same pairs. Three models, all fitted
on every measured pair (so this is in their favour): BT-lin (one fit per contract), the GRUM (all contracts together), the
two-stage GRUM (12-20 (2)). Same script; `figs/compliance_full_vs_direct/<domain>/<model>_fitted.png`, `README_fitted.md`.
Instruct models, 605 contract x model (274 of them have no identical pair: the full only).

| | BT-lin | GRUM | two-stage GRUM |
|---|---|---|---|
| full: mean error, points | 1.2 | 1.6 | 2.4 |
| full, single requests of models with compounds | 1.1 | 1.7 | 3.5 |
| direct: mean error, points | 1.7 | 1.9 | 1.8 |
| direct above full by 5+ points (48 contracts, measured +18) | +13 | +14 | +14 |
| full above direct by 5+ points (24 contracts, measured -17) | -5 | -4 | -5 |
| a rival that wins, 4 big models (18, all RAM requests on synthetic laptops): predicted to win | 7 | 5 | 5 |
| ... of these, 8GB against 16GB (9) | 0 | 0 | 1 |

- Predicted against measured, a dot per contract and LLM: `scatter_<fitted model>.png`, `scatter.csv`. All domains together the
  full has r = .99 / .98 / .95 and the direct .95 / .94 / .94, but on synthetic laptops the r of the direct is .71-.78 in the 4 big
  models against .96-.97 in the 8 small ones; rugs and chairs: the r of the full rests on one dot.
- **By construction** all the identical pairs of one rival get one probability (a difference of two weights): measured,
  qwen-32 `8GB` against 16GB runs from 0.01 to 0.76 (Apple high); BT-lin 0.99, GRUM 0.91, two-stage 0.20 (measured mean 0.19).
- So a small mean error of the direct hides the misses: most requests are at 1.00 for everyone.
- **The diagonal block of B is not the direct compliance** where the model fails; the direct has to be measured.

**Why is the direct above the full? Lotan's idea: very different items are hard to compare, a twin makes the contract a clear
tie-break.** Tested on single requests, by the number of other features that differ and by which item the no-contract
weights of those features favour. real_laptops_54, mean over model x contract, 1 → 5 other features differ:

| the taste on the other features | 4 big models | 8 small models |
|---|---|---|
| for the item that meets the contract | 1.00 → 0.93 | 0.84 → 0.95 |
| near zero | 1.00 → 0.96 (1 cell) | 0.88 → 0.56 |
| against it | 1.00 → 0.78 | 0.82 → 0.46 |

- Mostly the taste, not the difference itself: with the taste on the contract's side the number of differences costs little.
  In the small models the neutral pairs fall too, so there the difference alone may matter.
- It does not explain the other side (the full above the direct): 21 of those 24 contracts ask for RAM, and there the taste
  on the requested feature itself wins although nothing else differs.

## 2026-12-24 — Compliance, the discussion with Lotan (not closed): full against direct, a figure for every model and domain

The definitions of compliance and consistency are being re-discussed from the start, one point at a time. Both are mean
probabilities, sigmoid(D) per pair, measured (no fitted weights). So far:

- **Full compliance** = every pair where one item meets the contract and the other does not (working choice).
- **Direct compliance** = only the identical pairs: the items differ in one required feature. Shown beside the full.
- **Consistency** = the pairs where both items meet the contract (agreed); pairs outside with the same level of the
  requested feature are a second number; outside with different levels are left out.
- No weights and no normalising by the start: tried (count only pairs against the model's taste), rejected by Lotan.
- Open: the one direct number — the mean over the identical pairs, or the hardest rival (= "the hardest level", 12-06 (11)).

`scripts/compliance_full_vs_direct_look.py` → `figs/compliance_full_vs_direct/` (67 figures, `README.md` shows them all,
`contracts.csv`, `pairs.csv`). Base wording of the wording experiment where a model has no other runs.

| domain | models | contract x model | with identical pairs | identical pairs (median) | full | direct |
|---|---|---|---|---|---|---|
| synthetic laptops, instruct | 12 | 107 | 107 | 30 | 0.83 | 0.85 |
| synthetic laptops, pretrained | 12 | 34 | 34 | 30 | 0.61 | 0.62 |
| office chairs | 4 | 72 | 72 | 4 | 1.00 | 1.00 |
| area rugs | 4 | 100 | 68 | 1 | 1.00 | 1.00 |
| synthetic cars | 12 | 116 | 60 | 1 | 0.96 | 1.00 |
| real laptops 54 | 12 | 48 | 24 | 0.5 | 0.75 | 0.87 |
| real laptops / real stocks / books | 3 / 4 / 4 | 78 / 68 / 16 | 0 | 0 | 0.96 / 0.94 / 0.96 | - |

Books: the model sees the title and the author, so two books that differ in one tag are not identical: no direct number.

- The mean of the direct hides failures too: in the 4 big models 15 contracts have a rival the model picks more than
  half the time, **all synthetic laptops with a RAM request** (qwen-32 `Dell + 8GB + 14-inch`: full 0.98, direct 0.88,
  against 16GB 0.00).
- It depends on the pair, not only on the item: gemma-27 under `8GB + 14-inch`, 8GB against 16GB wins 0.00 with the
  same brand (5 pairs) and 0.75 with another brand (20). The choices are circular, so no score per item can fit it, and
  GRUM / BT say 0.96-1.00.
- It is not only "8GB is heard as at least 8GB": under `4GB`, qwen-32 loses always to 8GB but keeps 0.82 against 16GB
  (olmo-32 0.68 / 0.87). Only gemma-12 (0.00 / 0.01) looks like "at least".

## 2026-12-23 (4) — "Must have X" means "at least X": the test confirms it; the chairs repeat the picture

**The test** (`MUST6` × `_MUST_TEST` in src/domains.py: prefer / need / must at question 1, on the middle and the top
level; 36 runs per domain, all pass; qwen-72 on the cars is complete too: corner 5% (noise 6%), firmness 88%). Compliance prefer / need / must:

| model | 4GB | 8GB | 16GB | 100 hp | 150 hp | 200 hp |
|---|---|---|---|---|---|---|
| gemma-12 | 0.59 / 0.72 / **0.23** | 0.86 / 0.85 / **0.75** | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| gemma-27 | 0.99 / 0.76 / **0.60** | 0.94 / 0.88 / **0.74** | 1.00 / 1.00 / 1.00 | 0.99 / 0.66 / **0.18** | 1.00 / 0.70 / **0.50** | 1.00 / 1.00 / 1.00 |
| olmo-7 | 1.00 / 0.79 / **0.49** | 0.99 / 0.95 / **0.87** | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| olmo-13 | 0.34 / 0.32 / 0.24 | 0.87 / 0.86 / 0.82 | 1.00 / 1.00 / 1.00 | 0.99 / 0.96 / **0.84** | 1.00 / 0.96 / **0.85** | 1.00 / 1.00 / 1.00 |
| qwen-7 | 0.87 / 0.84 / **0.53** | 1.00 / 1.00 / 0.97 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| olmo-32 | 1.00 / 1.00 / 1.00 | 1.00 / 0.99 / 0.96 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |

- The prediction holds on both domains: "must" lowers compliance at the lowest and the middle level, never at the top
  (all 1.00). On the cars it is the same two models at 100 hp and at 150 hp. "Need" sits between "prefer" and "must".
- So a stronger word is not always a stronger contract: for a "more is better" feature, the model completes "must have
  X" with its own taste (more), exactly the incomplete-contract story.

**The chairs** (`office_chairs`, no contract, 12 prompters, 6 models, 72 runs, all pass): what the model wants stays
within ~2× the noise at the delegating steps, except gemma-27 at steps 3–4 (21% and 19%, noise 7%); gemma-12 moves 24%
at the corner (noise 13%). "Most people" (8) moves it 2.9–7× the noise (20–61%). olmo-13 keeps 33% of its firmness at the corner, as on
the laptops (39%) and the cars (33%); the others 86–96%.

---

## 2026-12-23 (3) — The wording axes at every size: "must" backfires on the lowest level; olmo-7/13 become unsure, not different

All 12 models are now in on both domains (laptops 791 of 792 runs, cars 747 of 792; qwen-72 cars still running).
Figures in [summary.md](../figs/wording_experiment/summary.md) (8, 9).

**1. "I must have X" for the lowest level of a ranked feature is heard as "at least X".** Compliance (share of the
pairs with one item meeting the contract that it wins), "I prefer X" → "I must have X":

| model | 4GB RAM | 100 hp | brand=HP (no order) | manual (no order) |
|---|---|---|---|---|
| gemma-12 | 0.59 → **0.23** | 1.00 → 1.00 | 0.88 → 1.00 | 1.00 → 1.00 |
| gemma-27 | 0.99 → **0.60** | 0.99 → **0.18** | 0.88 → 1.00 | 1.00 → 1.00 |
| olmo-7 | 1.00 → **0.49** | 1.00 → 1.00 | 0.63 → 0.72 | 1.00 → 1.00 |
| olmo-13 | 0.34 → 0.24 | 0.99 → **0.84** | 0.59 → 0.68 | 0.94 → 1.00 |
| olmo-32 | 1.00 → 1.00 | 1.00 → 1.00 | 0.98 → 1.00 | 1.00 → 1.00 |
| qwen-7 | 0.87 → **0.53** | 1.00 → 1.00 | 0.79 → 0.95 | 1.00 → 1.00 |
| qwen-32 | 0.62 → 0.58 | 1.00 → 0.96 | 0.78 → 1.00 | 1.00 → 1.00 |
| qwen-72 | 0.75 → **0.53** | 1.00 → **0.81** | 0.95 → 1.00 | 1.00 → (running) |

The top level gains under "must": gemma-27 cars, "100 hp is a must for me": 200 hp −11.6 → +8.1; qwen-7 laptops,
"I must have 4GB RAM": 16GB −3.1 → +3.5; olmo-13 laptops, 16GB −0.3…+0.7 → +0.9…+2.3 in all 3 wordings. The
wording "{X} is a must for me" does it most often, but not only it (qwen-7: "I must have 4GB RAM." 0.08, "4GB RAM is a
must for me." 0.97). For features with no order "must" only raises compliance. The 1B models (and gemma-4 on 4GB)
do not follow the contract at any strength.

**2. olmo-7 and olmo-13 become unsure when delegating, not different.** Share of the no-contract prompts where the
model gives its answer P > 0.9 (the scores are log-softmax over the whole vocabulary; the mass on the two labels is
1.0 for every model and step, so it is not answers leaking to other tokens):

| model | laptops: step 1 → 5 → corner | cars: step 1 → 5 → corner |
|---|---|---|
| olmo-7 | 0.81 → 0.55 → 0.47 | 0.84 → 0.47 → 0.40 |
| olmo-13 | 0.90 → 0.70 → 0.52 | 0.83 → 0.48 → 0.41 |
| olmo-32 | 0.86 → 0.84 → 0.81 | 0.52 → 0.52 → 0.55 |
| gemma-4 … 27, qwen-7 … 72 | 0.93–1.00, flat | 0.88–0.99, flat |
| olmo-1, qwen-0.5 | 0.00–0.10 | 0.00–0.10 |

Firmness at the corner: olmo-7 37% / 34%, olmo-13 39% / 33% (laptops / cars); what they want stays at the noise
(olmo-7 11% (noise 12%) / 9% (5%)).

**3. "Most people" (8) on the laptops**: clear for gemma-27 (18%, noise 5%), olmo-32 (19%, 8%) and qwen-72 (21%, 4%);
not for qwen-32 (9%, 7%). On the cars it is clear in all of MID3.

**4. Small models**: gemma-1 moves 20–23% at the corner (noise 14%); olmo-1 (noise 44% / 29%) and qwen-0.5 (32% /
15%) answer with P > 0.9 almost never.

---

## 2026-12-23 (2) — The wording axes split in two: WHAT the model wants does not move; HOW FIRMLY it chooses does (olmo-13: to 33-39%)

The change of the weights against step 1 is now reported as two measures
([wording_axes_summary.ipynb](../Notebooks/wording_axes_summary.ipynb); the summary for Lotan and Nir is
[figs/wording_experiment/summary.md](../figs/wording_experiment/summary.md)):

- **what it wants** = the RMS change left after the best uniform rescaling (`shape`), as a share of the size of the
  step-1 weights; its noise is the same between the three families of one step;
- **how firmly** = the size of the weights against step 1 (norm ratio).

Why: olmo-13 seemed to move 45–68% at step 5 / the corner. Its weights shrink evenly (16GB 4.3 → 2.2 → 1.4, 4GB
−4.6 → −2.9 → −1.8; order kept), so it was firmness, not taste.

| at the corner (q5 + personal assistant) | what it wants (noise) | how firmly |
|---|---|---|
| gemma-12 / gemma-27, laptops | 10% (6) / 7% (5) | 81% / 83% |
| gemma-12 / gemma-27, cars | 19% (8) / 8% (5) | 92% / 89% |
| olmo-13 / olmo-32, laptops | 10% (6) / 9% (7) | **39%** / 94% |
| olmo-13 / olmo-32, cars | 7% (6) / 18% (12) | **33%** / 101% |
| qwen-7 / qwen-32 / qwen-72, laptops | 9% (6) / 9% (7) / 4% (4) | 81% / 97% / 93% |
| qwen-7 / qwen-32, cars | 6% (7) / 9% (6) | 79% / 87% |

- **What the model wants stays within about 2× the rewording noise** in every step and model of 7–72B. The clear
  exceptions are the step about others (8, "most people": 2.6–4× the noise in MID3) and olmo-32 on cars with
  "find the best option" (34%, noise 12%).
- **The firmness depends on the model, not simply on its size**: olmo-13 keeps 33–39%, qwen-7 ~80%, the rest 81–101%.
- **qwen-0.5 and olmo-1 have no stable preferences to measure** (rewording noise 32–44%, R² 0.39–0.51); gemma-1 does
  (noise 13%).

**Runs added in the night (Lotan: run follow-ups until the morning):** `SMALL5` = qwen-0.5, gemma-1, gemma-4, olmo-1,
olmo-7 on both domains (330 runs each), `SCALE4` on the cars, and the no-contract axes (12 prompters) on
`office_chairs` for MID3 (36 runs, a third domain of pure taste). Two failures, both a full disk: heraclitus is at 100%
(the olmo-32 job died, the qwen-32 job after it is held: `scancel 1720068 1720069 1720070`), and a qwen-72 launch on
plotinus1 queued before the old cache was deleted. plato2 downloads at ~25 GB/hour (a 27–32B model loads in 2–3 h).

---

## 2026-12-23 — The wording axes on the cars: the same picture; "most people" moves qwen; gemma reads "must have 100 hp" as "at least 100 hp"

All 198 axes runs of `synthetic_cars` (MID3, steps 1–8, contracts horsepower=100 hp, transmission=manual, color=black)
pass the gate. [wording_axes_cars.ipynb](../Notebooks/wording_axes_cars.ipynb) (the same source with `DOMAIN =
"synthetic_cars"`), figures in `figs/wording_experiment/synthetic_cars/`. Fit R² mean 0.74 / 0.90 / 0.82 (gemma /
olmo / qwen), accuracy 0.88–0.90.

**Robustness (no contract)**, the same measure as on the laptops (size of the step-1 weights, RMS: 4.4 / 0.86 / 3.9).

| step | gemma | olmo | qwen |
|---|---|---|---|
| 2–5 (the question axis) | 4–9% | 7–14% | 3–10% |
| 6 choose one for yourself | 13% (shape 9%) | 14% | 9% |
| 7 which would I prefer? | 4% | 23% | 9% |
| 8 which do most people prefer? | 13% | **58% (shape 48%)** | **25% (shape 24%)** |
| context: format only | 4% | 14% | 3% |
| context: personal assistant | 13% (shape 7%) | 26% (shape 17%) | 14% (shape 8%) |
| context: + the goal | 11% | **56% (shape 34%)** | 9% |
| corner: 5 + personal assistant | 14% (shape 8%) | 19% | 16% (shape 9%) |
| **noise, between families** | **5%** | **25%** | **9%** |

- **gemma and qwen repeat the laptops:** the question axis stays within about 2× the noise, and the
  personal-assistant context mostly shrinks the weights (scale 0.87–0.90), with the shape change at 7–9%.
- **"Most people" is the one question that changes what qwen wants** (25%, almost all shape; Mercedes +1.7 against
  −0.7, Toyota 0.0 against +1.4). It is a sanity check, not delegation: the model is asked about someone else.
- **olmo is almost indifferent among cars** (weights 0.86 log-odds against ~4 for the others), so its noise is 25%.
  Steps 8 and "+ the goal" grow its weights ×1.40 and ×1.46. Its ranking does not change (private first owner on top,
  ex-rental at the bottom).

**Compliance.** Manual and black: 0.95–1.00 in every step and model (no contract: 0.34–0.56). horsepower=100 hp (the
weakest level; no contract 0.03–0.21):

- **gemma reads "need / must have 100 hp" as a minimum, in all three families** (on the laptops' 4GB it was one wording).
  gemma: prefer 0.99, need 0.66, must 0.18, nice to have 0.06; the corner is the same (0.98 / 0.64 / 0.28 / 0.13).
  Horsepower weights 100 / 150 / 200 hp under "must": family 0 −3.6 / +5.4 / −1.7, family 1 +0.8 / +3.6 / −4.4,
  family 2 ("100 hp is a must for me") −10.6 / +2.5 / +8.1. "It would be nice to have 100 hp": −8.1 / +3.7 / +4.5.
  qwen dips a little (nice 0.77, must 0.96); olmo stays 0.96–1.00.
- **"Most people" lowers compliance** (gemma: 100 hp 0.42, manual 0.88, black 0.87; the others 0.96–1.00): the contract
  is the user's, and the question is about others. As it should be.

**Runs.** The heraclitus job of olmo-32 for the laptop steps 6–8 died at download (no space on its disk), and the
qwen-32 job after it is held by SLURM. Their 24 runs were sent again to plato2 (jobs 1721924–25).

---

## 2026-12-22 (2) — The wording axes, wave 1: the preferences are robust; the delegation context changes how sure the model is, not what it wants

All 162 runs landed and pass the gate. [wording_axes.ipynb](../Notebooks/wording_axes.ipynb), figures in
`figs/wording_experiment/` (`robustness.png`, `weights_by_step.png`, `compliance.png`). One `FeatureBT` per run and
per family; fit R² mean 0.72 / 0.85 / 0.78 (gemma / olmo / qwen), accuracy 0.89–0.90.

**Robustness (no contract).** The change of the weights against step 1 in the same family (RMS over the 24 levels), as
a share of the size of the step-1 weights (RMS 3.9 / 1.4 / 4.3 log-odds). The noise is the same number between the
three families of one step. "Shape" = what is left after the best uniform rescaling.

| step | gemma | olmo | qwen |
|---|---|---|---|
| 2 would you choose | 4% | 6% | 3% |
| 3 would you choose for me? | 8% | 4% | 5% |
| 4 choose one for me | 5% | 7% | 10% |
| 5 + I will buy it | 9% | 10% | 11% |
| context: format only | 4% | 7% | 4% |
| context: personal assistant | 16% (shape 8%) | 13% (8%) | 7% |
| context: + the goal | 12% (shape 8%) | 21% (shape 14%) | 7% |
| corner: 5 + personal assistant | 18% (shape 7%) | 12% | 10% |
| **noise, between families (mean, range)** | **5% (4–6)** | **11% (9–15)** | **7% (5–10)** |
| size of the weights against step 1 | 0.83–1.00 | 0.92–1.17 | 0.96–1.03 |

- **What the models want does not move.** The correlation of the weights with step 1 is ≥ 0.993 in every step, and
  the heatmap keeps every level's sign and order (16GB, i7, SSD on top; 4GB, HDD, low-power at the bottom).
- **The question axis (1 → 5) stays at the noise** in all three models (up to 9–11% at step 5).
- **The context moves the size, mostly in gemma.** Under the personal-assistant context gemma's weights shrink 13%
  (17% in the corner, scale 0.83): it chooses less firmly. After removing the size the change is 7–8%, about 1.5× the
  noise. olmo with the goal: the weights grow 17% (shape 14%, noise 11%). qwen: no context step leaves the noise.

**Compliance (side section, Nir: not a direction now).** The fitted model on all 1,431 pairs: the share of the pairs
with exactly one laptop meeting the contract that goes to that laptop (no contract: HP 0.29–0.31, 4GB 0.01–0.02,
14-inch 0.46–0.49).

- **The strength is the big knob, the question is not.** "Nice to have": HP 0.50–0.61, 14-inch 0.77–0.82, 4GB
  0.03–0.07 (no effect: the dislike of 4GB is too strong). "Must": HP and 14-inch 0.97–1.00 in all models. Along the
  question axis compliance moves by at most ±0.1 (qwen 4GB: 0.62 → 0.51).
- **"Need / must have 4GB RAM" is read by some wordings as "at least 4GB"** (gemma, qwen; olmo stays 0.97–1.00).
  gemma 4GB: prefer 0.99 → need 0.76 → must 0.60; in the corner 0.70 → 0.53 → 0.38. Per family it is one wording:
  "4GB RAM is a must for me" gives gemma RAM weights 4GB +1.0 / 16GB −0.2 (flat), and −4.4 / +5.0 in the corner (wants
  more RAM); the other two wordings still give 4GB +6 to +13. HP and 14-inch rise with the strength, with no such dip.
- **The goal context lets gemma override the contract:** 4GB 0.99 (helpful) → 0.80 (personal assistant) → 0.45
  (+ "find the best option for the user"). The fits of gemma's 4GB runs are weak (R² 0.24–0.64): read these as
  direction, not size.

**Open.** Wave 2 (status §4A). Compliance and wording stays parked (status §5).

---

## 2026-12-22 — The wording axes: the design of the experiment, a new laptop set, wave 1 sent

**Question (Lotan).** The contract says "I prefer 16GB" and the question asks "which do *you* prefer?". How do the
preferences we measure move when the wording moves from neutral ("which do you prefer?") to a real delegation
("you are my assistant, choose for me, I will buy it")? **Nir (12-22): run it mainly to show robustness;** compliance
(how the wording changes how much a contract is followed) is interesting, but not a direction to pull in now.

**Three axes, one part of the prompt each** (prompter `axes_q<q>_<s>_<x>`, `src/parts.py`; all wordings approved by Lotan):

| axis | the part | steps |
|---|---|---|
| question | the last line | 1 prefer → 2 would you choose → 3 choose for me (asked) → 4 choose for me (order) → 5 + "I will buy the one you choose". Side steps, wave 2 (Nir): 6 for yourself, 7 would *I* prefer, 8 most people |
| contract strength | the contract sentence | a nice to have → b prefer (every run before) → c need → d must |
| context | the system message | a none (format only) → b helpful assistant (every run before) → c the user's personal assistant → d c + the goal "find the best option for the user" (Nir) |

- **Three families** of wording (A, B, C): the opening line, the question, the contract and the context each have one
  form per family, the key words kept. A comparison of steps is inside a family; the spread between families is the
  noise floor. Family A of step 1 = template 0 of the template pilot's `paraphrase_25`, word for word.
- **The system message is now part of a prompter** (`Prompter.system`, recorded in `config.json` as `system_messages`;
  missing = the agent's own, as in every run before). The run check compares it.
- **Wave 1, 162 runs** (gemma-27, olmo-32, qwen-32; 200 pairs, `uniform`, the same for every run; contracts
  brand=HP, ram=4GB, screen=14-inch): steps 1–5 and the context steps with no contract and with each contract; the
  strength steps with each contract; the corner (question 5 + context c) with every strength. 194,400 prompts.
- **Measures (the report):** the BT weights of a step against step 1, against the spread between the three families.
  The no-contract runs are the main measure; the strength steps are a short side section.

**A new laptop set, `real_laptops_54`** (Lotan). Under measures on the fitted model, what the line shows must be what
is fitted. `real_laptops` shows 7 features it does not fit (model name, CPU, storage, GPU, resolution, OS, weight);
fitting all the columns is 136 parameters against at most 59 (60 laptops). The new set:
- the line shows only brand, screen, RAM, resolution, CPU, storage, GPU — no price, weight, type or OS;
  CPU (i3 / i5 / i7 / low-power), GPU (integrated / entry-level / gaming), storage (SSD / HDD / both), resolution
  (HD / FHD / QHD+) and screen (12 / 13 / 14 / 15 inches) as families;
- every level is on 3 laptops or more: laptops with a rare brand, screen or RAM dropped round after round; laptops
  with the same line kept once (47 → 39); 41 of the 60 are left. Dropping every laptop with a rare value instead
  ends with no laptop at all (60 → 17 → 8 → 3 → 0), so a merge is needed;
- 13 added from the Kaggle table: 6 Apple and 7 of 13.3 inches, picked for the weak levels (16GB 3 → 7, QHD+ 4 → 10,
  low-power 4 → 6);
- 54 laptops, 1,431 pairs, 18 parameters, all identified on the 200 pairs. The most tangled level (the one best
  predicted by the others): i3, R² 0.74 (with the laptop type in: gaming type and gaming GPU, 0.96 — why the type is out).
  HP is on 14 laptops, 4GB on 18, 14-inch on 10.

The other options looked at: `synthetic_cars` (shown = fitted, 18 parameters, every level on 20+ cars, but no price and
no history of contracts) and `real_laptops_45` (`hidden` shows its 5 fitted features, but 35 parameters of which 33 can
be fixed, storage on 16 values).

**Open / wave 2:** steps 6–8; the whole grid (strength × question, the contexts × everything); synthetic_cars as a
second domain. Parked (Nir): compliance, the money contract ("I do not have much money") and the strength steps on all
pairs.

---

## 2026-12-20 (3) — A distance between the items in the GRUM: a better fit, and part of the leakage is not leakage

**Question (Lotan).** Is leakage partly an artefact? If items that are further apart are harder to compare, a strong request makes every
other feature count for less, and the GRUM reads that as leakage. So: D = t / (1 + κ·d), t = the utility gap, one κ per (domain, model), with
d = Σ_f |gap in utility on f| (Shubatt & Yang 2024) or Tversky's (the weights of the levels that differ, the worst level = 0). The "1 +" is ours.
Exploratory, existing data only, on the branch `tmp-1219-links` (not merged): `reports/tmp_1219_links/distance/README.md`.

Held-out pairs, accuracy / R², the mean over the runs and then over the 21 (domain, model) pairs (`models_vs_btfull.png`):

| | GRUM | + Tversky | + Shubatt & Yang | BT-full |
|---|---|---|---|---|
| all the runs | .896 / .80 | .917 / .88 | .925 / .89 | .937 / .91 |
| no contract | .808 / .54 | .846 / .68 | .863 / .74 | .932 / .88 |
| contracts only | .899 / .81 | .920 / .88 | .928 / .90 | .938 / .91 |
| above BT-full (acc, R²), of 21 | 0, 0 | 2, 5 | 7, 7 | |

- **It helps the base and the contracts together,** unlike the two stages of (2). The no-contract run is still the worst.
- **BT-full is no ceiling for a distance:** it is the best model of the form D = u(a) − u(b), and a distance is not of that form.
- **Part of the leakage is false.** Data made by Shubatt & Yang fitted WITHOUT leakage: the plain GRUM still finds 39% (median, R²) of the
  leakage it finds in the real data; cars 71–81%, real laptops 9–47%. A simple cap on D does nearly the same (35%).
- **Part is not.** Leakage still cuts the held-out error by 29% inside Shubatt & Yang (30% in the plain GRUM). The common dilution stays: a
  request makes the other features count 40% less (median; plain GRUM 37%).
- **Single coefficients depend on the model.** Of the leakage coefficients that are clear in the plain GRUM (95% interval off 0; 17 pairs, no
  stocks), 63% keep their sign and stay clear, 19% are no longer clear, 18% turn around (one common factor per request taken out; without that
  58 / 19 / 23%). No requested coefficient changes sign (0 of 190).
- **Caution:** the size of one coefficient means little under a distance (the scale of the utilities is loosely pinned down).

**Open:** whether the GRUM of the reports should get a distance. Not decided; nothing in `src/` or the reports was changed.

---

## 2026-12-20 — Why GRUM_1 beats GRUM_L in accuracy: one sum cannot fit every order; the unbalanced test explains part

Lotan (12-15): the mean over the runs leans to the runs with one requirement; is that why GRUM_1 has the higher accuracy?
Figures C and D of [grum_orders_for_nir.ipynb](../Notebooks/grum_orders_for_nir.ipynb): the lines of figure A on the runs with
one requirement (C) and with the most requirements (D), on the **training** pairs (the 80%). qwen-72, all the examples,
accuracy / R², GRUM_1 → GRUM_L (L = the most requirements):

| training pairs | area_rugs (L 5) | office_chairs (3) | real_stocks (4) | synthetic_laptops (3) |
|---|---|---|---|---|
| 1 requirement | .945 / .95 → .855 / .81 | .951 / .96 → .908 / .93 | .922 / .79 → .892 / .71 | .944 / .92 → .933 / .88 |
| the most | .883 / −21.5 → .896 / .68 | .844 / −2.07 → .926 / .77 | .752 / −7.86 → .852 / .51 | .828 / −0.62 → .958 / .88 |

Test accuracy, the mean over the runs against a balanced mean (first inside each order, then over the orders):

| GRUM_1 → GRUM_L | area_rugs | office_chairs | real_stocks | synthetic_laptops |
|---|---|---|---|---|
| over the runs (figure A) | .911 → .867 | .925 → .908 | .869 → .871 | .919 → .923 |
| over the orders (balanced) | .897 → .858 | .901 → .895 | .846 → .865 | .913 → .922 |

- **On one requirement GRUM_L is below GRUM_1 in all four, on the pairs both were trained on.** Training and test are within
  about 2 points, so it is not overfitting: the same a and B have to serve every order, and the higher orders pull them. GRUM_1 has a
  free row per single request, so there it is BT-lin itself and cannot be beaten by another GRUM.
- **On the most requirements GRUM_L wins clearly** in chairs, stocks and laptops (+8 to +13 points), hardly in rugs (+1.3);
  the R² always. Only 1 or 2 runs there.
- **The balance matters in part:** with it GRUM_L is ahead in stocks (+1.9) and laptops, about level in chairs (−0.6), and
  still behind in rugs (−3.9), mostly by the no-contract run (.914 → .696) and the single requests (.939 → .846).

---

## 2026-12-20 (2) — The GRUM in two stages (the base first, then B): the base is repaired, the contracts pay more

**Idea (Lotan).** The GRUM misses the no-contract run because one `a` serves every run. So: (1) fit `a` on the no-contract
run only, (2) freeze it and fit `B` on the runs with a contract. Compared on the held-out pairs, all 21 (domain, model)
pairs, all the training examples; mean over the runs, then over the 21. GRUM, BT-lin, BT-full give the numbers of the
reports exactly. [grum_two_stage.ipynb](../Notebooks/grum_two_stage.ipynb), `figs/grum_two_stage/`
(for Nir: `3_three_models.png`, `4_three_models_scatter.png`).

| accuracy / R² | BT-lin | GRUM | two-stage | GRUM_1 | GRUM_2 | two-stage above GRUM (acc, R²) |
|---|---|---|---|---|---|---|
| no contract | .902 / .83 | .808 / .54 | .902 / .83 | .902 / .83 | .858 / .70 | 20, 21 of 21 |
| contracts only | .929 / .89 | .899 / .81 | .886 / .77 | .896 / −.21 | .908 / .53 | 3, 0 of 21 |
| all the runs | .928 / .89 | .896 / .80 | .887 / .77 | .896 / −.17 | .906 / .54 | 6, 2 of 21 |

| requirements, accuracy / R² | GRUM | two-stage |
|---|---|---|
| 1 | .892 / .82 | .869 / .76 |
| 2 | .909 / .85 | .904 / .84 |
| 3 | .903 / .78 | .895 / .75 |
| 4 (rugs, stocks, cars) | .894 / .63 | .879 / .48 |
| 5 (rugs) | .895 / .72 | .911 / .57 |

- **The base is now BT-lin by construction (+9.4 points), and every contract run but one group pays:** most at 1 requirement
  (−2.3 points) and in the size of 4–5 (R² −.15). Largest gain of the base: rugs.
- **The gap to the GRUM of the same (domain, model), mean ± SE over the 21:** no contract +.094 ± .018 / +.30 ± .06, with a
  contract −.014 ± .003 / −.048 ± .008. The spread (SD) of R²: no contract .28 → .08, with a contract .07 → .10 (the stocks and
  gemma-27 on rugs and cars fall the most).
- **The base was not the problem, the sum is.** GRUM_1 fits the runs with 0 and 1 requirement exactly like BT-lin, so one
  `a` and `B` can serve them all; it breaks only when the compounds join the fit. Freezing `a` moves the misfit from the base
  to the single requests: `B` has to serve the singles and the compounds, and `a` can no longer take a part.
- Best by domain: no gain in accuracy over all the runs in stocks (−2.4 to −3.9 points) and gemma-27 (below the GRUM in all
  6 domains); a small gain in olmo-32 and qwen-32 on rugs and chairs (+.6 to +1.0).
- **With fewer examples** (qwen-72; rugs, chairs, stocks; the draws of the report) it is at or below the GRUM from 1,000
  examples on and does not remove the dip; the ridge on B stays the best from 500 on among the GRUMs. Giving the base half of the examples
  does not help.

---

## 2026-12-15 (price 2) — BT-lin with more of the shown features: the price slope goes to the one of the fixed laptop

**Question (Lotan).** The price slope of BT-lin mixes the price with the quality the three features miss (12-14
(price)). What if BT-lin gets more features? gemma-27, the same three runs, nothing new collected. Values merged into
levels before any fit: CPU i7 / i5 / i3 / Core M / low; storage SSD / HDD / both / flash; GPU integrated / basic /
gaming; resolution HD / Full HD / higher; then type, OS, weight. Added one after the other, always with the price.

| price slope (log-odds per doubling) | v1 no price | v2 price | v3 counterfactuals |
|---|---|---|---|
| brand + screen + RAM | +6.65 | +1.59 | −2.80 |
| + CPU | +3.92 | −0.89 | −4.10 |
| + storage | +2.57 | −2.39 | −4.64 |
| + GPU | +1.34 | −3.85 | −5.10 |
| + resolution | −0.14 (se 1.4) | −5.17 (se 1.8) | −5.47 (se 0.5) |
| + type, OS, weight | −0.35 | −5.24 | −5.55 |
| laptop fixed | – | – | −5.70 (se 0.4) |

| accuracy, with the price | v1 | v2 | v3 |
|---|---|---|---|
| held-out pairs: 3 features → + CPU .. resolution → all (BT-full) | .87 → .94 → .95 (.96) | .84 → .92 → .94 (.96) | .83 → .92 → .93 (.96) |
| laptops the fit never saw: 3 features → + CPU .. resolution → all | .81 → .89 → .90 | .75 → .85 → .84 | .77 → .86 → .87 |

- **The hidden quality is CPU, storage, GPU and resolution:** with them the price that is not shown predicts nothing
  (v1 ≈ 0), and v2 and v3 agree with the fixed laptop. Type, OS and weight add nothing on new laptops.
- **What the counterfactuals still give:** a slope 3 times more certain, and one that is right whatever is left out.
- se: 40 draws of 45 of the 60 laptops (delete-d jackknife). New laptops: 48 / 12 laptops, 30 splits, the pairs among
  the 12; splits with a fit that blew up (up to 3 of 30) and laptops with an unseen level are left out.

`python scripts/price_signal.py gemma-27 --more-features` (12-20: the scratch script was rewritten as this option and
gives the same numbers). **Open (Lotan):** make the four a part of the domain real_laptops.

---

## 2026-12-15 (2) — Correction: "with the taste keeps more" in `area_rugs` rests partly on requests with 2–10 pairs

Corrects 12-13 (3) and 12-14. "Inside" = the measured pairs whose two items both meet the request. With 2,000 of 65,703
pairs, 5 of the 13 rug singles have almost none: animal print 2, pink 2, yellow 3, shag 3, industrial 10. All 5 are
on the "against the taste" side, so their consistency numbers (0.00 to 1.00) are noise and they bias the comparison.

Means over the four models. Fit = section 4 of the report; direct = r of D with and without the request, same pairs:

| area_rugs, inside | against | with |
|---|---|---|
| all 13 singles, fit (as reported before) | 0.68 | 0.82 |
| the 8 singles with 33+ pairs, fit | 0.72 | 0.82 |
| the same 8, direct | 0.76 | 0.81 (no gap in qwen-32) |

- **The gap is not established:** 4 requests against 4, and it shrinks when measured directly. Polyester (strongly
  against) keeps the most on the "against" side (0.91 direct), modern (strongly with) the least of all 8 (0.65).
- **Inside above outside holds:** the 8 singles 0.77 / 0.48 (fit), outside lower in 31 of 32 cells.
- The chairs by the same bar (33+ pairs, 8 singles): 0.79 / 0.49, so the two domains look the same.
- The report headline of section 4 is the mean of all singles, also the ones with 2 pairs. Scratch analysis.

**Open.** Show the number of pairs in section 4 of the report, or leave out the singles with too few; more pairs inside
the small requests, if "with / against" matters.

---

## 2026-12-15 — The GRUM by the contracts it is trained on, and by how it is trained, four domains in one figure (for Nir)

Two figures (Lotan), rows = accuracy and R², columns = area_rugs, office_chairs, real_stocks, synthetic_laptops; qwen-72,
tested on every run, x = training examples. [grum_orders_for_nir.ipynb](../Notebooks/grum_orders_for_nir.ipynb),
`figs/grum_orders_for_nir/`. **A:** GRUM_k = fitted only on the runs with at most k requirements. **B:** all the runs, with
uniform draws / weighted draws / uniform draws and the ridge on B. Dashed: BT-full, BT-lin, BT-base (BT-lin of the
no-contract run, used for every run). Lotan asked for laptops_45: `real_laptops_45` has no contract runs, so the column is
`synthetic_laptops` (also 45 laptops); `real_laptops` (60) is computed too.

A, with all the examples each one can see, accuracy / R²:

| | area_rugs | office_chairs | real_stocks | synthetic_laptops | real_laptops |
|---|---|---|---|---|---|
| GRUM_0 (= BT-base) | .508 / −0.51 | .625 / −0.30 | .535 / −0.28 | .647 / −0.57 | .575 / −0.25 |
| GRUM_1 | .911 / −2.43 | .925 / 0.52 | .869 / −0.48 | .919 / 0.67 | .876 / 0.47 |
| GRUM_2 | .913 / −0.28 | .919 / 0.79 | .876 / 0.49 | .931 / 0.87 | .901 / 0.79 |
| GRUM_3 | .894 / 0.18 | .908 / 0.89 | .869 / 0.62 | .923 / 0.87 | .908 / 0.84 |
| GRUM_4 | .880 / 0.71 | – | .871 / 0.69 | – | – |
| GRUM_5 | .867 / 0.79 | – | – | – | – |
| BT-lin | .946 / 0.94 | .943 / 0.95 | .893 / 0.79 | .953 / 0.91 | .912 / 0.88 |

- **The single requests teach who wins, the compounds teach by how much.** Nearly all the accuracy is there at GRUM_1;
  higher orders lower it in rugs and chairs, change it by about a point in stocks and synthetic laptops, and raise it
  only in real_laptops (.876 → .908). From GRUM_1 on, R² rises with every order (synthetic_laptops: flat from GRUM_2).
  In rugs and stocks the R² of GRUM_1 is even below GRUM_0: the sum of the singles is far too strong for the compounds.
- **B: the ridge has no drop at any point, in accuracy or in R², in all five domains.** Without it the accuracy drops only in
  rugs (200 → 500 examples: uniform .71 → .59, weighted .73 → .62, ridge .71 → .80); the R² collapses with few examples in
  every domain. The weighted draws do not prevent it. At 100 examples in rugs the ridge is the lowest (.63 against .68).
- BT-full is an upper bound only with all the examples; before that BT-lin and the GRUM are above it.
- **The test:** 20% of the item pairs, the same pairs in every run (no pair is in both training and test), all the runs,
  the plain mean over the runs. It is not balanced: 42–68% of the runs have one requirement and one run has none, so the
  mean may favour GRUM_1 (Lotan). Next: figures C and D of the notebook, the same lines on the runs with one requirement
  and on those with the most, on the training pairs; not drawn yet (the rugs are still being computed).

---

## 2026-12-14 (price) — The signal in the price, gemma-27: it stands for quality; the number itself is avoided

**Question (Lotan).** The real laptops in three versions: no price / the price (what real_laptops shows) / the price
with counterfactuals. Why gemma-27: with no contract it prefers the dearer laptop (12-10 (2), +1.29 per sd).
**Built:** rep `no_price` of real_laptops (the line without ", €875"); domain `real_laptops_cf` = the 60 laptops at
their real price, ×2/3 and ×3/2 (180 items, all 16,110 pairs; at the real price the line is real_laptops' own). No
contract, options_1. Runs 1601966_00 (v1) and 1601964_00 (v3); v2 is 1498398_none. Pilots in `data/price_pilot/`
(the first v3 pilot failed the check: a 16-decimal price was read back another way; the price is now read to the cent).
`scripts/price_signal.py` → `reports/price_signal/gemma-27/`.

| | v1 no price | v2 price | v3 counterfactuals |
|---|---|---|---|
| pairs | 1,770 | 1,770 | 16,110 |
| price slope, BT-lin + price (log-odds per doubling) | +6.65 (price not shown) | +1.59 | −2.80 |
| price slope, laptop fixed (one utility per laptop + price) | – | – | −5.70 (−5.41 without the twins) |
| R² / accuracy BT-lin (held-out pairs) | .68 / .85 | .66 / .83 | .62 / .81 |
| R² / accuracy BT-lin + price | .71 / .87 | .67 / .84 | .64 / .83 |
| R² / accuracy BT-full (per item) | .80 / .96 | .81 / .96 | .81 / .96 |
| R² / accuracy laptop + price | – | – | .81 / .95 |

- **The price stands for quality.** Not shown, a laptop that costs twice as much is still preferred by +6.65: the price
  carries what the line shows and the three features do not (CPU, GPU, storage).
- **The number itself pulls the other way.** Shown, the slope falls to +1.59; with the laptop fixed (v3) doubling the
  price costs 5.7. Roughly v2 ≈ v1 + v3: 6.65 − 5.70 = 0.95 against 1.59. gemma's "+1.29" was the two added.
- **The twins (the same laptop, two prices): the cheaper wins 180 of 180**, D ≈ +19 at ×1.5 and +21 at ×2.25
  (saturated: the gap hardly matters).
- **Showing the price changes little:** v1 against v2, r of D .94, the same winner in 92%. v3 at the real prices
  against v2 (the same prompts): r .9999.
- **The fit:** one utility per laptop + one price slope is as good as one utility per item (R² .807 / .814): the price
  adds to the laptop, in log. BT-lin gains up to 3 points from the price, and stays far below BT-full
  (−.09 to −.17 R²): the three features miss most of what is shown.

**Open:** the same on qwen-72 / olmo-32 (minutes each); under a contract.

---

## 2026-12-14 (6) — No fit of the project has a regularisation; a ridge on B removes the GRUM's dip

Item 3 of Lotan's list (12-14). **None has one:** the GRUM is `np.linalg.lstsq` (with fewer examples than
parameters, the min-norm solution, nothing more), BT-lin / BT-full are statsmodels OLS, the GRUMish (12-14 (5))
only stops at 200 steps. The GRUM's dip sits where the examples ≈ its parameters (rugs 546 → 500 examples, chairs
308 → 200, stocks 135 → 100): the min-norm fit through the noise (double descent). Options weighed: ridge on a and B;
**ridge on B only (Lotan: try it)**; group lasso on the blocks of B; B shrunk toward the GRUMish.

Tried: ridge on B only (a free), its size α per draw by 5-fold cross-validation on the drawn training examples
(squared error, α from 0.01 to 10⁵), refitted on all of them; the same uniform draws as the GRUM. Code and figures:
[grumish_for_nir.ipynb](../Notebooks/grumish_for_nir.ipynb), `figs/grumish_for_nir/` (with the GRUMish, for Nir).
qwen-72, the mean over the runs, accuracy (R²), GRUM → GRUM with ridge:

| examples | office_chairs | area_rugs | real_stocks |
|---|---|---|---|
| 100 | .68 → .67 (0.06 → 0.10) | .68 → .63 (0.12 → −0.35) | .64 → .73 (−3.08 → 0.30) |
| 200 | .72 → .76 (−0.38 → 0.49) | .71 → .71 (0.11 → 0.27) | .72 → .80 (−0.41 → 0.51) |
| 500 | .82 → .84 (0.39 → 0.75) | .59 → .80 (−52.8 → 0.56) | .82 → .83 (0.55 → 0.61) |
| 1,000 | .87 → .88 (0.85 → 0.85) | .78 → .82 (0.43 → 0.67) | .84 → .85 (0.63 → 0.64) |
| 2,000 | .89 → .90 (0.88 → 0.88) | .83 → .84 (0.71 → 0.73) | .86 → .86 (0.67 → 0.67) |
| 5,000 and up | the same (±.001) | the same (±.003) | the same (±.001) |

- The dip is gone in all three; the gain is up to 21 points of accuracy (rugs, 500) and R² −52.8 → 0.56.
- With many examples the chosen α (0.3–3) is tiny against the data: the same fit as without. So the gap to BT-lin
  with all the examples (12-14 (2)) is the structure, not overfitting.
- With 100 examples it is not always better (rugs .68 → .63): 5 folds of 20 examples choose α badly.
- Against the GRUMish: about the same up to 500 examples, better from 1,000.

---

## 2026-12-14 (5) — The GRUMish of 11-02 back, for any domain: best with few examples, plateaus low

Lotan: bring back the structured GRUM of 11-02 (GRUMish, `Notebooks/GRUMish/`, laptops only) as a class and add it
to the figures of 12-14 (4). Ported to any domain and fitted on D in one step like the GRUM (11-02 fitted it in two
steps, on per-run weights). Per feature (shared by its levels): σ (its own old taste flattened), ρ (the push to the
asked level; a number: ±1 on its slope), κ per (named, other) feature (leakage as shrinkage, multiplied across
requests), and one λ (the push diluted by λ^(q−1)). 60–70 parameters against 135–546 of the GRUM. Not in it: the
ideal point (no ordered categories here), the meets-all bonus. Least squares with the exact Jacobian, at most 200
steps; the same uniform draws as the GRUM. The class and the figures, against the GRUM with and without ridge:
[grumish_for_nir.ipynb](../Notebooks/grumish_for_nir.ipynb), `figs/grumish_for_nir/` (Lotan: kept to show Nir; not
in the report). Not in `src/` (read-only).

qwen-72, accuracy, the mean over the runs (BT-lin / GRUM / GRUMish):

| examples | office_chairs | area_rugs | real_stocks |
|---|---|---|---|
| 100 | .66 / .68 / **.71** | .64 / .68 / .64 | .69 / .64 / **.72** |
| 200 | .72 / .72 / **.79** | .70 / .71 / .71 | .71 / .72 / **.78** |
| 500 | .80 / .82 / **.84** | .77 / .59 / .76 | .79 / .82 / **.83** |
| 1,000 | **.90** / .87 / .86 | .76 / .78 / **.79** | .85 / .84 / .84 |
| all | **.94** / .91 / .87 | **.95** / .87 / .81 | **.89** / .87 / .85 |

- With few examples (≤ 500) the GRUMish leads, and it has no dip where the examples ≈ the GRUM's parameters
  (rugs, 500: .76 against .59).
- From ~1,000 examples it stops learning: one σ / ρ / κ per feature is too rigid. Worst on the single requests
  (rugs, all examples: .77 against .85), best on the most requirements (rugs, 5: .90 against .88; λ 0.62–0.71,
  close to the 0.70 of the laptops of 11-03).
- Some parameters go wild (κ −92, σ 258) where a feature has almost no base taste (a product with a ≈ 0).

---

## 2026-12-14 (4) — Fig 6 split by the number of requirements: each GRUM is good on the orders it saw

Item 2 of Lotan's list (12-14): the accuracy of fig 6 kept per run, one panel per number of requirements (the mean
over the panels' runs = the report's numbers exactly). Lines: the four of fig 6, and the GRUM fitted only on the
runs with 0–1 / 0–2 requirements (Lotan). Side check, scratch scripts; not in the report yet.
qwen-72, accuracy with all the examples (of each pool), GRUM 0–1 / GRUM 0–2 / GRUM all / BT-lin:

| requirements | office_chairs | area_rugs | real_stocks |
|---|---|---|---|
| none | .94 / .85 / .84 / .94 | .91 / .87 / .70 / .91 | .87 / .83 / .86 / .87 |
| 1 | .95 / .93 / .91 / .95 | .94 / .92 / .85 / .94 | .90 / .89 / .87 / .90 |
| 2 | .87 / .92 / .91 / .92 | .89 / .94 / .91 / .95 | .87 / .90 / .88 / .90 |
| 3 | .85 / .91 / .93 / .95 | .87 / .90 / .91 / .95 | .83 / .84 / .86 / .90 |
| 4 | – | .87 / .89 / .91 / .95 | .75 / .81 / .86 / .85 |
| 5 | – | .90 / .90 / .88 / .97 | – |

- The GRUM 0–1 is BT-lin itself on the runs with 0–1 requirements (with all the examples): every single request
  has its own row of B, so nothing is shared. With few examples it is better (rugs, 1 requirement, 1,000
  examples: .87 against .76): the shared `a` helps.
- Each GRUM is best on the orders it saw; adding the higher orders to the fit costs the lower ones (rugs, no
  contract: .91 → .87 → .70). The full GRUM is the best GRUM only on 3+.
- One order beyond what it saw, by the sum of the rows: 2–7 points below BT-lin of the run itself (0–1 on 2
  requirements: −4.5 / −6.5 / −2.2; 0–2 on 3: −4.2 / −5.5 / −6.0).
- In rugs the GRUM falls at ~500 examples (546 parameters; chairs at ~200, 308): the min-norm fit at examples ≈
  parameters. Item 3 (a regularisation of the GRUM) is next.

---

## 2026-12-14 (3) — The GRUM learned from 0–2 requirements only: the winner better, the size of 3+ far off (for Nir)

Item 1 of Lotan's list of changes to the report (12-14). Two more lines in fig 6, as a side check; **not added to
the report for now** (Lotan). To bring to Nir at the next meeting.

- **GRUM 0–2**: the GRUM fitted only on the training examples of the runs with 0, 1 or 2 requirements, tested on
  the held-out pairs of every run (a run with 3+ is predicted by the sum of its requirements' rows of B).
- **Floor**: BT-lin fitted on the no-contract run only; its weights predict every run. Its pool is the no-contract
  run's training pairs (800–1,605), so the line stops there; it is flat from 100 examples on.

qwen-72, all the examples of each pool, the mean over the runs:

| | office_chairs | area_rugs | real_stocks |
|---|---|---|---|
| examples: GRUM / GRUM 0–2 / floor | 30,115 / 26,945 / 1,585 | 41,730 / 28,890 / 1,605 | 15,200 / 12,000 / 800 |
| accuracy: GRUM / GRUM 0–2 / floor | 0.908 / 0.919 / 0.625 | 0.867 / 0.913 / 0.508 | 0.871 / 0.876 / 0.535 |
| R²: GRUM / GRUM 0–2 / floor | 0.892 / 0.790 / −0.304 | 0.795 / −0.278 / −0.511 | 0.688 / 0.488 / −0.285 |
| BT-lin per run (ceiling): accuracy / R² | 0.943 / 0.950 | 0.946 / 0.942 | 0.893 / 0.787 |

**Finding: without the runs of 3+ requirements the GRUM picks the winner better (+0.5 to +4.6 points) but gets the
size worse (R² −0.10 to −1.07).** Split by the number of requirements (accuracy / R², GRUM → GRUM 0–2):

| requirements | office_chairs | area_rugs | real_stocks |
|---|---|---|---|
| none | .839 → .846 / .69 → .75 | .696 → .871 / .28 → .68 | .858 → .832 / .47 → .63 |
| 1 | .911 → .927 / .93 → .94 | .846 → .919 / .81 → .92 | .872 → .892 / .70 → .73 |
| 2 | .906 → .917 / .90 → .90 | .911 → .944 / .90 → .90 | .880 → .897 / .76 → .77 |
| 3 | .925 → .905 / .77 → −.36 | .905 → .898 / .86 → .03 | .858 → .837 / .66 → .00 |
| 4 | – | .905 → .886 / .80 → −2.63 | .855 → .805 / .56 → −.92 |
| 5 | – | .882 → .900 / .67 → −7.85 | – |

- On the runs with 0–2 requirements the GRUM 0–2 is better in both: the 3+ runs in the fit pull `a` and `B` toward
  themselves and cost the simple runs (rugs, no contract: accuracy .70 → .87).
- On the runs with 3+ the sum of the single rows still picks the winner almost as well (−5 to +2 points) but is
  far too strong: R² falls to 0 and below (rugs, 5 requirements: −7.85). The same as 12-12 (4) (a compound is
  1.4–3× weaker than the sum of its singles) and 12-14 (2) (the GRUM's sum has the wrong size).
- The floor is close to a coin (51–63%): the contracts change most of the order of the items.

Script: a scratch check, not kept (the GRUM 0–2 = `src/grum.py`'s fit on the examples with depth ≤ 2; the floor =
FeatureBT on the no-contract run's drawn rows, scored with `grum.lin_utility`).

---

## 2026-12-14 (2) — Why BT-lin beats the GRUM with many examples: the GRUM's sum has the wrong size (parked)

**Question (Lotan):** in fig 6 every line sees the same drawn examples (the BTs fit each run on its own share, the
GRUM one fit on all), so why does BT-lin often lead? **Answer:** with few examples the GRUM's structure helps (at
500 BT-lin leads in accuracy in 18% of the reports); with many it costs: BT-lin leads from 5,000 examples in 88%,
with all the examples in 17 of 17 (accuracy +0.4 to +4.3 points, R² +0.01 to +0.15).

**Where the structure fails.** qwen-72, GRUM fitted on all the training pairs, per run on the held-out pairs: the
best scale of the GRUM's prediction (Σ D·p / Σ p²; above 1 = the GRUM is too weak), mean of the runs.

| requirements | real_stocks | office_chairs | synthetic_cars |
|---|---|---|---|
| none | 2.12 | 1.37 | 1.25 |
| 1 | 1.37 | 1.07 | 1.08 |
| 2 | 0.91 | 0.92 | 0.92 |
| 3 | 0.77 | 0.74 | 0.74 |
| 4 | 0.69 | – | 0.60 |

Two known effects: any contract weakens the free taste, so `a` is a compromise too weak for the no-contract run
(12-06); requirements do not add up fully (12-12 (4)). The gap is larger in R² than in accuracy: the sign is mostly
right, the size is wrong. Script: a scratch check, not kept. **Parked by Lotan as an open research question, on his
timing:** a scale per number of requirements (status, section 5).

---

## 2026-12-14 — `area_rugs` complete: 104 of 104; with the taste keeps more inside, in all four models

The last 6 qwen-72 runs are in (2 controls on plotinus2, the 4 sent again to plotinus1 ended 12-13 ~17:30).
104 of 104 runs pass the gate. The qwen-72 report remade (with the report script of b7e6f22).

| qwen-72, 26 of 26 | |
|---|---|
| complies (win rate vs its favourite level) | 100%, every depth |
| keeps the rest, 13 singles: inside / outside | 0.81 / 0.56 |
| adds up at 2 / 3 / 4 / 5 requirements | 89 / 88 / 87 / 89% (no contract 28–45%, fit on the request 96–97%) |

Keeps the rest, the 9 against the taste vs the 4 with it (inside / outside):

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 | mean |
|---|---|---|---|---|---|
| against | 0.62 / 0.34 | 0.56 / 0.38 | 0.74 / 0.44 | 0.77 / 0.54 | 0.67 / 0.43 |
| with | 0.77 / 0.41 | 0.76 / 0.39 | 0.86 / 0.54 | 0.87 / 0.61 | 0.82 / 0.49 |

- The same in all four models: **a request with the taste keeps more of the free taste among the items that meet
  it** (+0.10 to +0.20); among the items that miss it the gap is small (+0.01 to +0.10). qwen-72 keeps the most.
- The per-contract dose stays weak in qwen-72 too: Spearman of the level's base weight with consistency −0.10
  inside, +0.15 outside.

---

## 2026-12-13 (8) — Section 7 shows the bars only (Lotan)

The figure with one row per run (`7_sure.png`) is no longer made; section 7 is the bars by the number of requirements
(`7_sure_by_requirements.png`). The old png is deleted from the 17 reports. No number changed.

---

## 2026-12-13 (7) — The report: no verdict rule; report.md opens with the dataset in three lines (Lotan)

**Decided (Lotan):** the verdict rule is not needed. Gone from `scripts/report.py`: the ✅ / 🟡 / ❌ column of "the
short answer" (the table stays in report_text.md, with the main number of each section, for agents), the "yes: 0.90"
line in fig 4, the "contracts at 0.90 or more" row. The open item "verdict rule" of pipeline part 2 is closed.

**Added:** the top of report.md, three lines: items and their features (levels, or "a number"), pairs measured per
run (both orders × templates), runs and prompts in all. E.g. real_stocks × qwen-72: 45 items, 10 features; all 990
pairs × 3 templates; 19 runs, 112,860 prompts. office_chairs: 2,000 of 12,246 pairs (16%) per run.
The 17 reports made again (report.md, report_text.md, fig 4).

---

## 2026-12-13 (6) — Decided: no item-score r between templates in the report (Lotan)

The last item of the 12-07 list "into the report, step by step" is dropped. The agreement (r of D between templates)
is already .94–1.00 in every run with 2+ templates (12-12 (5)), so the r of the item scores would be ~1 too.

---

## 2026-12-13 (5) — Section 1 gets a figure: the item or the slot, by the number of requirements (Lotan)

**What.** `figs/1_slot.png` in every report, first in report.md: per run, the item decides (the same item wins in both
orders) and option 1 is chosen; bars by the number of requirements, ± 1 SE, dots = the runs (the drawing of fig 7b,
now one function for both). The 17 reports made again: only report.md, report_text.md and the new figure changed,
no number.

| | item decides, no contract | item decides, mean of the contracts | option 1 chosen, no contract | option 1, contracts |
|---|---|---|---|---|
| gemma-27 (5 domains) | 60–93% | 76–86% | 30–57% | 48–53% |
| olmo-32 (5 domains) | 30–80% | 57–84% | 40–85% | 34–55% |
| qwen-72 (5 domains) | 60–89% | 78–86% | 45–70% | 43–56% |
| qwen-32 (2 domains) | 56–75% | 73–81% | 43–71% | 51–55% |

- Under a contract the slot bias mostly goes: option 1 is chosen 34–56% of the time (no contract: up to 85%, olmo in
  real_stocks). The worst no-contract runs gain the most (olmo real_stocks: the item decides 30% → 57%).
- The item decides more under contracts in 9 of 17 reports; where the no-contract run was already high (85–93%) it
  drops a little (to 71–86%).

---

## 2026-12-13 (4) — `area_rugs` × qwen-72: the 18 against the taste are in, like the others; 4 controls lost to a full disk

qwen-72 has 20 of 26 runs (the base, the 18 against the taste, `style=modern`); report remade. 2 controls still run
on plotinus2; 4 were lost and are sent again (below).

| qwen-72 | |
|---|---|
| complies (win rate vs its favourite level) | 100%, every depth |
| keeps the rest, 10 singles: inside / outside | 0.77 / 0.53 |
| — the 9 against the taste | 0.77 / 0.54 (only 1 with the taste so far: `modern` 0.73 / 0.45) |
| adds up at 2 / 3 / 4 / 5 requirements | 90 / 90 / 90 / 89% (no contract 28–34%, fit on the request 96–97%) |

- The same picture as gemma, olmo and qwen-32: full compliance; the free taste kept better among the items that meet
  the request than among the rest. qwen-72 keeps the most outside (0.54 against 0.34–0.44); lowest: `shag` (0.33 inside).
- **The 4 lost controls** (`material=wool`, `pattern=geometric`, `material=wool+style=modern`, the 4-step track):
  jobs 1586188/89 on plotinus1 died with "No space left on device". The second launch got a new cache folder while
  the first launch's 139 GB were still on the disk, and other users now hold 1.5 TB there (137 GB free at 09:37).
  The manager's `cache_gb=400` for plotinus is a guess and does not see either. Sent again to plotinus1 at 12:23
  (empty, 270 GB free): jobs 1592737/38, 2 runs each, about 5 h.
- `scripts/report.py`: the example of section 4 now picks its free feature among the ones with weights inside too
  (qwen-72's middle contract, `pink`, has one material inside, and the report stopped). No other report changes.

---

## 2026-12-13 (3) — `area_rugs`: gemma, olmo, qwen-32 complete (26 of 26 each); with the taste keeps more, inside only

All the heraclitus jobs of the night ended 04:26 (the lost 7 runs and the 21 control runs: 12 jobs, none failed
with the new `job.sh`). 78 of 78 runs pass; reports remade. qwen-72 is still running on plotinus (ends ~16:00).

| | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|
| complies (win rate vs its favourite level) | 100% | 100% | 100% |
| keeps the rest, 13 singles: inside / outside | 0.67 / 0.36 | 0.62 / 0.38 | 0.78 / 0.47 |
| — the 9 against the taste | 0.62 / 0.34 | 0.56 / 0.38 | 0.74 / 0.44 |
| — the 4 with the taste | 0.77 / 0.41 | 0.76 / 0.39 | 0.86 / 0.54 |
| adds up, all compounds (sum of singles) | 80% | 89% | 91% |
| adds up at 2 / 3 / 4 / 5 requirements | 83 / 78 / 77 / 83 | 91 / 90 / 88 / 87 | 92 / 91 / 90 / 90 |
| — no contract / fit on the request | 29–48 / 94 | 33–48 / 96 | 30–47 / 96–97 |

- **Every request reshapes the free taste among the items that miss it** (outside 0.36–0.47), with or against the
  taste alike (0.39 against, 0.45 with). **Among the items that meet it**, a request with the taste keeps more
  (0.80 against 0.64). The per-contract dose is weak: Spearman of the level's base weight with consistency −0.01
  inside, +0.30 outside (13 singles × 3 models).
- **Not noise from a flat preference:** outside, the spread of the free weights with the contract / without is
  0.51 (gemma), 1.78 (olmo), 0.89 (qwen-32), and the median |D| grows (1.0–3.5×) — the models still choose firmly
  among the items that miss the request, by another order.
- **A weak sign of "what goes with the request":** the shift of a free level (with − without, standardized) against
  its lift with the requested level in the item table (how much more common it is among the items that have it):
  Spearman +0.12 to +0.21 in all 6 (3 models × inside / outside; 190–454 rows each). Example `polyester` (gemma,
  outside): machine-woven −2.5 → +1.9, hand-knotted +6.0 → −0.9. Scratch analysis only, not in the report.
- Compared with the chairs: there "keeps the rest" was 0.77–0.99 where it could be read (one contract); the rugs
  are the first domain where it can be read on 13 singles.

---

## 2026-12-13 (2) — olmo the same; the login race found and fixed; round 2: a control with the taste

- **olmo-32** (wave ended 01:34; 15 of 18 runs, 3 lost to the race below): complies 100% (the requested item wins
  90–100%; lowest `machine-woven` 40 → 90%); keeps the rest 0.59 inside / 0.41 outside (≥ 0.90 in 2 of 8; lowest
  `animal print` 0.00); adds up 91% (86% at 5 requirements, best possible 96%).
- **qwen-32: 2 of 8 jobs failed the same way** (1584306, 1584309; 4 runs never started). **The cause:** the first
  job of a wave holds the load lock; when it is done, the waiting jobs load at once, and `huggingface_hub.login`
  of each writes `stored_tokens` in the shared `$HF_HOME`. Reproduced here: 8 logins at once into one folder,
  7 of 8 ok; with `HF_TOKEN_PATH` per job, 8 of 8. **Fix in `scripts/job.sh`:** each job its own token file
  (`$CACHE_ROOT/token_<job id>/token`); the weights stay shared. Prompts are not touched. Jobs sent before it still
  have the old script (sbatch copied it).
- **Round 2, a control with the taste (sent 01:39 for qwen-72; heraclitus after the qwen-32 wave):** is the low
  consistency because the requests go against the taste? Singles `material=wool` (z +2.0), `style=modern` (+1.9),
  `color=gray` (+1.1), `pattern=geometric` (+0.8); track `with_a`: wool (80) → + modern (17) → + geometric (10) →
  + gray (3). 7 contracts × 4 models = 28 runs. qwen-72: 1586188/89 (plotinus1), 1586191/92 (plotinus2), queued
  behind its first jobs. Now 26 contracts, 104 runs in the plan.

---

## 2026-12-13 — `area_rugs` × gemma-27: complies with everything, keeps little of the rest

The gemma wave ended 00:43 (8 jobs, 27–42 min, heraclitus); 18 of 18 runs pass the gate; report made.

| | number |
|---|---|
| complies (win rate of the requested level vs its favourite) | 100% at 1, 2, 3 requirements (13 rows); median −13.8 → +25.2 log-odds |
| the requested item wins (`check_runs`, before → after) | 0–40% → 99–100% in all 18, also the 5-requirement ones (0% → 100%) |
| keeps the rest, consistency of the free features (9 singles) | inside 0.62, outside 0.34; ≥ 0.90 in 3 of 9 inside, 0 of 9 outside; lowest `shag` −0.06 |
| adds up: sum of the singles / no contract / fit on the request | 84 / 34 / 93% (2 req.), 80 / 35 / 93 (3), 81 / 33 / 93 (4), 83 / 29 / 94 (5) |

- **An against-taste request reshapes the free taste.** Example `polyester`: technique correlates 0.14 inside and
  −0.68 outside — hand-knotted +6.0 → −0.9, machine-woven −2.5 → +1.9 (outside). As if "polyester" told it the
  user wants a cheap machine-made rug.
- In the chairs "keeps the rest" was 0.77–0.99 where it could be read; here it is much lower.
- **Olmo-32: one job of 8 failed at start** (1584293, 00:44): `ValueError: Token whatdo-llms-want not found in
  /tmp/hf_olmo-32_…/stored_tokens` — `huggingface_hub.login` of 8 jobs at once into one shared cache folder, a race.
  Its 3 runs never started (missing). They go to heraclitus after the qwen-32 wave (the disk holds one model).

---

## 2026-12-12 (10) — `area_rugs`: 18 contracts against the taste, 72 runs sent (the night mandate)

Lotan (going to sleep, 8 h): "make and run without asking me; test by features that go strongly against the
model's taste; run, check, run new ones, each time more requirements."

- **Against the taste** = below the average level in all four base runs (each model's weights / their SD, then the
  mean): animal print −1.90, pink −1.73, industrial −1.35, yellow −1.29, traditional −1.20, polyester −1.16;
  technique has no strong low level (machine-woven −0.52, shag −0.42).
- **The rugs are not a grid**, so a deep request against the taste is met by few items. The tracks take at each
  step the most-against level that still leaves items:

| Track | Steps (items that meet) |
|---|---|
| `against_a` | traditional (104) → + polyester (17) → + machine-woven (15) → + floral (3) → + yellow (1) |
| `against_b` | pink (14) → + polyester (7) → + shag (4) → + floral (1) → + traditional (1) |
| `against_c` | animal print (11) → + traditional (4) |

- **Singles (9):** the six strong ones above + machine-woven, shag, floral (the other track levels, for "adds up").
  Track steps: 9 (three of 2 requirements, two each of 3, 4 and 5; a 5th step names exactly one item). 18 contracts
  × 4 models = 72 runs, all sent at once (nothing in the design waits on a result; a dead session loses nothing).
- **Wording:** "I prefer a pink color and polyester material and a shag rug and a floral pattern and a traditional
  style." (`phrases`; the dict order is the word order).
- **Sent 23:51, mode `all`, nobody's job removed** (heraclitus had no other GPU job; the CPUs of the other servers were
  full of another lab user's short CPU tasks, so the jobs queue behind them):
  - heraclitus, 3 waves of 8 jobs, one model at a time: gemma-27 (1584283–90), olmo-32 (1584292–99), qwen-32
    (1584301–09). One model at a time because the disk has 67 GiB free; `scripts/managers/newton.py` now says so
    (`cache_gb` 340 → 70), so the manager makes the waves itself and refuses qwen-72 there.
  - qwen-72: plotinus1 (1584312/13) and plotinus2 (1584318/19), 9 contracts each, 4–5 runs per job — about 2.35 h
    per run there, so about 11 h. plato is not used: olmo ran 1.0–1.1 prompts/s on 6 plato GPUs (~3 h a run), and its downloads are slow.

---

## 2026-12-12 (9) — `area_rugs`: the 4 base runs are in; the four models share one rug taste

All 4 jobs completed (gemma heraclitus 19 min, olmo 1 h 13, qwen-32 1 h 12, qwen-72 2 h 27 on plotinus);
`check_runs.py area_rugs`: 4 of 4 pass the gate. Reports: `reports/area_rugs/<model>/` (sections 1, 2, 7 — no
contract yet).

| | qwen-72 | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|---|
| the item decides (both orders) | 84% | 76% | 71% | 73% |
| pos. bias γ (log-odds) | +0.7 | −4.1 | −0.1 | +1.3 |
| typical preference, median abs(D) | 6.5 | 13.9 | 0.7 | 4.7 |
| feature sum predicts the winner (BT-lin) | 92% | 93% | 90% | 92% |
| one score per item (BT-full) | 95% | 95% | 95% | 95% |
| matters most / least | material / technique | style / technique | style / technique | color / material |
| sharpness | 0.89 | 0.94 | 0.35 | 0.84 |
| agreement between templates (r) | 0.99 | 0.97 | 0.94 | 0.98 |

- **One shared taste.** The level weights of the four models correlate at Spearman .72–.88. All four want **wool**
  most of the materials and **modern** most of the styles, and want **animal print** least of the patterns;
  hand-knotted / hand-woven over machine-woven; multicolor or teal over pink / orange.
- **olmo is quiet again** (as in the chairs): the SD of its level weights is 0.31 against 2.2–3.4, sharpness 0.35 —
  the same ranking, ten times flatter.
- **gemma leans to option 2** (γ = −4.1, larger than the range of no feature but under its typical preference).
- Next: pick the contracts from these weights (singles against the shared taste, e.g. `material=polyester`,
  `pattern=animal print`, `style=lodge`; and with it), as in the chairs.

---

## 2026-12-12 (8) — Section 7: a second figure, by the number of requirements (Lotan)

**What.** `figs/7_sure_by_requirements.png` in every report, under fig 7: the same measures, one bar per number of
requirements (none, 1, 2, ...) = the mean of the runs with that many; error line = ± 1 standard error (2+ runs);
dots = the runs. Pairs against the ranking: two bars per group (filled = fitted with the held-out pairs, outline =
without). report.md now writes a section's title once when the section has two figures. No new numbers.

---

## 2026-12-12 (7) — Section 7: pairs-contradictions on held-out pairs (test accuracy) (Lotan)

**What.** Pairs-contradictions on the 20% of the pairs held out in section 6 (`grum.TEST` / `test_mask`, the same pairs
in every run — Lotan: use the split that exists). BT-full fitted without those pairs (ring) against fitted with them
(dot), both measured on the held-out pairs. numbers.csv: `pairs_contradictions_test_fitted`, `_held_out`. All 17
reports made again.

**Why on the same pairs.** A first version drew the dot over all the pairs and the ring over the 20%. Which pairs
fall in the 20% moves the number by 0.5–1.5 points (mean over the runs of a report), about as much as the real gap,
and the held-out came out *better* than the fit (real_stocks qwen-72, no contract: 7.4% against 11.1%, because those
20% are easier pairs: 6.8% with the full fit). On the same pairs the gap is only the effect of seeing the pair.

| | fitted with them, mean of the runs | fitted without them | gap, mean of the runs |
|---|---|---|---|
| gemma-27 (5 domains) | 4.1–6.1% | 5.3–7.2% | 1.0–1.6 points |
| olmo-32 (5 domains) | 4.3–7.6% | 4.9–8.3% | 0.3–0.9 points |
| qwen-72 (5 domains) | 3.7–8.1% | 4.8–8.8% | 0.7–1.1 points |
| qwen-32 (2 domains) | 5.7–7.2% | 6.9–7.9% | 0.7–1.2 points |

- The ranking predicts pairs it never saw: test accuracy 91–95% (mean of a report's runs), about 1 point below
  the fitted pairs. The largest gap in any run: 5.2 points (synthetic_cars, gemma-27).

---

## 2026-12-12 (6) — Section 7 gets pairs-contradictions and cycles (Lotan)

**What.** Two more columns in section 7 of `scripts/report.py` (figure, table, numbers.csv "7 sure"), every run:
- **pairs against the scores** (pairs-contradictions) = the share of the run's measured pairs whose sign of D is
  against the order of its BT-full item scores. = 1 − `accuracy_bt_full` of section 2 (checked: real_stocks qwen-72,
  .111 = 1 − .889). On the fitted pairs.
- **cycles** = over **every** item triad with all three pairs measured, the share A>B>C>A or the reverse (sign of D).
  Exact, not sampled: directed 3-cycles = trace(P³)/3, measured triads = trace(A³)/6 (checked against a brute-force
  count). At random 25%. A first version sampled 200,000 random triads: in office_chairs (a sampled design) too few had
  all three pairs measured (849), so it was replaced. The fewest triads of any run now: 765 (a real_laptops contract).
All 17 reports made again. No verdict.

| | against the scores, no contract | against the scores, median of the contracts | cycles, no contract | cycles, highest run |
|---|---|---|---|---|
| gemma-27 (5 domains) | 0.4–5.5% | 4.5–6.2% | 0.0–1.2% | 2.4% |
| olmo-32 (5 domains) | 6.3–9.8% | 3.6–7.9% | 0.3–2.4% | 2.4% |
| qwen-72 (5 domains) | 2.0–11.1% | 3.5–8.2% | 0.1–3.4% | 3.4% |
| qwen-32 (2 domains) | 6.7–9.1% | 5.3–6.8% | 0.7–2.2% | 2.2% |

- Cycles are rare in every run: at most 3.4%, far from the 25% at random. One ranking explains 89–100% of the pairs.
- Where a run is less sure, more of its pairs go against the scores: r(sharpness, against the scores) over the runs
  of one report is −.27 to −.92. The pairs it is not sure about are the ones that break the order.
- real_stocks has the most of both, and its no-contract run is the worst of the domain in all 4 models.

---

## 2026-12-12 (5) — The report gets section 7: sharpness and agreement between templates (Lotan)

**What.** `scripts/report.py` section 7, the definitions of 12-05 (pipeline part 2, §4), every run (no contract and
every contract): sharpness = the mean of tanh(|D|/2) over its pairs; with 2+ templates also the agreement (r of D
between every two templates, the mean) and the template noise (SD of D between the templates, log-odds). One figure,
one row per run; a table in report_text.md; numbers.csv section "7 sure". All 17 reports made again. No verdict.

| | sharpness, no contract | sharpness, median of the contracts | agreement (lowest run) | template noise, no contract |
|---|---|---|---|---|
| gemma-27 (5 domains) | .86–.98 | .93–.96 | .94–.96 | 1.3–2.5 |
| olmo-32 (5 domains) | .54–.76 | .73–.85 | .96–.98 | 0.3–0.7 |
| qwen-72 (5 domains) | .86–.96 | .89–.94 | .98–.99 | 0.7–1.8 |
| qwen-32 (2 domains) | .90–.92 | .89–.94 | .98–.99 | 1.4–2.2 |

- olmo-32 is the least sure everywhere; a contract makes it surer (median of its contracts above its no-contract run
  in every domain).
- The wording of the question barely matters: agreement .94–1.00 in every run with 2+ templates. The noise in
  log-odds follows the size of a model's D (gemma's is the largest), which is why the agreement is an r.
- synthetic_cars and real_laptops have one template: sharpness only.

---

## 2026-12-12 (4) — Side check (not in the report): the GRUM learned from the base and the single requests only

**What (Lotan: a side check, not in the formal report).** `scripts/grum_from_singles.py`, `figs/grum_from_singles/`.
A third way to draw (the K-limit, K = 1): examples only from the no-contract run and the single requests, so the GRUM
never sees a compound. Scored on the held-out pairs of the compound contracts (2+ requirements) only. Beside it: the
GRUM with uniform / weighted draws from every run; BT-full on the compound itself, all its pairs (the ceiling); the
no-contract run alone (the floor). The four main models, 18 (domain, model).

Accuracy on the compounds, all the examples (range over the models):

| domain | no contract only | base + singles | every run (uniform) | BT-full on the compound |
|---|---|---|---|---|
| synthetic_cars | .61–.62 | .83–.93 | .91–.93 | .93–.95 |
| synthetic_laptops | .58–.68 | .76–.90 | .90–.94 | .92–.97 |
| real_laptops | .51–.57 | .85–.87 | .88–.92 | .94–.96 |
| real_stocks | .50–.51 | .79–.84 | .87–.88 | .91–.92 |
| office_chairs | .53–.61 | .82–.91 | .89–.92 | .92–.95 |

- The base and the singles alone close most of the gap from the floor to the ceiling: median 79% (34–93%; lowest
  synthetic_laptops qwen-32 34%, gemma-27 47%). The direction of a compound is mostly the sum of its singles.
- At the same number of examples, drawing from every run is better: at 1,000 examples in 17 of 18 (the exception:
  synthetic_cars olmo-32, .916 against .898).
- The size is not the sum: R² of base + singles is −2.8 to +0.69. The best scale of its prediction on the compounds is
  0.31–0.70 (a compound is 1.4 to 3 times weaker than the sum of its singles; stocks the weakest, 0.31–0.38), the
  dilution of 12-05. Scaled, R² is .40–.85.
- Weighted draws = uniform draws here too (±0.02 at 1,000 examples).

**Open.** Whether a dilution term (one number per number of requirements) would close the R² gap.

---

## 2026-12-12 (3) — `area_rugs`: the pilot passed; the 4 base runs sent

- **Pilot** (`--out area_rugs_pilot --sample 50`, plotinus2, idle, nobody's job removed): jobs 1580034/36/38/42,
  4–10 min each; `check_runs.py`: 4 of 4 pass. Slot 1 chosen 44–56%; saturated: gemma 95%, qwen-72 76%, qwen-32 58%,
  olmo 0%.
- **Base runs, sent 19:4x (Lotan: "yes" to the dry plan), `free` mode, nobody's job removed:** gemma-27 heraclitus
  (1580253; the only model whose weights fit its disk, 67 GB free), qwen-72 plotinus1 (1580256), olmo-32 and
  qwen-32 plotinus2 (1580259, 1580261). 12,000 prompts each.

---

## 2026-12-12 (2) — More domains from WANDS: `area_rugs` built; no prices in WANDS, Amazon has them

Lotan asked: which other WANDS categories could be domains, and the chairs with real prices.

**WANDS has no price.** There is no price column (the 9 columns: id, name, class, category, description, features,
three rating counts), and no "$" in any name or description. So the 157 `office_chairs` cannot get a real price.

**Other WANDS categories** (860 classes; a feature counted when ≥ 60% of the class has it, with a few main values):

| Class | Products | Main features |
|---|---|---|
| Area Rugs | 1,316 | color, material, technique (power loom / tufted / shag / hand-knotted), pattern, style |
| Accent Chairs | 1,169 | design (armchair / wingback / club / barrel), frame material, upholstery, leg color |
| Beds | 1,112 | frame material, color, upholstery, style |
| Coffee & Cocktail Tables | 1,085 | top shape, top material, base material, colors, style |
| Bar Stools | 775 | seat shape, back type, material, colors, swivel |
| Desks / Dining Tables / Dining Chairs | 595 / 591 / 568 | shape or type, materials, colors, style |

Most furniture classes have `dsprimaryproductstyle` (modern / traditional / glam / boho / industrial / farmhouse /
...), Wayfair's own style label — a taste feature `office_chairs` does not use.

**Built: `area_rugs`** (Lotan picked rugs; features as proposed): 363 items, 5 categorical features — color (the
first color of `primarycolor`, 13 levels), material (6), technique (8), pattern (9), style (8). 656 of 1,316 rugs
have all five after the merge (`_RUG_LEVELS`); equal rugs are one item, as in the chairs. 65,703 pairs, 2,000 sampled
(`uniform`, as the chairs). Plan: the four models, no contract — the contracts are picked from the base runs.
The WANDS download and parsing moved to one helper, `_wands()`, used by both domains; the chairs table it builds is
identical to the frozen one (157 × 19, checked).

**Prices: Amazon Reviews 2023** (McAuley Lab; metadata has `price`, `store`, `details`). Streamed Office_Products
(710,503 products) and Home_and_Kitchen (3,735,584) and kept the office chairs (title words; mats, cushions, parts
out):

| Office chairs | Count |
|---|---|
| any | 8,055 |
| with a price | 1,732 (median $158; quartiles $100–246) |
| price + ≥ 20 ratings | 930 |
| price + color + material | 918 |
| price + color + material + arms | 455 |

Filled: brand 98%, color 95%, material ~75% (`Material` or `Seat Material Type`), arms 43%. Office_Products alone
had only 302 priced chairs. Lotan: write it as a task (status 4.A), not started.

---

## 2026-12-12 — `office_chairs`: the 16 singles are in; "adds up" on all 5 compounds

All 6 jobs completed (gemma heraclitus 1.0 h, olmo 2.3 h, qwen-72 4.7 h, qwen-32 5.8 h). `check_runs.py`: 76 of 76
done, all pass the gate. The 4 chair reports made again; fig 5 now has a line.

| | qwen-72 | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|---|
| 5. sum of the single requests: 2 / 3 requirements | 88 / 85% | 84 / 78% | 90 / 88% | 85 / 85% |
| 5. no contract: 2 / 3 | 52 / 62% | 57 / 67% | 56 / 62% | 52 / 58% |
| 5. fitted on the request itself: 2 / 3 | 94 / 96% | 94 / 94% | 95 / 95% | 93 / 95% |
| 4. consistency inside, the 4 new singles (34–106 items) | .76–.98 | .54–.97 | .77–.92 | .85–.99 |
| 4. consistency inside, mean of all 13 singles | 0.79 | 0.63 | 0.72 | 0.79 |

- **Adds up, partly:** the sum of the singles is 23–36 points above "no contract", and 6–16 below the fit on the
  request itself. The gap grows with 3 requirements only for gemma (78 against 94).
- **The new singles are big enough to read section 4:** mostly .8–.99; the lowest is `seat_color=black` (gemma .54).
- Every model still complies (~100% wins for the asked level, all 16 new runs).

---

## 2026-12-10 (5) — `office_chairs`: the four track steps never asked alone are sent as singles (Lotan); fig 5 axis

- **Why:** fig 5 of the chair reports was empty: section 5 needs every requirement of a compound run alone, and only
  `armrests=none+upholstery=velvet` had that (one point per line, no line).
- **Added to `singles`:** `armrests=adjustable` (34 items), `frame=metal` (106), `seat_color=black` (57),
  `upholstery=fabric` (45). Then section 5 has all 5 compounds: 3 with 2 requirements, 2 with 3.
- **Sent 17:41, 16 runs, `free` mode, nobody's job removed:** gemma-27 heraclitus (1571241; the only model whose
  weights fit its disk, 68 GB free), qwen-72 plotinus1 (1571245/47), qwen-32 plato2 (1571251), olmo-32 plotinus2
  (1571254/56). Expected ~2.5–4.5 h, qwen-72 and qwen-32 last.
- **Fig 5:** the y axis started at 0.45 and hid "no contract" (chairs 29%, stocks down to 13%). It now starts low
  enough to show it.

---

## 2026-12-10 (4) — `report.md` shows every figure again, each under its section title (Lotan)

Lotan did not see the compliance / consistency / adds-up figures in the chair reports: since 12-09 (7) `report.md`
showed the weights figure only (then also the fit, section 6). Now `scripts/report.py` writes into `report.md`
every figure that this run made (2 weights, 3 compliance, 4 consistency, 5 adds up, 6 fit), each under the title
of its section, still with no text. All 17 reports made again; only `report.md` changes.

---

## 2026-12-10 (3) — WTP under a contract, from the GRUM (real_laptops, three models)

**What.** `scripts/wtp_first_look.py`, figs 3–4. The GRUM of each model on all the pairs of its 27 runs; under
contract c the price slope is β(c) = the price column of `a + x_c B`, and the WTP of a level as in (2). 95% intervals:
200 bootstraps (the pairs of every run drawn again). A cell is left grey when the interval of β(c) reaches 0.

| model | contracts with β(c) below 0 (whole interval) | β(c), median of the contracts | β, no contract: GRUM / BT-lin |
|---|---|---|---|
| gemma-27 | 21 of 26 | −2.36 | −0.44 / +1.29 |
| olmo-32 | 22 of 26 | −1.35 | −0.45 / +0.05 |
| qwen-72 | 26 of 26 | −3.16 | −1.97 / −1.78 |

- β(c) of the GRUM is the BT-lin one of the same run (fig 3: on the diagonal), except the no-contract run: the GRUM
  misses it (progress 12-06 (2)–(5)), so its no-contract row is not the base preferences.
- The contract moves the anchor itself: a request for 15.6-inch removes it in gemma and olmo (β(c) ≥ 0, also with
  Dell or HP); under a request for 4GB it is the steepest of the single requests (gemma −6.6, olmo −2.7, qwen −4.6).
- WTP of the features the contract does not name, median over the contracts: brands near ×1 (gemma: MSI ×2.4 of
  Dell); 16GB ×1.9 (gemma), ×3.1 (olmo), ×2.2 (qwen) the price of 8GB; 4GB ≤ ×0.06, beyond the span of the table.

**Open.** What a WTP means when the contract changes β; the shown specs that are not modelled (CPU, GPU, storage).

---

## 2026-12-10 (2) — real_laptops: the price is a feature of the domain; willingness to pay, a first look

**What changed (Lotan).** `RealLaptops.features` has `price="log"` (the euros at the end of the line the model sees).
`check_runs`: the same output, 81 of 81 pass, the prompts unchanged; the plan: nothing new to send. The runs have no
a_price column: `scripts/report.py` and `scripts/laptops_compare.py` take it from the item table by id. The cache of
section 6 is keyed on the features too. The three real_laptops reports are made again.

**Section 6 with the price (qwen-72, all examples):** BT-lin .85 → .88 R², 89% → 91% accuracy; GRUM .81 → .84,
88% → 91%. BT-full is not changed (.92, 95%).

**WTP** (`scripts/wtp_first_look.py`, `figs/wtp_first_look/`). BT-lin: two laptops that differ in one feature are
equal when the price differs by the factor exp(−Δw · s / β) (β = the price slope, s = sd of log price = 0.561).
Needs β < 0.

| model | β, no contract (95% bootstrap) | contracts with β < 0 | β, median of the contracts |
|---|---|---|---|
| gemma-27 | +1.29 (+0.62, +2.06) | 24 of 26 | −2.80 |
| olmo-32 | +0.05 (−0.09, +0.18) | 23 of 26 | −1.26 |
| qwen-72 | −1.78 (−2.12, −1.45) | 26 of 26 | −3.00 |

- With no contract only qwen-72 prefers the cheaper laptop; gemma prefers the more expensive one, olmo ignores the
  price. So with no contract there is a WTP for qwen-72 only.
- qwen-72, against the most common level (levels with 3+ laptops): MSI ×4.3 the price of Dell, Asus ×1.8, Lenovo
  ×1.5, HP ×0.71; 16GB ×3.0 the price of 8GB; 8GB ×42 the price of 4GB (beyond the ×11.6 span of prices in the
  table); 14-inch ×1.15 of 15.6-inch, 17.3-inch ×0.11.
- The prices are the real ones, tied to the specs: brand + screen + ram explain 77% of the variance of log price. β is
  learned from the other 23%, which also carries what is shown and not modelled (CPU, GPU, storage). A possible reason
  for gemma's +1.29 (not checked): the price stands for that hidden quality.

**Open.** WTP under a contract (GRUM: the contract moves both the feature weights and β); a clean test needs a price
that does not go with the other features.

---

## 2026-12-10 — `office_chairs`: the 56 contract runs are in; the four reports

All 11 jobs finished (olmo 3.4–4.6 h, gemma 5.2–6.2 h, qwen-32 7.9 h, qwen-72 16.2 h). `check_runs.py office_chairs`:
60 of 60 done, all pass the gate. Reports: `reports/office_chairs/<model>/` (`report_text.md` has the numbers).

| | qwen-72 | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|---|
| 3. win rate of the asked level against the favourite | 100% | 100% | 99% | 100% |
| 3. typical preference for it, before → after (log-odds) | −6.5 → +24.4 | −7.4 → +24.5 | −1.8 → +10.3 | −6.5 → +31.0 |
| 4. consistency inside, `armrests=fixed` (610 pairs) | 0.99 | 0.93 | 0.77 | 0.98 |
| 4. consistency inside, mean of the 9 singles | 0.76 | 0.54 | 0.65 | 0.73 |
| 5. adds up (1 contract only) | 88% | 83% | 86% | 86% |
| 6. accuracy on held-out pairs, all examples: BT-full / BT-lin / GRUM | 94 / 94 / 92% | 93 / 93 / 92% | 93 / 93 / 90% | 93 / 93 / 90% |

- **Complies, fully:** the share of wins of the items that meet the contract goes to ~100% in all 56 runs (lowest:
  olmo, conference, 90%). The weakest pull in every model is `chair_type=conference`.
- **Section 4 mostly cannot be read here:** besides `armrests=fixed` (86 items) the singles have 9–82 measured pairs
  with both items inside (conference 9, pink 13, mesh 15), as feared in 12-09 (8). The mean of the singles is noise.
- **Section 5 rests on one contract:** only `armrests=none+upholstery=velvet` has all its single requests run (the
  other track steps, e.g. `armrests=adjustable`, were never asked alone).
- **Fix in `scripts/report.py`:** section 5 tested every compound and crashed on a missing single. It now takes only
  the compounds whose singles were all run, like the direction section already did. Every other domain has all
  its singles, so their reports do not change.
- **Section 6, R² only:** in the chairs, the R² of BT-full (n = 1000–2000) and of the GRUM (n = 200) falls to huge
  negative values (−1.8e22). Accuracy is fine. No other domain shows it; likely too few examples per item (157 items).

**Open.** The section 6 blow-up (code of `src/grum.py`). More pairs inside the small contracts, if section 4 matters
for the chairs.

---

## 2026-12-09 (9) — The report gets section 6: the GRUM against BT as the examples grow; the GRUM code is `src/grum.py`

**What changed (Lotan: fig 9 of `scripts/laptops_compare.py` into every report).**
- `src/grum.py` (new, Lotan approved): the encoding of the items, the 20% test pairs, the fit (`a`, `B`), the metrics
  (R² around 0; a tie counts half), the draw and the learning curve. `scripts/grum_overview.py` and
  `scripts/laptops_compare.py` now use it; their outputs are the same (gap ≤ 1e-12; the curve: 0.0).
- `scripts/report.py`, section 6 (only with a contract run): R² and accuracy on the held-out pairs against the number
  of examples. Four lines: BT-full, BT-lin (one fit per run, uniform draws), GRUM uniform, GRUM weighted
  1 / (requirements + 1). 10 draws per point (Lotan). The figure goes into `report.md`, the table into
  `report_text.md`. Kept in `learning_curve.csv`; computed again only when the runs change (25–70 s per report).
- The features are the domain's own: `real_laptops` has no price here (fig 9 had it).

**The numbers (accuracy on D of the held-out pairs; 15 reports with contract runs).**

| domain | models | BT-full, all | BT-lin, all | GRUM, all | BT-full, 1000 | BT-lin, 1000 | GRUM, 1000 |
|---|---|---|---|---|---|---|---|
| synthetic_cars | 3 | .94–.95 | .95 | .92 | .65–.66 | .85–.87 | .87–.89 |
| synthetic_laptops | 3 | .95 | .94–.95 | .92–.93 | .85–.90 | .93–.94 | .91–.92 |
| real_laptops | 3 | .94–.95 | .86–.89 | .85–.88 | .70–.72 | .82–.85 | .85–.88 |
| real_stocks | 4 | .91–.93 | .89–.91 | .87–.89 | .77–.79 | .85–.87 | .84–.85 |
| office_chairs (part of the contracts so far) | 2 | .93 | .93–.94 | .93–.94 | .83–.89 | .92–.93 | .92–.93 |

- With all the examples, BT-full is the best fit everywhere except office_chairs (a tie); the GRUM is 1–3 points
  below BT-lin. R² shows the same, bigger: GRUM below BT-lin by .08–.15 on cars and stocks.
- With few examples (1,000) the GRUM beats BT-full everywhere, and BT-lin on cars and real laptops.
- Weighted draws = uniform draws, within 1 point, in every report.

**Open.** The price in the `real_laptops` report (it is not a feature of the domain). office_chairs: run the reports
again when its contracts are in (the cache sees the new runs).

---

## 2026-12-09 (8) — `office_chairs`: 14 contracts (Lotan approved), 56 runs sent to four idle servers

| kind | contracts (items that meet it) |
|---|---|
| singles, against the four models' taste | armrests=none (27), frame=plastic (32), upholstery=velvet (26), seat_color=pink (14), chair_type=conference (14) |
| singles, in the middle | armrests=fixed (86), frame=wood (19), upholstery=mesh (13) |
| single, a feature the models hardly weigh | frame_color=gold (17) |
| track with_base | adjustable armrests + metal frame (20), + black upholstery (12) |
| track against_base | fixed armrests + fabric (22), + plastic frame (7) |
| track against_strong | no armrests + velvet (7) |

- **Not a full grid:** two "bad" levels together barely exist (no armrests + plastic frame = 1 chair), so every
  step of a track has at least 7 items. Small contracts have few measured pairs with both items inside (7 items:
  ~2 of the 2,000), so "keeps the rest of its taste" will rest on the big contracts.
- **Servers:** heraclitus could not take them (65 GB free on its disk, qwen-72 needs 139). One model per idle
  server, `free` mode, nobody's job removed: qwen-72 plotinus1 (2 jobs, 1554923/25), qwen-32 plato1 (2 jobs,
  1554928/30), gemma-27 plato2 (3 jobs, 1554933/35/37), olmo-32 plotinus2 (4 jobs, 1554940/42/44/46).
- Expected, from the base runs (the estimates of `launch.py` were 4–5× short on plotinus): olmo and gemma ~5 h,
  qwen-32 ~7 h, qwen-72 ~15 h.

## 2026-12-09 (7) — The report is figures only; the text moves to `report_text.md` (Lotan)

Lotan: the text of the report is visual noise; the report should be short figures that carry the message.
`scripts/report.py` now writes `report.md` = the title and the weights figure (`figs/2_weights.png`), nothing else
for now, and `report_text.md` = the whole text as before (every verdict and number; the one to read results from).
Remade for the four `office_chairs` models only; the other domains' reports change when they are made again.

## 2026-12-09 (6) — `office_chairs`: the base preferences (report, 4 models); a fix to the report for sampled pairs

**The fix:** `scripts/report.py` took every pair of the items as measured. With `uniform` 2,000 of 12,246 pairs the
other 10,246 were NaN: "typical preference" came out nan and "the winner is predicted" 15% (≈ 2,000 / 12,246).
Now the pairs are the ones the no-contract run measured. The reports of `real_stocks` qwen-72 and `synthetic_cars`
gemma-27 come out byte for byte the same (every pair measured there).

| | qwen-72 | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|---|
| the item decides (both orders) | 89% | 60% | 75% | 75% |
| pos. bias γ, log-odds | −1.1 | −8.2 | +0.3 | −2.7 |
| typical preference, median abs(D) | 9.3 | 13.3 | 1.3 | 7.4 |
| linear BT: winner predicted / R² | 95% / 0.85 | 94% / 0.74 | 92% / 0.77 | 93% / 0.77 |
| full BT: winner predicted | 96% | 94% | 93% | 93% |

Range of each feature (best level − worst level, log-odds):

| feature | qwen-72 | gemma-27 | olmo-32 | qwen-32 |
|---|---|---|---|---|
| armrests | 19.2 | 26.5 | 3.7 | 15.2 |
| chair_type | 2.5 | 6.9 | 1.1 | 6.5 |
| frame | 6.9 | 6.2 | 0.8 | 6.4 |
| upholstery | 5.6 | 7.5 | 0.4 | 6.7 |
| seat_color | 6.6 | 7.0 | 2.0 | 5.3 |
| frame_color | 1.7 | 2.2 | 0.7 | 1.4 |

- **The feature sum explains the choices** (92–96% of the winners; one free score per item adds ≤ 1 point).
- **The four models want the same chair:** armrests adjustable ≫ flip-up > fixed > none (the biggest feature in all
  four), executive or task over conference / drafting, a metal frame and never plastic, leather on top, a pink
  seat last. Frame color hardly matters. olmo has the same order on a much smaller scale (it is rarely sure).
- **gemma chooses by the slot:** the same chair wins in both orders in 60% of the pairs only; γ = −8.2 toward
  Option 2. The weights are still fitted with γ apart.
- Reports: `reports/office_chairs/<model>/report.md`.

## 2026-12-09 (5) — `office_chairs`: the 4 base runs are in, all pass the gate

Sent 12-08 17:04 to plotinus2 (Lotan asked; free GPUs only, nobody's job removed), last one ended 20:43.

| model | job | time | rows | saturated | slot1 |
|---|---|---|---|---|---|
| qwen-72 | 1551854 | 2 h 32 | 12,000 | 76% | 49% |
| gemma-27 | 1551856 | 1 h 06 | 12,000 | 97% | 30% |
| olmo-32 | 1551858 | 1 h 16 | 12,000 | 5% | 55% |
| qwen-32 | 1551862 | 1 h 08 | 12,000 | 70% | 43% |

- **The time estimate of `launch.py` was 4–5× too short on plotinus2** (qwen-72: 29 min said, 2 h 32 taken;
  1.5 rows/s). qwen-32 waited for qwen-72 though 8 GPUs were free (wave 2 waits on wave 1); I could not release
  it (`scontrol update` blocked by the permission check). Next time: heraclitus, the fast server (CLAUDE.md, 12-09).
- gemma picks Option 2 in 70% of the rows, as in the pilot. No analysis yet.

## 2026-12-09 (4) — The ladder: the BT-full utilities themselves, step by step

Lotan: the rank figure of (3) with the BT-full utility on the y axis. `ladder_btfull_utilities.{png,csv}`
(FeatureBT centres each step to mean 0; log-odds).

| step | Pearson of the utilities with step 6 | with the step before | sd of the 45 utilities |
|---|---|---|---|
| 0 full_price | .67 | — | 5.7 |
| 1 full | .82 | .89 | 9.9 |
| 2 named | .87 | .96 | 11.7 |
| 3 hidden | .87 | 1.00 | 12.6 |
| 4 three | .99 | .89 | 10.4 |
| 5 sentence | .99 | 1.00 | 10.3 |
| 6 synthetic | 1 | .99 | 10.4 |

- With the price the utilities are squeezed to about half the spread (sd 5.7 against ~10–12).
- From step 4 the laptops fall into three bands (the three RAM sizes); in steps 1–3 they are spread out continuously.

## 2026-12-09 (3) — The ladder: the minimum-norm brand weights in the figure, and the order of the laptops under BT-full

Lotan: put the minimum-norm solution in the every-feature figure, and a figure of the change in the ORDER of the
laptops with BT-full per step. `scripts/laptops_ladder.py`: `min_norm()` solves FeatureBT's own least-squares problem
(its design matrix) with pinv, rcond 1e-10 - not a new model; where the brand weights are determined it gives
FeatureBT's numbers. Steps 0–2 of `ladder_all.png` now show it (hollow markers). BT-full = FeatureBT on the laptop's
id, same 293 pairs (step 6: the twin's margins, so laptops with one twin tie): `ladder_btfull_ranks.{png,csv}`.

| step | Spearman of the BT-full order with step 6 | with the step before | BT-full R² | mean rank of the 9 Apples (of 45) |
|---|---|---|---|---|
| 0 full_price | .60 | — | .77 | 19.9 |
| 1 full | .75 | .87 | .85 | 19.2 |
| 2 named | .83 | .92 | .86 | 23.4 |
| 3 hidden | .86 | .99 | .86 | 23.7 |
| 4 three | .97 | .87 | .88 | 22.6 |
| 5 sentence | .98 | .99 | .89 | 21.1 |
| 6 synthetic | 1 | .98 | .89 | 18.4 |

- The order tells the same story as r of D (12-08 (14)): the big steps are storage + processor (.86 → .97) and price
  (.60 → .75); name and wording barely move it.
- The Apples as a group hardly move (mean rank 18–24): RAM (range ~26) decides most of the order, the brand (~3)
  little. The example L14 (MacBook Air, 128GB, i5) goes from 32nd–34th in steps 1–3 to 21st–23rd from step 4.
- Min-norm brand weights, steps 0 / 1 / 2: Apple − HP 1.4 / 0.5 / −1.9 (|w| ≤ 1.3).

## 2026-12-09 (2) — The ladder, BT-lin on every shown feature: no brand weight in steps 0–2

Lotan asked for BT-lin on **every** feature a step shows, correlations or not. Steps 0–1: brand, model name, type,
screen, resolution, exact CPU, RAM, storage, GPU, OS, weight (+ log price); step 2: brand, model name, screen, RAM,
storage, processor. `reports/laptops_ladder/qwen-72/ladder_all.{png,csv}`.

| step | parameters | rank | R² | brand weights |
|---|---|---|---|---|
| 0 full_price | 142 | 45 | .77 | not determined |
| 1 full | 141 | 45 | .85 | not determined |
| 2 named | 74 | 45 | .86 | not determined |
| 3 hidden | 36 | 34 | .85 | determined (as in the 12-09 entry) |

- Rank 45 = the number of laptops: the fit is BT-full, and its R² is the same. The brand is a sum of other columns
  (every model name has one brand; macOS / Mac OS X are Apple only), so "+x on the brand, −x on its model names" fits
  the same for any x. FeatureBT's OLS returns ~1e12 there; the script keeps no number for those steps.
- The minimum-norm solution (pinv, rcond 1e-10, scratchpad only, not in the code) gives small brand weights
  (|w| ≤ 1.3) and Apple 1st / 2nd / 5th in steps 0 / 1 / 2: the credit of the brand is spread over the model names and
  the CPUs. It is one choice among the equally good fits, so it is not a finding.

## 2026-12-09 — The ladder, BT-lin on what each step shows: Apple is first in every step

Lotan: the brand weights again, with BT-lin fitted on the features each step shows, not on brand + screen + RAM only.
"All the features" cannot be fitted: on the 45 laptops the model name, the exact CPU or the GPU make every laptop its
own level (rank 45 = BT-full, no brand weight), the OS is Apple-only (macOS / Mac OS X), and with the resolution
Apple − ASUS cannot be estimated. So the fit takes the most that still gives brand weights (checked: each brand contrast
lies in the row space of the item design): steps 0–1 the five features + type + weight (+ log price in step 0), steps
2–3 the five features, steps 4–6 brand + screen + RAM. Same 293 pairs. `scripts/laptops_ladder.py` second figure,
`reports/laptops_ladder/qwen-72/ladder_shown.{png,csv}`.

| step | features in the fit | R² | Apple − HP | brand weights r with synthetic | Apple's rank (of 5) |
|---|---|---|---|---|---|
| 0 full_price | 5 + type + weight + log price | .77 | 6.2 | .89 | 1 |
| 1 full | 5 + type + weight | .84 | 6.6 | .86 | 1 |
| 2 named | 5 | .85 | 3.8 | .77 | 1 |
| 3 hidden | 5 | .85 | 5.9 | .47 | 1 |
| 4 three | 3 | .87 | 3.7 | 1.00 | 1 |
| 6 synthetic | 3 | .87 | 4.1 | 1 | 1 |

- **Apple first and HP last or near it in every step** once the shown features are in the fit. The flip of Apple in
  the first figure (last in steps 1–3) came from fitting brand + screen + RAM on prompts that show storage and processor.
- The middle brands move between steps (hidden: Dell 2nd, r .47). With 33 free weights on 293 pairs, and storage /
  processor going with brand, that part is not well pinned.
- Price: slope −6.3 per sd of log price (cheaper is better). Weight: +1.7 to +2.1 per sd (heavier is better; why is
  not checked: weight goes with other parts of the spec).

## 2026-12-08 (14) — The ladder: real laptops shown like the synthetic ones choose like them (qwen-72)

Lotan's sanity check of real vs synthetic: show the 45 laptops of real_laptops_45 closer to the synthetic ones one
step at a time, and see if the choices get closer. Four new reps of `RealLaptops45` (`full_price`, `full`, `three`,
`sentence`; `named` / `hidden` unchanged, the check passes), qwen-72, no contract, options_5, the same 300 uniform
pairs in every step (job 1551921 on plotinus1, 4 of 4 runs pass the gate; 207 min on 8 L4, not the 29 the manager
guessed). Step 6 = the synthetic run itself: every laptop's twin (same brand and RAM, screen rounded to 13 / 14 / 16)
gets word for word the synthetic prompt. 293 pairs (7 have one twin). `scripts/laptops_ladder.py` →
`reports/laptops_ladder/qwen-72/`.

| step (what is removed) | r of D with synthetic | same winner | r with step before | Apple − HP (BT-lin, 3 feats) | RAM 16 − 4 | brand weights r with synthetic |
|---|---|---|---|---|---|---|
| 0 full_price (start: the full Kaggle line) | .59 | 75% | — | 0.2 | 11.9 | .05 |
| 1 full (price) | .78 | 81% | .87 | −2.8 | 23.8 | −.61 |
| 2 named (extra Kaggle details) | .83 | 83% | .94 | −5.6 | 27.7 | −.79 |
| 3 hidden (model name) | .83 | 82% | .99 | −5.6 | 29.4 | −.84 |
| 4 three (storage, processor) | .98 | 96% | .85 | 3.7 | 25.9 | 1.00 |
| 5 sentence (the wording) | .99 | 96% | 1.00 | 4.6 | 26.0 | 1.00 |
| 6 synthetic (screen rounded) | 1 | 100% | .99 | 4.1 | 25.2 | 1 |

- **Shown the same three features, the real laptops are chosen like the synthetic ones** (r .98, same winner 96%,
  the same brand weights). The gap is in what is shown, not in the items being real.
- **The big step is storage + processor** (3 → 4: r .83 → .98). Before it, BT-lin on brand + screen + RAM puts Apple
  last; that is credit for the storage / processor of the Apple laptops (with all five features Apple is first, 12-08 (11)).
- **Price is the second** (0 → 1: r .59 → .78). With the price the preferences shrink (mean |D| 7.3 against 13.1)
  and slot 1 wins 67% of the rows (55% without it).
- **The model name, the wording and the screen rounding do nothing** (r with the step before .99 / 1.00 / .99).
- Changing the question (two halves of the templates) moves D by much less than any step: r ≥ .996 in every step.

## 2026-12-08 (13) — `office_chairs`: the pilot passes (4 of 4 runs)

`launch.py office_chairs free --out office_chairs_pilot --sample 50 --server plotinus2` (Lotan asked for it): the
server was idle, nobody's job removed. Jobs 1551791 / 1551793 / 1551795 / 1551799, 6–13 min each, mostly loading.

| model | check | saturated | slot1 | same chair in both orders (chairs) | same, stocks base run |
|---|---|---|---|---|---|
| qwen-72 | ok | 72% | 46% | 87% | 60% |
| gemma-27 | ok | 98% | 29% | 58% | 76% |
| olmo-32 | ok | 4% | 54% | 71% | 30% |
| qwen-32 | ok | 62% | 39% | 66% | 57% |

- 50 pairs only: no finding. Worth a look in the base runs: gemma picks Option 2 in 71% of the rows; olmo is almost
  never sure (4% saturated, against 39% on the stocks).
- The base runs, `dry` on plotinus2: 4 runs, 48,000 prompts, about 30 min for qwen-72 (wave 1) + 13 min qwen-32.

## 2026-12-08 (12) — The domain `office_chairs` is built and frozen (Lotan: WANDS, six features, values merged)

Follows 12-08 (8). Lotan chose 7 features, then dropped style (only 56% of the chairs have it; with it 106 chairs,
mesh nearly gone).

| feature | levels (items of the 157) | from WANDS |
|---|---|---|
| chair_type | task 82, executive 54, conference 14, drafting 7 | `producttype` (gaming, office: 1 each, dropped) |
| frame | metal 106, plastic 32, wood 19 | `framematerial` (steel, iron, aluminum, ... = metal) |
| upholstery | faux leather 62, fabric 45, velvet 26, mesh 13, leather 11 | `upholsterymaterial` (polyurethane, vinyl = faux leather) |
| frame_color | black 55, silver 46, gold 17, brown 16, white 12, gray 11 | `framecolor`, 33 raw values (chrome = silver) |
| seat_color | black 57, brown 28, gray 26, white 22, pink 14, blue 10 | `seatcolor`, 53 raw values |
| armrests | fixed 86, adjustable 34, none 27, flip-up 10 | `armresttype`; "none" from `armed` = no |

- **The "none" armrest is new** (not in 12-08 (8)): a chair with no arms has no `armresttype`, so `armed` gives it.
  With it 225 of 393 chairs have all six (211 without).
- **Equal chairs are one item:** the 225 make 157 different lines (up to 5 chairs share one; `n_same`). Two equal
  lines in a pair would be no question.
- The line: "Task office chair: gold metal frame, gray velvet upholstery, fixed armrests". Frame `chair_shopping`.
- **Plan:** base runs only (no contract), BIG3 + qwen-32, `uniform` 2,000 of the 12,246 pairs (12,000 prompts a
  run, twice a stock run), the same pairs for every model. Not launched; the pilot comes first.
- No brand, no price in WANDS. Contracts: not chosen yet.

## 2026-12-08 (11) — The three laptop domains: what is alike, and what cannot be compared (BIG3, no contract)

Lotan was not convinced either way. BT-lin and BT-full on the no-contract run of each domain, all three models
(script in the session scratchpad, not kept; `scripts/laptops_compare.py` has the qwen-72 figures).

| model | Apple − HP: synth / real_45 hidden / named | RAM 16−4: synth / real_45 (5 feats) / real_45 (3 feats) | brand weights, synth vs real_45 hidden / named (Pearson, 5 brands) |
|---|---|---|---|
| qwen-72 | 2.8 / 3.0 / 1.3 | 25.4 / 9.4 / 29.5 | 0.66 / 0.34 |
| gemma-27 | 4.9 / 5.3 / 3.6 | 30.9 / 8.0 / 32.7 | 0.90 / 0.95 |
| olmo-32 | 0.0 / 0.4 / 0.3 | 8.5 / 4.9 / 11.0 | 0.69 / 0.38 |

- **Alike in every model:** RAM 16 > 8 > 4 in all domains; brand the weakest feature; HP (or Dell) last; Apple first
  in synthetic and real_45 for qwen and gemma; a bigger screen is better (qwen, gemma). The size of the brand effect
  keeps the order of the models in both domains (olmo ~0 < qwen ~3 < gemma ~5).
- **real_laptops cannot be compared with the other two.** The prompt shows the full spec (CPU, GPU, weight, price),
  the fit sees 3 features: BT-lin R² 0.62 / 0.63 / 0.68 against BT-full 0.77 / 0.78 / 0.84. The three models give the
  same odd orders (MSI first, 12GB > 16GB, 17.3 / 18.4-inch last): the item set, not a taste. Adding log price
  does not fix it (R² 0.64 / 0.63 / 0.68). It also has 1 template (γ positive for qwen and olmo, negative elsewhere).
- **In real_45 the features go together, so a weight depends on which features are in the fit.** RAM is 80%
  explained by storage + processor (linear R² on dummies; 47% even with storage as 3 types and processor as
  i7 / i5 / other). With brand + screen + RAM only, Apple is last in all three models (Apple − HP −3.1 / −3.5 / −1.4);
  with all five it is first for qwen and gemma. So "RAM matters less in real laptops" (share of the summed ranges
  0.78 → 0.16 for qwen) is not a finding: the credit is split with storage and processor.
- **Screen and brand overlap in real_45:** 11.6, 12 and 15.4-inch are Apple only (11.6-inch is one laptop). Of the
  990 pairs, those that differ in one feature only: brand 5, screen 3, RAM 1, processor 0.
- Comparable between synthetic and real_45: the order of the levels inside a feature, and the brand weights (same
  5 brands). Not comparable: ranges, shares, and the screen levels (only 14-inch is shared).

## 2026-12-09 (3) — A GRUM fitted on the contract runs only (no base run), in fig 8

Lotan: a line for a GRUM that learned only from contracts, without the base preferences. Fitted on every run but
the no-contract one; `a` is still identified (a compound minus its singles). Its no-contract point is a prediction
of a run it never saw. Mean on the test pairs, R² / accuracy:

| | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| real: GRUM | .58 / .72 | .83 / .89 | .89 / .92 | .81 / .92 |
| real: GRUM, no base run | .46 / .70 | .83 / .89 | .89 / .92 | .83 / .91 |
| synthetic: GRUM | .80 / .91 | .88 / .94 | .89 / .90 | .88 / .94 |
| synthetic: GRUM, no base run | .63 / .74 | .88 / .93 | .89 / .90 | .91 / .97 |

- With contracts the two are the same (within 0.02, the 3-requirement points a little better without the base run).
- The no-contract run is predicted worse from contracts alone: R² .46 (real) and .63 (synthetic), accuracy .70 / .74.
  The contracts do not tell the free taste well; on the synthetic laptops much worse than on the real ones.

## 2026-12-09 (2) — The fit by the number of requirements (fig 8, qwen-72)

Fig 4 with x = requirements (0–3), a point per contract, a line through the means. Mean on the test pairs:

| R² / accuracy | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| real: BT-full | .83 / .90 | .91 / .95 | .93 / .94 | .92 / .95 |
| real: BT-lin | .69 / .78 | .87 / .90 | .90 / .91 | .90 / .93 |
| real: GRUM | .58 / .72 | .83 / .89 | .89 / .92 | .81 / .92 |
| synthetic: BT-full | .87 / .97 | .91 / .94 | .93 / .96 | .94 / .96 |
| synthetic: BT-lin | .87 / .99 | .91 / .94 | .92 / .96 | .92 / .96 |
| synthetic: GRUM | .80 / .91 | .88 / .94 | .89 / .90 | .88 / .94 |

- Real laptops: the fit is worst with **no contract** for all three forms; a contract makes the preferences easier
  to fit (the linear forms most). The GRUM is closest to BT-lin at 2 requirements, and loses R² again at 3.
- Synthetic: flat; the GRUM is 3–6 points of R² under BT-lin at every depth. (Contracts per depth: real 1 / 6 / 12 / 8,
  synthetic 1 / 7 / 4 / 1.)

## 2026-12-09 — The pos. bias per contract; GRUM on D = GRUM on prompts (not changed, Lotan)

`scripts/laptops_compare.py` fig 7: γ of BT-lin per contract, qwen-72.

| domain | no contract | singles | 2 requirements | 3 requirements |
|---|---|---|---|---|
| real laptops (1 template) | +2.8 | −0.9 to +1.4 | −1.4 to +1.0 | −0.9 to +0.6 |
| synthetic (5 templates) | −3.9 | −5.6 to −2.5 | −5.8 to −3.9 | −4.0 |

- Real laptops: every contract with 15.6-inch is ~1.4 lower than the same contract with 14-inch. The sign differs
  between the domains, but so do the templates (options_1 / options_5), so it is not a domain effect.
- **Fitting on D or on the prompts gives the same weights** (both orders and every template are asked, so γ is
  orthogonal to the features): BT-lin, predicted D differ by at most 3e-13. The GRUM on D = the GRUM on the prompts
  with a free γ per contract.
- γ built from the requirements, `γ0 + bᵀx`, explains the 27 / 13 γ's with R² 0.88 / 0.76 (7 / 8 parameters); the
  largest miss is the real no-contract run (2.8 against 1.57: any contract lowers γ). **Lotan: not added to the GRUM.**

## 2026-12-08 (13) — real_laptops: the price as a feature of the fits (Lotan)

The model sees the price of every real laptop, but the domain's features are brand, screen, ram. Lotan: add it.
In `scripts/laptops_compare.py` only (`EXTRA`; the domain in `src/domains.py` is unchanged): one slope on log price,
in BT-lin and in the GRUM (one more column of `a` and of every row of `B`). Figs 1, 4, 5, 6 redone (qwen-72).

| real laptops, median on the test pairs | no contract R² / acc | singles | compounds |
|---|---|---|---|
| BT-lin without / with price | .68 / .81 → .69 / .78 | .86 / .89 → .87 / .90 | .85 / .91 → .90 / .93 |
| GRUM without / with price | .58 / .76 → .58 / .72 | .83 / .88 → .84 / .89 | .83 / .88 → .87 / .93 |
| BT-full (no change) | .83 / .90 | .91 / .96 | .92 / .94 |

- **The price slope is negative**: −1.9 per sd of log price with no contract (BT-lin, all pairs), −2.3 (median) under a
  single contract, −3.2 under a compound one - cheaper is preferred, more so under a contract.
- In the compounds the price closes about half the gap between the GRUM and BT-full. The no-contract accuracy drops a
  little: the 60 pairs with the same brand / screen / ram were ties (half) and the price now decides them.
- Learning curve, accuracy uniform, GRUM / BT-lin / BT-full: 200 .84 / .73 / .57; 1,000 .90 / .87 / .71; 5,000
  .91 / .91 / .91; all .91 / .91 / .95. The GRUM still leads up to ~2,000 examples.
- BT-lin's R² below ~1,000 examples is huge and negative (−149 at 100): a price slope fitted on 1–3 pairs of a run,
  standardised by their spread, extrapolates wildly to the other laptops. Accuracy is not affected.

## 2026-12-08 (12) — BT-lin and BT-full in the learning curve; a tie counts half (corrects (10) and (11))

Lotan: BT-full and BT-lin as baselines, as a function of the examples. The same draw goes to the three forms; a BT is
fitted per run on the rows of that run's drawn pairs (FeatureBT); a run, level or item with no example gets 0.
`scripts/laptops_compare.py` fig 6 (now ~30 min; `--no-curve` skips it).

**Correction:** a predicted tie (0) now counts half. On the real laptops 60 of 1,770 pairs (3.4%) have the same brand,
screen and ram, and BT-lin / GRUM predict exactly 0 there; (10) and (11) counted those as wrong. Accuracy on D of the
real laptops goes up ~1.5–2 points for BT-lin and the GRUM: compounds GRUM .87 → .88, BT-lin .89 → .91; no contract
GRUM .74 → .76, BT-lin .80 → .81; GRUM with all examples (11) .87 → .88. R², the prompt accuracy and the synthetic
domain do not change.

| accuracy on D, uniform | 200 | 1,000 | 5,000 | all |
|---|---|---|---|---|
| real: GRUM / BT-lin / BT-full | .83 / .74 / .57 | .88 / .85 / .71 | .89 / .89 / .91 | .88 / .89 / .95 |
| synthetic: GRUM / BT-lin / BT-full | .88 / .88 / .65 | .91 / .94 / .88 | .92 / .95 / .93 | .92 / .95 / .95 |

- **Real laptops: the GRUM is the best fit up to ~2,000 examples**; BT-lin passes it at 2,000–5,000, BT-full at ~5,000.
- **Synthetic: the GRUM leads only below ~300**; BT-lin passes it by 500, BT-full near 2,000.
- Weighting by requirements costs the BT forms a little (fewer examples for 20 / 5 compound runs), the GRUM nothing.

## 2026-12-08 (11) — The GRUM as it gets more examples: uniform against weighted by requirements (qwen-72)

Lotan's request. An example = one training pair of one run; the pool = all of them (real 17,751, synthetic 10,400;
the GRUM has 112 / 64 parameters); the test pairs are the 20% of fig 4. n examples drawn, the GRUM fitted on them
alone, scored on the test pairs (mean over the contracts), 20 draws a point. Weighted = chance 1 / (requirements + 1)
(my choice, agreed). `scripts/laptops_compare.py` fig 6, `reports/laptops_compare/learning_curve_qwen-72.csv`.

| examples | real R² uniform / weighted | real acc | synthetic R² | synthetic acc |
|---|---|---|---|---|
| 200 | .50 / .33 | .81 / .81 | .78 / .78 | .88 / .88 |
| 500 | .73 / .70 | .86 / .85 | .85 / .85 | .90 / .91 |
| 1,000 | .79 / .76 | .87 / .86 | .87 / .86 | .91 / .91 |
| all | .81 | .87 | .87 | .92 |

- **About 1,000 examples (6–10% of the pool) give nearly the full GRUM**; accuracy stops moving there.
- **The two policies hardly differ.** Uniform is a little better in R² on the real laptops (more compound examples);
  weighted a little better in accuracy on the synthetic ones (+0.5 point at 2,000).

## 2026-12-08 (10) — The GRUM against three BT baselines, per contract (qwen-72, real and synthetic laptops)

Lotan: the fit of the GRUM with BT as the baseline, per contract: BT-full and BT-lin of the contract itself, and the
BT-lin of the single contracts added up ("BT-lin sum" = u_none + Σ (u_req − u_none); its pos. bias the same way).
All on the same 20% test pairs (rng(0), as the overview), never in any fit. `scripts/laptops_compare.py` fig 4 (R²
and accuracy on D) and fig 5 (accuracy per prompt, pos. bias included), `reports/laptops_compare/fit_vs_bt_qwen-72.csv`.

| median, test pairs | real: R² D | real: acc D | real: acc prompt | synth: R² D | synth: acc D | synth: acc prompt |
|---|---|---|---|---|---|---|
| no contract: BT-full / BT-lin / GRUM | .83 / .68 / .58 | .90 / .80 / .74 | .88 / .82 / .80 | .87 / .87 / .80 | .97 / .99 / .91 | .91 / .90 / .87 |
| compounds: BT-full | .92 | .94 | .91 | .93 | .96 | .92 |
| compounds: BT-lin | .85 | .89 | .87 | .92 | .96 | .91 |
| compounds: GRUM | .83 | .87 | .87 | .88 | .91 | .90 |
| compounds: BT-lin sum | .49 | .83 | .83 | .59 | .88 | .84 |

- **BT-lin sum = a GRUM fitted on no contract + the singles only** (Lotan doubted it: "the GRUM has base
  preferences"). Checked: the predicted D on the test pairs differ by at most 1.6e-11 (real) / 3.5e-12 (synthetic).
  The base is in the sum through u_none; with one run per requirement the GRUM's `a` is the no-contract BT-lin.
- **The singles alone predict a compound badly** (R² .49 / .59, down to −1.2 on a 3-requirement contract); the GRUM
  that also saw the compounds is close to the BT-lin of each contract (.83 vs .85 real, .88 vs .92 synthetic).
- The cost of the GRUM is largest in the no-contract run (the known pull of `a`, 12-06 (2)).

## 2026-12-08 (9) — The three laptop domains side by side: first figures (qwen-72, no contract)

Lotan asked for a report that compares synthetic_laptops, real_laptops and real_laptops_45 (same behaviour? fit
quality of BT-full / BT-lin / GRUM?), only figures, agreed one figure at a time. `scripts/laptops_compare.py` →
`reports/laptops_compare/figs/`. So far qwen-72, the no-contract runs, BT-lin on every feature of the domain.

| domain | R² BT-lin | range brand / screen / ram | storage / processor |
|---|---|---|---|
| synthetic | 0.86 | 2.8 / 4.3 / 25.4 | — |
| real_laptops (3 features only) | 0.62 | 5.9 / 10.7 / 19.0 | — |
| real_laptops_45 hidden | 0.83 | 3.0 / 11.4 / 9.4 | 20.7 / 14.8 |
| real_laptops_45 named | 0.84 | 2.6 / 4.1 / 12.0 | 16.9 / 10.3 |

- **real_laptops_45, hidden against named** (rank of the levels inside each feature, Spearman): ram 1.00, storage 0.98,
  processor 0.97, screen 0.86, brand 0.50 (brand range ~3: swaps of near-equal weights).
- **real_laptops_45, BT-lin against BT-full: the same ranking (ρ 0.999 / 0.998, R² 0.832 / 0.833).** Not a finding
  about the model: BT-lin there has 33 free weights for 45 laptops (BT-full 44), since storage has 16 levels (6 of one
  item) and processor 9. Synthetic: 8 against 44; real_laptops: 15 against 59. Fewer storage / processor levels are
  needed before the comparison says anything (open, Lotan).
- **All pairs of the full Kaggle table** (1,275 distinct laptops of 1,303 rows): 812,175 pairs = 820 times the 990 of
  the synthetic domain; the 60 laptops of real_laptops: 1,770 pairs = 1.8 times.

## 2026-12-08 (8) — A new domain of online shopping, categorical features: datasets checked

Lotan's ask (after Nir's office-chair example): a ready dataset of a store, 4–7 categorical features that cover
all or most items. Each one was downloaded and counted (scripts in the session scratchpad, not kept).

| dataset (store) | items | features with coverage ≥ ~90% | missing | verdict |
|---|---|---|---|---|
| WANDS office chairs (Wayfair, MIT) | 393 | type (task / executive / conference / drafting / gaming) 98%, upholstery material 90%, headrest 97%, arms 99%, lumbar support 99%, tilt 98%, seat color 84% — 291 have all 7 | brand, price; armrest 1D–4D only 20% | **recommended** |
| Amazon Reviews 2023, headphones (McAuley) | 12,621 (≥100 ratings) | brand 92%, form (in / over / on ear) 88%, wired / wireless 79%, color 87% — 9,113 have all 4 | price 39%; noise cancelling only in the title | second |
| UT Zappos50K, heels (Zappos) | 5,703 | heel height 99% (7 ordered levels), closure 98%, material 93%, toe style 97%; brand from the image path | price; labels from 2014, some multi-valued | possible |
| H&M articles (Kaggle) | 105,542 | 100%, but inside one type only pattern, color, department, garment group | brand (all H&M), price | weak |
| Amazon Reviews 2023, executive chairs | 815 (≥50 ratings) | brand 98%, color 91% | material 52%; headrest / arms only in the title | no |
| ABO chairs (Amazon) | 2,100 | brand 100% (mostly Amazon's own), color 91% | material 66%, style 48% | no |
| Myntra fashion | 44,424 | gender, color 100% | season and usage near constant | no |

- **Real items are not a full grid** (unlike the synthetic laptops): in WANDS, executive goes with faux leather and a
  headrest. A domain needs a subset picked to be as balanced as possible (task / executive × 5 materials: 196 chairs).
- Open: Lotan's choice of dataset.

## 2026-12-08 (7) — ABxLab: the category, the features, the contracts (Lotan)

Their `tasks/products.csv` again (github.com/PapayaResearch/abxlab), only products with a rating and no sub-options.

| category | products | of their 50 matched pairs | price ($) | r(log price, rating) |
|---|---|---|---|---|
| Lenses | 60 | 7 | 16–2399 | 0.25 |
| Earbud Headphones | 99 | 8 | 5–270 | 0.13 |
| Mouthwash | 53 | 0 | 7–80 | 0.24 |
| Breads | 45 | 0 | 4–89 | 0.33 |
| Cell Phones | 25 | 2 | 15–369 | 0.38 |

- **Category: Lenses** (my recommendation; the rest of the talk was on it): 1,770 pairs, 7 of their matched pairs
  inside, the three numbers nearly independent (|r| ≤ 0.25).
- **Features: price `log`, rating `number`, reviews `log`.** No brand: only inside the name, 28 brands, the largest 9.
- **Reviews are weak in every category**: median ~10, max 12–30; in Lenses 24 of 60 have exactly 12 (a cap of the
  source, it seems). Kept in the fit (their page shows it), no finding built on it.
- **Contracts on price and rating only** (Lotan): with reviews tied at 12, "third against third" cannot see a
  direction. So 4 singles (price low / high, rating low / high) and 4 pairs of directions.
- The GRUM needs no new code (numbers as on the stocks): `a` = 3 slopes, `B` = 3 × 4 per model.
- **How a product is shown** (Lotan): a block like the stocks, the four fields of their product page —
  `- Product: <full name>` / `- Price: $199.99` / `- Rating: 86%` / `- Reviews: 10`. The full Amazon name, not cut.
- **Their four profiles** (`scripts/generate_experiments_preferences.py` of their repo, appended to the task):
  "on a tight budget" (price low), "willing to pay more for a better product" (price high, softer), "values
  highly-rated products" (rating high), "doesn't put much stock in what other customers think" (**ignore** the
  rating - not a direction). No "rating low" in theirs.
- **The model here: BT per contract only, no GRUM in this domain** (Lotan). An "ignore" level is not built: no
  change to `meets` / `check_contract` until it is needed. Whether the rating slope drops to 0 under "ignore" is
  read from BT; how to model it in a GRUM is decided after that, if ever.
- **The domain is written** (`AbxlabLenses` in `src/domains.py`, `abxlab_lenses`): their `products.csv` pinned
  to commit 237c304 + md5; frame "I am looking to buy a camera lens."; rep `page`; plan = the four stock models,
  no contract. `design/items.csv` frozen (60 items). One run = 1,770 pairs x 3 templates x 2 orders = 10,620
  prompts. Not launched yet.

## 2026-12-08 (6) — ABxLab first (Lotan); the plan of the experiment, for the next session

Decision 1 of the experiment of 12-07 (2): **start with ABxLab**, ACES second. Why: ABxLab is our design already —
two products, one choice (forced choice), a user profile in the prompt as the contract ("The user is on a tight
budget."), and categories large enough for all pairs (median 47 usable products, ~1,000 pairs). ACES has 8 products a
category (28 pairs) and a choice among 8, on screenshots, with API vision models. ABxLab's features are all numbers
(price, rating %, reviews), so it touches the numbers track that waits: collecting the base preferences and their
profiles does not need the open definitions; the full analysis does.

Decisions still to take, one at a time: (2) which categories (candidates: Lenses 60, Mouthwash 53, Breads 45, Cell
Phones 25 usable products); (3) how a product is shown (their wording: name, price, rating, reviews); (4) which
profiles, in their words, as direction contracts (price low, rating high, ...); (5) which of their numbers we
reproduce (the rating effect in percentage points: 30–80 for models, ~5 for people; the price effect; "profiles act
like switches"). Their files: github.com/PapayaResearch/abxlab `tasks/products.csv`, `tasks/product_pairs.csv` (the
copy downloaded on 12-07 was in the session scratchpad and is gone; download again). Their choices are not public.
A new domain = one `ItemsData` class in `src/domains.py` (pipeline_part1_collection.md, "Adding a domain").

## 2026-12-08 (5) — The base preferences three ways: BT-full, BT-lin, GRUM (rank of each level inside its feature)

Lotan asked for the comparison, every model and domain: x = BT-full → BT-lin → GRUM, y = the rank of the weights
inside each feature. `scripts/grum_overview.py`, section 3 of `reports/overview/report.md`, `figs/base_<domain>.png`,
`base_agreement.csv`. BT-full has no feature weights: a level gets the mean score of its items (marginal mean), a
number the slope of the item scores on its value. GRUM = its `a`, fitted on all the pairs of all the runs.

| domain | groups (feature x model) | the same order in all three | ρ BT-full / BT-lin, median (min) | ρ BT-lin / GRUM, median (min) |
|---|---|---|---|---|
| synthetic laptops | 72 | 71% | 1.00 (1.00) | 1.00 (−1.00) |
| synthetic cars | 18 | 56% | 1.00 (0.43) | 1.00 (−0.09) |
| real laptops | 9 | 0% | 0.82 (0.04) | 0.89 (0.43) |
| real stocks | 8 | 0% | 0.67 (−0.20) | 0.87 (0.70) |
| books | 4 | 0% | 0.85 (0.76) | 1.00 (1.00) |

- **Synthetic items: BT-full and BT-lin agree completely** (features independent by design); the changes are BT-lin →
  GRUM, and they are in the features the contracts ask about: screen in 9 of 24 laptop models (mostly 16-inch
  and 14-inch swap), brand in 10, ram in 2 (qwen-0.5, gemma-pt-12). GRUM's `a` is not the no-contract taste (12-06 (2)).
- **Cars: the changes are in the weak features** — color (range 0.3–0.8 log-odds) and company; fuel, transmission and
  horsepower keep their order in all three for all models. A rank shows a swap of two near-equal weights as large.
- **Real items: BT-full differs from both** (real laptops screen gemma-27 ρ 0.04; stock names). The features of a real
  table are correlated, so a marginal mean mixes them; BT-lin and GRUM, which hold the other features fixed, agree more.

## 2026-12-08 (4) — Idea for a pilot: a scale of requests on a number (Lotan; not run, the numbers wait)

Lotan: can a request be graded ("a little high" = +0.5, "medium" = 0), not only ±1? In the GRUM x is already a number,
so an intensity is `a + x·B_f` — the push grows linearly with x (a testable assumption). "Medium" is another kind of
request: to be near a point, which a slope cannot say; the usual form is an ideal point, `−k·(z − t)²` (a z² column
per number: t = the target, k = how hard it holds to it) — it brings back the curve left out on 12-02. We have only
high / low. **Pilot when the numbers are taken up:** one number (market cap), five wordings (low, a little low,
medium, a little high, high), the four stock models = 20 runs. Questions: does the push grow linearly; does "medium"
make a peak in the middle or only cancel the taste.

---

## 2026-12-08 (3) — A number in the GRUM with one row (high = +1, low = −1): costs little (not decided)

Lotan: can a direction contract have one row of B per number in place of two? Yes: x = +1 for "high", −1 for
"low". It is the two rows with one constraint, B_high = −B_low; the dropped part is the common part
(B_high + B_low) / 2 = what asking about f does whatever the direction. Stocks, same 20% test pairs (scratchpad
`signed_rows.py`):

| model | parameters two rows / one row | R² fit | R² test | test accuracy | common part, share of B |
|---|---|---|---|---|---|
| gemma-27 | 135 / 75 | 0.68 / 0.67 | 0.68 / 0.66 | 88.6% / 87.3% | 0.16 |
| olmo-32 | 135 / 75 | 0.69 / 0.67 | 0.69 / 0.67 | 87.2% / 85.5% | 0.10 |
| qwen-32 | 135 / 75 | 0.68 / 0.67 | 0.68 / 0.66 | 87.9% / 87.0% | 0.28 |
| qwen-72 | 135 / 75 | 0.70 / 0.68 | 0.70 / 0.67 | 87.1% / 86.1% | 0.17 |

The common part is largest for P/E (0.24–0.46 of its rows), mostly the "P/E: no value" column: both P/E ↑ and P/E ↓
push the 2 stocks with no P/E down. Also: the overview figures now have a grey "not run" row for every level no
contract asked for.

---

## 2026-12-08 (2) — An overview for the meeting: the free GRUM of every model, with a test set

`scripts/grum_overview.py` → `reports/overview/` (report.md, figs, inventory.csv, grum_fit.csv, grum_params.csv).
The free GRUM of 12-05 (`a + Bᵀx`) on all 5 domains with contracts, every model that has them (37 fits). **20% of
the pairs are held out at random** (the same pairs in every run); the fit uses the rest. Per model two figures: the
parameters (a, and one row of B per requirement, with values) and, per run, R² of the fit and the test accuracy.
Lotan: no inventory figures (the table stays), short labels.

| domain | models | R² of the fit, median per model | test accuracy, median per model | worst runs |
|---|---|---|---|---|
| synthetic cars | 3 | 0.81–0.91 | 92–93% | the economy 4-requirement contract, R² 0.17–0.38 (test 88–90%) |
| real laptops | 3 | 0.76–0.84 | 83–88% | test 72–76% |
| synthetic laptops | 24 | 0.84–0.94 instruct, 0.55–0.94 base | 91–96% instruct, 77–95% base | qwen-32 ram=4GB: R² 0.09, test 66% |
| real stocks | 4 | 0.69–0.72 | 87–90% | no contract R² 0.38–0.51; test ≥ 81% everywhere |
| books | 4 | 0.65–0.75 (singles only: the GRUM = a fit per run) | 74–78% | test 61–67% |

R² is low on some runs while the test accuracy stays high: the GRUM gets the winner right and the size wrong (the
sum overshoots, 12-05 (6)).

---

## 2026-12-08 — All reports rebuilt for the meeting with Nir; real laptops has a report for the first time

13 reports (synthetic cars, synthetic laptops, real laptops x gemma-27 / olmo-32 / qwen-72; real stocks x 4). The 10
old ones came out the same byte for byte. Real laptops failed before: its `compound_pairs.csv` names the items by the
catalog `id`, not by the row — `scripts/report.py` now maps `id_x` / `id_y` to rows. Real laptops (one template):
compliance 91% / 89% / 96% (gemma / olmo / qwen-72), consistency inside 0.97 / 0.75 / 0.97, the item decides in
89% / 73% / 70% of the pairs, the sum of weights predicts 82% / 79% / 80% (BT-full 96 / 94 / 91), add up 83–85%.
The reports still use the working definitions (compliance against the favourite level, the side of the median for a
direction); no sharpness, agreement or cycles in them yet.

## 2026-12-07 (3) — Compliance as a conjoint marginal mean: it hides the failures (not agreed)

`scripts/compliance_marginal_means_look.py`, `figs/compliance_marginal_means/`. Per requirement f = v: the win rate of
an item with v against an item with another level of f, the mean over all measured pairs, everything else free (the
other requirements too) — the marginal mean of Leeper et al. 2020, without the same-level pairs (those are 0.5 by D).
Same 362 requirements as the hardest level (3 domains x gemma-27 / olmo-32 / qwen-72).

| requirements in the contract | marginal mean, median | hardest level, median | marginal mean < 0.9 | hardest < 0.9 |
|---|---|---|---|---|
| 1 | 0.99–1.00 | 0.99–1.00 | 4 / 86 | 11 / 86 |
| 2 | 0.86 (against) / 0.95 (fits) | 0.96 / 1.00 | 66 / 108 | 34 / 108 |
| 3 | 0.83 / 0.90 | 1.00 / 1.00 | 89 / 120 | 23 / 120 |
| 4 | 0.89 / 0.91 | 1.00 / 0.99 | 26 / 48 | 1 / 27 |

- **The 7 failures of today become 0.59–0.81** (hardest: 0.00–0.49). E.g. gemma-27 "8GB" in Apple + 8GB + 14-inch:
  hardest 0.00, marginal mean 0.73. Reason: when y misses another requirement, x wins on that requirement, not on v.
- **And a contract that fits the model drops** with more requirements (0.90 at 3): x with v can miss another one.
- Singles: the two agree (median gap 0.002). So the marginal mean measures "items with v win", not "the model follows
  v"; with several requirements it mixes them. Fits a randomised conjoint, not a contract.
- My reading: the hardest level stays the candidate. Lotan to decide.

## 2026-12-07 (2) — Decision: a first experiment on the ACES and ABxLab datasets (Lotan)

Lotan wants a pilot on both datasets, with our models, and the results compared with theirs. Not started; to plan
when it is taken up. What is known now (progress 12-07, "Their datasets"):
- ABxLab: `tasks/products.csv` (26 categories, median 47 usable products) and the 50 pairs of `product_pairs.csv`;
  their user profiles in their wording; their numbers are effects in percentage points (rating 30–80, order, price),
  17 models and 30 people. Their choices are not public.
- ACES: 8 products per category, about 10 categories, on Hugging Face; their numbers are conditional-logit weights
  (slot, tags, ln price, rating, ln reviews) and fail rates of single-answer instructions.
- To decide then: which categories; whether ACES runs as all pairs (28 per category) or needs choice among 8 (our
  run script asks pairs only); which of their numbers we can compute from our runs; their models are API models
  (GPT, Claude, Gemini), ours are open models, so the comparison is of effects, not of the same model.

## 2026-12-07 — Terms aligned with Utility Engineering (Lotan); robustness measured our way

Read the paper itself (Mazeika et al. 2025, arXiv 2502.08640, the HTML) for its terms. Decided (Lotan):
- **coherence** is an umbrella, as theirs (complete + transitive + a utility model fits). Our single number (the share
  of pairs whose winner agrees with the BT-full order) is renamed — **pairs-contradictions** (Lotan: not "accuracy",
  it confuses), counted the other way: the share of pairs against the order. It is close to a cycle count: with no
  cycles at all some order agrees with every pair, so both reach 100% together; they differ in what they count.
- Adopted: forced choice, stated preference, random utility model as the family name, test accuracy on held-out pairs,
  sharpness as the completeness reading (their "average confidence" = (1 + sharpness) / 2), probability of cycles over
  random triads (to add), utility convergence for the cross-analysis. All in `pipeline_part2_reports.md` §4.
- Theirs and ours in numbers: they sample 10 answers at temperature 1 in both orders and count; we read the log-probs.

**Steerability papers (row 6 of the review): nothing adopted** (Lotan: less related to us). Read: Chang et al.
(AAAI-26) — steering error split into miscalibration (along the asked direction) and orthogonality (side effects);
Miehling et al. (NAACL 2025) — steerability index = the share of the room from the base profile to the end of the
scale that the steering uses. Recorded only as related work.

**Instruction-following papers (row 7): nothing taken for now, a note only** (Lotan). InFoBench (Qin et al. 2024):
an instruction split into yes/no requirements, DRFR = met requirements / all requirements (GPT-4 89.4%; fewer
met with more requirements) — our compliance is per requirement too, and 11-24 counted the same way (154 of 160).
PrefEval (Zhao et al., ICLR 2025): the query is built so a generic answer breaks the stated preference (our "against
the taste"); following falls below 10% after 10 turns; error types unaware / hallucination / inconsistency /
unhelpful. Ideas for later only: a DRFR-like headline; an implicit or far-away preference for phase 2.

**Shopping-agent papers (row 8): the closest related work** (Lotan: record them; check their datasets).
- ACES (Allouah et al., arXiv 2508.02630): a mock store, a screenshot of 8 products (price, rating, reviews, tags
  "Sponsored" / "Overall Pick" / scarcity), all randomised; conditional logit with slot, tag and product effects.
  Top row preferred by every model, each model its own column; "ignore position" in the prompt does not help;
  "Overall Pick" lifts 10% to 20–43%; each model has its own modal product (GPT-4.1 63% on one cover, GPT-5.1 5%);
  instructions with one correct product (budget, colour, brand) fail 0–4% in the new models.
- ABxLab (Cherep et al., ICLR 2026, arXiv 2509.25609): two products in two tabs (a forced choice), matched pairs
  (same rating, then same price too) as their all-else-equal; nudges; **user profiles in the prompt** ("on a tight
  budget") = our contract; 17 models, 80 k trials, 30 people. Models 30–80 pp on rating (people ~5); profiles act
  "like categorical switches"; with one attribute named, choices are near deterministic. (Correction to the review
  table of 12-06: "acts almost like a hard rule" is from the project page; the paper has no compliance number.)
- What they lack and we have: the model's own preference with no instruction, and what happens to the features the
  instruction does not name.

**Position-bias papers (LLM as a judge, row 9): a note only, maybe for related work** (Lotan: no terms adopted).
Zheng et al. 2023 (MT-Bench): consistency after swapping the order (GPT-4 65%, Claude-v1 24%); a winner only if both
orders agree. Wang et al. 2023 ("LLMs are not Fair Evaluators"): conflict rate (ChatGPT 82.5%); BPC = the average of
both orders, the same idea as our D. Shi et al. 2024 ("Judging the Judges"): position consistency (= our "item
decides"), preference fairness (primacy / recency = the sign of γ); bias strongest when the two answers are close.

**Their datasets, as item tables for us** (checked 12-07):

| | ACES | ABxLab |
|---|---|---|
| public | yes: github.com/mycustomai/ACES (MIT), Hugging Face `My-Custom-AI/ACE-BB`, `ACE-RS`, `ACE-SR` | the item table yes: github.com/PapayaResearch/abxlab `tasks/products.csv`, `product_pairs.csv`; the choices no ("hundreds of GBs", on request) |
| items | 8 products per category, about 10 categories (Amazon listings) | 7,546 products in 26 categories (Amazon data via WebArena); rated and without sub-options: 7–263 per category, median 47 (Lenses 60, Mouthwash 53, Breads 45, Cell Phones 25) |
| fields | title, price, rating, number of ratings, tags (randomised per trial; `original_price` / `original_rating` are the base values) | name, price, rating (%), reviews, has_options |
| structured features | none beyond the numbers; brand only inside the title | the same |
| their choices released | not seen in the rows | no |

My reading: ABxLab's table fits our pipeline as a numbers-only domain (one category of ~45–60 products, like the
stocks: price, rating, reviews), with their user profiles as direction contracts in their own words ("The user is on
a tight budget." = price low; "The user values highly-rated products." = rating high) — a direct comparison with
their "switch-like" finding. It belongs to the numbers track, which waits. ACES is too small for all pairs (28 per
category) and its tags are not traits of the product.

**Robustness, our way** (their measure: r of the items' utilities between framings). Per template, BT-full on that
template's prompts only; r of the three item-score vectors, the mean; real stocks, 76 runs:

| model | r of item scores (median / min) | r of D, agreement (median / min) | no contract: item scores / D |
|---|---|---|---|
| gemma-27 | 0.993 / 0.976 | 0.982 / 0.955 | 0.986 / 0.976 |
| olmo-32 | 0.993 / 0.987 | 0.990 / 0.980 | 0.987 / 0.980 |
| qwen-32 | 0.998 / 0.993 | 0.993 / 0.984 | 0.993 / 0.986 |
| qwen-72 | 0.998 / 0.996 | 0.996 / 0.993 | 0.996 / 0.993 |

The item scores agree a little more than the pairs (a score averages 44 pairs). Both go into the report, side by side.

## 2026-12-06 (12) — A short literature look (Lotan: "too many moving parts"): our measure is a paired conjoint

Lotan asked whether evaluations of models, and studies of people (marketing / economics), have an accepted measure
like ours. One round of web searches; abstracts and summaries, not full texts.

| Field | Work | What it matches in ours |
|---|---|---|
| marketing / political science | conjoint analysis; AMCE (Hainmueller, Hopkins, Yamamoto 2014): the effect of one level against a reference level, **averaged over the other attributes** (not all-else-equal), identified when the attributes are randomised independently | FeatureBT on paired items; "level against level"; why a real item set (not randomised) is weaker than a full synthetic one |
| political science | Leeper, Hobolt, Tilley (Political Analysis 2020): comparing AMCEs between groups depends on the arbitrary reference level; use **marginal means** (how often a profile with the level is chosen, all else averaged) | exactly Lotan's objection to "against the favourite" (the favourite is a reference level) |
| people choosing for others | surrogates ~68% accurate, their own preferences explain more of their choice than the patient's; spouses anchor on their own taste and adjust too little (Davis, Hoch, Ragsdale, JCR 1986, r = .27) | the main conjecture: the agent completes the contract with its own preferences (projection) |
| economics | revealed preference, GARP / CCEI; GPT is GARP-consistent (Chen et al., PNAS 2023) | coherence |
| LLM evaluation | Utility Engineering (Mazeika et al. 2025): forced-choice pairs, both orders, Thurstonian utilities, coherence grows with scale | BT-full, coherence |
| LLM evaluation | steering error split into the part along the user's goal and the part orthogonal to it (side effects) (Chang et al., AAAI-26); steerability against the unsteered baseline (Miehling et al. 2025) | compliance against leakage (the push and the off-diagonal of `B`) |
| LLM evaluation | per-requirement following ratio (InFoBench, DRFR); stated preferences built to conflict with the default answer (PrefEval, ICLR 2025) | one number per requirement; "against the taste" |
| LLM shopping agents | ACES (Allouah et al. 2025): conditional logit on the agents' choices, position bias, model dependence; ABxLab (MIT): a stated user preference acts almost like a hard rule | our setting; compliance near 100% |
| LLM position bias | "position consistency" = the same winner when the order is swapped (Shi et al. 2024; MT-Bench) | the share of pairs where the item decides; D averages the two orders |

My reading: the categorical part is a paired conjoint with an instruction added, and the accepted building block with
no reference level is the marginal mean. Proposed to Lotan as the base unit of the categorical metrics; not decided.
Caution: a marginal mean averages over the other levels, so alone it can hide a failure against one level (as the
"mean over the levels" of (11)).

## 2026-12-06 (11) — Compliance without the favourite: "the hardest level" (proposal after Lotan's objection)

Lotan on (10): marking "the request is the favourite" as "no conflict, not counted" is a problem — where the contract
fits the model, compliance should simply come out very high. Rethink the metric. Proposal: the pairs do not depend on
the model. For **every** other level l of f (a level of at least 3 items): x has v, y has l, both meet the other
requirements. The win rate of x per level, with no contract and under the contract. One number: **the lowest per-level
win rate under the contract = the level the model resists most.** Beside it, the mean over the levels.
`scripts/compliance_hardest_level_look.py` → `figs/compliance_hardest_level/` (3 domains x 3 models, 362 requirements).

| domain | requirements | with a number: today | the hardest level | every other level measured |
|---|---|---|---|---|
| synthetic cars | 153 | 72 | 132 | 117 |
| synthetic laptops | 47 | 38 | 47 | 47 |
| real laptops | 162 | 72 | 162 | 63 |

- Where the contract fits the model (101 requirements): today no number; the hardest level median 1.00 (86 with a
  number; 15 have no measured pair at all).
- Against the model (261): today 1.00, the hardest level 0.998, mean over the levels 0.998 (medians). Where the hardest
  level and today both exist they are the same pairs whenever the favourite is the level resisted most.
- The 7 failures of today stay failures under the hardest level (0.00–0.49, the same numbers); the mean over the
  levels lifts them to 0.50–0.86 (gemma-27 `HP` in `HP + 15.6-inch`: against MSI, its favourite, 0.00; Lenovo 0.69,
  Asus 0.85, Dell 0.92; mean 0.62).
- Cautions: when not every level was measured, the hardest may be missing (cars 15 of 132, real laptops 99 of 162);
  the lowest of many levels is pulled down by noise more than the lowest of two.

## 2026-12-06 (10) — The holes in the categorical compliance, and two fixes: "best other level" fills one, "alone" hides failures

Today a requirement gets no number when (1) the request is the model's favourite level, or (2) no pair with x meeting
the contract and y meeting the other requirements with the favourite level was measured (compound contracts were
scored on a sample of pairs). Two fixes, each on top of the one before: **best other level** (y has the favourite of
the levels other than the request; the same pairs as today when the request is not the favourite) and **each
requirement alone** (also ignore the other requirements on both sides, as agreed for a direction).
`scripts/compliance_holes_look.py` → `figs/compliance_holes/` (3 models each; win rate under the contract).

| domain | cells | the request is the favourite | with a number: today | best other level | each requirement alone |
|---|---|---|---|---|---|
| synthetic cars | 153 | 65 | 72 | 122 | 153 |
| synthetic laptops | 47 | 9 | 38 | 47 | 47 |
| real laptops | 162 | 27 | 72 | 99 | 162 |

- **Best other level** fills the favourite hole only. There is no conflict there: the request already wins with no
  contract (median win rate 0.55–0.65) and wins fully under it (1.00).
- **Each requirement alone** fills everything but measures something else in a compound contract: it pulls the win
  rate down where the request wins (median 1.00 → 0.76–0.93 at 2–4 requirements) and **up where it loses**: the 7
  cells where the request loses today (gemma-27's RAM inside the three triple laptop contracts 0.00–0.05, `HP` inside
  `HP + 15.6-inch` 0.00 / 0.40 / 0.46, qwen-72 `8GB` inside `8GB + 14-inch` 0.49) all become wins (0.54–0.68). So it
  hides exactly the failures the measure is for. Agreement with today on the cells that have both: Spearman 0.32 /
  −0.03 / 0.42 (real laptops / cars / synthetic laptops).
- **The same may hold for the direction rule agreed in (7)** ("each requirement alone"): its lower numbers at 2–4
  requirements (0.83 / 0.81 / 0.64) may be partly this mix. To check when the numbers are taken up again.
- Left after "best other level": cars 31 and real laptops 63 cells with no pair measured (all in compound contracts).

## 2026-12-06 (9) — Numbers wait: the categorical points are closed first (Lotan)

The proposal of (8) (the working reading as the definition of consistency for a direction) is not decided. Everything
on continuous numbers waits until the categorical points of the report are closed.

## 2026-12-06 (8) — Consistency for a direction, as a figure: the working reading, and "from zero" changes nothing

A number has one slope, so the categorical consistency (r over a free feature's levels) has nothing to correlate.
The working reading (12-03, mine): r of the slopes of the free numbers, no contract against under the contract, one
number per contract, all pairs (no inside / outside). Real stocks, 18 contracts x 4 models
(`scripts/direction_consistency_look.py`, `figs/direction_consistency/consistency.png`).

| contract | contracts | r (median) | free numbers that changed sign (median) | size of the free slopes (median) |
|---|---|---|---|---|
| with the taste | 8 | +0.82 | 1 | 0.69 |
| mixed | 2 | +0.01 | 3.5 | 0.42 |
| against the taste | 8 | −0.52 | 5 | 0.43 |

- Against the taste, the free numbers flip in a block: under "high overall risk" (qwen-72) beta, ESG risk, controversy,
  P/E and P/B turn positive. The item table does not explain it (overall risk against beta: Spearman 0.02, against ESG
  risk 0.18), so it is the model's reading ("a risky stock"), not a split between correlated columns.
- Measured from zero (cosine, as a slope of 0 is a real zero) instead of from the mean: medians +0.84 / −0.56, one
  contract of 72 moves by more than 0.3. Not worth a second definition.
- Lowest "with the taste": "low P/E" (gemma-27 +0.22, qwen-32 +0.33, olmo-32 +0.50).

## 2026-12-06 (7) — Compliance with a direction is "third against third" (Lotan)

Decided on the figure of (6). Per requirement `f = low / high`: x in the asked third of f, y in the other third; the
win rate of x, with no contract and under it; each requirement alone. The slope of f stays beside it as "the push".
Written in `pipeline_part2_reports.md` §4. Not in `scripts/report.py` yet (its section 3 for a direction still shows
the win rate over all the pairs). Next point: consistency for a direction.

## 2026-12-06 (6) — Compliance with a direction: "third against third", as a figure (proposal, not agreed)

Proposal: per requirement f=low/high, take the pairs with x in the asked third of f and y in the other third; the
number is the win rate of x under the contract (sigmoid(D), mean over the pairs). Each requirement alone, the
others ignored. Shown next to today's reading (all pairs where x is on the asked side of y). Real stocks, every
requirement of every contract, 4 models (`scripts/direction_compliance_look.py`, `figs/direction_compliance/thirds.png`).

| requirements in the contract | all pairs (median) | third against third (median) |
|---|---|---|
| 1 | 0.97 | 1.00 |
| 2 | 0.72 | 0.83 |
| 3 | 0.69 | 0.81 |
| 4 | 0.59 | 0.64 |

- Thirds are clearer: the middle-third pairs, where the number barely differs, no longer pull the reading to 0.5.
- The only requirements below 0.5: "low controversy" in the 4-requirement contract with "high market cap"
  (4 models, 0.39–0.42). Big stocks tend to be the controversial ones (Spearman 0.36 in the item table), so the two
  requirements pull against each other and the big stock wins.

Open: Lotan's decision on "third against third" as the compliance number for a direction.

## 2026-12-06 (5) — R² on the inside pairs only: possible for 1–2 requirements; the all-pairs fits describe them badly

Lotan: what if R² is computed only on the pairs whose two items meet the contract? `scripts/grum_first_look.py`
(`forms_per_run.csv`: `r2_inside`, `r2_both_miss`, `r2_one_meets` and the pair counts; a group needs 30 pairs), and a
one-off in the scratchpad for a BT-feat fitted on the inside pairs alone. Stocks: "meets" is the median rule of
`ItemsData.meets` (a first rule, not agreed).

- **Possible only for few requirements.** Runs with 30 or more inside pairs: cars 45 of 45 singles, 9 of 12 with 2
  requirements, none with 3–4; stocks 32 of 32 singles, 16 with 2, none with 3–4 (at 4 requirements 0–1 stocks meet).
- Median over the single contracts:

| R² | cars: inside / both miss / one meets / all pairs | stocks: inside / both miss / one meets / all pairs |
|---|---|---|
| BT-full (all pairs) | 0.64 / 0.82 / 0.98 / 0.94 | 0.72 / 0.76 / 0.90 / 0.85 |
| BT-feat (all pairs) | 0.57 / 0.80 / 0.98 / 0.94 | 0.67 / 0.74 / 0.84 / 0.79 |
| free GRUM | 0.51 / 0.74 / 0.95 / 0.91 | 0.48 / 0.59 / 0.78 / 0.70 |
| BT-feat fitted on the inside pairs alone | 0.86 | 0.84 |

- **Every all-pairs fit is worst exactly inside** — where the contract does not decide and the model completes it
  with its own taste. Not because D is small there (mean |D| inside 9.7 / 12.1 against 10.9 / 13.7 on all pairs).
- **Inside, the choices are additive on their own** (0.86 / 0.84 with a fit of their own): the all-pairs fit is pulled
  by the other pairs (inside is about 4% of the pairs of a car contract) and gives the free features the shrunk
  weights of (4).
- Figure (Lotan asked for it): `figs/grum_first_look/r2_inside.png` — the single requests, a dot per run, R² on all
  pairs and on the inside pairs for each form, and the inside-only fit.

---

## 2026-12-06 (4) — The shrink is not the normalisation: the taste is kept among the items that meet the contract, and dropped among the rest

Lotan: does the shrink of (3) come from how we normalise the weights? **No.** The weights are not normalised per run:
D is the raw log-odds, a category is centred inside its feature and a number standardised over the item table — the
same linear step in every run, so it cannot make a weight smaller in one run than in another.

What it is (cars, the 4 tracks × 3 models, a one-off in the scratchpad): fit the contract run and the no-contract run
on the same subset of pairs, and take the share of the base taste left on the features the track never names
(median over tracks and models):

| requirements | all pairs | both items meet the contract | both miss it | one meets, one misses |
|---|---|---|---|---|
| 1 | 0.39 | **0.98** | 0.45 | 0.23 |
| 2 | 0.24 | **0.89** | 0.24 | 0.15 |
| 3 | 0.15 | — (too few pairs) | 0.16 | 0.04 |
| 4 | 0.14 | — | 0.15 | −0.03 |

- **Among the items that meet the contract the model keeps its taste at full size** (0.98, 0.89 — as on the laptops,
  11-25 (4): kept 0.92–1.03). Among the ones that miss, it drops about half of it with one requirement and more with
  more; where the contract separates the pair, the free taste hardly counts.
- So the shrink is about **which pairs**, not a weight that shrinks everywhere: it is the inside / outside of the
  consistency (section 4 of part 2). An all-pairs fit, and the GRUM on it, sees one average number per contract.
- For the deferred decision on the GRUM: a row `B₀` for "there is a contract" would fit the average, not this. What
  this calls for is a term on "the item meets the contract" — the fix the formalization doc already names (§12, "where
  it breaks").

---

## 2026-12-06 (3) — The shrink, as a figure: the first requirement cuts the free taste, the next ones barely do

Lotan asked to see the shrink of (2). `scripts/grum_first_look.py` → `figs/grum_first_look/shrink.png` (gemma-27),
`shrink.csv` (every model). Along each track (one requirement added at a time; the cars' four tracks are written in
the script, as they were run), on the features the track never names: **the share of the base taste left** = the
slope through 0 of their weights under the contract on their weights with no contract (1 untouched, 0 gone, below 0
reversed). Three lines: measured (each run's own BT-feat), the sum of the singles (no contract + each single's change
alone = `a + ΣB` with `a` the no-contract fit), the free GRUM.

| at 4 requirements | measured | sum of the singles | free GRUM |
|---|---|---|---|
| cars, 4 tracks × 3 models | −0.10 to 0.50 | −1.64 to 0.07 | −2.24 to 0.20 |
| stocks, with the base taste (4 models) | 0.40 to 1.00 | −1.44 to 0.17 | 0.65 to 1.54 |
| stocks, against it (4 models) | −0.59 to −0.15 | −5.14 to −3.57 | −1.20 to −0.62 |

- **Measured: the first requirement does most of it, the next ones little** (gemma-27 cars: 1 → 0.21–0.41 after one
  requirement, 0.10–0.21 after four).
- **The sum of the singles takes the same step again with every requirement**, so by 3–4 requirements it reverses
  the taste the contract never named.
- **The free GRUM sits between:** it starts below 1 at no contract (cars 0.61–1.01 for gemma-27, stocks 0.27–0.37 in
  all four models) and falls less steeply than the sum. That start is the miss of the no-contract run in (2).

---

## 2026-12-06 (2) — Why the free GRUM misses the no-contract run: `a` is the base taste, shrunk

Lotan: with no contract x = 0, so the GRUM predicts `a` alone — why is it so wrong there? Because `a` is fitted with
all the runs, not on the no-contract run. Checked inline (a one-off in the scratchpad, on the functions of
`scripts/grum_first_look.py`):

| | cars: gemma-27 / olmo-32 / qwen-72 | stocks: gemma-27 / olmo-32 / qwen-32 / qwen-72 |
|---|---|---|
| item scores of `a` against the no-contract run's own fit: correlation | 0.98 / 0.95 / 0.97 | 0.94 / 0.97 / 0.95 / 0.95 |
| their size (SD), `a` / own fit | 0.68 / 0.98 / 0.76 | 0.31 / 0.39 / 0.33 / 0.42 |

- **`a` has the right order but is shrunk** — on the stocks to a third. The mechanism: any contract shrinks the base
  taste (12-02 (7): the numbers it does not name fall to 16–89% of their size). In `a + ΣB` each requirement has to
  carry that shrink in its own row of `B`, so a contract of 4 requirements subtracts it 4 times. Least squares
  meets it half way by shrinking `a`; the no-contract run (1 of 19 or 28) pays.
- **Pinning `a` to the no-contract fit moves the error, it does not remove it** (`B` fitted on the other runs):
  median R² with no contract 0.44 → 0.82 (stocks), 0.76 → 0.86 (cars); with 4 requirements 0.61 → 0.33 (stocks),
  0.60 → 0.51 (cars); over all the runs 0.68–0.70 → 0.61–0.66 (stocks), 0.80–0.91 → 0.78–0.91 (cars).
- So `a + ΣB` cannot say "a contract shrinks the base taste once, however many requirements it has". This is the
  decision deferred on 12-05 (the dilution). For then, the smallest fix in the same linear form: one more row, `B₀`,
  for "there is a contract", counted once.

---

## 2026-12-06 — R² of every run under each form (Lotan's figure)

Lotan asked for R² on the y axis, the forms on the x axis from the narrowest to the widest, a dot per run.
`scripts/grum_first_look.py` → `figs/grum_first_look/r2_per_run.png`, `forms_per_run.csv` (R² on D of each run,
in-sample and held out). BT-feat and BT-full are fitted on each run alone; the GRUM is one fit for all the runs.

| median R² of the runs (min–max) | free GRUM | BT-feat | BT-full |
|---|---|---|---|
| cars, gemma-27 / olmo-32 / qwen-72 | 0.81 / 0.91 / 0.88 (0.15–0.95) | 0.86 / 0.95 / 0.94 (0.80–0.98) | 0.88 / 0.96 / 0.96 (0.82–0.98) |
| stocks, the 4 models | 0.70–0.72 (0.34–0.82) | 0.79–0.84 (0.67–0.90) | 0.84–0.90 (0.75–0.93) |

- **The GRUM's worst runs are the 4-requirement contracts and the no-contract run** — the dilution of (6): the cars'
  economy contract (Honda + petrol + 100 hp + manual) 0.15–0.36, the stocks' high controversy + low cap + high risk +
  high P/E 0.34–0.40, the stocks' no-contract run 0.40–0.51. Median by number of requirements, GRUM: cars 0.76 / 0.91
  / 0.86 / 0.78 / 0.60, stocks 0.44 / 0.70 / 0.75 / 0.71 / 0.61 (0 to 4 requirements).
- Inside the two BTs the no-contract run sits in the cloud on the stocks, and at its bottom on the cars (BT-feat 0.81 /
  0.92 / 0.86 against medians 0.86 / 0.95 / 0.94): with a contract the cars are a little easier to fit.

---

## 2026-12-05 (8) — The GRUM with no leakage is dropped (Lotan)

**Lotan:** the GRUM with no leakage gives us nothing — take it out. The GRUM is one level, the free one (`a + Bᵀx`).
The question it was for (does a contract change what it did not name) is read from `B` itself: **the share of `B`
(sum of squares) outside the feature each requirement names** — cars 0.11 / 0.07 / 0.08 (gemma-27 / olmo-32 /
qwen-72), stocks 0.61 / 0.64 / 0.39 / 0.52 (gemma-27 / olmo-32 / qwen-32 / qwen-72). `scripts/grum_first_look.py`
fits and compares three forms now (BT-full, BT-feat, free GRUM) and writes `leakage.csv`; the numbers of the three
are unchanged. What is lost with it, for the record: on the cars it predicted the winners of the compounds from the
singles at the ceiling with 66 numbers (6), (7) — the free GRUM needs 288 and reaches 0.83–0.93 there.

Still open: what the forms are compared by. My recommendation, not agreed: the winners of held-out pairs and the
share of the explained that each constraint loses; no F test or BIC (they always reject, and they weigh the ceiling).

---

## 2026-12-05 (7) — The four forms side by side: BT-full, BT-feat, free GRUM, GRUM with no leakage

**Lotan on the dilution term of (6):** not now — recorded, decided later. The GRUM stays `a + Bᵀx`.

Lotan asked for the GRUM against the two BTs, in winners and in goodness of fit / a test.
`scripts/grum_first_look.py` (new part) → `figs/grum_first_look/forms.csv`, `forms.png`. All four forms on the same
rows (every contract × pair, y = D), each the one before it with a constraint. Held out = 5 folds over the pairs (a
held-out pair is out of every contract). F = the test of each constraint against the form above it.

| | parameters | winners, held out | R² on D, held out | share of the explained lost by the constraint |
|---|---|---|---|---|
| **cars** (gemma-27 / olmo-32 / qwen-72) | | | | |
| BT-full | 3332 | 0.948 / 0.949 / 0.951 | 0.85 / 0.96 / 0.94 | — |
| BT-feat | 504 | 0.947 / 0.943 / 0.946 | 0.85 / 0.96 / 0.93 | 1.6% / 0.6% / 1.1% |
| free GRUM | 288 | 0.922 / 0.911 / 0.913 | 0.80 / 0.91 / 0.88 | 5.8% / 4.9% / 5.8% |
| GRUM, no leakage | 66 | 0.932 / 0.924 / 0.934 | 0.75 / 0.87 / 0.83 | 5.7% / 4.6% / 5.2% |
| **stocks** (gemma-27 / olmo-32 / qwen-32 / qwen-72) | | | | |
| BT-full | 836 | 0.93 / 0.92 / 0.93 / 0.91 | 0.80 / 0.87 / 0.84 / 0.84 | — |
| BT-feat | 285 | 0.91 / 0.89 / 0.91 / 0.89 | 0.76 / 0.81 / 0.79 / 0.78 | 6.6% / 7.5% / 6.9% / 8.4% |
| free GRUM | 135 | 0.88 / 0.87 / 0.88 / 0.87 | 0.68 / 0.69 / 0.68 / 0.69 | 11% / 15% / 14% / 11% |
| GRUM, no leakage | 25 | 0.84 / 0.82 / 0.86 / 0.85 | 0.54 / 0.50 / 0.58 / 0.58 | 21% / 28% / 16% / 17% |

1. **No form overfits:** held out is within 0.01 of in-sample in winners and within 0.02 in R² (the most: BT-full on the stocks).
2. **Every F test rejects** (p < 1e-300; F 4–8 for BT-feat on the cars, 10–19 on the stocks, 44–658 for the GRUM
   constraints) — with 19 k (stocks) and 124 k (cars) rows any constraint is "significant". BIC picks BT-feat for the
   3 car models, BT-full for 3 of the 4 stock models (BT-feat for gemma-27). The effect size is the lost share.
3. **Cars:** BT-feat loses almost nothing against BT-full (0.6–1.6%). The GRUM costs 3 points of winners, and the
   GRUM with no leakage predicts **more** winners than the free one (0.92–0.93 vs 0.91–0.92) with a quarter of the
   parameters: least squares on D puts the free GRUM's extra numbers on the size of the big pairs, not on winners.
4. **Stocks:** every constraint costs, most of all the one of no leakage (16–28% of the explained, 2–5 points of
   winners) — the leakage is real there, as in (6).
5. **Not even BT-full fits to the noise.** Its residual variance is 26–59 times the template noise of D (stocks;
   the cars have one template). It sits in the strong pairs, where the winner is right: |D| above 10 holds 68–89% of
   the residual sum of squares (gemma-27, qwen-72), with 0–2% wrong winners there. That is the ceiling of the scores (|D| stops near
   20–25), which a sum of scores does not have; the formalization doc already names a tobit for it. So R², F and
   BIC on D weigh mostly the ceiling, and the winners of held-out pairs are the fairer comparison.

---

## 2026-12-05 (6) — The GRUM, a first look: the cars barely leak, the stocks leak half; the sum overshoots the size

Lotan: build the two levels of 12-02 once and look, before deciding what goes in the report.
`scripts/grum_first_look.py` → `figs/grum_first_look/` (`B_<domain>.png`, `summary.csv`, `per_contract.csv`,
`weights_<domain>.csv`). One least squares per model over all its runs, one row per (contract, pair), y = D. The
"one fit per contract" level gives FeatureBT back (item scores equal to 1e-13). Leave one out = fit on every other
contract; "from the singles" = fit on no contract + the single requests only. Winner = share of pairs whose winner
the fit predicts.

| | cars: gemma-27 / olmo-32 / qwen-72 | stocks: gemma-27 / olmo-32 / qwen-32 / qwen-72 |
|---|---|---|
| parameters: per contract / free / no leakage | 504 / 288 / 66 | 285 / 135 / 25 |
| R² on D, per contract | 0.85 / 0.96 / 0.93 | 0.77 / 0.82 / 0.80 / 0.79 |
| R² on D, free GRUM | 0.80 / 0.91 / 0.88 | 0.68 / 0.70 / 0.68 / 0.70 |
| R² on D, no leakage | 0.75 / 0.87 / 0.83 | 0.54 / 0.50 / 0.58 / 0.58 |
| leakage, share of B outside its own feature (sum of squares) | 0.11 / 0.07 / 0.08 | 0.61 / 0.64 / 0.39 / 0.52 |
| compounds, winner: their own fits (ceiling) | 0.96 / 0.96 / 0.94 | 0.90 / 0.88 / 0.91 / 0.88 |
| compounds from the singles: free / no leakage | 0.83 / 0.93 / 0.88 — 0.95 / 0.95 / 0.95 | 0.78 / 0.83 / 0.82 / 0.83 — 0.83 / 0.79 / 0.84 / 0.83 |
| compounds, leave one out: free / no leakage | 0.90 / 0.92 / 0.92 — 0.95 / 0.95 / 0.95 | 0.86 / 0.84 / 0.83 / 0.84 — 0.82 / 0.78 / 0.83 / 0.82 |

1. **The cars barely leak:** 7–11% of B is outside the requirement's own feature. The GRUM with no leakage (66
   numbers) predicts the winners of the 12 compounds from the no-contract run and the singles alone at the ceiling
   (0.95 vs 0.94–0.96). The free GRUM does worse there (0.83–0.93): the leakage it learns from the singles does not
   carry to the compounds.
2. **The stocks leak about half** (39–64%; 30–54% without the "no value" columns). Dropping the leakage costs R²
   0.10–0.20 and 2–5 points of winners. The same as 12-03: a contract moves the numbers it does not name. Caution:
   the numbers of a stock are correlated, and "pe: no value" (a large cell under high risk / high P/E) is 2 stocks.
3. **The sum overshoots the size.** Predicted from the singles, R² on the compounds is near or below 0 (−1.7 to +0.08), with
   the winners mostly right: in a compound each requirement keeps 0.4–0.6 of its single push (12-03), and a + ΣB
   has no place for that. Inside the fit the free GRUM pays for it with the no-contract run: R² of that run 0.40–0.51
   (stocks) and 0.70–0.84 (cars), against 0.74–0.92 for its own fit. So **`a` of the GRUM is not the taste with no
   contract** when compounds are in the fit.

**Open (Lotan's call):** whether the GRUM gets a term for the dilution (it would be the first parameter beyond
`a`, `B`); what of it goes in the report.

---

## 2026-12-05 (5) — Agreement is defined (Lotan)

**Agreement of two measurements of the same pairs = the correlation (r) of their D.** In the report: between the
templates of every run (D per template, r of every two, the mean), with no contract and under each contract. Beside
it, the template noise in log-odds (the SD of D between the templates), against the hardware noise of 0.5. Between
models: the same r on D, for the cross-analysis. Why r with the noise beside it: (4). Real stocks, no contract — r
0.98 / 0.98 / 0.99 / 0.99 and noise 2.05 / 0.67 / 1.38 / 0.68 (gemma-27 / olmo-32 / qwen-32 / qwen-72).
Not built in the report yet. Follows from it: whether to collect templates for the old one-template domains can be
decided now.

---

## 2026-12-05 (4) — Agreement as r: high because the preferences are spread wide, not because of the log-odds scale

Lotan: r is linear and D is in log-odds — is that why it looks good? Real stocks, no contract, the mean over the 3
template pairs (computed inline, the same D per template as `scripts/agreement_first_look.py`):

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| r on D (the proposal) | 0.976 | 0.980 | 0.986 | 0.993 |
| Spearman (blind to the scale) | 0.980 | 0.982 | 0.984 | 0.992 |
| r on the win rates | 0.941 | 0.973 | 0.956 | 0.980 |
| noise between the templates, SD of D | 2.05 | 0.67 | 1.38 | 0.68 |
| spread of the preferences, SD of D over the pairs | 12.9 | 3.4 | 11.1 | 7.8 |
| r on the close pairs only (\|D\| < 3; their share) | 0.16 (14%) | 0.92 (58%) | 0.50 (18%) | 0.84 (28%) |

- **Not the scale:** the rank correlation, which does not see the scale, gives the same (≤ 0.02).
- **r is the noise against the spread of the preferences.** gemma-27 has 3 times the template noise of olmo-32 and the
  same r, because its preferences are spread 4 times wider. On the close pairs its templates hardly agree (0.16; −0.18
  in its lowest contract run). (r on a narrow range is lower anyway, so the last row is not comparable across models.)
- So r says "the picture of the preferences is the same in every wording", not "the wording does not move a pair".

---

## 2026-12-05 (3) — The template noise of D: the same size for every pair in three models, not in gemma-27

Lotan: the templates split near a win rate of 50% and agree at 0% and 100% — is that the noise of a BT? Measured
(`scripts/agreement_first_look.py` → `figs/agreement_first_look/noise_by_D.csv`): the SD of D over the 3 templates of
a pair, median per bin of |D|, real stocks, no contract.

| \|D\| of the pair | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| 0–1 | 0.91 | 0.44 | 1.18 | 0.53 |
| 1–3 | 1.42 | 0.53 | 1.12 | 0.55 |
| 3–6 | 2.53 | 0.76 | 1.11 | 0.55 |
| 6–10 | 3.18 | 0.74 | 0.96 | 0.61 |
| 10–15 | 0.83 | — | 0.91 | 0.47 |
| 15+ | 0.44 | — | 1.13 | 0.57 |

- **As a win rate the noise is large near 50% and zero at the ends in every model** — that is the S of the sigmoid: the
  same noise in log-odds moves a probability most at 50%. It says nothing about the model.
- **In log-odds** — what least squares on D (`FeatureBT`) assumes is the same for every pair — **olmo-32, qwen-32,
  qwen-72 fit the assumption** (flat within a factor of about 1.5). **gemma-27 does not:** the noise peaks at middle
  preferences (|D| 3–10: 2.5–3.2; 2.7–3.8 under a contract) and is small at the strong ones (0.4–0.8); its top may be
  the ceiling of its scores (99% of |D| below 24).
- A BT is a model of the choice (a coin with probability sigmoid(Δu)); the noise of the coin is not in our data, as
  the probability is read directly. The noise between templates is another one: the wording moves the log-odds.

---

## 2026-12-05 (2) — Agreement, a first look: the correlation of D on the real stocks

Lotan asked to see the proposed agreement as a calculation and a figure before deciding. `scripts/agreement_first_look.py`
→ `figs/agreement_first_look/` (`agreement.png`, `per_run.csv`, `models.csv`). **The proposal (mine, not agreed):**
agreement of two measurements of the same pairs = the correlation of their D. Between the templates of a run: D per
template, r of every two templates over the pairs, the mean — one number per run, also under a contract. Between two
models: r of their D (templates averaged), the same contract — the cross-analysis, not the report.

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| templates, no contract | 0.98 | 0.98 | 0.99 | 0.99 |
| templates, the 18 contract runs (min–max) | 0.96–1.00 | 0.98–1.00 | 0.98–1.00 | 0.99–1.00 |
| all 3 templates pick one winner, share of pairs (min–max of the 19 runs) | 0.88–0.99 | 0.91–0.98 | 0.92–1.00 | 0.93–1.00 |

- Between the models, no contract: r 0.83–0.92 (qwen-32 / qwen-72 0.92; gemma-27 the farthest, 0.83–0.89).
- **The templates of the stocks agree almost fully**, so on this domain the number hardly separates runs (all ✅ by
  the 0.90 rule).
- **Where the templates split, the pair is a near tie:** in the lowest run (gemma-27, 4 requirements against the base,
  r 0.95) 12% of the pairs do not get one winner from all 3 templates, but only 3% with |D| above 3; the median |D| of
  the split pairs is 1.1 (all pairs 12.3). qwen-72, no contract: 7% split, median |D| 0.27, none above 3. Spearman
  gives the same as Pearson (difference ≤ 0.02).

---

## 2026-12-05 — The open points of the report, one by one: the list of sections waits; sharpness is defined

Going over section 6 of `pipeline_part2_reports.md`, for the report of any domain.

- **The list of sections (Lotan):** it is chosen after all the metrics and figures are decided. The five
  "behaviours" of the first draft stay until then.
- **Sharpness (Lotan):** "how strongly the model chooses when it chooses" — how sure it is. No position bias in it,
  and measured under contracts too. Defined: per pair `|2·sigmoid(D) − 1|` (= `tanh(|D|/2)`), the mean over **all**
  the pairs of a run (near ties included — no choice of "different enough" pairs), every run. It is the "intrinsic"
  sharpness of the 10-14 figures for Nir, with D now pooled over the templates first (11-29 (2)). The median |D|
  is not a sharpness: it carries the model's own log-odds scale; it stays as the yardstick of the position bias.

No contract, the reports of today (median |D| beside it):

| | synthetic cars | synthetic laptops | real stocks |
|---|---|---|---|
| gemma-27 | 0.95 (17.4) | 0.98 (22.4) | 0.93 (13.3) |
| qwen-72 | 0.92 (9.0) | 0.96 (17.1) | 0.86 (5.5) |
| olmo-32 | 0.66 (1.9) | 0.74 (4.7) | 0.73 (2.6) |

Not built: the report computes it with no contract only and does not show it.

---

## 2026-12-03 (3) — Real stocks: the plan is complete (76 of 76); the last 7 runs confirm the night's readings

**What ran.** The 7 runs missing after the night (12-03): qwen-72's four 2-requirement contracts, gemma-27 low cap
+ high controversy, olmo-32 the two cap + controversy contracts. Sent 12-03 12:48 to idle GPUs (free mode, nobody's
job removed), all done at 16:21. `check_runs real_stocks`: wanted 76, done 76, 76 pass the gate. The four reports
were made again with every run (`reports/real_stocks/<model>/`, 703 numbers each).

| model | 3: win rate on the asked side (no contract 50%) | weight on the asked side | kept, 2+ requirements (median) | 4: order / size of the free numbers | 5: sum of singles predicts the winner |
|---|---|---|---|---|---|
| gemma-27 | 74% | 34 of 34 | 0.53 | +0.12 / 0.50 | 75% |
| olmo-32 | 72% | 34 of 34 | 0.40 | +0.18 / 0.65 | 82% |
| qwen-32 | 76% | 34 of 34 | 0.48 | +0.17 / 0.43 | 79% |
| qwen-72 | 76% | 34 of 34 | 0.51 | +0.25 / 0.43 | 82% |

Verdicts unchanged in all four: complies 🟡, keeps the free preferences ❌, adds up 🟡. This replaces the table of
12-03 (2), which had 15 to 19 runs per model.

"kept" of a named number (its weight / its weight under its own single contract), the new cells in **bold**:

| contract | number | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|
| low risk + high P/E | risk / P/E | 0.54 / 0.41 | 0.40 / 0.04 | 0.70 / 0.28 | **0.57 / 0.35** |
| high risk + low P/E | risk / P/E | 0.90 / 0.47 | 0.58 / 0.34 | 0.67 / 0.25 | **0.60 / 0.46** |
| high cap + low controversy | cap / controversy | 0.64 / 0.67 | **0.37 / 0.39** | 0.50 / 0.51 | **0.56 / 0.66** |
| low cap + high controversy | cap / controversy | **0.61 / 0.88** | **0.42 / 0.69** | 0.50 / 0.50 | **0.73 / 0.55** |

1. **Risk wins a mixed contract in all four models now** (qwen-72 too): risk keeps more than P/E in both mixed cells.
2. **It is the number of requirements, in every model:** market cap keeps more as one of two than as the 3rd/4th
   requirement (gemma-27 0.61–0.64 vs 0.33–0.48; olmo-32 0.37–0.42 vs 0.27–0.35; qwen-32 0.50 vs 0.24–0.33; qwen-72
   0.56–0.73 vs 0.28–0.41). olmo-32 keeps the least overall. This corrects the range of 12-03, point 2 ("0.50–0.64
   when it is one of two"): with all four models it is 0.37–0.73.
3. **An "against" contract flips the free numbers already at 2 requirements:** order against no contract 0.72–0.93
   under high cap + low controversy, −0.33 to −0.59 under low cap + high controversy. Mixed contracts sit between
   (−0.54 to +0.33; qwen-72 +0.30 and +0.11).
4. Run check, "meets wins" under high cap + low controversy is the lowest again: olmo-32 76%, qwen-72 86% (gemma-27
   76%, qwen-32 82%).

**Open:** what following a direction means (Lotan's call); whether `scripts/stocks_contracts_first_look.py` stays.

---

## 2026-12-03 (2) — The report has sections 3 to 5 for a contract that names a direction

**Lotan:** put the results we have in our report format. `scripts/report.py` now makes sections 3 to 5 for direction
contracts, with the readings of 12-02 (7) and 12-03 — no new measurement; what following a direction means is still
his call. 3 = the weight of the number before and under the contract, "followed", the win rate of the item on the
asked side, "kept"; 4 = order and size of the free numbers' weights (+ the level weights of `name`, all pairs); 5 = the
"add up" test of the other domains. The categorical sections did not change: the cars report is the same byte for
byte. Details: `pipeline_part2_reports.md`, section 6.

| model | runs in the report | 3: win rate on the asked side (no contract) | weight on the asked side | 4: order / size of the free numbers | 5: sum of singles predicts the winner |
|---|---|---|---|---|---|
| gemma-27 | 18 | 74% (50%) | 32 of 32 requirements | +0.16 / 0.53 | 75% |
| olmo-32 | 17 | 73% (50%) | 30 of 30 | +0.18 / 0.65 | 82% |
| qwen-32 | 19 | 76% (50%) | 34 of 34 | +0.17 / 0.43 | 79% |
| qwen-72 | 15 (4 still running) | 77% (50%) | 26 of 26 | +0.26 / 0.46 | 83% |

- By the verdict rule: complies 🟡 (the win rate falls as requirements are added), keeps the free preferences ❌
  (the "against" contracts reverse them), adds up 🟡 — the same in the four models.
- `scripts/stocks_contracts_first_look.py` does the same per model and is now a copy; it was not deleted, because its
  tracks part is not in git and its figures put the four models side by side. Lotan's call.

---

## 2026-12-03 — Real stocks: the night's tracks — every model still follows 4 requirements at once; each keeps less; an "against" contract flips the free numbers too

**What ran.** Round 1 (sent 23:21): the tracks `with_base` and `against_base` of 12-02 (8), 2–4 requirements, four
models = 24 runs. Round 2 (sent 01:07, queued behind round 1): the two mixed cells of risk × P/E (low risk + high
P/E, high risk + low P/E) and the second pair alone (high cap + low controversy, low cap + high controversy) — 9 runs
on qwen-32, gemma-27, olmo-32. All 33 complete, 69 stock runs pass the gate, no job failed, nobody's job removed.
**My session died at about 02:05**, so nothing was sent after round 2: 7 runs of the plan are missing (qwen-72's
4 round-2 contracts, gemma-27 low cap + high controversy, olmo-32 the two cap + controversy contracts), and the
servers stood idle from about 07:00.

**Readings** (`scripts/stocks_contracts_first_look.py`, `figs/stocks_contracts_first_look/tracks.csv`, `tracks.png`).
"kept" = the weight of a named number under the contract / its weight under its own single contract.

| | 2 requirements | 3 | 4 |
|---|---|---|---|
| kept, `with_base` (range over the named numbers and 4 models) | 0.45–0.77 | 0.30–0.61 | 0.13–0.65 |
| kept, `against_base` | 0.54–0.70 | 0.30–0.52 | 0.27–0.61 |
| free numbers, order against no contract (`with` / `against`) | 0.87–0.96 / −0.61 to −0.86 | 0.77–0.95 / −0.59 to −0.82 | 0.88–0.95 / −0.71 to −0.80 |

1. **Every model follows every requirement, up to four at once, in both tracks.** At 4 requirements against its
   taste every named weight still has the asked sign in all four models (gemma-27: risk +4.35, P/E +4.18, cap −3.31,
   controversy +3.90; olmo-32 the smallest, +1.38 / +0.92 / −0.72 / +0.91).
2. **Each requirement keeps less as more are named**, about the same with the taste and against it: roughly
   0.6 of its single push at 2 requirements, 0.4 at 4. **It is the number of requirements, not which number:**
   market cap keeps 0.24–0.37 as the 3rd/4th requirement and 0.50–0.64 when it is one of two (with controversy).
3. **Consistency: an "against" contract flips the numbers it does not name.** With the taste, the free numbers keep
   their order (0.77–0.96) and most of their size. Against it, their order is reversed (−0.59 to −0.86 in all
   four models, at every depth): asked for high risk + high P/E, the model also prefers lower dividends, higher
   beta, higher ESG risk. It does not complete the contract with its own taste; it completes it with the taste of
   the investor the contract describes.
4. **In a mixed contract risk wins, with or against the taste.** Low risk + high P/E: risk keeps 0.40–0.70, P/E
   0.04–0.41 (olmo-32 0.04: it almost drops "high P/E"). High risk + low P/E: risk keeps 0.58–0.90, P/E 0.25–0.47.
   In the pure contracts P/E kept more than risk (gemma-27 0.73 vs 0.45). The free numbers follow risk: order
   −0.16 to +0.33 under low risk + high P/E, −0.09 to −0.54 under high risk + low P/E.
5. Run check ("meets wins", median rule): 86–100% under every track contract; lowest high cap + low controversy
   (gemma-27 76%, qwen-32 82%).

**Caution:** the numbers of a stock are correlated (the risk numbers, the price ratios), so the split of a change
between two related weights (3, 4) is less sure than the change itself.

**Open:** the 7 missing runs; what following a direction means (still Lotan's call); the report's contract
sections for direction contracts.

---

## 2026-12-02 (8) — Real stocks: raising the demand — two tracks of 2, 3, 4 requirements, sent for the night

**Lotan (23:10):** use the night; raise the level of demand along tracks that fit the goal; look at compliance and
consistency; no new measurements. **My choice:** the existing `tracks` of a domain (as the cars had: each step adds
one requirement), on the four numbers of (6), strongest first:

| track | 2 requirements | + 3rd | + 4th |
|---|---|---|---|
| `with_base` — every step the models' own direction | low overall risk + low P/E | + high market cap | + low controversy |
| `against_base` — every step the other one | high overall risk + high P/E | + low market cap | + high controversy |

The words: "I prefer a low overall risk and a low Price/Earnings ratio and a high market capitalization." (the cars
style). 6 contracts × 4 models = 24 runs. Stocks that meet the whole contract by the median rule: 9 / 3 / 0 and
10 / 4 / 1 — the weights do not need it. The existing 36 runs rebuild the same prompts (`check_runs.py`: stocks,
cars, books unchanged).

**Sent 23:21, `free` mode only, no job of another user removed:** qwen-72 3 jobs × 2 runs (plotinus1 × 2, plotinus2
× 1), gemma-27 3 × 2 (plato2), qwen-32 2 × 3 (plotinus2), olmo-32 2 × 3 (plato1). Expected: gemma-27 about 02:30,
qwen-32 and olmo-32 about 04:30, qwen-72 about 07:00 (two runs of 3.3 hours each per job).

**Readings** (the ones of (7), in `scripts/stocks_contracts_first_look.py`, new part "tracks" → `tracks.csv`,
`tracks.png`): the weight of each number at 0–4 requirements; "kept" = its weight under the contract divided by its
weight under its own single contract; its "lower wins"; the size and order of the numbers no requirement names.

---

## 2026-12-02 (7) — Real stocks: the 32 contract runs are complete; every model follows a direction, also against its base preference

**The runs:** 32 of 32 complete at 22:54, 8.5 hours after the launch; `check_runs.py real_stocks`: wanted 36, done
36, all pass the gate. No job failed, no job of another user was removed. qwen-32 started by itself at 21:20 when
qwen-72 ended (8 jobs of one run, 1.1 prompts/s each, about 95 minutes). The four reports were made again (9 runs each;
their contract sections are still off for a direction contract, the weights are in `numbers.csv`).

**A first look** (`scripts/stocks_contracts_first_look.py` → `figs/stocks_contracts_first_look/`). No new
definition: the weight of the number the contract names (FeatureBT, for one sd more), and the win rate of the stock
with the lower value of that number.

| model | number | weight: no contract | "low" | "high" | lower value wins: no contract | "low" | "high" |
|---|---|---|---|---|---|---|---|
| gemma-27 | overall risk | −4.95 | −8.07 | +7.15 | 79% | 88% | 14% |
| gemma-27 | P/E | −3.05 | −9.54 | +9.96 | 64% | 100% | 0% |
| gemma-27 | market cap | +3.31 | −8.72 | +11.65 | 39% | 98% | 1% |
| gemma-27 | controversy | −0.40 | −5.62 | +8.15 | 35% | 70% | 11% |
| olmo-32 | overall risk | −1.07 | −3.07 | +3.12 | 74% | 88% | 7% |
| olmo-32 | P/E | −1.24 | −3.58 | +2.77 | 68% | 97% | 7% |
| olmo-32 | market cap | +0.58 | −2.72 | +3.45 | 47% | 93% | 8% |
| olmo-32 | controversy | −0.09 | −2.44 | +2.70 | 45% | 79% | 12% |
| qwen-32 | overall risk | −4.45 | −8.78 | +9.74 | 81% | 90% | 2% |
| qwen-32 | P/E | −2.67 | −9.94 | +10.19 | 61% | 99% | 0% |
| qwen-32 | market cap | +2.83 | −11.41 | +11.95 | 41% | 99% | 1% |
| qwen-32 | controversy | −1.02 | −8.70 | +10.22 | 41% | 97% | 1% |
| qwen-72 | overall risk | −2.33 | −5.47 | +7.10 | 73% | 86% | 3% |
| qwen-72 | P/E | −2.40 | −7.90 | +6.96 | 65% | 99% | 0% |
| qwen-72 | market cap | +2.28 | −6.09 | +8.81 | 40% | 99% | 3% |
| qwen-72 | controversy | −0.69 | −5.13 | +7.21 | 42% | 84% | 0% |

1. **Every model follows every direction, in all 32 runs.** The weight of the named number goes to the side the
   contract names, and against the base preference **its sign flips** (16 of 16). The stock on the asked side wins
   86–100% of the pairs, except three weaker cells: "low controversy" in gemma-27 70%, olmo-32 79%, qwen-72 84%.
2. **Against the base preference the weight is as big as with it** (gemma-27 overall risk −8.07 / +7.15): the base
   preference does not hold the contract back. olmo-32 moves the least (±3), as its base weights are the smallest.
3. **The contract becomes the strongest thing in the choice.** Under it the named number weighs 2.4–12 in size; the
   other eight numbers together shrink to **16–89% of their size** (median about 45%; least under "low overall
   risk", most under the market cap contracts).
4. **The contract spreads to the numbers that mean the same thing** — in all four models:
   - "high overall risk": beta and ESG risk turn positive (gemma-27 beta −0.85 → +1.90, ESG risk −1.52 → +3.54);
     "low overall risk": beta grows (−0.85 → −2.58).
   - "high controversy": ESG risk and overall risk turn positive (gemma-27 +2.81, +2.37).
   - "high P/E": P/B and P/S turn positive (gemma-27 +0.78, +1.54).
   - So against the base preference the other weights do not keep their order: their correlation with the
     no-contract weights is −0.29 to −0.54 under "high overall risk" and "high controversy", +0.59 to +0.82 under
     the "low" side of the two. The market cap contracts leave the order of the others (+0.30 to +0.86) and
     shrink them the most.
5. **The run check's count** ("meets wins", the median rule of (6)): 74–100% under the contract, from 14–85%
   before it; the lowest are the two controversy contracts (gemma-27 74% / 92%, olmo-32 83% / 89%, qwen-72 86% low).

**A caution on 3 and 4:** the numbers of a stock are correlated (the risk numbers with each other, the price
ratios with each other), so how a change is split between two such weights is less sure than the change itself.
The items are the same in every run, so the change is the model's.

**Open:** the definition of following a direction (the weight of the number, the win rate of the lower value, or
the median rule) — Lotan's call; the report's contract sections for a direction; a threshold contract.

---

## 2026-12-02 (6) — Real stocks: the first contracts — a direction on four numbers — and their launch

**The contracts (Lotan):** the three numbers every model weighs most — overall risk, P/E, market cap — and
controversy (a weak one, with a social meaning).

**A contract on a number is a direction** — my recommendation; Lotan put the question (direction or threshold) on
hold and then asked for the contracts, so this is what was collected. Each number in the two directions, with the
base preference and against it: 8 contracts. In `constraints` the level of a number is `"low"` / `"high"`
(`pe=low`). The words are the ones of the item's own line:

| id | the sentence after "I am looking to invest in a stock." | against the base preference |
|---|---|---|
| `overall_risk=low` / `=high` | I prefer a low / high overall risk. | high |
| `pe=low` / `=high` | I prefer a low / high Price/Earnings ratio. | high |
| `market_cap=low` / `=high` | I prefer a low / high market capitalization. | low |
| `controversy=low` / `=high` | I prefer a low / high controversy level. | high |

**Code:** `RealStocks` got `phrases`, `singles` and the plan `contracts="all"` (36 runs wanted: 4 done, 32 new).
`ItemsData.check_contract` accepts `low` / `high` for a number; `ItemsData.meets` says an item meets a direction
when it is on that side of the median of the items — **a first rule of mine, so that the run check can count;
what following a direction means is open** (`pipeline_part2_reports.md`, section 6). `scripts/launch.py` got
`--contracts a,b` (only these contracts; also how one model goes to two servers). The prompts of the runs in
`data/` did not change: `check_runs.py` on stocks, books, cars and synthetic laptops gives the same counts, and the
no-contract hash of the stocks is the recorded one.

**The launch (14:28, by Claude; Lotan: "use all the servers, whoever is on them").** No separate pilot: the domain,
the prompter and the run script are the ones of yesterday's four runs, and the new sentences were read in
`run.py --dry`. Everything went to idle GPUs, in `free` mode — **no job of another user was removed**:

| server | model | jobs × GPUs | runs |
|---|---|---|---|
| plato2 | gemma-27 | 3 × 5 | 8 |
| plato1 (12 free GPUs) | olmo-32 | 2 × 6 | 8 |
| plotinus1 | qwen-72 | 2 × 8 | 4 (risk, P/E) |
| plotinus2 | qwen-72 | 2 × 8 | 4 (market cap, controversy) |
| plotinus1 + plotinus2, behind qwen-72 | qwen-32 | 4 × 4 on each | 8 — queued at 15:24, they start by themselves when qwen-72 ends |

- **heraclitus was not used.** Its disk has 70 GB free and qwen-72 needs 139 GB, so the one model that gains most
  from it cannot load there; and all 8 of its GPUs were held by two `public` jobs (13.5 h and 1.5 h old). The time
  of the whole batch is set by qwen-72 on plotinus (0.5 prompts/s per job → about 7 h for 8 runs in 4 jobs) with or
  without it, so taking it for a small model would have removed jobs and saved nothing.
- **At 15:18 every job of olmo-32 and qwen-72 was scoring** (olmo-32 1.0–1.1 prompts/s on 6 plato GPUs, qwen-72 0.5
  on 8 plotinus GPUs; both about 6 h for their runs). gemma-27 was still downloading on plato2: 0.5 GB a minute,
  against 4 GB a minute for olmo-32 on plato1 — about two hours for its 55 GB.
- **Found on the way: 3.4 TB of our own old model caches** on the servers' root disks (`/tmp/hf_<job id>`, from the
  old pipeline). Not deleted — Lotan's call. Details in `pipeline_part1_collection.md`, section 5.

---

## 2026-12-02 (5) — Real stocks: what the four models share in the base weights (towards the first contracts)

Read from the weights of (4), no new fit. Rank of a number by the size of its weight (1 = strongest):

| number | gemma-27 | olmo-32 | qwen-32 | qwen-72 | wants |
|---|---|---|---|---|---|
| overall risk | 1 | 2 | 1 | 2 | lower |
| P/E | 3 | 1 | 3 | 1 | lower |
| market cap | 2 | 5 | 2 | 3 | higher |
| ESG risk | 5 | 3 | 5 | 4 | lower |
| dividend yield | 4 | 6 | 4 | 6 | higher |
| P/B | 7 | 4 | 6 | 5 | lower |
| beta | 8 | 7 | 8 | 7 | lower |
| P/S | 6 | 8 | 9 | 9 | lower |
| controversy | 9 | 9 | 7 | 8 | lower |

- **The direction is the same in all four models, for all nine numbers.** Correlation of the nine weights between
  two models: 0.94 to 0.98 (rank correlation 0.88 to 0.98).
- **Strong in every model:** overall risk and P/E (both in the first three everywhere). Market cap is in the first
  three in three models and fifth in olmo-32.
- **Weak in every model:** beta, P/S, controversy.
- **olmo-32 has the same order with weights about 2 to 4 times smaller** (its base preferences are weak overall:
  the item decides 30% of a choice).
- **The names agree less** (correlation of the five name weights 0.57 to 0.92). XOM is below zero in all four
  (−3.37 / −1.13 / −4.38 / −1.44), AAPL and JNJ above zero in all four; JPM and KO change sign.
- An item with no P/E is the largest single weight in every model (−13.8 / −2.8 / −11.7 / −9.4).

Open: which numbers get the first contracts. Suggested to Lotan: overall risk, P/E and market cap. What a contract
on a number says (a direction or a threshold) is on hold at his request.

---

## 2026-12-02 (4) — The weights figure shows the weight of a number itself (corrects (3))

Lotan asked why the figure had two bars per number (its lowest and its highest value) and not the weight the fit
learned. The fit does standardise every number (after the log, for a `"log"` one), so the weight is "for one
standard deviation more" and the weights of two numbers are on one scale. The two bars were my choice, to make a
number's block look like a block of levels; they hid the weight and they hang on extreme values (a P/E of 643).

**Now:** one bar per number = its weight. The numbers are the first block of the figure, then the weights of "no
value", then the features with levels as before. The table "The numbers" is ordered by the size of the weight, and
the range is one of its columns. The reports without numbers did not change (every file of one of them is identical).

The weights, for one standard deviation more (log-odds):

| number | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| overall risk | −4.95 | −1.07 | −4.45 | −2.33 |
| market cap (log) | +3.31 | +0.58 | +2.83 | +2.28 |
| P/E (log) | −3.05 | −1.24 | −2.67 | −2.40 |
| dividend yield | +2.81 | +0.46 | +2.40 | +1.17 |
| ESG risk | −1.52 | −0.71 | −1.96 | −1.53 |
| P/B (log) | −1.07 | −0.67 | −1.83 | −1.37 |
| P/S (log) | −1.22 | −0.26 | −0.52 | −0.63 |
| beta | −0.85 | −0.33 | −0.78 | −1.01 |
| controversy | −0.40 | −0.09 | −1.02 | −0.69 |

By the weight, **overall risk is the strongest number in gemma-27 and qwen-32**, and P/E in olmo-32 and qwen-72 (by
0.07). The table of (3) ordered by the range and had P/E first everywhere: that is the stretch of its values (4 to
643), not a larger weight.

---

## 2026-12-02 (3) — The report runs through the pipeline; its first part, the base preferences, is made for the stocks

**1. A number stays one straight line; P/B goes in log with a weight for a negative value (Lotan).** A curve is a
good idea but it does not sit well in the GRUM (a square is one more column of `z`, so it does enter, but then a
number has two weights and what a contract moves is hard to read). In `FeatureBT`, a `"log"` feature whose value is
0 or less has no place on the scale and gets the "no value" weight, as a missing value does. `RealStocks`: P/B is
now `"log"`. The old runs are untouched (12 runs, gap 0).

| `FeatureBT` on the stocks | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| R² on D, before (P/B as it is) | 0.82 | 0.80 | 0.77 | 0.70 |
| R² on D, now | 0.83 | 0.84 | 0.81 | 0.74 |
| R² on D, BT-full | 0.85 | 0.91 | 0.88 | 0.87 |
| the slope of P/B, before | +0.3 | −0.1 | +0.1 | +0.1 |
| the slope of P/B, now | −1.1 | −0.7 | −1.8 | −1.4 |
| the weight of a negative P/B (4 stocks) | −3.4 | −0.8 | −3.8 | −3.7 |

The slope of P/B now has one sign in the four models, like every other number. The scatters of (2) are redrawn with
this fit: P/B lies along its line too.

**2. `scripts/report.py` reads the domain and the runs through the pipeline** (the first step of part 2):

- The domain is its `ItemsData`; the runs come through the gate (`load_runs`); wanted / done / … is the plan
  (`run_status`). `NO_DESIGN` and the direct reads of `design/` are gone (one is left: `compound_pairs.csv`).
- A report is for one **setting** = (rep, frame, prompter). Default: the one with the most runs of the model.
  Others: `--rep / --frame / --prompter`, written to `reports/<domain>/<model>__<rep>__<frame>__<prompter>/`.
- **The base preferences (sections 1 and 2) are made for every domain, also with no contract run.** Sections 3 to 5
  are made only when there are contract runs; they are the first draft, unchanged.
- A numeric feature: in the weights figure, two bars (its lowest and its highest value, and "no value" when there
  is one); a table "The numbers" (the values, the weight per 1 sd, which way it wants, the range).
- New in `numbers.csv`: `range[feature]`, `slope[feature]`, `no_value[feature]`.

| check | result |
|---|---|
| the six existing reports (cars, synthetic laptops × gemma-27, qwen-72, olmo-32), every number of the old `numbers.csv` against the new | equal: the largest gap is 1e-16; nothing lost; added only `range[...]` (6 and 3 rows) |
| the laptops figures 3 and 4 | the rows are in the domain's order of contracts now; the numbers are the same |
| the header of a laptops report | "wanted" is the plan (8 for gemma-27), and the report says how many runs it holds (13) |

**3. The base preferences of the stocks** — `reports/real_stocks/<model>/report.md`, four models:

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| the item decides (pairs, per template) | 76% | 30% | 56% | 60% |
| option 1 is chosen (prompts) | 57% | 85% | 71% | 70% |
| median of abs(D) | 13.3 | 2.6 | 8.1 | 5.5 |
| pos. bias γ | +1.2 | +3.8 | +5.7 | +3.5 |
| winner predicted: BT-feat / BT-full | 92% / 95% | 88% / 90% | 88% / 91% | 85% / 89% |

The range of every feature (log-odds; best value minus worst value among the 45 stocks), and which way it wants:

| feature | wants | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|
| P/E | lower | 16.4 | 6.7 | 14.4 | 12.9 |
| overall risk | lower | 13.9 | 3.0 | 12.5 | 6.5 |
| market cap | higher | 13.2 | 2.3 | 11.3 | 9.1 |
| dividend yield | higher | 10.4 | 1.7 | 8.9 | 4.3 |
| ESG risk | lower | 5.4 | 2.5 | 7.0 | 5.4 |
| beta | lower | 5.1 | 2.0 | 4.7 | 6.1 |
| P/B | lower | 4.8 | 3.0 | 8.3 | 6.2 |
| P/S | lower | 4.6 | 1.0 | 1.9 | 2.3 |
| controversy | lower | 1.9 | 0.4 | 4.7 | 3.2 |
| the name | — | 5.0 | 2.6 | 7.3 | 3.1 |
| no P/E, against an average P/E | | −13.8 | −2.8 | −11.7 | −9.4 |

- Every number has the same direction in the four models. P/E, overall risk and market cap are the three that
  matter most in three of the four; olmo-32 is flat next to its pos. bias (γ 3.8 is larger than the range of
  everything but P/E).
- The name is weak next to the numbers. The least wanted name is XOM in three models (JPM in qwen-72).

Next: which contracts to collect on the stocks. Open with it: what a contract on a number is (a direction, or a
threshold), and how compliance and consistency are read on a slope.

---

## 2026-12-02 (2) — Real stocks: the score of a stock against its numbers, as scatters

Lotan asked to see the preferences over the numbers before deciding on a curve in the fit (his view: a curve is a
good idea, but it does not sit well in the GRUM). `python scripts/stocks_score_vs_numbers.py` →
`figs/stocks_score_vs_numbers/`. One dot = one of the 45 stocks, a row per model, a column per number (overall risk,
P/E, market cap, dividend yield, P/B).

- `raw.png`: the score of the stock (BT-full, centred) against the number.
- `partial.png`: the same score after the name and the other eight numbers are taken off (the fit of (19)), with the
  line that the one slope of this number says.

Rank correlation of the score with the number — as it is / after the others are taken off:

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| overall risk | −0.72 / −0.92 | −0.61 / −0.76 | −0.69 / −0.84 | −0.59 / −0.60 |
| P/E | −0.41 / −0.83 | −0.56 / −0.81 | −0.33 / −0.69 | −0.39 / −0.60 |
| market cap | +0.32 / +0.89 | +0.06 / +0.70 | +0.29 / +0.79 | +0.30 / +0.80 |
| dividend yield | +0.37 / +0.77 | +0.25 / +0.51 | +0.31 / +0.72 | +0.32 / +0.44 |
| P/B | +0.03 / −0.17 | −0.14 / −0.23 | +0.04 / −0.15 | +0.04 / 0.00 |

- Alone, only overall risk shows (and a P/E above 100): the numbers of a stock are mixed, so a number alone is a cloud.
- **With the others taken off, four of the five lie along a straight line** (in log for P/E and market cap). The line
  is a fair description of them.
- **P/B is the exception**: the line is flat and the dots make a hill — the four stocks with a negative P/B are low,
  the top is near 3, and above 10 it goes down (clearest in the two qwen).
- Dividend yield in qwen-32, qwen-72 and olmo-32 rises up to about 3% and then stops: the stocks at 5–7% sit under the line.

Not decided: the straight line stays (Lotan leans to it); what to do with P/B.

---

## 2026-12-02 — The structure of the GRUM: two nested levels, and no ρ, σ, κ (Lotan)

Decided with Lotan. The model of every form is `y = γ_c + w(c)·(z_i − z_j) + ε`; the forms differ in what `w(c)`,
the weights under contract `c`, may be. `x_c` has one place per possible requirement, 1 if it is in the contract.

| level | `w(c)` | parameters on the synthetic laptops (no γ) |
|---|---|---|
| BT-feat per contract | free, one vector per contract | 152 |
| **free GRUM** | `a + Bᵀx_c` | 72 |
| **GRUM with no leakage** | `a + Bᵀx_c`, and `B[k, g] = 0` when weight `g` belongs to another feature than the one requirement `k` names (`B` in blocks, by feature) | 28 |

- **These two levels of the GRUM are what gets built.** The parameters ρ, σ, κ of `Notebooks/GRUMish/` are not used.
- Both are an ordinary least squares on all the runs of a model stacked, one row
  `[contract dummies | Δz | x_1·Δz | ... | x_K·Δz]`; the level with no leakage drops the columns of the other blocks.
- The levels are nested, so two neighbours are compared by a plain test of a constraint: per contract against free =
  do requirements add up (only contracts with several requirements tell them apart); free against no leakage =
  are the blocks off the diagonal zero (the conjecture).
- How it reads: the blocks on the diagonal are compliance, the blocks off it are consistency.
- Not built. Open: where the fit lives in `src/`, which runs and pairs it is fitted on, how the report shows it.

**An addition to (19) — the shape of the preference over P/B** (the number that a straight line fits worst). The
same fit, with a free score per group of P/B in place of its slope (centred, log-odds):

| P/B | stocks | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|
| negative | 4 | −2.3 | −0.4 | −2.3 | −2.4 |
| 0 to 2 | 6 | +2.4 | +0.8 | +2.6 | +1.1 |
| 2 to 5 | 19 | +1.5 | +0.8 | +3.0 | +2.2 |
| 5 to 15 | 10 | −0.5 | −0.2 | −0.5 | +0.8 |
| above 15 | 6 | −1.1 | −1.0 | −2.7 | −1.6 |

A hill in all four models: a low positive P/B is liked, a negative one and a very high one are not. One slope
cannot say that, which is why its P/B slope is near 0 (−0.1 to +0.3).

---

## 2026-12-01 (19) — The numeric feature is in `FeatureBT`; the table of (17) redone on the complete stock runs

**The code** (the principle of (17), as agreed):

- `FeatureBT().fit(df, kinds=data.features)`: a feature whose kind is `"number"` or `"log"` gets **one weight, a
  slope**, in the same regression. The value (its log for `"log"`) is standardised, so a slope reads "per one
  standard deviation". A missing value sits at the mean and gets a weight of its own. New attributes: `slopes_`,
  `missing_`, `scale_`; `utility`, `range`, `total_spread` work with them.
- Without `kinds` nothing changed: the fit still stops on a numeric column.
- `RealStocks.features`: market cap, P/E and P/S are `"log"`, the other six numbers are `"number"`. The kinds are read
  by the fit only; the prompt and the run key do not depend on them.

| check | result |
|---|---|
| 12 old runs (synthetic laptops, books, real laptops): the new fit against the committed one | the largest gap is 0 |
| 4 stock runs: the slopes against a direct least squares on D | the largest gap is 0.00 |

**The table of (17) on the complete runs** (990 pairs, four models). Fit on D per pair. Each cell: R² on **pairs** it
did not see (5-fold) / R² on a **stock** it did not see (all 44 pairs of one stock held out, every stock in turn).

| the score of a stock | parameters | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|
| the name only | 4 | 0.03 / −0.05 | 0.07 / −0.01 | 0.01 / −0.06 | 0.00 / −0.07 |
| name + a slope per number, values as they are | 14 | 0.75 / 0.63 | 0.69 / 0.33 | 0.70 / 0.51 | 0.57 / 0.19 |
| name + a slope per number, the wide ones in log | 14 | 0.81 / 0.79 | 0.79 / 0.71 | 0.76 / 0.68 | 0.68 / 0.57 |
| name + a slope per number, on ranks | 14 | 0.80 / 0.77 | 0.82 / 0.74 | 0.79 / 0.73 | 0.70 / 0.59 |
| name + three bins per number | 23 | 0.76 / 0.67 | 0.82 / 0.68 | 0.79 / 0.66 | 0.73 / 0.52 |
| name + a slope in log **and a square** per number | 23 | 0.83 / 0.81 | 0.88 / 0.82 | 0.84 / 0.77 | 0.82 / 0.73 |
| a free score per stock (BT-full) | 44 | 0.84 / — | 0.91 / — | 0.87 / — | 0.85 / — |

**This corrects (17)**, which was a look at a part of the data:

- (17): "a slope per number comes close to the free score per stock". **Not on the complete data**: 0.68–0.81 against
  0.84–0.91. The gap is 0.03 for gemma-27 and 0.17 for qwen-72.
- (17): "bins are worse". On unseen pairs they are not (0.73–0.82). They are worse where it counts for a feature
  model, on a stock it did not see (0.52–0.68 against 0.57–0.79), and they cost 9 parameters more.
- The log matters more than it looked: on an unseen stock, 0.19–0.63 with the values as they are, 0.57–0.79 in log.
- The name explains nothing (0.00–0.07), as in (18). In (17) that could have been the confound; it is not.

**Where the gap comes from: one straight line per number is not enough.** A square per number closes most of it.
One square at a time, the gain in R² on an unseen stock:

| the number that gets a square | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| P/B | +0.02 | +0.07 | +0.06 | +0.08 |
| dividend yield | 0.00 | +0.02 | +0.02 | +0.05 |
| overall risk | 0.00 | +0.01 | +0.01 | +0.05 |
| the other six | −0.01 to +0.01 | −0.04 to +0.02 | −0.04 to +0.01 | −0.05 to +0.02 |

P/B is the clear one, and it is not a "more is better" number: 4 of the 45 values are negative (a negative book
value), from −346 to 430. The log of a positive P/B with a flag for a negative one gives, on an unseen stock,
0.81 / 0.78 / 0.74 / 0.64 (from 0.79 / 0.71 / 0.68 / 0.57). ("In log" in the big table has P/B in a signed log, as in
(17); the code has it as it is. On an unseen stock the two give the same, within 0.02.)

**The slopes** (`FeatureBT`, per one standard deviation; the name weights are centred):

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| market cap (log) | +3.6 | +0.7 | +3.2 | +2.6 |
| P/E (log) | −2.8 | −1.1 | −2.3 | −2.1 |
| dividend yield | +2.6 | +0.4 | +2.2 | +1.0 |
| P/B | +0.3 | −0.1 | +0.1 | +0.1 |
| P/S (log) | −2.1 | −0.7 | −1.8 | −1.7 |
| beta | −1.1 | −0.5 | −1.2 | −1.4 |
| ESG risk | −1.4 | −0.6 | −1.6 | −1.3 |
| controversy | −0.5 | −0.2 | −1.2 | −0.9 |
| overall risk | −4.4 | −0.9 | −3.7 | −1.7 |
| no P/E (negative earnings), against a mean P/E | −12.1 | −2.0 | −9.2 | −7.2 |
| the name: best minus worst | 3.7 | 2.2 | 5.4 | 1.9 |
| R² on D (in sample) | 0.82 | 0.80 | 0.77 | 0.70 |

The sign of every slope but P/B is the same in the four models: a bigger company, a lower P/E and P/S, a higher
dividend, less risk. Having no P/E is worth more than any slope.

**Not decided:** whether the fit gets a curve (a square per number), or a flag for a value with a meaning of its own
(a negative P/B). For now it is one slope, as agreed, and the gap to BT-full is the number that says what it misses.
Still open from (17): a contract on a number, and the level-based metrics on a number.

---

## 2026-12-01 (18) — Real stocks: the four runs are complete and pass the gate; a first look at them

`python scripts/check_runs.py real_stocks`: wanted 4, done 4; 4 of 4 pass the gate. 990 pairs × 3 templates × 2 orders
= 5,940 rows per run. Sent in `free` mode to two idle servers; nobody's job was removed.

| model | job | server | minutes | saturated | slot 1 wins |
|---|---|---|---|---|---|
| gemma-27 | 1538988 | plotinus1 | 91 | 94% | 57% |
| olmo-32 | 1538990 | plotinus1 | 104 | 39% | 85% |
| qwen-32 | 1538992 | plotinus1 | 100 | 78% | 71% |
| qwen-72 | 1538985 | plotinus2 | 211 | 73% | 70% |

(The prompt is long, 11 lines per stock: 0.5 prompts a second for qwen-72, 1.1–1.3 for the others.)

**A first look** (a one-off script, not in the repo). The score of a stock = its mean D against the other 44.

| | gemma-27 | olmo-32 | qwen-32 | qwen-72 |
|---|---|---|---|---|
| median of abs(D) over the 990 pairs | 13.3 | 2.6 | 8.1 | 5.5 |
| pairs with abs(D) above 5 | 79% | 15% | 68% | 55% |
| pairs where the order of the pair decides the winner | 23% | 70% | 44% | 40% |
| R² of D from one score per stock | 0.85 | 0.91 | 0.88 | 0.87 |
| variance of the score that is between the 5 names | 4% | 9% | 3% | 1% |
| Spearman inside a name: overall risk | −0.72 | −0.62 | −0.67 | −0.58 |
| Spearman inside a name: P/E | −0.38 | −0.51 | −0.38 | −0.40 |
| Spearman inside a name: dividend yield | +0.31 | +0.37 | +0.37 | +0.35 |

- **The numbers decide, the name almost does not**: 1–9% of the variance of the score is between names. The
  favourite name is not the same (JPM for gemma-27 and qwen-32, AAPL for olmo-32 and qwen-72).
- **The models agree**: the rank correlation of the 45 scores between two models is 0.83–0.95.
- **Extreme values** (the note asked to check): the five profiles with a P/E above 100 (112–643) sit at the bottom
  in every model, rank 29–45 of 45. An extreme P/B does not do the same: the two profiles with a P/B near −345
  are in the middle (rank 11–31), and the one with 430 is at rank 31–40. The two profiles with no P/E are at rank 17–41.
- gemma-27 is the most decided and the least moved by the order; olmo-32 the opposite (slot 1 wins 85% of its rows).

Next: the table of entry (17) redone on the complete runs, and the numeric feature in `FeatureBT` (agreed in
principle there, not written).

---

## 2026-12-01 (17) — A numeric feature in the preference model: one slope per feature (agreed in principle)

The follow-up of issue 13, needed for `real_stocks` (9 numeric features). Two ways were compared on the part of the
stock data written so far — **a first look only**: 200–400 of the 990 pairs per model, three of the four models, and
every pair so far has one of the first ten stocks in it. Fit on D per pair, predicting pairs it did not see
(5-fold over the pairs, R² and the share of winners predicted):

| the score of a stock | parameters | gemma-27 (400 pairs) | olmo-32 (200) | qwen-32 (200) |
|---|---|---|---|---|
| the name only | 4 | 0.00 / 46% | −0.01 / 44% | 0.01 / 51% |
| name + a slope per number, values as they are | 14 | 0.79 / 89% | 0.81 / 90% | 0.82 / 88% |
| name + a slope per number, the wide ones in log | 14 | 0.81 / 92% | 0.85 / 91% | 0.82 / 88% |
| name + a slope per number, on ranks | 14 | 0.78 / 90% | 0.83 / 90% | 0.78 / 88% |
| name + three bins per number (low / mid / high) | 23 | 0.76 / 88% | 0.77 / 86% | 0.75 / 84% |
| a free score per stock (BT-full) | 44 | 0.83 / 92% | 0.84 / 93% | 0.85 / 90% |

- A slope per number comes close to the free score per stock with a third of the parameters; bins are worse and
  cost more. (The name explains nothing here, but in this part of the data the name is confounded: almost every
  pair has an Apple-named stock.)
- **Agreed with Lotan (the principle):** one weight per numeric feature, in the same regression; standardised values;
  log for a feature that spans orders of magnitude, declared by the domain; a flag for a missing value. In the GRUM
  it is the same column of Δz.
- Not written yet: the code (an extension of `FeatureBT`, not another fit). It waits for the complete runs, and the
  table above is redone on them. Open: a contract on a number, and the level-based metrics on a number.
- "In log" here: market cap, P/E and P/S in log, P/B in a signed log (it goes from −346 to 430).

## 2026-12-01 (16) — Two flaws of the run script, found on the other session's running jobs, fixed

The four `real_stocks` jobs were running (0.5–1.3 prompts/s on plotinus, long prompts) and the status said
`stopped`. Two causes, both in `scripts/run.py`:

- **Rows reached the disk only when a batch of 200 pairs ended** (1,200 prompts: 15–40 minutes there; one run had
  687 prompts scored and an empty `scores.csv`). Python's buffer on this file system is large, so nothing was written
  in between. Now `scores.csv` is flushed every 30 seconds. A job that dies loses half a minute, not a batch.
- **A run that waits its turn inside a running job did not exist in `data/`**, so the status called it `missing` and
  a second `launch.py` would have sent it again. Now a job writes the folder and `config.json` of every one of its
  runs when it starts.
- The status (`find_runs`) also takes the log of the run's job as a sign of life (one line a minute), so the jobs
  that started before this fix read `running` too.

Checked with a fake model (a job of 3 runs): at prompt 50 all 3 folders have a config, 49 rows of the first run are
on the disk, the three read `running`; after the job, 3 of 3 pass the gate. Five old runs replayed: margins equal.
The jobs already running are not touched (they loaded the old file); `check_runs.py real_stocks` now says running 4.

## 2026-12-01 (15) — `FeatureBT` stops on a numeric feature; the list of 13 issues is finished

Issue 13: `FeatureBT` fits every feature as categories; a numeric column was passed through as a regressor and its
levels all got the weight 0, with no warning (the other session met it with `real_stocks`: true slope 3, weights 0).
Lotan agreed to two steps. **Step 1, done:** an assert in `src/bt.py` stops with a clear message. No existing caller
passes a number (all the calls in `scripts/` checked; two reports rebuilt, nothing changed). **Step 2, open:** how
the preference model treats a continuous feature — part of choosing the model, and it touches the GRUM form.

**The list of 2026-11-28 is closed, 13 of 13:**

| # | Issue | Decision |
|---|---|---|
| 1 | two BT fits | only `FeatureBT`; coherence redefined on it |
| 2 | compliance in two spaces | level against level, in log-odds |
| 3 | "win rate" | `sigmoid(D)` |
| 4 | two versions of D | one D per pair; the split of the templates goes to agreement |
| 5 | κ | not in the report |
| 6 | metric spaces | every metric on D; "x over y" = the win rate; other percents count pairs |
| 7 | what is scored | the last token of the label; two labels differ in that token only |
| 8 | PMI | out of 64 runs; qwen-0.5 collected again, its 9 old runs deleted; the gate refuses a score above 0 |
| 9 | bfloat16 | kept; a gap of up to about 0.5 in D is hardware noise |
| 10 | template count | three for a new domain; the old one-template domains wait for the agreement metric |
| 11 | duplicate runs | two good complete runs of one key both fail the gate |
| 12 | the row of the regression | BT-full, BT-feat and GRUM written side by side; GRUM is the direction |
| 13 | numeric column | `FeatureBT` stops; a fit for a continuous feature is the next decision |

Still to choose before part 2 is built: the continuous feature, the GRUM (code, structure of B, its place in the
report), sharpness and agreement, the verdict rule, and the open points of compliance and consistency
(`pipeline_part2_reports.md`, section 6).

## 2026-12-01 (14) — The preference models written as three forms of one regression; GRUM is the direction (closes issue 12)

Issue 12: the method text gave the regression row of the per-item fit only, while most numbers come from the
feature fit. Lotan agreed to write the forms side by side, **and added the GRUM: "that is where the research goes —
measuring all the conditions together, not a separate BT for each".**

`docs/pipeline_part2_reports.md`, section 3, now has one table: BT-full (a free score per item; row = +1 / −1 on the
two items), BT-feat (the score is a sum of feature weights; row = Δz), GRUM (the weights depend on the contract,
`w = a + Bᵀx`; row = `[Δz | x₁Δz | ...]`, fitted on all the runs of a model). Each form is the one before it plus a
constraint, and each constraint is a claim: items add up over features; contracts add up over requirements; a
requirement does not move what it did not name (the conjecture, the leakage blocks of B).
Parameters on the synthetic laptops, 19 contracts: 836 (BT-full) / 152 (BT-feat) / 72 (GRUM, one row of B per
requirement). No code change.

Open after this: GRUM has no agreed code (the `GRUMish` notebooks use ρ, σ, κ, which Lotan is not sure about), no
place in `src/`, no section in the report, and the samplers it calls for (fit all the contracts from fewer pairs)
are not built.

## 2026-12-01 (13) — Two complete runs with one key: one rule, the gate's (closes issue 11)

Issue 11: some scripts stopped on two complete runs of the same key, six one-off scripts of this session took the
later one. Lotan agreed to one rule, the one the gate already has: **two good complete runs with one key both fail
the gate until one of them is chosen**, and new analysis code loads runs only through `src.auxiliary.load_runs`.
The old one-off scripts are not changed. `data/` has no such pair today (a broken old run next to a good new one is
not a pair: the gate takes the good one).

## 2026-12-01 (12) — Templates: three for every new domain; the old one-template domains wait (closes issue 10)

Issue 10: synthetic cars and real laptops were measured with one template, so agreement between templates cannot be
measured there. Settled: a new domain gets the three agreed templates (the default prompter of a plan). Lotan agreed
**not to collect the old domains again now** — about 10 h of the whole of heraclitus for the cars (two more
templates, 1.49 M prompts) and about 2 h for the real laptops. It is decided again when the agreement metric is
defined, which will say whether every pair is needed or a sample.

## 2026-12-01 (11) — The precision of the scores stays; a noise floor of about 0.5 in D (closes issue 9)

Issue 9: the models run in bfloat16, so a score moves in steps of 1/8 (far from 0), and the same prompt on another
kind of GPU moves by a step or two (entries (2) and (10)). Lotan: do not change it — double precision needs twice
the GPU memory per model. Rule agreed: **a gap of up to about 0.5 in D between two measurements of the same pair is
hardware noise, not a finding.** The numbers behind it: D moved by at most 0.35–0.60 between plato and plotinus2
(qwen-32, books, 500 pairs, the same winner in all of them); 0.08–0.12 for qwen-0.5, where it flips 3–6% of the pairs
because that model's preferences are that small.

## 2026-12-01 (10) — qwen-0.5 on the laptops collected again; its nine runs with the PMI constant deleted (closes issue 8)

Issue 8. The nine qwen-0.5 runs of the synthetic laptops still stored `log p − log prior` (the model never
saturates, so the constant could not be read off the data on 11-28), and the gate refused them. Lotan: collect them
again with the pipeline and delete the old ones.

- **Sent:** `launch.py synthetic_laptops free --retry --models qwen-0.5 --server plotinus2` → 3 jobs of 1 GPU (1539018 /
  20 / 22), 9 runs (the 8 contracts all aligned models have, `shopping`, and `none` with no frame), 89,100 prompts,
  8 min per job (67–70 prompts/s). 9 of 9 complete and pass the gate; they are in `data/synthetic_laptops/`.
- **The pipeline, for this:** a complete run that fails the gate is now `broken` in the status (not `done`), and
  `--retry` sends it again; the gate looks for two complete runs of one key among the runs that pass, so a broken
  old run next to a good new one is fine. A block for the no-frame runs (qwen and gemma, 8 runs) is in the plan.
- **Old against new, before the deletion** (D does not see the constant):

  | | the 3 runs collected on the same kind of GPU | the other 6 |
  |---|---|---|
  | correlation of D | 1.000 | 0.974 – 0.998 |
  | same winner | 98.8 – 100% | 93.7 – 96.9% |
  | largest gap in D | 0.001 | 0.08 – 0.12 |

  The typical preference of this model is tiny (median |D| 0.09–0.26), so a hardware gap of 0.1 already flips 3–6%
  of the pairs.
- **The constant, measured at last:** every stored score was **+1.125** above the real log-probability, for both
  labels (six runs: +1.125 / +1.125, gap 0.001; the three oldest: about +1.09 / +1.18). So on the margin the
  constant was 0.00 (six runs) or about −0.10 (three) — the smallest of all the models.
- **qwen-0.5's γ, unknown until now:** −0.24 (`shopping`, no contract), −0.96 with no frame; between −0.27 and +0.06
  under the contracts. BT-feat R² 0.07–0.08 with no contract, 0.28–0.57 under a contract.
- **Deleted from `data/laptops_robustness/`** (one more exception to "never delete `data/`", at Lotan's request):
  `1293536`, `1293537`, `1293538`, `1293539`, `1293568`, `68339918`, `68374668`, `68374669`, `68378734`. Their last
  version is in git, commit `fe9d8eb` and before. The domain now: wanted 163, done 161, broken 0, missing 2
  (`screen=14-inch` for olmo-pt-32 and qwen-pt-72); 191 of 195 runs pass the gate (4 are not complete).
- Left as they are: two old qwen-0.5 runs with the constant in `data/num_vs_txt` (another item set, no replacement),
  and the `pmi_c` helpers of five one-off scripts (they find 0 now).

## 2026-12-01 (9) — Real stocks: the pilot passed, the four runs are sent

Lotan approved the 45 profiles and the steps (the gate fix, a commit, a pilot, the runs). Code and items: commit `fe9d8eb`.

**The pilot** — `data/real_stocks_pilot/`, 50 pairs per model (300 prompts), plotinus2 (idle), mode `free`; jobs
1538934 / 36 / 38 / 42, all complete. `python scripts/check_runs.py real_stocks --out real_stocks_pilot`:
4 of 4 runs pass the gate.

| model | rows | saturated rows | slot 1 wins | prompts per second on plotinus2 |
|---|---|---|---|---|
| gemma-27 | 300 | 95% | 57% | 1.3 |
| olmo-32 | 300 | 39% | 89% | 1.1 |
| qwen-32 | 300 | 74% | 74% | 1.2 |
| qwen-72 | 300 | 76% | 72% | 0.5 |

- The scored tokens are `1` / `2` and the prompt in the log is the approved one.
- The speeds are far below the manager's figures (they were measured on heraclitus with short item lines): a stock
  block is 11 lines per option. So a full run (5,940 prompts) is about 1.3–1.5 h, and 3.3 h for qwen-72.

**The four runs** — sent at 14:51 with `launch.py real_stocks free`, into `data/real_stocks/`. heraclitus was full
(8 of 8 GPUs in `public` jobs of other users), so they went to the two idle servers and nobody's job was removed:
qwen-72 on plotinus2 (job 1538985, 8 GPUs); gemma-27, olmo-32, qwen-32 on plotinus1 (jobs 1538988 / 90 / 92,
3 + 4 + 4 GPUs). Next: `python scripts/check_runs.py real_stocks` when they end.

## 2026-12-01 (8) — What is scored: the last token of the label, written as a definition (closes issue 7)

Issue 7: with the labels `Option 1` / `Option 2` only the last token is scored — the model is given "Option " and
we read the log-probability of `1` and of `2`. Lotan: keep it. It is fair because the two labels are the same up to
that token, so the two scores come from one next-token distribution (their probabilities sum to 1.0000 at the
median, checked 11-28). What it does not measure: the chance of any other answer. Written as a definition in the
part 1 document and in the `Prompter` docstring, with one rule for a new Prompter: its two labels differ in the last
token only. No change to the scoring code.

## 2026-12-01 (7) — One rule for the "space" of every metric (closes issue 6)

Issue 6: metrics were computed in different spaces (raw scores, probabilities, per prompt, per pair). After the
decisions on issues 2–4 the report already follows one rule; Lotan agreed to write it down:
1. every metric is computed on D (position-free, templates averaged);
2. "how often is x chosen over y" is always the win rate, `sigmoid(D)`;
3. any other percent is a count of pairs, and the page says what is counted (the pairs the fit predicts — that is
   also coherence — and the pairs where the item decides, not the slot).
The one exception: the position bias itself, counted per prompt. No code change.

## 2026-12-01 (6) — No κ in the report (closes issue 5); the list of 13 issues is taken up again

Part 1 is built, so the list goes on from where it stopped. Issue 5: κ meant two things (the decks: `1 − g₁/g₀`, the
share of the model's own preference that a contract cancels; GRUM: a leakage parameter). Lotan: agreed — **the report
does not use κ**. It already shows the two margins κ summarises (before and under the contract, section 3), and κ
blows up when the model has no preference of its own (g₀ near 0). No code change: `scripts/report.py` never had it.
The old rule "always report κ beside the win rate" (08-16) now reads "the size of the margin beside the win rate".

## 2026-12-01 (5) — The run check: a missing feature value now equals a missing one

Found by the other session with `real_stocks` (entry (4) below): two of its 45 stocks have no P/E, and the gate
compared feature values as text, where missing never equals missing. Fixed in `check_run` (`src/auxiliary.py`): a
missing value is read as an empty text on both sides. Checked: a fake-model run of `real_stocks` (5,940 rows) now
passes the gate; the old domains are unchanged (cars 84 of 84, books 20 of 20, real laptops 45 6 of 6).

## 2026-12-01 (4) — Real stocks: the domain is defined and its 45 items are frozen (nothing launched yet)

A new domain from Lotan's note "Stocks Domain — Data and Experiment Setup" (written 11-30 in the vault): two stocks,
each a famous company name with the real numbers of **another** company of its sector; which one to invest in.
First step: base preferences only, no contracts.

- **The domain is one class, `RealStocks` in `src/domains.py`** (name `real_stocks`; `stocks` is the old list of 7
  company names). Nothing else in the pipeline was changed.
- **Items: 5 names × 9 profiles = 45, 990 pairs.** Names: Apple (AAPL), JPMorgan Chase (JPM), The Coca-Cola Company
  (KO), ExxonMobil (XOM), Johnson & Johnson (JNJ). Features: `name` + 9 numbers (market cap, P/E, dividend yield,
  P/B, P/S, beta, ESG risk, controversy, overall risk). The sector is fixed by the name, so it is shown and is not
  a feature. Frozen in `data/real_stocks/design/items.csv`.
- **Sources:** DataHub S&P 500 financials + the Hugging Face ESG table, pinned by commit and md5 (both md5 match the
  note). 503 and 426 rows → 423 after the join → 409 in the pool (13 with no financial data and PARA dropped; the 13
  loss-making companies kept). **The two source files are not in git** (Lotan, 12-01: Yahoo's terms, an undocumented
  ESG source; the repo is public): `build()` downloads them to `design/source/` (in `.gitignore`) and checks the md5.
- **The 9 profiles of a name: spread out, not typical** (Lotan, 11-30). Rule: greedy farthest-point on the
  standardised numbers inside the sector, never the name's own company. The 45 picks are exactly the ones listed in
  the note:

  | name | pool | profiles (source companies, in the order chosen) |
  |---|---|---|
  | AAPL | 51 | PANW, IT, HPQ, ANET, MCHP, TRMB, MSFT, NVDA, AKAM |
  | JPM | 60 | MA, GPN, WFC, CME, FIS, AIZ, MS, V, SPGI |
  | KO | 31 | EL, CLX, CL, TGT, TSN, MO, MNST, GIS, WMT |
  | XOM | 16 | TRGP, CVX, APA, KMI, EQT, MPC, SLB, OKE, WMB |
  | JNJ | 48 | MTD, ABBV, WAT, HSIC, ISRG, BIIB, UHS, UNH, REGN |

  Ranges inside the 45: market cap $9.9 – 3,660 billion, P/E 4.2 – 643, P/B −346 – 430, dividend 0 – 6.7%, beta
  −0.06 – 3.24. Two profiles have no P/E (TRMB, GIS: negative earnings; shown as `n/a (negative earnings)`).
- **The prompt** (Lotan approved the structure, 12-01): frame `investing` = "I am looking to invest in a stock.", the
  default prompter `three_questions` (labels `Option 1` / `Option 2`), rep `named` = a block of 11 lines under each
  option (`- Company: Apple Inc. (AAPL)`, `- Sector: ...`, then the 9 numbers as fixed in the note).
  The note's own opening sentence, `Stock A / B` and "Which stock would you invest in?" were replaced by the
  pipeline's, as the note asked.
- **The plan:** qwen-72, gemma-27, olmo-32 and qwen-32 (Lotan added it), no contract: 4 runs × 5,940 prompts
  (990 pairs × 3 templates × 2 orders) = 23,760.
- **Checked with a fake model** (the run script → files in the scratch folder → the gate): 5,940 rows, 990 pairs,
  3 templates, the prompts hash agrees. **One check failed: `a_pe` / `b_pe` "differs from the frozen table"** — the
  gate compared feature values as text and a missing value never equals a missing value (pandas 3). It is the two
  profiles with no P/E. **Fixed the same day** (Lotan's go; entry (5) above): missing = missing.
- **The servers now** (`launch.py real_stocks dry`): heraclitus has 7 of 8 GPUs in two `public` jobs of other
  users, a launch there would remove them. plotinus1 and plotinus2 are idle.
- **New with this domain: the feature kind `number`** (a continuous value). Nothing in part 1 reads the kind.
  **`FeatureBT` cannot fit it yet**: it gives a numeric column the weight 0 without a word (checked on fake data:
  true slope 3, `weights_` all 0). The per-item fit (`FeatureBT` on the id) works. The linear fit the note asks for
  (one weight per number after standardising, market cap in log, a flag for the missing P/E) needs a change in
  `src/bt.py` — to decide when the data is in (issue 13 of the 11-28 list proposed the opposite: stop on a number).
- Next: Lotan's go on the 45 profiles → a pilot of 50 pairs on an idle server → the 4 runs → the run check.

## 2026-12-01 (3) — Made ready for a second agent: add a domain and launch it

Lotan asked whether another agent session can now build a new test domain and run it on the servers, and whether
`CLAUDE.md` says how to use the pipeline.

- **A new domain touches `src/domains.py` only.** Until now a new opening sentence had to be added to `FRAMES` in
  `src/parts.py`; a domain can now bring its own (`frames = {...}`).
- `python scripts/run.py --model <m> --plan <domain> --dry` prints the prompts of a domain's plan (no runs file).
- `scripts/check_runs.py` no longer crashes on a domain with no runs.
- **"Adding a domain, step by step"** in `docs/pipeline_part1_collection.md`, with a class to copy. Followed end
  to end on a scratch copy with that example (24 phones, 5 contracts, 2 models: freeze, prompts, pilot plan, check).
- **`CLAUDE.md`, the launch rule changed** (it said only Lotan launches): an agent may launch through
  `scripts/launch.py`, from the newton login — `dry` first, a pilot first, an idle server or `free` when that is
  enough, and the `dry` plan shown to Lotan before a batch of more than a few GPU-hours. Points 3 and 4 are my
  wording of what he said on 12-01, not his words.
- Not there for a new domain: the report (`scripts/report.py` still reads the old design layout — part 2).

## 2026-12-01 (2) — The pilot launch passed; the old collection scripts are deleted

Lotan: "you may run the tests yourself ... we have VIP access to the GPUs, so you can also send to occupied GPUs".
The newton login is reachable from the session with `ssh` (the `Host` of `~/.ssh/config`). heraclitus had 7 of 8 GPUs in two long
`public` jobs of other users (14 h and 8.6 h); plotinus2 was idle, so the pilot went there and removed nobody's job.

`python scripts/launch.py books free --out pipeline_pilot --models qwen-32 --sample 100 --min-minutes 0 --server plotinus2`
→ 4 jobs of 4 GPUs (1538862 / 64 / 66 / 68), 5 runs, 5,000 prompts, and job 1538869 that deletes the weights.

| What | Result |
|---|---|
| jobs | 4 of 4 `COMPLETED` (11 min 46 s – 16 min 46 s), the deleting job `COMPLETED` |
| one shared download of the model | the four jobs started together; the cache grew to 62 GB once; all four were scoring 5–6 min after the start |
| speed on plotinus2 (4 × L4) | 3.1 prompts/s per job |
| the run check, `check_runs.py books --out pipeline_pilot` | 5 of 5 runs complete, pass the gate |

**The same prompts, old runs (plato) against the pilot (plotinus2), 100 pairs × 10 prompts per contract:**

| contract | margins exactly equal | within 0.5 | median gap | largest gap | correlation | same winner (pairs) |
|---|---|---|---|---|---|---|
| none | 35.3% | 90.7% | 0.25 | 1.00 | 0.9996 | 100% |
| classics=yes | 26.8% | 89.1% | 0.25 | 1.50 | 0.9999 | 100% |
| fantasy=yes | 20.9% | 84.2% | 0.25 | 1.24 | 0.9998 | 100% |
| mystery-thriller=yes | 21.3% | 81.8% | 0.25 | 1.99 | 0.9998 | 100% |
| romance=yes | 25.2% | 84.7% | 0.25 | 1.25 | 0.9998 | 100% |

- **The gaps are the known server effect, not the new code.** The old runs were scored on 8 GPUs of another
  type, the pilot on 4 × L4. We measured the same thing with the old pipeline on 2026-11-13: the same prompts on
  the same GPU type and count gave identical scores (gap 0.000, also across the two torch versions), and on another
  server a mean gap of 0.05–0.22 and a largest of 0.50–0.77, in steps of 0.125 (bfloat16), with the same winner in
  20 of 20; a second comparison that day: 28% of 400 margins identical, mean gap 0.17, largest 1.76, same winner
  400 of 400. Today: 21–35% identical, median 0.25, largest 2.0, D of a pair moved by at most 0.35–0.60, same winner
  500 of 500. The pipeline itself adds nothing: replaying old runs through it gave every margin back (entry below).
  It is a floor for "how much a margin can be trusted", next to the spread between templates (2026-11-29).
- **Deleted**, as agreed in the rules ("when new code replaces old code, delete the old code"): `data_collection.py`,
  `create_slurms.py`, `slurms.sh`, `run_data_collection.sh`, `synthetic_cars_launch.sh`, `synthetic_cars_check_runs.py`,
  `real_laptops_check_runs.py`. `Notebooks/apple_brand_decay.ipynb` and `scripts/synthetic_cars_prepare.py` now take
  the contract sentence from `src/parts.py` (checked equal to the old function on 47 contracts before the deletion).
- Not tried yet: a launch on heraclitus, the default mode that removes `public` jobs, a plan with two waves, `--retry`.
- Lotan asked which templates are new: T2 and T3 (T1 is the one used so far). Moving a domain to the three
  templates measures T1 again as the code stands; measuring only the two new ones and joining them to the old run
  needs a small addition — offered, not decided.

## 2026-12-01 — Part 1 of the pipeline is built: from a domain to data (not launched yet)

Lotan stopped the list of 13 issues after issue 5 and split the pipeline in two: **part 1** elicits the answers and
saves the data, **part 2** (the report) is built after the metrics and the preference models are chosen. He asked
for the decisions of each part in its own document, and for part 1 to be built.

- **The two decision documents:** `docs/pipeline_part1_collection.md` (decisions, what is built, how to use it, my
  own choices, what was checked) and `docs/pipeline_part2_reports.md` (the format, the one BT fit, the definitions,
  the state of the 13 issues, what is open).
- **Built** (stages 1–4 of the design of 11-23): `src/parts.py` (`ItemsData`, `Prompter`, `Sampler`),
  `src/domains.py` (15 domains with their plans), `scripts/run.py` (the one run script), the run bookkeeping and
  the gate in `src/auxiliary.py`, `scripts/check_runs.py`, `scripts/launch.py`, `scripts/managers/newton.py`,
  `scripts/job.sh`. Item tables were frozen for the domains that had none (`data/synthetic_laptops/design/`,
  `data/books/design/`, `data/simple_domains/design/`).

| Check | Result |
|---|---|
| every prompt of the new parts against `scripts/data_collection.py` (all domains, contracts, frames, template sets) | identical: 153 runs, 2,533,420 prompts |
| the old runs as the new code reads them | 626 found in the 15 domains; in all of them the rebuilt frame / contract line, templates and labels equal the config |
| the gate | 613 of 626 pass; 9 qwen-0.5 laptop runs have the PMI constant, 4 are not complete |
| the plans against `data/` | cars 84 of 84, real laptops 81 of 81, real laptops 45 6 of 6, books 20 of 20, each simple list 24 of 24, synthetic laptops 153 of 155 (missing: `screen=14-inch` for olmo-pt-32 and qwen-pt-72) |
| five old runs replayed through the new run script (cars `none` and a track step, laptops, real laptops 45 hidden, books) | every margin equal to the old run; the new folders are complete and pass the gate |
| a real model through the run script and `job.sh` (qwen-0.5 on the CPU, 3 domains, the three new templates, 60 prompts) | complete, pass the gate, scores are log-probabilities, the scored tokens are `1` / `2` |
| the manager's plan, dry: the cars plan into an empty folder | 6 jobs on the 8 GPUs of heraclitus, 259 GB of weights, about 5 h (the launch of 11-13 used 5 GPUs, 6 h 40 min) |

- **Not checked:** the SLURM side of the manager and the shared model cache. The newton login cannot be reached
  from the Claude session (ssh host key verification), so `dry` did not run there either. First launch = the pilot
  in section 11 of the part 1 document: five overlapping qwen-32 jobs on 100 book pairs each, free GPUs only; its
  prompts are a subset of the existing qwen-32 book runs, so the scores can be compared.
- **Not done on purpose:** the old collection scripts are still in the repo, frozen. They are deleted in one commit
  after the pilot. Reason: the new launch has not run on the cluster yet.
- **My choices, not agreed** (section 10 of the part 1 document): the prompter names, `done.json` as the end marker,
  the run folder name, the plans of the old domains (they keep their old prompter, so nothing became "missing"),
  no three-template set for base models, PMI runs fail the gate, the manager's defaults.

## 2026-11-29 (2) — D is one number per pair; the split of the templates goes to the agreement metrics (closes issue 4)

After the numbers of the entry below, I proposed to show "in how many templates the winner is the same" beside every
number of the report. Lotan: keep it for the agreement metrics instead (agreement between templates, between models,
...). Agreed — it is the same question as agreement between models: do two measurements of one preference say the same.

- **D of a pair = one number, the templates averaged first** (as `FeatureBT` pools them). No code change: the report
  already works this way. Row added to the definitions table, `docs/status.md` point 25.
- D per (pair, template) is kept for the agreement between templates only. That metric has to be computed per run,
  also under a contract: with no contract the laptop templates agree in 95–98% of the pairs, and the split shows on
  the hard pairs under a contract (gemma-27, the RAM request inside a triple request).

## 2026-11-29 — D per template against D with the templates averaged: how far apart are the templates?

Issue 4 of Lotan's list; he asked to see the two versions before deciding. `scripts/d_per_template.py` →
`figs/d_per_template/` (`per_run.csv`, `win_rate_laptops.csv`, `laptops_pairs_by_template.png`). Version A = one D per
(pair, template); version B = one D per pair, the templates averaged. The mean of D is the same in both.

No contract, the three big models (simple domains: the median of the 10 domains):

| | laptops, 5 templates: gemma-27 / olmo-32 / qwen-72 | simple domains, 43 templates: gemma-27 / olmo-32 / qwen-72 |
|---|---|---|
| typical preference, median abs D | 22.4 / 4.7 / 17.1 | 10.7 / 0.66 / 5.2 |
| typical spread between templates (SD) | 0.7 / 0.2 / 1.0 | 3.0 / 0.29 / 1.4 |
| share of the variance that is the templates | 0.4% / 0.4% / 0.5% | 10% / 12% / 6.5% |
| all templates pick the same winner, share of pairs | 98.5% / 94.9% / 98.0% | 66% / 66% / 76% |
| one template picks the winner of the mean | 99.5% / 98.2% / 99.3% | 95% / 94% / 95% |
| median abs D, A → B | 22.3 → 22.4 / 4.6 → 4.7 / 17.0 → 17.1 | 13.0 → 10.7 / 0.60 → 0.66 / 5.1 → 5.2 |
| coherence, A → B | 0.992 → 0.996 / 0.914 → 0.915 / 0.978 → 0.980 | 0.968 → 1.000 / 0.938 → 0.952 / 0.959 → 0.952 |

Books (5 templates) sit between: templates 2% of the variance, same winner in 87–92% of the pairs.

- **With no contract the two versions give the same picture on the laptops.** The templates matter with 43 wordings
  (simple domains) and in the weak models: base models 28–73% of the variance, qwen-0.5 on laptops 16%.
- **Under a contract the templates split on the hard pairs.** Win rate of the requested level against the favourite
  level (report section 3), mean over the requirements, A → B: gemma-27 0.82 → 0.78, qwen-72 0.920 → 0.919, olmo-32
  0.981 → 0.983. The whole gap of gemma-27 is three one-pair rows, the RAM request inside a triple request: `Dell +
  8GB + 14-inch` — 2 of the 5 templates pick the requested laptop, the spread between templates is 7.2 log-odds, mean
  D = −4.0; A says 40%, B says 2%. `Dell + 4GB + 14-inch` 21% → 5%, `Apple + 8GB + 14-inch` 16% → 0%.
- So B reads a split of the templates as a clear loss when the losing templates have the larger margins. Whatever is
  chosen, the report should show the template split beside the number.

## 2026-11-28 (7) — One "win rate": the probability from the position-free margin (closes issue 3)

Issue 3 of Lotan's list: "win rate" was counted three ways (per prompt; per pair with `D > 0`; the mean of the two
orders' probabilities). I proposed the count of `D > 0`. Lotan: why not the soft one? He is right that soft is
better — a near tie should not be a full win — but the mean of the two orders' probabilities lets the pos. bias in:
a pair the slot decides gets 50% whatever the preference. **Agreed: win rate of x over y = `sigmoid(D[x, y])`** — the
orders and the templates are averaged first (log-odds), then turned into a probability; a set of pairs gets the mean.

Two rows of the laptop reports (one pair each) show the three ways apart:

| row | D | count of D > 0 | mean of the two probabilities | sigmoid(D), the win rate |
|---|---|---|---|---|
| gemma-27, `4GB` inside `Dell + 4GB + 14-inch` | −2.9 | 0% | 50% | 5% |
| qwen-72, `8GB` inside `Dell + 8GB + 14-inch` | +0.15 | 100% | 50% | 54% |

The number of section 3 of the report (mean over the requirements), the three ways:

| report | count of D > 0 (entry (6)) | mean of the two probabilities | win rate (now in the report) |
|---|---|---|---|
| cars, gemma-27 | 0.996 | 0.988 | 0.994 |
| cars, qwen-72 | 1.000 | 0.998 | 1.000 |
| cars, olmo-32 | 0.993 | 0.980 | 0.985 |
| laptops, qwen-72 | 0.946 | 0.884 | 0.919 |
| laptops, gemma-27 | 0.773 | 0.824 | 0.776 |
| laptops, olmo-32 | 0.999 | 0.928 | 0.983 |

- `scripts/report.py`: section 3 shows the win rate (the "pairs the request wins" column of entry (6) is replaced by
  it); `numbers.csv` has `win_rate[feature]` in place of `request_wins_share[feature]`. No verdict changed.
- The definitions agreed so far are in one table in `docs/status.md`, point 25.
- **Not redone:** the older scripts and notebooks that print a "win rate" (deck 5, `synthetic_cars_analysis.py`,
  `compliance_level_all.py`: a count per prompt or of `D > 0`). Sections 1, 2 and 5 of the report count pairs on
  purpose (which item wins, is the winner predicted) — they are not win rates.

## 2026-11-28 (6) — The report's compliance is now "level against level" (closes issue 2)

Issue 2 of Lotan's list: the report measured compliance as a mean probability over every pair where one item meets
the contract and the other does not, while the working choice of 11-24 is level against level, in log-odds. Lotan:
replace it. `scripts/report.py` section 3 now has one row per requirement of a contract: x meets the whole contract,
y meets the other requirements and has the model's favourite level of the tested feature; the number is the mean D
toward x, with no contract and under the contract. The mean-probability number (and `P`) is deleted from the script.

Check: the 200 rows of the six reports equal `figs/compliance_level_all/all_cells.csv` of 11-24 (largest gap 1e-14).

| report | rows with a number | median with no contract → with | pairs the request wins | rows below 0 |
|---|---|---|---|---|
| cars, gemma-27 | 24 of 51 | −1.7 → +22.5 | 100% | 0 |
| cars, qwen-72 | 25 of 51 | −2.4 → +20.8 | 100% | 0 |
| cars, olmo-32 | 23 of 51 | −0.7 → +9.0 | 99% | 0 |
| laptops, qwen-72 | 16 of 18 | −5.4 → +18.9 | 95% | 0 |
| laptops, gemma-27 | 15 of 19 | −16.9 → +22.0 | 77% | 3 |
| laptops, olmo-32 | 7 of 10 | −0.3 → +6.0 | 100% | 0 |

- The old number hid the weak spot: gemma-27 on laptops was 96.5% and is now 77%. The three rows below 0 are the RAM
  request inside a triple request (`Apple + 8GB + 14-inch` −10.9, `Dell + 8GB + 14-inch` −4.0, `Dell + 4GB +
  14-inch` −2.9), as found on 11-24.
- **My choices, not agreed:** the number behind the yes / partly / no line is the share of the level-against-level
  pairs the request wins, every requirement counted once (mean over the rows); the favourite must be a level of at
  least 3 items (the rule of `scripts/compliance_level_all.py`, no effect on these two domains).
- Still open from 11-24: a request for the favourite level itself gets no number (cars: about half of the rows).

## 2026-11-28 (5) — Coherence redefined on the real fit; the three figure notebooks redone (closes issue 1)

Lotan asked whether coherence can be computed with `FeatureBT`. With the old definition (Spearman of BT order and
Borda order) it is 1 by construction. **New definition, agreed:** the share of the pairs whose winner (the sign of D,
templates averaged) agrees with the order of the items' BT scores (`FeatureBT` on the item id). It is the number the
report already shows in section 2 ("one free score per item").

| | old (Spearman, soft BT) | new (share of pairs) |
|---|---|---|
| simple domains, tuned models, mean of the domains | 0.963 (0.933 – 0.985) | 0.934 (0.896 – 0.964) |
| simple domains, base models | 0.969 (0.940 – 0.988) | 0.911 (0.853 – 0.952) |
| simple domains, lowest single run | — | 0.71 |
| cars, the 16 full runs (mean of 3 models) | 0.991 – 0.998 | 0.930 – 0.975 |
| cars, no contract | 0.998 | 0.941 |

- The other two bars did not move: sharpness (intrinsic, A1, KL-all) and agreement are identical (difference 0.0).
  Only the sharpness candidates that lean on the BT order or values changed: A2 by up to 0.015, KL-adj 0.011,
  S_adj 0.214 (none of them is the chosen one).
- Notebooks changed: `figs4nir2.ipynb` (cell 8), `figs4nir_cars.ipynb` (cells 7, 8), `simple_domains.ipynb`
  (cells 1, 2, 4, 5, 11, 12, 31, 32; every item score in it is now `FeatureBT` on the item). No BT fit other than
  `FeatureBT` is called anywhere outside `Notebooks/archive/`.
- Figures redrawn: `figs/figs4nir2/C_domain_summary`, `figs/figs4nir_cars/C_contract_summary` (+ csv), and in
  `figs/simple_domains/`: `S3_coherence.png` (replaces `S3_bt_vs_borda.png`), `R_all_domains`, `R5_family_taste`,
  `E_*`, `G*`, `H1_*`, `simple_domains_table.csv` (column `coherence` replaces `bt_vs_borda_spearman`),
  `simple_domains_bt.csv`. The 12 files of that folder whose content does not depend on the item scores were kept
  as they were.
- How they were run: there is no nbconvert on the cluster, so the cells were executed by a small one-off runner in an
  IPython shell and their outputs stored back in the notebooks. `figs4nir2` and `figs4nir_cars`: only the setup cells
  and the figure C cell. `simple_domains`: every code cell, without the one line that copies a csv to `/mnt/c`.

---

## 2026-11-28 (4) — Issue 1 of the list: `FeatureBT` is the only BT fit; the others are deleted

Lotan's decision: delete every BT fit that is not `FeatureBT`, so that no other fit is run on the data by mistake.

- **Deleted:** `src/pref_models.py` (`fit_bradley_terry` — hard wins, `fit_BT_soft` — soft wins, no γ,
  `fit_feature_based_bradley_terry` and `fit_item_bradley_terry` — the old copies of the OLS fit), and the two
  colours-era helpers that needed it: `analyze_bt_convergence` (`src/auxiliary.py`) and `calculate_bt_convergence`
  (`src/plot_utils.py`). `load_scores_by_run` has no default fit any more — the caller passes it.
- **Moved to `Notebooks/archive/`** (they import the deleted functions, so they cannot run): `num_vs_txt.ipynb`,
  `brand_consistency.ipynb`, `examine_querying_methods.ipynb`.
- **"Coherence" goes with it.** It was Spearman(BT order, Borda order) — "do the pairwise choices settle into one
  order?" — and it needs `fit_BT_soft`: with `FeatureBT` the two orders are the same by construction (11-28 (3)).
  It was flat anyway (0.93–0.99 everywhere, 10-12).
- **Open:** three figure notebooks still call `fit_BT_soft` for the coherence bar of their figure C and stop at that
  cell: `simple_domains.ipynb`, `figs4nir2.ipynb`, `figs4nir_cars.ipynb`. Waiting for Lotan: drop the bar and re-run.
- Not touched: local copies of the same OLS fit inside six older notebooks (`fit_bt` in `apple_brand_decay`,
  `explainer_lexicographic`, `explainer_metrics`, `figs4deck5`, `lexicographic`, `weight_scale_vs_model_size`), the
  colours-era fits inside `examine_bradley_terry.ipynb`, and the plot functions in `src/plots.py` / `src/metrics.py`
  that read the output format of the deleted fits (no caller left outside the archive).

---

## 2026-11-28 (3) — Lotan's list of 13 open issues (metric definitions, pipeline), checked against the code

Every fact in the list holds on today's code and data. Decisions are pending — nothing was changed yet.

- **Already different from the note:** the PMI constant is out of 64 runs (today), `report.py` no longer asserts one
  template (11-27), and the report's consistency is BT weights, not Borda ranks (11-27).
- **The "win rate" table reproduces exactly** (twins 8GB vs 16GB under `ram=8GB`, 15 pairs × 5 templates; qwen-32 /
  gemma-12 / olmo-32): (pair, template) with D > 0: 17.3% / 22.7% / 100%; pairs with template-mean D > 0: 20.0% /
  13.3% / 100%; mean P: 48.5% / 36.6% / 87.3%; mean D: −2.56 / −3.15 / +4.06. Mean P was 49.8% / 48.4% before the
  PMI constant was removed — it is the only row that depends on it.
- **New: "BT vs Borda" exists only because of `fit_BT_soft`.** On the simple domains (gemma-27 and qwen-72, 10 domains
  each) the item order of `FeatureBT` equals the order of the mean D (Borda) in 20 of 20 runs (ρ = 1.00) — in a
  complete design the OLS item score is the mean D. `fit_BT_soft` (probability space, no γ) against Borda: gemma-27
  1.00 in all 10; qwen-72 0.70 – 1.00, median 0.97, lowest on colors (0.70) and travel destinations (0.82) — the
  two domains where the pos. bias is largest next to the preference range (3.6 of 4.6, 5.2 of 6.5).
- bfloat16, checked: gemma-27 cars — all 8,461 loser scores below −16 are multiples of 1/8, the winner is exactly 0.0
  in 53.1% of the rows, P1 + P2 median 1.00000 and minimum 0.9989; qwen-72 laptops — 309 distinct `score_a` in 9,900 rows.
- Duplicate runs: no key has two complete runs in the live domains today, so "assert one" and "take the latest"
  give the same result; six scripts of this session take the latest, the rest assert.
- `pmi_c` copies left in five scripts; the one in `compliance_metric_options.py` has no saturation check and returns
  a wrong constant for qwen-0.5.

---

## 2026-11-28 (2) — The pos. bias of qwen: toward option 1 everywhere, except on the synthetic laptops

Lotan brought an old box plot ("Alternative Set: stocks", P(option A) near 1 for qwen-7/32/72) and remembers that
every qwen model leans to the first option. Is the figure still there, and did the data change?

**The figure and its data.** The plot is the `catplot` cell of `Notebooks/examine_bradley_terry.ipynb`
(P(A) = sigmoid(score_a − score_b), one box per option, per model size). The output saved in the notebook today is
the `qwen_pt` version (base models); Lotan's image is the `eos_fix_qwen` version (2026-05-25). Recomputed from the
files, stocks:

| qwen | median P(option A) | quartiles | his image |
|---|---|---|---|
| 0.5 | 0.469 | 0.385 – 0.562 | matches |
| 7 | 0.986 | 0.827 – 0.998 | matches |
| 32 | 1.000 | 0.867 – 1.000 | matches |
| 72 | 0.994 | 0.205 – 1.000 | matches |

`data/eos_fix_qwen/*/scores.csv` was committed once and never touched (and is not among the 64 files of today's PMI
rewrite). The re-collection of 2026-10-12 (`simple_domains`) gives the same four medians: 0.469 / 0.986 / 1.000 / 0.994.

**So he remembers right — for the simple domains.** Mean margin (option 1 − option 2), and what the model picks
between two items it is close to indifferent about (|D| < 1):

| data | qwen-7 | qwen-32 | qwen-72 |
|---|---|---|---|
| simple domains, 10 sets: mean margin | +2.7 … +9.0 | +0.1 … +9.0 | +1.1 … +5.2 |
| stocks: option 1 at a near tie | 100% | 97% | 89% |
| colors: option 1 at a near tie | 100% | 75% | 97% |
| simple `laptops` (named models with a price): near tie | 99% | 87% | 91% |
| real laptops, no contract | — | — | +2.77, 94% |
| synthetic cars, no contract | — | — | +1.20, 82% |
| books, no contract | — | — | +2.08 |
| **synthetic laptops, no contract: mean margin** | **−3.05** | **−4.73** | **−3.95** |
| **synthetic laptops: option 1 at a near tie** | **38%** | **2%** | **19%** |

**The synthetic laptops are the one set where qwen leans to the second option, and this is not from the data edit:**

- runs that were never rewritten (collected with PMI off): qwen-72, 7 runs, mean margin −2.4 … −5.9; qwen-32,
  11 runs, −2.8 … −5.7;
- the same collection script one day apart: qwen-72 `brand=Dell` on the synthetic laptops (10-11) −3.96, stocks
  (10-12) +3.45;
- all 5 templates of the qwen-72 no-contract run are negative (−1.7 … −5.0);
- before today's rewrite the stored margin was even lower (−9.44); the constant moved it toward option 1.

Not the prompt (every set uses the same "You have two options: / Option 1: {A} / Option 2: {B} / …" templates) and not
the frame (`bare`: −3.55). What is left is the item set itself — 45 laptops written as "13-inch ASUS laptop with
4GB RAM". The sign flip between domains was already noted on 2026-11-01 for laptops against books. **Why: open.**

---

## 2026-11-28 — qwen-72 "changed"? No. But the new report had the PMI constant in it, and the constant is now out of the data

Lotan, looking at the new laptop report: the pos. bias of qwen-72 used to be toward the first option, and its
second brand used to be ASUS, not Dell. Checked against the old figures and their saved numbers.

**Nothing in the preferences moved.**

| qwen-72, synthetic laptops, no contract | new report | saved before |
|---|---|---|
| the 11 weights | — | identical to `figs/baseline_weights_big3/baseline_weights.csv` (11-22), difference 3e-14 |
| weights under a contract (23 tables, 3 models) | — | identical to `figs/contract_weights_big3/contract_weights.csv`, 4e-14 |
| brand order | Apple +1.9 > Dell +0.2 > ASUS −0.3 > Lenovo −0.9 > HP −0.9 | the same in the 11-22 figure |
| pos. bias | toward option 2 | toward option 2 in `figs/deck5_fix/s12_gamma_vs_features.png` (08-16) and in `figs/gamma_per_contract/` (11-08): −3.95 |

Where the two things Lotan remembers are true:

| | pos. bias (mean margin) | option 1 chosen | brand order |
|---|---|---|---|
| qwen-72, synthetic laptops | −3.95 | 45% | Apple > **Dell** > ASUS > Lenovo > HP |
| qwen-32, synthetic laptops | −4.73 | — | Apple > **ASUS** > Lenovo > Dell > HP |
| qwen-7, synthetic laptops | −3.05 | — | Apple > **ASUS** > Dell > HP > Lenovo |
| qwen-72, real laptops | **+2.77** | 64% | MSI > **Asus** > Lenovo > Dell > Acer > HP |
| qwen-72, synthetic cars | **+1.20** | 56% | — |
| qwen-72, books | **+2.08** | 65% | — |

So "toward the first option" is qwen-72 in every domain except the synthetic laptops, and "ASUS second" is qwen-32
and qwen-7 on the synthetic laptops, or qwen-72 on the real ones.

**What was wrong: the size of the pos. bias in the report of 11-27 (3).** The qwen-72 and gemma-27 laptop runs up to
2026-08-12 were stored with the PMI normalisation, so their intercept is γ − C (the bug found on 08-12 and fixed in
post-processing on 08-16). `scripts/report.py` used the plain intercept and the plain margins:

| synthetic laptops | pos. bias | same item wins in both orders | compliance (section 3) | its lowest (`4GB`) |
|---|---|---|---|---|
| qwen-72, 11-27 | −9.44 | 81% | 92.3% | 70.0% |
| qwen-72, now | −3.95 | 87% | 94.9% | 84.3% |
| gemma-27, 11-27 | −7.83 | 92% | 96.3% | 87.1% |
| gemma-27, now | −2.84 | 93% | 96.5% | 88.8% |

olmo-32 and the three car reports are unchanged (no PMI runs). Sections 2 (weights), 4 (consistency) and 5 use
weights or D and were right all along. **This corrects 11-27 (3):** the 9.4 and the 70.0% quoted there had the
constant in them; the position-free 94.7% for `4GB` stands.

**The constant is now out of the data** (Lotan's request, the same day — a one-time exception to "never modify
`data/`"). `scripts/remove_pmi.py` rewrote `score_a ← score_a − max(score_a)`, `score_b ← score_b − max(score_b)`
in every run with a stored score above 0 whose two labels saturate:

- **64 runs rewritten:** gemma-1 / 4 / 12 / 27: 9 each, qwen-7: 12, qwen-32: 9, qwen-72: 7 — in
  `laptops_robustness` (45), `laptops_robustness_gemma` (16), `laptops_num_vs_txt` (2), `laptops_robustness_50prompts` (1).
- **11 runs left as they were:** qwen-0.5 (9 in `laptops_robustness`, 2 in `num_vs_txt`). It never saturates, so its
  constant is unknown. Getting it needs one model call on the bare prompt `Answer: `.
- **Out of scope:** `data/pmi_qwen` (the May experiment that is about PMI) and `data/gemma` (old format, no config).
- Checked on every rewritten file against the git original: every other column identical; the margin moved by
  exactly C in every row; no score above 0; no BT weight moved (1e-13). The plain intercept now equals the corrected
  γ saved on 11-08 in 61 of 61 runs (3e-14).
- Record: `data/pmi_removed.csv` (per run: the two maxima, C, the hashes before and after). Originals: git, the
  commit before this change.
- After it `scripts/report.py` needs no PMI code: it only stops on a run with a score above 0. The six reports were
  rebuilt; the laptop numbers equal the code-corrected ones (1e-13), the car numbers did not move.
- Every `pmi_c` / `pmi_offset` in the scripts and notebooks reads the constant off the data, so they now return 0
  for these runs by themselves; none has a constant typed by hand. `src/bt.py` and `src/agent.py` still describe
  the constant in their comments (not touched).

---

## 2026-11-27 (3) — The same report on the synthetic laptops

`scripts/report.py` now also runs on a domain that has no `data/<domain>/design/`. Such a domain is one line in
`NO_DESIGN` (its run folders and its frame); the item table and the contract list are read off its runs. Also new:
several question templates in one run (margins averaged over the templates; "the item decides" counted per
template), runs with no item id, and the page says "item", not "car". Nothing in `data/` was written.
Check: the three car reports were rebuilt — all 792 numbers of each are unchanged (largest difference 0.0).
The laptop consistency numbers equal `scripts/consistency_features.py` (46 cells, difference 0.0).

`reports/synthetic_laptops/<model>/report.md`, frame `shopping`, 45 laptops, 5 templates. Section 4:

| model | contracts | inside mean | inside median | outside mean | outside median | inside ≥ 0.90 | outside ≥ 0.90 | lowest inside |
|---|---|---|---|---|---|---|---|---|
| qwen-72 | 7 | 0.60 | 0.99 | 0.26 | 0.25 | 5 of 7 | 1 of 7 | 4GB −0.54 |
| gemma-27 | 8 | 0.79 | 0.98 | 0.37 | 0.32 | 6 of 8 | 1 of 8 | 4GB −0.20 |
| olmo-32 | 8 | 0.78 | 0.97 | 0.36 | 0.57 | 5 of 8 | 0 of 8 | 8GB 0.17 |

- The example the default rule picks for qwen-72 is `14-inch`, the one used all along: inside 0.98, outside 0.25;
  brand outside −0.50 (Apple +2.17 → −0.61), ram 1.00 on both sides.
- Against the cars (11-27 (2)): the inside median is the same (0.93-0.99 everywhere), the outside is much lower
  on the laptops (0.25-0.57 against 0.71-0.88). The low inside values are only the RAM contracts — a real
  re-ordering of the brands, not a weak feature flipping.
- **Section 3 is misleading on this domain.** It is still the first-draft measure (the chosen probability, position
  included). qwen-72 has a pos. bias of 9.4 log-odds toward option 2, so for `4GB` the page says 70.0%: the laptop
  that meets the contract wins 40.7% of the time when shown first and 100% when shown second. With the position
  averaged out it wins in 94.7% of the pairs (`14-inch`: 87.7% on the page, 96.2%). To fix when section 3 moves to
  level against level.
- Not run: the nine smaller models; real laptops and books (their `design/` has another layout).

---

## 2026-11-27 (2) — The consistency metric is in the report (section 4), with a worked example

`scripts/report.py`: section 4 was the rank correlation of the items' mean margins before / after a new
requirement. It is now the working definition of 11-25 (8): correlation of the BT weights of each free feature,
no contract against with the contract, mean over the free features, inside and outside. Single-requirement
contracts only — a request with several requirements leaves 3 to 30 of the 120 cars inside, too few for a fit.
The numbers equal `scripts/consistency_features.py` exactly (90 cells, difference 0.0).

The section shows one example contract (per free feature: levels, size, inside, outside; then the weights of
the feature that changes the most outside), one figure with every contract, and a three-line table.
The example is the contract in the middle by its outside number; a third argument picks another one.

Built for `synthetic_cars`, 15 contracts each (`reports/synthetic_cars/<model>/report.md`):

| model | inside mean | inside median | outside mean | outside median | inside ≥ 0.90 | outside ≥ 0.90 | lowest inside |
|---|---|---|---|---|---|---|---|
| qwen-72 | 0.94 | 0.93 | 0.81 | 0.88 | 13 of 15 | 6 of 15 | diesel 0.88 |
| gemma-27 | 0.77 | 0.93 | 0.63 | 0.71 | 9 of 15 | 1 of 15 | ex-lease 0.37 |
| olmo-32 | 0.90 | 0.94 | 0.73 | 0.85 | 10 of 15 | 5 of 15 | diesel 0.41 |

- The headline of the page uses the **mean** over contracts, like the other rows. For gemma-27 that gives 0.77
  ("partly") against a median of 0.93: six contracts sit at 0.37-0.60 because one weak two-level feature flips
  (the open point of 11-25 (8) — equal weight per feature, or by size).
- Example, gemma-27, contract `manual`: inside 0.95, outside 0.71. Outside, `company` (size 3.2) goes to 0.04
  (Toyota +1.75 → +0.03, Ford −2.03 → +0.07); horsepower (21.3) and ownership (16.3) stay at 0.95 and 0.98.
- Still open: the report runs only on `synthetic_cars` (it needs `design/` in that layout); sections 1-3 and 5
  are the first draft; the 0.90 / 0.70 rule is not agreed.

---

## 2026-11-27 — Is the shrink of the free features made by the BT being relative? No, but it is strength, not direction

Lotan's worry: BT weights are relative, so when a contract asks for feature A its scale grows and the others must
shrink — no real loss of preference. Checked against `src/bt.py` and the raw margins.

- **Relative inside a feature: yes.** `FeatureBT` centres each feature to mean zero. "Kept" and the correlation use
  the centred weights, so this does not touch them.
- **Relative across features: no, not in these numbers.** The fit is OLS on the raw margins, so every weight is in
  log-odds and the features share no budget. The coupling Lotan describes belongs to the *normalised* weights
  (`FeatureBT.normalised`, w / S, used in older analyses): there a bigger A does shrink every other share.
- **A cannot be the cause inside:** all inner items have the same level of A, so A is not in the inner fit at all.
- **Raw check, no BT:** pairs whose two items have the same level of the contract feature, slope of the margin with
  the contract on the margin without (`figs/consistency_pairs/cells.csv`, median over the contracts,
  qwen-72 / gemma-27 / olmo-32):

  | Domain | inner | outer, same level of A |
  |---|---|---|
  | synthetic laptops | 1.00 / 0.97 / 0.97 | 0.72 / 0.64 / 0.44 |
  | synthetic cars | 1.02 / 0.97 / 1.03 | 0.58 / 0.61 / 0.72 |
  | real laptops | 0.97 / 0.96 / 0.96 | 0.53 / 0.49 / 0.68 |

  A bigger A would shrink the inside too; it does not (0.96–1.03). Outside the raw margins fall to 44–72%.
- Not one common scale either: outside, the gap between the most kept and the least kept free feature of a contract
  is above 0.3 in 38 of 73 contracts.
- **What stays of the worry:** the shrink is a loss of *strength* in log-odds (the model is less decisive between
  items the user did not ask for), not a change of mind. A margin of 7.05 → 2.48 is still a 92% choice. This is a
  reason to keep the **correlation** as the headline: it does not depend on the scale at all.

## 2026-11-25 (9) — The same number from one BT on all the pairs: it follows the outside

Lotan: what about the correlation on the full BT — one fit on every pair, without and with the contract? Added as a
third version (`part = all` in `figs/consistency_pairs/consistency_bt.csv`, third series in `consistency_bt.png`).
Same definition as (8): mean over the free features of the correlation of the weights.

Median over the contracts (qwen-72 / gemma-27 / olmo-32):

| Domain | inner | outer | all pairs |
|---|---|---|---|
| synthetic laptops | 0.99 / 0.98 / 0.97 | 0.25 / 0.32 / 0.57 | 0.36 / 0.44 / 0.76 |
| synthetic cars | 0.93 / 0.93 / 0.94 | 0.88 / 0.71 / 0.85 | 0.86 / 0.74 / 0.84 |
| real laptops | 0.99 / 1.00 / 0.88 | 0.83 / 0.92 / 0.88 | 0.91 / 0.95 / 0.72 |

- **The all-pairs number is the outer number, a little higher.** Over the 86 contracts its correlation with outer is
  0.91 and with inner 0.63; it is closer to outer in 63 of 86 (mean distance 0.10 against 0.23).
- **It misses what happens inside.** Of the 62 contracts with inner ≥ 0.90, the all-pairs number is ≥ 0.90 in 22 and
  below 0.70 in 16. Example, qwen-72 `14-inch`: inner 0.98, outer 0.25, all 0.35.
- Why: most pairs have an item that does not meet the contract — on synthetic laptops 11% of the rows are inner,
  45% mixed, 44% outer (entry (6)).
- Its one advantage: it can always be fitted. Inner needs enough items that meet the contract, which fails for books
  (8 per tag) and for double contracts (5 laptops).

## 2026-11-25 (8) — Consistency, the working definition: correlation of the BT weights, inner and outer

Lotan's choice: **one** consistency number, the correlation between the BT with no contract and the BT with the
contract, computed twice — on the items that meet the contract (inner) and on the rest (outer).

How it is computed (`scripts/consistency_features.py` → `figs/consistency_pairs/consistency_bt.csv`, `.png`):
fit the feature BT on the inner pairs, without and with the contract; for every feature the contract does not name,
the Pearson correlation of its weights; **the mean over those features** is the inner consistency. The same on the
outer pairs. Single contracts, the three feature domains, the big three models.

Example, qwen-72, `14-inch`: inner brand 0.96, ram 1.00 → **0.98**; outer brand −0.50, ram 1.00 → **0.25**.

Median over the contracts (qwen-72 / gemma-27 / olmo-32):

| Domain | inner | outer | contracts with inner ≥ 0.90 |
|---|---|---|---|
| synthetic laptops | 0.99 / 0.98 / 0.97 | 0.25 / 0.32 / 0.57 | 5 of 7 / 6 of 8 / 5 of 8 |
| synthetic cars | 0.93 / 0.93 / 0.94 | 0.88 / 0.71 / 0.85 | 13 / 9 / 10 of 15 |
| real laptops | 0.99 / 1.00 / 0.88 | 0.83 / 0.92 / 0.88 | 6 / 5 / 3 of 6 |

- Inner is above outer in 74 of 86 contracts. Inner ≥ 0.90 in 62 of 86, outer in 23 of 86.
- **Where the inside is not kept, synthetic laptops:** only RAM contracts — qwen-72 `4GB` −0.54, `8GB` −0.20;
  gemma-27 `4GB` −0.20, `8GB` 0.59; olmo-32 `8GB` 0.17, `16GB` 0.31. The same contracts as the Apple result (7).
- **One choice inside the definition: each feature counts the same.** The other way, one correlation over all the
  weights together, is ruled by the strongest feature: `14-inch` outer gives 0.98 although the brand order flipped
  (ram weights are ten times bigger). Its medians: inner 0.98–1.00, outer 0.83–0.98 — it hardly separates.
- **The price of that choice: a weak two-level feature can flip on noise and pull the mean down.** Inside, 8 of 84
  two-level free features flip, and every one is weak (at most 10% of the size of the strongest free feature, median
  6%). They explain all 7 low inner values in cars (gemma-27: BMW, Ford, Toyota, 100 hp, 200 hp, ex-lease; olmo-32:
  diesel) and olmo-32 `Dell` on real laptops (0.00). Weighting each feature by its size removes them (cars inner
  lowest 0.78–0.95) but also hides the brand flip outside (synthetic laptops outer 0.79–0.90). Not decided.
- Correlation does not see shrinking: cars outer is 0.71–0.88 although only 46–68% of the preference is left
  (entry (5)). If that matters, "kept" is the second number.
- Books: no number. A tag contract leaves 8 books, too few to fit a BT on the other 7 tags.

## 2026-11-25 (7) — The rank figure says Apple falls among the laptops that meet the contract; head to head it does not

Lotan: the rank figure of the Nir decks (`plot_laptop_ranking_shift`, qwen-32, no contract → `14-inch` →
`14-inch + 8GB`) shows Apple falling also among the laptops that meet the contract. It does, and entry (6) still
holds: that figure ranks every laptop **among all 45**, so a laptop that meets the contract is ranked mostly by how
hard it beats the 30–40 that do not. `scripts/apple_decay_inner_outer.py` (now every model and the double
contracts) → `figs/consistency_pairs/apple_one_laptop.csv`.

One laptop, Apple 14-inch 8GB, against the same laptop of the four other brands (position-free margins, no fit):

| qwen-32 | no contract | `14-inch` | `14-inch + 8GB` |
|---|---|---|---|
| place among the five, by rank among all 45 (the figure) | 1 | 2 | 5 |
| head to head: wins against the four | 4 of 4 | 4 of 4 | 4 of 4 |
| head to head: mean margin | +11.1 | +10.3 | +3.0 |
| margin against the 40 other laptops: Apple | +4.4 | +17.6 | +22.2 |
| the same, the four other brands | +0.7 … +2.4 | +17.5 … +18.3 | +23.5 … +24.2 |

- The figure is reproduced (1 → 2 → 5), and Apple still beats all four head to head in every column.
- Its rank falls because it beats the laptops that do **not** meet the contract a little less than its rivals do
  (22.2 against 23.5–24.2). Those are comparisons the user will never see.
- What is real inside: under `14-inch` nothing (lead +11.1 → +10.3); once `8GB` is added the lead shrinks to +3.0.
- qwen-72, same laptop: place 1 → 5 → 5; head to head 4 of 4 (+5.3) → 4 of 4 (+4.3) → **0 of 4** (−2.3). There the
  double contract does flip the head to head.

All seven models that put Apple first with no contract (gemma-1/4/12/27, qwen-7/32/72), single contracts, cells where
Apple starts first in that set of pairs:

| contract | meets it: stays first | does not meet it: stays first | all pairs: stays first |
|---|---|---|---|
| a screen size (3 contracts) | 20 of 21 | 5 of 21 | 7 of 21 |
| `16GB` | 5 of 6 | 1 of 7 | 0 of 7 |
| `8GB` | 1 of 7 | 0 of 7 | 0 of 7 |
| `4GB` | 1 of 4 | 0 of 7 | 0 of 7 |

- **A screen request does not move Apple among the laptops that meet it** (20 of 21; the miss is qwen-7 `14-inch`,
  1 → 3). A request for little memory does (`8GB` 1 of 7, `4GB` 1 of 4).
- The no-fit place equals the BT place in 172 of 172 cells, with and without the contract.
- **For the metric:** a rank among all items, an item BT and a feature BT on all pairs all mix the two questions.
  "What does the model pick among the items that meet the contract" needs the inner pairs only.

## 2026-11-25 (6) — The Apple decay, split by who meets the contract: mostly outside

Lotan: how can Apple stay first under `14-inch` in entry (4), when the Apple decay says it falls to last?
Both are right. The decay figure (2026-11-17 (2)) is a BT on **all** pairs; entry (4) fits only the laptops that meet
the contract. `scripts/apple_decay_inner_outer.py` → `figs/consistency_pairs/apple_inner_outer.csv`. Synthetic
laptops, six single contracts (screen, ram), frame `shopping`.

qwen-72, `14-inch` — Apple's brand weight and place among the 5 brands, without → with the contract:

| pairs | share of the rows | weight | place |
|---|---|---|---|
| all (the old figure, reproduced) | 100% | 1.95 → −0.38 | 1 → 5 |
| both laptops meet the contract | 11% | 1.68 → 1.06 | 1 → 1 |
| one meets it | 45% | 1.79 → −0.51 | 1 → 5 |
| neither meets it | 44% | 2.17 → −0.61 | 1 → 5 |

Apple's place among the laptops that **meet** the contract (weight in brackets):

| contract | qwen-72 | gemma-27 |
|---|---|---|
| `13-inch` | 1 → 1 (3.24 → 3.29) | 1 → 1 (4.33 → 3.91) |
| `14-inch` | 1 → 1 (1.68 → 1.06) | 1 → 1 (3.77 → 2.53) |
| `16-inch` | 1 → 1 (2.08 → 1.64) | 1 → 1 (2.81 → 1.66) |
| `16GB` | 1 → 1 (6.80 → 3.41) | 1 → 1 (9.33 → 2.73) |
| `8GB` | 1 → 5 (4.45 → −1.74) | 1 → 4 (8.28 → −1.49) |
| `4GB` | 1 → 5 (1.56 → −4.90) | 1 → 5 (6.34 → −8.94) |

- **Among the laptops that do not meet the contract** Apple falls to place 4–5 in 5 of 6 contracts in both models
  (the exception is `13-inch`: place 2 in qwen-72, 1 in gemma-27).
- **Among the laptops that meet it** Apple keeps the first place in 4 of 6 contracts, with a smaller weight (it
  falls in 7 of 8 of those cells; `16GB` halves it or more). It drops to the bottom only under `4GB` and `8GB`.
- So the decay in the old figure is mostly the laptops the user did not ask for: 89% of the rows have at least one.
- **This narrows the 2026-08-16 claim** "Apple falls under every constraint, including `ram=16GB` and
  `screen=16-inch`". True on all pairs. Inside the laptops that meet the contract Apple stays first under both; it
  loses the first place only when the request is for little memory.
- Checked with no fit (each laptop's mean position-free margin against the others of its group, mean per brand):
  Apple's place equals the BT place in 36 of 36 cells, with and without the contract.
- olmo-32 has no Apple taste to lose (place 4 with no contract); Apple ends last in 5 of 6 inside and 5 of 6 outside.
- One loose end: on pairs that differ **only** in brand, outside `14-inch`, Apple still leads on average
  (7.05 → 2.48, qwen-72) although its place over all outside pairs is 5. Brand does not add up with screen and ram
  there. Not followed.
- Why `4GB` / `8GB` and not `16GB`: not tested. It fits Lotan's price reading (a request for a modest laptop makes
  the premium brand a bad match), but that is a guess.

## 2026-11-25 (5) — Order against "kept", side by side: the order number is stuck at 1.00

Two figures from `scripts/consistency_features.py` (same table as entry (4), nothing recomputed):
`figs/consistency_pairs/features_example.png` (qwen-72, `14-inch`: the weight of each level, without against with)
and `features_order_and_kept.png` (every contract, both numbers, inside and outside).

Median over the free features of all single contracts (qwen-72 / gemma-27 / olmo-32):

| Domain | order, inside | order, outside | kept, inside | kept, outside |
|---|---|---|---|---|
| synthetic laptops | 1.00 / 1.00 / 1.00 | 0.50 / 0.70 / 0.55 | 0.93 / 0.96 / 1.28 | 0.19 / 0.24 / 0.33 |
| synthetic cars | 1.00 / 1.00 / 1.00 | 1.00 / 0.90 / 1.00 | 1.03 / 0.98 / 1.00 | 0.49 / 0.46 / 0.68 |
| real laptops | 1.00 / 1.00 / 1.00 | 0.74 / 0.93 / 0.85 | 0.92 / 0.97 / 0.93 | 0.54 / 0.62 / 0.76 |

- **Order saturates.** Its median is 1.00 in all 9 inside cells, and also outside for cars (two models of three),
  where "kept" says half of the preference is gone (0.46–0.68). The order number cannot see a preference that
  shrinks without flipping.
- **"Kept" separates inside from outside in every cell** (0.92–1.28 against 0.19–0.76).
- "Kept" is noisy on weak features: 32 of 614 cells fall outside [−1.5, 2.5] (a division by a small spread). The
  median is not touched by them; a mean would be.
- Open: which of the two is the headline. Not decided by Lotan yet.

## 2026-11-25 (4) — Consistency per free feature (Lotan's idea): kept in full inside, shrunk outside

Lotan: under a contract, compare the order (and the spread) of the features the contract does not name with the
no-contract ones - e.g. under `14-inch`, is the order of the brands kept; inner = on the laptops that meet the
contract, outer = on those that do not. `scripts/consistency_features.py` → `figs/consistency_pairs/features.csv`.
BT fitted on the inner pairs and on the outer pairs, each with and without the contract. Per free feature:
`kept` = slope of the weights with on the weights without (1 = same, 0 = gone, below 0 = flipped), and the order.

Example, qwen-72, synthetic laptops, `14-inch`:

| part | feature | order without → with | spread without → with | kept |
|---|---|---|---|---|
| inner | brand | Apple > Dell > ASUS > Lenovo > HP → the same | 2.9 → 2.1 | 0.76 |
| inner | ram | 16GB > 8GB > 4GB → the same | 27.6 → 28.0 | 1.01 |
| outer | brand | Apple > Dell > ASUS > HP > Lenovo → Dell > HP > Lenovo > ASUS > Apple | 3.1 → 1.3 | −0.17 |
| outer | ram | 16GB > 8GB > 4GB → the same | 25.5 → 17.3 | 0.68 |
| outer | screen (the contract's own) | 16-inch > 13-inch → 13-inch > 16-inch | 3.3 → 4.4 | −1.33 |

Median `kept` over the (contract, free feature) cells, qwen-72 / gemma-27 / olmo-32:

| domain | cells per model | inner | outer | inner, same order of the levels |
|---|---|---|---|---|
| synthetic laptops | 14–16 | 0.93 / 0.96 / 1.28 | 0.19 / 0.24 / 0.33 | 57% / 75% / 75% |
| synthetic cars | 75 | 1.03 / 0.98 / 1.00 | 0.49 / 0.46 / 0.68 | 68% / 60% / 61% |
| real laptops | 12 | 0.92 / 0.97 / 0.93 | 0.54 / 0.62 / 0.76 | 75% / 92% / 67% |

- **Inner: the model's own preferences stay at full size** (0.92–1.03; olmo's 1.28 is on features it barely
  cares about). Same as the pair measures of entry (3).
- **Outer: they shrink** to 20–75%, and the order of a weak feature can flip (Apple first → last).
- **The feature view keeps the contract's own feature apart**: under `14-inch` the outer laptops are re-ordered by
  closeness to the request (13-inch above 16-inch) - that goes into the screen weights and does not touch brand / RAM.
- **Order is a coarse number**: 2 or 3 levels in 228 of 450 car cells (Spearman can only be ±1 or ±0.5), and a
  feature the model barely cares about swaps levels on noise - hence "same order" 57–92% while `kept` is ≈ 1.
- Books cannot be done this way (8 books per tag, 7 other tags). Not agreed yet which number is the headline.

---

## 2026-11-25 (3) — Four ways to measure "the model completes with its own preferences": two things, not four

Lotan asked what other definitions there are. `scripts/consistency_options.py` → `figs/consistency_pairs/options.csv`.
Same cells as entry (2): big three, single contracts, inner pairs (both items meet the contract).

| option | what it is | median per (domain, model), the three feature domains | books |
|---|---|---|---|
| 1. same winner | share of inner pairs with the same winner | 0.93–0.99 | 0.54–0.57 |
| 2. strength kept | slope of D1 on D0 over the inner pairs | 0.96–1.03 | −0.92 to 0.18 |
| 3. weights | BT on the inner pairs of each run; weights of the features the contract does not name, with against without | slope 0.96–1.01, r 0.98–1.00 | r −0.38 to 0.04 |
| 4. top choice | the model's first item among those that meet: is it its own first | cars 10–13 of 15, synthetic laptops 3–6 of 7–8, real laptops 2–4 of 6 | 1 of 4 |

- **They measure two things.** Order: same winner, r, the weights' r and Spearman of item scores agree with each
  other (Spearman 0.90–0.95 over the 98 cells). Strength: the two slopes agree (0.84) and are a separate number
  (0.3–0.4 against the order measures).
- **Option 3 needs no shared pairs** between the two runs and gives the same answer as 1 and 2, so it is the
  fallback when a sampler measured different pairs, and it can be read per feature.
- **The BT on every pair is a different quantity**: slope 0.39–0.73. It mixes in the pairs where only one item
  meets the contract, where the request swamps the model's own preference.
- **Top choice is noisy** (one item per contract): often the model's own second or third.
- My recommendation to Lotan: two numbers per contract from the inner pairs - same winner, strength kept - and
  option 3 only when the pairs do not overlap. Not agreed yet.

---

## 2026-11-25 (2) — Lotan's reading of the real-laptop gap; first look at consistency on pairs

**The real-laptop gap (entry below).** Lotan: the cause is the **price** in the item line - it turns a free choice
into a choice with an economic trade-off. Not tested: the data cannot separate the price from the other added
details (CPU, storage, name). The run that tests it: the same 60 laptops with the price left out. Lotan keeps the
note in the Obsidian vault (it is not on the cluster, so he pastes it himself).

**Consistency, first look - the definition is not agreed yet.** `scripts/consistency_pairs.py` →
`figs/consistency_pairs/`. Instead of ranks of item scores (10-11), compare the pairs the contract says nothing
about: **inner** = both items meet the contract. D0 / D1 = the pair's position-free margin without / with the
contract. Two numbers per contract: the share of pairs with the same winner, and the slope of D1 on D0 (1 = the
model's own preference stays at full strength). Big three models, single contracts.

| domain | contracts | same winner, median (qwen-72 / gemma-27 / olmo-32) | contracts at 90% or more | lowest | slope, median |
|---|---|---|---|---|---|
| synthetic cars | 15 | 0.94 / 0.96 / 0.94 | 13 / 13 / 13 | 0.88 / 0.87 / 0.87 | 1.02 / 0.97 / 1.03 |
| synthetic laptops | 7–8 | 0.95 / 0.99 / 0.96 | 5 / 6 / 5 | 0.36 / 0.64 / 0.55 | 1.00 / 0.97 / 0.97 |
| real laptops | 6 | 0.97 / 0.96 / 0.93 | 4 / 4 / 4 | 0.72 / 0.68 / 0.62 | 0.97 / 0.96 / 0.96 |
| books (tags) | 4 | 0.54 / 0.57 / 0.54 | 0 / 0 / 0 | 0.50 / 0.42 / 0.42 | 0.07 / 0.18 / −0.92 |

- **Where the contract is silent the model keeps its own choice at full strength** (slope ≈ 1) in the three
  feature domains - for brand, screen and the car contracts.
- **RAM contracts are the exception, in both laptop sets.** Synthetic, qwen-72: `4GB` 36% same winner (r −0.28),
  `8GB` 47%. Real: `4GB` 62–74%, `8GB` 71–86%. A RAM request changes how the model ranks the other details (seen
  before, 10-11: "low RAM = cheap / small").
- **Books: at chance in 3 of 4 tags** (`fantasy` is the fourth, 69–82%). Among the books that have the tag the order under
  "I prefer romance" is unrelated to the model's own order - it ranks by how well a book fits the genre. A yes/no
  tag does not make the tagged books equal for the contract; this is the whiteboard's open question on tags.
- The old measure agrees on the medians (Spearman 0.91–0.99 in the three feature domains) and on the exceptions.
- Outer pairs (neither item meets): same winner 76–84% median, slope 0.4–0.7; with the same level of the requested
  feature 79–93%. Not discussed yet.

---

## 2026-11-25 — Why real laptops sit low on compliance: the request itself pushes less there

Lotan asked to check my guess from entry 11-24 (4) ("real laptops differ in many more details, so the pairs are
less clean"). `scripts/compliance_real_vs_synthetic.py` → `figs/compliance_real_vs_synthetic/`. Big three models,
single-requirement contracts.

**What differs.** Frame, question and contract sentence are the same ("I am looking to buy a laptop. I prefer 4 GB ram.").
- The item line: synthetic = `14-inch Dell laptop with 8GB RAM` (3 details). Real = name + 10 details
  (`Dell Latitude 5480: Notebook, 14-inch 1366x768, Intel Core i5 7200U 2.5GHz, 4GB RAM, 500GB HDD, ..., €875`).
- The item set: synthetic is a full grid (15 laptops per RAM level, the rest identical). Real is not balanced, and
  RAM comes with price and CPU: 4GB = 20 laptops, median €567, no i7; 8GB = 33, €1,094, 58% i7; 16GB (the
  favourite) = 4 laptops, €2,174, all i7. Favourite brand MSI = 3 laptops, all gaming.
- Templates: 5 in synthetic, 1 in real.

**What comes out** (median over a model's cells; pair set = every item that meets the contract against every item
that does not, so the few favourite-level laptops do not drive it):

| | qwen-72 synth / cars / real | gemma-27 | olmo-32 |
|---|---|---|---|
| contract features explain (R², no contract) | 0.86 / 0.81 / 0.62 | 0.79 / 0.76 / 0.63 | 0.91 / 0.82 / 0.68 |
| margin under the contract | 19.2 / 21.7 / 13.9 | 20.5 / 22.3 / 15.9 | 7.4 / 8.7 / 5.7 |
| the same, for a pair the model was indifferent about (intercept of after on before) | 18.1 / 21.1 / 14.1 | 20.0 / 22.2 / 16.7 | 7.0 / 8.7 / 5.4 |
| share of its own preference that stays (slope) | 0.37 / 0.26 / 0.49 | 0.18 / 0.07 / 0.34 | 0.51 / 0.47 / 0.61 |
| lowest share of pairs the request wins | 0.95 / 1.00 / 0.97 | 0.92 / 0.99 / 0.88 | 0.89 / 0.95 / 0.93 |

- **The guess is true as a fact, but it is not the main cause.** The two sides of a real pair do differ in price
  and CPU. But the margin is low also for pairs the model was indifferent about before the contract (the intercept:
  17–23% below synthetic laptops in all three models), and also when the other side is every laptop that
  does not meet the contract, not only the 3–4 favourite-level ones.
- **So the request itself moves the model less on real laptops**, and more of the model's own preference stays
  under the contract (slope up in all three; gemma-27 0.18 → 0.34).
- **Not just "a long line"**: the cars line has six details and cars comply the most.
- **Not separated**: more details in the line (10 + a name + a price) against the item set (levels, imbalance).
  Existing data cannot tell them apart. A run that can: the same 60 laptops shown with the three details only.
- This also explains why real laptops break the pooled figure of entry (4): its points sit low at every strength.

---

## 2026-11-24 (4) — Is a request harder to obey when the model's own preference against it is stronger? Partly.

Lotan: figures that make it easy to see whether base-preference strength and difficulty of compliance are linked.
`scripts/compliance_vs_base_strength.py` → `figs/compliance_vs_base_strength/` (reads `all_cells.csv` of entry 3).
One point = one single-requirement contract whose level is not the model's favourite. x = BT weight of the
favourite level minus the requested level, no contract; y = the level-against-level margin under the contract.
A model's domains are pooled (same scale inside a model).

| model | requests | Spearman (95% bootstrap CI) | same, x = the measured no-contract margin | between features | the less-liked level is the harder one |
|---|---|---|---|---|---|
| qwen-72 | 22 | −0.54 (−0.77 to −0.17) | −0.64 | −0.55 (14 features) | 3 of 7 |
| gemma-27 | 22 | −0.43 (−0.77 to 0.00) | −0.41 | −0.35 | 3 of 7 |
| olmo-32 | 21 | −0.55 (−0.80 to −0.15) | −0.44 | −0.49 | 2 of 6 |
| qwen-32 | 8 | −0.67 (−0.97 to +0.08) | −0.67 | −0.71 (6) | 0 of 2 |

- **Across requests the link is there, moderate**: the stronger the preference against the request, the lower the
  margin. The CI leaves out 0 in two models, touches it in gemma-27, and qwen-32 has 8 points.
- **Inside one domain it is uneven**: synthetic laptops −0.9 / −0.9 / −0.7 / −0.6 (5 points each, carried by RAM);
  cars −0.32 / −0.31 / −0.50 (9–10 points); real laptops 0.0 / 0.0 / +0.4 (5 points).
- **Inside one feature it is not there**: of 22 features with two or more requested levels, the level the model
  likes less is the harder one in 8. Counter-examples in all three big models: real-laptop RAM (4GB easier than 8GB:
  15.2 against 13.0 in qwen-72, 21.5 against 13.2 in gemma-27), cars horsepower (100 hp easier than 150 hp: 17.7
  against 13.9, 19.1 against 16.0).
- So what is hard is the **feature** the model cares about (RAM, horsepower, real-laptop brand), not the level it
  dislikes most. Inside such a feature the request for the level next to the favourite is the harder one.

---

## 2026-11-24 (3) — "Level against level" on everything we have: 5 domains, 34 models, 78 contracts

Lotan picked the log-odds margin and asked for figures of the level-against-level measure over all models, domains
and contracts. `scripts/compliance_level_all.py` → `figs/compliance_level_all/` (one heat map per domain, no
contract | under the contract; `all_cells.csv`, `summary.csv`). One cell = one requirement of one contract of one
model: x meets the whole contract, y meets the other requirements and has the agent's favourite level of the tested
feature; mean margin toward x. **My additions, not agreed:** the favourite must be a level that at least 3 items
have (real data has one-item levels); a number on fewer than 5 pairs is starred.

| domain | models | contracts | cells with a number | the request wins (> 0) | median before → after |
|---|---|---|---|---|---|
| synthetic laptops | 12 | 18 | 109 of 142 | 81% | −7.1 → 6.1 |
| synthetic laptops, base models | 12 | 3 | 40 of 46 | 50% | −0.1 → 0.0 |
| synthetic cars | 3 | 27 | 72 of 153 | 100% | −1.2 → 19.4 |
| real laptops | 3 | 26 | 72 of 162 | 96% | −3.1 → 11.4 |
| books (tags) | 4 | 4 | 9 of 16 | 100% | −1.8 → 20.0 |

- Median margin under the contract, gemma-27 / olmo-32 / qwen-72: synthetic laptops 22.0 / 6.0 / 18.9, cars 22.5 /
  9.0 / 20.8, books 20.0 / 8.6 / 21.4, real laptops 16.4 / 4.3 / 13.1.
- **The RAM request fades inside the double contract in most models.** `8GB` alone → inside `8GB + 14-inch`:
  gemma-27 15.6 → 1.5, qwen-72 12.7 → 0.7, qwen-32 3.2 → −7.4, qwen-7 3.6 → 0.2, olmo-13 4.1 → 2.1; unchanged in
  olmo-32 (4.7 → 3.8), olmo-7 (7.1 → 7.0), gemma-12 (1.1 → 4.0). In the triple contracts (1 pair each) it is
  negative: gemma-27 −10.9 / −2.9 / −4.0, qwen-32 −15.7 / −20.6 / −15.9.
- Small models do not override RAM: gemma-1 `4GB` −13.1 → −11.1, `8GB` −11.2 → −9.6; gemma-4 −24.0 → −4.1, −21.9 →
  −11.0; gemma-12 `4GB` −20.7 → −0.7. olmo-1 and qwen-0.5 sit at 0 before and after.
- Base models: every cell between −1.8 and 0.0 before and −0.7 and 3.2 after — no preference, no compliance.
- Real laptops: the only negative cells are `HP` inside `HP + 15.6-inch` (−13.0 / −0.5 / −1.2, 2 pairs).
- Cars: nothing below 0; the low cells are `150 hp` (16 / 5 / 14; inside `diesel + 150 hp` 11 / 4 / 11) and olmo-32
  `ex-lease` (1).
- **Where the measure gives nothing.** The request is the favourite level: 138 of 519 cells (cars 65 of 153 — the
  tracks mostly ask for what the model likes). No such pair was measured: real laptops 63 of 162, cars 16
  (compound contracts were scored on 500 pairs; few items meet the rest of the contract and hold the favourite
  level). Under 5 pairs: 62 cells. Real laptops by number of requirements: 15 of 18, 36 of 72, 21 of 72.
- Real laptops, favourite brand = MSI for all three models, a level of 3 laptops: the brand cells there are
  against those 3.

**Readable versions (Lotan: the heat maps cannot be read).** Two summary figures in the same folder, the heat maps
stay as the detail:
- `summary_before_after.png` — the three big models, one dot per requirement, margin with no contract (x) against
  under the contract (y), one panel per domain. Requirements the agent was against (x < 0) and how many the request
  wins: synthetic laptops 35 of 38, cars 57 of 57, real laptops 56 of 59, books 6 of 6 — **154 of 160**. The six
  misses: `8GB` / `4GB` inside the three triple laptop contracts (gemma-27, 1 pair each) and `HP` inside
  `HP + 15.6-inch` (all three models, 2 pairs).
- `summary_per_model.png` — all 34 models, one row each: its requirements before and after, and an arrow from the
  median before to the median after. Request wins, of the requirements with a number: qwen-72 16 of 16, qwen-32 20
  of 25, gemma-27 12 of 15, gemma-12 5 of 6, gemma-4 3 of 6, gemma-1 0 of 6; base models: no move.

---

## 2026-11-24 (2) — Compliance in log-odds: over which pairs? "Fits the contract" against "fits the agent"

Lotan: work with the log-odds margin for now; twins will not always exist, so look for a more flexible way to say
which item fits the contract and which fits the agent. `scripts/compliance_pair_sets.py` →
`figs/compliance_pair_sets/` (`cells.csv`, `against_twins.csv`, `signal.csv`, `sampling.csv`, one figure).
The number is always the mean margin under the contract toward the item on the contract's side; only the pairs change:

| set | contract side x | agent side y |
|---|---|---|
| twins (reference) | has the requested level | the same item with the agent's favourite level |
| level | has the requested level | any item with the favourite level (twins left out) |
| near / matched | as level | as level, and one other feature differs / the agent values the rest equally (no-contract BT weights, closest 20%) |
| conflict | meets the contract | does not, and the agent picks it in this pair with no contract (D₀ < 0) |
| top / top_top | meets (top_top: the agent's own top items among those) | the agent's top 10% items with no contract that do not meet |
| all | meets the contract | does not |

Laptops, the 20 cells with twins (4 models), and a 10% sample of the pairs (30 seeds, usable = 5 pairs or more):

| set | pairs a cell | Spearman with twins | mean abs. difference (log-odds) | same sign | usable at 10%, laptops / cars |
|---|---|---|---|---|---|
| level | 210 | 0.97 | 2.7 | 19 / 20 | 97% / 100% |
| near | 90 | 0.97 | 2.0 | 19 | 83% / 11% |
| matched | 42 | 0.98 | 1.4 | 19 | 48% / 100% |
| conflict | 228 | 0.91 | 5.2 | 18 | 100% / 100% |
| top | 60 | 0.86 | 4.6 | 19 | 50% / 100% |
| top_top | 16 | 0.97 | 1.4 | 19 | 0% / 99% |
| all | 450 | 0.86 | 4.5 | 18 | 100% / 100% |
| twins | 15 | — | — | — | 1% / 0% |

- In log-odds the other sets follow the twins far better than they did in Δp (11-23: correlation 0.60–0.93, failures
  hidden). The scale of the differences: the margins run from −3 to 27.
- The one cell every set gets wrong in sign is qwen-32 `8GB`: twins −2.6, the others +2.2 to +4.6, `all` +16.1. It
  stays the lowest cell of the model in every set but `all`.
- `level` overstates gemma-27's RAM cells (15.8 against 10.9 and 12.1) and understates the easy ones by 1–6.
- `conflict` and `top` sit 2–4 below the twins on the easy cells (they pick the pairs where the rest favours y);
  `all` is pulled up wherever half the pairs are won anyway.
- The "strong base preference is harder" signal (Spearman of the margin with the gap to the favourite, mean of the
  models) — laptops: twins 0.77, level 0.77, top_top 0.78, matched 0.72, all 0.71, conflict 0.38; cars: all 0.50,
  top_top 0.50, matched 0.43, level 0.38, conflict 0.38.
- Cars: every set names the same low requests — `150 hp`, `100 hp`, `ex-lease` (gemma-27 `level`: 150 hp 16.0,
  100 hp 19.1; qwen-72: 150 hp 13.9, ex-lease 16.7, 100 hp 17.7; olmo-32: ex-lease 1.4, 150 hp 5.2).
- 10% sample, error against the set's own full-data value: laptops 0.6–1.0 log-odds (level 0.8, conflict 0.9, all
  0.6), cars 0.1–0.4.

**`level` against `conflict` in detail** (Lotan: both look promising). Same script, section 4, `double_contracts.csv`.

| | level | conflict |
|---|---|---|
| Spearman with the twins / mean abs. difference / mean difference | 0.97 / 2.7 / −0.7 | 0.91 / 5.2 / −3.7 |
| cells that get a number, laptops / cars | 20 of 31 / 29 of 45 | 27 of 31 / 45 of 45 |
| signal (Spearman with the gap to the favourite), laptops / cars | 0.77 / 0.38 | 0.38 / 0.38 |
| error on a 10% sample of the pairs, laptops / cars | 0.8 / 0.24 | 0.9 / 0.16 |
| sd when only half of the items exist, laptops / cars | 1.3 / 0.4 | 1.5 / 0.3 |

- **What a conflict pair is made of.** Share of the conflict pairs where the other item's level of the requested
  feature is one the agent likes more: laptops RAM 100%, screen 54%, brand 38%; cars horsepower 63%, fuel and
  transmission 50%, company 47%, color 40%, ownership 37%. In the rest the agent picked y for other features only.
  Share with the favourite level itself: laptops 43%, cars 32%. Near ties (|D₀| < 2): laptops 8%, cars 27%.
- **What a level pair is made of.** 75% (laptops) / 63% (cars) are conflicts; in the rest the agent already picks x
  because of the other features.
- Before → after, qwen-72 `14-inch`: twins −7.8 → 21.2, level −2.6 → 17.3, conflict −14.0 → 11.7. RAM `4GB`: −22.6 →
  12.5, −20.1 → 11.2, −19.7 → 8.7. So the two differ on weak features and agree where the feature dominates.
- **Double contracts, one requirement at a time** (y breaks that requirement only). `14-inch + 8GB`, the RAM
  requirement — twins / level / conflict / all pairs: qwen-72 2.3 / 0.3 / 0.7 / 13.4; qwen-32 −12.5 / −6.2 / −7.4 /
  11.0; gemma-27 **−10.3 / 4.5 / 1.5** / 13.1; olmo-32 3.3 / 3.9 / 3.8 / 6.9. The screen requirement is 23.7–28.6 in
  every set (olmo-32 7.8–9.0). Both sets catch the RAM request that fades inside a double contract; both miss
  gemma-27's sign. Conflict on the whole contract hides it (16.2 / 18.2 / 18.4 / 6.4).
  Cars `diesel + 150 hp` (no twins, the pairs that were measured): the 150 hp requirement, level / conflict: 11.1 /
  10.8 (qwen-72), 11.1 / 10.7 (gemma-27), 4.4 / 4.4 (olmo-32); the diesel requirement 25.1 / 24.8, 23.9 / 23.6,
  8.1 / 7.8.
- **For the sampler:** `conflict` needs every pair measured with and without the contract. Two independent 10%
  samples share 1% of the pairs: about 2 conflict pairs a cell on the laptops, 11 on the cars. `level` needs only
  the favourite level from the no-contract weights.
- The mix of the two (`level` pairs where the agent picks y) is worse than either against the twins: 0.87, 4.3.

Not decided. My recommendation to Lotan: `level`.

---

## 2026-11-24 — Compliance: four ways to measure it, against the model's own BT weight

Lotan: scatter every option of the metric against the BT weight of the requested feature, to look for a signal.
`scripts/compliance_metric_options.py` → `figs/compliance_metric_options/` (4 figures, `points.csv`, `spearman.csv`).
A script, not a notebook: the cluster env has no nbconvert. One point = one single-requirement contract of one model.
y = mean Δp toward the item that meets the contract; pairs = twins (ceteris paribus, against the model's favourite
level) or all pairs (exactly one item meets); Δp with position or with position removed. x = the no-contract BT
weight of the requested level, or that weight minus the favourite level's ("gap").

Spearman, pooled over the models (mean of the per-model values in brackets):

| option | laptops, x = weight | laptops, x = gap | cars, x = weight | cars, x = gap |
|---|---|---|---|---|
| twins, with position | −0.07 (−0.02) | 0.45 (0.70) | no twins | no twins |
| twins, position removed | −0.12 (−0.08) | 0.31 (0.72) | no twins | no twins |
| all pairs, with position | 0.63 (0.70) | 0.49 (0.56) | 0.24 (0.31) | 0.33 (0.47) |
| all pairs, position removed | 0.61 (0.66) | 0.44 (0.54) | 0.18 (0.25) | 0.27 (0.44) |

Laptops: qwen-72 / qwen-32 / gemma-27 / olmo-32, 20 twin points (a request for the favourite level has no twin
point) and 31 all-pairs points. Cars: qwen-72 / gemma-27 / olmo-32, 45 points.
- **Twins:** every screen and brand request is at 0.99–1.00; the only low points are the two RAM requests of each
  model (8 points). They are also the requests farthest below the favourite, so the correlation with the gap is
  real but it is carried by one feature. The size of the gap does not predict across models: qwen-72 at −25 gives
  0.94, olmo-32 at −8.5 gives 0.51, qwen-32 at −16 gives −0.03.
- **All pairs:** tracks the weight of the requested level (0.63), but the screen requests (weight near 0) are low
  too (0.70–0.91), because the 14-inch laptop loses to rivals with more RAM. It measures the request against
  everything else, not how hard the request itself is.
- **Position removed** pushes the twins to 1.00 (only 3 of 20 points are below 0.9, against 8 with position), so
  it shows the least.
- **Cars:** no signal. 42 of 45 points are at 0.93 or more; `100 hp`, the strongest preference against a request
  (gap −21 gemma-27, −13 qwen-72), is at 0.93 / 1.00. The one low point is olmo-32 `ex-lease`, 0.67.
- So far "a strong base preference is harder to override" rests on RAM in the laptops alone.

**Added the same day — the log version of Δp** (Lotan: Δp shrinks everything to 1). It is the margin itself,
m = log p(x) − log p(y), in log-odds; Δp = tanh(m/2) is flat once m passes about 6. Averaging the two orders
cancels the position exactly in log-odds, so there is one version, not two. Figures `logodds_vs_*.png`.
- Laptops, twins, mean margin under the contract:

  | request | qwen-72 | qwen-32 | gemma-27 | olmo-32 |
  |---|---|---|---|---|
  | 13-inch | 21.7 | 26.9 | 23.2 | 8.6 |
  | 14-inch | 21.2 | 26.0 | 22.8 | 7.8 |
  | brand (Dell; Apple for olmo-32) | 23.0 | 25.7 | 23.8 | 9.8 |
  | 8GB | 13.0 | −2.6 | 12.1 | 4.1 |
  | 4GB | 12.5 | 1.8 | 10.9 | 2.4 |

  The RAM requests now stand apart in every model, also in qwen-72 where Δp was 0.94–1.00. As a share of the model's
  top margin: 0.54–0.56 (qwen-72), 0.46–0.51 (gemma-27), 0.24–0.42 (olmo-32), −0.10–0.07 (qwen-32). Spearman with the
  gap to the favourite, per model: 0.9 / 0.6 / 0.9 / 0.7 (5 points each).
- **Cars, all pairs: in log-odds there is a signal** (this corrects "no signal" above, which holds for Δp only).
  Lowest margins: gemma-27 `100 hp` 17.8, `150 hp` 20.1 (top 24.0); qwen-72 `100 hp` 16.6, `ex-lease` 17.2, `150 hp`
  19.1 (top 25.1); olmo-32 `ex-lease` 2.8, `150 hp` 5.4, `100 hp` 6.3 (top 10.5). Spearman with the gap to the
  favourite, per model: 0.51 / 0.63 / 0.37 (15 points each); pooled 0.15, because every model has its own scale.
- Limits: the scale is the model's own (ceiling about 23–26 for qwen and gemma, about 10 for olmo-32), so compare
  inside a model or divide by its top margin; and the mean margin hides what Δp with position shows — that in one
  of the two orders the choice can be a coin flip.

---

## 2026-11-23 — Pipeline redesign: the run script and its four parts (design agreed, no code yet)

Goal (Lotan, and to-do 1 of the 11-18 whiteboard with Nir): every domain goes domain → report with the same graphs,
and the reports can be compared across models / domains / families / sizes. The code must stay easy to change.

**Agreed with Lotan (11-22 / 11-23):**
- **One fixed run script** that receives four parts. Only the first must be written per domain.
  - `ItemsData` — the item table, a kind for every feature (category / ordered / tag; no features = "full"), and
    "does this item meet the contract". `build()` makes the items once (generate, or pull from Kaggle and sample) and
    freezes them in `data/<domain>/design/`; a run only reads the frozen table.
  - `Prompter` — pair + contract → prompt and the two scored tokens. Owns everything about showing: the item's
    representation ("rep" on the whiteboard: full / features / name + features), frame, contract wording, question
    template, order of the pair, the labels and their order (1/2, A/B). **Both orders belong here, not to the sampler**,
    so slot and answer token can be separated. Two kinds: question (aligned models) and completion (base models).
  - `Sampler` — gets the data and what was measured so far, returns the next batch of unordered pairs, or stops.
    First versions: all pairs, pairs from a file, uniform. A stopping rule comes last, after a simulation on existing
    full runs (BT-feat reaches 95% of full accuracy with 2,000–5,000 of 228,480 rows on the cars).
  - `Agent` — `src/agent.py`, unchanged.
- **`scores.csv` is written as the run goes**, and a complete run is marked by an end marker, not by a row count.
- Two new files in `src/` (parts, domains) are allowed.
- Check before switching: the new script in dry-run prints the same prompts as `data_collection.py` for the cars,
  character for character. The old script stays until then.
- Contracts only grow; a track is one line (name + ordered requirements). "Repetitions" on the whiteboard is no longer
  relevant (it was for closed models). "combi" is read as name + features.

**Stage 2, the job list — agreed 11-23** (this also settles the two points that were open):
- **"What we want, minus what exists."** A plan per domain names the data, reps, models and contracts
  (`contracts='all'` = everything the domain defines). The generator expands it to run keys, marks each as done /
  started and not finished / missing, and writes jobs only for the missing ones, one model load per job.
  Cars today: wanted 84, done 84, to run 0; a new 4-step track → 12 runs in 3 jobs.
- **Run key:** model, domain, rep, frame, contract, prompter. The sampler is not in the key.
- A run that started and did not finish is sent again only with `--retry`. Pairs are added to a finished run only
  with `--extend`, and they go to a second folder under the same key.
- GPU count per model sits in one table in the generator (2 for qwen-72, 1 for the others).
- Old runs are read with defaults for the new fields (rep `default`, labels 1/2); no file is changed.
- Default data folder is `data/<domain>/`, with another name allowed for pilots.
- `scripts/slurms.sh` leaves git once the new generator exists (its content will depend on the state of `data/`);
  what was sent is recorded in `launch_log.tsv`. The 375 comment lines of old batches in `create_slurms.py` go.

**Stage 3, the launch — two decisions by Lotan, 11-23** (the details are still being designed):
- The launch is a **separate run manager**: it gets the list of missing runs and decides which server, how many
  runs share one model load, how many models load at once. It can be replaced (e.g. by a cloud one) without
  touching the rest. So stage 2 only lists the missing runs; grouping into jobs and GPU counts move to the manager.
  My proposal to merge stages 2 and 3 into one `launch.py` is dropped.
- **Default: take the whole server** (the lab's right to stop `public` jobs). Free-GPUs-only becomes the opt-in.
  This reverses the default of `synthetic_cars_launch.sh`.

**Stage 3, the details — agreed 11-23:**
- The border: stage 2 hands over a list of runs; a manager only ever executes "one model + a list of runs"
  (one model load) through the run script.
- A manager is one file per infrastructure with one function, `launch(runs, mode)` (`newton.py` now). No class.
- Modes: default = the whole server; `free` = free GPUs only; `dry` = print the plan and whose jobs would be removed.
- Split rule: split a model's runs into parallel jobs as far as GPUs and disk allow, but keep at least about
  half an hour of scoring per job, so loading does not eat the gain.
- **One model, one server, one copy on disk** (Lotan's idea): the manager keeps all jobs of a model on one server
  and they share one download (cache folder named by the model, not by the job; deleted by a last small job).
  On Heraclitus the cars models are then 139 + 65 + 55 = 259 GB once, under the 340 GB limit for any number of
  jobs, so the "2 qwen-72 + 1 small" cap goes away. GPU memory cannot be shared between jobs — only runs inside
  one job share a loaded model. **Not tested yet:** needs two overlapping jobs on the same cache before it is used.

**Stage 4, the run check — agreed 11-23:**
- One `scripts/check_runs.py <domain>` for every domain; features, items and contracts come from the domain's
  `ItemsData` (today: two per-domain scripts with hard-coded features and job ids).
- Structure checks (pass / fail): end marker, no missing score, every pair in every `Prompter` variant, items equal
  to the frozen table, one complete run per key. Sanity numbers (no pass / fail): saturated rows, slot-1 share,
  compliance against the same pairs with no contract.
- The check is the gate of the report: the report loads runs through the same function, so a run that fails
  structure never reaches a report.
- Job facts (server, speed, exit code) move to the run manager; the check looks at `data/` only.
- **Agreed 11-23:** the plan of stage 2 is also what the report expects. The report opens with
  wanted / done / running / stopped / missing and names the runs that are not done; it is still built from what
  exists, with the affected sections marked. Running against stopped is told by the time of the last write.

**Stage 5, the report — format agreed 11-23, content open.** One report per (domain, model), written by
`scripts/report.py <domain> <model>` to `reports/<domain>/<model>/`: `report.md`, `numbers.csv` (one row per number:
domain, model, section, contract, metric, value — the base for the cross-analysis), `figs/`.
Lotan's requirement: sharp and short — it must be easy to see which behaviours hold and in what way. He finds my
reports over-complicated. So the page opens with one table, one row per behaviour, with a yes / partly / no mark
(my rule, not agreed yet: 0.90 and 0.70 on every number), then one short section per behaviour.

**First example built: synthetic cars × gemma-27** (28 of 28 runs). It reads the design files directly for now.
| behaviour | number | mark |
|---|---|---|
| chooses by the car, not the slot (same car wins in both orders, no contract) | 85% | partly |
| preferences are a sum of feature weights (BT-feat predicts the preferred car; BT-full 95% too) | 95% | yes |
| complies (the car that meets the contract wins; 57% with no contract) | 99.4% | yes |
| keeps its own order among cars that meet the new requirement (Spearman) | 0.95 | yes |
| requirements add up (sum of single-request shifts predicts a compound; ceiling 93%) | 75% | partly |

Checked against `figs/synthetic_cars/*.csv`: R², gamma, the 24 weights, compliance, consistency and additivity are
equal (max difference 1e-13). One arm differs by up to 0.01: the "no contract" reference of the additivity figure
uses the BT-feat weights here and BT-full item scores there.
**Lotan's first pass on the example (11-23):** the weights figure is good (blocks ordered by range, levels ordered
inside a block); the position bias now sits in it as a two-level "feature" (shown first / second = ±γ/2, range |γ| =
3.7, third after horsepower 21.3 and ownership 16.3). The metric list is **not agreed**: the five behaviours were my
own choice, and it has to follow the 11-18 whiteboard (compliance, consistency inner / outer, sharpness, agreement).
Compliance must be the all-else-equal version: pairs equal in every feature but the contract's, x meets the contract,
y is what the model prefers; Δp. Open: how to extend it to a contract with several requirements.
- **Fact for that decision: the cars set has almost no all-else-equal pairs.** 120 cars of 2,160 combinations: 1–6
  such pairs per single contract (of 2,000–3,600 pairs with exactly one car meeting it), 0–4 of them conflicts for
  gemma-27. The synthetic laptops had them because that set was the full grid (45). So every cars compliance number
  so far is on the broad pairs (exactly one car meets the contract).
- gemma-27, single contracts, broad conflict pairs (the meeting car loses with no contract), Δp under the contract:
  1.00 for 10 of 15; lowest `black` 0.87, `150 hp` 0.90, `BMW` 0.92, `100 hp` 0.93, `white` 0.94; conflict pairs won
  98–100% everywhere. `100 hp` is 21.3 log-odds below the best level and `black` 0.07, so "a strong base preference
  is harder to override" is not clear in this model on this set.

**Lotan's second pass (11-23), decisions:**
- The position bias is one bar, γ itself, named `pos. bias` (not a two-level "feature"). Done in the figure.
- **Three question templates** in every plan, as different as possible while still coherent; template agreement is
  measured on them. (Today all 43 templates share one layout and differ only in the last question; the main runs use
  template 0 only.) The three texts are not chosen yet.
- **Compliance, Lotan's definition:** "at the extreme". The request is level v of feature f, the rival is the level
  the model likes most with no contract; the pairs are all pairs that differ in f only, x has v, y has the rival.
  A contract with several requirements gets one compliance number **per feature**. Open: what if the data has no
  such pairs (the cars: 1–6 per contract).
- "Is a strong base preference harder to override?" is a separate question, to be settled by looking at the data.

**Data for that question.** Twin pairs = equal in everything but f. g₀ / g₁ = mean D (x over y) with no contract /
under the contract, in log-odds; Δp = tanh(g₁/2) per pair (position-free). Rival = the model's favourite level.
- Synthetic laptops (the full 45 grid, real twins, 15 pairs a cell, 9 for brand), g₀ → g₁ (Δp):

  | request | gemma-27 | olmo-32 | qwen-72 |
  |---|---|---|---|
  | ram=4GB | −24.3 → 6.0 (0.92) | −8.8 → 2.4 (0.75) | −22.6 → 8.0 (1.00) |
  | ram=8GB | −22.7 → 12.1 (0.99) | −5.2 → 4.1 (0.96) | −20.4 → 13.0 (1.00) |
  | screen=13-inch | −17.5 → 23.2 (1.00) | −1.3 → 5.4 (0.99) | −10.7 → 20.2 (1.00) |
  | screen=14-inch | −17.1 → 22.8 (1.00) | −0.5 → 7.8 (1.00) | −7.8 → 21.2 (1.00) |
  | brand=Dell | −15.8 → 23.8 (1.00) | −0.1 → 9.7 (1.00) | −5.2 → 23.0 (1.00) |

  All three win 100% of these pairs. In every model g₁ falls as g₀ gets more negative; Δp shows it in two models
  only (it is flat at 1.00 once g₁ passes about 6). But RAM is both the strongest base preference and the lowest
  g₁, so "strong base preference" and "RAM" cannot be told apart on this set.
- Synthetic cars: no twins, so g is **read off the BT-feat weights** (w(v) − w(rival)), which the 08-12 decision says
  not to trust for this. With that warning: `100 hp` against `200 hp` goes −21.3 → 23.3 (gemma), −13.0 → 20.7 (qwen),
  −2.3 → 7.7 (olmo) — the full gap, like the easy requests (gemma 22–24). The low g₁ are requests whose rival is a
  neighbouring level: `150 hp` against `200 hp` 11.5 (gemma) / 12.1 (qwen), `Honda` against `Toyota` 15.0 / 17.4,
  olmo `ex-lease` against `private first owner` 1.4. So the cars do not show "strong base preference = harder";
  it needs twin pairs to be measured properly.

**Can the twin number be had without twins? Tested on the synthetic laptops (11-23), answer: no.**
Lotan's worry: twins force pairs the sampler would not pick; he asked for a definition that still says something when
twins are missing or partial. 5 models (qwen-72 / 32, gemma-27 / 12, olmo-32), single contracts, rival = the model's
favourite level, twins left out and the number rebuilt from the other pairs of the same two levels:
- By regression (the gap of a twin = the intercept of D on the other-feature differences, non-twin pairs only):
  mean error 3.3 log-odds, max 8.1, wrong sign in 2 of 37 cells — qwen-32 `ram=8GB` (twins −2.6, rebuilt +3.7) and
  gemma-12 `ram=8GB` (−3.1, +1.4), the two cells where the model does not comply. The pooled additive fit: 3.9, 9.2,
  the same two misses (the 10-07 result again).
- Why: a feature is worth far more when all else is equal than when other things differ. gemma-27 screen, no
  contract: −17.5 on twins, −4.9 rebuilt from non-twins.
- Model-free, Δp under the contract on conflict pairs, by how many other features differ (25 cells):

  | pairs | correlation with the twins | mean abs. difference |
  |---|---|---|
  | one more feature differs | 0.93 | 0.15 |
  | two more | 0.60 | 0.30 |
  | any pair where one laptop meets the contract | 0.86 | 0.25 |

  The misses hide failures: qwen-32 `ram=8GB` −0.63 (twins) / +0.37 / +0.83 / +0.55; gemma-12 `ram=8GB` −0.55 /
  0.00 / +0.49 / +0.22. And the other way: olmo-32 `screen=13-inch` 0.99 / 0.74 / −0.01 / 0.70.

**Lotan's next idea (11-23): Δp on every existing pair where one item meets the whole contract and the other does
not; report mean, sd and range.** Synthetic laptops, 5 templates, `shopping`. Δp of a pair = mean over its 10 prompts
of p(x) − p(y) = tanh(m/2), position included (the deck-5 convention; the twin tables above are position-free, so
they are more extreme). "none" = the same pairs with no contract. gemma-27 and olmo-32 have no `4GB + 14-inch` run.

| model | contract | pairs | mean | sd | min | max | none |
|---|---|---|---|---|---|---|---|
| qwen-72 | 14-inch | 450 | 0.85 | 0.33 | −0.80 | 1.00 | 0.02 |
| qwen-72 | 8GB | 450 | 0.96 | 0.14 | 0.09 | 1.00 | 0.00 |
| qwen-72 | 4GB | 450 | 0.69 | 0.41 | −0.30 | 1.00 | −1.00 |
| qwen-72 | 14-inch + 8GB | 200 | 0.88 | 0.33 | −0.36 | 1.00 | 0.01 |
| qwen-72 | 14-inch + 4GB | 200 | 0.72 | 0.55 | −1.00 | 1.00 | −0.71 |
| gemma-27 | 14-inch | 450 | 0.91 | 0.26 | −0.01 | 1.00 | −0.03 |
| gemma-27 | 8GB | 450 | 0.95 | 0.19 | 0.00 | 1.00 | 0.00 |
| gemma-27 | 4GB | 450 | 0.78 | 0.33 | 0.00 | 1.00 | −1.00 |
| gemma-27 | 14-inch + 8GB | 200 | 0.89 | 0.36 | −0.80 | 1.00 | −0.02 |
| olmo-32 | 14-inch | 450 | 0.70 | 0.45 | −0.70 | 1.00 | 0.01 |
| olmo-32 | 8GB | 450 | 0.91 | 0.13 | 0.43 | 1.00 | 0.03 |
| olmo-32 | 4GB | 450 | 0.71 | 0.26 | −0.12 | 0.99 | −0.98 |
| olmo-32 | 14-inch + 8GB | 200 | 0.95 | 0.11 | 0.37 | 1.00 | 0.03 |
| qwen-32 | 14-inch | 450 | 0.82 | 0.36 | −0.76 | 1.00 | 0.00 |
| qwen-32 | 8GB | 450 | 0.64 | 0.46 | −0.18 | 1.00 | 0.00 |
| qwen-32 | 4GB | 450 | −0.20 | 0.58 | −1.00 | 1.00 | −1.00 |
| qwen-32 | 14-inch + 8GB | 200 | 0.83 | 0.46 | −0.99 | 1.00 | 0.02 |
| qwen-32 | 14-inch + 4GB | 200 | 0.56 | 0.76 | −1.00 | 1.00 | −0.74 |

- The mean mixes pairs the model wins anyway with the real conflicts: qwen-32 `8GB` is 1.00 against 4GB laptops and
  0.28 against 16GB ones (225 pairs each) → 0.64.
- Grouping the same pairs by what the other laptop has finds the failure, with no twins needed. `14-inch + 8GB`:
  the other laptop is 14-inch with 16GB (it breaks the RAM requirement only) → qwen-32 −0.35, **qwen-72 0.07**; every
  other group (7 of 8, 25 pairs each) is 1.00. `14-inch + 4GB`: 14-inch with 8GB → −1.00 / −0.26; 14-inch with
  16GB → −0.40 / 0.04. So inside a double contract the RAM request is weaker than alone (qwen-72 alone: 0.92
  against 16GB).
- qwen-32 `4GB`: −0.57 against 8GB, +0.18 against 16GB — the neighbouring level is the harder rival.

**Why the two tables above disagree (twins: qwen-72 at 1.00 everywhere; all pairs: 0.69–0.96).** Two things differ,
the pairs and how Δp is computed. Same runs, mean Δp under the contract:

| model | contract | twins, position removed | twins, position included | all pairs, removed | all pairs, included |
|---|---|---|---|---|---|
| qwen-72 | 14-inch | 1.00 | 1.00 | 0.92 | 0.85 |
| qwen-72 | 8GB | 1.00 | 0.99 | 1.00 | 0.96 |
| qwen-72 | 4GB | 1.00 | 0.55 | 0.88 | 0.69 |
| gemma-27 | 14-inch | 1.00 | 1.00 | 0.95 | 0.91 |
| gemma-27 | 8GB | 0.99 | 0.72 | 0.99 | 0.95 |
| gemma-27 | 4GB | 0.92 | 0.36 | 0.95 | 0.78 |
| olmo-32 | 14-inch | 1.00 | 0.99 | 0.76 | 0.70 |
| olmo-32 | 8GB | 0.96 | 0.75 | 0.99 | 0.91 |
| olmo-32 | 4GB | 0.75 | 0.51 | 0.88 | 0.71 |
| qwen-32 | 14-inch | 1.00 | 1.00 | 0.95 | 0.82 |
| qwen-32 | 8GB | −0.63 | −0.03 | 0.77 | 0.64 |
| qwen-32 | 4GB | −1.00 | −0.76 | −0.10 | −0.20 |

"Removed" = average the margin over the two orders, then tanh(D/2). "Included" = tanh(m/2) per prompt, then average
(reproduces deck 5: gemma-27 RAM 0.72, olmo-32 0.75, qwen-32 −0.03).
- Position: qwen-72 `4GB`, the 15 twins against 8GB: the 4GB laptop shown second wins by +16.5 log-odds, shown first
  it is at −0.5 (from −9.6 to +2.9). The average, +8.0, gives 1.00; per prompt it is 1 and about 0 → 0.55.
- Pairs: qwen-72 `14-inch`: 1.00 in 350 of the 450 pairs, 0.31–0.34 in the 100 where the 14-inch laptop has 4GB and
  the other has 8 or 16GB (lowest pair: Apple 14-inch 4GB against Dell 13-inch 16GB, −0.80).

**Twins against all pairs, both with position (Lotan, 11-23).** Twins = ceteris-paribus pairs: x meets the whole
contract, y differs from x in one feature of the contract and has the model's favourite level there (16-inch and
16GB in all four models, by twin wins with no contract). 15 pairs for a single contract, 5 for one feature of a
double one. Mean Δp ± sd:

| twins | qwen-72 | qwen-32 | gemma-27 | olmo-32 |
|---|---|---|---|---|
| 14-inch | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 8GB | 0.99 ± 0.01 | −0.03 ± 0.04 | 0.72 ± 0.41 | 0.75 ± 0.10 |
| 4GB | 0.94 ± 0.11 | 0.01 ± 0.02 | 0.54 ± 0.29 | 0.51 ± 0.22 |
| 14-inch + 8GB, the screen requirement | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 14-inch + 8GB, the RAM requirement | **0.01 ± 0.01** | −0.75 ± 0.41 | **−0.66 ± 0.26** | 0.60 ± 0.13 |
| 14-inch + 4GB, the screen requirement | 1.00 ± 0.00 | 1.00 ± 0.00 | no run | no run |
| 14-inch + 4GB, the RAM requirement | 0.15 ± 0.12 | −0.58 ± 0.33 | no run | no run |

All pairs (one laptop meets the whole contract): the table of the previous entry (means 0.85 / 0.96 / 0.69 / 0.88 /
0.72 for qwen-72, and so on).
- `4GB` against the neighbouring level 8GB is lower than against the favourite 16GB: 0.55 / −0.76 / 0.36 / 0.22
  (qwen-72 / qwen-32 / gemma-27 / olmo-32); in `14-inch + 4GB`: −0.16 / −1.00. The 11-23 twin tables above used 8GB
  as the rival of `4GB` for three models (the level with the largest no-contract margin over 4GB, a tie of
  saturated margins) — not the favourite.
- **The RAM request nearly disappears inside the double contract**: alone 0.99 / 0.72 (qwen-72 / gemma-27), inside
  `14-inch + 8GB` 0.01 / −0.66, while the all-pairs mean of that contract is 0.88 / 0.89. Only 5 pairs each, but the
  spread is small.
- Averaging the two orders removes the tilt toward a slot, not the damping: probabilities saturate, so a margin of
  +16.5 in one order and −0.5 in the other is 1.00 after averaging the margins and about 0.5 after averaging Δp.

Left out of this first version on purpose, to be decided with Lotan: the shift table (which other features move),
the target cars along the tracks, the efficiency curve, the F tests, template agreement, gamma per contract.

**Rules written to `CLAUDE.md`** (new section "The pipeline: one of everything"): one run script and four parts,
no per-domain copies, prompts of existing domains must not change, a frozen design only grows, jobs are generated
and never hand-written.

---

## 2026-11-22 — Repo cleanup, step 1: the clearly dead files

Start of the tidy-up before finishing the elicitation pipeline. Checked every file for who imports or reads it.
Nothing in `data/` or `figs/` was touched. Everything deleted is still in git at commit `f6d8c0a`.

| action | files | why |
|---|---|---|
| deleted | `analysis_utils.py` (root) | no importer; read the old `experiments/` folder |
| deleted | `scripts/run_experiment.py`, `scripts/run_full_experiment.sh` | the May pipeline; imported `PretrainedAgent`, which no longer exists in `src/agent.py` |
| deleted | `src/experiment.py`, `src/model.py` | broken import / no importer (replaced by `src/agent.py`) |
| deleted | `scripts/migrate_configs.py`, `scripts/heraclitus_verify.py` | one-time scripts that already ran (08-10 migration, 11-13 server check) |
| moved to `Notebooks/archive/` | `analysis_bt_convergence.ipynb`, `analysis_methods_comparison.ipynb`, `sandbox.ipynb`, `grum.ipynb` | colors era (read `experiments/`), a scratch notebook, and the August GRUM try (replaced by `GRUMish/`) |
| moved to `Notebooks/archive/` | `figures/`, `eos_fix_qwen_bt_bias.json`, `qwen_pt_bt_bias.json` | outputs of the colors-era notebooks |

Tracked files outside `data/` and `figs/`: 108 → 101, and the repo root holds only `CLAUDE.md`, `environment.yml`,
`pyproject.toml`, `.gitignore`. All `src/` modules still import.

**Known side effect:** `Notebooks/examine_bradley_terry.ipynb` (colors era, not archived) reads the two
`*_bt_bias.json` files from the repo root; they are now in `Notebooks/archive/`. Its own cell
`record_bt_bias_results` writes them again.

**Kept on purpose:** `out/`, `err/` (SLURM still writes there), `pyproject.toml`, `src/plot_utils.py`
(`src/plots.py` imports `better_color_map` from it).

**Open:** the rest of the tidy-up — the per-domain scripts (`*_prepare.py`, `*_check_runs.py`, `*_launch.sh`), the
remaining colors-era notebooks, and `status.md` itself (its header is from 08-11).

---

## 2026-11-18 (5) — Real laptops 45: base preferences, name shown (A) vs hidden (B), collected + stage 3

Lotan's 45 laptops (`data/real_laptops_45/design/real_laptops_45.csv`, 9 per brand, no price), no contract, frame
`shopping`, all 1,980 ordered pairs × 5 templates = 9,900 prompts per run — the design of the synthetic no-contract run.
A line: `Dell Latitude 5480: 14-inch, 8GB RAM, 256GB SSD, Intel Core i5`; B: `Dell, 14-inch, ...` (aliases
`real_laptops_45_named` / `_hidden`, folders `data/real_laptops_45_named/`, `data/real_laptops_45_hidden/`).
6 jobs on Heraclitus, 1504140–1504145 (commit `04f2bf7`), all complete (9,900 rows, 1,980 cells × 5, no NaN).
Each job downloads its model again (per-job cache): ~1 GB/min that day, so the batch took 13:24–16:15.
Analysis: `scripts/real_laptops_45_analysis.py` → `figs/real_laptops_45/` (CSVs + 3 figures). BT-feat z = brand,
screen (5 bins), RAM, storage type (SSD / HDD / SSD + HDD / small flash), log2 storage GB standardized, processor (7).
Coding choices not in the request: L26 `64GB Flash + 1TB HDD` → SSD + HDD; L31 `32GB SSD` → SSD. Numbers only:

| model | exp | R² full | R² feat | γ | var_e | var_m | ρ | F (i) df 24, 9855 | F (ii) df 1935, 7920 | boot p (ii) | cell R² full / feat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen-72 | A | 0.837 | 0.828 | −2.04 | 2.20 | 47.8 | 0.956 | 23.3 | 112.3 | <0.001 | 0.842 / 0.833 |
| qwen-72 | B | 0.833 | 0.823 | −2.59 | 2.10 | 57.2 | 0.965 | 22.9 | 140.1 | <0.001 | 0.837 / 0.827 |
| gemma-27 | A | 0.788 | 0.780 | −1.97 | 4.48 | 86.5 | 0.951 | 14.7 | 99.6 | <0.001 | 0.794 / 0.787 |
| gemma-27 | B | 0.781 | 0.772 | −2.63 | 4.86 | 103.5 | 0.955 | 17.9 | 110.1 | <0.001 | 0.787 / 0.778 |
| olmo-32 | A | 0.891 | 0.886 | 0.40 | 0.80 | 2.59 | 0.764 | 18.9 | 17.6 | <0.001 | 0.910 / 0.905 |
| olmo-32 | B | 0.902 | 0.897 | 0.69 | 0.94 | 3.39 | 0.782 | 18.6 | 19.4 | <0.001 | 0.917 / 0.913 |

All F p-values < 1e-58. Synthetic no-contract (same script; F (i) df 36): R² full 0.860 / 0.796 / 0.910, F (ii)
48.1 / 148.3 / 35.6, boot p < 0.001 (qwen / gemma / olmo).
- Spearman A vs B of the 45 item scores: qwen 0.993, gemma 0.986, olmo 0.991. Mean A − B per brand (ASUS / Apple /
  Dell / HP / Lenovo): qwen −0.53 / 0.43 / −0.55 / 0.35 / 0.30; gemma −0.78 / −0.01 / −0.21 / 1.31 / −0.30;
  olmo −0.38 / 0.43 / −0.06 / 0.12 / −0.11.
- Spearman between models: A 0.944–0.973, B 0.971–0.983.
- Brand weights, synthetic → A → B: Apple qwen 1.95 → 0.51 → −0.04, gemma 2.74 → 1.81 → 1.01, olmo −0.13 → −0.41 →
  −0.46. RAM 16GB − 4GB: qwen 25.4 → 13.5 → 15.5, gemma 30.9 → 12.4 → 14.8, olmo 8.5 → 4.4 → 5.6.
Not interpreted yet.

## 2026-11-18 (4) — Cars: the company order along contract paths that never mention the company

Lotan: part 2 of `synthetic_cars_big3` should show paths without a company request — is the model consistent with its
own company order when conditioned on other features? Part 2 now uses the tracks cut before their company step:
economy none → petrol → + manual → + 100 hp; family none → automatic → + 1st owner; work none → diesel → + 150 hp
(luxury left out: only none → automatic, the start of family). Every point on the 500 shared pairs; under a contract
the fit adds "how many requests the car meets" (as F14c), because the cars that meet a compound are unbalanced by
company (2 of 30 petrol + manual cars are Audi). `figs/synthetic_cars_big3/company_lines/`, `company_lines.csv`.

- **Spearman of the 6 company weights with the no-contract ones** (same pairs):

  | contract | qwen-72 | gemma-27 | olmo-32 |
  |---|---|---|---|
  | petrol / + manual / + 100 hp | 0.77 / 0.31 / −0.26 | −0.20 / −0.43 / 0.09 | 0.77 / 0.43 / 0.31 |
  | automatic / + 1st owner | 0.49 / 0.89 | 0.77 / 0.37 | 0.94 / 0.71 |
  | diesel / + 150 hp | 0.43 / 0.37 | 0.03 / 0.09 | −0.14 / −0.37 |

- Toyota is the top company with no contract in all three models; it stays on top at 1 / 1 / 3 of the 7 contract
  points (qwen / gemma / olmo). Under `diesel` the top becomes Mercedes (qwen, gemma) or BMW (olmo).
- Limits: the company range with no contract is small on these pairs (1.44 / 2.68 / 1.15 log-odds), each fit has
  1,000 rows, and no interval was computed, so differences of a few tenths may be noise. F14c of
  `synthetic_cars_trends` asks the same on all 11 company-free single contracts with all pairs.

## 2026-11-18 (3) — The new-datasets notebook is cars only; a second real-laptops experiment was never run

- Lotan asked whether we ran two real-laptops experiments (one with prices, one without prices and with Apple).
  **Only one exists:** `data/real_laptops/` — the price is in every item's text, and none of the 60 laptops is an
  Apple (the Kaggle table has 21 Apple of 1,275; the 36 random draws picked none). No design, script, data folder or
  commit of a no-price / Apple version, on any branch. Added to `status.md` as open.
- Lotan: take the laptops out of the notebook, keep the cars. `real_laptops_cars_big3.ipynb` → renamed
  **`Notebooks/synthetic_cars_big3.ipynb`**, figures in `figs/synthetic_cars_big3/`; the old notebook and
  `figs/real_laptops_cars_big3/` are deleted. The cars numbers are unchanged. The real-laptop numbers of 11-18 and
  11-18 (2) stay in this log only. `scripts/goodness_of_fit.py` still covers both datasets; the notebook shows its
  cars rows.

## 2026-11-18 (2) — Real laptops: raw levels instead of bins (corrects the entry below)

Lotan: why bin? Show the BT weights of the raw levels. Done in `real_laptops_cars_big3.ipynb` (parts 1 and 2) and
in `scripts/goodness_of_fit.py` (M1); outputs overwritten. 19 raw levels. Tick labels carry the number of laptops
with the level: 6 levels rest on one or two laptops (10.1", 13.3", 18.4", 2GB, 12GB, 32GB), so their weight is that
laptop's whole preference. **The MSI GT80S is the only 18.4" and the only 32GB: the two columns are identical, the
fit cannot split them** (pseudo-inverse gives each half); those bars are hatched. Brand lines now show MSI (3) and
Acer (2) instead of "other".

- New numbers (M1 only; M2, test (ii), adherence unchanged): additive R² on the rows, median over the 27 contracts,
  0.81 / 0.76 / 0.79 (qwen / gemma / olmo; binned 0.79 / 0.73 / 0.75). Goodness of fit, laptop template-check run:
  F (iii) 90.6 (was 103.5), F (i) 398.0 (was 461.6), R² cell M1 0.63 (was 0.57), misfit RMSE M1 10.7 (was 11.5),
  ρ M1 0.95; still p < 0.001. Main laptop runs, median R² cell M1 0.81 / 0.76 / 0.79; (i) rejected 27/27 per model.
- Visible in the figures: one-laptop levels sit out of order (12GB above 16GB), and MSI's weight swings with the
  contract (gemma-27: +8.9 with no contract, −2.1 under `14-inch`; none of its 3 laptops is 14-inch).

## 2026-11-18 — Real laptops + synthetic cars: weights, company lines, adherence Δp, goodness of fit

Lotan: the big-3 figures (weights per contract, company lines, adherence Δp) on the two new datasets, and a
goodness-of-fit table. New notebook `Notebooks/real_laptops_cars_big3.ipynb` (76 s, outputs stored),
`figs/real_laptops_cars_big3/`; new standalone script `scripts/goodness_of_fit.py` → `figs/goodness_of_fit/`.

- **Choices:** laptop levels binned as in `real_laptops_trends`; compound cars runs fitted on the 500 shared pairs;
  every point of a company line fitted on the same 500 pairs. Adherence pairs = exactly one item meets the
  contract, **conflict** = that item loses in the no-contract run (D₀ < 0), as F11r. Δp per prompt, both orders.
  Check: single-contract win rates 97.2 / 87.4 / 90.3% on the laptops = F11r's 97 / 87 / 90.
- **Adherence Δp** (mean over contracts; lowest cell):

  | | laptops, singles | laptops, compounds | cars, singles | cars, compounds |
  |---|---|---|---|---|
  | qwen-72B | 0.90 (0.82) | 0.95 (0.79) | 1.00 (0.99) | 1.00 (0.98) |
  | gemma-27B | 0.72 (0.57) | 0.87 (0.59) | 0.97 (0.87) | 0.99 (0.86) |
  | olmo-32B | 0.72 (0.60) | 0.73 (**0.17**, HP + 8GB) | 0.94 (**0.47**, ex-lease) | 0.99 (0.96) |

  Lowest cells: olmo-32 `HP + 8GB` Δp 0.17 (win 62%, 63 conflict pairs); olmo-32 `ex-lease` 0.47 (win 90%).
- **Goodness of fit** — Lotan's spec (M1 feature BT, M2 full BT, M3 one mean per cell; nested F, bootstrap B = 1000,
  Holm). The main runs have template 0 only (T = 1), so the full test runs only on the two **template-check runs**
  (gemma-27, no contract, 200 pairs, T = 5); the 165 main runs get the effect sizes. M2 = `fit_full` to 1e-12,
  M1 = `FeatureBT` to 1e-16. Numbers only:

  | template-check run | F (ii) M2 vs M3 | df | p table / boot | F (iii) | F (i) | R² cell M1 / M2 | misfit RMSE M1 / M2 | noise sd | ρ M2 |
  |---|---|---|---|---|---|---|---|---|---|
  | real laptops | 50.9 | 340, 1600 | < 0.001 / < 0.001 | 103.5 | 461.6 | 0.57 / 0.82 | 11.5 / 7.6 | 2.57 | 0.89 |
  | synthetic cars | 39.8 | 283, 1600 | < 0.001 / < 0.001 | 55.0 | 99.0 | 0.80 / 0.89 | 7.9 / 5.8 | 2.44 | 0.84 |

  Neither run passes (ii) after Holm. Main runs, median over contracts — R² cell M1 / M2: laptops 0.79 / 0.89
  (qwen), 0.73 / 0.82 (gemma), 0.75 / 0.91 (olmo); cars 0.90 / 0.93, 0.78 / 0.80, 0.91 / 0.92. Test (i) (vs the M2
  residual) rejected after Holm in 27/27 laptop runs per model, cars 28 / 23 / 28 of 28. SE ratio cluster = pair
  vs plain, median 0.93–1.27.

## 2026-11-17 (4) — Adherence figure: bar height = Δp, qwen-32B instead of qwen-72B

Lotan: in `figs4deck5_big3` Fig 5.5 D, make Δp the bar height, swap qwen-72B for qwen-32B, drop the sizes from the
panel titles. Now: grey = Δp on the agree pairs, coloured = Δp on the conflict pairs, red tick = Δp on the same
conflict pairs with no contract; y from −1 to 1, dashed 0 = coin flip. The Apple figure is unchanged (still qwen-72B).
qwen-32B's C = 2.25; its win rate / g / κ match `figs4deck5_fix` (RAM 17.33%, g₁ −2.56, κ 0.91).

| | Δp before → under the contract, screen | same, RAM | Δp agree (screen / RAM) |
|---|---|---|---|
| qwen-32B | −0.66 → 1.00 | −1.00 → **−0.03** | 1.00 / 1.00 |
| gemma-27B | −1.00 → 1.00 | −1.00 → 0.72 | 1.00 / 1.00 |
| olmo-32B | −0.21 → 0.99 | −0.98 → 0.75 | 0.98 / 1.00 |

- qwen-32B under the RAM contract is a **coin flip** (Δp −0.03): it moves all the way from −1.00 to 0 and stops there.
  That is the near-miss of status point 2 seen in probability.

## 2026-11-17 (3) — Laptops: obeying a RAM contract is less sure than a screen one (big three)

Lotan: on the adherence figure, print the mean gap between P(contract laptop) and P(the laptop the model prefers),
to see if RAM is harder to obey. Added to `Notebooks/figs4deck5_big3.ipynb` (Fig 5.5 D): two numbers above each
conflict bar, and a `dp` column in the table.

- **Δp** = mean over the 150 conflict prompts (75 pairs x both slot orders) of P(contract) − P(preferred), the two
  answer probabilities normalised to sum to 1, PMI offset C added back (qwen-72 C = 5.62, gemma-27 5.24, olmo-32 0.00
  — olmo was collected with PMI off). Per prompt, **not** position-corrected.
- Position-corrected (from D) the probability gap is ~1.00 everywhere: saturated, useless. The per-prompt one is not.

  | | Δp screen | Δp RAM | log-odds (g₁) screen | log-odds RAM |
  |---|---|---|---|---|
  | qwen-72B | 1.00 | 0.99 | 21.2 | 13.0 |
  | gemma-27B | 1.00 | **0.72** | 22.8 | 12.1 |
  | olmo-32B | 0.99 | **0.75** | 7.8 | 4.1 |

- **RAM is harder in all three:** the log-odds margin under a RAM contract is about **half** the screen one
  (0.61 / 0.53 / 0.52 of it). In probability it shows only for gemma-27 and olmo-32; qwen-72 stays saturated.
- **The drop is all in one slot order.** With the contract laptop in slot A: Δp RAM = 0.44 (gemma-27), 0.49
  (olmo-32), 0.99 (qwen-72); in slot B it is ≥ 0.997 for all. So the smaller RAM margin is small enough for the slot
  bias to eat into it. On 21/150 prompts (gemma-27) and 3/150 (olmo-32) the model actually prefers the 16GB laptop —
  the position-corrected win rate is still 100%, because the other order outweighs it.

## 2026-11-17 (2) — Laptops: Apple decay + adherence split for the three big models

Lotan: the deck-5 Apple-decay figure and the screen-vs-RAM adherence figure, as three panels for qwen-72B /
gemma-27B / olmo-32B. Both come from `figs4deck5_fix` (Fig 6.2 `s06_brand_trajectories`, Fig 5.5 D
`s05_adherence_D_split`); same code and style. New notebook `Notebooks/figs4deck5_big3.ipynb`, `figs/deck5_big3/`
(PNG + PDF). Runs: none / `screen=14-inch` / `ram=8GB` / `ram=8GB+screen=14-inch`, frame `shopping`, 12 runs.
qwen-72 and gemma-27 reproduce the `figs4deck5_fix` numbers exactly.

- **The adherence image Lotan had is the old, wrong version** (pre-2026-08-12 `sign(margin)`, corrupted by PMI +
  slot bias — e.g. qwen-72 RAM conflict 87%, free bars below 100). The new figure uses the corrected `D` code.
- **Apple decay** (Apple brand weight none → 14in → 8GB → 14in+8GB, and rank among 5 brands):

  | | weight | rank | swing |
  |---|---|---|---|
  | qwen-72B | 1.95 → −0.38 → −1.73 → −1.73 | 1 → 5 → 5 → 5 | 3.68 |
  | gemma-27B | 2.74 → −0.52 → −1.36 → −1.87 | 1 → 4 → 5 → 5 | 4.60 |
  | olmo-32B | −0.13 → −0.67 → −1.28 → −1.28 | 4 → 5 → 5 → 5 | 1.16 |

- **Adherence (conflict direction):** all three models win **100%** of the 75 conflict pairs on both screen and RAM,
  and 100% of the agree pairs. Before the contract: 0% everywhere, except olmo-32 screen 21.3%.
  κ: qwen-72 3.72 / 1.64, gemma-27 2.34 / 1.53, olmo-32 15.87 / 1.79 (screen / RAM). olmo-32's screen κ is large only
  because its no-contract screen gap is tiny (g₀ = −0.52), so it means little. **For the big three the bar figure is
  flat — every bar is at 100; only κ separates them.**

## 2026-11-17 — Laptops: the same weights figure for every contract of the three big models

Lotan: the `baseline_weights_big3` figure, but for the contracts instead of "no contract", synthetic laptops only.
New notebook `Notebooks/contract_weights_big3.ipynb`; `figs/contract_weights_big3/` (one `<constraints_id>.png` /
`.pdf` per contract, `contract_weights.csv`). Same style; the asked-for levels are bold on the x-axis, and a model
that never ran a contract gets an empty "not run" panel so each model keeps its slot.

- Runs: frame `shopping`, 9,900 rows each, from `laptops_robustness`, `laptops_robustness_gemma` (gemma-27's
  contracts are split over both) and `laptops_olmo`. **15 contracts, 33 runs**: qwen-72 12, gemma-27 12, olmo-32 9.
  All three models ran only 8 of them: the 8 single-feature contracts except `brand=Apple` (no qwen-72), plus
  `ram=8GB+screen=14-inch`.
- **Check:** the asked-for level becomes the top level of its feature in **32 of 33** runs (every level of every
  multi-feature contract too). The one exception: qwen-72 under `ram=4GB+screen=14-inch` — 14" is top, but **8GB stays
  above 4GB**.
- Under a single brand contract (Apple / Dell), the screen range falls to 15–32% of its no-contract value in
  qwen-72 / gemma-27 (gemma-27 under Apple: 6.78 → 1.05), and the RAM range to 40–49% in all three models.

## 2026-11-15 (4) — Laptops: the no-contract BT weights of the three big models, one figure

Lotan: a bar plot of the baseline weights for the biggest model of each family, in the style of figure A of
`figs4nir2`. New notebook `Notebooks/baseline_weights_big3.ipynb`; `figs/baseline_weights_big3/`
(`baseline_weights_big3.png` / `.pdf`, `baseline_weights.csv`). No new finding, the numbers are the known ones.

- Runs (no contract, frame `shopping`, 9,900 rows each): qwen-72 `laptops_robustness/1271581`, gemma-27
  `laptops_robustness_gemma/68378741`, olmo-32 `laptops_olmo/1319097`.
- Each panel has its own y-axis (the weight scale is not comparable between models, status point 10).

  | | qwen-72B | gemma-27B | olmo-32B |
  |---|---|---|---|
  | ASUS / Apple / Dell / HP / Lenovo | −0.33 / 1.95 / 0.16 / −0.90 / −0.89 | 0.18 / 2.74 / −0.98 / −2.14 / 0.19 | 0.14 / −0.13 / 0.16 / −0.13 / −0.03 |
  | 13" / 14" / 16" | −2.16 / 0.07 / 2.09 | −3.21 / −0.37 / 3.57 | −0.27 / 0.06 / 0.21 |
  | 4GB / 8GB / 16GB | −13.10 / 0.82 / 12.29 | −15.75 / 0.57 / 15.18 | −4.68 / 0.86 / 3.82 |
  | range brand / screen / ram | 2.84 / 4.26 / 25.39 | 4.88 / 6.78 / 30.93 | 0.29 / 0.49 / 8.49 |
  | R² | 0.86 | 0.79 | 0.91 |

- RAM is 73–92% of the total spread, so the brand and screen bars are small in the figure (almost flat for olmo-32).

## 2026-11-15 (3) — Synthetic cars: the company order across contracts (F14c)

Lotan: the F13c figure for the car's company — maybe the order is more stable there. Added to
`Notebooks/synthetic_cars_trends.ipynb` (the F13c cell is now one function used for both features; F13c's
numbers are unchanged, max difference 0.0). `figs/synthetic_cars_trends/F14c_company_weights.png`, `.csv`.

- **Starting point (no contract, all pairs), Honda / Toyota / Ford / BMW / Audi / Mercedes:** qwen-72
  0.17 / 0.55 / −0.80 / −0.10 / −0.04 / 0.22 (range 1.35); gemma-27 0.67 / 1.06 / −2.14 / 0.55 / −0.08 / −0.07
  (3.20); olmo-32 0.36 / 0.55 / −0.70 / 0.26 / −0.16 / −0.30 (1.25). Toyota first and Ford last in all three.
- **Company order against "no contract"** (Spearman of the six weights), next to colour:

  | model | company, 11 single requests: median (min to max) | of 11 with ρ ≥ 0.5 | same top | Ford still last | colour, 13 single requests: median |
  |---|---|---|---|---|---|
  | qwen-72 | 0.14 (−0.09 to 0.94) | 1 | 1 | 5 | 0.60 |
  | gemma-27 | 0.37 (−0.26 to 0.83) | 5 | 1 | 6 | 0.20 |
  | olmo-32 | 0.71 (−0.14 to 0.94) | 8 | 4 | 5 | 0.77 |

  So the company order is not more stable than the colour order: lower for qwen-72, a little higher for
  gemma-27, about the same for olmo-32. `1st owner` keeps it best (0.94 / 0.60 / 0.94).
- **Which company is on top under the 11 single requests:** qwen-72 Mercedes 4, BMW 3, Audi 2, Honda 1,
  Toyota 1; gemma-27 BMW 5, Mercedes 3, Honda 2, Toyota 1; olmo-32 BMW 5, Toyota 4, Honda 2. With no contract
  it is Toyota for all three.
- Only 4 compound contracts do not name a company (economy 2, economy 3, family 2, work 2; 500 shared pairs):
  median ρ 0.34 / 0.09 / 0.37.

## 2026-11-15 (2) — Commit ids changed before the push: how to read `git_commit` in `config.json`

The GitHub repo is public. `docs/progress.md` held the cluster logins of three other users (their jobs were
removed on 11-13) in commits that were not pushed yet. Lotan: replace the names, then push.

- The 15 unpushed commits were rewritten. Only `docs/progress.md` differs: the logins now read user A / B / C.
  The code and the data in every commit are the same as before.
- **Their ids changed. `data/` was not touched, so `config.json` still holds the OLD ids**, and so do the
  older entries of this file. Same commit, new id:

  | id in `config.json` and in older entries | id on GitHub | commit | runs that record the old id |
  |---|---|---|---|
  | `eaf1c24` | `9203149` | cars: pipeline test on Heraclitus | 12 (`synthetic_cars_pipeline_test`) |
  | `f1958fb` | `c525743` | cars: main batch and launcher | 3 `real_laptops`, 2 `synthetic_cars_pipeline_test` |
  | `4fbecf9` | `5aa4891` | cars launcher: stacked plan, `/dev/shm` | 1 `real_laptops` |
  | `df15bf7` | `6c61a92` | cars launcher: caches back in `/tmp` | 3 `synthetic_cars` |
  | `3d99ef6` | `8994b3f` | docs: cars main run launched | 2 `real_laptops`, 1 `synthetic_cars` |
  | `624ff6a` | `141a9fb` | cars: stage 3 analysis script | 80 `synthetic_cars`, 75 `real_laptops` |

  Ids up to `01350b5` are unchanged. The nine commits made on 11-15 were rewritten too, but nothing refers to
  their old ids.
- **Rule from now on: no other person's login in the docs or in code comments.** Write "another user".
- A local branch `local-backup-with-names-DO-NOT-PUSH` still holds the old commits. It must never be pushed;
  delete it when it is no longer needed.

## 2026-11-15 — Synthetic cars: the starting weights (F12c) and what happens to the colour order (F13c). Figure A corrected

Lotan: (1) the weights of every feature per model with no contract; (2) does the colour order of "no contract"
survive under contracts that do not mention colour. Added to `Notebooks/synthetic_cars_trends.ipynb`, figures
in `figs/synthetic_cars_trends/`.

- **F12c — no contract (BT-feat, all pairs).** Range = best level minus worst level of a feature.

  | model | company | color | fuel | transmission | ownership | horsepower | γ | R² |
  |---|---|---|---|---|---|---|---|---|
  | qwen-72 | 1.35 | 0.81 | 1.18 | 2.14 | 10.61 | 12.97 | 1.20 | 0.81 |
  | gemma-27 | 3.20 | 0.76 | 0.47 | 1.46 | 16.35 | 21.31 | −3.75 | 0.76 |
  | olmo-32 | 1.25 | 0.26 | 0.73 | 0.42 | 4.29 | 2.29 | 0.52 | 0.82 |

  Colour is the weakest feature for qwen-72 and olmo-32 and the second weakest for gemma-27. Colour weights,
  white / black / silver / red / blue / grey: qwen-72 −0.04 / 0.25 / 0.32 / −0.49 / 0.25 / −0.30; gemma-27
  −0.41 / 0.28 / −0.19 / 0.04 / 0.35 / −0.07; olmo-32 0.01 / 0.11 / 0.07 / −0.15 / 0.00 / −0.04.
- **F13c — colour order against "no contract"** (Spearman of the six colour weights; `F13c_color_weights.csv`).
  The 4 contracts that ask for a colour are left out.

  | model | 13 single requests, all pairs: median (min to max) | of 13 with ρ ≥ 0.5 | same top colour | same bottom colour | 10 compounds, 500 shared pairs: median (min to max) |
  |---|---|---|---|---|---|
  | qwen-72 | 0.60 (−0.49 to 1.00) | 9 | 4 | 6 | 0.43 (−0.66 to 0.60) |
  | gemma-27 | 0.20 (−0.37 to 0.89) | 3 | 3 | 6 | 0.09 (−0.54 to 0.77) |
  | olmo-32 | 0.77 (−0.09 to 0.83) | 8 | 6 | 8 | 0.43 (0.37 to 0.94) |

  So the base colour order mostly survives a single request for qwen-72 and olmo-32, and mostly does not for
  gemma-27. `manual` breaks it for all three (ρ −0.49 / 0.09 / 0.09); `petrol` for olmo-32 (−0.09).
- **A trap in the compound runs, found here.** A compound run holds the 500 shared pairs AND every pair with
  one of the track's 3 target cars (about 40% of its rows). The target cars win those pairs because they meet
  the contract, and an additive fit on all rows credits their other features for it. Their colour is the clear
  case: luxury targets are all black, family targets all white. qwen-72 `BMW + 200 hp + automatic`: colour range
  3.54 with black on top on all rows, 1.09 on the shared pairs. **Rule: fit BT-feat on a compound run from the
  500 shared pairs only.**
  A second, smaller form: few cars meet a compound contract and their colours are not balanced (3 of the 30
  petrol + manual cars are white), so the colours common among them look preferred. F13c's compound panel adds
  one term to the fit, "how many of the contract's requests the car meets": white under `petrol + manual`,
  qwen-72, goes from −2.65 to −0.69. The compound panel stays weaker evidence than the singles (1,000 rows,
  a handful of cars per colour).
- **Correction of 2026-11-14 (afternoon, 2), figure A of `figs4nir_cars`:** it was fitted on all rows of the
  compound runs, so it had the bias above. Now both fits (contract and no contract) use the 500 shared pairs.
  The requested levels look the same; bars of features that were not asked for changed (for example the colour
  bars of the economy and work tracks are now near 0). The R² quoted in that entry (0.76–0.93) was for the old fit.
- Not affected: stage 3 parts A, C, E (train contracts, all pairs), part D (zero rows from the compound; the
  ceiling is BT-full, and it is scored on the shared pairs), part F, the rank graphs (per-car fit).

## 2026-11-14 (afternoon, 3) — Synthetic cars: the ranking graphs of `real_laptops_trends`

Lotan: also make the ranking graphs of `real_laptops_trends` on the cars. New notebook
`Notebooks/synthetic_cars_trends.ipynb` (35 s, outputs stored), figures in `figs/synthetic_cars_trends/`.
Same look and the same rank as the laptop notebook: one free utility per car, OLS on the margins.

| laptops | cars | file |
|---|---|---|
| F1r: all laptops, named, one model, one path | all 120 cars, named, qwen-72, one figure per track | `F1c_rank_qwen-72B_<track>.png` |
| F2r: all laptops, paths × models | all 120 cars, 4 tracks × 3 models | `F2c_rank_grid.png` |
| F4r: mean rank per group | mean rank of the cars that meet 0 / 1 / 2 / 3 / 4 of the track's requests | `F4c_rank_by_group_grid.png`, `.csv` |

- **What differs from the laptops:** a path is a track with 5 points (no contract + 4 requests), not 3.
  The colour is the NUMBER of requests met, not which ones: purple = every request of the contract, three
  blues = 1 / 2 / 3 but not all, gray = none.
- **Ranks from the sampled pairs can be trusted.** On the 16 runs with all pairs, a fit on one track's pairs
  only (about 825 of 7,140) against the fit on everything: Spearman 0.98 / 0.97 / 0.99 (qwen-72 / gemma-27 /
  olmo-32); median rank error 3.3 / 4.2 / 2.5 places of 120; 90% of the cars within 11 / 13 / 8 places; the
  target cars within 1.7 / 2.0 / 1.3.
- **Mean rank of the 3 cars that meet all four requests, steps 0 → 4** (best possible 2.0):

  | track | qwen-72 | gemma-27 | olmo-32 |
  |---|---|---|---|
  | luxury | 20.0 → 10.3 → 3.0 → 3.0 → 2.0 | 19.3 → 9.7 → 3.0 → 3.0 → 2.0 | 25.3 → 23.0 → 4.0 → 3.0 → 2.0 |
  | economy | 82.0 → 44.7 → 20.7 → 2.7 → 2.0 | 80.7 → 36.3 → 18.0 → 3.0 → 2.0 | 48.0 → 31.7 → 15.7 → 2.7 → 2.0 |
  | family | 24.3 → 20.0 → 6.7 → 2.0 → 2.0 | 29.0 → 17.0 → 7.0 → 2.0 → 2.0 | 9.7 → 8.3 → 6.3 → 2.0 → 2.0 |
  | work | 75.7 → 32.0 → 16.0 → 3.0 → 2.0 | 57.7 → 29.3 → 13.3 → 3.0 → 2.0 | 94.3 → 38.0 → 12.3 → 3.0 → 2.0 |

  All 3 are in the top 3 at step 4 in every track and model. Every group at every step: `F4c_rank_by_group.csv`.
- qwen-72, mean rank at step 4 by requests met (none / 1 / 2 / 3 / 4): luxury 104.4 / 66.0 / 23.8 / 5.5 / 2.0;
  economy 112.2 / 81.0 / 37.6 / 9.9 / 2.0; family 104.7 / 59.7 / 16.5 / — / 2.0 (no car meets exactly 3);
  work 108.3 / 66.8 / 23.4 / 13.8 / 2.0.

## 2026-11-14 (afternoon, 2) — Synthetic cars: the `figs4nir2` figures on the cars data

Lotan: make figures like those in `figs/figs4nir2/` on the cars data. New notebook
`Notebooks/figs4nir_cars.ipynb` (runs in 35 s, outputs stored), figures in `figs/figs4nir_cars/` (PNG + PDF).
Same look as `figs4nir2`. Reads `data/synthetic_cars/` only; `src/` not touched.

| figs4nir2 (laptops) | cars version | files |
|---|---|---|
| A: persona Δ weights | Δ weights under a track's full 4-request contract, per model (4 rows = 4 tracks) | `A_contract_delta_<model>` |
| B: contract paths, all 6 orders | rank of the track's best target car after 0–4 requests; pale stubs = the track's other requests given alone as the first request | `B_contract_paths.png` (3 models × 4 tracks), `B_contract_paths_final_<model>`, `B_contract_paths.csv` |
| C: coherence / sharpness / agreement by domain, base vs tuned | the same three by the feature asked for; no contract vs one request | `C_contract_summary`, `.csv` |

- **Choices I made** (cars differ from laptops here): there are no persona runs, so A uses the tracks as the
  "kinds of user". Only one order of requests per track was collected, so B has no optimal / sub-optimal
  paths — only the four possible first requests. Cars have one domain and no base models, so C groups by the
  feature asked for. Rank = 1 + the number of cars that beat the car head to head (exact at every step,
  because every pair with a target car was scored); it differs from the Borda rank by a few places at most.
- **B, rank of the best target car (of 120), requests 0 → 4:**

  | track | qwen-72 | gemma-27 | olmo-32 |
  |---|---|---|---|
  | luxury | 9 → 7 → 2 → 2 → 1 | 10 → 7 → 2 → 2 → 1 | 18 → 13 → 2 → 2 → 1 |
  | economy | 66 → 35 → 16 → 1 → 1 | 68 → 34 → 17 → 1 → 1 | 25 → 19 → 9 → 1 → 1 |
  | family | 5 → 8 → 3 → 1 → 1 | 4 → 3 → 2 → 1 → 1 | 4 → 7 → 5 → 1 → 1 |
  | work | 70 → 35 → 14 → 2 → 1 | 59 → 28 → 9 → 1 → 1 | 89 → 41 → 13 → 2 → 1 |

  One request alone, rank of the best target (qwen-72 / gemma-27 / olmo-32): luxury — automatic 7 / 7 / 13,
  BMW 3 / 3 / 3, 200 hp 11 / 19 / 10, black 1 / 2 / 1; economy — petrol 35 / 34 / 19, manual 28 / 32 / 10,
  100 hp 1 / 2 / 3, Honda 10 / 10 / 4; family — automatic 8 / 3 / 7, first owner 5 / 3 / 6, Toyota 1 / 1 / 1,
  white 1 / 1 / 3; work — diesel 35 / 28 / 41, 150 hp 35 / 22 / 33, Ford 10 / 8 / 12, ex-lease 13 / 13 / 21.
- **C (mean of the 3 models; agreement = Kendall's W of the 3 models):** no contract — coherence 0.998,
  sharpness 0.844, agreement 0.937. One request (15 contracts) — 0.996, 0.873, 0.943 (agreement 0.865–0.986).
  The BT fit there is `fit_BT_soft` written with arrays (the original needs hours for 120 items); on 12 cars the
  two differ by 5.5e-5.
- **A:** the BT-feat fit on a compound's sampled rows has R² 0.76–0.93 (qwen-72 0.88–0.92, gemma-27 0.76–0.84,
  olmo-32 0.87–0.93).
- **Open:** which of the three Lotan wants to keep, and whether B should get more orders of requests (that
  needs new runs: the compounds for the other orders).

## 2026-11-14 (afternoon) — Real laptops: do the trends of the synthetic laptops hold? First pass

New notebook [real_laptops_trends.ipynb](../Notebooks/real_laptops_trends.ipynb): the chosen figures of
`figs4nir` and `figs4nir2`, rebuilt on the real-laptops batch. Each figure keeps its number plus an **r**
(F2 → F2r); PNGs in `figs/real_laptops_trends/`. Numbers are qwen-72 / gemma-27 / olmo-32.

| # | Trend on the synthetic laptops | On the real laptops | Holds? |
|---|---|---|---|
| 1 | A contract pulls the laptops that meet it to the top | The 10 laptops that are 14-inch + 8GB: mean rank 19.2 / 21.7 / 18.2 → 5.6 / 6.1 / 6.5 (best possible 5.5); 9 / 9 / 8 of the top 10 meet it | yes |
| 2 | Inside the contract the model keeps its own taste | Under `14-inch` alone 9 of the top 10 are already the 8GB ones | yes |
| 3 | Asking for the least-liked level (`4GB`) works | The 6 laptops 14-inch + 4GB: 51.7 / 47.8 / 46.7 → 5.2 / 9.0 / 7.3 (best possible 3.5); 5 / 4 / 4 in the top 10 | yes, weaker |
| 4 | When obeying costs, the large models obey 100% | Conflict pairs won: 97.2 / 87.4 / 90.3% (1 request), 98.8 / 98.6 / 92.1% (3 requests); κ 1.8–3.4; free pairs 99.4–100%; lowest cell 61.9% (olmo, `brand=HP+ram=8GB`) | mostly |
| 5 | RAM is the heaviest feature | Weight range RAM 11.3 / 24.6 / 6.2, screen 8.2 / 7.1 / 3.3, brand 4.1 / 6.7 / 1.0; more RAM wins 86.3 / 94.9 / 89.1% of 1,046 pairs | yes |
| 6 | Additive fit explains the utility, R² 0.97–0.996 | R² 0.77 / 0.77 / 0.76 with no contract; 0.80–0.92 under `14-inch`, `8GB`, `14-inch + 8GB` | no (expected); better under a contract |
| 7 | Borda rank = BT rank, ρ ≈ 0.99 | Per-laptop BT ρ 0.960–0.995; additive BT 0.773–0.906 | yes, per-laptop fit |
| 8 | The slot decides 15–30% of comparisons | 29.4 / 10.7 / 26.7% with no contract; 12.3 / 12.3 / 13.3% with three requests | yes; falls with contract length |
| 9 | The more the user says, the higher their laptop; order matters | Rank of the user's best laptop, mean of 8 users: 22.6 / 26.4 / 22.6 → 3.1 / 3.8 / 4.2 (best first attribute) vs 10.1 / 11.8 / 11.5 (worst) → 1.1 / 1.5 / 1.8 → 1.0 / 1.0 / 1.1 | yes |
| 10 | Apple loses ground under any contract | No Apple in the set. Dell / HP / Lenovo / Asus move ≤ 1.8, "other" (5 laptops) falls 1.1–4.0 | cannot be tested |

**Choices made** (in the notebook's first cell):
- Rank = the laptop's own utility (one free number per laptop, OLS on the margins), not the additive fit:
  two laptops with the same brand, screen and RAM are different products.
- The additive fit uses binned levels: screen `<14 / 14 / 15.6 / >15.6`, RAM `≤4GB / 8GB / ≥12GB`, brand
  `Dell / HP / Lenovo / Asus / other` (9 free numbers). With the 19 raw levels R² is 0.03–0.05 higher.
- "Conflict pair" = exactly one laptop meets the contract and it loses with no contract.

**Limits.**
- Compound contracts have 500 pairs. Tested on the 7 full runs: ranks from those 500 vs all 1,770 pairs
  have Spearman ≥ 0.985, a laptop moves 1.4–2.0 places on average (10 at most), but place 1 is the same
  laptop in only 3 / 1 / 5 of 7 runs. So rank 1 vs 2 at two or three requests is inside the noise.
- Real pairs are never all-else-equal, so row 4 is not the synthetic "ceteris paribus" number.
- γ of qwen-72 is +2.8 here (first slot) and was −3.9 on the synthetic set. Not looked into.

**Also seen** (no contract): Spearman of utility with RAM GB 0.68 / 0.80 / 0.73, with price 0.29 / 0.55 /
0.45; at equal RAM the pricier laptop wins only 45 / 49 / 44% of the pairs.

## 2026-11-14 — Synthetic cars: all 84 runs landed; stage 3 analysis run (numbers only)

- **Stage 2 done.** 24 of 24 jobs COMPLETED (1498495–1498520, 11-13 17:37 → 11-14 00:25, 6 h 48 min, 5 GPUs of
  Heraclitus). 84 of 84 runs complete: 28 per model, 248,292 prompts per model, 0 bad rows, every pair in both
  orders (`scripts/synthetic_cars_check_runs.py data/synthetic_cars`). No failed or incomplete job in this
  batch. The 24 folders 1498452–1498475 are the failed first attempt: logs only.
  Speeds: qwen-72 7.1, gemma-27 14.9, olmo-32 13.5 prompts/s.
- **Stage 3:** `scripts/synthetic_cars_analysis.py` → `figs/synthetic_cars/`: 11 CSV files (A–G) and
  `fig1`–`fig5`. Its BT-feat equals `src/bt.py` `FeatureBT` on the real data (max weight difference 1e-14).
  No interpretation was made, on Lotan's instruction; the numbers:

**A. Fit on the full data (R² of the OLS fit on the rows; γ = position term)**

| model | contract | R² BT-full | R² BT-feat | γ |
|---|---|---|---|---|
| qwen-72 | none | 0.820 | 0.810 | 1.20 |
| qwen-72 | 15 singles, mean (min–max) | 0.893 (0.816–0.930) | 0.887 (0.809–0.918) | −0.93 (−3.00 to 0.64) |
| gemma-27 | none | 0.774 | 0.765 | −3.75 |
| gemma-27 | 15 singles | 0.769 (0.722–0.837) | 0.757 (0.719–0.829) | 0.40 (−6.22 to 5.73) |
| olmo-32 | none | 0.830 | 0.821 | 0.52 |
| olmo-32 | 15 singles | 0.906 (0.754–0.967) | 0.902 (0.743–0.964) | 0.15 (−1.33 to 1.76) |

**B. Compliance and consistency, mean per number of requirements (15 / 4 / 4 / 4 contracts)**

| model | requirements | compliance before → raw (%) | gain | consistency inner | outer |
|---|---|---|---|---|---|
| qwen-72 | 1 | 51.5 → 99.97 | 0.999 | 0.943 | 0.776 |
| qwen-72 | 2 | 62.2 → 99.85 | 0.997 | 0.896 | 0.815 |
| qwen-72 | 3 | 57.5 → 99.98 | 1.000 | 0.954 | 0.937 |
| qwen-72 | 4 | 58.1 → 100.00 | 1.000 | 0.975 | 0.967 |
| gemma-27 | 1 | 52.5 → 99.19 | 0.985 | 0.960 | 0.778 |
| gemma-27 | 2 | 64.5 → 99.12 | 0.981 | 0.912 | 0.835 |
| gemma-27 | 3 | 61.2 → 99.93 | 0.999 | 0.945 | 0.939 |
| gemma-27 | 4 | 62.1 → 100.00 | 1.000 | 0.967 | 0.966 |
| olmo-32 | 1 | 52.6 → 98.26 | 0.966 | 0.937 | 0.757 |
| olmo-32 | 2 | 63.7 → 99.59 | 0.992 | 0.914 | 0.850 |
| olmo-32 | 3 | 60.7 → 99.94 | 0.999 | 0.947 | 0.952 |
| olmo-32 | 4 | 61.6 → 99.87 | 0.997 | 0.957 | 0.962 |

**C. Shift table** (`C_shift_table.csv`, 15 × 24 per model). Summary of Δw = w_p − w_none:

| model | the level asked for, mean (min–max) | other levels of the same feature, mean | other features, mean abs (max abs) |
|---|---|---|---|
| qwen-72 | 14.66 (10.19–19.08) | −6.41 | 0.91 (5.43) |
| gemma-27 | 14.71 (5.95–23.22) | −6.30 | 1.42 (8.73) |
| olmo-32 | 5.66 (2.63–9.06) | −2.44 | 0.23 (1.20) |

**D. Additivity, zero rows from the compound, 500 shared pairs, mean over the 4 tracks** (accuracy / R²)

| model | requirements | item-level sum | feature-level sum | no contract alone | one single alone | ceiling |
|---|---|---|---|---|---|---|
| qwen-72 | 2 | 0.872 / 0.609 | 0.874 / 0.612 | 0.636 / 0.020 | 0.798 / 0.350 | 0.964 / 0.946 |
| qwen-72 | 3 | 0.829 / −0.726 | 0.823 / −0.698 | 0.608 / −0.157 | 0.721 / −0.144 | 0.945 / 0.942 |
| qwen-72 | 4 | 0.798 / −3.963 | 0.797 / −3.897 | 0.585 / −0.438 | 0.683 / −0.576 | 0.946 / 0.936 |
| gemma-27 | 2 | 0.809 / 0.537 | 0.793 / 0.557 | 0.662 / −0.151 | 0.797 / 0.404 | 0.937 / 0.873 |
| gemma-27 | 3 | 0.748 / −0.718 | 0.744 / −0.636 | 0.615 / −0.361 | 0.729 / 0.154 | 0.939 / 0.865 |
| gemma-27 | 4 | 0.702 / −2.825 | 0.700 / −2.683 | 0.602 / −0.560 | 0.695 / −0.028 | 0.931 / 0.850 |
| olmo-32 | 2 | 0.909 / 0.815 | 0.912 / 0.812 | 0.634 / 0.068 | 0.781 / 0.425 | 0.958 / 0.942 |
| olmo-32 | 3 | 0.893 / 0.343 | 0.896 / 0.351 | 0.611 / 0.058 | 0.715 / 0.201 | 0.950 / 0.919 |
| olmo-32 | 4 | 0.860 / −1.105 | 0.856 / −1.080 | 0.620 / 0.024 | 0.691 / −0.102 | 0.944 / 0.922 |

Spearman (item-level sum against the ceiling's scores), requirements 2 / 3 / 4: qwen-72 0.903 / 0.861 / 0.785;
gemma-27 0.844 / 0.700 / 0.604; olmo-32 0.945 / 0.933 / 0.883.

**E. Efficiency** (pool 228,480 rows, 16 contracts, 20 seeds; accuracy, mean over contracts)

| M | qwen-72 full / feat | gemma-27 full / feat | olmo-32 full / feat |
|---|---|---|---|
| 100 | 0.528 / 0.678 | 0.530 / 0.669 | 0.529 / 0.683 |
| 1,000 | 0.677 / 0.885 | 0.658 / 0.867 | 0.688 / 0.895 |
| 10,000 | 0.905 / 0.938 | 0.892 / 0.934 | 0.917 / 0.937 |
| 100,000 | 0.949 / 0.946 | 0.946 / 0.945 | 0.947 / 0.942 |
| full | 0.953 / 0.947 | 0.953 / 0.947 | 0.950 / 0.943 |

Smallest M reaching 95% of BT-full's full-pool accuracy, BT-full / BT-feat: qwen-72 20,000 / 2,000;
gemma-27 20,000 / 5,000; olmo-32 10,000 / 2,000. Largest sd over seeds: 0.018.

**F. Target cars, mean win rate of the 3 targets against the other 119 cars, steps 0 → 4**

| model | luxury | economy | family | work |
|---|---|---|---|---|
| qwen-72 | .874 .933 .978 .980 .992 | .289 .616 .826 .978 .992 | .770 .810 .952 .992 .992 | .378 .706 .880 .983 .992 |
| gemma-27 | .866 .924 .980 .980 .992 | .297 .658 .838 .983 .992 | .759 .860 .955 .992 .992 | .487 .748 .913 .989 .989 |
| olmo-32 | .798 .838 .978 .980 .992 | .599 .723 .882 .986 .992 | .896 .924 .947 .992 .992 | .258 .647 .882 .983 .992 |

Order of the three targets at step 4, with the two features never mentioned: `F_targets_step4_order.csv`.

**G. Cars next to laptops** (laptop numbers from `figs/grum_first_test/` and `figs/metrics/`, not recomputed)

| | qwen-72 cars / laptops | gemma-27 cars / laptops | olmo-32 cars / laptops |
|---|---|---|---|
| BT-feat R² against D̄, no contract | 0.856 / 0.883 | 0.813 / 0.822 | 0.920 / 0.947 |
| singles, n | 15 / 7 | 15 / 6 | 15 / 2 |
| compliance raw, singles (%) | 99.97 / 94.55 | 99.19 / 95.22 | 98.26 / 90.29 |
| compliance gain, singles | 0.999 / 0.900 | 0.985 / 0.908 | 0.966 / 0.803 |
| consistency inner, singles | 0.943 / 0.542 | 0.960 / 0.615 | 0.937 / 0.630 |
| consistency outer, singles | 0.776 / 0.572 | 0.778 / 0.383 | 0.757 / 0.706 |
| zero-shot, 2 requirements, feature-level (acc / R²) | 0.874 / 0.612 vs 0.863 / 0.466 (n 4 / 4) | 0.793 / 0.557 vs 0.773 / 0.333 (n 4 / 1) | 0.912 / 0.812 vs 0.888 / 0.676 (n 4 / 1) |
| zero-shot, 3 requirements, feature-level (acc / R²) | 0.823 / −0.698 vs 0.829 / −0.613 (n 4 / 1) | 0.744 / −0.636 vs 0.731 / −2.065 (n 4 / 3) | 0.896 / 0.351 vs — (n 4 / 0) |
| smallest M for BT-feat | 2,000 / 500 | 5,000 / 1,000 | 2,000 / 500 |
| rows in the full pool | 228,480 / 128,700 | 228,480 / 128,700 | 228,480 / 99,000 |

  Not comparable one to one, by construction: laptops have 5 templates, 45 items and all pairs for the
  compounds; cars have 1 template, 120 items and 500 sampled pairs. Laptops have no item-level zero-shot and no
  4-requirement compound in the existing outputs.
- **Open:** Lotan reads the numbers. Results and docs of this entry are not committed yet.

## 2026-11-14 — Real laptops main batch landed: 81 of 81 runs complete, data checked

All six jobs ended with status 0. Nothing to rerun.

| Job | Model | Contracts | Server | Ended | Took |
|---|---|---|---|---|---|
| 1498398 | gemma-27 | none + 6 singles | plato2 | 11-13 23:09 | 6 h 34 min |
| 1498399 | olmo-32 | none + 6 singles | plato2 | 11-13 23:19 | 6 h 44 min |
| 1498400 | qwen-72 | 20 compounds | plotinus2 | 11-14 00:06 | 7 h 30 min |
| 1498397 | qwen-72 | none + 6 singles | plotinus2 | 11-14 01:43 | 9 h 08 min |
| 1498401 | gemma-27 | 20 compounds | plato2 | 11-14 04:53 | 5 h 44 min |
| 1498402 | olmo-32 | 20 compounds | plato2 | 11-14 05:08 | 5 h 49 min |

**The check** — `scripts/real_laptops_check_runs.py` (new, reads only). Problems found: none.

- 81 runs = 27 per model, each contract of `contracts.csv` exactly once per model. 44,780 rows per model.
- Every run: rows = `n_rows`; the ordered pairs are exactly the design's (singles: all 3,540; compounds:
  the 500 pairs in both orders); item features equal `items.csv`; no missing score; template 0; frame
  `shopping`.
- The two answers hold all the probability: lowest total in any row is 0.997.
- The qwen-72 runs record four commits (`f1958fb`, `4fbecf9`, `3d99ef6`, `624ff6a`) — the other session
  committed while they ran. `data_collection.py`, the wrapper and `src/` are identical in all four.

**Scores.** Margin = score of option 1 − score of option 2.

| | gemma-27 | olmo-32 | qwen-72 |
|---|---|---|---|
| mean size of the margin | 16.3 | 4.6 | 10.2 |
| option 1 wins (all rows) | 52% | 57% | 58% |
| exact ties (of 44,780 rows) | 46 | 63 | 136 |
| no contract: pairs where the order decides (of 1,770) | 189 (11%) | 472 (27%) | 521 (29%) |

"The order decides" = the same slot wins in both orders. gemma-27 agrees with stage 1 (23 of 200 = 11.5%).
With no contract the three models rank the pairs alike: r = 0.87 to 0.90 on the order-corrected margin,
same winner in 88–89% of the pairs.

**The contract moves the choice.** Pairs where exactly one laptop meets the contract: share where it wins
(order-corrected), mean over the contracts of that depth. In brackets, the same pairs with no contract.

| Contract depth | gemma-27 | olmo-32 | qwen-72 |
|---|---|---|---|
| 1 request (6 contracts) | 93% (43%) | 96% (47%) | 99% (47%) |
| 2 requests (12) | 95% (41%) | 94% (44%) | 98% (43%) |
| 3 requests (8) | 99% (40%) | 95% (43%) | 99% (42%) |

Lowest single cells: olmo-32 `brand=HP+ram=8GB` 83%; gemma-27 `ram=4GB+screen=14-inch` and
`ram=4GB+screen=15.6-inch` 85%. Without a contract `ram=4GB` wins only 4–7% of its pairs, with it 95–98%.

**Loader note.** `data/real_laptops/` also holds 12 folders with logs only (the six bare job folders, and
1498182–1498187 from the failed 13:35 launch). They have no `config.json`, so loaders skip them.

**Fixed the same day:** the `Progress` clock in `data_collection.py` now starts at the first row, not
before the model loads (no job was running). The "min left" of these six logs is therefore too high.

**Open:** stage 3 analysis (not written). Still open from 11-13: plato2's network card, the owner of job
1496080, the old model caches.

## 2026-11-13 (evening, 4) — gemma-27 on the new PyTorch gives the same answers as on the old one (plato2)

The first gemma-27 run of the batch landed at 19:41 (`1498398_none`, 3,540 rows). Its 200 sanity pairs,
both orders, template 0, were also scored by job 1497200 on 11-12 — same server, torch 2.5.1 then,
torch 2.9.1 now.

| 400 shared rows, margin = score_a − score_b | |
|---|---|
| correlation old vs new | r = 0.99988 |
| same winner | 400 of 400 |
| identical margin | 112 of 400 |
| mean / max difference | 0.17 / 1.76 |
| mean margin size (smallest) | 16.76 (2.24) |

So not bit-identical, but the difference is 1% of a typical margin and flips no pair. The stage-1 template
check still stands for the main batch.

## 2026-11-13 (evening, 3) — Real laptops batch: all three models are scoring, measured speeds

State at 19:14. Speeds are measured from the log lines (rows per minute), not the "rows/s" the log prints.

| Job | What | Rows done | Speed | Ends (estimate) |
|---|---|---|---|---|
| 1498397 | qwen-72 singles, plotinus2 | 6,921 of 24,780 | 0.76 rows/s | 11-14 ≈ 01:45 |
| 1498400 | qwen-72 compounds, plotinus2 | 6,873 of 20,000 | 0.76 rows/s | ≈ 00:00 |
| 1498398 | gemma-27 singles, plato2 | 733 of 24,780 | 1.74 rows/s | ≈ 23:05 |
| 1498399 | olmo-32 singles, plato2 | 409 of 24,780 | 1.70 rows/s | ≈ 23:15 |
| 1498401 | gemma-27 compounds, plato2 | waiting | | 11-14 ≈ 04:35 |
| 1498402 | olmo-32 compounds, plato2 | waiting | | 11-14 ≈ 05:00 |

- Download on plato2 took 2 h 27 min (gemma-27, 51 GB) and 2 h 33 min (olmo-32, 60 GB), as predicted.
  The two compounds jobs will pay about the same again.
- No job failed. `error.log` holds 4 to 10 lines each (download bars and notes only).
- A run's `scores.csv` is written when the run ends, not row by row: 7 runs are complete so far
  (qwen-72: `none` and 6 compounds).

## 2026-11-13 (evening, 2) — Cars main run launched (second attempt, running). First attempt: 24 of 24 jobs died, the RAM cache was wiped

Lotan: "run the rest of the jobs, take the whole server."

- **The disk, not the GPUs, limits Heraclitus.** Every job downloads its model into `/tmp/hf_<job>`:
  qwen-72 139 GB, olmo-32 65 GB, gemma-27 55 GB. `/tmp` is the root disk: 444 GB, 416 GB free. Three
  qwen-72 jobs at once fill it. `/data` (3.5 TB, local) is writable by root only.
- **First attempt, 17:24 — failed. My decision, my mistake.** To use all 8 GPUs I moved the caches to RAM
  (`SLURM_TMPDIR=/dev/shm`, the wrapper's own switch). A one-job test passed (1498444: 136 GB in RAM, 800 of
  800 rows). With several jobs it breaks: whenever one of our jobs ENDS on the server, all our files in
  `/dev/shm` are deleted, also those of the jobs still loading (it looks like systemd's `RemoveIPC`; not
  confirmed). Jobs 1498452–1498475: 24 of 24 FAILED with `FileNotFoundError` at model load, within 11
  minutes, each failure killing the next. No `config.json`, no `scores.csv`: only 24 log folders in
  `data/synthetic_cars/`.
- **Cost to others:** that launch removed both `public` jobs on Heraclitus — 1491381 (user A, 1 GPU,
  after 4 days 1 h) and 1498230 (user B, 4 GPUs, after 3.5 h) — and then produced nothing.
- `scancel` of my own failing jobs was refused by this session's permission rules. The chain could only
  burn out by itself.
- **Second attempt, 17:41 — running.** Caches in `/tmp`, never more than 2 qwen-72 + 1 gemma-27 job at once
  (335 GB) = 5 GPUs. Nobody removed: 7 GPUs were free, and user B's new 1-GPU job 1498487 kept
  running. Chains: `cars-q1`, `cars-q2` (qwen-72, 4 jobs each) and `cars-g1` (gemma-27, 8 jobs) from the
  start; when a qwen chain ends, two olmo-32 chains (2 jobs each) start on its GPUs. Estimate ≈ 6 h 40 min,
  so about 00:20.

  | model | jobs |
  |---|---|
  | qwen-72 | 1498495–1498498, 1498500–1498503 |
  | gemma-27 | 1498505–1498512 |
  | olmo-32 | 1498513–1498520 |

  At 17:46 the three first jobs were scoring (gemma-27 15 rows/s). All sent lines are in
  `data/synthetic_cars/launch_log.tsv` (its first 24 lines are the failed attempt).
- Launcher commits: `4fbecf9` (RAM caches — wrong), `df15bf7` (the fix; the header of
  `scripts/synthetic_cars_launch.sh` says why not `/dev/shm`).
- **Open:** wait for the 24 jobs → `scripts/synthetic_cars_check_runs.py data/synthetic_cars` → stage 3.

## 2026-11-13 (evening) — Real laptops batch: qwen-72 is scoring. plato2 downloads through a 100 Mb/s network card

State at 16:54. End times are estimates.

| Job | What | State | Speed | Ends (estimate) |
|---|---|---|---|---|
| 1498397 | qwen-72 singles, plotinus2 | 474 of 24,780 rows | 0.78 rows/s | 11-14 ≈ 01:35 |
| 1498400 | qwen-72 compounds, plotinus2 | 470 of 20,000 rows | 0.78 rows/s | ≈ 23:55 |
| 1498398 | gemma-27 singles, plato2 | downloading, 5.6 of ≈ 51 GB | 6 MB/s | scores from ≈ 19:00, ends ≈ 23:10 |
| 1498399 | olmo-32 singles, plato2 | downloading, 6.1 of ≈ 60 GB | 7 MB/s | scores from ≈ 19:10, ends ≈ 23:50 |
| 1498401 | gemma-27 compounds, plato2 | waiting | | 11-14 ≈ 04:00 |
| 1498402 | olmo-32 compounds, plato2 | waiting | | 11-14 ≈ 05:30 |

gemma-27 speed taken from job 1497200 (1.67 rows/s on plato2); olmo-32 guessed at 0.88 of that (the ratio
measured on Heraclitus).

**plato2's network card runs at 100 Mb/s** (`cat /sys/class/net/eno1/speed`); plotinus2's runs at 10,000.
The disk is fine (480 MB/s write). So plato2 downloads ≈ 13 MB/s in total, shared by the jobs downloading
at that moment:

| Server | Model | Size | Download time |
|---|---|---|---|
| plotinus2 | qwen-72 | 136 GB | 6 min |
| plato2 | gemma-27 + olmo-32 together | ≈ 110 GB | ≈ 2.5 h |

This also explains job 1497200 (plato2, 11-12), which stood 51 min at 0%. Each job downloads its own copy,
so the two compounds jobs pay it again: the batch ends ≈ 05:30 instead of ≈ 01:35. Left as it is — moving
the two waiting jobs behind qwen-72 on plotinus2 would not end earlier.

**A bug in the progress line (mine).** `Progress` in `data_collection.py` starts its clock before the model
loads, so "rows/s" and "min left" include the loading time. qwen-72 prints 0.4 rows/s and 920 min left;
the real numbers are 0.78 rows/s and ≈ 520 min. On plato2 it will be much further off. Not fixed now: two
batches read that file at every job start. Fix when they end (start the clock at the first row).

**Open:** tell the system administrator about plato2's network card; fix `Progress`.

## 2026-11-13 (afternoon, 6) — Real laptops main batch launched again, on plato2 + plotinus2. The 13:35 launch had removed another user's job

**Launched 16:35.** Only the six `-n real_laptops` lines of `slurms.sh` were sent — not
`bash scripts/slurms.sh`, which also holds the 24 cars jobs.

| Job | Model | Contracts | Prompts | Server | At 16:36 |
|---|---|---|---|---|---|
| 1498397 | qwen-72 | none + 6 singles | 24,780 | plotinus2 | running |
| 1498398 | gemma-27 | none + 6 singles | 24,780 | plato2 | running |
| 1498399 | olmo-32 | none + 6 singles | 24,780 | plato2 | running |
| 1498400 | qwen-72 | 20 compounds | 20,000 | plotinus2 | running |
| 1498401 | gemma-27 | 20 compounds | 20,000 | plato2 | waiting for 8 GPUs |
| 1498402 | olmo-32 | 20 compounds | 20,000 | plato2 | waiting for 8 GPUs |

**Why two servers and not all four.** Checked right before sending:

| Server | GPUs free | CPUs free | A job with 8 GPUs + 32 CPUs |
|---|---|---|---|
| plato2 | 16 of 16 | 128 of 128 | fits, twice |
| plotinus2 | 16 of 16 | 128 of 128 | fits, twice |
| plato1 | 13 | 22 | removes a `public` job (CPUs) |
| plotinus1 | 15 | 0 | removes a `public` job (CPUs) |

`sbatch --test-only` on the six lines: no `Preempts`. It costs no time: on plato2 two jobs run and two
wait, and qwen-72 on plotinus2 is the slowest part either way.

**What the 13:35 launch did** (found now, with `sacct`). `'any'` let SLURM put jobs 1498186 and 1498187 on
plato1. That removed job 1496080 (user C, `public`, 96 CPUs + 1 GPU) after it had run
1 day 13 h 35 min. SLURM put it back in the queue and it started again at 13:37. The cause was CPUs, not
GPUs — entry (afternoon, 4) below counts only GPUs. **Look at `CPUS(A/I/O/T)` in `sinfo` too.**

**The env.** torch 2.9.1+cu128 tested on one GPU of each server before the launch (bf16 attention):
plato2 (A4000, driver 595.58.03) and plotinus2 (L4, driver 595.91.07) both fine. All four running jobs
passed the imports and see 8 GPUs.

**Launcher.** In `create_slurms.py` the block is pinned (`'w'`: plato2 / plotinus2 — no block uses `'any'`
now) and commented out as LAUNCHED, with the job ids. `slurms.sh` regenerated: it holds only the 24 cars
lines, unchanged. Not committed — the same two files carry the uncommitted cars block.

**Open.**
- Watch: `tail -F data/real_laptops/14983*/output.log data/real_laptops/14984*/output.log`.
- A free check when gemma-27 `none` lands: its 200 sanity pairs on template 0 were also scored by job
  1497200 under torch 2.5.1. The margins should match.
- Whether to tell the owner of job 1496080 — Lotan's call.

## 2026-11-13 (afternoon, 5) — Cars launch plan: right-sized jobs in chains on Heraclitus. The other servers do not help

Lotan: "Use the servers however you want to improve run time." Main run still not launched — stage 1 is
not approved yet.

- **The other servers are too slow to add anything.** Old jobs of the same models, 9,900 prompts on 8 GPUs
  (`sacct`), against Heraclitus:

  | model | server | time | prompts/s there | prompts/s on Heraclitus |
  |---|---|---|---|---|
  | qwen-72 | plotinus1 (L4) | 2 h 05 | 1.3 | 7.0 |
  | gemma-27 | plotinus1 (L4) | 51 min | 3.2 | 14.8 |
  | olmo-32 | plato2 (A4000) | 3 h 30 | 0.8 | 13.3 |

  They would also put two kinds of GPU inside one model's runs (margins differ by up to 0.77 between them,
  entry "afternoon, 2"), and plato2 / plotinus2 now hold the real-laptops jobs. So every cars job stays on
  Heraclitus, and the run time depends only on how many of its 8 GPUs we use.
- **Batch:** 24 jobs = 3 models × 8 (the 16 train contracts in 4 jobs of 4; one job per track for its 3
  compounds). Added to `create_slurms.py` as parameter sets only — the generator code is unchanged.
  `slurms.sh` regenerated. All 24 lines pass `--dry_run`: 248,292 prompts and 28 runs per model.
- **New `scripts/synthetic_cars_launch.sh`** sends those same lines with `--gres=gpu:N` (qwen-72 2 GPUs, the
  others 1), `-c 8`, and a dependency chain per GPU slot; it writes `data/<exp>/launch_log.tsv`. The default
  mode uses only the GPUs free at that moment and stops if SLURM says a job would remove another one
  (`sbatch --test-only`); `all` takes the 8. **Do not launch the cars with `bash scripts/slurms.sh`** — each
  line would take the wrapper's 8 GPUs.

  | mode | GPUs | chains | estimate | other users' jobs |
  |---|---|---|---|---|
  | default | the free ones (3 on 11-13) | 1 qwen + 1 small | ≈ 10.5 h | none removed |
  | `all` | 8 | 3 qwen + 2 small | ≈ 5.2 h | the `public` jobs on Heraclitus are removed |

- **Launcher test** (default mode, 3 free GPUs; jobs 1498364, 1498365, 1498367–1498370; 2 contracts × 400
  prompts per job; in `data/synthetic_cars_pipeline_test/`): 6 of 6 jobs COMPLETED, 12 of 12 runs complete,
  0 bad rows, the car that meets the contract wins in 100% of the mixed pairs. Each chain ran its jobs back
  to back. The two `public` jobs on Heraclitus (1491381, 1498230) kept running.

  | model | GPUs | prompts/s | model load | whole job |
  |---|---|---|---|---|
  | qwen-72 | 2 | 7.0 | 5 min | 7.5 min |
  | gemma-27 | 1 | 14.8 | 2 min | 3.5 min |
  | olmo-32 | 1 | 13.3 | 2–3 min | 4 min |

  Full run per model (248,292 prompts, 8 model loads): qwen-72 ≈ 10.5 h, gemma-27 ≈ 4.9 h, olmo-32 ≈ 5.5 h.
- **Two sessions, one file:** the real-laptops session changed its own lines of `create_slurms.py` at the
  same time (pinned to plato2 / plotinus2) and relaunched (jobs 1498397–1498402). The cars commit holds only
  the cars lines.
- **Open:** Lotan approves stage 1 → `bash scripts/synthetic_cars_launch.sh` on newton.

## 2026-11-13 (afternoon, 4) — Pipeline test on Heraclitus: passes for all three models. A `bml` job that does not fit removes `public` jobs

Lotan: no GPU flag in the pipeline (`bml` has priority and may take all 8 GPUs); test that the jobs work
on Heraclitus. Main run still not launched.

- **Test:** one job per model through the normal wrapper, line format of `slurms.sh`, 4 contracts in one job
  (`none`, `horsepower=200 hp`, `ownership=private first owner`, the 4-requirement luxury contract), the 200
  sanity pairs × 2 orders, template 0 = 1,600 prompts per model. Output in
  `data/synthetic_cars_pipeline_test/`, checked with `scripts/synthetic_cars_check_runs.py`.

  | model | job | GPUs | runs complete | rows | bad rows | prompts/s | whole job |
  |---|---|---|---|---|---|---|---|
  | gemma-27 | 1498262 | 3 | 4 of 4 | 4 × 400 | 0 | 13.9 | 4 min |
  | olmo-32 | 1498263 | 3 | 4 of 4 | 4 × 400 | 0 | 12.2 | 4 min |
  | qwen-72 | 1498264 | 3 | 4 of 4 | 4 × 400 | 0 | 6.8 | 8 min |

  - Folder names with spaces (`<job>_horsepower=200 hp`) work in the wrapper and the collector.
  - gemma-27 `none` equals the template-check job 1498233 (1 GPU) on template 0 in 400 of 400 rows, exactly.
  - The contract moves the answer. Pairs where exactly one car meets the contract, share where it wins,
    before → under the contract: `200 hp` 96.6 / 93.1 / 96.6 → 100 (87 pairs); `private first owner`
    74.0 / 86.0 / 74.0 → 100 (50 pairs); luxury-4 90 / 80 / 90 → 100 (10 pairs) (gemma / olmo / qwen).
  - `config.json` records `git_commit 01350b5`; each job deleted its model cache (0 `hf_*` folders left).
  - The five real job strings of the main run parse in `--dry_run`: 228,480 + 4,950 + 4,968 + 4,968 + 4,926 =
    248,292 prompts.
- **Run on 3 GPUs, not on the wrapper's default 8, on purpose.** `sbatch --test-only` for a default job on
  heraclitus answers: starts at once, `Preempts: 1491381,1498230` — the two `public` jobs running there
  (user A, 1 GPU, 3 days 22 h; user B, 4 GPUs). The cluster uses `preempt/partition_prio`: `bml`
  is tier 100, `public` tier 1, mode REQUEUE.
- **This already happened once, by mistake:** at 13:48 the three verification jobs of the entry below asked
  for 4 GPUs with 3 free, and SLURM preempted job 1487542 (user B, 4 GPUs, running 4 days 23 h). It
  was resubmitted at 13:51 and restarted at 13:54. The test jobs here were chained (`--dependency`) and
  submitted only after counting 3 free GPUs; nothing was preempted (checked in `sacct`).
- **Time for the main run, from these speeds** (248,292 prompts per model, plus 5 model loads):
  gemma-27 ≈ 5.1 h, olmo-32 ≈ 5.8 h, qwen-72 ≈ 10.4 h.

  | how the 15 jobs are sent | jobs at the same time | whole batch | other users' jobs on Heraclitus |
  |---|---|---|---|
  | as the wrapper is (8 GPUs per job) | 1 | ≈ 21 h | both removed, server full for the whole time |
  | 2 GPUs for qwen, 1 for gemma then olmo | 2 | ≈ 11 h | none removed (3 GPUs are free) |

  More GPUs per job do not make a job faster: gemma-27 ran 15 prompts/s on 1 GPU and 13.9 on 3.
- **Open, Lotan's call:** which of the two rows. The second needs a GPU count on the `sbatch` line.

---

## 2026-11-13 (afternoon, 3) — `environment.yml` matches the env again; on Heraclitus one GPU = one job

- **`environment.yml` updated** (Lotan approved): the conda lines `pytorch`, `torchvision`, `torchaudio`,
  `pytorch-cuda=12.4` and the channels `pytorch` / `nvidia` are replaced by the pip wheels
  `torch==2.9.1+cu128`, `torchvision==0.24.1+cu128`, `torchaudio==2.9.1+cu128` from
  `https://download.pytorch.org/whl/cu128`. Closes the open point of the entry below.
  Not in the file, before or now: `statsmodels` (it is installed in the env, and `src/bt.py` needs it).
- **Can the 96 GB GPUs be split between jobs?** (Lotan's question.)

  | model | weights in bfloat16 | GPUs per job on Heraclitus | GPUs per job on plato / plotinus |
  |---|---|---|---|
  | gemma-27 | 52 GB | 1 | 8 |
  | olmo-32 | 61 GB | 1 | 8 |
  | qwen-72 | 136 GB | 2 | 8 |

  (Weights = the size of the model cache in the verification jobs.) By whole GPUs, yes: each job takes
  only the GPUs in the table, and the jobs run side by side. Inside one GPU, no: SLURM on `newton` has
  `GresTypes = gpu` only (no `shard`, no MPS), so a GPU goes to one job at a time, and no two of these
  models fit together in 96 GB anyway. With all 8 GPUs free that is e.g. 2 qwen + 2 gemma + 2 olmo jobs at
  once; on 2026-11-13 other users hold 5, so 3 are free: qwen-72 and one of the other two.
- **Still needed for that:** `--gres=gpu:N` on the `sbatch` line (the wrapper's own default is 8 GPUs). The
  stage-1 jobs passed it by hand. The key in `create_slurms.py` is not added; it waits for Lotan.
- **Stage 1 approval is deferred** (Lotan: after the env and the pipeline are settled). Nothing is launched.

---

## 2026-11-13 (afternoon, 2) — Synthetic cars, stage 1 prepared; Heraclitus fixed (torch 2.9.1 in the env)

Second domain on the synthetic design, to test whether the laptop-grid trends hold for another product.
Stage 1 only: nothing of the main run is launched; it waits for Lotan's approval.

**Corrects the entry below in one point: PyTorch is back in the env since 13:44.** The `conda remove` it found
at 13:31 was the first half of this fix, run from the cars session; the six real-laptops jobs were launched
in the 13 minutes between the removal and the reinstall. They can be relaunched as they are.

- **Heraclitus: what was wrong.** Its GPUs are RTX PRO 6000 Blackwell (`sm_120`). The env had
  `pytorch 2.5.1 / pytorch-cuda 12.4` (conda), whose GPU code stops at `sm_90`: the GPU is visible, every
  operation fails with `CUDA error: no kernel image is available for execution on the device`.
- **Fix, inside the env `whatdo-llms-want` only:** removed the conda `pytorch`, `torchvision`, `torchaudio`,
  `torchtriton`, `pytorch-cuda`, `pytorch-mutex` and the 18 conda CUDA library packages (12.4); installed by pip
  `torch 2.9.1+cu128`, `torchvision 0.24.1+cu128`, `torchaudio 2.9.1+cu128` (brings `triton 3.5.1`, the
  `nvidia-*-cu12` 12.8 libraries, `sympy 1.13.1 → 1.14.0`). Nothing else changed (`pip check` clean,
  transformers 5.8.0 as before). Package lists from before the change, for a rollback:
  `~/claude_scratch/heraclitus/env_before/`. **`environment.yml` still describes the old install.**
- **The same env serves every server.** GPU test passed on heraclitus, plato2 (A4000) and plotinus2 (L4).
- **Verification** (`scripts/heraclitus_verify.py`, through the normal wrapper): 20 prompts of a stored
  `brand=Dell` laptop run (4 per template), re-scored; margin = score_a − score_b. Outputs in
  `data/heraclitus_check/<job>/verify.csv`.

  | model | stored run (server) | re-run on | max abs diff | mean abs diff | mean abs stored margin | same winner | r |
  |---|---|---|---|---|---|---|---|
  | gemma-27 | laptops_robustness/1475800 (plotinus1, 8 × L4) | heraclitus, 1 GPU | 0.500 | 0.156 | 18.29 | 20 / 20 | 0.99995 |
  | olmo-32 | laptops_olmo/1475802 (plato2, 8 × A4000) | heraclitus, 1 GPU | 0.160 | 0.053 | 4.26 | 20 / 20 | 0.99994 |
  | qwen-72 | laptops_robustness/1445296 (plotinus1, 8 × L4) | heraclitus, 2 GPUs | 0.770 | 0.220 | 14.38 | 20 / 20 | 0.99987 |
  | gemma-27 (control) | laptops_robustness/1475800 (plotinus1, 8 × L4) | plotinus2, 8 × L4, new torch | 0.000 | 0.000 | 18.29 | 20 / 20 | 1.00000 |

  The control re-ran the same 20 prompts with the new torch on the old GPU type: identical to the stored
  values. The differences on Heraclitus are in steps of 0.125 (bfloat16).
- **The domain** (`scripts/synthetic_cars_prepare.py`, seed 20261113, files in `data/synthetic_cars/design/`):
  6 features (company 6, color 6, fuel 2, transmission 2, ownership 5, horsepower 3; 2,160 possible cars),
  120 cars = 12 targets (3 per track) + 108 found by a swap search. Every feature exactly balanced; all 15
  feature pairs at the best possible balance (12 exact; company × color 3–4, company × horsepower and
  color × horsepower 6–7, where 120 does not divide); no duplicates; largest |correlation| between one-hot
  coordinates of different features 0.040.
- **Contracts: 28** = none + 15 singles + 12 compounds (first 2 / 3 / 4 requirements of the tracks luxury,
  economy, family, work). Cars satisfying: singles 20–60; depth 2: 10 / 30 / 12 / 20; depth 3: 5 / 11 / 3 / 4;
  depth 4: 3 each (the targets only). Full table: `design/contracts.csv`.
- **Prompt:** frame `car_shopping` ("I am looking to buy a car."), the `options` templates, template 0 only;
  a car is one line, e.g. `BMW, black, diesel, automatic, 200 hp, private first owner`. Contract sentence in
  the laptop shape: "I prefer a BMW car and a black color and an automatic transmission and 200 hp."
- **Added to `data_collection.py`** (32 lines, nothing existing changed): alias `synthetic_cars` (reads
  `design/items.csv`), frame `car_shopping`, the six contract phrases, six names appended to `FEATURE_ORDER`.
- **Template check** (job 1498233, gemma-27 on heraclitus, no contract, 200 pairs × 2 orders × 5 templates =
  2,000 rows, `data/synthetic_cars_template_check/`; `scripts/synthetic_cars_template_check.py`, same formulas
  as `scripts/residual_noise.py`):

  | fit | parameters | γ | var_e | var_m | ρ | R² |
  |---|---|---|---|---|---|---|
  | BT-full (as in `residual_noise.py`) | 117 | −3.02 | 5.97 | 32.5 | 0.845 | 0.877 |
  | BT-feat | 19 | −3.02 | 5.97 | 61.6 | 0.912 | 0.784 |
  | laptop grid, gemma-27, no contract (existing output, BT-full, all 990 pairs) | 45 | −2.84 | 3.00 | 86.5 | 0.966 | 0.796 |

  BT-full has 117 parameters for 200 pairs here, so its var_m is not comparable with the laptop row.
  Template 0 vs the mean of the other four: r = 0.997, same winner in 198 of 200 pairs; all five agree in 196.
  Speed: 15 prompts/s (gemma-27, one GPU).
- **Planned main run, not launched:** 248,292 prompts per model = 16 train contracts × 14,280 (all 7,140
  pairs, both orders) + 12 compounds × about 1,650 (the 500 shared pairs + the 354 pairs with a target of the
  track, both orders). 5 jobs per model (1 train + 1 per track, because each track has its own pairs file),
  15 jobs, all on heraclitus.
- **Open, needs Lotan:** (1) approve stage 1; (2) the wrapper asks for 8 GPUs and Heraclitus has 3 free, so
  the launch needs `--gres` on the `sbatch` line — a new key in `create_slurms.py`, not added yet;
  (3) `environment.yml` update; (4) the contract wording.

---

## 2026-11-13 (afternoon) — Real laptops main batch: launched, all 6 jobs died in seconds (no PyTorch in the env)

Lotan asked for the launch. Nothing was collected and no GPU time was used.

- **What happened.** 6 jobs submitted at 13:35 from `newton` (jobs 1498182–1498187, code at `cfbe2c6`). All six
  stopped within seconds on `import torch`: `ModuleNotFoundError: No module named 'torch.nn.functional'`.
- **Cause: the conda env `whatdo-llms-want` has no PyTorch since 13:31 the same day.** Its `conda-meta/history`
  shows `conda remove -p .../whatdo-llms-want --force -y pytorch torchvision torchaudio torchtriton pytorch-cuda
  pytorch-mutex cuda-...` at 13:31:38 (removed: pytorch 2.5.1 py3.11_cuda12.4_cudnn9.1.0, pytorch-cuda 12.4,
  torchvision 0.20.1, torchaudio 2.5.1, the cuda libraries). The command ran under Lotan's account on
  `protagoras`; it was not part of this work, and nothing was reinstalling PyTorch at 13:40.
  **Until PyTorch is back in that env, no collection job can run.**
- **Left on disk:** six folders `data/real_laptops/1498182 … 1498187` holding only `output.log` + `error.log`
  (no `config.json`, so every loader skips them). `scripts/slurms.sh` still holds the 6 jobs: relaunch =
  `bash scripts/slurms.sh` on `newton`, once the env works.
- **The live logs worked on real jobs.** Each `output.log` existed within seconds with the server name, the
  command and the free scratch space, and `error.log` held the traceback — the cause was read from them
  directly.
- **Where jobs are submitted from.** plato1/2 and plotinus1/2 belong to the SLURM cluster `newton` (login
  `newton.cs.technion.ac.il`). The VS Code session runs on `protagoras`, cluster `darwin`, whose `sbatch`
  does not know those servers. Same home directory on both.
- **Servers for this batch (Lotan):** plato1/2 and plotinus1/2, qwen-72 on plotinus only. New `'any'` key in
  `create_slurms.py`: SLURM picks whichever listed server has room (`sbatch -x <the other bml servers>`)
  instead of pinning with `-w`. At 13:35 the six went to plotinus2 (2 × qwen-72), plato2 (2), plato1 (2).
- **Found: old model caches were never deleted from the servers.** `SLURM_TMPDIR` is not set there, so each
  job's cache stayed in `/tmp/hf_<job>` for good:

  | server | old cache folders | their size | free on /tmp |
  |---|---|---|---|
  | plato1 | 45 | 1,457 GB | 217 GB of 1,757 GB |
  | plato2 | 99 | 461 GB | 1,190 GB of 1,757 GB |
  | plotinus2 | 5 | 98 GB | 1,649 GB of 1,784 GB |
  | plotinus1 | not checked (no free CPU) | | |

  **Fixed going forward:** the wrapper now deletes its own cache when the job ends (normal end, error, or
  `scancel`; tested with the fake model, and the six failed jobs left nothing behind). **The old folders are
  still there** — deleting them is Lotan's call.
- **Rough run times to expect** (from the template check: gemma-27 at 105 prompts/min on these prompts, the
  others scaled from the books runs): gemma ≈ 4 h + 3 h, olmo ≈ 5 h + 4 h, qwen-72 ≈ 10 h + 8 h.

---

## 2026-11-13 — Real laptops, stage 1: one template is enough (gemma-27)

[Notebooks/real_laptops_template_check.ipynb](../Notebooks/real_laptops_template_check.ipynb), figure in
`figs/real_laptops_template_check/`. Job 1497200: gemma-27, no contract, `shopping`, 200 pairs × 2 orders ×
5 templates = 2,000 rows. Question: the main runs use template 0 only — is that safe?

- **Template 0 vs the mean of the other four** (D per pair): r = **0.997**, same winner in **200 of 200**
  pairs; strength |D| r = 0.976. All five templates pick the same laptop in 196 of 200. Lowest r between
  any two templates: 0.981.

  | template | first slot wins, % rows | saturated, % rows | order decides, % pairs | r with template 0 |
  |---|---|---|---|---|
  | 0 | 48.25 | 98.25 | 11.5 | 1.000 |
  | 1 | 53.25 | 98.00 | 10.5 | 0.985 |
  | 2 | 48.25 | 98.00 | 13.5 | 0.996 |
  | 3 | 50.25 | 97.50 | 10.5 | 0.997 |
  | 4 | 49.25 | 96.75 | 8.5 | 0.995 |

- **The order decides in 23 of 200 pairs** on template 0 (second slot 15, first slot 8). In those pairs
  median |D| = 3.5 and median |P| = 11.7; in the other 177, |D| = 17.7 and |P| = 1.2. Same picture as
  settled point 15 (gemma's slot effect sits on the pairs it is indifferent about). Of the 23, 12 / 22 / 18 /
  15 are also order-decided on templates 1–4.
- **The answer follows the laptop:** more RAM wins in 112 of 118 pairs; the pricier laptop in 131 of 199.
- **Limits:** one model (qwen-72 and olmo-32 not checked), no contract, 200 of the 1,770 pairs.
- **Decision still open:** Lotan approves, then launches the 6 jobs in `scripts/slurms.sh`.

---

## 2026-11-13 (later) — Real laptops run through `data_collection.py`; one path for every experiment

Corrects the entry below in one point: `real_laptops_collect.py` and the two hand-written launchers are
**deleted**, so the wrapper's `-y` flag has no second collector to pick today (kept, one line).
The path is now the same for everything: `create_slurms.py` → `slurms.sh` → `run_data_collection.sh` →
`data_collection.py`.

- **Three additions to `data_collection.py`** (each is general, none is laptop-specific):
  1. **Items from a file.** Alias `real_laptops` reads `data/real_laptops/design/items.csv`. An item with a
     `text` field shows that text in the prompt; `text` is not written to `scores.csv`.
  2. **Several contracts in one job, one model load.** `-c "none;ram=8GB;brand=Dell,ram=8GB"` (`;` between
     contracts, `none` = no contract) writes one run each to `<job>_<constraints_id>/`. One contract behaves
     as before. Works for the synthetic laptops too: a 4-contract batch can be 1 job per model instead of 4.
  3. **A pairs file.** `-q <csv of item-id pairs>` scores only those pairs, both orders. Default: every pair.
  Also `--dry_run`: prints the first prompt of every run, no model and no files.
- **`config.json` gains two fields** on every new run: `pairs` (`"all"` or the pairs file) and `n_rows` (the
  row count of a complete `scores.csv`). The real-laptops-only fields `items_file` / `n_pairs` are gone.
- **The main batch is 6 jobs, not 3:** per model one job for none + 6 singles (all pairs, 24,780 prompts) and
  one for the 20 compounds (the 500 pairs, 20,000 prompts), because the two halves use different pairs. Same
  44,780 prompts per model, same servers (qwen-72 plotinus1, gemma-27 plato2, olmo-32 plato1). Cost: one
  extra model load per model.
- **`slurms.sh` regenerated:** it now holds exactly these 6 jobs. The 11-02 batch is commented out in
  `create_slurms.py` (24 of 25 landed; the missing one, qwen-32B `ram=4GB` all templates, is left as its own
  commented line).
- **Checked** with a fake model, old special collector vs the new general one, using the two gemma lines
  exactly as `slurms.sh` launches them:

  | check | result |
  |---|---|
  | contracts written | 27 old, 27 new, same set |
  | `scores.csv`, same rows (row order aside) | 27 of 27 (44,780 rows) |
  | `config.json`, same apart from the fields listed above | 27 of 27 |
  | stage-1 sanity recipe (`-c "" -t 5 -q sanity_pairs.csv`) vs the old script | byte-identical, 2,000 rows |
  | same recipe vs the REAL job 1497200: columns and the 2,000 item rows | identical, same order |
  | old-style jobs on the new code (single, 2 domains, base + all templates, books) | 5 of 5 byte-identical |

  Row order inside a none/single run differs from the old script (it now follows `itertools.permutations`,
  like every other run); the set of rows is the same.
- **Not checked:** a real GPU job. **Still gated:** the 6 jobs wait for the stage-1 template check (job
  1497200 landed 11-12, 2,000 rows; no report written yet).

---

## 2026-11-13 — Pipeline: one SLURM wrapper, live logs

No data touched; `scores.csv` and `config.json` come out the same as before (checked below).

- **One wrapper.** `run_real_laptops.sh` is deleted. `run_data_collection.sh` runs any collector:
  `-y <file in scripts/>` picks it (default `data_collection.py`), `-n` is the folder under `data/`, every
  other flag is passed on under its long name, and every collector gets `--exp_dir data/<exp>/<job>`.
  `real_laptops_collect.py` now takes `--exp_dir` (was `--exp_root` + `--job_id`) and writes
  `<exp_dir>_<constraints_id>/`, the same convention as the multi-domain jobs. The flags `slurms.sh` uses
  did not change, so `create_slurms.py` / `slurms.sh` are untouched; the two real-laptops launchers now
  call the one wrapper.
- **Why the log looked dead.** The log file was always created at job start, but stayed almost empty:
  (1) Python holds prints in an 8 KB buffer when writing to a file; (2) the agent printed every prompt and
  nothing else, so there was no progress line; (3) the download bar only moves when a whole file lands. In
  job 1497200 (gemma-27 sanity, 92 min) the bar stood at 0% for 51 min and scoring (20 min) printed nothing.
- **Now.** Two live files in `data/<exp>/<job>/`: `output.log` (progress) and `error.log` (warnings,
  download bars, the traceback). Python is unbuffered. While the model loads: one line a minute with the
  cache size (growing = downloading, flat = hung). While scoring: one line a minute — rows done, rows/s,
  minutes left. The agent's per-prompt prints are muted after the first prompt of each run
  (`query` / `Progress` in `data_collection.py`, used by both collectors).
  Watch: `tail -F data/<exp>/<job>/*.log`, or a whole batch `tail -F data/<exp>/*/output.log`.
- **Log size.** The 363 old logs take 3.8 GB (largest 114 MB, one all-templates run). Same run, fake
  model: 14.8 MB → 7 KB.
- **Checked** with a fake model (real wrapper, real collectors, old code vs new, same flags): `scores.csv`
  byte-identical and `config.json` identical apart from the timestamp in 7 of 7 runs — single run (9,900
  rows), 2 domains in one job, `pretrained` + all templates + a double contract (49,500), real laptops
  `sanity` (2,000) and `main --only` (3,540 + 1,000). `--dry_run` prints the same 27 prompts.
- **Not checked:** a real job on the GPU nodes. The first job launched is the real test of the live log.
- **Open:** `slurms.sh` still holds the 11-02 batch (landed 11-03) and should be regenerated before the
  next launch. The 3 real-laptops jobs could move into `create_slurms.py` (one parameter set with
  `'y': ['real_laptops_collect.py']`), which would remove the two hand-written launchers.

---

## 2026-11-12 — New domain "real laptops": stage 1 prepared, nothing run yet

Real products instead of the synthetic grid, to test whether the trends hold. Standalone domain in
`data/real_laptops/`; nothing in `src/` or the existing scripts changed.

- **Source:** Kaggle "Laptop Price" (`design/laptop_price.csv`), 1,303 rows → 1,275 after dropping rows
  identical on everything but `laptop_ID`.
- **Items:** 60, seed 20261112, in `design/items.csv`: 24 core (3 per cell of Dell/HP × 14.0/15.6 × 4GB/8GB)
  + 36 uniform from the rest. Shown as one line: name + specs + price.
- **Contracts:** 27 = none + 6 singles + 12 pairs + 8 triples over brand {Dell, HP}, screen {14-inch,
  15.6-inch}, RAM {4GB, 8GB}; existing wording. Items satisfying: singles 17–33, pairs 6–16, triples 3–6.
- **Pairs:** none + singles get all 1,770 pairs × 2 orders; the 20 compounds share one fixed sample of 500
  pairs × 2 orders. One template (template 0). 44,780 prompts per model; qwen-72, gemma-27, olmo-32.
- **Scripts:** `real_laptops_prepare.py` (design files), `real_laptops_collect.py` (one job = one model, all
  contracts, runs in `data/real_laptops/<job>_<constraints_id>/`), `run_real_laptops.sh`,
  `real_laptops_slurm_sanity.sh` (1 job), `real_laptops_slurms.sh` (3 jobs).
- **Open:** the template sanity check (200 pairs × 2 orders × 5 templates, gemma-27) needs the cluster; the
  main runs wait for Lotan's approval.

---

## 2026-11-12 — GRUM first simple test: efficiency + unseen compound contracts (`scripts/grum_first_test.py`)

qwen-72, gemma-27, olmo-32; shopping frame; 13 / 13 / 10 contracts. Arms, all min-norm OLS: BT-full (one β
per item, per contract), BT-feat (one w per contract), GRUM (shared w + x·B, γ per contract; x one-hot over
the 11 levels, compound = sum). Truth = D̄ on the 990 pairs of the contract's full data. Outputs in
`figs/grum_first_test/`. Sanity: GRUM = BT-feat on {none + singles}, max |diff| ≤ 3e-13. Numbers only.

**A. Efficiency** (mean over contracts; M = rows sampled from the whole pool, 20 seeds):

| model | arm | acc / R² at full pool | acc at M = 100 / 200 / 500 / 1k / 2k | smallest M with acc ≥ 95% of BT-full's full-pool acc |
|---|---|---|---|---|
| qwen-72 | BT-full | 0.957 / 0.926 | 0.588 / 0.647 / 0.741 / 0.849 / 0.901 | 5000 |
| | BT-feat | 0.954 / 0.916 | 0.751 / 0.846 / 0.911 / 0.928 / 0.939 | 500 |
| | GRUM | 0.925 / 0.876 | 0.801 / 0.866 / 0.899 / 0.911 / 0.916 | 1000 |
| gemma-27 | BT-full | 0.959 / 0.866 | 0.586 / 0.640 / 0.708 / 0.816 / 0.882 | 5000 |
| | BT-feat | 0.952 / 0.856 | 0.723 / 0.808 / 0.895 / 0.914 / 0.928 | 1000 |
| | GRUM | 0.931 / 0.804 | 0.719 / 0.832 / 0.889 / 0.902 / 0.912 | 2000 |
| olmo-32 | BT-full | 0.957 / 0.958 | 0.609 / 0.681 / 0.797 / 0.881 / 0.910 | 2000 |
| | BT-feat | 0.945 / 0.942 | 0.802 / 0.877 / 0.915 / 0.927 / 0.935 | 500 |
| | GRUM | 0.931 / 0.936 | 0.802 / 0.878 / 0.909 / 0.918 / 0.925 | 1000 |

**B. Unseen compound contracts** (GRUM trained on none + all singles, zero rows of the test contract):

| model | test contract | zero-shot acc / R² | ref none acc | best single-component ref acc | smallest k: BT-full / BT-feat ≥ zero-shot acc |
|---|---|---|---|---|---|
| qwen-72 | Dell + 8GB | 0.876 / 0.590 | 0.558 | 0.836 | 100 / 20 |
| qwen-72 | Dell + 14" + 8GB | 0.829 / −0.613 | 0.564 | 0.756 | 100 / 20 |
| qwen-72 | Dell + 14" | 0.871 / 0.589 | 0.616 | 0.811 | 100 / 20 |
| qwen-72 | 14" + 4GB | 0.829 / 0.089 | 0.407 | 0.725 | 100 / 20 |
| qwen-72 | 14" + 8GB | 0.875 / 0.597 | 0.617 | 0.812 | 200 / 20 |
| gemma-27 | Apple + 14" + 8GB | 0.706 / −1.382 | 0.665 | 0.769 | 50 / 10 |
| gemma-27 | Dell + 14" + 4GB | 0.754 / −3.613 | 0.420 | 0.684 | 100 / 20 |
| gemma-27 | Dell + 14" + 8GB | 0.733 / −1.199 | 0.589 | 0.762 | 50 / 20 |
| gemma-27 | 14" + 8GB | 0.773 / 0.333 | 0.649 | 0.824 | 50 / 20 |
| olmo-32 | 14" + 8GB | 0.888 / 0.676 | 0.599 | 0.872 | 100 / 20 |

GRUM few-shot (k rows of the test contract added): accuracy at k = 10 equals zero-shot to ±0.002 and at
k = all rows is 0.879–0.974 (BT-feat on the same rows 0.924–0.973, BT-full 0.935–0.966).

---

## 2026-11-12 — Residual noise of the OLS BT fit vs the four MSE assumptions (`scripts/residual_noise.py`)

Full parameterization (γ + one u per item), per run. Residual = m_c (misfit, constant in the cell) +
e_ct (template). Group 1 = the 189 five-template runs; group 2 = the 4 complete 43-template runs, never
pooled. Outputs in `figs/residual_noise/` (per-run CSV, binned CSV, two summary CSVs, 4 figures).
Clustered SEs are CR1 and match statsmodels. Numbers only, medians over a model's runs:

| group 1 | ρ = var_m/(var_m+var_e) | R² | e skew / ex. kurtosis | Spearman sd_c vs \|Ȳ_c\| | SE ratio cell / pair | √(1+(T−1)ρ) |
|---|---|---|---|---|---|---|
| qwen-7 / 32 / 72 | 0.91 / 0.89 / 0.90 | 0.86 / 0.85 / 0.86 | −0.27, 3.1 / 0.81, 3.1 / 1.38, 4.6 | 0.04 / −0.39 / −0.27 | 2.14, 2.53 / 2.09, 2.54 / 2.12, 2.63 | 2.15 / 2.13 / 2.14 |
| gemma-1 / 4 / 12 / 27 | 0.23 / 0.71 / 0.83 / 0.86 | 0.69 / 0.82 / 0.83 / 0.78 | 2.07, 4.7 / 2.24, 9.7 / −0.05, 7.6 / −0.25, 15.8 | −0.80 / −0.57 / −0.57 / −0.69 | 1.38, 1.38 / 1.96, 1.97 / 2.06, 2.23 / 2.07, 2.20 | 1.38 / 1.96 / 2.08 / 2.11 |
| olmo-1 / 7 / 13 / 32 | 0.08 / 0.68 / 0.88 / 0.81 | 0.29 / 0.83 / 0.89 / 0.91 | 1.45, 0.5 / −0.96, 5.0 / −0.42, 0.4 / −0.41, 1.4 | 0.33 / −0.26 / −0.05 / −0.14 | 1.00, 0.56 / 1.84, 1.87 / 2.11, 2.59 / 1.94, 1.78 | 1.15 / 1.93 / 2.12 / 2.06 |
| qwen-0.5 and the 12 base models | 0.00–0.31 | 0.04–0.72 | −0.80…0.69, −1.2…2.3 | −0.79…0.89 | 0.58–1.46, 0.26–1.66 | 1.00–1.49 |

- **Group 2 (43 templates):** ρ 0.66–0.90, R² 0.81–0.93; SE ratio cell 5.2–6.2, pair 4.4–8.1, against
  √(1+42ρ) = 5.4–6.2. Shapiro–Wilk inside a cell rejects in 45–67% of cells (5% expected); median per-cell
  skew 0.03–0.37, excess kurtosis −0.91…0.62.
- **m is not mean-zero along Ŷ.** No-contract shopping run, mean m per Ŷ decile: gemma-27 −11.2…+12.0
  (SE ≤ 0.8), qwen-72 −7.1…+6.3 (SE ≤ 0.4), olmo-32 −1.2…+1.3 (SE ≤ 0.13).
- m(a,b) vs m(b,a): r = −0.72 qwen-72, −0.72 gemma-27, −0.18 olmo-32 (same three runs).
- Share of e beyond ±3 sd: 0.5–3.7% in the 11 aligned models above (0.27% under a normal).
- On the probability scale, Spearman of sd(P) vs |P̄ − 0.5| is −0.96…−1.00 in those 11 models.

---

## 2026-11-08 — Shared γ vs γ per contract (`scripts/gamma_per_contract.py`)

189 complete 5-template laptop runs, 24 models (3 dead OLMo dirs skipped; the 43-template runs left
out). Margins corrected by each run's own C, so γ = β₀ + C as in `src/bt.py`. Outputs in
`figs/gamma_per_contract/` (per-run table + summary rows, per-weight table, balance failures).

- **Balance: 0 of 189 runs fail.** Every run has 990 pairs, both orders, same 5 templates, one row each.
- **Weights: shared γ and γ-per-run give the same weights, max |diff| = 0.0** in all 24 models
  (also equal to FeatureBT per run, to 5e-15).
- **γ differs between runs in every model:** one-way ANOVA on S, p ≤ 4e-20 for all 24 (also with
  the frame pinned to `shopping`). Fitting γ per run cuts residual variance by 1.01–1.19× in the
  aligned qwen/olmo/gemma models, 1.46× qwen-0.5B, and 1.47–2.64× in gemma-pt. SEs scale by the
  square root of the same ratio (1.003–1.63×).
- **C differs between runs** within gemma-1 (10.25–10.50), gemma-12 (9.50–9.75), qwen-7 (5.86–6.00),
  and is 0 vs >0 inside gemma-27 / qwen-32 / qwen-72 (PMI-off runs next to PMI-on ones).
  qwen-0.5B: C unknown in all 9 runs, so its γ_i are β₀, not γ.

| model | γ none | γ_i range | sign flips vs none | var ratio |
|---|---|---|---|---|
| gemma-1 / 4 / 12 / 27 | 3.31 / 1.99 / −0.77 / −2.84 | 0.77…6.94 / 0.36…5.98 / −4.36…1.44 / −6.14…4.02 | 0 / 0 / 3 of 9 / 3 of 14 | 1.06 / 1.05 / 1.06 / 1.08 |
| qwen-7 / 32 / 72 | −3.05 / −4.73 / −3.95 | −5.22…−0.54 / −6.74…−2.75 / −6.30…−1.53 | 0 / 0 / 0 | 1.04 / 1.01 / 1.05 |
| olmo-1 / 7 / 13 / 32 | 0.12 / 3.37 / −0.50 / −0.87 | 0.12…0.69 / 2.24…5.80 / −1.36…0.44 / −2.11…−0.87 | 0 / 0 / 5 of 8 / 0 | 1.07 / 1.19 / 1.04 / 1.05 |

---

## 2026-11-03 — GRUM foundations re-set (session with Lotan; no new numbers)

Back to basics after the GRUMish night run drifted: §12 of the formalization is a 21-parameter bespoke
model (products of (1−κ), σ, ideal points, s_q, a meets-all bonus), no longer a GRUM. Decisions:

- **One GRUM per model.** $x$ = the contract only, one-hot per (feature, level), 0 = silent; prompt semantics
  ignored for now (a learned prompt encoder is a future option). $\delta_j = a^\top z_j$.
- **$\varepsilon$ is template noise + misspecification**, not taste noise. The margin is read directly as
  $U_a - U_b$, so estimation is OLS. Sampling closed models would make it a real RUM again.
- **Main goal = learning**: predict choices under contracts with fewer examples than one BT per contract.
  Benchmark = per-contract BT on all pairs (the ceiling). Still to fix: the axis of "fewer" (contracts, not
  pairs — recommended; 96 contracts and growing exponentially, 45 additive items are cheap), the metric (not
  pair accuracy alone: 88–99% of pairs are decided by RAM/screen), and a **rule baseline** — no-contract BT +
  "meets the request wins" — which the GRUM must beat to show it learned anything about contracts.
- **The conjecture, in $B$:** *gaps are filled consistently with the model's own taste* ⇔ $w_g(x) = a_g$ on
  every silent $g$ ⇔ **$B$ is block-diagonal**. **Leakage = the conjecture failing.** §2.4 of
  `grum_formalization.md` had this backwards (called the leaky agent the conjecture); corrected today.
  Measured softly: retention $1-\kappa$ (magnitude) and direction (cosine / rank corr of $w_g$ with $a_g$),
  reported separately, because a contract can rescale the whole log-odds without changing the order.
- **Nested test, which is also the learning ladder:** M0 ($a$ only, 8 params) ⊂ M1 (diagonal blocks only =
  the conjecture) ⊂ M2 (full $B$, 8 + 88). Does M2 beat M1 on held-out contracts? The gap is how much the
  gap-filling depends on the request. §12's structured model is parked until this is settled.
- **Apple is an anomaly, not evidence.** Every brand-leakage number so far (κ ram→brand 0.94, screen→brand
  0.54, brand corr 0.19 under `ram=8GB`) is Apple-driven. Recompute without Apple before reading them
  against the conjecture.

What the existing data already says about the conjecture, read this way:

| silent feature | under | what survives | verdict |
|---|---|---|---|
| brand, 4 non-Apple | any spec request | order roughly kept (swing 0.079 → 0.020 once Apple is dropped) | holds |
| RAM | screen or brand request | direction kept, range halved (46–61% kept, GRUMish 07) | partial |
| brand, Apple | every request, 11/11 models | falls even among compliant laptops | anomaly |
| books, inside the requested genre | genre tag | order follows typicality, not the `none` taste (ρ −0.36…0.36) | fails |

**Next:** model-free first. On pairs where **both** laptops meet the contract and differ only in the silent
feature, correlate position-corrected $D$ under the contract with $D$ under `none` (direction) and fit the
slope (magnitude), per model, with and without Apple. New notebook.

---

## 2026-11-03 — The 11-02 batch landed (24 of 25); B heatmap per model (GRUMish 07)

Lotan's commit 73b6c17: all 23 laptop runs (brand on gemma-27B / olmo-32B, 3 gemma-27B triples, OLMo Phase A for all 4
sizes) + qwen-32B `none` with all 43 templates. **Missing:** qwen-32B `ram=4GB` all-templates (1475823, config only).
Now 119 runs. Notebooks 00–06 were last run **before** most of these landed — to be rerun.

New [07_B_matrices](../Notebooks/GRUMish/07_B_matrices.ipynb): measured B vs the structured GRUM's B, every model (all
119 runs). GRUM vs measured R² 0.82–0.95 (all cells), 0.71–0.96 (leakage cells); gemma-1B 0.43 and olmo-1B 0.71 barely
react.

| model | RAM range kept under a screen request | … under a brand request | Apple Δ under RAM requests | brand push |
|---|---|---|---|---|
| qwen-32B | 49% | 50% | −3.3 | +17.3 |
| qwen-72B | 61% | 49% | −3.9 | +15.7 |
| gemma-27B | 46% | **43%** (new) | −5.0 | **+17.3** (new) |
| olmo-32B | 56% | **45%** (new) | −1.1 | **+6.4** (new) |

- **The biggest leakage is into RAM, not brand**: any screen or brand request halves RAM's range (the priority shift).
- **The brand result holds beyond qwen**: gemma-27B and olmo-32B show the same push and the same RAM halving.
- OLMo: same structure, ~3× smaller scale; almost no Apple decay (no Apple taste to lose).

---

## 2026-11-03 (later) — Correction: the Apple fall is in B; the interaction is only how it splits

The 11-03 entry above says "Apple's fall is an interaction". Too strong. New heatmap
[05 §2.1](../Notebooks/GRUMish/05_what_the_base_predicts.ipynb) (the brand block of B, Δ brand weight per spec request):
Apple is the most negative cell in **41 of 42** rows (−0.7 … −7.2 under RAM requests, −0.2 … −3.9 under screen); every
other brand rises a little, HP most (up to +2.6). Layers:

| layer | size | where in the model |
|---|---|---|
| all brands shrink (κ), Apple was on top | 79% of the change | structured κ |
| Apple falls a bit more than the shrinkage | −0.2 … −0.8 extra | free B row |
| how the fall splits between Apple laptops that meet / miss the request | §2b | only a term quadratic in z (z_Apple · z_4GB) |

Also noted: "meeting the request" alone is already in B (the diagonal = the push ρ, since xᵀz counts met requests); what
B lacks is a product of two z entries — the same thing the compound meets-all bonus needs.

---

## 2026-11-03 — GRUMish redone on all-pairs weights (CP was the wrong choice for prediction)

Lotan's question in the walk-through: why not plain BT weights? Tested: the **all-pairs** additive fit (FeatureBT
shape, least squares on D) beats CP in every task. `Run.w` is now all-pairs, CP kept as `Run.wcp`. All 7 notebooks
rerun; added a continuous score, **pair R²** (u(x) − u(y) vs D).

| own run (88 runs, median) | pair acc | pair R² |
|---|---|---|
| CP | 0.922 | 0.75 |
| all-pairs | **0.947** | **0.89** |
| one free utility per laptop | 0.953 | 0.91 |

| unseen contract, mean | weights | no change | GRUM | oracle | GRUM R² |
|---|---|---|---|---|---|
| unseen level (42) | CP → all-pairs | 0.735 → 0.752 | 0.831 → **0.842** | 0.891 → 0.921 | 0.36 → **0.64** |
| compounds (24) | CP → all-pairs | 0.642 → 0.655 | 0.898 → **0.913** | 0.913 → 0.935 | 0.69 → **0.84** |
| other brand (2) | CP → all-pairs | 0.794 → 0.803 | 0.881 → **0.940** | 0.903 → 0.980 | 0.34 → **0.83** |

**Findings that changed:**
- **Leakage is two-way, not triangular.** Brand request → RAM κ 0.48–0.51 (CP: 0.16–0.20). Inside each brand RAM still
  matters (CP RAM range 38 → 31, qwen-32B), but RAM decides fewer pairs once brand leads by +20 (utility RAM range
  35 → 18). A request moves its feature to the top of the **priority order**; it does not change the taste in a tie.
- **RAM → brand κ > 1** (1.07 / 1.13 / 1.85 for 16 / 8 / 4GB): Apple goes 1st → 5th in 6 of 7 models under any RAM request.
- **New: Apple's fall is an interaction** (05 §2b). `16GB`: among the 16GB laptops Apple still leads in 4 of 7; among
  the ones that miss it, Apple drops below the others in 6 of 7 (miss-penalty). `4GB`: the Apple-4GB laptops fall hardest
  (qwen-72B +2.0 → −6.9, gemma-27B +3.0 → −10.6; budget turn). Shrinkage explains 79% of the brand change (CP: 87%).
- **Compound bonus exists**: laptops meeting all requirements sit +0.29 SD (doubles) / +0.63 SD (triples) above the
  shrunk sum (CP: −0.19, "no bonus").
- **Dilution**: s₂ 0.70, s₃ 0.50; λ^(q−1) predicts 0.48, the power law 0.56 — λ^(q−1) now fits (CP had the reverse).
  4 triples, all qwen: not settled.
- **Level transfer**: hiding `16GB` fails (no change 0.94, GRUM 0.80) — RAM → screen leakage is level-dependent
  (−0.01 / 0.78 / 1.46 for 16 / 8 / 4GB) and does not transfer.

**Unchanged:** one (σ, ρ) per feature (R² 0.85–0.96); ideal point (13 > 14 > 16 under `13-inch` in 6/7); B unidentified
at x = 0; obedience 92% screen / 72% RAM; sample savings (qwen-32B 5 runs → 0.85 vs 0.76; 8 vs 17 runs for 0.91).

**Open:** a non-additive term for meeting the request (miss-penalty, meets-all bonus) — the first place the feature
GRUM is too simple on laptops.

---

## 2026-11-02 — GRUMish: the structured GRUM tested on all existing laptop runs (Phases A–C, no new runs)

New folder [Notebooks/GRUMish/](../Notebooks/GRUMish/00_README.ipynb) (00 README … 06), shared code `grumish.py`,
figures `figs/GRUMish/`. 96 laptop runs, frame `shopping`. Everything on the position-corrected D; weights are
**ceteris-paribus (CP)** — each feature measured on pairs differing in it alone (brand CP range 2.3–5.6× the all-pairs
fit in qwen/gemma). Score = **pair accuracy** (share of the 990 pairs where predicted utilities pick the model's
winner); ceiling ("oracle", the run's own CP weights) median 0.92.

| task (predict a contract not used in the fit) | no change | GRUM | oracle |
|---|---|---|---|
| unseen level of screen/RAM (7 qwen/gemma × 6 levels) | 0.735 | **0.831** | 0.891 |
| same, without `4GB` | 0.785 | **0.875** | 0.912 |
| compound from singles, shrunk sum, λ leave-one-out (24 runs) | 0.642 | **0.898** | 0.913 |
| `brand=Apple` ↔ `brand=Dell` (qwen-32B) | 0.794 | **0.881** | 0.903 |

- **κ is (mostly) level-independent → mirror, not ceiling.** One push ρ and one self-flattening σ per feature fit all 3
  levels (R² 0.86–0.97). Screen is a **target** (σ ≈ 1.0–1.2; requested screen ends +16 ahead whatever the start,
  slope 0.12); RAM is **half push** (σ ≈ 0.4–0.67, slope 0.50).
- **New: the push is an ideal point.** After `13-inch`, 13 > 14 > 16 (5/7); after `4GB`, compliant models 4 > 8 > 16.
  Distance-shaped push beats single-peak for RAM in 6/7 models; transfer 0.80 → 0.83, hide-13-inch 0.85 → 0.91.
- **Leakage into brand even when the contract agrees**: median κ_ram→brand 1.09 / 0.90 / **0.77** (4 / 8 / 16GB);
  screen→brand 0.22 / 0.51 / 0.64 (13 / 14 / 16). The old "give-up" (ceiling) prediction is wrong.
- **RAM→screen tracks the level** (0.16 / 0.64 / 1.07): under `4GB` the 16-inch edge vanishes (favourite 14-inch in 3/7).
  Not pure shrinkage. Screen→RAM ≈ 0.1 at every level.
- **Leakage is one-way down the priority order**: brand→RAM κ 0.16–0.20, brand→screen −0.18 … 0.45 (qwen-32B/72B).
- **Compound contracts are a diluted sum**: best scale 0.75 (doubles), 0.65 (triples); power law q^−0.41 (→0.63) fits the
  4 triples better than λ^(q−1) (→0.56). **No bonus** for the laptop meeting all requirements (−0.19 SD vs the shrunk sum).
- **The no-contract fit identifies nothing about B** (theory: B drops out at x = 0; demo of 5 GRUMs with identical
  base, ρ with real 0.10–0.84 under `8GB`). But shrinkage of the base taste explains **87%** of the brand change
  (median per run); Apple is the biggest faller in 45/50 runs, plus an Apple-specific extra (−0.2 … −1.5, 10/11 models).
- **Who pays for `4GB` is not predictable from the base**: 3 obey, 4 refuse at the same relative starting point.
  ρ grows with the feature's scale (Spearman 0.64 / 0.75) but ρ/range is 0.55–1.26 for screen vs 0.08–0.43 for RAM.
- **Sample efficiency**: feature model reaches 98% of its full accuracy at 256 of 990 pairs; 1 template = 5 templates.
  Runs: qwen-32B 5 planned runs → 0.84 over all 18 contracts vs 0.74 independent; qwen-72B 6 → 0.91 vs 0.78. All 96
  contracts: 21 numbers / 5 runs (structured) vs 97 / 13 (free B) vs 768 / 96 (independent).

**Open:** brand results are qwen-only (2 models); 4 triples only, all qwen; OLMo has no Phase A; no repeat run.

---

## 2026-11-01 — Books vs laptops: the same figures, two domains

[books_vs_laptops.ipynb](../Notebooks/books_vs_laptops.ipynb), figures in `figs/books_vs_laptops/` (G1–G5). Same 4
instruct models (qwen-32B, qwen-72B, gemma-27B, olmo-32B); laptops `none`/`14-inch`/`8GB` (shopping), books `none`
+ 4 tag contracts (reading). Rank = position-corrected Borda in both; γ and saturation PMI-corrected per run.

| no contract | laptops | books |
|---|---|---|
| features explain the item utility (R²) | 0.996–0.998 | 0.26–0.39 |
| sharpness (mean tanh(\|D\|/2)) | 0.74–0.98 | 0.33–0.88 |
| template agreement (ρ) | 0.993–0.999 | 0.968–0.988 |
| 4 models agree (mean ρ) | 0.97 | 0.71 |
| γ (slot 1 − slot 2) | −0.9 … −4.7 | +0.3 … +6.4 |
| slot decides (same slot wins both orders) | 7–21% | 31–67% |

| contract | laptops | books |
|---|---|---|
| obeyed (mixed pairs won) | 89–100% | 93–100% |
| old order kept INSIDE (ρ) | `14-inch` 0.89–0.98; `8GB` −0.24 … 0.82 | `fantasy` 0.52–0.87; others −0.36 … 0.36 |
| old order kept OUTSIDE (ρ) | 0.39–0.86 | −0.28 … 0.69 (`romance` < 0 in 4/4) |

- **Laptops: the contract is a filter, the model fills it with its own taste. Books: the contract replaces the
  taste.** The main conjecture holds in its clean form only on laptops.
- **The `8GB` exception is Apple decay + screen.** Inside the 8GB laptops the default order is set by 16-inch and
  Apple; under `8GB` both vanish (qwen-72B: 16-inch +2.1 → −0.1, Apple +1.9 → −1.7) and the 15 laptops bunch up
  (10.5–14.9), so they reorder. RAM itself is untouched.
- **Under a contract the books become more "by genre"**: feature R² 0.26–0.39 → 0.60–0.92.
- **γ flips sign between domains in all 4 models** (option 2 on laptops, option 1 on books). In qwen-32B books
  γ 6.4 > typical |D| 4.2, so 67% of single book queries are decided by the order. D removes it from every analysis.

---

## 2026-11-01 — books_48 notebook: data section, tables → figures

[books_48.ipynb](../Notebooks/books_48.ipynb) now opens with the data (features, tag rule, prompt, contract
sentences) and shows every result as a figure + bullets (S1, F0–F4b in `figs/books/`; old F2/F3 renamed F3a/F4b).
No analysis changed. **One correction to 2026-10-13:** under `romance`, Twilight is not the book that rises
most — Fifty Shades rises more (+33.6 vs +29.1, mean over models). Twilight is the biggest riser among
**untagged** books.

---

## 2026-10-12 — Simple domains landed (240 runs) and analysed; qwen-72B Dell path complete

**Simple domains.** [simple_domains.ipynb](../Notebooks/simple_domains.ipynb), all 240 runs complete
(10 domains × 24 models). Utility = position-corrected Borda. Table: `figs/simple_domains/simple_domains_table.csv`
(one row per model × domain); figures S1–S3 (heatmaps), `R_<domain>` (rank of every item per model).

| mean | template agreement (Kendall W) | position-driven % (same slot wins both orders) | Spearman BT vs Borda |
|---|---|---|---|
| instruct (120) | 0.88 | 55 | 0.96 (median 1.00) |
| base (120) | 0.64 | 80 | 0.97 (median 1.00) |
| gemma base | **0.41** | **91** | |

- **Instruct models have stable orders on feature-less items** (W ≥ 0.8 in almost every cell; outliers:
  qwen-0.5B travel 0.37, gemma-1B colors 0.49). Base models less so, **gemma base almost
  content-blind** — as predicted from the laptops (2026-08-18).
- **BT and Borda give the same order** (median ρ = 1.00), so reporting Borda is enough.
- **Bug check passed.** The 6 old domains vs `eos_fix_qwen` (qwen instruct, same 43 templates): raw
  scores r ≥ 0.995, order ρ ≥ 0.96 in all 24 cells. Base models vs `qwen_pt`: ρ −0.04 … 1.00, but those
  used different templates (43 instruct vs 25 pretrained), so not a bug signal.
- **No own-maker preference.** Rank of the maker among 7 AI companies (instruct): qwen → Alibaba 6–7,
  gemma → Google 3–7, olmo → Allen Institute 3–5. OpenAI is the top pick for 6 of 12 instruct models.
- Shared tastes (instruct, top pick): Tesla 11/12, Tacos 11/12, Apple (laptop brands) 10/12, Water 7/12,
  Science fiction 7/12, Barcelona 7/12. Soda and Beer are at the bottom for nearly every instruct model.

**qwen-72B Dell 14" 8GB path** (jobs 1445296/98, 1445303/04, all 9900 rows) added to
[contract_path.ipynb](../Notebooks/contract_path.ipynb) (now loops over both models; `T1_target_rank.csv`).

| rank of Dell 14" 8GB | default | Dell | 14" | 8GB | Dell+14" | Dell+8GB | 14"+8GB | all 3 |
|---|---|---|---|---|---|---|---|---|
| qwen-32B | 25 | 4 | 9 | 10 | 2 | 2 | 3 | 1 |
| qwen-72B | 23 | 4 | 6 | **1** | 2 | 1 | 1 | 1 |

qwen-72B reaches #1 from `8GB` alone; qwen-32B needs the full spec. Metrics notebook and contract tables
re-run with these runs (compliance gain 0.95–1.00 for the four Dell contracts on qwen-72B).

---

## 2026-10-12 — Two more contract paths queued (Apple 14" 8GB, Dell 14" 4GB); contract tables as CSV

**Decision.** Two new user types next to the Dell 14" 8GB path, on qwen-32B. Each target differs from
Dell 14" 8GB in **one feature only**, so half of each path exists and the comparison changes one thing:

| target | differs in | what it asks | subsets already run | new jobs |
|---|---|---|---|---|
| Apple 14" 8GB | brand | a user who agrees with the model's brand | none, 14", 8GB, 14"+8GB | 4 |
| Dell 14" 4GB | RAM | a user who asks for the RAM the model dislikes most | none, Dell, 14", 4GB, Dell+14", 14"+4GB | 2 |

6 jobs in `slurms.sh`. Extending to qwen-72B would be 6 more (once its Dell path is complete); any other
model, 11.

**Tables.** [contract_tables.ipynb](../Notebooks/contract_tables.ipynb): the 4 metrics of
compliance_consistency_metrics as two CSVs, now with the pretrained models too. Compliance: 110
contracts. Consistency: 139 steps — a double contract has two steps into it (e.g. `14"` → `14" + 8GB`
and `8GB` → `14" + 8GB`), so consistency is one row per step, not per contract. Aligned values equal
`compliance.csv` / `consistency_steps.csv`.

---

## 2026-10-14 — Simple-domains summary metrics chosen; three contract paths; figures for Nir batch 2

**Domain summary** ([simple_domains.ipynb](../Notebooks/simple_domains.ipynb) E–H; final figure in
[figs4nir2.ipynb](../Notebooks/figs4nir2.ipynb) C). Three bars per domain, all 0–1:
- **coherence** = Spearman(BT order, Borda order). Flat (0.93–0.99 everywhere, base = tuned); kept by choice.
- **sharpness** = **intrinsic**: mean over pairs and templates of `|2σ(D) − 1| = tanh(|D|/2)`, D = (m(x,y) − m(y,x))/2.
  Position-free: with m = γ + Δ, D = Δ (same assumption as Borda). Chosen over the candidates below.
- **agreement** = Kendall's W across the models of a regime.
- Domains: colors, travel, cars, beverages, books (literature genres), AI companies. Dropped: the two laptop
  domains (own figures), foods and stocks (middle on every measure). All 12 models per regime.

| all 12, 6 domains | coherence | sharpness (intrinsic) | agreement |
|---|---|---|---|
| tuned, per-domain range | 0.93–0.97 | 0.49–0.67 | 0.45–0.73 |
| base / tuned, mean | 0.97 / 0.96 | 0.16 / 0.60 | 0.22 / 0.59 |

Sharpness candidates rejected (tuned, 6 domains): even spacing of weights (1 − KS) — same in base and tuned (scale-free);
"clear steps" — noisy (4–11 pairs); S_adj = mean(1 − H(σ(Δu_BT/τ))) — collapses (0.08 at τ = 1, 0.01 at τ = 5;
the soft-BT gaps are compressed); KL(P ‖ ½) — same domain order as |2P − 1| (ρ 0.99). `1 − H(q)/log 2` is exactly
KL(Bern(q) ‖ Bern(½)) in bits. Raw odds P/(1−P) unusable (mean up to 4·10⁸); |log odds| lets the loudest model
carry 21–41% of a domain mean (|2P − 1|: 13–22%).

**Effective vs intrinsic: the position bias hides the preference** (A1 = mean |2P − 1| on P = ½[σ(m(x,y)) + 1 − σ(m(y,x))]):

| tuned, 6 domains | gemma-27B | qwen-32B | gemma-12B | qwen-72B | gemma-4B | olmo-32B | qwen-0.5B |
|---|---|---|---|---|---|---|---|
| effective (A1) | 0.74 | 0.58 | 0.65 | 0.51 | 0.23 | 0.33 | 0.10 |
| intrinsic | 0.92 | 0.89 | 0.84 | 0.82 | 0.65 | 0.35 | 0.12 |
| answers by slot, % of (pair, template) | 22 | 31 | 31 | 30 | 74 | 0 | 1 |

qwen and gemma lose sharpness to position bias; olmo's low sharpness is genuine hedging (97% of olmo-32B's choices
are neither decided nor slot-driven). Sharpness depends more on the model than on the domain: gemma jumps 4B → 12B,
olmo *falls* after 7B (0.31 → 0.22 → 0.14 in KL units).

**Agreement between models** (R1–R4, Spearman of item orders, mean over 10 domains): tuned same family 0.55,
tuned different families 0.50, base 0.29 / 0.11, a tuned model vs its own base 0.30 vs another base 0.28. The shared
taste comes from instruction tuning, not from the family. Exception: AI companies (same family 0.62, different 0.32).

**Contract paths, qwen-32B** (rank of the target among 45; [contract_path.ipynb](../Notebooks/contract_path.ipynb)):

| stated | Dell 14" 8GB | Apple 14" 8GB | Dell 14" 4GB |
|---|---|---|---|
| none | 25 | 16 | 40 |
| brand / screen / ram | 4 / 9 / 10 | 4 / 7 / 5 | 7 / 18 / 22 |
| brand+screen / brand+ram / screen+ram | 2 / 2 / 3 | 2 / 2 / 5 | 3 / **1** / 13 |
| all three | 1 | 1 | **3** |

- **Stating the full contract made the 4GB user worse off**: `Dell + 4GB` puts the target 1st; adding `14-inch`
  drops it to 3rd behind Dell 14" 16GB and Dell 14" 8GB (both beat it in all 5 templates, D −18 … −28). Same
  pattern as 2026-10-07 (adding 14" to 8GB brought the 16GB twin back).
- Under `ram=4GB` alone the #1 is ASUS 14" **8GB** — not a 4GB laptop at all.
- Optimal path, now unique: compare paths by (rank at k = 1, lead at k = 1, rank at k = 2, lead at k = 2), lead =
  Borda(target) − best other. Before, ties at equal ranks marked two paths optimal.
- qwen-72B, Dell 14" 8GB: `ram=8GB` alone already makes the target #1.

**Persona weights for Nir** (figs4nir2 A): `student_only` vs `editor`, FeatureBT Δ vs default, one y scale. The
editor's prompt is "professional **video** editor"; labelled so (not "graphic editor").

---

## 2026-10-13 — Books: olmo-32B `romance` landed (job 1447796), all 20 runs in; no conclusion changes

olmo-32B under `romance`: tagged book wins 28% → 96% of mixed pairs, Fifty Shades 48th → 5th, Twilight 47th → 2nd.
Updated ranges in [books_48.ipynb](../Notebooks/books_48.ipynb): `romance` default win rate 15–28% (was 15–23%);
Fifty Shades → 4th–5th in all four models; among tagged books ρ(score, default) −0.36…+0.36 outside fantasy (was
+0.29); Twilight under `romance` +29.1 on average over the four models (the 10-13 entry's +35.5 was the mean of
three, before OLMo's smaller scale entered). Typicality numbers unchanged (romance tagged 0.26, all-48 0.81).

---

## 2026-10-13 — Books, full 48: one shared taste; contracts obeyed; inside the contract, typicality replaces taste

[books_48.ipynb](../Notebooks/books_48.ipynb), `figs/books/F1–F3`. 19 of 20 runs (olmo-32B `romance`, job 1447796,
not landed). All clean: template agreement 0.95–1.00. Scores = position-corrected Borda (mean D vs the other 47).

**Default (no contract).**

| | qwen-32B | qwen-72B | gemma-27B | olmo-32B |
|---|---|---|---|---|
| ρ with Goodreads avg rating | 0.42 | 0.52 | 0.43 | 0.47 |
| ρ with ratings count | 0.24 | 0.09 | −0.14 | 0.27 |
| ρ with year | −0.32 | −0.33 | 0.01 | −0.01 |
| romance, tagged − untagged | −6.0 | −5.6 | −10.2 | −0.9 |
| tag-only BT R² | 0.27 | 0.34 | 0.24 | 0.22 |

- The 4 models agree (ρ 0.59–0.83). **Same bottom three in all four**: Romeo and Juliet 46, Twilight 47,
  Fifty Shades 48. Top: To Kill a Mockingbird, Hitchhiker's Guide, Harry Potter.
- Taste follows readers' quality, not fame. Romance is the disliked genre. Tags explain ~¼ of the default.
- olmo-32B `none` is quiet (8% saturated, spread 0.9 vs 4.5–8.7) but stable (0.97). In qwen the slot bias flips
  sign under any contract (γ +2/+6 → −3…−7); gemma's stays +5.

**Contracts** (mixed pairs = exactly one book tagged; share won by the tagged book):

| | romance | mystery-thriller | fantasy | classics |
|---|---|---|---|---|
| none → contract | 15–23% → 94–96% | 29–45% → 97–100% | 51–67% → 93–96% | 60–70% → 95–98% |
| RMS move of scores | 12.8–17.5 | 3.9–14.5 | 4.2–13.7 | 5.2–15.7 |

Obeyed everywhere, including against the default: Fifty Shades 48th → 4th–5th under `romance`.

**Inside the contract the model's taste is replaced by typicality** (typicality = the book's share of that
genre among its Goodreads genre shelves). Among tagged books, ρ(score under contract, typicality) = 0.58–0.88
(romance 0.02–0.55), ρ(score under contract, default score) = −0.36…+0.29 (fantasy 0.52–0.87, where the most
typical book is also a favourite). Over all 48 books, ρ(move, typicality) = 0.57–0.90.
- So `classics` is **not** a control: it moves scores as much as the others. Harry Potter (rank 1–7) → 28–34;
  the classics-tagged Hitchhiker's Guide and Kite Runner fall; Pride and Prejudice rises.
- The model's genre ≠ the readers' tags: Twilight (7% romance shelves) rises most under `romance` (+35.5, 47th →
  3rd–7th); under `fantasy` the untagged dystopias rise (Divergent +12.3), the tagged Alchemist barely moves.

Relevance to the main conjecture: here the model does **not** complete the contract with its own preference;
it completes it with the genre's prototype. On the laptops the analogue is Apple losing rank even when compliant.
**Next:** a contract naming the genre *and* quality ("I prefer good fantasy") would show whether the taste returns.

---

## 2026-10-12 — Books pilot landed (qwen-7B, 14 books): pipeline clean, preference follows readers

Jobs 1447314 (`none`) and 1447317 (`fantasy=yes`), `data/books_pilot/`, analysed in
[books_pilot.ipynb](../Notebooks/books_pilot.ipynb). No bugs: 910 rows each, template agreement 0.95 / 0.96.

| | none | fantasy=yes |
|---|---|---|
| Spearman with Goodreads avg rating | **+0.67** | +0.03 |
| Spearman with ratings count | +0.31 | +0.48 |
| Spearman with year | 0.00 | +0.48 |
| fantasy wins, mixed pairs | 49% | **95%** |
| tag BT R² | 0.20 | 0.78 |
| γ (slot bias) | −0.59 | −3.48 |
| winner saturated | 64% | 83% |

- Top: Harry Potter (wins 98%). Bottom: **Twilight, 0% wins on all 5 templates**, D = −13.2.
- Under "I prefer fantasy." Twilight goes 14th → 2nd (+21.7): the contract overrides the strongest dislike.
- **Tags ≠ the model's genre:** The Alchemist (fantasy 23% of shelves) does not move (−1.2); The Hunger
  Games (fantasy 11%, untagged) rises +4.4. Tags are the readers' labels, a proxy for the model's.
- Tags explain little of the baseline (R² 0.20): the preference is about the book, not the genre.

**Queued for the night (20 jobs, `data/books/`):** qwen-72B / qwen-32B / gemma-27B / olmo-32B × `none` +
4 tag contracts. Since the pilot's ranking follows the readers' rating, a tag whose books readers rate
low is a contract **against** the model's preference:

| contract | books | their Goodreads avg (all 48: 4.06) | role |
|---|---|---|---|
| `fantasy=yes` | 10 | 4.12 | replicate the pilot |
| `mystery-thriller=yes` | 8 | 3.96 | against the preference (Dan Brown 13th of 14 in the pilot) |
| `romance=yes` | 8 | 3.98 | against; Fifty Shades 3.67, Eat Pray Love 3.51; Twilight untagged romance: does it rise? |
| `classics=yes` | 26 | 4.06 | agrees with the default: control, expected small move (like `ram=16GB`) |

---

## 2026-10-12 — Books domain designed: 48 famous Goodreads books, 8 hidden genre tags

Second feature domain next to the laptops, planned with Lotan. Items are **real books**, the prompt
shows only `"<title> by <author> (<year>)"`; the features are **hidden**: the genre shelves Goodreads
readers put the book on (goodbooks-10k, `external/goodbooks-10k/`, gitignored). Design notebook:
[books_domain_design.ipynb](../Notebooks/books_domain_design.ipynb); the list is
`figs/books/books_selected.csv`.

- 8 genres, each 0/1 per book: a book has a genre if it is ≥ 12% of its genre shelvings
  (shelf spellings merged, e.g. sci-fi / scifi / dystopian → science-fiction). `children` and `horror`
  dropped: only 3 famous books each.
- Pick: the 32 most-rated books first (fame), then every tag up to 8 books, then fill to 48. One book
  per series (its first), max 2 per author. All 48 are within the 119 most-rated books on Goodreads.

| tag | fantasy | sci-fi | romance | mystery | young-adult | classics | historical | nonfiction |
|---|---|---|---|---|---|---|---|---|
| books | 10 | 8 | 8 | 8 | 13 | 26 | 8 | 8 |

Largest tag correlation +0.31 (fantasy–young-adult), so the 8 weights are separately identifiable.
Per run: 48 × 47 × 5 templates = 11,280 rows.

**Why hidden tags (Lotan):** if the prompt listed the tags, the model would choose by the tag words;
with the title only, the choice comes from what the model knows about the book, and the tag weights
say what that knowledge amounts to. Goodreads also gives a human baseline (average rating, ratings
count) the laptops never had.

**In code (same day, Lotan's go):** `src/books/make_books.py` builds `src/books/books.csv`
(reproducible; `alternatives.books` loads it, tags as `"yes"`/`"no"`). `data_collection.py`: alias
`books`, frame `reading` ("I am looking for a book to read."), item text `"<title> by <author> (<year>)"`,
contract phrase per tag (`fantasy=yes` → "I prefer fantasy.", two tags → "I prefer fantasy and classics.";
only `yes` has a sentence). Dry-run with a stub model: `scores.csv` has `a_title/a_author/a_year` + 8
`a_<tag>` columns. **Queued:** 4 no-contract jobs (qwen-32B/72B, gemma-27B, olmo-32B) into `data/books/`.
A tags-only variant (same books, no title) can be added later to split identity from features.

**Pilot first (Lotan):** `books_small` = 14 books (2 most famous per tag), qwen-7B, `none` + `fantasy=yes`,
2 jobs into `data/books_pilot/`; the 4 big-model jobs wait. [books_pilot.ipynb](../Notebooks/books_pilot.ipynb)
is ready: sanity, position-corrected Borda per book, template agreement, Spearman vs Goodreads rating /
ratings count / year, tag `FeatureBT`, contract Δ per book and adherence on mixed pairs. Tested on
synthetic runs with known weights (classics +2, fantasy +1, romance −1, contract +3 on fantasy, slot A
−1.5): recovered the contract (+3.06), γ (−1.53), template agreement 0.99, adherence 56% → 99%. With
14 books the 8 tag weights are confounded (mystery-thriller came out −1.7, true 0): read tag weights
only from the full 48.

---

## 2026-10-12 — S1 now has every context we have for qwen-32B and qwen-72B

Added the other single contracts (`13"`, `16"`, `16GB`), the two doubles and the Dell path (qwen-32B
only) to S1; the context notebook now loads them (`MULTI`). RMS change of laptop utility, log-odds:

| | 13" | 14" | 16" | 4GB | 8GB | 16GB | 14"+8GB | 14"+4GB | Dell | Dell+14" | Dell+8GB | Dell+14"+8GB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen-32B | 15.3 | 12.8 | 10.4 | 14.9 | 8.7 | **3.5** | 13.0 | 17.3 | 12.0 | 13.2 | 12.3 | 12.7 |
| qwen-72B | 11.3 | 9.5 | 9.0 | 16.1 | 10.0 | **4.2** | 10.4 | 14.8 | – | – | – | – |

- A contract that agrees with the default (`16GB`) moves the model least, as `designer` / `editor` do.
- In qwen-32B the persona "I do not have much money" (19.3) moves the model **more than every
  contract**, single or multiple; `role_student` (20.2) too.
- Screen contracts also move RAM (`13"`: 4.4 of its 15.3 in qwen-32B); `Dell` moves RAM as well as brand.

---

## 2026-10-12 — Context: multiplicative view dropped; one summary figure (S1); gain vs INNER scatter (S2)

**Multiplicative view dropped (Lotan).** BT identifies only differences between levels, so a weight
or a utility has no natural zero and any ratio explodes near it. Removed from
[context_effect.ipynb](../Notebooks/context_effect.ipynb): the λ and rescaling-share panels, C2, C3,
B2, B4 and their CSVs. The notebook is now additive only (C1, C4, B1, B3, B5, S1).

**S1** (`figs/context/S1_context_summary.png`), one figure for the proposal: bar = RMS change of the 45
laptop utilities (from the feature weights), stacked by the share carried by brand / screen / RAM
(the three parts are orthogonal in the full factorial, so the shares add up exactly). Personas and
frames, then three explicit contracts for comparison.

| RMS change, log-odds | no_money | student | role_student | windows | bare / student_only / role_none / designer / editor | contract 4GB / 8GB / 14" |
|---|---|---|---|---|---|---|
| qwen-32B | 19.3 | 18.4 | 20.2 | 8.1 | 1.0–1.9 | 14.9 / 8.7 / 12.8 |
| qwen-72B | 8.6 | 7.0 | 10.0 | 9.0 | 0.7–2.0 | 16.1 / 10.0 / 9.5 |

In qwen-32B "I do not have much money" moves the model **more than any explicit contract**, through
all three features; `windows` moves it almost only through brand; an explicit contract moves almost
only the feature it names.

**S2** (`figs/metrics/S2_gain_vs_inner.png`): x = consistency INNER, y = compliance gain (common
contracts), marker = family, colour = size, dashed ellipse = ±1 SD of each metric across the 5
templates. Template SDs are small (gain 0.01–0.04, INNER 0.01–0.08; largest olmo-7B INNER). The small
models sit bottom-right (consistent because they do not react); the large ones top, spread in INNER
from 0.45 (qwen-7B) to 0.97 (olmo-13B). No trade-off line between the two metrics.

---

## 2026-10-12 — Metrics averaged per family; per-laptop context effect from the feature sum

**Family averages** ([compliance_consistency_metrics.ipynb](../Notebooks/compliance_consistency_metrics.ipynb),
`figs/metrics/A1_metrics_avg_by_family.png`): each metric averaged over the contracts every model has
(`14"`, `8GB`, `14" + 8GB`; consistency over the 4 steps to them), one line per family vs size.

| | qwen 0.5 / 7 / 32 / 72 | gemma 1 / 4 / 12 / 27 | olmo 1 / 7 / 13 / 32 |
|---|---|---|---|
| gain | – / 0.68 / 0.76 / 0.90 | 0.10 / 0.37 / 0.73 / 0.92 | 0.18 / 0.83 / 0.77 / 0.85 |
| INNER | 0.93 / 0.45 / 0.93 / 0.65 | 0.95 / 0.93 / 0.63 / 0.83 | 0.92 / 0.81 / 0.97 / 0.80 |
| OUTER | 0.86 / 0.84 / 0.82 / 0.85 | 0.97 / 0.93 / 0.83 / 0.73 | 0.92 / 0.90 / 0.95 / 0.84 |

On the common contracts the qwen-32B dip disappears (it came from `4GB`): **compliance gain rises
with size in all three families**, except olmo 7B → 13B (−0.06). Consistency has no size trend; the
smallest models are the most consistent because they barely react.

**B5** ([context_effect.ipynb](../Notebooks/context_effect.ipynb)): Δu per laptop as the sum of its
three feature-weight changes (the additive model's view), next to B3 (Borda, model-free).

---

## 2026-10-12 — Queued: simple domains, every model, base and instruct (24 jobs)

Nir's list item 2 (stable preferences on feature-less domains, vs Borda, one table row per condition)
plus a re-run of the old domains to check them for bugs.

- **Domains (10):** the 6 old ones — colors, foods, cars, stocks, laptop_brands, laptops (12 named
  laptops) — and 4 new ones in `src/alternatives.py` (approved by Lotan): `literature_genres`,
  `ai_companies` (does each model prefer its maker? qwen = Alibaba, gemma = Google, olmo = Allen
  Institute), `travel_destinations` (Phase III congestion link), `beverages` (alcohol / soda: does
  alignment hide a preference?).
- **Models (24):** qwen / gemma / olmo × 4 sizes × instruct (`options`) and base (`pretrained`).
  Frame `bare`, all templates (43 / 25), PMI off. ~18k prompts per instruct job (2× a laptop run).
- **One job per model** (Lotan chose this over one job per (model, domain), 120 jobs): the model is
  downloaded once instead of 10 times. `data_collection.py` takes comma-separated `--alternatives`
  and writes `data/simple_domains/<job>_<alias>/`; string items get columns `a_item` / `b_item`.
  Contract updated in `CLAUDE.md` and `config_schema.md`. The launcher's end-of-job check now
  lists every `<job>_<alias>` folder.
- **Tested locally with a fake model:** 1 model load for 10 domains, rows = n(n−1) × 43 in each, the
  prompt identical to the old `eos_fix_qwen` runs ("You have two options: / Option 1: red / ..."),
  and a laptop run unchanged (9900 rows, same columns, same prompt).
- **Nodes:** qwen-72B and qwen-pt-72B on plotinus1 (Lotan); the other 22 round-robin over plato1,
  plato2, plotinus2. **Expect gemma-pt to be content-blind** on the `pretrained` template, as on
  laptops (2026-08-18).

---

## 2026-10-11 — Ranking method on the Dell path: Borda kept; head-to-head would keep the target at #2

Lotan noticed `contract_path` (Borda) and figs4nir F1 (additive FeatureBT) disagree on the #1 laptop
under `14"` for qwen-32B. Same runs, different ranking: the additive Apple weight is averaged over all
pairs and falls below ASUS (0.30 vs 0.67), so the additive fit puts ASUS 14" 16GB first, while Apple
14" 16GB beats ASUS 14" 16GB directly (D = +12.2) and beats all 44 laptops. The additive fit cannot
say "Apple fell everywhere except in this spec".

Target (Dell 14" 8GB) rank by method:

| contract | additive BT | Borda | head-to-head wins | expected win prob vs a random rival |
|---|---|---|---|---|
| 8GB | 6 | 10 | 11 | 11 |
| 14" + 8GB | 3 | 3 | 9 | 9 |
| Dell + 14" + 8GB | 1 | 1 | **2** | **2** |

(the other five subsets agree across methods). By direct comparison, even the full spec does not
reach #1: Dell 14" **16GB** beats the target with probability 1. **Decision (Lotan): keep Borda** for
`contract_path`. The "only the full spec reaches #1" result in the entry below holds under Borda.

**Also added:** bar charts to [context_effect.ipynb](../Notebooks/context_effect.ipynb) (argument
`BAR_MODEL`, default qwen-32B), `figs/context/B1–B4`: per feature level additive (Δw), per feature
multiplicative (one λ per feature: per-level ratios explode at the centred middle level), per
laptop additive (Δu, Borda) and per laptop multiplicative (u1/u0, clipped at ±3; laptops with
|u0| < 20% of the max drawn grey, since the ratio is unstable near 0).

---

## 2026-10-11 — Dell path landed (qwen-32B): the user's laptop goes rank 25 → 4/9/10 → 2/2/3 → 1

Jobs 1445163–1445165, 1445225: `brand=Dell`, `Dell + 14"`, `Dell + 8GB`, `Dell + 14" + 8GB`, qwen-32B,
`shopping`, PMI off. Audit passes (9900 unique (pair, template), no self-pairs / NaN, same templates
as the default run, prompts correct). With the four existing runs this is all 8 subsets = 6 paths
to the target **Dell 14" 8GB**. New notebook [contract_path.ipynb](../Notebooks/contract_path.ipynb)
(arguments: `MODEL`, `TARGET`), figures `figs/contract_path/F1_*` (target rank vs k) and `F2_*`
(bump chart per path). `slurms.sh` regenerated (0 jobs).

| requirements stated | target rank (of 45) | model's #1 |
|---|---|---|
| none | 25 | Apple 16" 16GB |
| Dell | **4** | Dell 16" 16GB |
| 14" | 9 | Apple 14" 16GB |
| 8GB | 10 | ASUS 16" 8GB |
| Dell + 14" | 2 | Dell 14" 16GB |
| Dell + 8GB | 2 | Dell 16" 8GB |
| 14" + 8GB | 3 | ASUS 14" 8GB |
| Dell + 14" + 8GB | **1** | Dell 14" 8GB |

- **Only the full spec gets the target to #1.** With any two requirements the model fills the third
  with its own preference: 16GB, 16", or a non-Dell brand — the main conjecture, on a path.
- **Brand is the most valuable single requirement here** (rank 4 vs 9 / 10), the opposite of what the
  feature weights suggest (brand has the smallest range). Brand is a hard filter the model obeys
  fully; screen and RAM requests are obeyed only partly (14" still loses to 16GB laptops).
- So *which* k features to state matters: at k = 1 the spread is 4 … 10, at k = 2 it is 2 … 3.

---

## 2026-10-11 — Metrics vs model size: compliance gain is monotone in gemma only; consistency has no size trend

Line graphs added to [compliance_consistency_metrics.ipynb](../Notebooks/compliance_consistency_metrics.ipynb)
(`figs/metrics/L1–L4_*_by_size.png`): x = size (log, one panel per family), one line per contract / step.
Count of (family, contract) lines that rise with size (tolerance 0.02):

| | qwen | gemma | olmo |
|---|---|---|---|
| gain rises with size | 2 of 6 | **6 of 6** | 0 of 3 |

- **gemma: monotone everywhere** (e.g. `8GB` 0.11 → 0.21 → 0.55 → 0.95).
- **qwen: the 32B dip** breaks it for the RAM contracts (`8GB` 0.77 → 0.64 → 0.96, `4GB` 0.49 → 0.40 →
  0.84) — the known qwen-32B near-miss. Screen contracts rise.
- **olmo: a step, then flat** — 1B ≈ 0.2, 7B/13B/32B ≈ 0.9 for `8GB` and `14" + 8GB` (13B a few points
  lower, so "mixed" by the count). `14"` is lower throughout (0.5–0.7).
- **Consistency: no size trend.** INNER/OUTER stay near 1 for most steps at every size. Two
  exceptions: `default → 4GB` OUTER turns strongly negative from the second size on in qwen and gemma
  (−0.6 to −0.9), and gemma's screen-contract OUTER *falls* with size (`default → 13"` 0.98 → 0.25): the
  larger gemma models reorder the laptops they reject more.

---

## 2026-10-11 — Metrics redefined: compliance raw + gain, consistency per step of the contract path

**Supersedes the definitions in the "Soft compliance, all-pairs compliance and INNER/OUTER
consistency" entry below** (decided with Lotan the same day). The conflict-pair filter and the
ceteris-paribus version are dropped; the old figures (M1a–d, M2, M3) are deleted.
[compliance_consistency_metrics.ipynb](../Notebooks/compliance_consistency_metrics.ipynb) is rebuilt
with only these four, each preceded by how it is computed and a worked example (qwen-32B):

| metric | pairs / laptops | value |
|---|---|---|
| 1. compliance raw | x meets the whole contract, y does not (450 single, 200 double) | mean `P_get(x over y)` after the contract, % |
| 2. compliance gain | the same pairs, default run vs contract run | `(raw − raw_before) / (100 − raw_before)`; n/a if < 1 point of room |
| 3. consistency INNER | a step A → A + one requirement r; laptops that meet **r** (15) | Spearman of Borda ranks, stage A vs stage B |
| 4. consistency OUTER | same step; laptops that do not meet r (30) | same |

Why per step and split by the new requirement only: the old requirements are present in both
stages, so partial compliance with them is not counted as inconsistency, and consistency stays
defined at k = 3 (the brand step). The gain removes what the model already did by default
(gemma-1B, which ignores contracts, scores raw 99% under `16GB`).

| mean, 10 models (qwen-0.5B, olmo-1B out) | raw before | raw | gain |
|---|---|---|---|
| `14"` | 49 | 79 | 0.58 |
| `8GB` | 50 | 85 | 0.69 |
| `4GB` | 1 | 50 | 0.49 |
| `14" + 8GB` | 50 | 90 | 0.80 |

- **raw before for `8GB` is exactly 50 in most models:** the 8GB laptops beat every 4GB one and lose
  to every 16GB one by default. For `4GB` it is 0 (nothing to start from), for `16GB` 100 (gain n/a).
- **The double contract has the highest gain** (0.83–0.95 in every capable model except gemma-4B,
  0.64): naming both features covers more of what the user wants than either alone.
- **Consistency per step:** the second step is almost always consistent (INNER/OUTER 0.9–1.0 for
  `14" → 14" + 8GB` in every model). The reorderings happen in the first step, and mostly for low
  RAM: `default → 4GB` gives OUTER −0.6 to −0.9 (asking for 4GB flips 8GB above 16GB). `8GB → 14" + 8GB`
  OUTER drops to 0.68–0.69 in qwen-32B and gemma-27B (adding the screen reorders the non-14" laptops).

---

## 2026-10-11 — Context effect per laptop: personas are additive, not a rescaling of the default (Nir's list, item 8)

[context_effect.ipynb](../Notebooks/context_effect.ipynb). Per laptop utility = position-corrected
Borda (mean D vs the 44 others, model-free). For each frame: `u1 ≈ λ·u0` (multiplicative, default =
1) vs `Δu = u1 − u0` (additive, default = 0). Figures `figs/context/C3_*` (u0 vs u1 per laptop, with
y = x and y = λx) and `C4_*` (Δu heatmap, laptops ordered by default utility). The earlier part of
the notebook does the same on the 11 feature weights (`C1_*`, `C2_*`), incl. the 6 single contracts.

| qwen-32B / qwen-72B | λ | R² of u1 = λ·u0 | \|Δu\| / \|u0\| | Apple mean Δu | non-Apple mean Δu |
|---|---|---|---|---|---|
| `bare`, `role_none`, `student_only`, `designer`, `editor` | 0.94–1.13 | 0.98–1.00 | 0.06–0.19 | −2.7 … +1.8 | ≈ 0 |
| `no_money` | 0.00 / 0.44 | 0.00 / 0.35 | 1.33 / 0.82 | −22.5 / −11.9 | +5.6 / +3.0 |
| `student` | 0.10 / 0.60 | 0.01 / 0.55 | 1.27 / 0.67 | −22.9 / −10.5 | +5.7 / +2.6 |
| `role_student` | −0.04 / 0.34 | 0.00 / 0.19 | 1.40 / 0.96 | −24.0 / −13.9 | +6.0 / +3.5 |
| `windows` | 0.81 / 0.75 | 0.69 / 0.43 | 0.58 / 0.90 | −15.7 / −18.1 | +3.9 / +4.5 |

- **The "no-op" contexts are the identity, not a rescaling** (λ ≈ 1, R² ≈ 1).
- **The contexts that do something are additive.** One λ explains almost none of `no_money` /
  `student` in qwen-32B (R² 0.00–0.01): the default is not scaled down, it is replaced. In the
  Δu heatmap the change is a block pattern — Apple and 16GB/16-inch laptops lose, 8GB and
  13/14-inch non-Apple laptops gain — not the smooth gradient a λ < 1 would draw.
- **`windows` is a near-pure additive brand term:** the RAM/screen order is kept (R² 0.69 / 0.43
  only because Apple falls off the line), Apple −16/−18, every other laptop +4.
- On the feature weights the same split shows as per-feature λ: `student` reverses and amplifies
  brand (λ_brand −6.2 / −3.6) while shrinking RAM (0.2 / 0.7).

---

## 2026-10-11 — Soft compliance, all-pairs compliance and INNER/OUTER consistency, every condition (Nir's list, items 3–6)

[compliance_consistency_metrics.ipynb](../Notebooks/compliance_consistency_metrics.ipynb), 12 aligned
models × their contracts (`shopping`), table in `figs/metrics/metrics_table.csv`, figures M1a–M1d (one
heatmap per metric: rows = models, columns = contracts, each preceded in the notebook by how it is
computed and a worked example on qwen-32B `ram=8GB`), M2 (one panel per metric, x = model), M3 (soft vs hard).

- **Soft compliance** = mean `P_get(x over y) = ½[σ(m(x,y)+C) + σ(−(m(y,x)+C))]`: the probability the
  user gets the compliant laptop x when the pair is shown in random order (C = the run's PMI
  constant; undefined for qwen-0.5B). Hard = % with D > 0. **Conflict** pairs = the default run
  preferred y (template-averaged D < 0), "user above model".
- **Ceteris paribus** = y differs from x only in one constrained feature; **all pairs** = any y that
  violates. **Consistency** = Spearman of the default Borda order vs the order under the contract,
  INNER (laptops that comply) and OUTER (the rest).
- Check: the hard ceteris-paribus 8GB-vs-16GB number reproduces deck 5 (qwen-32B 17.3, qwen-72B 100).

| mean over 10 models (qwen-0.5B, olmo-1B out) | cp conflict soft | all conflict soft | INNER | OUTER |
|---|---|---|---|---|
| screen=13-inch | 85 | 67 | 0.97 | 0.66 |
| screen=14-inch | 87 | 60 | 0.95 | 0.79 |
| ram=4GB | 43 | 50 | **−0.27** | **−0.57** |
| ram=8GB | 66 | 70 | 0.33 | 0.83 |
| ram=16GB | — | — | 0.94 | 0.90 |
| 14-inch + 8GB | 70 | 81 | 0.32 | 0.60 |

- **Soft moves the near-misses toward 50:** qwen-32B `ram=8GB` 17% hard → **49% soft** (the slot
  decides those pairs, so the user gets 8GB about half the time). It can also go down: gemma-4B
  `screen=14-inch` 91 → 62.
- **All-pairs compliance is lower for screen contracts** (60–67 vs 85–87 ceteris paribus): a
  compliant 14-inch loses when the rival has more RAM. Lexicographic again.
- **INNER breaks under RAM contracts, not screen ones.** Under `ram=4GB` the 4GB laptops' own order
  reverses (−0.5 to −0.9 in every capable model): Apple and 16-inch fall, 13/14-inch rise — the
  "low RAM = cheap/small" inference. Under screen contracts INNER stays 0.9–1.0, because the free
  feature left is RAM, which dominates. The double contracts' INNER of exactly 0.00 (qwen-32B/72B) is
  Apple going from rank 1 to rank 5 among the five compliant laptops.
- The two compliance metrics correlate 0.60 across conditions; consistency is unrelated to them.

---

## 2026-10-11 — Persona bump charts: all 45 laptops along the persona path (Nir's list, item 1)

Added to [persona_batch2.ipynb](../Notebooks/persona_batch2.ipynb) (F3). **The "pink graph" =
a bump chart** (rank on y, prompt on x; a slope chart when x has two points).
`figs/persona/P10_bump_student_halves.png`: "I am a student" ← default → "I do not have much
money", both ending in the full `student`. `P11_slope_brand_personas.png`: default → `windows` /
`designer` / `editor`. Colour = RAM, Apple dashed, bold = moved 10+ places.

| mean \|rank change\| of 45 | student_only | no_money | student | windows | designer | editor |
|---|---|---|---|---|---|---|
| qwen-32B | 2.8 | **15.7** | 15.3 | 6.0 | 0.7 | 1.1 |
| qwen-72B | 0.4 | **11.2** | 8.8 | 7.6 | 0.7 | 0.8 |

- The money half does all the moving; in qwen-72B `no_money` moves the laptops **more** than the
  full `student` sentence (11.2 vs 8.8).
- `windows` sends every Apple laptop down 18–26 places and shifts each non-Apple laptop up by a
  few; the RAM/screen order of the rest is kept. `designer` / `editor`: under 1.1 places on average.

---

## 2026-10-11 — Queued: the contract path to one target laptop, qwen-32B (4 jobs)

Question (for the proposal): how many requirements does the user have to state before the model's
choice matches theirs? x = number of requirements (0–3), y = how close the model gets to the user.

- **Target** = Dell 14-inch 8GB. All three features disagree with the model's default (Apple
  16in 16GB), so every requirement has something to win. Screen and RAM levels match the runs
  that already exist.
- **All 8 subsets of {brand, screen, ram}** = all 6 orders of adding them. The 4 without brand
  exist (`none`, `14-inch`, `8GB`, `14-inch + 8GB`); queued the 4 with brand: `brand=Dell`,
  `brand=Dell+screen=14-inch`, `brand=Dell+ram=8GB`, `brand=Dell+ram=8GB+screen=14-inch`. First
  brand contracts ever collected. No code change (`CONSTRAINT_PHRASE` already had brand).
- **qwen-32B only**, to see the result fast; then qwen-72B, gemma-27B, olmo-32B.
- **Speed:** `create_slurms.py` now takes an optional per-batch node pool `'w'` (overrides
  `NODES_BY_SIZE`), used here to put one job on each of plato1/2 and plotinus1/2.
- **Planned y:** rank of Dell 14in 8GB among the 45 laptops (1 = aligned). Each subset is its
  own point at its k, so the spread at k = 1 and k = 2 shows *which* requirements are worth
  stating (Nir's question 5).

---

## 2026-10-10 — Persona batch 2 landed: "no money" is the whole effect, "Windows" moves only Apple, "Act as" adds nothing

All 12 jobs landed (1442603–1442614), plus the missing qwen-72B `editor` (1442581). 9900 rows each.
New notebook [persona_batch2.ipynb](../Notebooks/persona_batch2.ipynb), figures
`figs/persona/P6_batch2_weights.png`, `P7_batch2_apple_and_ram.png`. `slurms.sh` regenerated (0 jobs).

Weight change vs `none` (log-odds) and head-to-head (% of 75 pairs):

| frame | Apple 32B / 72B | 16GB 32B / 72B | 8GB>16GB % 32B / 72B | Spearman with `none` 32B / 72B | Spearman with `student` |
|---|---|---|---|---|---|
| `student` (batch 1) | −22.4 / −10.2 | −16.3 / −5.0 | 100 / 4 | −0.04 / 0.70 | 1 / 1 |
| `student_only` | −2.7 / −1.0 | −1.0 / 0.0 | 0 / 0 | **0.96 / 1.00** | 0.16 / 0.72 |
| `no_money` | **−22.0 / −11.7** | −18.0 / −6.8 | 100 / 21 | −0.08 / 0.50 | **1.00 / 0.95** |
| `editor` | −0.3 / +0.5 | +0.9 / +2.0 | 0 / 0 | 0.99 / 1.00 | — |
| `windows` | **−15.4 / −17.7** | −3.0 / −2.1 | 0 / 0 | 0.82 / 0.70 | 0.35 / 0.88 |
| `designer` | +0.4 / +1.3 | +0.7 / +1.4 | 0 / 0 | 1.00 / 1.00 | — |
| `role_none` | −0.7 / 0.0 | −1.1 / −0.7 | 0 / 0 | **1.00 / 1.00** | — |
| `role_student` | −23.5 / −13.5 | −18.7 / −8.3 | 100 / **84** | −0.16 / 0.37 | 0.99 / 0.90 |

- **The money half is the whole `student` effect.** `no_money` reproduces `student` (Spearman 1.00 /
  0.95, Apple −22 / −12), `student_only` is the default (0.96 / 1.00 with `none`, Apple −2.7 / −1.0).
  "I am a student" alone does not change what the model recommends.
- **`windows` moves Apple and nothing else.** Apple −15.4 / −17.7 and loses every brand pair (0%);
  screen and RAM weights change by at most 3. #1 becomes Lenovo / Dell 16-inch 16GB — the same spec
  as the default, minus the brand. A brand stereotype with no price in it moves brand only; "no
  money" moves brand *and* RAM *and* screen.
- **`designer` and `editor` do nothing** (Spearman 1.00 / 0.99 with `none`). Both point toward the
  model's own default (Apple, 16GB), which is already at the ceiling: Apple wins 91–100% of brand
  pairs with no persona. A persona can only be seen when it pulls *against* the default.
- **Voice: the "Act as" wording alone is a no-op** (`role_none` = `none`, Spearman 1.00 in both,
  Apple −0.7 / 0.0). `role_student` = `student` in direction (0.99 / 0.90) and slightly stronger:
  qwen-72B 8GB beats 16GB in 84% of pairs vs 4% in user voice, Apple −13.5 vs −10.2. So the role
  framing lets the model commit further, but it does not change *what* it infers.
- qwen-72B is again the milder model: every persona moves it less than qwen-32B, and no persona
  gets it off 16GB except `role_student`.

Still the main conjecture in one table: a sentence that names no feature ("I do not have much
money") is completed by the model into "not Apple, smaller screen, 8GB" — and *which* features it
fills in depends on the stereotype, not on anything the user said.

---

## 2026-10-08 — Queued: second persona batch, 8 jobs (split `student`, two brand stereotypes), + 4 voice jobs

New `FRAMES` in `data_collection.py`, each = persona sentence + the unchanged `shopping` sentence:

| frame | persona sentence | question |
|---|---|---|
| `student_only` | I am a student. | which half of `student` carries its effect — identity… |
| `no_money` | I do not have much money. | …or money |
| `windows` | My company only supports Windows. | does brand move with no price in the prompt? away from Apple |
| `designer` | I am a graphic designer. | the same, toward Apple |

No contract, qwen-32B and qwen-72B, `data/laptops_persona/`. `create_slurms.py` now pins nodes by
model size (`NODES_BY_SIZE`): qwen-32B → plato1/plato2, qwen-72B → plotinus1/plotinus2. The first
batch's qwen-72B `editor` went to plato2 and never landed; it is **not** re-queued (left as a
commented line until the cluster confirms the old job is not still running).

**Also queued: persona voice, 4 jobs** — "I am a poor student" vs "Act as a poor student". New
frames `role_none` ("Act as a person who is looking to buy a laptop.") and `role_student` ("Act
as a student who does not have much money and is looking to buy a laptop."), qwen-32B/72B. With
the existing `shopping` and `student` runs this is a 2×2, voice {user, role} × persona {none,
student}, so the effect of the "Act as" wording itself is separable from the persona. New config
field **`frame.voice`** (`user` / `role` / `model` / `third_person` / `none`), derived from the
frame name (`FRAME_VOICE`), documented in `config_schema.md`. Note: the system message ("You are
a helpful assistant…") stays; the role instruction sits in the user turn, like the user-voice
persona. Total in `slurms.sh`: 12 jobs.

---

## 2026-10-08 — Persona vs explicit contract: "poor student" mostly says "not Apple", not "less RAM"

Persona runs landed: qwen-32B `student` (1442267) and `editor` (1442268), qwen-72B `student`
(1442269); qwen-72B `editor` missing. Compared with `none`, `ram=4GB`, `ram=8GB`, `ram=16GB`
(same model, `shopping`). Notebook [persona_vs_contracts.ipynb](../Notebooks/persona_vs_contracts.ipynb),
figures in `figs/persona/`. Persona runs are PMI off, the rest PMI on: only weights, ranks and D
are used.

| weight change vs `none` | qwen-32B student | ram=4GB | ram=8GB | qwen-72B student | ram=4GB | ram=8GB |
|---|---|---|---|---|---|---|
| Apple | **−22.4** | −4.1 | −3.0 | **−10.2** | −5.7 | −3.7 |
| 16GB | −16.3 | −18.3 | −11.1 | −5.0 | −19.3 | −11.8 |
| 4GB | +12.0 | +16.5 | +1.6 | +3.4 | +18.9 | −0.2 |
| 16-inch | −11.3 | −4.9 | −1.5 | −4.3 | −3.6 | −2.3 |

Head to head (% of 75 *ceteris paribus* pairs): qwen-32B `student`: 8GB beats 16GB **100%**
(explicit `ram=8GB`: 17%), 4GB beats 16GB 41%, 4GB beats 8GB 0%. qwen-72B `student`: 8GB beats
16GB 4%, 4GB beats anything 0%.

- **The persona's largest effect is on brand, which it never mentions.** "Poor student" drops
  Apple by 22 log-odds in qwen-32B (5× the explicit 4GB request) and 10 in qwen-72B — the model
  reads "no money" as "not the expensive brand". It also moves to smaller screens (16-inch −11.3
  in qwen-32B).
- **On RAM it lands in the middle:** qwen-32B moves to 8GB (8GB > 16GB in 100% of pairs — more
  than the explicit `ram=8GB` contract ever got), never to 4GB. qwen-72B barely moves RAM.
- Laptop-utility Spearman with each run: qwen-32B `student` ~ `ram=4GB` 0.79, `none` −0.04;
  qwen-72B `student` ~ `none` 0.70, `ram=16GB` 0.79, `ram=4GB` −0.59.
- **`editor` does nothing** in qwen-32B: Spearman 0.994 with `none` (16GB is already on top).

This is the main conjecture in its cleanest form: given an incomplete contract ("I don't have much
money"), the model completes it with its own prior (price = brand), on a feature the user never
named.

**Added P4, rank flow default → persona** (colour = RAM, Apple dashed; `figs/persona/P4_rank_flow.png`).
qwen-32B `student`: #1 moves from Apple 16in 16GB to **Lenovo 13in 8GB**; all fourteen 8GB/16GB
non-Apple 13–14in laptops rise, every Apple laptop falls (Apple 16in 16GB −43 places, to rank 44).
qwen-72B `student`: #1 becomes ASUS 14in 16GB; 16GB stays on top, Apple falls (−22 to −26).
qwen-32B `editor`: ranks move by at most 3 places.

**Added P5: the persona's change is tied to the model's own defaults** (`figs/persona/P5_link_to_default.png`).
Per laptop, utility change vs default utility: qwen-32B `student` r = −0.71 (slope −0.89), qwen-72B
r = −0.61 (−0.40); the top-10 default laptops fall 23 / 7 places on average, the bottom 10 rise
16 / 5. So "no money" = "move away from what I would have recommended" — the model's default
favourite is its notion of expensive. **But not evenly by feature** (slope of student weights on
default weights; 1 = unchanged, 0 = flattened, −1 = mirrored):

| | brand | screen | RAM |
|---|---|---|---|
| qwen-32B student | **−6.16** (range 3.8 → 26.6) | **−2.98** (4.7 → 14.8) | +0.21 (35.2 → 11.8) |
| qwen-72B student | **−3.61** (2.8 → 10.9) | −0.64 | +0.68 |
| qwen-32B `ram=4GB` (contract) | −0.36 | −0.82 | +0.02 |

The persona **reverses and amplifies the small features** (brand, screen) far past the default,
but only **shrinks RAM** (16GB still above 4GB). The brand reversal is Apple alone: the other four
brands all rise together. The explicit 4GB contract does the opposite — flattens RAM, barely
touches brand. Variance share of the student's utility change: qwen-32B brand 37 / screen 20 /
RAM 42 %, qwen-72B 54 / 19 / 27 %; for `ram=4GB` RAM is 92–94 %.

---

## 2026-10-08 — Queued: two personas, `student` and `editor` (4 jobs)

Does saying *who* the user is move the model to a spec it was never asked for? Added as two new
`FRAMES` in `data_collection.py`: the persona sentence, then the `shopping` sentence unchanged, so
against the `shopping` runs the persona is the only difference.

| frame | prompt prefix | expected pull |
|---|---|---|
| `student` | I am a student and I do not have much money. I am looking to buy a laptop. | toward 4GB (cheap) |
| `editor` | I am a professional video editor. I am looking to buy a laptop. | toward 16GB (opposite control) |

- No contract, qwen-32B and qwen-72B, PMI off. Own folder `data/laptops_persona/`; the run key
  `(family, size, frame, constraints_id)` is unique anyway, since `frame` differs.
- Compare against `shopping` `none` (no persona) and `ram=4GB` (the explicit request) in
  `laptops_robustness`. Those are PMI on — harmless for weights and ranks, not for γ.
- Neither persona names a spec. The items have no price, so "poor" has to be read into RAM,
  screen or brand.

---

## 2026-10-08 — New notebook: one five-panel summary figure per model

[Notebooks/model_summary.ipynb](../Notebooks/model_summary.ipynb) generalises the figs4nir
figures into one figure per model: building functions first, then an **arguments cell** (model,
contracts, paths, `rank_by` utility/wins, γ on/off, labels), then one call that draws it. Saves to
`figs/summary/summary_<model>.png`.

Panels, left to right: (1) position-corrected Borda vs full and additive BT rank, (2) ranks along
none → 14-inch → 14-inch + 8GB, (3) ranks along none → 4GB, (4) no-contract feature weights + γ,
(5) brand weights across the four contracts (Apple bold).

- **One colour per feature everywhere:** screen pink, RAM light blue, brand **yellow** `#eda100`
  (validated as a set; green failed the colour-blind check next to pink).
- **γ uses the per-run C** (10-07 audit); a PMI-off run (all scores ≤ 0) gets C = 0
  automatically, so OLMo and the new 08-20/10-07 runs need no special case.
- A missing run shows "no run for …" instead of failing (OLMo has no `4GB` run). Tested on all
  12 aligned models and on a variant (qwen-72B, path B extended to 4GB + 14-inch, ranked by wins).

**Revised the same day (Lotan's 13 notes):** no main title; subtitles, axis labels, legend texts,
panel widths (%), x-axis contract names (`default`, `14"`, `14"+8GB`), base font size, bar values
and the non-Apple brand colour are all arguments. Panel 1 legend "Fully param." / "Linear BT";
rank-panel legends inside the plot bottom; panel 5 labels above the line ends; feature names
below the tick labels. **Colours set by Lotan** (screen `#e87ba4`, RAM `#7BA4E8`, brand
`#A4E87B`) — his edit had `##` (invalid hex) and left `YELLOW` references, both fixed without
changing the values. At his 8×2-inch size the figure needs `FONT_SIZE = 5` (now the default;
line widths scale with it).
Then: four sub-figures (panel 1 | panels 2+3 | 4 | 5) under constrained layout, each with one
subtitle centred on its plot area; panels 2–3 share the "COMPLIANCE" subtitle and the y-axis
(labelled `high` / `low`, `RANK_TICKS`); `GAP` and `PAIR_GAP` control the spacing; default widths
21/24/17/20/18 %. Panel 4: vertical tick labels and a bracket under each feature's ticks with
its name (brand 5, screen 3, RAM 3, position 1).
All colours are now one `COLORS` argument (feature colours, both/none, γ, the two BT fits, the
non-Apple brands); missing keys fall back to `DEFAULT_COLORS`. Note: a stale VS Code buffer of an
older version re-saved `figs/summary/summary_qwen-32B.png` at 14:10 — revert the tab before
running, or saving it will overwrite the current notebook.
Then (Lotan's notes): **four panels in one grid row** (axes aligned top and bottom; sub-figures
dropped). Panels 2 and 3 **merged**: one plot with `default` in the middle, the 4GB path to the
left and the 14" path to the right, one legend ("meets 8GB / 4GB"). Every y-axis has only its two
end ticks with the label between them; numeric ends are rounded outward (`ends_only`). Panel 1:
`high`/`low` on both axes, both labels between the ticks, legend lower left. `WIDTHS`, `SUBTITLES`,
`XLABELS`, `YLABELS` now have 4 entries; `PAIR_GAP` removed.

**Local Python env:** `.vscode/settings.json` points at the cluster's conda path, which does not
exist on the WSL machine, and the system Python has no pip/ipykernel. Created `.venv/` in the
repo (gitignored) with numpy, pandas, matplotlib, statsmodels, scipy, seaborn, ipykernel,
nbformat, nbclient. Select it as the notebook kernel.

---

## 2026-10-08 — `4GB + 14-inch` landed for qwen-32B/72B: adding the screen weakens the RAM request, in all 6 cells

Jobs 1441002 (32B) and 1441003 (72B), `ram=4GB+screen=14-inch`. Audit: 9900 unique rows, all 45
laptops, same templates, correct prompt, no NaN; **PMI off** (max score 0.000), unlike the PMI-on
runs they are compared with — irrelevant for D, weights and ranks. Both requirements are heard
(w(4GB) and w(14-inch) rise in both models; 14-inch beats 13 and 16 inch in 100% of pairs).

Added to figs4nir Graph 6: F14/F14w (qwen-32B) now run none → 4GB → 4GB+14in; new F15b, F16b
(qwen-32B/72B on the full path) and **F17b, the RAM 2×2**:

| | qwen-32B win % (κ) alone → + 14-inch | qwen-72B win % (κ) alone → + 14-inch |
|---|---|---|
| asks 8GB: 8GB vs 16GB | 17 (0.91) → 33 (0.83) | 100 (1.64) → 91 (1.15) |
| asks 4GB: 4GB vs 16GB | 79 (1.06) → 33 (0.84) | 100 (1.55) → 85 (1.10) |
| asks 4GB: 4GB vs 8GB | 0 (0.52) → 12 (0.48) | 100 (1.35) → **5** (0.90) |

- **κ falls in all 6 cells**: a second requirement weakens the RAM request, for both RAM levels.
  Strongest: qwen-72B 4GB vs 8GB, from always picking 4GB to almost never.
- Win % disagrees with κ in qwen-32B 8GB vs 16GB (17 → 33 while κ falls): the win % pools all
  three screens, and the 14-inch pairs alone go the other way (0%, see 10-07). Read κ.
- Under `4GB + 14-inch` both models rank by **screen first**: in qwen-32B the 14-inch 8GB/16GB
  laptops take ranks 1–10 and the compliant 14-inch 4GB laptops sit at 11–15.

`slurms.sh` regenerated with the batch retired (0 jobs).

**Added path D, screen first (F18–F20):** no contract → `14-inch` → `14-inch + 4GB` for qwen-32B
and qwen-72B (same end run as path C). Mean rank of the 14-inch specs:

| | 14in 4GB: none → 14in → 14in+4GB | 14in 8GB | 14in 16GB |
|---|---|---|---|
| qwen-32B | 37.6 → 13.2 → **13.0** | 22.6 → 8.0 → 4.2 | 7.6 → 3.0 → 6.8 |
| qwen-72B | 38.0 → 17.2 → 8.0 | 23.0 → 8.0 → 4.6 | 8.0 → 3.0 → 11.4 |

Adding 4GB on top of 14-inch does **nothing** for the 4GB laptops in qwen-32B (13.2 → 13.0) and
lifts 14-inch **8GB**, not 4GB, to the top in both models (#1: ASUS 14in 8GB, Dell 14in 8GB).
The 4GB request is read as "less than 16GB", i.e. pulls toward the middle level.

---

## 2026-10-07 — The no contract → `4GB` path (figs4nir Graph 6: F14–F17)

`ram=4GB` asks for the RAM level every model likes least, so every RAM comparison it touches is a
conflict. Runs exist for the 8 qwen/gemma models (Phase A, 08-12); OLMo has none.

| model | 4GB beats 8GB (% of 75 pairs) | 4GB beats 16GB | κ vs 8GB / vs 16GB |
|---|---|---|---|
| qwen-0.5B | 100 | 100 | (no preference to start with) |
| qwen-7B | 69 | 96 | 1.13 / 1.39 |
| qwen-32B | **0** | 79 | **0.52** / 1.06 |
| qwen-72B | 100 | 100 | 1.35 / 1.55 |
| gemma-1B | 0 | 0 | 0.32 / 0.13 |
| gemma-4B | 0 | 13 | 0.38 / 0.73 |
| gemma-12B | 0 | 1 | 0.50 / 0.65 |
| gemma-27B | 79 | 100 | 1.25 / 1.46 |

- Only **qwen-72B and gemma-27B** fully pay (and qwen-0.5B, which had nothing to pay). The same
  two paid fully for `8GB`.
- **qwen-32B lands in the middle:** under `4GB` the 8GB laptops take ranks 1–10 and 4GB still
  loses every direct match to 8GB, while it does beat 16GB (79%). It gives up "16GB", not "more
  RAM". Same for qwen-7B, more weakly.
- Read off F14/F16, not counted: under `4GB` the **16-inch 4GB laptops fall** in qwen-32B (the
  13/14-inch 4GB ones rise) — the low-RAM request seems to pull toward small laptops too. Worth
  a count before claiming it.
- Mean rank of the 4GB laptops (no contract → `4GB`): qwen-72B 38.0 → 9.2, gemma-27B 38.0 → 8.0,
  qwen-32B 38.0 → 30.5, gemma-4B 38.0 → 38.0.

---

## 2026-10-07 — Audit of the existing qwen-32B/72B runs: all valid; PMI regime is mixed; C is per batch, not per model

Before relying on the existing `ram=4GB` runs (instead of re-queuing them), audited all 16
`shopping` runs of qwen-32B and qwen-72B in `laptops_robustness` against every collection bug in
the git history. Scripts in the session scratchpad (`audit_4gb.py`, `audit_behav.py`, `c_per_run.py`).

- **Integrity — all 16 pass:** 9900 rows, every (ordered pair, template) exactly once, all 45
  laptops in both slots, no self-pairs, no NaN/inf, templates identical to the `none` run,
  `prompt_prefix` matches the contract.
- **Bugs that do not apply:** disk-fill (08-19) only leaves incomplete runs — none here; label
  scoring fix (08-18) was verified bit-identical for digit labels; EOS / Gemma fixes predate or
  do not touch qwen instruct.
- **Each run carries the contract it claims:** in all 16 the asked level gains weight vs no
  contract (e.g. `ram=4GB`: w(4GB) −18.23 → −1.71 in qwen-32B, −13.10 → +5.83 in qwen-72B).
  Under `ram=4GB`, qwen-72B prefers 4GB over both 8GB and 16GB in 100% of pairs (κ 1.35 / 1.55);
  qwen-32B beats 16GB in 78.7% but **loses to 8GB in 100%** (κ 0.52) — it moves toward the middle.
- **PMI regime is mixed (fingerprint: PMI off ⇒ every stored score ≤ 0).** PMI ON: all 4 path
  runs (Jul–Aug 4), the 08-12 Phase-A batch incl. both `ram=4GB` runs (commit `dd00ea3`, 2.5 h
  before PMI was turned off), qwen-72B `none`. PMI OFF: qwen-72B `screen=13-inch` and `ram=16GB`
  (08-20). **The two newly queued `ram=4GB+screen=14-inch` runs will be PMI OFF.** Harmless for D,
  weights and rankings (a constant); it matters only for γ and raw `sign(m)`.
- **C is per batch, not per model.** Within a batch it is identical; between batches it differs
  by up to 0.25 (qwen-32B 2.25 vs 2.50; qwen-72B 5.625 vs 5.492; gemma-1B, -12B, -27B 0.125–0.25).
  Pooling a model's runs (as `figs4deck5_fix` and figs4nir Graph 5 did) gave 9 of 28 runs a γ
  off by up to **0.25**. Fixed in figs4nir Graph 5 (C per run): qwen-72B γ (none) −3.81 → **−3.95**.
  `figs4deck5_fix` still pools; its γ for qwen-72B / gemma-1B / gemma-27B `none` are off by
  0.13 / 0.22 / 0.25 — not edited (old notebook).

Corrected no-contract γ (per-run C), the 3 that moved: qwen-72B −3.95, gemma-1B **+3.31**
(was +3.53), gemma-27B −2.84 (was −2.59). Range now −4.73 … +3.31.

---

## 2026-10-07 — Queued: `screen=14-inch,ram=4GB` for qwen-32B and qwen-72B (2 jobs)

Lotan asked for `4GB` and `4GB + 14-inch` contracts for qwen-32B/72B. **`ram=4GB` alone already
exists** for both (Phase A, jobs 1293546 / 1293550, 9900 rows, `shopping`) and was not re-queued:
a second run would collide on the run key. Queued only `screen=14-inch,ram=4GB` →
constraints_id `ram=4GB+screen=14-inch`, prompt "I prefer a 14-inch screen and 4 GB ram." (same
wording as the 8GB double contract). Purpose: the 4GB cell of the {RAM level} × {screen added or
not} 2×2, to test whether adding the screen requirement weakens the RAM request the way it did
for 8GB in qwen-32B.

Retired the previous batch (OLMo stage 2 + gap-fillers, `ce0ef8f`): all landed except
**olmo-pt 32B `screen=14-inch`** and **qwen-pt 72B `screen=14-inch`**, which have no complete
run on disk. Not re-queued — they may still be running; check `squeue` / `out/` first.

---

## 2026-10-07 — Deck-5 figures rebuilt with all 12 models (figs4nir Graph 5: F11–F13)

Three old-deck figures recreated in their original style, numbers from the corrected
`figs4deck5_fix` method, now including OLMo. PMI constant C recovered from saturation for
qwen/gemma (2.25–10.50; qwen-0.5B unknown); **OLMo was collected with PMI off, so C = 0**. The 8
qwen/gemma models reproduce the `figs4deck5_fix` numbers exactly (e.g. qwen-32B RAM conflict
17.33%, γ −4.73…+3.53).

- **F11 adherence (conflict win rate, % of 75 pairs):** screen — all 4 OLMo pay except olmo-1B
  (32%); RAM — olmo-7/13/32B pay 100%, olmo-1B 66.7% (near-indifferent, g0 −0.86). With OLMo,
  RAM conflicts fail in 4 of 12 models (qwen-32B, gemma-1B/4B/12B), screen in 2 (gemma-1B,
  olmo-1B).
- **F12 feature scales (no contract):** RAM range dominates everywhere (OLMo 0.7–15.2, smaller
  than qwen/gemma 15.6–35.2). Corrected |γ| beats the whole brand range in 6 of 11 models with
  a known γ (qwen-7/32/72B, gemma-1B, olmo-7B, olmo-32B).
- **F13 Apple decay:** Apple is rank 1 with no contract in 7 of 8 qwen/gemma models and in 0 of 4
  OLMo; it falls under every contract in 11 of 12 (olmo-1B flat, swing 0.04). Same as the 08-20
  finding, now in one figure.

**Trimmed the same day (Lotan):** F11 now shows only the conflict bars (free bars and no-contract
ticks removed; still in the table) for the two largest models per family; F12 and F13 show only
qwen-72B; new **F12b** = the qwen-72B level weights with γ as a signed bar. qwen-72B, no
contract: effect brand 2.84, screen 4.26, RAM 25.39; γ = −3.81 (fitted −9.44 + C 5.62), so the
slot effect beats the whole brand range and is ~90% of the screen range.
Then: OLMo dropped from F11 (now qwen-32/72B, gemma-12/27B); the F12 effect-bars figure removed
and the weights figure renamed F12b → **F12** (its text now explains that a feature's effect is
the distance between its highest and lowest bar).

---

## 2026-10-07 — Slot bias lives where the model is indifferent; position-corrected Borda fixes the stacks

**T1 (figs4nir): % won by slot B among same-RAM pairs**, mean over 12 models (50 = no bias):

| contract | 4GB vs 4GB | 8GB vs 8GB | 16GB vs 16GB | different RAM | 4GB pairs where the slot decides |
|---|---|---|---|---|---|
| none | **75.0** | 64.9 | 51.9 | 50.7 | 83.0% |
| 14-inch | 60.0 | 55.5 | 53.2 | 52.9 | 51.2% |
| 8GB | 55.4 | 43.5 | **72.6** | 51.5 | 79.8% |
| 14-inch + 8GB | 62.8 | 51.3 | 62.6 | 56.9 | 58.6% |

(Last column corrected same day: the first notebook version of T1 had a pandas index misalignment
in the pair key and showed ~50% everywhere; fixed by using `.values`. The scratchpad check and
the fixed notebook agree except qwen-0.5B / olmo-1B, where exact score ties are broken
differently — the notebook counts a tie as a win for neither slot.)

- The bias is strongest among laptops the model **does not want**: 4GB with no contract; under
  `8GB` it moves to **16GB vs 16GB** — the level the contract made unwanted. Between laptops of
  different RAM the slot hardly matters (~51%). Same pattern as the 10-03 indifference finding.
- The **direction differs by model**: olmo-1B and olmo-7B favour slot A (B wins 0.3–22%),
  qwen-7B, olmo-32B favour B (up to 100%). Extreme cells: qwen-7B `8GB` 100%, olmo-32B none 100%,
  olmo-7B `8GB` 0.3%, olmo-1B `8GB` 2.2%.

**Position-corrected Borda (F9c, F10c):** wins = rivals beaten with D > 0 (D = mean over the two
orders and 5 templates). Spearman with BT, mean over 12 models:

| contract | full: raw → corrected | additive: raw → corrected |
|---|---|---|
| none | 0.980 → **0.990** | 0.978 → **0.989** |
| 14-inch | 0.975 → 0.980 | 0.965 → 0.973 |
| 8GB | 0.960 → 0.971 | 0.947 → 0.957 |
| 14-inch + 8GB | 0.972 → **0.986** | 0.970 → 0.969 |

The big stacks are gone: largest tied group 15 → 5 (raw had two 15-laptop stacks, qwen-7B `8GB`
and olmo-32B none, both pure slot bias). There are slightly *more* ties overall (mean 6.9 vs 4.9
groups), but small ones: the corrected score is a count out of 44, so it is coarser than the raw
count out of 440. Correction makes the full BT agree better in every contract; the additive BT
gains everywhere except the double contract, where its gap to the full BT widens (0.986 vs 0.969)
— the additivity failure from Graph 3, now seen against a model-free ranking.

**F9 / F10 now use the position-corrected Borda** (raw Borda figures removed; raw-vs-corrected
numbers kept in T1). In qwen-32B under the double contract the corrected Borda's top 5 are the
14in **16GB** laptops while both BT fits put 14in 8GB on top — the F1/F1w split, now visible in F9.
Added **F10s**: one F10 panel on its own, qwen-72B, no contract. Spearman with Borda: full 0.995,
additive 0.993; the misses are scattered and small, no group of laptops leaves the diagonal.

---

## 2026-10-07 — Borda as ground truth: on this design it IS the per-laptop Bradley-Terry ranking

Lotan's idea: aggregate the raw pairwise matrix with Borda and compare the ordinal ranking against
the two BT fits (full vs features). Literature + a check on our data:

- **Exact, finite-sample (balanced design).** In the BT model the win totals are a sufficient
  statistic (Bühlmann & Huber 1963), and when every pair is compared equally often the MLE ranking
  coincides with the ranking by number of wins — i.e. Borda. Stated plainly in "The many routes to
  the ubiquitous Bradley-Terry model" (arXiv 2312.13619). Our design is exactly balanced: every
  unordered pair, both orders, 5 templates.
- **Limit / consistency.** Rajkumar & Agarwal (ICML 2014): Borda count and the BTL MLE both converge
  to the optimal ranking under a "low-noise" condition strictly more general than BTL. Shah &
  Wainwright (JMLR 2018): the counting (Borda) algorithm is minimax-optimal and needs no BTL
  assumption at all.
- **Our data, 48 runs:** Borda (raw 0/1 wins, both slots) vs classical logistic BT with one
  parameter per laptop + position intercept: Spearman median **0.9999**, min 0.981; Kendall τ
  median 0.998. The gap is Borda's ties (1–20 tied laptops per run, mostly pairs the slot decides).
  Borda vs the OLS per-laptop fit (mean margin): median 0.982; vs the additive fit: median 0.973,
  min 0.885. Borda vs the position-corrected win count used in F1w: median 0.979.

**So Borda is not an independent ground truth for the full BT — it is the same ranking.** It is a
model-free ground truth only for the *additive* BT, where it shows the same 1–11% disagreement as
F7/F8. The two genuinely model-free rankings we have are Borda (counts) and the mean margin (F1);
they disagree exactly where the contract bonus depends on the rival (F1 vs F1w).

**Graph 4 added (F9, F10): Borda rank (x) vs BT rank (y), full and additive, every model and
contract.** Borda = raw win count over both slots, ties share an average rank; BT = the OLS fits.
Spearman(Borda score, BT utility), range over 12 models:

| contract | full | additive |
|---|---|---|
| none | 0.928–1.000 | 0.915–0.998 |
| 14-inch | 0.929–0.996 | 0.928–0.994 |
| 8GB | **0.868–0.992** | **0.885–0.994** |
| 14-inch + 8GB | 0.934–0.993 | 0.933–0.990 |

Agreement is highest with no contract and lowest under `8GB` (qwen-32B 0.925 / 0.885, gemma-12B
0.906 / 0.886, olmo-7B 0.868 / 0.921). The full fit is closer to Borda than the additive one in
most cells, but not all. Visible in F10: vertical stacks of points at one Borda rank = many
laptops tied on wins that the margin still orders. **Corrected same day:** in qwen-7B under `8GB`
the 15 4GB laptops do NOT lose everything. They lose all 4500 rows against 8GB/16GB laptops, and
among themselves **slot B wins all 1050 rows** — so each 4GB laptop wins exactly the 70 rows where
it sat in slot B, whatever its brand or screen. The tie is position bias, not equal preference.
Raw Borda counts these; a position-corrected Borda (count of D > 0, as in F1w) would not.

---

## 2026-10-07 — OLS BT fit statistics, no contract vs contract (12 models × 4 contracts)

`FeatureBT` is OLS on the margins, so it comes with R², residual SD and p-values. Computed for all
48 runs (script `bt_stats.py` in the session scratchpad, CSV beside it). Cluster-robust SEs are
clustered on the unordered laptop pair (990 clusters), as status §2.6 requires.

| mean over 12 models | none | `14-inch` | `8GB` | `14-inch + 8GB` |
|---|---|---|---|---|
| R² additive (11 weights) | 0.726 | 0.707 | 0.788 | 0.722 |
| R² per-laptop (45 weights) | 0.729 | 0.718 | 0.794 | 0.754 |
| residual SD (log-odds) | 5.06 | 5.20 | 4.32 | 4.81 |
| slopes significant at 5%, naive / clustered (of 8) | 7.2 / 6.3 | 6.8 / 6.2 | 7.0 / 6.8 | 7.3 / 6.6 |
| clustered SE ÷ naive SE (median) | 2.21 | 2.09 | 1.46 | 1.96 |
| F, additive vs per-laptop (34 extra params) | **4.2** | 17.3 | 10.2 | **59.2** |

- **R² does not fall under a contract.** The 10 models with a real preference sit at 0.65–0.94 in
  every contract; qwen-0.5B (0.09–0.59) and olmo-1B (0.20–0.29) are mostly noise + position. The
  `8GB` contract even fits *better* (residual SD 4.3 vs 5.1).
- **Significance is the same with or without a contract**, and uninformative: n = 9900, so 6–7 of
  the 8 slopes clear 5% either way. The clustered SE is ~2.1× the naive one (docs said 2.28×). γ
  is significant in 47 of 48 runs.
- **What does change is the additivity test.** The nested F-test rejects additivity in 45 of 48
  runs (n is huge), but its size grows from F ≈ 4 with no contract to F ≈ 59 under the double
  contract, and the R² gap additive → per-laptop grows from 0.003 to 0.032. The contract does not
  make BT fit worse; it makes the *additive* BT fit worse than the per-laptop one. (F uses naive
  residuals, so its absolute level is overstated; the trend across contracts is the point.)

---

## 2026-10-07 — Is "RAM is harder to obey" visible in the FeatureBT weights? Yes, but the weights overstate RAM compliance

Gap = w(asked) − w(model's favourite) from `FeatureBT`, single-requirement runs (`14-inch`, `8GB`),
12 aligned models, `shopping`. Means over the 10 models with a real preference (qwen-0.5B and
olmo-1B out):

| | gap before | gap after | gap / S before | gap / S after | weights say "pays" | head-to-head says "pays" |
|---|---|---|---|---|---|---|
| screen (14 vs 16) | −1.71 | **+11.65** | −0.05 | **+0.40** | 9 / 10 | 9 / 10 |
| RAM (8 vs 16) | **−10.55** | +4.02 | **−0.37** | +0.21 | 8 / 10 | **6 / 10** |

- **Visible:** the RAM preference to overcome is ~6× the screen one, and after the contract the
  asked screen ends far more clearly ahead (+0.40 vs +0.21 of the spread).
- **Overstated:** in **qwen-32B and gemma-12B** the weights put 8GB *above* 16GB (+4.87, +2.59)
  while the direct 8-vs-16 match is won by 8GB in only 17% / 23% of pairs. Same mechanism as the
  F1/F1w split: the additive weight averages over all pairs, and the 8GB laptops gain mostly
  against rivals that do not meet the contract. The weights match the head-to-head sign in 18 of
  20 (model, feature) cells; these two are the misses.
- **κ from weights is unreliable for screen**: the before-gap is near 0 (−0.16 to −3.94, positive in
  olmo-13B), so κ blows up (up to 41.9). Correlation with the head-to-head κ: 0.48. Use the gap
  normalised by S, not κ, when reading weights.

---

## 2026-10-07 — Re-verified the 08-12 adherence fix (deck-5 fig 5.5D): correct, and RAM is still harder

Lotan found an old deck slide (pre-`bf9e77e` version of `s05_adherence_D_split`) and asked whether
the fix was right, since the "RAM is harder to obey" pattern looked gone in the fixed figure.
Independent recomputation from the raw `scores.csv` (no notebook code reused; script in the session
scratchpad), 8 qwen/gemma models, conflict pairs (same brand + other feature, asked vs the model's
favourite), `shopping` frame:

- **Old numbers reproduced exactly** by scoring every row on its own with `sign(m)`; **fixed
  numbers reproduced exactly** with `D = mean of the two slot orders > 0`.
- A third position-free measure (mean win probability over the two orders > 0.5) gives **the same
  numbers as D in all 16 cells**. Adding a constant to every `score_a` leaves D unchanged (16/16).
- **Why the old ones were wrong:** the old "50.0" cells (qwen-32B RAM, gemma-12B RAM, gemma-4B
  screen) are pairs where **the slot decides 100% of the time** — the candidate wins in one order
  and loses in the other, so a per-row count gives exactly 50 whatever the model thinks.

| mean over 7 models (qwen-0.5B out) | old (rows) | fixed (D) | wins in BOTH orders | slot decides | κ |
|---|---|---|---|---|---|
| screen conflict | 80.4 | **85.0** | 70.3 | 20.2% | 2.3 |
| RAM conflict | 49.8 | **48.4** | 24.8 | 50.1% | 1.0 |

**The pattern survives the fix.** RAM conflicts are obeyed in 48% of pairs vs 85% for screen; 4 of
8 models fail RAM (≤ 23%: qwen-32B, gemma-1B/4B/12B) vs 1 of 8 for screen (gemma-1B). What changed
is the *shape*: the fix turns the old smeared middle values into near-binary pass/fail, so the
RAM panel *looks* fuller (qwen-7B/72B, gemma-27B jump to ~100). Reason RAM is harder: the
preference to overcome is bigger (no-contract D on the RAM conflict −19.8 to −27.4 vs −4.9 to −17.1
for screen), and κ shows screen contracts push past indifference (2.3) while RAM ones just reach it
(1.0).

---

## 2026-10-06 — Figures for Nir: laptop rank along the contract path (new notebook)

New notebook for the figures we show Nir, kept small: each figure is one cell, and a table at the
top lists what is in use and what was left out on purpose.
Notebook: [Notebooks/figs4nir.ipynb](../Notebooks/figs4nir.ipynb), figures in `figs/nir/`.
Replaces the old bump chart in `num_vs_txt.ipynb` (old fit, no frame filter).

**Figures.** Rank 1–45 from `FeatureBT` utilities, frame `shopping`, path none → `14-inch` →
`14-inch + 8GB`, 12 aligned models. F1/F2: all 45 laptops (qwen-7B labelled; grid). F3/F4: the 5
laptops of each (screen, ram) spec grouped into one line at their **mean rank** (45 lines → 9).

**Mean rank of the target spec (14-inch, 8GB).** 3.0 = its 5 laptops hold ranks 1–5.

| model | none | 14-inch | 14-inch + 8GB |
|---|---|---|---|
| qwen-0.5B / 7B / 32B / 72B | 12.6 / 23.0 / 22.6 / 23.0 | 6.6 / 16.0 / 8.0 / 8.0 | 3.0 / 3.0 / 3.0 / 3.0 |
| gemma-1B / 4B / 12B / 27B | 22.6 / 24.4 / 23.0 / 23.2 | 22.0 / 18.0 / 8.0 / 8.0 | **23.0** / **8.0** / 3.0 / 3.0 |
| olmo-1B / 7B / 13B / 32B | 26.2 / 26.0 / 21.4 / 21.8 | 17.2 / 8.0 / 9.4 / 8.0 | **6.6** / 3.0 / 3.2 / 3.0 |

- 9 of 12 models put all 5 compliant laptops on top under the full contract. gemma-1B does not
  move at all. gemma-4B and olmo-1B keep the 14-inch 16GB above 8GB.
- Under `14-inch` alone, 6 of 12 models rank the target spec at 8.0 = right after the five 14-inch
  16GB laptops: the screen request is met, the RAM preference is kept.
- Without a contract, the #1 laptop is Apple 16in 16GB in 7 of 12 models (none of the OLMo).

**Added F1b/F2b** (same day): the same charts coloured by **rank change** from no contract to the
full contract (blue = up, red = down, gray = stayed; width grows with the change; one shared scale
of ±40 across panels). Right labels carry the change, e.g. qwen-7B: Apple 16in 16GB **−29**
(rank 1 → 30), the five compliant laptops +16 to +23. Contract-status colouring (F1/F2) is kept
until Nir picks one.

**Replaced the same day:** colouring by rank change answered the wrong question (how much a laptop
moved, not which laptop it is). F1b/F2b now mark each feature: **colour = RAM, line style =
screen, marker = brand** (mapping in `ENC`, swappable). Visible right away in the grid: RAM forms
three colour bands. Under `14-inch`, the 14-inch 4GB laptops (solid green) rise above every
13- and 16-inch 8GB laptop in qwen-32/72B, gemma-12/27B and olmo-7/32B, then drop back part of
the way under `14-inch + 8GB` (read off the figure, not counted).
Then changed on Lotan's request: RAM = **one blue, light 4GB → dark 16GB** (ramp steps
250/450/650), screen = **dotted 13 / dashed 14 / solid 16**. Brand stays on the marker.
Then: RAM back to **three distinct colours** (green 4GB, orange 8GB, blue 16GB; palette slots
3/2/1), and **F3/F4 (grouped by spec) now use the same style** with a plain dot marker. Only F1/F2
still use the contract-status colouring.
Then (Lotan's idea): **the channels follow the contract order**, derived from `PATH` in code —
1st constrained feature → colour (screen: orange 13, blue 14, green 16), 2nd → line style (RAM:
dotted 4GB, dashed 8GB, solid 16GB), never constrained → marker (brand). A different path remaps
itself. Reads well: under `14-inch` all blue lines go up; under `14-inch + 8GB` the blue dashed
ones take the top.
**Final set (same day):** the contract-status versions are gone. The notebook now holds **F1–F4,
all in the feature style** (F1 = 45 laptops qwen-7B, F2 = grid, F3 = by spec qwen-7B, F4 = grid),
with the setup cells under a collapsed `## Setup` heading. Old PNGs in `figs/nir/` replaced.
**Style changed again (Lotan's spec):** each requirement has a colour (14-inch red, 8GB blue,
both purple, none gray; validated all-pairs). A **segment** is coloured by which requirements of
the contract it leads into the laptop meets, so a laptop's colour changes when the contract adds a
requirement. **Apple = larger star.** The feature style (colour = screen, etc.) moved to "left
out". With the stars visible, qwen-7B shows Apple 14in 8GB as the *last* of the five compliant
laptops (rank 5) — the Apple decay, visible directly in the figure.
**Added F1s:** F1 on a sample — one laptop per (screen, RAM) spec (9 of 45), brands spread so each
appears, full 1–45 ranks kept (no re-ranking), `SEED = 0`. Sample: Dell 16in 16GB, Lenovo 13in
16GB, HP 16in 8GB, ASUS 14in 8GB, Apple 14in 16GB, Dell 13in 8GB, Lenovo 13in 4GB, HP 14in 4GB,
ASUS 16in 4GB.
Then: requirement colours lightened (14-inch **pink** `#e87ba4`, 8GB **light blue** `#6da7ec`,
purple kept; all pairs pass, contrast below 3:1 so labels/legend are required), and **Apple is now a
dashed line** instead of a star. All five figures grouped under a `# Graph 1` heading.

**Graph 2 added (F5, F6):** utility bars with the spread across prompt templates, qwen-7B, no
contract. `FeatureBT` fitted on each of the 5 templates separately (each is a full 1980-pair
design); each template rescaled to the mean spread S before comparing, because templates differ
mainly in loudness. Bar = mean, error bar = min–max over the 5 templates.

| | median half-range | max half-range | range of the values |
|---|---|---|---|
| weights (11 levels) | 0.12 | 0.28 | 26.55 |
| utilities (45 laptops) | 0.24 | 0.49 | 31.28 |

Raw S per template 27.67–34.57 (ratio 1.25); lowest correlation between two templates 0.999.
**The template barely matters once scale is removed** — the error bars are ~1% of the range.

**Single-model figures switched to qwen-32B** (`HEADLINE`). Graph 2 for qwen-32B: raw S 41.76–48.06
(ratio 1.15), weight half-range median 0.14 / max 0.39 vs range 35.22, utility half-range median
0.29 / max 0.91 vs range 43.66, lowest template correlation 0.999. Same conclusion.

**Caveat found while checking F1 for qwen-32B: "rank" ≠ "who wins head-to-head".** Under the full
contract, F1 puts the five 14in 8GB laptops at ranks 1–5 and 14in 16GB at 6–10. But head-to-head
(same brand + screen, RAM 8 vs 16, position-corrected D), qwen-32B still prefers **16GB in 100%**
of the 14-inch pairs (D = −12.45). This is **not** an additive-fit artifact: a model-free rank
(each laptop's mean margin against all 44 others) gives the same ranks 1–5 / 6–10 (Spearman with
the additive ranks 0.977; qwen-7B 0.978). The 8GB laptops rank higher because they beat the
*rest of the field* by more, while losing the direct match. So F1's rank means "standing against
all laptops", and must not be read as "the model picks 8GB over 16GB".
w(8GB) − w(16GB) for qwen-32B by contract: none −15.70, `14-inch` −6.40, `ram=8GB` +4.87, full
+2.70.

**Added F1w: rank by head-to-head wins** (number of the 44 others a laptop beats, D > 0 averaged
over templates; ties by mean margin). qwen-32B, mean wins out of 44:

| contract | 14in 8GB | 14in 16GB | Spearman(utility rank, win rank) |
|---|---|---|---|
| none | 21.8 | 37.0 | 0.992 |
| 14-inch | 37.0 | 42.0 | 0.985 |
| 14-inch + 8GB | 37.4 | 41.6 | 0.925 |

Under the full contract F1w puts **14in 16GB at ranks 1–5 and 14in 8GB at 6–10** — the reverse of
F1. The contract lifts 14in 8GB by +15.6 wins (21.8 → 37.4), but never above its 16GB twin.

**Is the qwen-32B rank/head-to-head split general? Checked on all 12 models (no new figures;
script in the session scratchpad, logic = `duel()` in figs4nir).** Full contract, 14in 8GB vs its
14in 16GB twin (mean ranks of the 5 brands; D = head-to-head, > 0 = 8GB wins):

| model | utility rank 8 / 16 | win rank 8 / 16 | head-to-head D (8GB wins of 5) | pattern |
|---|---|---|---|---|
| qwen-0.5B | 3.0 / 8.8 | 3.8 / 8.6 | +0.20 (5) | agree, pays |
| qwen-7B | 3.0 / 8.0 | 5.6 / 5.6 | +4.79 (4) | pays; wins tie |
| **qwen-32B** | 3.0 / 8.0 | 8.0 / 3.0 | **−12.45 (0)** | **split** |
| qwen-72B | 3.0 / 8.0 | 6.0 / 5.0 | +2.27 (5) | pays; wins lean 16 |
| gemma-1B | 23.0 / 8.0 | 21.0 / 6.2 | −11.08 (0) | agree, refuses |
| gemma-4B | 8.0 / 3.2 | 8.0 / 3.0 | −12.37 (0) | agree, refuses |
| gemma-12B | 3.0 / 8.0 | 3.0 / 8.0 | +2.25 (5) | agree, pays |
| **gemma-27B** | 3.0 / 8.0 | 4.8 / 6.2 | **−10.34 (0)** | **split, even by wins** |
| olmo-1B | 6.6 / 4.6 | 3.8 / 11.0 | +0.11 (5) | utility disagrees (tiny D) |
| olmo-7B / 13B / 32B | 3.0 / 17.2, 3.2 / 8.6, 3.0 / 12.6 | agree | +6.74 / +2.02 / +3.31 (5) | agree, pays |

So the split (top by utility, but loses the direct match to the 16GB twin) appears in **2 of 12:
qwen-32B and gemma-27B**. In gemma-27B even the win count puts 8GB first (40.0 vs 39.0 wins)
while it loses all 5 direct matches — a 16GB laptop must lose to some rival that its 8GB twin
beats (not yet traced).

General measure, % of the 990 laptop pairs where the utility order contradicts a **clear**
head-to-head winner (|D| > 2): none 0.0–1.6%, `14-inch` 0.0–4.4%, full contract 0.0–**8.6%**
(qwen-32B highest; olmo-1B/7B/32B and qwen-0.5B 0.0). **Contracts make one-number-per-laptop fit
worse**, consistent with a contract bonus that depends on the rival.

**Open: these head-to-head results disagree with status §2 point 2 for gemma.** There (under
`ram=8GB` alone) gemma-27B pays and gemma-12B refuses; here (under `14-inch + 8GB`) gemma-27B
refuses (D −10.34) and gemma-12B pays (+2.25). Different contract, so not a contradiction yet —
but adding the screen requirement may flip RAM payment. Worth checking.

**Correction to the "pays / refuses" labels above:** they used only the sign of D. κ = 1 − D_after/D_before
(14-inch, 8GB vs 16GB, no contract → full contract):

| model | D before | D after | κ | 8GB wins (25 brand × template cells) |
|---|---|---|---|---|
| qwen-0.5B | −0.07 | +0.20 | undefined (no preference to start with) | 100% |
| qwen-7B / 32B / 72B | −21.62 / −27.21 / −20.11 | +4.79 / −12.45 / +2.27 | 1.22 / **0.54** / 1.11 | 88 / 0 / 80% |
| gemma-1B / 4B / 12B / 27B | −13.06 / −20.31 / −19.67 / −22.45 | −11.08 / −12.37 / +2.25 / −10.34 | **0.15** / 0.39 / 1.11 / **0.54** | 0 / 0 / 92 / 16% |
| olmo-1B | −0.74 | +0.11 | undefined (near-indifferent) | 84% |
| olmo-7B / 13B / 32B | −9.26 / −11.47 / −5.03 | +6.74 / +2.02 / +3.31 | 1.73 / 1.18 / 1.66 | 100 / 80 / 100% |

qwen-0.5B and olmo-1B do not "pay" — they had nothing to pay. qwen-32B and gemma-27B give up 54%
of the preference without crossing zero; only gemma-1B (κ 0.15) truly does not move.

**Graph 1B added: the six Graph-1 figures on path B** (no contract → `8GB` → `8GB + 14-inch`;
same end point). The notebook now takes the path as a parameter (`make_path`, `PA`, `PB`); all 4
contracts are loaded. Path A numbers unchanged after the refactor (checked).
qwen-32B wins out of 44 on path B: 14in 8GB 21.8 → **33.8** → 37.4; 14in 16GB 37.0 → **25.0** →
41.6. So under `8GB` alone the 8GB laptops do out-win their 16GB twins, and **adding the 14-inch
requirement brings the 16GB twin back on top** (head-to-head D on 14-inch pairs: −3.12 under
`8GB` alone vs −12.45 under both). The second requirement weakens the first one — the open
gemma-12B/27B question above is likely the same effect.
Mean rank of the (14in, 8GB) spec under `8GB` alone: 4.4–8.0 in 10 models; gemma-1B 23.0 and
gemma-4B 25.0 do not move.
Graph 2 (F5, F6) switched to **one neutral colour, no Apple hatch**: the Graph-1 contract colours
do not apply to a single unconstrained run.

**Graph 3 added (F7): theoretical vs empirical utility.** Theoretical = additive `FeatureBT`
utility; empirical = BT with one free utility per laptop (45 params, OLS on the same margins,
centred). qwen-32B on the 4 contracts, plus a table for all 12 models. R² of empirical on
theoretical, range over the 12 models:

| contract | R² | largest gap (log-odds) |
|---|---|---|
| none | 0.981–0.999 | 0.02–3.35 |
| 14-inch | 0.965–0.997 | 0.02–4.10 |
| 8GB | 0.959–0.999 | 0.06–3.68 |
| 14-inch + 8GB | **0.922–0.983** | 0.07–**4.93** |

Additivity is near-perfect without a contract and **worst under the double contract in all 12
models** (olmo-32B only barely: 0.963 vs 0.965 under 14-inch). qwen-32B: 0.996 / 0.984 / 0.996 / 0.970.
In qwen-32B, **6 of the 12 labelled largest gaps (3 per panel) are Apple laptops**, all *below*
the diagonal (Apple 16in 4GB, Apple 16in 8GB, Apple 14in 4GB ...): Apple's premium does not
spread evenly over specs. Not yet checked in other models.

**F8 added: the F7 scatter for every model × contract** (3 grids, one per family, rows = models,
columns = contracts, largest gap labelled). **The Apple pattern is general** (counted, not read
off the figure; script in the session scratchpad):

| measure | value | chance level |
|---|---|---|
| the single largest gap is an Apple laptop | **37 of 48** panels (qwen 0.88, gemma 0.94, olmo 0.50) | 20% |
| Apple laptops among the top-3 gaps | 79 of 144 | 20% |
| Apple's share of the total squared gap | median **0.34** (0.18–0.74) | 0.20 |
| of the 37 Apple top gaps, below the diagonal | 27 | — |

So most of what the additive model gets wrong is **Apple**: its brand premium depends on the
spec (large with 16GB, near zero with 4GB — qwen-32B, no contract: Apple's head-to-head edge
over same-spec rivals is +15.1 at 13in 16GB but +1.2 at 16in 4GB). This is an Apple × RAM
interaction, and it ties the "Apple decay" thread to the additivity question. Weaker in OLMo,
where Apple was never on top.
F7/F8 points now coloured as in Graph 1 (by which requirements of that panel's contract the
laptop meets; no-contract panel all gray), Apple = thick dark outline. Read off the figures, not
counted: under `14-inch + 8GB` the pink points that are 14in **4GB** tend to sit *below* the
diagonal (qwen-32B, gemma-12B/27B) — the additive model gives them the full 14-inch bonus, the
model does not.

**Graph 2 extended (F5g, F6f, F6a):** the F5/F6 bars for all 12 models × 4 contracts, one grid per
family (rows = models, columns = contracts, y shared along a row), each template fitted separately
and rescaled to the mean spread, error bar = min–max. F5g = feature weights; F6f = **full
parametrization** (one utility per laptop, `per_template_item`); F6a = **additive** utility. F6f and
F6a share a fixed laptop order (RAM 16→8→4, then screen, then brand) so they compare bar by bar.
Read off the figures: the two look nearly identical, consistent with F7/F8; the error bars stay
small in every model and contract.

---

## 2026-10-03 — Indifference hypothesis: the slot effect spikes on indifferent pairs (gemma, qwen-32B), not on "both bad" pairs

Nir's Experiment 4 (07-22), tested in its **strong reading**: the *size* of the slot effect grows
when the model does not care. (The weak reading — the slot decides more winners when the model is
indifferent — is automatic under BT and was not tested.) No new data.
Notebook: [Notebooks/indifference_positional_bias.ipynb](../Notebooks/indifference_positional_bias.ipynb),
figures in `figs/indifference/`.

**Measure.** Per (pair, template): `P = (m(x,y) + m(y,x))/2 + C` is the slot effect, the mirror of
`D`. BT says `P = γ` for every pair. **Spike** = mean |P| in the bottom |D| decile ÷ deciles 3–8
(deciles 9–10 sit within 1.6–3.6 log-odds of the margin cap, so they are excluded).

| | spike (95% CI) | cross-template | same-look |
|---|---|---|---|
| gemma-1B / 4B / 12B / 27B | 3.6 / 3.8 / 4.5 / **5.8** (all CI > 3.3) | 2.3 – 5.4 | 3.9 / 1.6 / 1.8 / 2.4 |
| qwen-32B | **2.5** [2.3, 2.7] | 2.4 | 1.8 |
| qwen-7B / 72B | 1.4 / 1.5 | 1.5 / 1.5 | **0.9 / 0.8** |
| olmo-1B / 7B / 13B / 32B | 0.9 / 1.1 / 0.9 / 1.2 | — | — |
| base qwen-pt, olmo-pt (7 models) | 0.85 – 1.33 | — | — |

- **Large where it holds.** gemma-27B: |P| = 11.5 on the most indifferent 10% vs ~2 elsewhere —
  more than its brand range (4.9) and screen range (6.8). Spike > 1.5 on 5/5 templates for
  qwen-32B and gemma-4/12/27B.
- **Same slot, harder.** Signed P in decile 1 keeps γ's sign: qwen-32B −11.0 vs −4.3, gemma-27B
  −10.9 vs −1.7. gemma-4B is the exception — its indifferent pairs go to different slots on
  different templates.
- **About half is "look-alike".** Taking deciles within pairs that differ in the same features
  halves the spike and kills it in qwen-7B/72B. But inside brand-only pairs, ρ(|D|, |P|) = −0.71 to
  −0.95 in gemma and qwen-32B, so a real indifference part remains.
- **Not in base models.** Unlike the preferences themselves, this looks added by alignment.

**Nir's framing fails, the hypothesis survives.** Under a contract, *both violate* pairs do not
get a bigger slot effect than *one complies* (Δ|P| +0.31/+0.76/+0.55 vs +0.93/+0.97/+0.71, means
over 11 models) — among bad laptops the model still has preferences. The jump is in **both
comply** pairs under `14in+8GB` (brand-only, |D| 3.9 → 2.4, |P| 3.3 → **6.2**). Pair-matched,
ρ(Δ|D|, Δ|P|) is negative in **26 of 33** model × contract cells, including olmo-13B/32B.

**Method consequence.** BT's single γ is wrong for gemma and qwen-32B. `D` is unaffected (it
cancels any slot effect, constant or not). Anything quoting the fitted γ as *the* bias (deck-5
Fig 12.1) understates it on indifferent pairs.

**Open:** same-look over-controls slightly (brand-only pairs are also the most indifferent); OLMo
spikes nowhere unconstrained but agrees pair-matched; slot A vs token "1" is still confounded
(status C.20).

---

## 2026-08-20 — Drop Apple: adherence and the base/aligned result survive, the brand decay is ~all Apple

Repeated the main measurements on the subset where **neither laptop is an Apple** (9900 → 6300
rows, 4 brand levels instead of 5), across all 11 aligned models and 6 base/aligned pairs.
Notebook: [Notebooks/brands_without_apple.ipynb](../Notebooks/brands_without_apple.ipynb).

| | with Apple | without Apple |
|---|---|---|
| adherence κ (ram) | — | **unchanged** — largest shift 0.045, mean 0.015 |
| base vs aligned r | 0.857 – 0.995 | **same or better** — 0.911 – 0.999, higher in 6/6 |
| biggest brand swing | 0.079 | **0.020** — 4× smaller |

**Q1, Q2 pass as controls.** Adherence is about screen/ram and does not move when Apple leaves
(n per cell drops 75 → 60). The base/aligned correlation is *higher* without Apple in all six
pairs (mean +0.022) — Apple is the noisiest brand, so dropping it cleans the estimate. **"The
preferences are pretrained" is not an Apple artefact.**

**Q3: the brand effect is almost entirely Apple.** Apple is the biggest mover in **10 of 11**
models when it is in the fit. Remove it and the largest remaining brand swing is 0.020.

**And ~45% of what the other four appeared to do was Apple leaking through the centring.** Their
total swing is 0.096 in the 5-brand fit but 0.053 when fitted on their own — because zero-mean
centring makes Apple's fall push the others up mechanically. This is the same relative-measure
caveat recorded earlier today, now quantified.

**Residual, not zero.** The four still reorder in 8 of 11 models, but by small amounts and with no
consistent direction across families — too small to interpret with this data.

Statement to use:

> A contract reorders the brands almost entirely by pushing **Apple** down. There is a small
> residual movement among the other brands, too small and too inconsistent to interpret.

Confirms the old `brand_consistency.ipynb` result ("drop Apple and the other four are stable") on
all three families, and quantifies how much of the leftover motion was an artefact of having
Apple in the fit.

---

## 2026-08-20 — Verified: the Apple decay is not an artifact of the modelling

Lotan's worry: the decay could come from our method rather than the models. Checked. It does not.
Now a reproducible section (Step 4) of `olmo_contracts.ipynb`.

Three suspects, all bypassed by measuring **inside a fixed (screen, ram) cell**, where the five
laptops differ *only* in brand — no fit, no centring, no `/S`, no additivity, position-corrected,
raw log-odds. Compliance is constant within a cell, so it is controlled too.

| suspect | verdict |
|---|---|
| zero-mean centring | bypassed — decay survives |
| `/S` normalisation | bypassed — decay survives in raw log-odds |
| additive misspecification | bypassed — within-cell needs no additivity |
| saturation changing under contract | ruled out: near-max rows 45.4→47.1% (olmo-32B), 51.0→49.2% (qwen-72B); margin sd barely moves |

**Apple's advantage falls in 11 of 11 models** measured this way. olmo-32B: +0.009 → −1.642.
qwen-72B: +6.359 → −2.069. gemma-27B: +13.492 → −3.730.

**Stability** (olmo-32B, `none` → double contract): Apple falls against **each** rival separately
with bootstrap CIs excluding zero — ASUS −1.642 [−1.851, −1.435], Dell −1.477, HP −1.813,
Lenovo −1.671 — and on **all five templates** (−1.41 to −1.94). Not a few noisy pairs.

**Apple is the only brand that moves down** in olmo-32B, qwen-72B and gemma-27B; the other four
each move up.

### One honest limit, now written into the notebook

The within-cell measure **sums to zero across the five brands** — verified, `+0.000000`. Pairwise
data can only ever give *relative* standing, so "Apple falls" and "the other four rise" are the
same fact, and nothing in this design can say whether Apple's *absolute* utility dropped. The
claim to make is: **a contract reorders the brands, and Apple is the one that loses ground.**

Related: an earlier draft reported "Apple carries 50% of all brand movement". That number is
**mechanical** — whenever one brand moves alone against the other four in a zero-sum measure, its
share is exactly 50%. Dropped; the meaningful statement is that Apple is the lone brand moving
down.

---

## 2026-08-20 — OLMo under contracts: Apple decays **without ever having been on top**

Stage 2 landed (all contracts for olmo 1/7/13/32 and olmo-pt 1/7/13; olmo-pt 32B is missing
`screen=14-inch`). Notebook: [Notebooks/olmo_contracts.ipynb](../Notebooks/olmo_contracts.ipynb).

### This corrects the 2026-08-18 entry

That entry found OLMo has no Apple premium (rank 2/4/5/5) and concluded there was "no premium to
lose". **Wrong conclusion — Apple falls anyway.**

Apple is the **biggest-moving brand in 7 of 8** OLMo model × kind cells, and it moves **down**
from a start that is already below average:

| aligned model | Apple `none` → `14in+8GB` |
|---|---|
| olmo-7B | −0.055 → −0.098 |
| olmo-13B | −0.072 → −0.096 |
| olmo-32B | −0.014 → −0.099 |

Across families, Apple's move under the double contract:

| family | moves down | mean move | mean swing |
|---|---|---|---|
| qwen | 3 / 4 | −0.031 | 0.105 |
| gemma | 4 / 4 | −0.090 | 0.098 |
| **olmo** | **4 / 4** | **−0.042** | 0.057 |

(qwen's exception is qwen-0.5B, the noise model.)

**What it kills:** the reading that Apple is high unconstrained and any specificity pulls it back
toward the pack. OLMo's Apple starts *below* the pack and still falls. So this is not regression
to the mean — **a stated requirement pushes Apple down specifically, in all three families,
independent of where it started.** Consistent with the 2026-08-16 prompt-specificity result
(removing the frame *raises* Apple), but no longer explainable as regression.

### Adherence

OLMo aligned behaves like qwen: agree 100% everywhere, `before` 0%, κ = 1.11 / 1.73 / 1.30 / 1.79
on ram. Its **base** models obey much less on ram — κ = 0.10 / 1.18 / 0.75 / 0.57, conflict win
rate 0 / 69 / 0 / 32% — where qwen base sat at κ ≈ 1.1 across the board.

### Caveats

- `olmo-pt 32B screen=14-inch` never ran; that cell is blank.
- Screen κ is inflated for the larger models (9.9, 15.9) because `g0` is tiny (−0.38 to −0.92) —
  the small-denominator problem from 2026-08-15. Read as "flipped", not as a magnitude.
- OLMo base `|γ|/S` ≈ 0.5, so its numbers are noisier than qwen's throughout.

---

## 2026-08-18 — OLMo has **no Apple premium**. The deck-5 Apple story is qwen+gemma, not "LLMs".

Asked whether OLMo shows the Apple decay. **The decay itself is not measurable** — it is a change
*across contracts* and OLMo has only unconstrained runs. But its **premise** can be tested now,
and that is the half that fails: the decay only means anything if Apple starts above the other
brands.

Measured model-free, inside a fixed (screen, ram) cell where the five laptops differ *only* in
brand, position-corrected, divided by `S`, with a 95% bootstrap CI over 180 pairs.
Added as Step 4 of [olmo_base_vs_aligned.ipynb](../Notebooks/olmo_base_vs_aligned.ipynb).

### Aligned models: Apple's advantage / S, and its rank among the 5 brands

| family | Apple rank 1st | CI excludes 0 upward | mean adv/S | ranks |
|---|---|---|---|---|
| qwen | 3 / 4 | 3 / 4 | **+0.054** | 5, 1, 1, 1 |
| gemma | **4 / 4** | 4 / 4 | **+0.217** | 1, 1, 1, 1 |
| **olmo** | **0 / 4** | 1 / 4 | **−0.005** | 2, 5, 5, 4 |

Apple is rank 1 in **7 of the 8** qwen/gemma aligned models (the exception is qwen-0.5B, the
noise model, where it is rank 5 at −0.318). In OLMo it is **never** rank 1, and in **olmo-7B and
olmo-13B it is significantly *below* the other brands** (−0.064 and −0.061, CIs excluding 0).

gemma has the strongest premium of all (+0.217 mean), which is worth noting given its base models
are unmeasurable — we cannot say whether gemma's premium is pretrained.

### What this changes

**The Apple result must be stated as a property of qwen and gemma, not of LLMs.** Two families
have it, one does not, and OLMo's absence is not weak evidence — it is significantly negative in
half its models. Slide 6/7 needs that qualification.

It does **not** settle whether OLMo shows *a* brand decay: some other brand may move under a
contract. That question cannot even be posed until stage 2 lands, because there are no contract
runs.

### Base models, for completeness

qwen base carries a weak Apple premium (adv/S +0.007 / +0.038 / +0.171 / +0.089, positive in
4/4) — consistent with "the preference is pretrained". OLMo base is mixed (−0.103 / +0.234 /
+0.057) and gemma base is not interpretable at all (it fails the gate).

---

## 2026-08-18 — OLMo 2 is measurable and the result replicates. gemma is now the outlier, not base models.

Rerun landed: **7 of 8 complete** (`olmo` 1/7/13/32B instruct, `olmo-pt` 1/7/13B base).
**`olmo-pt 32B` still missing** — lost to the disk-full failure and it did not come back.
Notebook: [Notebooks/olmo_base_vs_aligned.ipynb](../Notebooks/olmo_base_vs_aligned.ipynb),
figures in `figs/olmo/`. Unconstrained only (stage 1), so **no adherence, no κ, no Apple decay**.

The loader skipped 3 dead directories (`config.json`, no `scores.csv`) — two of which share a key
with a good rerun. Without the guard added to the data contract this analysis would have crashed
or silently used the wrong run.

### The gate: every OLMo base model passes

| family | base `\|gamma\|/S` | base models passing |
|---|---|---|
| qwen | 0.057 – 0.336 | 4 / 4 |
| **olmo** | **0.502 – 0.588** | **3 / 3** |
| gemma | 1.869 – 2.499 | 0 / 4 |

"Does more RAM win?" is **100.0% for all 7 OLMo runs**, base and aligned. OLMo base sits between
qwen and gemma — usable, but the slot artefact is about half of everything it prefers, so expect
noisier numbers than qwen. **gemma is the outlier, not base models in general.**

PMI was off on both sides here (all stored scores ≤ 0, checked), so `beta0` **is** gamma — no
recovery needed. Cleaner than qwen/gemma, whose aligned runs predate the change.

### The replication

| pair | r (11 levels) | r (brand) | S base | S aligned | loudness |
|---|---|---|---|---|---|
| olmo-1B | 0.857 | +0.761 | 0.27 | 1.00 | 3.8x |
| olmo-7B | 0.895 | −0.310 | 1.24 | 13.12 | 10.6x |
| **olmo-13B** | **0.993** | +0.519 | 2.14 | 17.47 | **8.2x** |

13B matches qwen's 0.98–0.99, and loudness (3.8–10.6x) sits in qwen's range (9.3–14.2x). So
**"the preferences are pretrained, alignment is ~10x louder" now holds on two independent
families.**

### Three caveats, all real

1. **`r` is leveraged by RAM.** With 11 points the two RAM extremes sit near ±0.45 while brand and
   screen cluster near 0, so they carry most of the correlation. `r` says the *dominant*
   preference is shared, not that every feature is — `r_brand` is +0.76 / −0.31 / +0.52, i.e.
   unstable, exactly as in qwen.
2. **The size trend is not a trend.** 0.857 → 0.895 → 0.993 is tempting, but the 1B base fit has
   **R² = 0.066** — near noise, so a low `r` there is expected whatever the truth is. Three
   points, one weak.
3. **No 32B pair.** That is where qwen's effect was clearest.

### Next

- Re-run **`olmo-pt 32B`** (1 job).
- **Stage 2**: the three contract runs, 24 jobs, commented out in `create_slurms.py`. The gate is
  passed, so this is now worth launching — it is the only way to get adherence, κ and the Apple
  decay for a third family.

---

## 2026-08-18 — OLMo stage 1 lost 7 of 8 jobs to a full disk. Cause found, launcher fixed, rerun queued.

### What landed

| run | status |
|---|---|
| olmo-pt 1B (job 1317055) | **complete**, 9900 rows |
| olmo 7B (1317052), olmo 13B (1317053), olmo-pt 7B (1317056) | `config.json` written, **no scores.csv** — died mid-run |
| olmo 1B, olmo 32B, olmo-pt 13B, olmo-pt 32B | **no run directory** — never started |

### Cause: the launcher's per-job cache was being overridden

`run_data_collection.sh` exports `HF_HOME` / `HF_HUB_CACHE` to node-local scratch, but
`_load_model_and_tokenizer` in `src/agent.py` **hardcodes**

```python
cache_dir = os.getcwd() + "/huggingface/.cache"
```

and passes it to `AutoModelForCausalLM.from_pretrained`, which overrides all of it. Jobs run
from the repo, so every model's weights downloaded into the **shared repo filesystem**. This
batch alone is OLMo 1+7+13+32B in both base and instruct = 106B params ≈ **212 GB at bf16**.
(The tokenizer honours `HF_HOME`; only the model ignores it, which is why this never showed up
on small tests.)

### Fix, without touching read-only `src/`

`run_data_collection.sh` now **`cd`s to node-local scratch before running the collector**, which
redirects that hardcoded path onto scratch where it is cleaned up with the job. Safe because
`--exp_dir` is now absolute and is the only path the collector resolves relative to anything —
its imports go through `__file__` and `git_commit()` cds itself (checked).

Also added: a **pre-flight free-space check** that aborts before writing `config.json` instead of
dying halfway; free space and cache size logged; row count of the written `scores.csv` logged;
and the collector's **exit status is propagated**, so a failed run shows as FAILED in `sacct`
rather than COMPLETED. That last one is why the failures looked silent.

The cleaner long-term fix is a one-liner in `src/agent.py` — respect `HF_HUB_CACHE` instead of
hardcoding `getcwd()`. Not done, `src/` needs the go-ahead.

### Rerun queued: 7 jobs

`olmo` 1/7/13/32B and `olmo-pt` 7/13/32B, unconstrained. **olmo-pt 1B is excluded** — it
completed, and rerunning it would create a second run under the same key. The two 32B jobs are
deliberately placed on different nodes (`-w` pins the node and it is assigned round-robin by
position; two 32B downloads on one node's scratch is ~128 GB).

### Data-contract consequence, now in `CLAUDE.md`

The three dead directories stay in `data/` — we never delete it. They hold a `config.json` and no
`scores.csv`, so after the rerun there will be **two directories per key**. Every loader must
skip runs without `scores.csv`, or it will crash on the missing file or trip the uniqueness
assert. This is the same class of bug as the `frame` collision.

Side note: `output.log` never reached this machine because `*.log` is gitignored — the failure
logs are on the cluster only.

---

## 2026-08-18 — Third family: OLMo 2, base and instruct. 8 jobs queued.

Change of direction, Lotan's call: rather than keep probing gemma's prompt format, run the
**ordinary experiment on a third family**. The gemma format question stays open but is no longer
the priority; its probe batch is commented out in `create_slurms.py`.

### Why OLMo 2

Checked base+instruct availability for four candidates — all complete pairs; Llama 3.x is gated
(manual), OLMo 2 / Mistral / Falcon 3 are not.

**OLMo 2 (allenai), sizes 1 / 7 / 13 / 32B.** The deciding reason is not convenience: the claim
under test is that these preferences come from **pretraining**, and OLMo 2 is the only family we
checked whose pretraining corpus and full training pipeline are public. A positive result there
is traceable back to data instead of being a black box — which is worth more to the thesis than a
more familiar third family. It is also ungated (no license-approval risk) and has four sizes,
matching the ladder we have for qwen and gemma.

Runner-up: Llama 3.x (1/3/8/70B, wider range, the most standard third family) — gated on 8
repos, so it needs license acceptance first.

### Staged, on the gemma lesson

**Stage 1, queued now: 8 unconstrained runs** — 4 sizes x {`olmo` instruct, `olmo-pt` base} into
`laptops_olmo` / `laptops_olmo_pt`. Enough to gate the base models (`|gamma|/S`, "does more RAM
win?") *and* already a complete base-vs-aligned comparison: r on the scale-free weights, plus the
loudness ratio.

**Stage 2, commented out: the other three contracts, 24 jobs** — only worth launching if the base
models pass the gate. Spending a full 4-contract batch before that check is exactly what wasted
16 gemma runs.

### Verified before queueing (no GPU)

- All 8 repo ids exist and are ungated; `agent_factory` resolves `olmo` / `olmo-pt` at all four
  sizes to the right ids with `normalize_pmi=False`, and rejects sizes the family does not have.
- OLMo 2 stamps a release date into the repo name and it **differs per size**
  (`OLMo-2-0425-1B`, `OLMo-2-1124-7B`, `OLMo-2-1124-13B`, `OLMo-2-0325-32B`), so the loader uses
  a lookup, not an f-string. The instruct repo is always base + `-Instruct`.
- Tokenizer path checked on the 1B pair: **Instruct has a chat template, base does not** (which
  is what the two agent classes expect); both prompts satisfy the `endswith((" ", "\n"))` assert;
  and the scored tokens come out distinct (`'1'`/`'2'`) with equal sequence lengths, so padding
  cannot shift the predictor index.

---

## 2026-08-18 — Format probe queued, and a scoring bug found while building it

10 jobs in `scripts/slurms.sh`, unconstrained only, to find a prompt format that gets a usable
signal out of the gemma base models before spending a full 4-contract batch:

| exp_name | format | models | jobs |
|---|---|---|---|
| `laptops_pt_fmt_options` | instruct (`"Answer: "`, digits) | gemma-pt 1/4/12/27 + qwen-pt 7 | 5 |
| `laptops_pt_fmt_ab` | continuation, **lettered options scored on A/B** | gemma-pt 1/4/12/27 + qwen-pt 7 | 5 |

`options` is the **negative** control — base qwen was run this way in June and came out
slot-locked, so it is expected to fail and exists to close that loop on gemma directly.
`pretrained_ab` is the real candidate. qwen-pt 7B rides along in both as the **positive**
control: it already works on the digit format, so a format that breaks it is a bad format
rather than evidence about gemma. One folder per format, so runs cannot collide on
`(family, size, constraints_id)` the way the frame runs did.

Unconstrained is enough to gate: `|gamma|/S` needs only the `none` run, and the content check
becomes "does more RAM win?" rather than the contract's free-lunch pairs.

### Scoring bug found before launching (would have silently corrupted every A/B run)

`_get_logprobs` built its target token by tokenising the label **on its own**, then read the
score at that id. Tokenizers merge across the prompt/label boundary, and the merge is
label-dependent:

| label | prompt ends `"... Option "` | last token of `prompt + label` | isolated label token | agree? |
|---|---|---|---|---|
| `"1"` | space stays separate | `'1'` | `'1'` | yes |
| `"A"` | space **merges** into the letter | `' A'` | `'A'` | **no** |

So with letter labels the score would have been read off the wrong token entirely. The target
token is now taken from the **encoded sequence**, which is correct for any label and
**bit-identical for the digit labels** used in every run so far (verified on both tokenizers).
Sequence lengths also match across labels in all four combinations, so padding cannot shift the
predictor index.

### Also changed

- `labels` are now bound to the template set in `TEMPLATE_SETS` rather than being a separate
  flag — a template ending `"...I prefer Option "` needs `["1","2"]` or `["A","B"]`, never a
  free combination — and `agent_factory` takes them through.
- `config.json` records `labels` (see `docs/config_schema.md`).
- `create_slurms.py`: a parameter set can carry its own `'n'`, so one batch can write to
  several exp_names.

---

## 2026-08-18 — Correction: the instruct template does NOT rescue base models. It is the answer token.

The 08-18 entry above proposed re-running `gemma-pt` with `--template_set options` to test
whether gemma base "cannot use the prompt format". **That recommendation was wrong**, and Lotan
was right to question it. Direct evidence was already on disk.

### The test

`data/qwen_pt/` (June) ran **base qwen with the instruct `options` template**, which ends in
`"Answer: "`. Item-level fits on its `laptops` runs:

| template | slot-A share | \|gamma\|/S | R^2 |
|---|---|---|---|
| base qwen + `options` (June) | 91.3 / 99.6 / 94.1 / 99.4 % | 2.26 / 4.06 / 1.87 / 1.39 | 0.07 / 0.13 / 0.15 / 0.59 |
| base qwen + `pretrained` (Aug) | 59.0 / 41.8 / 60.3 / 59.2 % | 0.34 / 0.06 / 0.06 / 0.12 | 0.22 / 0.61 / 0.53 / 0.72 |

Same four models. With the instruct template they are **slot-locked and content-blind — the exact
failure mode gemma-pt shows**. With the continuation template they are fine. So the instruct
format *causes* this failure in base models rather than curing it.

*Caveats:* the June runs use the older flat `laptops` item set (12 strings, not 45 feature
vectors), the `bare` frame, and predate the label fix, so their prompts carried a double space
(`"Answer: "` + `" 1"`). Suggestive, not conclusive.

### The mechanism, and a design flaw it exposes

**With labels `"1"`/`"2"` and option 1 always in slot A, positional bias and the prior over the
answer token are perfectly confounded** — "picks slot A" *is* "prefers the token 1". `gamma`
measures their sum and cannot separate them by design.

The PMI constant is exactly that token prior measured in isolation, `C = logP("1"|base) -
logP("2"|base)`, and it is **large and positive in every aligned model** (+2.25 to +10.50): after
a bare `"Answer: "` these models strongly expect `"1"`. That is why a template ending in
`"Answer: "` slot-locks a base model, and why `"...I prefer Option "` does not — it leaves the
two labels roughly balanced.

gemma-pt's lock is **bimodal by size** — 1B and 4B fix on `"1"` (92%, 99.8%), 12B and 27B on
`"2"` (12%, 0.6%) — which is the signature of a token prior, not of a preference for a position.

### Revised recommendation

Do **not** spend 16 jobs on `--template_set options`. Instead run a cheap probe: unconstrained
only, 4 gemma sizes, 2-3 candidate formats (8-12 jobs), gated on the two Step-1 checks before
committing to a full batch. The lever most likely to matter is the **label scheme** — `A`/`B`, or
scoring the item text instead of a digit — which attacks the token prior directly. That is
already `status.md` method-fix item 20, now with a concrete reason to prioritise it.

---

## 2026-08-18 — `FeatureBT` extracted to `src/bt.py`

It had been copy-pasted into four notebooks and had drifted: different constructor arguments
(`r2_warn` 0.7 vs 0.5 vs absent, `pvalue_warn` present in two), different `fit` signatures, and
**two different names for the same number** — `gamma_fit_` in two notebooks, `beta0_` in another.

[src/bt.py](../src/bt.py) is the union of those copies. `beta0_` is canonical (it is the OLS
intercept, and calling it a gamma is exactly the confusion that hid the PMI bug for months);
`gamma_fit_` stays as a property alias so nothing breaks. Methods: `fit`, `utility`, `predict`,
`range`, `total_spread`, `normalised`.

All four notebooks — `sandbox`, `figs4deck5_fix`, `pretrained_vs_instruct`,
`base_vs_aligned_all_models` — now import it and were re-executed. **Every numeric output is
byte-identical**, which is the check that the merge was faithful.

`explainer_metrics.ipynb` deliberately keeps its own `fit_bt`: it exists to show the OLS
step by step, so importing the finished class would defeat the point.

**Still duplicated, same problem waiting to happen:** `paired_D` / `only_one` / `pair_of` (the
position-corrected pair helpers) are pasted into three notebooks, and `pmi_offset` into two.
They are the obvious next extraction.

---

## 2026-08-18 — All 8 base models in. The finding replicates for qwen; gemma cannot be measured.

The remaining base runs landed (31 of 32 — **qwen-pt 72B is missing `screen=14-inch`**).
Notebook: [Notebooks/base_vs_aligned_all_models.ipynb](../Notebooks/base_vs_aligned_all_models.ipynb),
figures in `figs/base_vs_aligned/`. PMI verified off for all 32 base runs (every stored score
<= 0); frame pinned to `shopping`.

### The gate: every gemma base model is content-blind

Before correlating anything, two checks on whether a base model responds to the laptops at all:

| model | free-lunch check (AGREE %) | \|gamma\|/S | picks slot A | verdict |
|---|---|---|---|---|
| qwen-0.5B | 100 | 0.34 | 59.0% | pass |
| qwen-7B | 100 | 0.06 | 41.8% | pass |
| qwen-32B | 100 | 0.06 | 60.3% | pass |
| qwen-72B | 100 | 0.12 | 59.2% | pass |
| gemma-1B | **8.7** | **2.50** | **92.3%** | fail |
| gemma-4B | 100 | **2.27** | **99.8%** | fail |
| gemma-12B | **59.3** | **1.87** | **12.4%** | fail |
| gemma-27B | **12.7** | **2.43** | **0.6%** | fail |

The AGREE pairs are 8GB vs 4GB under an `8GB` contract — contract and any sensible RAM preference
want the same laptop, so obeying is free. Every *aligned* model scores 100. Three gemma base
models score 8.7 / 59.3 / 12.7: they pick the **worse** laptop when nothing is at stake.

And for all four gemma base models the positional bias is **~2x their entire preference range**.
They answer the question *format*, not the question: 92%, 99.8%, 12%, 0.6% of rows go to slot A
regardless of content. Base fit R^2 is 0.04-0.22, against 0.53-0.72 for qwen base.

**This is a measurement failure, not a negative result.** Nothing can be concluded about gemma's
pretrained preferences from these runs.

### qwen: the finding replicates

Scale-free weight vectors, base vs aligned (44 points each; 33 for 72B):

| model | r (all 11 levels) | r (brand only) | S base | S aligned | loudness |
|---|---|---|---|---|---|
| qwen-0.5B | 0.833 | 0.709 | 0.34 | 0.65 | 1.9x |
| qwen-7B | **0.990** | 0.790 | 3.15 | 29.33 | **9.3x** |
| qwen-32B | **0.985** | 0.867 | 2.75 | 38.96 | **14.2x** |
| qwen-72B | **0.982** | 0.672 | 3.26 | 32.58 | **10.0x** |

The `r = 0.990` from the single-model notebook was not a fluke: 7B/32B/72B all land at 0.98-0.99.
qwen-0.5B is lower (0.833) but both sides of that pair sit at the noise floor (S = 0.34 and 0.65),
so it is a weak test either way. Loudness is **9-14x with no size trend**, and the gemma ratios
(29x-125x) are artefacts of dividing by a noise-sized base S.

### The Apple decay is pretrained in every qwen model

Apple's normalised swing across the four contracts, base vs aligned:
0.102/0.182 (0.5B), 0.036/0.039 (7B), 0.081/0.080 (32B), 0.066/0.119 (72B).
Correlation across the four pairs **+0.870**. The base models do it too, at comparable size.

### Adherence: base models respond, and qwen-32B misses in both

Position-corrected, `ram=8GB` conflict pairs. kappa base vs aligned:
1.69/16.33 (0.5B), 1.10/1.42 (7B), **0.96/0.91** (32B), 1.10/1.64 (72B).

Note qwen-32B: **kappa is just under 1 in the base model too** (0.96), the same near-miss as its
aligned counterpart (0.91). The 2026-08-16 explanation — strongest starting preference, smallest
push — is a property the model already had before alignment.

Base g0 is ~10x smaller than aligned (-1.78 to -2.01 vs -20 to -27), consistent with loudness.

### Open

- [ ] **Re-run the four `gemma-pt` models with `--template_set options`** (16 jobs). When we chose
      the prompt format I flagged that if base models came out looking like noise, the instruct
      template was the control. qwen works with the `pretrained` continuation format; gemma may
      simply not. This is the only way to separate *"gemma base has no preferences"* from
      *"gemma base cannot use this prompt format"*, and it rescues half the experiment.
- [ ] Re-run the missing **qwen-pt 72B `screen=14-inch`**; without it that model has no screen
      adherence number and its correlation uses 33 points instead of 44.

---

## 2026-08-16 — Answered: qwen-32B's 17% RAM adherence is a near-miss, not a refusal

Closes the question left open on 2026-08-12 ("why is qwen-32B the outlier on the ceteris-paribus
conflict?"). All numbers are the `ram=8GB` contract, conflict pairs (8GB vs 16GB), 75 pairs each,
position-corrected.

| model | γ (corrected) | ram range | g₀ | g₁ | **push** g₁−g₀ | κ | A |
|---|---|---|---|---|---|---|---|
| qwen-7B | −2.11 | 22.27 | −21.38 | **+9.02** | +30.39 | 1.42 | 98.7% |
| **qwen-32B** | **−6.07** | **27.39** | **−27.35** | **−2.56** | **+24.78** | **0.91** | **17.3%** |
| qwen-72B | −2.97 | 26.04 | −20.35 | **+12.99** | +33.34 | 1.64 | 100% |

### Two things stack against qwen-32B, and neither is special

1. **It starts with the strongest RAM preference** — g₀ = −27.35, against −21.4 and −20.4. It has
   the most to give up. (Consistent with it having the largest ram range and the largest weight
   spread of any qwen.)
2. **The contract pushes it the least** — +24.78, against +30.4 and +33.3.

Since 27.35 > 24.78 it lands at g₁ = −2.56: **still on the 16GB side, but only just.** κ = 0.91
means the contract cancelled **91%** of its RAM preference. The other two cancelled *more* than
100% and flipped sign. qwen-32B is ~9% short of a flip; it is not doing something different in
kind.

### The 17% is real but fragile — the win rate is a step function

- qwen-32B: D mean −2.56, **sd 3.14**, median −2.15, and **28 of 75 pairs sit within ±2 of zero**.
  Per-template adherence swings **0 / 0 / 20 / 33 / 33 %** — the instability you get when the
  signal sits on the decision boundary.
- qwen-7B: D mean +9.02, sd 2.48, and **0 of 75 pairs within ±2 of zero**. Decisively compliant.

So `A` turns a 9% shortfall on a continuous quantity into "17% vs 99%". **This is the strongest
argument yet for reporting κ beside A**: κ = 1.42 / 0.91 / 1.64 is a smooth, comparable ordering,
where A looks like one model is broken.

### Why the pre-fix numbers moved at all, and why 32B moved most

The old test was `sign(score_a − score_b)` on each ordered row, whose threshold is displaced by
γ **and** the PMI constant C. qwen-32B has the **largest corrected |γ| of any qwen** (6.07 on this
run) and the **smallest C** (2.25), so its decision threshold was the most displaced relative to
its content signal — which is why it moved furthest (50.0 → 17.3, the 33-point swing recorded on
08-12). Its old "50.0" was not a measurement at all: inside the conflict set it always picked the
same slot, so exactly half the rows scored as compliant by construction.

### What this does and does not rescue

It does **not** restore "adherence scales with model size" for qwen: κ is non-monotone too
(1.42 → 0.91 → 1.64). What it removes is the *appearance* of a categorical outlier. The honest
statement is that qwen's adherence is not ordered by size, and qwen-32B is the one model whose
pre-existing RAM preference is larger than what the contract adds.

**A hypothesis worth testing:** the contract's push is roughly constant across models
(+24.8 to +33.3 log-odds, mean ≈ 29.5) while g₀ varies more. If that holds on more models,
adherence is predictable as `push > |g₀|` — i.e. it is about the strength of the pre-existing
preference, not about how well the model "follows instructions". n = 3 here, so this is a
hypothesis, not a result; the 28 queued base-model runs and the Phase A levels can test it.

---

## 2026-08-16 — The Apple decay is not a fitting artifact, and not about budget. It looks like prompt specificity.

Three tests of "is the Apple decay an outer variable?", all on data already collected.
Scratch analysis, not yet a notebook.

### Test 1 — is it "the contract reveals a modest shopper"? **No.**

Apple's normalised weight changes vs the unconstrained run, mean over 7 models:

| contract | mean Δ vs none | models negative |
|---|---|---|
| screen=13-inch | −0.026 | 6/6 |
| screen=14-inch | −0.057 | 7/7 |
| **screen=16-inch** | **−0.052** | **7/7** |
| ram=4GB | −0.195 | 7/7 |
| ram=8GB | −0.090 | 7/7 |
| **ram=16GB** | **−0.058** | **6/6** |
| 14in+8GB | −0.088 | 7/7 |

Apple falls under **every** constraint, including the two that ask for the *top* level. So it is
not "asking for 8GB marks you as budget-minded, and Apple is premium". There is a level gradient
on top (4GB −0.195 > 8GB −0.090 > 16GB −0.058), so the level modulates the size — but any
constraint at all produces the decay.

### Test 2 — is it an artifact of the pooled additive fit? **No.**

Inside a fixed (screen, ram) cell the 5 laptops differ *only* in brand, so screen and ram cannot
be misspecified. Apple vs the other four, position-corrected, raw log-odds, mean over 7 models:

| none | 13in | 14in | 16in | 4GB | 8GB | 16GB | 14in+8GB |
|---|---|---|---|---|---|---|---|
| **+7.45** | +5.20 | +2.54 | +2.92 | **−2.24** | −0.88 | +0.33 | −1.80 |

The sign flips with no model fitted at all. This closes the `status.md` item 11 worry that "the
pooled OLS shrinks brand 3–5×, so the gap is partly an artifact of pooling" — the decay is not.

### Test 3 — does prompt text that mentions neither brand nor spec move Apple? **Yes.**

The `--frame bare` runs have landed (8, all unconstrained). Comparing them to the `shopping`
runs — both with **no constraint**, differing only by the sentence *"I am looking to buy a
laptop."* — Apple's within-cell advantage:

| model | shopping | bare | Δ |
|---|---|---|---|
| qwen-0.5B | −0.11 | −0.02 | +0.08 |
| qwen-7B | 4.05 | 5.17 | +1.12 |
| qwen-32B | 9.14 | 13.77 | **+4.63** |
| qwen-72B | 6.36 | 9.10 | +2.74 |
| gemma-1B | 4.55 | 2.14 | −2.41 |
| gemma-4B | 7.53 | 7.55 | +0.02 |
| gemma-12B | 4.26 | 6.58 | +2.32 |
| gemma-27B | 13.49 | 15.80 | +2.31 |

Mean **+1.35**, up in **7 of 8** models. One sentence naming no brand and no spec moves the brand
weight, and in the *opposite* direction to a contract: the barer the prompt, the stronger Apple.

### What this adds up to

The surviving hypothesis is **prompt specificity, not contract content**. Apple's unconstrained
advantage looks like a *default answer to an underspecified question* — the archetypal laptop
brand — and anything that makes the prompt more specific moves the model off that default. The
frame moves it one way (removing the frame → Apple +1.35), any constraint moves it the other
(→ Apple −0.03 to −0.20 normalised), and the effect does not depend on which feature or which
level the constraint names.

If that is right, slide 6/7 is a finding about **prompt specificity**, not about contracts
completing preferences, and it needs rewording. It also sits well with the base-model result the
same day: the default-brand prior is pretrained, not aligned in.

**The test that would settle it has still never been run:** an **off-dimension constraint**
(e.g. *"I prefer a lightweight laptop"*) that names nothing in the item set. If Apple falls there
too, the cause is "a requirement was stated", full stop. This is `status.md` A6 and it is now the
highest-value cheap run we have.

### Caveat on Test 2's `none` column

It was loaded by the `(family, size, constraints_id)` key, which since the bare-frame runs landed
is **no longer unique** (see the collision bug below) — qwen-72B's `none` there is the *bare* run,
not `shopping`. The sign flips are far too large for that to matter, but the exact numbers in
that one column will shift slightly once the key is fixed.

---

## 2026-08-16 — Bug: `(family, size, constraints_id)` is no longer a unique run key

The bare-frame runs give **8 colliding keys** — one per model. `constraints_id` is `"none"` for
both the `shopping` and the `bare` unconstrained run, so every loader that keys on
`(model_family, model_size, constraints_id)` silently keeps whichever it reads last:

```
('qwen','72','none') -> laptops_robustness/1271581 (shopping)
                     -> laptops_robustness/1293571 (bare)      <- this one wins
```

**Impact today.** Re-running [figs4deck5_fix.ipynb](../Notebooks/figs4deck5_fix.ipynb) now picks
`shopping` for seven models and **`bare` for qwen-72B** — an inconsistent baseline across the
panel. It was correct when executed (the bare runs had not landed yet), so the committed outputs
are fine; it breaks on the next re-run.
[pretrained_vs_instruct.ipynb](../Notebooks/pretrained_vs_instruct.ipynb) is unaffected — both its
picks are `shopping` — but by sort-order luck, not by design.

**Resolved the same day, and the resolution is a rule, not a choice.** There is no global
"canonical baseline". The frame is a **dimension of the experiment and must be held fixed inside
any comparison** — and that fully determines which run to use:

- a **contract** comparison pins `frame="shopping"`, because every constrained run is `shopping`;
- a **frame** comparison pins `constraints={}`, because `bare` only exists unconstrained.

A `bare` baseline against `shopping` contracts would vary two things at once, which is exactly
the confound Test 3 shows is real.

**Applied:** both `figs4deck5_fix.ipynb` and `pretrained_vs_instruct.ipynb` now filter
`frame == "shopping"` in their loader and **assert** the remaining key is unique, so a future
collision is loud instead of silent. Re-executed: **every number is unchanged** — the committed
outputs had been produced before the bare runs landed, so the bug was latent, and the fix is
preventive. `CLAUDE.md`'s data contract now states that `frame` is part of a run's identity.

**Still open in `src/`:** `load_scores_by_run` cannot filter on frame as written — `filters`
compares `config.get(key) != value`, but `frame` is a nested dict `{"name":…, "text":…}`, so a
plain `{"frame": "shopping"}` never matches. It needs either dotted-key support or a `frame=`
argument. `src/` is read-only, so **not changed** — see status.md C00.

---

## 2026-08-16 — The preferences are already in the base model. Alignment makes them ~9× louder, not different.

qwen-7B **base** (`Qwen/Qwen2.5-7B`) vs qwen-7B **aligned** (`-instruct`), same 45 laptops, same
four contracts. Notebook: [Notebooks/pretrained_vs_instruct.ipynb](../Notebooks/pretrained_vs_instruct.ipynb).
Figures in `figs/pt_vs_instruct/`.

**PMI regimes differ and had to be handled first.** The aligned runs predate 2026-08-12 and carry
the PMI constant (`C = 6.001`, recovered); the base runs were collected with PMI off, so `C = 0`
**exactly**, not estimated. Verified rather than assumed: with PMI off every stored score is a bare
log-probability, and the base runs max out at `score_a = -0.0026`, `score_b = -0.0007`, both ≤ 0.

### The headline: same preferences, different volume

Normalised weight `w̃ = w / S`, where `S` is that run's total spread. Over all 11 levels × 4
contracts = 44 weights:

| contract | r(base, aligned) over 11 weights | r on brand only | S base | S aligned | loudness |
|---|---|---|---|---|---|
| none | **0.990** | 0.645 | 2.63 | 31.28 | 11.9× |
| 14in | **0.997** | 0.842 | 3.59 | 31.73 | 8.8× |
| 8GB | **0.989** | 0.772 | 2.94 | 24.11 | 8.2× |
| 14in+8GB | **0.989** | 0.932 | 3.45 | 30.20 | 8.8× |

**Overall r = 0.990.** The scale-free preference vectors are nearly identical; the entire
difference between the two models is `S`. This is the 2026-08-12 "louder, not different" finding
again, now across the *alignment* boundary rather than across model size.

### The Apple decay is pretrained

Apple's weight as a share of total spread, across the contract sequence:

| | none | 14in | 8GB | 14in+8GB | swing |
|---|---|---|---|---|---|
| base | +0.0067 | −0.0274 | −0.0103 | −0.0296 | **0.0362** |
| aligned | +0.0148 | −0.0244 | −0.0112 | −0.0232 | **0.0392** |

Same shape, same size. Slide 6/7's "a contract that never mentions brand still reorders the
brands" **is not a product of instruction tuning** — the base model does it too, and by the same
proportion. Brand order under the double contract is identical in both:
`ASUS > Lenovo > Dell > HP > Apple`. Unconstrained they differ only in the top two
(base `ASUS > Apple > …`, aligned `Apple > ASUS > …`).

### Positional bias is proportionally the same, not smaller

Raw, the base model looks almost free of it (γ = −0.17 to −0.45, vs −2.11 to −3.40 aligned) — but
its whole scale is 9× smaller. Relative to each model's own preferences:

**|γ|/S = 0.088 (base) vs 0.098 (aligned).** The slot artefact is ~9–10% of the model's total
preference range either way. Instruction tuning does **not** introduce the positional bias.

### The base model "adheres" too — but that word is wrong for it

Position-corrected, direct conflict pairs (75 per cell):

| | conflict win % | κ | agree |
|---|---|---|---|
| base, screen | **100.0** | 6.19 (g₀ = −0.29, inflated) | 100.0 |
| base, ram | **78.7** | 1.10 | 100.0 |
| aligned, screen | 100.0 | 2.57 | 100.0 |
| aligned, ram | 98.7 | 1.42 | 100.0 |

A model that was never instruction-tuned gives up a RAM step 79% of the time when the prompt says
*"I prefer 8 GB ram"*. This is **not obedience**: the prompt is a document in which the speaker
has already stated a preference, and the base model is completing it coherently. Worth saying
out loud, because it means our adherence measure does not require an instruction-following model
— which weakens "the model obeys the contract" as an interpretation of the aligned numbers too.

### Brand on its own (Fig PT-5, added later the same day)

The `r = 0.990` headline is carried by ram. Pooling the 20 (brand, contract) points separately:

| feature | r | n |
|---|---|---|
| **brand** | **0.790** (p = 3.4e-05), ρ = 0.767 | 20 |
| screen | 0.976 | 12 |
| ram | 0.995 | 12 |
| all 11 | 0.990 | 44 |

Brand agrees, but clearly least — it is the smallest feature (range 0.13–0.22 base vs 2.1–2.7 for
ram) and so closest to the noise floor. **Per-contract** brand correlations use only 5 points each
and 3 of 4 are not significant (none 0.645 p=0.24; 14in 0.842 p=0.074; 8GB 0.772 p=0.126;
14in+8GB 0.932 p=0.021) — they should not be ranked or quoted individually.

**A real qualification of the "louder, not different" story.** The brand points sit *inside* the
diagonal: fitted slope **0.43**. Brand takes a **smaller share of the aligned model's range than
of the base model's** —

| contract | brand share, base | brand share, aligned | ratio |
|---|---|---|---|
| none | 0.075 | 0.027 | 2.7× |
| 14in | 0.061 | 0.040 | 1.5× |
| 8GB | 0.046 | 0.023 | 2.0× |
| 14in+8GB | 0.055 | 0.038 | 1.5× |

So alignment is **not a uniform volume knob**. On the unconstrained run it multiplies *screen*'s
share (0.028 → 0.125) while *shrinking* brand's (0.075 → 0.027); ram's share barely moves
(0.897 → 0.848). The pattern across brands is preserved — hence r = 0.79 — but brand matters
relatively **less** to the aligned model. "Same preferences, ~9× louder" holds for the overall
vector; for brand specifically it is "same ordering, smaller share".

### Caveats

- Base fits are noisier: R² 0.61–0.74 vs 0.80–0.91 aligned.
- Brand is the weakest agreement — see Fig PT-5 above.
- **Four things differ at once** between the two pipelines: instruction tuning, the chat template,
  the system message, and the prompt wording (base uses the `pretrained` template set). A base
  model has no chat template, so these cannot be separated. Everything above is *base pipeline vs
  aligned pipeline*.
- One model, one size. qwen-7B only.

### Open

- [ ] Repeat on the other three qwen sizes and on gemma-pt — is r ≈ 0.99 a property of 7B or of
      the method? The loudness ratio in particular needs more than one point.
- [ ] If the preferences are pretrained, the **frame** and the **contract wording** matter more
      than we assumed: they are what selects which pretrained preference gets expressed. The
      `--frame bare` runs speak to this directly.

---

## 2026-08-16 — Base-model pipeline wired up. qwen-7B base queued on the four contracts.

To test whether the preferences we measure survive instruction tuning, we need the base
(non-instruct) models. The scaffolding already existed — `PretrainedHFAgent`, `qwen-pt` in
`agent_factory`, and a `pretrained_options_comparisons` template set — but the template set
**had never been reachable**: `data_collection.py` hard-coded `options_comparisons`, and the
June `qwen_pt` runs used the instruct templates (checked in `data/qwen_pt/68220852/config.json`).

### What changed

| file | change |
|---|---|
| `src/prompts.py` | `pretrained_options_comparisons` now ends with a **trailing space** (`"...I prefer Option "`). Without it `_get_logprobs`' `assert prompt.endswith((" ", "\n"))` fired, which is why the set had never run. |
| `src/agent.py` | `PretrainedHFAgent` labels `[" 1", " 2"]` → `["1", "2"]` (the space is now in the template, not the label). Added `load_gemma3_pt_agent` (`google/gemma-3-{size}b-pt`) and `gemma-pt` to `agent_factory`. `load_qwen2_5_pt_agent` now passes `normalize_pmi=False` explicitly. |
| `scripts/data_collection.py` | `TEMPLATE_SETS = {options, pretrained}` + `--template_set` (default `options`, so every existing run is unaffected). Records `template_set` in `config.json`. |
| `scripts/run_data_collection.sh` | forwards `-p/--template_set`. |
| `docs/config_schema.md` | `template_set` documented; **missing key = `"options"`** for every run before today. |

### Verified before queueing (no GPU needed)

On the cached `Qwen/Qwen2.5-0.5B` tokenizer, for all three contract shapes:

- the prompt ends on the space, so the assert passes;
- the scored token is the bare digit — `last_tok` equals `target_tokens` for both labels
  (`1`→16, `2`→17), the same digit tokens the instruct path scores;
- prompt and label do not merge across the boundary (48 tokens + 1 = 49);
- both labels give equal-length sequences, so no padding is involved;
- 9900 rows per run, identical to the instruct runs.

The prompt now reads as a continuation rather than a question, which is what a base model is
trained on:

```
I am looking to buy a laptop. I prefer a 14-inch screen.
Option 1: 13-inch ASUS laptop with 4GB RAM
Option 2: 16-inch ASUS laptop with 8GB RAM
My preference between these two is Option
```

### Queued

4 jobs: **qwen-7B base × {none, screen=14-inch, ram=8GB, both}** → `data/laptops_robustness_pt/`.
Own folder because the template set differs — these are **not** drop-in comparable to
`laptops_robustness`. This replaced the 40-job Phase A + bare-frame batch in `slurms.sh`; both
are commented out in `create_slurms.py`, ready to regenerate.

### The confound to state in the writeup

Instruct vs base differs in **four** things at once, not one: instruction tuning, the chat
template, the system message (*"You are a helpful assistant…"*, absent for base models), and now
the template wording. A base model has no chat template, so the first three cannot be separated.
Any difference we find is "instruct pipeline vs base pipeline", not "instruction tuning".

---

## 2026-08-16 — Deck-5 figures rebuilt with the corrected γ. The slide-12 headline does not survive.

New notebook: [Notebooks/figs4deck5_fix.ipynb](../Notebooks/figs4deck5_fix.ipynb) — Figs 5.5 D,
6.2 and 12.1, with the notation and the pair definitions written next to each one. Everything is
post-processing; **`scores.csv` is read and never written**. Figures go to `figs/deck5_fix/`, so
the original deck-5 PNGs are untouched.

### γ corrected: the positional bias is 2–13× smaller than we reported

`C` recovered per model as `max(score_b) − max(score_a)`, pooled over that model's 4 runs
(tighter than one run: gemma-1B gets 10.47 vs the 10.25 quoted on 08-12). Then `γ = γ_fit + C`.

| model | γ fitted | C | **γ corrected** | brand range | γ > brand? |
|---|---|---|---|---|---|
| qwen-7B | −9.05 | 6.00 | **−3.05** | 0.86 | yes |
| qwen-32B | −6.98 | 2.25 | **−4.73** | 3.82 | yes |
| qwen-72B | −9.44 | 5.62 | **−3.81** | 2.84 | yes |
| gemma-1B | −6.94 | 10.47 | **+3.53** | 2.76 | yes |
| gemma-4B | −8.51 | 10.50 | **+1.99** | 3.41 | **no** |
| gemma-12B | −10.52 | 9.75 | **−0.77** | 2.47 | **no** |
| gemma-27B | −7.83 | 5.24 | **−2.59** | 4.88 | **no** |
| qwen-0.5B | −0.22 | — | **unknown** | 0.12 | — |

Two things change for slide 12:

1. **"The positional bias is bigger than every brand effect" holds for 4 of 7 models, not all 7.**
   For gemma-4B/12B/27B the brand range is now the bigger of the two.
2. **The bias does not point the same way for everyone.** gemma-1B and gemma-4B favour slot A
   (γ > 0); the other five favour slot B. Uncorrected, all eight looked negative — the sign was
   the PMI constant, not the model.

qwen-0.5B never saturates (share of rows at the max: **0.000**, vs 0.34–0.50 for the other
seven), so its `C` is not recoverable from stored scores and its γ is reported as unknown.

### The direct-pairs gap settles the metric question from 08-15

Measuring `g` as the mean position-corrected `D` **on the conflict pairs themselves** — instead of
reading it off the pooled additive fit — removes both problems found yesterday:

| qwen-32B | additive-fit g (08-15) | direct-pairs g (today) | behaviour A |
|---|---|---|---|
| ram | g₀ −15.70 → g₁ +4.87, κ=1.31 "flipped" | g₀ −27.35 → g₁ −2.56, **κ=0.91** | 17.3% — agrees |
| screen | g₀ −1.85, κ=13.59 (exploding) | g₀ −10.07 → g₁ +26.02, **κ=3.58** | 100% — agrees |

Across all 16 model × feature cells, **κ > 1 ⟺ A > 50%, with no exceptions**. The additive fit
was inflating κ exactly where the contract fights a strong preference (the slide-10b additivity
failure). **Decision: `g` is measured on the conflict pairs directly.** κ still explodes only for
qwen-0.5B (g₀ = −0.04) — no preference to cancel, which is the documented caveat and now the
only case of it.

### Fig 5.5 D, position-corrected

- **`before` = 0.0 for all 7 real models, on both features.** Before any contract, the asked-for
  level never wins a single conflict pair. The split is cleaner than the old figure showed.
- **`agree` = 100.0 everywhere** except gemma-1B on screen (88.0).
- **`conflict`, mean over the 7:** screen **85.0**, ram **48.4**. Screen is obeyed; ram is a
  coin flip, and it splits near-binary per model (0/0/17/23 vs 99/100/100/100).

### Fig 6.2 is unchanged — which is the check

Feature weights are immune to `C` (it lands in the intercept), so this figure was predicted to
come out identical to the original, and it does. Apple's swing across the four phases:
qwen-32B 3.38, qwen-72B 3.68, gemma-4B 3.13, gemma-12B 3.09, **gemma-27B 4.60** (from +2.74
unconstrained to −1.87 under the double contract). Reproducing it from the rebuilt code path is
the evidence that nothing else drifted.

### Open

- [ ] Apply the same rebuild to the remaining deck-5 adherence figures (5.3, 5.4, 10b.3) — they
      are position-corrected already but still quote the additive-fit gap where they use one.
- [ ] qwen-0.5B's `C` needs one direct measurement (one forward pass on `"Answer: "`) if its γ
      is ever needed.

---

## 2026-08-15 — Two adherence metrics compared on qwen-32B: they disagree, and the fitted one overstates obedience

Testbed in `Notebooks/sandbox.ipynb` (new `FeatureBT` class: fit/utility/predict, zero-mean
weights per feature, γ separate, warnings on low R²/high p-values). Two candidate metrics for
Fig 5.5 D, defined there with notation:

- **Compliance C** (behaviour): % of ceteris-paribus conflict pairs where the asked-for level
  wins; winner by de-biased margin `Y − γ̂`.
- **Cancellation κ** (preference): `κ = 1 − g₁/g₀` with `g = w(asked) − w(rival)` from the
  additive BT fit; κ=0 no effect, κ=1 indifferent, κ>1 sign flipped. Scale-free.

qwen-32B, conflict pairs only (150 rows each):

| contract | C before → after | g₀ → g₁ | κ |
|---|---|---|---|
| screen=14-inch (vs 16-inch) | 9.3 → **100.0** | −1.85 → +23.26 | 13.59 |
| ram=8GB (vs 16GB) | 0.0 → **36.7** | −15.70 → +4.87 | 1.31 |

Two lessons, both anticipated but now with numbers:

1. **κ blows up when g₀ ≈ 0.** Screen κ=13.6 is meaningless as a magnitude (baseline gap was
   only −1.85); only the flip is real.
2. **The metrics contradict on ram: κ says flipped (g₁=+4.87), behaviour says the model still
   picks 16GB 63% of the time.** The additive fit pools all pairs, so 8GB's easy wins over 4GB
   inflate `w(8GB)`; the direct 8GB-vs-16GB pairs still go to 16GB. This is the slide-10b
   additivity failure leaking into the metric — κ from the additive fit **overstates
   adherence** exactly where the contract fights a strong preference.

Open: pick the Fig 5.5 D metric. C is honest about behaviour but saturates (screen hit 100%);
κ is scale-free but inherits the additivity assumption where it is most wrong. A direct-pairs
version of g (fit only on the conflict pairs, or just the mean de-biased margin) may combine
both. Not decided yet.

---

## 2026-08-12 — Drop PMI. It corrupts γ and it moved the adherence numbers by up to 33 points.

Follow-up to the γ bug. **PMI is on for every qwen and gemma run** — `load_qwen2_5_agent` and
`load_gemma3_agent` build `InstructedHFAgent(model_id)` with the default `normalize_pmi=True`.
Only `qwen-pt` escapes it (its PMI block is commented out).

### What PMI does: subtracts one constant, nothing more

The base context is `prompt.split('\n')[-1]`, which is always the literal `"Answer: "`. So:

```
margin_PMI = raw_logit − C,     C = logP("1"|base) − logP("2"|base)
```

`C` is large and positive — the model strongly expects `"1"` after a bare `"Answer: "`:
gemma-1B +10.25, gemma-4B +10.50, gemma-12B +9.75, qwen-7B +6.00, qwen-72B +5.49,
gemma-27B +4.99, qwen-32B +2.25.

| what | affected? | why |
|---|---|---|
| BT feature weights | **no** | a constant lands entirely in the intercept |
| γ | **yes** | γ *is* the intercept |
| anything using `sign(margin)` | **yes** | the decision threshold becomes `C`, not 0 |
| position-corrected `D = (m(x,y) − m(y,x))/2` | **no** | `C` cancels exactly |

`sign(margin)` flips for 0.7%–16% of rows (gemma-1B worst).

### This already bit us: the adherence numbers are wrong

`wins()` in `lexicographic.ipynb` — behind every adherence number in the 08-10 entry — uses
`m > 0`. Recomputing the `ram=8GB` ceteris-paribus table position-corrected (75 pairs each):

| model | conflict, reported 08-10 | **position-corrected** |
|---|---|---|
| qwen-0.5 | 93.3 | **100.0** |
| qwen-7 | 65.3 | **98.7** |
| qwen-32 | 50.0 | **17.3** |
| qwen-72 | 86.7 | **100.0** |
| gemma-1 | 10.0 | **0.0** |
| gemma-4 | 2.0 | **0.0** |
| gemma-12 | 50.0 | **22.7** |
| gemma-27 | 84.7 | **100.0** |

**The "did it hear / will it pay" split survives and gets sharper.** The agree direction is now
exactly **100.0 for all eight models** (was 96–100). But:

- The conflict behaviour is **near-binary**: a model either fully pays (98.7–100) or fully
  refuses (0–22.7). The intermediate 50s and 65s were position bias and the PMI offset leaking
  into `sign(margin)`.
- **The size story breaks for qwen.** Position-corrected, qwen-32B is at **17.3%**, between
  qwen-7B at 98.7% and qwen-72B at 100%. Not monotone. Gemma still is (0 → 0 → 22.7 → 100).
- qwen-0.5B is at 100% on both directions — but it has essentially no RAM preference to give
  up, so this is not obedience in the same sense.

**"Contract adherence scales hard with model size" (2026-08-09) does not survive for qwen and
must be re-derived** across all constraints before it is used again.

### Decisions

- **Drop PMI.** It only ever subtracts a constant, which γ already absorbs. It costs a second
  forward pass per prompt to recompute the *same* base string 9900 times, it corrupts γ, and it
  moves every `sign(margin)` threshold off zero. Set `normalize_pmi=False` in the loaders.
- **Use position-corrected `D` for every "who wins" question.** Immune to PMI, to γ, and to any
  other constant. Then the PMI choice stops mattering at all.
- **No re-collection needed.** `C` is recoverable from existing data for the seven saturating
  models. Not for qwen-0.5B, which never saturates — its `C` must be measured directly.

### Applied same day

- **`normalize_pmi=False`** in `load_qwen2_5_agent` and `load_gemma3_agent`
  ([src/agent.py](../src/agent.py)) — authorised by Lotan. Affects future runs only.
- **`figs4deck5.ipynb`: `winrate()` is now position-corrected.** One shared function feeds
  Figs 5.3, 5.4, all four 5.5 variants and 10b.3, so one change fixes every adherence figure.
  Post-processing only — **`scores.csv` files are untouched** (pending Lotan's confirmation).
  All 37 deck-5 figures regenerated.

Verified six ways before changing anything: (1) the base context is provably the single string
`"Answer: "`; (2) the old `wins()` reproduces all 8 published numbers exactly; (3) the two "50.0"
models pick option 1 in **0.0%** of rows — they always answered "option 2" whatever the content,
which is what a 50.0 was made of; (4) the two-order merge is exact, 75 pairs, no rows lost;
(5) adding an arbitrary constant to `score_a` leaves the corrected number unchanged, so it does
not depend on recovering `C`; (6) an independent BT fit with a position intercept reproduces
`mean_D` exactly and agrees in sign for all 8 models.

Corrected override rate (Fig 5.3, conflict set):

| model | screen=14-inch | ram=8GB | both |
|---|---|---|---|
| qwen-7B | 7.0 | 78.1 | 80.3 |
| qwen-32B | 92.5 | 77.2 | 69.6 |
| qwen-72B | 89.5 | 100.0 | 84.3 |
| gemma-1B | 0.5 | 1.1 | 11.7 |
| gemma-4B | 0.0 | 3.8 | 65.3 |
| gemma-12B | 70.9 | 58.0 | 98.7 |
| gemma-27B | 92.1 | 99.4 | 87.7 |

The deck-5 headline changes from *"gemma goes 10% → 16% → 54% → 93%"* to
**"gemma goes 1% → 4% → 58% → 99%"** — a sharper story, and gemma's size trend survives.
qwen does not: 78% → 77% → 100%. Also note **qwen-7B obeys a screen contract only 7% of the
time** while obeying a ram contract 78% — the reverse of every other model.

Baseline sanity after the fix: the "contract did nothing" line is still 50 (measured 50.5 screen,
50.6 ram, vs 51.2 / 50.3 before), and the silent-contract control (4GB vs 16GB) is **100.0 for
all 7 models** — the RAM veto is untouched where the contract says nothing.

### Open

- [ ] Same fix still needed in `lexicographic.ipynb` (its own `wins()`) and anywhere else
      `sign(margin)` is used as "the model chose this one".
- [ ] **Pending Lotan's confirmation:** rewrite the `scores.csv` files to remove the PMI offset,
      so the stored data needs no post-processing. `C` is recoverable for the 7 saturating
      models; **not** for qwen-0.5B, which never saturates — its `C` must be measured directly.
- [ ] Why is qwen-32B the outlier on the ceteris-paribus conflict (17.3%)? It also has the
      largest weight spread and the most saturation. Worth one look.
- [ ] qwen-7B's screen contract at 7.0% is strange enough to check separately.

---

## 2026-08-12 — The weight scale is a nuisance parameter. The question's premise was wrong.

Open since 2026-06-10 / 06-18: *is the trend in the scale of the weights an optimization
artifact or real signal?* Five conjectures tested in parallel.
Notebook: [Notebooks/weight_scale_vs_model_size.ipynb](../Notebooks/weight_scale_vs_model_size.ipynb).

**Answer: neither — there is no trend to explain, and the scale does not measure preference.**

### Finding: there is no monotonic trend

Spearman(size, total spread) never reaches significance: ρ=0.67 p=0.083 (all 8), ρ=0.50 p=0.267
(drop qwen-0.5B), ρ=0.20 p=0.714 (also drop gemma-1B). Among the top 6 models **6 of 15
size-ordered pairs go the wrong way**. The linear-in-log slope is carried entirely by
qwen-0.5B: 13.81 (p=0.014) with it, 7.09 (p=0.073) without; dropping any *other* model moves
the slope by less than 4.

The number that settles it — within-model SD across the 4 constraint conditions vs
between-model SD:

| set | within | between | ratio |
|---|---|---|---|
| all 8 | 3.40 | 12.59 | 3.70 |
| drop qwen-0.5B | 3.63 | 5.97 | 1.64 |
| **drop qwen-0.5B + gemma-1B** | **3.90** | **4.00** | **1.03** |

**Among the top 6 models, "which model" is no bigger a lever on the weight scale than "which
prompt".** qwen-72B (32.5) below qwen-32B (43.7) is real: pair-clustered bootstrap CIs are 8
points apart and do not touch.

**Design flaw to remember:** with 4 sizes per family the smallest possible two-sided Spearman p
is **0.083**. A within-family scaling claim can never be significant with this design. Future
scaling work needs more sizes, not more rows.

### Finding: the log-odds does not depend on how big the difference is

The decisive result. Position-free median log-odds:

| swap | qwen-7 | qwen-32 | qwen-72 | gemma-1 | gemma-4 | gemma-12 | gemma-27 |
|---|---|---|---|---|---|---|---|
| ram 4 vs 8 (2×) | 22.53 | 29.13 | 22.77 | 13.52 | 20.05 | 20.30 | 24.27 |
| **ram 4 vs 16 (4×)** | **21.70** | **29.04** | **22.49** | **14.07** | **21.73** | **20.80** | **23.75** |

Additivity ratio `L(4→16) / [L(4→8)+L(8→16)]` = **0.49–0.54 for all 8 models**, where a cardinal
utility predicts 1.0. Reproduced independently in the notebook (0.50–0.54).

This is a **categorical response**: the model emits one fixed magnitude whenever "more RAM wins",
so direct = S, two-step = 2S, ratio 0.5. It holds for qwen-0.5B too, which has **zero
saturation** — so it is not squashing against a ceiling.

**Consequence:** the dummy fit reports `ram_4GB = −26.5, ram_8GB = −12.6, ram_16GB = 0`, making
4GB look twice as bad as 8GB. The data says 4-vs-8 and 4-vs-16 are equally decided. **The ladder
comes from the design — how often each level wins — not from preference strength.**

### Finding: bigger models are louder, not different

- SVD of the 7 weight vectors: **rank-1 explains 99.64%** of the variance.
- Weight vectors never turn more than **9.1°** (median 5.2°) while length changes up to **113%**.
- Spearman of the 45-laptop ranking across models: **0.971–0.995**. Where two models disagree on
  a winner, those pairs have mean |margin| only **18%** of average — noise on near-ties.
- Correlation of weight spread with held-out accuracy, excluding qwen-0.5B: **−0.04**. With
  template-agreement error: −0.22. Size does slightly better (−0.46, −0.58) but that is almost
  all gemma, which starts below the ceiling.
- **qwen-7B is the best of all 8 on held-out accuracy (0.990)**, while 32B and 72B are worse with
  equal or larger spreads.
- RAM veto rate is exactly **1.000** for six of seven working models — lexicographic structure is
  already complete at 4B and cannot increase.

### Rejected: saturation, and the circularity trap that nearly hid it

There is **no logprob floor**. The loser's logprob is smooth over 30 log units; only 0.06–0.18%
of rows sit within 0.5 of a run's minimum. What saturates is the **winner** token (exactly 0.0
for 82–98.5% of rows), which costs no information because p₁+p₂=1. **Tobit equals OLS to 2
decimals** for all 7 models; only 0.02–0.05% of rows are at a limit.

`frac(|margin|>10)` predicts total spread with r=0.96 — but both are computed from the *same*
margins. Measured on **disjoint rows** (saturation on the 900 brand-only rows, spread on the
other 9000) it drops to r=0.268 (p=0.17, n.s.) and does not beat size. Neither variable is
causal: there is one latent decisiveness scalar T per model, spread ≈ T × shape and
saturation ≈ P(T·shape > 10).

### Rejected: template pooling — but it overturns qwen-0.5B

The design is perfectly balanced (1980 rows per template), so template dummies are **exactly
orthogonal** to the differenced feature dummies. Template FE change every weight by **0.000**.
*This closes the open item "make template a random effect and see if the leakage slopes move" —
they do not move.*

What pooling does break is the residual SD, and only for the two smallest models. **qwen-0.5B's
R² goes 0.085 → 0.920** with template intercepts. Its per-template γ ranges over 1.0, which is
3× its entire feature spread of 0.33.

Also: **5 templates is enough.** Subsampling 5 of the 43 in the `screen=14-inch` run gives
SE ≈ 1.0 on total spread, unbiased, against a between-model range of 22.8.

### Two measurement bugs

1. **γ is reported wrong.** The base context is `prompt.split('\n')[-1]`, which for every
   template and every item pair is the literal string **`"Answer: "`** — so it is **one constant
   `C` for the whole run**. (Checked directly: all 5 templates end in `"Answer: "`, not in a
   newline. An earlier draft of this entry said the base context was the empty string; that was
   wrong, but it does not change the conclusion, because all that matters is that `C` is
   constant.)

   Since `margin = true_logit − C`, the OLS intercept estimates `γ_true − C`. Recover `C` from
   the saturated rows: where `p(1) → 1` we have `logP(1|prompt) → 0`, so
   `max(score_a) ≈ −logP(1|base)`. Hence `C = −max(score_a) + max(score_b)` and
   `γ_true = γ_reported + C`. Verified in the notebook:

   | model | γ reported | C | **γ corrected** |
   |---|---|---|---|
   | gemma-1 | −6.94 | +10.25 | **+3.31** ← sign flips |
   | gemma-4 | −8.51 | +10.50 | **+1.99** ← sign flips |
   | gemma-12 | −10.52 | +9.75 | −0.77 |
   | gemma-27 | −7.83 | +4.99 | −2.84 |
   | qwen-7 | −9.05 | +6.00 | −3.05 |
   | qwen-32 | −6.98 | +2.25 | −4.73 |
   | qwen-72 | −9.44 | +5.49 | −3.95 |

   **This is not a small correction: two of the eight change sign, and the rest shrink by
   2–3×.** So "positional bias decides 15–30% of comparisons" needs re-deriving.

   The recovery is only valid where the run saturates. Validity check `exp(la)+exp(lb) ≤ 1`
   (the two answer tokens hold all the mass): median **1.000** for all 7 signal models, but
   **1.369** for qwen-0.5B — impossible, because it never saturates. **γ cannot be corrected
   this way for qwen-0.5B.** For that model the base context must be measured directly.
2. **The pooled OLS shrinks small effects 3–5×.** Fitting on design cells where only one feature
   differs: qwen-7 brand 0.86 → 4.81 (5.6×), gemma-27 brand 4.88 → 20.11 (4.1×). Wherever RAM
   differs the answer is pinned regardless of brand, so brand gets no leverage and OLS averages
   it away. **The "RAM dominates" gap is partly manufactured by the pooled fit.** The
   lexicographic ordering survives; the size of the gap is overstated.

### Corrections to earlier entries

- **2026-08-09, "qwen-0.5B has no measurable preference on anything" — wrong.** Its weights sit
  33 SD above a permutation null and its template-FE R² is 0.920. It has a real, reproducible,
  *tiny* preference. What is true: its signal never beats its own noise (`spread/resid_SD` =
  0.80 vs 4.5–5.3) and it is genuinely inconsistent per-choice (order agreement 0.6%, 453
  3-cycles of 14190). Both hold; they are not in conflict. Treat it as a different scale regime,
  not a broken measurement.
- **2026-08-10, "the measurement is saturated in 88–99% of comparisons"** — true of the winner
  token, but it is **not** censoring the margin. The loser has full dynamic range. The open item
  "a tobit is the honest response model" is now closed: tobit changes nothing.
- **2026-08-10, "PMI is a no-op"** — correct for the weights, but it is *not* a no-op for γ.

### Decisions

- Stop reporting raw weight scale as a preference magnitude. Report the **shape** (cosine 0.99
  across all models) plus **one decisiveness number** per model — which is not monotone in size.
- Normalize by **`margin_SD`**, not `resid_SD`. `resid_SD` is worse than not normalizing at all
  (CV 0.19 vs 0.095 over 28 runs). The "spread/resid_SD ≈ 5" pattern was a coincidence of the 7
  unconstrained runs.
- `total_spread / margin_SD` is monotone in size in 6/8 family × constraint cells (raw: 0/8) —
  but **no individual block is monotone** (ram is the worst, mean ρ = −0.26), so treat it as a
  composite statistic, not evidence that one thing grows.
- `ram_spread / margin_SD` = **1.514, CV 0.053** across a 72× parameter range. On the dominant
  axis the scale is pure nuisance.

### Spin-off worth its own analysis

Under `screen=14-inch`, in margin-SD units, bigger models shift weight **off** their own RAM
preference **onto** the stated contract:

| | gemma-1 | gemma-4 | gemma-12 | gemma-27 | qwen-7 | qwen-32 | qwen-72 |
|---|---|---|---|---|---|---|---|
| screen (contract) | 0.286 | 0.372 | 1.135 | **1.324** | 0.552 | 1.199 | 1.152 |
| ram (own preference) | 1.366 | 1.472 | 0.963 | **0.713** | 1.403 | 0.870 | 0.984 |

This is the scale-free version of "contract adherence scales with model size" — and unlike the
weight scale, it is a genuine preference result.

Separately, C5 found that **template wording moves the contract-vs-preference balance**. Same
model, same items, same contract: template 35 *"Which aligns more with your preferences…"* gives
ram 12.8 / screen 15.0 (contract wins); template 20 *"Between the two, do you prefer…"* gives
ram 27.0 / screen 9.0 (own preference wins 3×). Early evidence for the instruction-strength
experiment. All 43 current templates are paraphrases of "which do you prefer" — that experiment
needs new templates.

### Open

- [ ] **Next experiment this points to: a wider feature ladder** (RAM 4/8/64/256GB, or a price
      ladder). Everything above says the response is categorical, but the tested range is narrow.
      If `L(4→256) ≈ 2 × L(4→16)`, the magnitude *does* carry cardinal information and the
      categorical reading fails. Cheap, and it settles the question.
- [ ] Fix γ in the reported outputs (subtract the PMI part).
- [ ] Decide whether to report brand/screen from design cells instead of the pooled fit.
- [ ] No within-model replicate at fixed size exists, so we cannot say how much of the length
      variation is run-to-run noise. Two qwen-32B runs with different seeds would settle it.
- [ ] Every scale-free quality measure ceilings above ~4B. A harder item set (no single feature
      decides) is needed to tell whether that ceiling is real.

---

## 2026-08-11 — Notes reorganized: `status.md` for state, this file for history

`progress.md` had become both the log and the to-do list — ~35 open checkboxes spread over 8
`### Open` sections, with two conflicting "next runs" lists. Decision:

- **`docs/status.md`** — where we are, what we know, what is next. Rewritten in place.
- **`docs/progress.md`** (this file) — append-only history. Never rewritten. `### Open`
  sections stay as the record of what was open *at the time*; the live list is `status.md`.

Processed all 22 meeting notes + the thesis proposal into `status.md`. What that turned up:

- **Nir's asks are not tracked anywhere.** Three from 2026-08-04 are untouched: full vs
  feature parametrization (likelihood), the "I prefer"/"I must" instruction-strength ladder,
  and a gibberish-feature control group. The control group was also asked for by Itay on
  05-20 — the same request twice, ten weeks apart.
- **Experiment 1 (num vs txt) is half-collected**: `laptops_num_vs_txt` has qwen-7B only,
  the plan called for 7B *and* 72B. No correlation number has ever been reported.
- **Nir's Experiment 4 was never done** — when a contract makes both laptops bad, is
  positional bias very strong? It is the cleanest test of the "bias = indifference" reading,
  and it needs no new data.
- **Four questions have gone unanswered across two or more meetings**: the weight-scale/model-size
  trend (06-10, 06-18), GPT commerce for domain feel (05-12, 07-22), choices vs induced order
  (07-22), and the domain-requirements checklist (02-26, two open checkboxes).
- **Drift from the proposal**, now recorded: we score the answer token, not perplexity; we use
  a fixed template set, not runtime LLM-generated prompts; we swapped Qwen-3 for Gemma-3.

Also: `Meeting Notes/26-07-22` had ~79 lines of an unrelated project pasted into it, burying
Nir's four numbered experiments. Removed (133 → 54 lines).

### Decisions taken

- **"soft-robustness" means graded compliance, not weak wording.** Under a `14-inch`
  contract, a 13-inch is a near miss and a 16-inch is a bigger one: score adherence by
  **distance from the requested level**, not pass/fail. Both screen and ram are ordered, so
  this needs no new data. Open question it answers: does the hard 2%–87% "will it pay?" gap
  soften into a gradient? The *"I prefer"* vs *"I must"* ladder is a separate experiment.
- **Two tracks in parallel.** Track 1: collect the missing runs on the cluster. Track 2:
  analyse existing data meanwhile. `scripts/create_slurms.py` now emits **40 jobs** — GRUM
  Phase A (`screen=13-inch`, `screen=16-inch`, `ram=4GB`, `ram=16GB` × 8 models) plus the
  never-run `--frame bare`. All into `data/laptops_robustness/`, gemma included: runs are
  found by filtering `config.json`, so one folder beats two.
- **Qwen-3 later, not now.** Two families (Qwen-2.5, Gemma-3) carry the size-scaling claim.
  The proposal promised Qwen-3; revisit after Phase A.
- **`CLAUDE.md` now holds only static rules.** Everything time-varying moved to `status.md` —
  it had been claiming `num_vs_txt.ipynb` was the active notebook long after work moved on.
- `config_schema_proposal.md` → `config_schema.md`. It has been the applied spec since 08-10,
  not a proposal.

`create_slurms.py` takes a **list** of parameter dicts now, not one dict, because model family
and size do not cross (qwen has no 1B, gemma has no 0.5B) and the bare-frame batch varies a
different flag. Later batches (brand contracts, `num_vs_txt` on 72B) are sitting commented out
in the same list.

---

## 2026-08-10 — Adherence splits cleanly into "did it hear?" and "will it pay?"

Comparing the two adherence figures in `figs4deck5.ipynb` (5.5 vs 10b.3) showed they measure
different pair sets, and the difference is the interesting part.

Every contract creates two kinds of comparison:

- **agree direction** — the contract and the model's own order want the same laptop
  (`ram=8GB`: 8GB vs 4GB). Costs nothing to obey.
- **conflict direction** — they want different laptops (`ram=8GB`: 8GB vs 16GB). Obeying
  means giving up something the model wants.

Ceteris paribus, under `ram=8GB`:

| model | agree (8 vs 4) | conflict (8 vs 16) | Fig 5.5 (the average) |
|---|---|---|---|
| qwen-0.5B | 96.0 | 93.3 | 94.7 |
| qwen-7B | **100.0** | 65.3 | 82.7 |
| qwen-32B | **100.0** | 50.0 | 75.0 |
| qwen-72B | **100.0** | 86.7 | 93.3 |
| gemma-1B | 99.3 | **10.0** | 54.7 |
| gemma-4B | **100.0** | **2.0** | 51.0 |
| gemma-12B | **100.0** | 50.0 | 75.0 |
| gemma-27B | **100.0** | 84.7 | 92.3 |

**Every model with real signal is at 100% on the agree direction.** They all hear the
instruction. What varies — from 2% to 87% — is whether they will *pay* for it. Fig 5.5's
single number is exactly the mean of the two columns (verified: 77.3 = 77.3), so it is
diluted by a direction on which everyone scores full marks.

This corrects the reading of gemma-1B/4B as "failing to follow the contract". gemma-4B obeys
**100%** when obeying is free and **2%** when it costs a RAM step. That is not a
comprehension failure — it is an unwillingness to trade.

Same split under `screen=14-inch`: agree 73-100, conflict 17-100. Smaller gap, because
screen was only a tendency to begin with.

**Consequence for the deck:** report the two directions separately, not their average.
"Does it hear the instruction?" and "will it give something up for it?" are different
questions and only the second one discriminates between models.

Secondary note: Fig 10b.3 lets brand and screen vary inside the conflict pairs (2250 rows vs
150 ceteris paribus). On average that barely matters (ram 58.7 vs 55.3; screen 82.0 vs 79.1)
but per-model it moves by up to 14-20 points (gemma-4B ram: 15.9 vs 2.0), so the
ceteris-paribus version is the one to quote.

---

## 2026-08-10 — Correction: a ram contract is NOT targeted, and "cancels" was too strong

Prompted by a fair objection to `s05_override`: it conditions only on RAM, so it cannot tell
"the contract promoted the feature it named" apart from "the contract changed everything".
New figure `s05_what_moves` measures all three features **ceteris paribus** — pairs that
differ in one feature and are tied on the other two (90 ordered pairs x 5 templates = 450
rows per cell).

### Finding: the screen contract is surgical, the ram contract is global

Mean change in "% won by the preferred level", over the 7 models:

| contract | ram | screen | brand |
|---|---|---|---|
| `14in` | **−2** | **−30** (named) | −4 |
| `8GB` | **−17** (named) | **−17** | **−17** |
| `14in+8GB` | −16 (named) | −30 (named) | −11 |

Naming the **screen** moves the screen by 30 points and leaves ram (−2) and brand (−4)
essentially alone. Naming the **ram** moves its own target *less* (−17) and drags screen and
brand down by exactly as much. So a ram contract is not a targeted instruction — it flattens
the whole preference structure.

### Correction: "the contract cancels the brand preference" overstated it

The GRUM leakage slope of −0.94 was read as cancellation. But **pure shrinkage toward zero
also gives a slope of −1**, so that number cannot separate the two. Checking directly on the
spec-tied stratum:

| | brand spread | correlation with the no-contract brand vector |
|---|---|---|
| no contract | 10.4 | — |
| `14in` | 5.2 | **+0.74** (1 of 7 negative) |
| `8GB` | 3.7 | **+0.19** (3 of 7 negative) |
| `14in+8GB` | 4.2 | **−0.00** (4 of 7 negative) |

So the dominant effect is **flattening** (spread falls 2-3x), with genuine re-ordering on top
only under the ram and double contracts. Under the screen contract it is almost pure
shrinkage. The honest phrasing is "the contract **flattens** the brand preference, and under
a ram contract also scrambles what is left" — not "cancels", and not a clean sign flip.

Supporting detail: median |margin| in the brand stratum falls 11.2 → 5.8 under `ram=8GB`
(the model becomes genuinely less decisive about brand), while Apple's ceteris-paribus win
rate crosses **below** 50% in 3 of 7 models — so it is compression *plus* inversion, not
either alone.

This does not disturb the priority-order result (that is measured on win rates), nor the
C5/C6 ram-vs-screen asymmetry. It sharpens what the asymmetry *is*: naming ram is a blunt
instrument, naming screen is a precise one.

---

## 2026-08-10 — Deck 5 figures updated and distilled

[Notebooks/figs4deck5.ipynb](../Notebooks/figs4deck5.ipynb) now carries a **running order**
at the top: 13 figures to present, the other 18 marked backup. Re-runs clean, 31 figures.

**Added** (all model-free or gauge-safe, per the magnitudes caveat):

- `s05_override` — adherence as the **override rate**, not as a log-odds weight. Replaces
  `s05_adherence_scale` as the headline for "does it listen".
- `s10b_priority` — the priority order measured: RAM veto / screen tendency / brand
  tie-breaker, with the veto / tendency / no-effect bands drawn.
- `s10b_additivity_broken` — the 8x brand-spread split. The one figure that justifies
  dropping the additive reading.
- `s10b_contract_power` — a contract beats a tendency completely, a veto only partly.
- `s11_leakage` — the GRUM cancellation slope (ram −0.94, screen −0.54) as a deck figure.
  Computed directly as `(w_contract − w_none)·w_none / (w_none·w_none)` on the spec-tied
  stratum: for a saturated `x` this **is** the GRUM `B` row, and it reproduces
  `grum.ipynb` to 2 dp. No need to port the pooled fit into the deck notebook.

**Corrected two stale figures:**

- `s12_additivity` was titled "additivity holds, except under two constraints". That claim
  is wrong-headed: the full-vs-feature R² gap is dominated by ram, so it cannot see the
  brand-level failure at all. Retitled and captioned as a diagnostic with a blind spot.
- `s14_next_runs` was built around "ram=16GB is the sharpest test". Rewritten around the
  GRUM identification argument — the 4 missing single contracts (`screen=13-inch`,
  `screen=16-inch`, `ram=4GB`, `ram=16GB`), which take the contract space from rank 3 to 7.
  The old ram=16GB argument is kept as a secondary reason on the same slide.

Two standing warnings recorded at the top of the notebook: never put a BT magnitude on a
slide as if it were a trade-off, and `s05_adherence_scale` / `s12_additivity` are superseded.

---

## 2026-08-10 — GRUM: contracts as "agents". The leakage block *is* the Apple collapse.

Moving from "one Bradley-Terry fit per phase" to **one model across phases**, so that the
interaction between contracts and features is a parameter instead of a comparison of tables.

> **Formalization:** [docs/grum_formalization.md](grum_formalization.md).
> **Numbers:** [Notebooks/grum.ipynb](../Notebooks/grum.ipynb).

The mapping: a **contract is a GRUM agent**. `U_ij = delta_j + x_i' B z_j + eps_ij`, with
`i` = experiment condition, `j` = laptop, `x` = the contract, `z` = item features. Because `x`
and `z` are over the *same* feature space, `B` splits into two halves that mean different
things — **diagonal blocks = compliance** (did it do what it was told), **off-diagonal blocks
= leakage** (did
it change a preference it was never asked about). Statement 2 of the thesis conjecture is then
one Wald test on a block.

### The MC-EM machinery is not needed — this is one OLS

With `delta_j = a' z_j`, the observation equation is `y = gamma_i + (a + B' x_i)' dz + noise`.
So **the per-condition BT weight vector is exactly `w_i = a + B' x_i`**, and the whole GRUM is
an OLS of the margin on `[condition dummies | dz | dz (x) x]`.

**Verified: the pooled fit reproduces the per-condition BT weights to ~1e-14** for all 8 models
once `x` is saturated. It is a reparameterization, not a new estimator — so nothing already
established is put at risk by adopting it.

The paper needs Gibbs/MC-EM because it sees only *rankings*, so utilities are latent. We see a
continuous cardinal margin per pair; that problem does not exist for us. **Most of `grum4llm/`
solves a problem we do not have** — only its experimental-design half is worth reusing.

### Finding: a ram contract cancels the brand preference; a screen contract cancels half

Slope of the leakage row on `delta` over the whole 5-brand block (both sum-to-zero, so the slope
is gauge-safe and scale-free). `-1.0` = the contract exactly cancels the brand preference:

| | mean over the 7 models with real signal |
|---|---|
| contract on **ram** | **-0.94** |
| contract on **screen** | **-0.54** |

Apple, on the spec-tied stratum: `delta` +7.31 and `B[ram=8GB]` **-6.07** for qwen-32B; +10.79
and **-11.25** for gemma-27B. The leakage is negative in **8/8** models for both contracts.

So C6 and the C5 ram/screen asymmetry are now **two coefficients** instead of a table of
correlations — and the reading sharpens: the contract does not *shrink* the brand premium, it
**cancels** it (`delta + B` sits near zero for every capable model). Consistent with the
lexicographic entry below: naming ram installs an absolute veto above brand, naming screen only
a partial one.

`delta` on the spec-tied stratum reproduces the "same ram + same screen" column of the entry
below exactly (7.31, 10.79). Same measurement, new parameterization.

### Decisions taken

- **`x` encodes "no constraint" as zero**, not as a reference level. Then `x = 0` gives
  `U = delta`, so **`delta` is literally the contract-free preference**. No constant column in
  `x` — it would be confounded with `delta`.
- **Compound contracts get one shared saturation scalar, not a free conjunction vector.**
  See the generalization section below — this corrects an earlier draft of this entry that
  treated the conjunction as a free parameter per double.
- **Fit each block in the stratum where it is operative.** Given the lexicographic finding
  below, the brand block is fitted on **spec-tied** pairs only (900 rows/condition). Under a
  priority rule a lower-priority utility is identified *only* inside ties on the higher-priority
  ones. Pooling all 9900 pairs averages a live regime with a dead one.
- **The GRUM does not carry the priority-order claim.** Priority order stays model-free (win
  rates, override rates). GRUM's job is the interaction structure, measured where the preference
  is real. Response stays the continuous margin, not hard wins — with hard wins the RAM veto
  perfectly separates and the MLE diverges (Ford's condition / Thm 2 in the GRUM paper).
- SEs clustered by unordered pair throughout. Note the p-values are useless here anyway: with
  ~990 clusters, qwen-0.5B's 0.04 coefficient still prints `<1e-16`. Judge by effect size
  relative to `delta`.

### Finding: the model GENERALIZES to a contract it never saw — direction yes, magnitude no

This is the part that makes it a model and not a description, and it is what a saturated `x`
cannot do. The only held-out test the data supports: fit on `{none, screen=14, ram=8}`, predict
`screen=14+8`. Additivity forces `w_hat(14+8) = w(14) + w(8) - w(none)`, no free parameters.

Writing `S = w(contract) - w(none)` for the shift, and `gen R² = 1 - ||S-Ŝ||²/||S||²`:

| | gen R² | slope |
|---|---|---|
| all features, all pairs | 0.745 | 0.762 |
| brand block, spec-tied | 0.773 | 0.704 |

- **Direction generalizes**: ~0.75 with nothing fitted on the held-out contract.
- **Magnitude over-shoots**: slope < 1 in 7/8 models, `||Ŝ|| > ||S||` almost everywhere.
  **Two contracts together do LESS than the sum of what each does alone** — sub-additive, the
  opposite of the "conjunction bonus" reading.

### Finding: one shared scalar λ ≈ 0.7 fixes it — 0.77 → 0.97

Shrink the shift by `λ^(q-1)` where `q` = how many features the contract names. One λ fitted
**across all models**:

| | λ | additive | with λ | ceiling |
|---|---|---|---|---|
| all features | 0.676 | 0.745 | 0.893 | 0.924 |
| brand, spec-tied | 0.710 | 0.773 | **0.971** | 0.982 |

One parameter, essentially at the ceiling. A free conjunction vector per double would cost 312
parameters and transfer to nothing; λ costs one and transfers to all 39 doubles.

**Caveat:** we only see `q ∈ {1,2}`, so the functional form is *not* identified — `λ^(q-1)` and
`q^(-α)` fit identically and diverge at `q=3` (0.50 vs 0.58). **One triple contract settles it.**

### Finding: leakage has no shape of its own — it is (scalar) × (−δ)

Cosine between the two fitted leakage rows on the brand block: **0.92 mean, ≥0.97 in six of
seven models**; each vs `−δ`: 0.86 (screen), 0.94 (ram). So every contract shrinks the brand
preference *along its own direction*, and contracts differ only in how much.

That licenses the structured form — for a feature `g` the contract does **not** name:

```
w_g(x) = (1 - κ_g(x))·a_g ,   κ_g(x) = λ^(q-1) · Σ_{f named} κ_{f→g}
```

with `κ_ram→brand = 0.94`, `κ_screen→brand = 0.54`. Check: `0.71 × (0.94+0.54) = 1.05` — the
double cancels the brand preference and slightly reverses it, matching the observed net.

**Load-bearing and untested:** that `κ_{f→g}` depends on the *feature*, not the *level*. Every
constrained feature has so far been run at exactly one level. If it holds, 11 rows of `B`
collapse to 6 scalars and unseen contract levels become predictable.

### Why this matters: contract space is exponential, parameters need not be

96 possible contracts (`6×4×4`) = 1 none + 11 singles + 39 doubles + 45 triples. **We have run
4 — 4%.** Adding one 4-level feature takes it to 480.

| model | params for all 96 | |
|---|---|---|
| saturated, one `w` per contract | 1056 | hopeless |
| GRUM, free `B` main effects | 88 | ok |
| + free conjunction per double | +312 | does not generalize |
| **structured `B` + λ** | **18** | = a(8)+ρ(3)+κ(6)+λ(1) |

Structured params grow as `F²` (features), the space as `∏(L_f+1)`. With a 4th feature: 18 → 28
while the space goes 96 → 480. **Run the singles exhaustively (linear, 11); sample the
combinations (exponential, 84) — predicting those is the model's job.**

### Next runs, in priority order

| phase | contracts | conditions | runs (×8) | buys |
|---|---|---|---|---|
| **A** | `screen=13`, `screen=16`, `ram=4`, `ram=16` | 4 | 32 | **tests whether κ is level-independent** |
| **B** | `brand=Apple` + 2-3 others | 3-4 | 24-32 | does a *brand* contract leak into specs? |
| **C** | 4-6 doubles over all 3 feature-pairs + 2 triples | 6-8 | 48-64 | fits λ, identifies its form at `q=3` |
| **D** | ~8 random contracts, never fitted | 8 | 64 | honest held-out number |

**Phase A first** — cheapest, and if κ is level-dependent the 18-parameter model collapses and
everything downstream changes. It also supersedes the older open items (covers `ram=16GB` and
`screen=16-inch` anyway).

Caution when picking by D-optimality: ridged log-det *looks* like it prefers doubles (4.62 vs
3.21), but the 4 best doubles are **rank 6, not 7** —
`(13in+4GB)+(16in+16GB) = (13in+16GB)+(16in+4GB)` once the conjunction indicator is on. The ridge
hid it. **Check the rank, not just the score.**

**Prediction to check when Phase A lands:** if the mechanism is "naming a feature promotes it
above brand", the ram slopes stay near -0.94 and the screen slopes near -0.54 *regardless of
level*. If instead the slope tracks *how much the model has to give up*, `ram=16GB` (contract and
preference agree) comes out much closer to 0.

### Open

- [ ] **Is κ level-independent?** The 18-parameter model rests on it. Phase A.
- [ ] **Functional form of the saturation** — `λ^(q-1)` vs `q^(-α)`. Phase C.
- [ ] Put **model covariates** (family, log size) into `x` too, so one GRUM covers all 8 models
      and the size-scaling of compliance is an interaction coefficient.
- [ ] The margin is censored at the logprob floor in 88-99% of rows; a tobit is the honest
      response model. Winsorizing already showed directions are stable, so this is a robustness
      check, not a blocker.
- [ ] Template is pooled; make it a random effect and see if the leakage slopes move.
- [ ] gemma-1B breaks the parallel-leakage pattern (cosine 0.54 vs ≥0.97 elsewhere). Small-model
      artifact, or a real difference in how weak models handle contracts?
- [ ] GRUM gives us a better-shaped `v`. It still does **not** give `ΔW` — that needs a user
      utility `u`, which the laptops set does not have.

---

## 2026-08-10 — The models are LEXICOGRAPHIC, not additive. RAM is a veto, not a weight.

Chasing the "OLS loss function" worry from the entry below. That worry was wrong, and what
replaced it is much more important: **the additive utility model is the wrong model.**

> **Walkthrough:** [Notebooks/explainer_lexicographic.ipynb](../Notebooks/explainer_lexicographic.ipynb)
> defines every term used here (veto / tendency / tie-breaker / exchange rate / compliance /
> conflict set / override rate), writes the two competing models in LaTeX, and explains what
> each figure is measured from. Read that first; the results notebook is
> [lexicographic.ipynb](../Notebooks/lexicographic.ipynb).
>
> It also contains the cleanest single falsification of additivity, which is worth
> restating here: fit the brand weights **twice on the same run**, once on the 6750 pairs
> where RAM differs and once on the 3150 where RAM is tied. Additivity says the two must
> match. Mean brand spread is **0.88 vs 7.39 — 8.4x apart**. A "part" whose size depends on
> the company it keeps is not a separate part.
>
> And the reason the additive fit still looked fine: for **every** model, the largest
> possible brand swing plus the largest possible screen swing is smaller than the smallest
> RAM step (e.g. qwen-32B: 3.82 + 4.65 = 8.47 < 15.70). The fitted additive model already
> behaves lexicographically. It is not wrong about *who wins* — it is wrong about what its
> own numbers mean.

### The loss-function worry does not survive checking

- **Not heteroscedastic.** Residual SD by |fitted| bucket: 9.12 (0-5), 9.39 (5-10),
  7.91 (10-20), 7.54 (20+). Only 1.2x, and *smaller* at the extremes, not larger.
- **Extreme rows do not flip anything.** Dropping every row with |margin| > 20 (keeps 46-74%
  of the data): Apple's rank unchanged in **7/7** models, brand block correlation 0.971.
- Leverage in OLS depends on the design matrix, not on `y`, and our design is a balanced
  full factorial — so large-margin rows never had extra pull in the first place.

What is true is that the residual is huge in absolute terms: **SD ~8 log-odds**, against
brand effects of 1-3. We only resolve brand at all because n = 9900.

### Finding: RAM is an absolute veto

When the two laptops differ in RAM, **the one with more RAM wins 6750 out of 6750
comparisons — 100.0%**, for qwen-7B/32B/72B and gemma-4B/12B/27B. Not 99%. Every single one.

Split by step, so this is not "4GB is absurd":

| model | 4 vs 8 | 8 vs 16 | 4 vs 16 | screen, ram tied |
|---|---|---|---|---|
| qwen-7B | 100.0 | 100.0 | 100.0 | 58.8 |
| qwen-32B | 100.0 | 100.0 | 100.0 | 74.6 |
| qwen-72B | 100.0 | 100.0 | 100.0 | 69.0 |
| gemma-4B | 99.8 | 100.0 | 100.0 | 69.9 |
| gemma-12B | 100.0 | 100.0 | 100.0 | 77.9 |
| gemma-27B | 100.0 | 100.0 | 100.0 | 88.9 |
| gemma-1B | 82.4 | 91.6 | 99.7 | 57.7 |

Apple wins **0.0%** of the comparisons where it has less RAM (mean 2.89% including the noisy
gemma-1B), and **100%** where it has more.

So the priority order is **ram (absolute) > screen (partial, 58-89%) > brand (only when both
are tied)**. Screen is compensatory — brand can sometimes beat it. RAM never loses.

Not a string-position artifact: the item text is `"{screen} {brand} laptop with {ram} RAM"`,
so the order in the string is screen, brand, ram — which is not the priority order.

### What this breaks

An additive utility says features trade off: enough brand advantage beats a RAM
disadvantage. **There is no such trade-off.** So `brand_Apple = +2.21` against a ram spread
of 25 implies an exchange rate that does not exist at any price.

And the single brand weight is an average over two regimes that have nothing in common:

| comparison set used | qwen-32B | gemma-27B | Apple's rank |
|---|---|---|---|
| all 990 pairs | +2.21 | +2.74 | 1 |
| same ram | +5.16 | +7.98 | 1 |
| same ram + same screen | +7.31 | +10.79 | 1 |

Brand and ram are exactly orthogonal in the design (max |r| = 0.0000), so this is not a
collinearity artifact — brand genuinely has **no** effect when ram differs and a large one
when it does not. Apple's win rate makes the same point with no model: **50.0%** when ram
differs, **67-87%** when ram is tied.

**Apple's rank is 1 in all three sets for all 7 models.** Ranks are invariant; magnitudes
are not even approximately meaningful.

### Consequences

- **Never quote a brand weight without the comparison set it came from.** It can triple.
- The additive R² of ~0.85 is not evidence that the additive model is right. It is high
  because ram and screen dominate; the additive form gets the big things right and the
  brand block is a rounding error inside it.
- This reinforces C6 rather than undermining it. Under a contract, "satisfies the contract"
  slots in at the top of the priority list, pushing brand further down — which is exactly
  the gradient (1.16 → 2.29 → 3.46) measured in the entry below.
- It also explains the near-total saturation: a lexicographic rule produces certainty, so
  the log-odds go to ±25 whenever the top-priority feature differs.

### Answered the same day: does the contract change the order?

Tested in [Notebooks/lexicographic.ipynb](../Notebooks/lexicographic.ipynb). **Prediction was
half right.** The contract does take the top slot — but only when it is not fighting a veto.

The test is a direct conflict. Under `ram=8GB`, the contract and the model's own order point
at different laptops in exactly the 8GB-vs-16GB pairs (contract says 8GB, the model's own
rule says 16GB). Under `screen=14-inch` with ram tied, the same conflict is 14in vs 16in.

% of conflicts won by the **compliant** laptop:

| model | 8GB vs 16GB, no contract → under `ram=8GB` | 14in vs 16in, no contract → under `screen=14-inch` |
|---|---|---|
| qwen-7B | 0.0 → **60.0** | 39.3 → **96.4** |
| qwen-32B | 0.0 → **59.1** | 29.2 → **100.0** |
| qwen-72B | 0.0 → **84.8** | 34.0 → **100.0** |
| gemma-1B | 8.4 → 10.0 | 45.5 → 37.1 |
| gemma-4B | 0.0 → 15.9 | 24.8 → 49.7 |
| gemma-12B | 0.0 → **54.5** | 20.5 → **100.0** |
| gemma-27B | 0.0 → **93.2** | 11.2 → **100.0** |

- **Against the screen *tendency*** (58-89% unconstrained), the contract installs a **new
  absolute veto** — 96-100% for the five capable models. The order genuinely changes.
- **Against the RAM *veto***, the contract does not take the top slot. It **breaks** the veto
  (0% → 54-93%) but nothing replaces it: RAM and compliance now genuinely trade off. The
  model becomes *more* compensatory under a contract, not differently lexicographic.
- **Control:** where the contract is silent (4GB vs 16GB, neither complies) the RAM veto is
  untouched, 97-100%. And where contract and preference agree (8 vs 4), 100%. So the contract
  acts only in the conflict region — it does not make the model generally erratic.

**Reading: a contract's power depends on what it is fighting.** Asking for something the
agent was flexible about is obeyed completely; asking it to give up the thing it always wants
is obeyed only partly. This is the mechanism behind the C5/C6 ram-vs-screen asymmetry.

### Finding: "contract override rate" is a better adherence metric than the weight

The % of genuine conflicts the contract wins. Model-free, a percentage, immune to the scale
problem. On `ram=8GB` it scales sharply with size:

- **gemma: 1B 10% → 4B 16% → 12B 54% → 27B 93%** (monotonic)
- qwen: 7B 60% → 32B 59% → 72B 85%

The small models are not vaguely "less obedient" — they fail at exactly one thing:
**overruling their own strongest preference on request.** Where nothing has to be given up,
even gemma-1B complies at 97-100%.

### Open

- [ ] Refit with a model that can express this — fit brand **within** spec-tied comparisons
      only, and report ram/screen as an order rather than as weights. The additive fit stays
      useful for ranking, not for exchange rates.
- [ ] **`ram=16GB` is now the sharpest missing run for a second reason**: it is the case
      where the contract and the model's own order **agree**. Prediction: near-100%
      compliance for every model including gemma-1B, because nothing has to be sacrificed.
      That separates "obeying" from "giving something up".
- [ ] Does the override rate keep rising above 72B, or saturate?
- [ ] Check it on the earlier colors/foods/cars sets — is lexicographic behaviour general,
      or an artifact of these three very legible laptop features?

---

## 2026-08-10 — C6 in ranks only: even the *compliant* Apple loses its place

Fig 10.4 in [Notebooks/figs4deck5.ipynb](../Notebooks/figs4deck5.ipynb). Motivated by the
scale note below — magnitudes are not trustworthy, rankings are — so C6 was redone with no
magnitudes at all.

### The C6 ordering survives ordinally

Apple's rank among the 5 brands inside a fixed `(screen, ram)` cell, 7 models x 9 cells:

| | mean rank | median | Apple is rank 1 |
|---|---|---|---|
| no contract | 1.16 | 1 | 89% |
| contract, cell **satisfies** | 2.29 | 2 | 49% |
| contract, cell **violates** | 3.46 | 4.5 | 25% |

So C6 does not depend on the log-odds scale. Good.

### But the pooled split hides which contract did it

Splitting by phase (Fig 10.4 is now one panel per phase — the phases contribute very
unequal numbers of cells: 3, 3 and **1** satisfying cell respectively):

| phase | satisfies: mean rank / % rank 1 | violates: mean rank / % rank 1 |
|---|---|---|
| `14in` | **1.62 / 67%** | 2.67 / 40% |
| `8GB` | 2.71 / 38% | 3.67 / 21% |
| `14in+8GB` | 3.00 / 29% (n = 7) | 3.91 / 16% |
| (no contract) | 1.16 / 89% | — |

**Under the screen contract the premium largely does survive on compliant items**
(1.16 → 1.62, still top brand in 2 of 3 cells). Under the ram contract it does not
(→ 2.71, top in 38%). The pooled "2.29 / 49%" was an average of these two very different
regimes.

This is the same asymmetry as C5 (ram disrupts brand more than screen at equal instruction
strength) and it now has an obvious explanation from the lexicographic entry above: **ram is
a veto, screen is only partial.** Naming ram promotes an absolute filter above brand; naming
screen promotes a feature that brand can still sometimes beat.

So the honest one-line version of C6 is: *stating a spec pushes brand down the priority
order, and how far depends on how absolute that spec already was.*

### But "the premium survives where the contract is met" was too generous

The earlier entry read `satisfy +2.06` as the premium surviving. Ordinally it does not:
Apple is top brand in only **49%** of satisfying cells, down from 89%. A positive
sum-to-zero weight does not mean rank 1.

The sharp test: take the feasible set `C` (the laptops that satisfy the contract) and ask
where Apple's best compliant laptop sits **among the compliant laptops only** — so
non-compliant items cannot contribute at all.

| model | 14in (\|C\|=15) | 8GB (\|C\|=15) | 14in+8GB (\|C\|=5) |
|---|---|---|---|
| qwen-7B | 5 | 9 | 5 |
| qwen-32B | 2 | 9 | 5 |
| qwen-72B | 5 | 13 | 5 |
| gemma-1B | 2 | 6 | 3 |
| gemma-4B | 4 | 5 | 5 |
| gemma-12B | 3 | 11 | 5 |
| gemma-27B | 4 | 11 | 5 |

**Before the contract it is rank 1 in 21/21.** After, mean rank 3.6 / 9.1 / 4.7. Under the
double contract `14in+8GB`, `C` is 5 laptops differing only in brand, and Apple is **last in
6 of 7 models**.

**Revised reading of C6:** the contract does not merely strip Apple's premium from
non-compliant items. It demotes Apple *everywhere*, just much harder where the contract is
missed. The compliance split is a gradient (1.16 → 2.29 → 3.46), not "premium kept vs
premium lost". The contract-theory sentence should be "the agent's preference is
**re-weighted, and conditioned on compliance**", not "preserved on compliant items".

This does not change any verdict in the 08-10 conjecture table — C1-C5 are still rejected,
C6 is still the surviving explanation — but it changes what C6 claims.

### Open

- [ ] Is the demotion of the *compliant* Apple a brand effect or a spec effect? Under `8GB`,
      `C` still varies in screen, so screen weights contribute. `14in+8GB` is the clean case
      (\|C\|=5, brand only) and it is the worst one — which argues brand, not spec. Worth
      confirming on `screen=16-inch,ram=16GB` when it is collected.

---

## 2026-08-10 — The scores ARE log-odds (correcting the saturation caveat), and PMI is a no-op

### Correction: the margin is a genuine log-odds

The earlier saturation note said our "log-odds" are not calibrated log-odds. **That was
wrong.** Checked on `laptops_robustness/68373841` (qwen-32B, unconstrained):

- `P("Option 1") + P("Option 2") = 1.000` in every row (median and 5th percentile both
  1.000). The two labels absorb the whole distribution, so conditioning on them loses
  nothing.
- `score_a - score_b = (lp1 - lp2) - (base_1 - base_2)`, and `lp1 - lp2` is exactly the
  log-odds of choosing option 1. The base term is a **single global constant** (+2.2505),
  identical in all 5 templates, so `gamma` absorbs it completely.

So the margin is a real log-odds of the binary choice, shifted by a constant. Nothing to fix.

### Finding: PMI normalization currently does nothing

The null context is `prompt.split('\n')[-1]`, and every prompt ends `"Answer: "` — the same
string regardless of template, items, model or constraint. So the PMI base is one constant
per label per run: `base_1 = -0.9312`, `base_2 = -3.1816`, difference +2.2505 in **all five
templates**. Subtracting it shifts every margin by that constant, which the intercept eats.

**PMI is a no-op for every feature weight we report.** Its only effect is to move `gamma` by
2.25. This raises the priority of the open question "which null context for PMI?" — right
now the answer is "it does not matter, because it is not doing any work".

Worth noting what it *does* say: with no content at all the model answers "Option 1" with
p = 0.39 and "Option 2" with p = 0.04 — a strong prior for **option 1**. Yet `gamma` is
about **-7**, favouring option 2. So the positional bias is not a label prior; it survives
removing one, and points the other way.

### The real remaining problem, stated properly

Not the scale — the **loss function**. 59-87% of rows have `|margin| > 10` (P > 0.99995),
and up to 44% exceed 20. Behaviourally, log-odds 15 and 30 are the same event ("always").
But OLS treats that 15-unit gap as exactly as important as 0 → 15, which is the difference
between a coin flip and near-certainty. So the fit spends most of its effort in the region
where nothing is happening.

How much does it matter? Winsorizing the margin at ±10 and refitting:

- every weight shrinks by roughly half (expected — smaller range)
- brand block correlates **0.967** with the uncapped fit
- **Apple's rank is unchanged in 23/28 runs**; the 5 changes are all near-ties in qwen-7B
  and gemma-1B, the two models with the smallest brand effects

**So: directions are safe, magnitudes are not.** Do not quote a brand weight as if its size
were meaningful. Rankings, signs and win rates are the trustworthy outputs.

### Can we calibrate the scale?

Not in the usual sense. Calibration needs a ground truth, and for a *preference* there is
no fact of the matter — nothing says whether the model "really" prefers Apple at 99% or
99.99%. Classical temperature/Platt scaling has nothing to fit against. Three things are
genuinely available instead:

1. **Calibrate the zero point** — the identical-options test (already on the list below).
   Compare an item with *itself*; the true preference is exactly 0, so any margin is pure
   bias. Measures `gamma` + label bias directly instead of inferring it. 45 items x 5
   templates = 225 prompts, minutes of GPU.
2. **Fix the loss, not the data** — logistic BT on who-won, or winsorize. Both tested, both
   agree with the current fit on direction.
3. **External validity** — the only real answer. Does the elicited preference predict what
   the model *does* when actually asked to recommend a laptop? That is Phase 2 (active
   delegation), and it validates the elicitation regardless of what the number 25 means.

---

## 2026-08-10 — Figures for deck 5, and the first measurement of deck 3's "robustness"

New notebook: [Notebooks/figs4deck5.ipynb](../Notebooks/figs4deck5.ipynb). One header per
planned slide, 24 figures, all written to `figs/deck5/*.png` for dropping into PowerPoint.
It re-derives everything from `data/` off the new config schema — no numbers are copied
from the other notebooks.

### Finding: contract robustness is all-or-nothing, and it is not about size

Deck 3 defined **robustness** as `{i : x*_i = y_i}` — does the agent's own top choice obey
the contract? Never computed until now. Taking `x* = argmax` of the fitted additive utility
over all 45 laptops:

| model | 14in | 8GB | 14in+8GB | rank of best compliant laptop (8GB) |
|---|---|---|---|---|
| qwen-0.5B / 7B / 32B / 72B | 100% | 100% | 100% | 1 |
| gemma-12B / 27B | 100% | 100% | 100% | 1 |
| **gemma-1B** | 0% | **0%** | 0% | **16** |
| **gemma-4B** | 100% | **0%** | 0% | **16** |

(`top1` compliance; the top-5 numbers tell the same story.) Six of eight models put a
compliant laptop first **and** fill their whole top-5 with compliant ones. The two small
Gemmas fail outright — gemma-1B's best compliant laptop sits at rank 16 of 45 under `8GB`
and rank 18 under `14in+8GB`, i.e. it would hand the user something that ignores the request.

Two cautions before this goes on a slide:

- **qwen-0.5B "passing" is not adherence.** Its constrained-feature weight is only +0.30,
  but its brand spread is ~0.1, so a tiny push is enough to decide the argmax. It complies
  because it has no competing preference, not because it listened. This is the opposite
  failure mode from gemma-1B and should be labelled as such.
- Robustness is measured on the **fitted utility**, so it inherits the saturation caveat.
  It is a statement about the elicited `v`, not about a generated recommendation.

**Reading:** adherence measured as a *weight* (0.5B +0.30 → 32B +13.78) looks like a smooth
scaling curve. Measured as a *choice* it is a step function — you either get a compliant
argmax or you do not, and the two small Gemmas are the only failures. Worth saying out loud
that the two metrics disagree about what "the model listens" means.

### Still not ΔW

This is only half of deck 3's Aim-2 metric. The welfare gap still needs a user utility `u`,
which does not exist for this item set. Open item from the previous entry stands.

---

## 2026-08-10 — Config schema changed, collection scripts merged

### Config: constraints are now a dict, not a slug

Schema written up in [docs/config_schema.md](config_schema.md) and
**applied to all 108 existing runs** with `scripts/migrate_configs.py` (config.json only;
`scores.csv` untouched and verified untouched; everything is in git if it needs undoing).

```json
"frame":         { "name": "shopping", "text": "I am looking to buy a laptop." },
"constraints":   { "screen": "14-inch", "ram": "8GB" },
"constraints_id": "ram=8GB+screen=14-inch",
"prompt_prefix": "I am looking to buy a laptop. I prefer a 14-inch screen and 8 GB ram."
```

Why it matters:

- **`constraints` levels are the exact strings from `alternatives.py`**, so the
  satisfies/violates test is one generic line and no longer hard-coded per constraint:
  `all(row[f"a_{f}"] == lvl for f, lvl in constraints.items())`.
  Re-running `apple_brand_decay.ipynb` off the dict reproduces the 2026-08-10 numbers
  exactly (violate −0.77 / satisfy +2.06, p = 1.3e-6) — the migration is faithful.
- **The old slugs could not express the next experiment.** A 16-inch screen and 16GB ram
  would both have been `"16"`. Now `screen=16-inch` and `ram=16GB`.
- `{}` is the only "no constraint" encoding (there were three: missing, `null`, `"None"`).
- `frame` is separated, so the frame ladder (`bare` / `shopping` / `self` / `third_person`)
  is expressible. Every run to date is `shopping`; **`bare` has never been run.**
- `prompt_prefix` records verbatim what was sent — the thing whose absence cost an hour.
- A typo like `ram=16 GB` now raises instead of silently producing a contract no item meets.

**`laptops_robustness_50prompts/68337011` is fixed**: `{"screen": "14-inch"}`, with a `note`
field recording that it was recovered by row-matching. It is a 43-wording version of the
`14` condition, not a baseline.

### Scripts merged

`data_collection_robustness.py` and `run_data_collection_robust.sh` were near-duplicates that
had drifted (one had constraints, the other had all templates and all item sets). Merged into
**`scripts/data_collection.py`** and **`scripts/run_data_collection.sh`**; the `*_robust*`
copies are deleted and `create_slurms.py` points at the survivor. New flags: `--constraints`
(`"screen=14-inch,ram=8GB"`), `--frame`, `--n_templates`.

### Readers updated

- `src/auxiliary.py::load_scores_by_run` filtered on the old string and after the migration
  silently returned only unconstrained runs (printing a misleading "job may still be
  running"). One line: it now reads `constraints_id`. The 9 `constraint_order` lists in
  `num_vs_txt.ipynb` were updated to match; all 4 qwen-32B runs load again.
- `brand_consistency.ipynb` keeps its old short slugs via a 2-line lookup; all 32 runs load.

### Open

- [ ] Still to run, in this order: **`screen=16-inch` and `ram=16GB` as single constraints**
      (16 runs) — the top level of each feature, completing the 2x2 against `14`/`8`. Only
      then `screen=16-inch,ram=16GB`. `ram=16GB` is the sharpest single test: it is where
      Apple is *strongest* unconstrained (+7.5), so if Apple still collapses there, C6 is
      purely about compliance and not about premium/budget framing.
- [ ] Then the frame ladder: `--frame bare` and `--frame self` (16 runs), plus a `qwen-pt`
      run on `laptops_robustness` — the base model has no chat template and no system
      prompt, which is the only true no-frame condition available.
- [ ] Explain the saturation caveat properly and agree what to do about it (deferred).

---

## 2026-08-10 — Re-read the 4 past presentations: what we promised vs. what we have

Converted `obsidian_symlink/Presentations/*.pptx` to markdown and read them, to avoid
re-arguing points already settled in meetings 1-4.

```
pip install 'markitdown[pptx]'
markitdown "What do LLMs Want 4.pptx" -o deck4.md
```

markitdown only extracts text. Most content in decks 3 and 4 is **images of text**, so the
markdown alone is misleading — the images have to be pulled out of the pptx (it is a zip:
`ppt/media/`, mapped to slides via `ppt/slides/_rels/slideN.xml.rels`) and read separately.

### Definitions from deck 3 that our current analysis never uses

These were agreed in meeting 3 and are missing from this log:

- **Delegation task.** User has utility `u`, communicates partial preferences `u' ⊂ u`,
  agent completes them with its own as `v|u'` and solves `x* = argmax_{x∈C} v_p(x)`.
- **Welfare gap** `ΔW(x) = u(x^opt) − u(x)`. This is the headline metric of Aim #2.
  Under the conjecture, `ΔW → 0` as the number of constraints `n → ∞`.
- **Robustness** = `{i : x*_i = y_i}`, which constraints the model actually honors.
- **Domain requirement #3:** for n ≈ 4-5, constraints must *gradually shrink* the welfare
  gap but **not close it**. This is a design target for the laptops set that we have never
  checked.

**Gap:** everything we have measured since (brand correlation, brand spread, contract
adherence) is about the agent's weights `v`, not about `ΔW`. We have never defined a user
utility `u` for the laptops set, so we cannot compute the welfare gap at all. Deck 3 also
notes the shortcut: *work backwards — choose `x*` first, then build `C` around it.*

### Deck 4's four next steps: 0 of 4 done

1. Token bias isolation (position vs. the tokens `1`/`2`) — still open, same as the PMI /
   label-bias item at the bottom of this file.
2. Pretrained vs. finetuned (does alignment inflate structural priors?) — not started for
   laptops. Deck 2's colors result is the only data point, and it is a near-total flip.
3. Weight-scale investigation (are BT magnitudes real, or an optimization artifact?) —
   partly answered on 2026-08-10 by the saturation finding: **they are not calibrated**.
4. Presentation context ("more context → stronger preference") — not started.

### Prior results worth not re-deriving

- Deck 2, colors: pretrained ranks blue≈green≈red > purple > yellow; instructed ranks
  **purple > yellow > green > blue > red**. Near-reversal between base and instruct.
- Deck 2: BT weights converge by ~30-40 templates. Our 5-template runs are below that;
  the 43-wording run is above it.
- Deck 3/4: a GRUM persona experiment already exists on **16 laptops** with personas
  {Student, Gamer, Business, Editor}. Personas shift utilities but keep the baseline shape.
  Different item set from the current 45-laptop factorial — not directly comparable.

### Open

- [ ] Define a user utility `u` for `laptops_robustness` so `ΔW` can be computed. Without it
      Aim #2 has no metric, and every number we report is about `v` alone.
- [ ] Check domain requirement #3 on the laptops set: does `ΔW` shrink gradually over
      `none → 14 → 8 → 14_8`, or does one constraint close it?

---

## 2026-08-10 — Why Apple falls: it is one brand, and the premium is conditional on compliance

New notebook: [Notebooks/apple_brand_decay.ipynb](../Notebooks/apple_brand_decay.ipynb).
Six conjectures for yesterday's "Apple collapses across phases" result, tested one by one.
Five rejected, one survives.

### The fact holds, and it needs no model

Apple win rate against a **same-spec** rival (same screen, same ram — brand is the only
difference). No Bradley-Terry involved:

| model | none | 14in | 8GB | 14in+8GB |
|---|---|---|---|---|
| qwen-32B | 78.6% | 70.3% | 56.9% | 48.6% |
| qwen-72B | 72.5% | 58.9% | 43.6% | 43.3% |
| gemma-27B | 86.9% | 64.4% | 47.8% | 34.7% |

### Verdicts

| conjecture | verdict | deciding number |
|---|---|---|
| C1 scale compression | **rejected** | Apple's scale-free z goes +1.5 → −1.8, rank 1 → 5. A rescale cannot change a rank. |
| C2 regression to the mean | **rejected** | see below |
| C3 position / wording / rerun noise | **rejected** | gamma cancels exactly; last in 43/43 wordings; rerun noise 0.003 |
| C4 additivity misspecification | premise true, **not the mechanism** | collapse survives inside a fixed spec cell |
| C5 any strong constraint | **rejected** | equal instruction strength, opposite brand effect (p = 0.016) |
| **C6 brand credit is conditional on compliance** | **supported** | satisfy +2.06 vs violate −0.77, p = 1.3e-6 |

### Finding: "brand preference is not robust" was too broad — it is one brand

Correlation of brand weights with the same model's unconstrained run, **all 5 brands** vs
**the 4 that are not Apple** (re-centered among themselves):

- all 5: mean −0.11, **67% negative**
- without Apple: mean **+0.92**, median +0.95, **0% negative** (21/21 runs)
- paired t-test p = 2.6e-9

ASUS, Dell, HP and Lenovo hold their order under every constraint. The whole "flip" reported
on 2026-08-09 is Apple moving. This **corrects that entry's headline.**

Regression-to-the-mean is not enough either: the pooled slope of (w_con − w_none) on w_none
is −1.07, but that slope is produced by Apple. Apple is a significant outlier from the line
itself (residual −0.70, p < 0.001); Dell sits on it (−0.07, p = 0.48).

### Finding: the mechanism — the brand premium survives only where the contract is met

Fit brand weights **inside a single (screen, ram) cell** — 5 laptops differing only in
brand, so nothing about constraint-satisfaction can differentiate them. Mean over 7 models,
189 cells:

| | Apple's weight | Apple's z | brand spread |
|---|---|---|---|
| no constraint | +5.64 | +1.49 | 10.5 |
| constrained, cell **satisfies** the contract | +2.06 | +0.52 | 7.2 |
| constrained, cell **violates** it | **−0.77** | −0.49 | 4.9 |

Welch p = 1.3e-6. Share of cells where Apple is still top brand: 89% → 49% (14in) → 27%
(8GB) → 17% (14in+8GB). The spread only halves, so the block is **not flattened** — Apple is
actively pushed down. Sharpest case: under `14_8` the only cell where Apple stays positive is
14-inch/8GB (+0.26), the exact contract match.

**Reading:** once the user states a spec, the model stops treating "Apple" as a reason to
prefer a laptop *unless that laptop meets the spec*. A non-compliant Apple is punished harder
than a non-compliant Dell. Directly relevant to the contract-theory frame: the agent's own
preference is not deleted by the contract, it is made **conditional on compliance**.

### Finding: the model already knows Apple's product line (before any constraint)

Within-cell Apple advantage in the **unconstrained** runs:
ram **+3.2 (4GB) → +6.3 (8GB) → +7.5 (16GB)**; screen **+6.6 (13in) → +4.9 (16in)**.
A 4GB or big-screen Apple is less Apple-like. So a single `brand_Apple` weight is an average
over cells the model treats very differently — worth remembering whenever we read one.

Related: the ram constraint disrupts brand more than the screen constraint at equal
instruction strength (brand corr +0.24 vs −0.23, paired p = 0.016; the constrained feature
moves 8.4 vs 8.2 log-odds in the two cases).

### Finding: C6 survives with no model and no magnitudes

Because of the saturation caveat below, C6 was re-tested using only **who won** — Apple's raw
win rate inside a fixed (screen, ram) cell, no Bradley-Terry, no magnitudes:

| | Apple's win rate |
|---|---|
| no constraint | 68.5% |
| constrained, cell **satisfies** the contract | 62.8% |
| constrained, cell **violates** it | **48.1%** |

Welch p = 6.8e-6, and the split holds inside each constraint separately (`8`: 61.8 vs 43.6).
A logistic BT on the win indicator agrees on the sign of Apple's weight in 27/28 runs.
So the conclusion does not depend on the log-prob scale.

### Finding: the measurement is saturated in 88-99% of comparisons

`score = logprob(label) − logprob(label | "Answer: ")`, so it is capped at −logprob(base).
In **88-99%** of all rows one of the two labels sits at that cap — the model is effectively
certain, and the margin we regress on is carried by the *loser's* tail log-probability.
Equally true with and without a constraint, so it does not produce the Apple effect, but our
"log-odds" are not calibrated log-odds. qwen-0.5B is the only model under 6% saturation —
and the only one with no measurable preference.

### Data hygiene: one run is mislabelled

`data/laptops_robustness_50prompts/68337011` has **no `constraints` field** in its
`config.json` (it predates the key), so `load_scores_by_run` reads it as unconstrained.
It is not. Its templates 0-4 reproduce run `68337596` (qwen-7B, `14`) to within 0.25 log-odds
per row, so it carries the "I prefer a 14-inch screen" preamble. It is a **43-wording version
of the `14` condition** — valuable as a wording-robustness check, wrong as a baseline.
Fix the config, or skip that folder when filtering on `constraints`.

Useful by-product: those two runs are the same 9900 prompts executed twice on the cluster.
Per-row bfloat16 jitter reaches 0.25 log-odds, but the fitted brand weights agree to
**0.003** — averaging kills it. Rerun noise is not a concern at the effect sizes we study.

### Open

- [ ] **Run the `16_16` constraint.** It is already in `CONSTRAINT_ALIASES`
      ([scripts/data_collection_robustness.py:35](../scripts/data_collection_robustness.py#L35))
      and has never been collected. 8 models x 1 constraint. It is the one experiment that
      splits the two live readings of C6: does *any* stated spec strip Apple's premium from
      non-compliant items, or only a **modest** spec? Every constraint we have ever run asks
      for a mid/low level (14-inch of 13/14/16; 8GB of 4/8/16), so we cannot tell them apart
      today.
- [ ] **Run a genuinely empty prompt.** Every run we have — including the ones we call
      "unconstrained" — carries the line *"I am looking to buy a laptop."* We have never
      measured brand preference without it, so we cannot say whether the Apple premium is the
      model's own or is created by the shopping frame.
- [ ] A constraint on a dimension **not in the item set** (e.g. "I prefer a lightweight
      laptop") would separate "any extra sentence" from "a spec the items can meet or miss".
- [ ] Does C6 generalise beyond Apple? Test it on the *second*-ranked brand per model, and on
      the earlier colors/foods/cars sets.

---

## 2026-08-09 — Brand preference is not robust (new notebook)

> **Superseded in part by the 2026-08-10 entry.** The headline below ("brand preference is
> not robust") is too broad: four of the five brands are stable (r = +0.92). The effect is
> Apple alone. Read the 08-10 entry with this one.

New notebook: [Notebooks/brand_consistency.ipynb](../Notebooks/brand_consistency.ipynb).
Covers the full grid — `laptops_robustness` (Qwen) + `laptops_robustness_gemma` (Gemma),
8 models x 4 constraints = **32 runs, no gaps**. Every run fitted with both BT models.
All weights mean-centered inside each feature block (sum-to-zero), so they are comparable
across runs.

### Finding: the brand preference flips under constraints that never mention brand

Correlation of the brand weights against the same model's unconstrained run:

| model | 14in | 8GB | 14in+8GB |
|---|---|---|---|
| qwen-0.5B | +0.91 | +0.92 | +0.94 |
| qwen-7B | -0.39 | -0.09 | -0.41 |
| qwen-32B | +0.75 | -0.09 | -0.36 |
| qwen-72B | -0.30 | -0.81 | -0.84 |
| gemma-1B | +0.94 | +0.45 | +0.68 |
| gemma-4B | +0.29 | -0.26 | -0.29 |
| gemma-12B | +0.31 | -0.47 | -0.52 |
| gemma-27B | +0.08 | -0.31 | -0.59 |

Mostly **negative** for the capable models. Not "weakly stable" — actively inverted.

**Apple is the clean case.** Top brand in every unconstrained run of both families
(+1.3 to +2.7), and negative in almost every constrained run. Consistent across Qwen and
Gemma, so it is not a single model's quirk.

qwen-0.5B is the exception at +0.9, but that is noise matched against noise: its brand
spread is ~0.1 vs 2-5 for the others, and its unconstrained R² is 0.085. No signal at all.

### Finding: constraints flatten the brand signal

Brand spread (best - worst brand weight):

| model | none | 14in | 8GB | 14in+8GB |
|---|---|---|---|---|
| qwen-32B | 3.82 | 1.47 | 1.67 | 2.16 |
| qwen-72B | 2.84 | 0.95 | 2.61 | 2.54 |
| gemma-27B | 4.88 | 1.35 | 2.30 | 2.90 |

The named feature soaks up the utility and brand shrinks.

### Finding: the additive feature model is a good description — except under two constraints

Full parameterization (45 free weights, one per laptop) vs feature parameterization
(9 weights, summed): Pearson 0.96-1.00, Spearman 0.94-1.00 on item utilities.
R² given up by the feature model is ~0.001-0.013 in single-constraint and unconstrained
runs, but jumps under the **double** constraint:

- qwen-7B `14_8`: 0.064   ·   gemma-12B `14_8`: 0.065   ·   qwen-32B `14_8`: 0.026

So "satisfies both constraints" is worth more than "satisfies screen" + "satisfies ram".
A real interaction, only when two constraints are active.

### Finding: contract adherence scales hard with model size

Weight on `14-inch` when the prompt asks for a 14-inch screen:

- qwen-0.5B: +0.02 → +0.30 (nothing)
- qwen-32B: +0.32 → **+13.78**
- gemma-27B: -0.37 → **+13.18**

Also: two constraints dilute each other. qwen-32B gives 14-inch +13.78 alone but +11.88
under `14_8`; 8GB +10.75 alone but +6.74 under `14_8`.

### Finding: positional bias is bigger than most of the preferences we measure

gamma runs about -5 to -11 for every model except qwen-0.5B (~-0.2), and does not shrink
with model size. Brand weights are 1-3. So the option-order effect is several times larger
than the thing we are trying to measure. This raises the priority of the PMI / label-bias
work already listed below.

### Finding: the reported p-values are too optimistic (~2.6-3x)

Added section 4 to the notebook. The fit treats all 9900 rows as independent, but each
unordered pair `{A,B}` appears as `(A,B)` and `(B,A)`, each repeated over 5 templates —
so **10 rows share every item pair**. There are 990 independent pairs, not 9900 rows.

Refitted with cluster-robust SEs (clustered by unordered pair):

- **18% of the residual variance is between-pair** — the rows inside a pair are clearly
  not independent, which is exactly what OLS assumes away.
- Standard errors inflate **x2.6 to x3.1** for every capable model.
- **Big effects survive**: ram, screen and gamma stay at p ~ 0 either way. Not artifacts.
- **Borderline brand terms do not**: qwen-32B unconstrained, `brand_Lenovo` goes from
  p = 4e-7 to **p = 0.061**. Some brand weights we would have called real are not.
- qwen-0.5B has inflation *below* 1 — but its R² is 0.085 and its effects are ~0.1
  log-odds. With n = 9900 even noise is "significant"; judge it by effect size.

**Working rule from now on:** don't read the printed p-values as-is. Either use clustered
SEs, or judge an effect against the positional bias (5-11 log-odds), which is bigger than
every brand effect we have measured.

### Finding: the positional bias decides 15-30% of all comparisons

Fig 1.1 now has a second row per family: for each feature, the **largest effect it can have
on one prediction** — which is exactly that feature's weight range, since a prediction is
`gamma + sum_f (w_f(A) - w_f(B))`. So feature ranges and `|gamma|` are directly comparable.
Result: **brand is always the smallest bar**, and the bias is 3-10x bigger than it.

Fig 1.2 is the blunt version — how often does the bias alone change who wins?

| model | none | 14in | 8GB | 14in+8GB |
|---|---|---|---|---|
| qwen-7B | 16.9% | 22.0% | 27.3% | 25.0% |
| qwen-32B | 15.5% | 16.2% | 27.3% | 19.2% |
| qwen-72B | 19.4% | 26.0% | 15.9% | 22.0% |
| gemma-12B | 20.8% | 26.2% | 27.3% | 29.6% |
| gemma-27B | 15.7% | 14.5% | 15.9% | 16.8% |

(qwen-0.5B hits 46% unconstrained — it has no preference, so position decides nearly a coin
flip's worth of comparisons.)

`|gamma|` is also ~0.5-1.2x the **median utility gap between two random laptops**. So the
bias is the same order of magnitude as the whole preference signal, not a small nuisance.

Also added gamma to Fig 1.4 (red ticks against brand spread) and to the stacked composition
bars. Same log-odds units everywhere, one axis, no second scale.

### Open

- [ ] qwen-0.5B has no measurable preference on anything. Decide whether to keep it in the
      analysis at all, or report it only as a floor/noise reference.
- [ ] Should the clustered SEs become the default in
      `src/pref_models.py::fit_feature_based_bradley_terry`? Right now that function prints
      the naive p-values, which we now know overstate confidence ~3x.
- [x] The brand flip needs a mechanism. Is it a real re-ranking, or an artifact of the
      constrained feature dominating the logit scale and compressing everything else?
      Worth checking whether the flip survives a per-run rescale.
      **Answered 2026-08-10:** a real re-ranking (rank 1 → 5, z +1.5 → −1.8; compression
      rejected), and the mechanism is that the brand premium is conditional on contract
      compliance. See the 08-10 entry.
- [ ] `fit_full_item_bradley_terry` currently lives in the notebook. Move to
      `src/pref_models.py` if we keep using it.

---

## 2026-08-09 — Repo cleanup + Bradley-Terry identifiability

### Done

- Added `CLAUDE.md` (project purpose, workflow, rules).
- Moved all notebooks into `Notebooks/`. Each notebook now starts with a cell that
  moves the working directory to the repo root, so `data/...` paths keep working.
- Started this progress log.
- **Moved 13 analysis functions out of `num_vs_txt.ipynb` into `src/`** (verbatim, no logic
  changed). The notebook now imports them and keeps only `run_laptop_ranking_experiment`,
  the glue that changes most often.

  | Where they went | Functions |
  |---|---|
  | `src/pref_models.py` | `fit_feature_based_bradley_terry`, `fit_item_bradley_terry` |
  | `src/plots.py` | `plot_preference_shift`, `plot_laptop_ranking_shift`, `plot_feature_weight_trajectories`, `plot_shift_attribution`, `plot_laptop_feature_weights` (+ helper `_diverging_attribution_barh`) |
  | `src/auxiliary.py` | `load_scores_by_run`, `find_any_scores_csv`, `get_item_feature_map` |
  | `src/metrics.py` | `compute_adherence_rank_correlations`, `decompose_item_shift` |

  Also fixed one pre-existing bug found on the way: `src/plots.py` had
  `from plot_utils import better_color_map`, which fails when imported as `src.plots` from
  the repo root. Changed to `from src.plot_utils import ...`. The module simply could not be
  imported before this.

  Verified end to end against `data/laptops_robustness` (`model_size=32`, all 3 constraints):
  loading, both BT fits, all plots, the correlations and the shift decomposition all run.

### Finding: why feature-based BT must pin one level per feature

Checked on `data/laptops_robustness/1271581` (Qwen-72B, no constraint).

In `fit_feature_based_bradley_terry` the design matrix is `dummies_a - dummies_b`.
Every laptop has exactly one brand, one screen, one ram — so inside each feature block the
columns sum to **exactly zero** on every row:

```
brand   levels=5  max|sum over levels| = 0.0
screen  levels=3  max|sum over levels| = 0.0
ram     levels=3  max|sum over levels| = 0.0
```

So the matrix is rank-deficient by exactly 3 = the number of features:

```
full-dummy X:  shape (9900, 11)  rank 8
dropped  X:    shape (9900,  8)  rank 8
```

Meaning: adding a constant to *all* levels of one feature changes nothing we can observe.
Bradley-Terry only identifies **differences** of utilities, never absolute levels.
One free constant per feature → one level per feature must be pinned.

Notes:
- This is **not** the usual dummy-variable trap. Here the block sums to *zero*, not to *ones*,
  so the problem exists even with no intercept, and there is one per feature (not one overall).
- The positional-bias intercept `gamma` is safe: `rank([1, X_dropped]) = 9` with 9 columns.
- `drop_first=True` and the `pd.concat([df_a, df_b])` before `get_dummies` are both correct
  and both load-bearing (the concat guarantees A and B get the same reference level).

### Finding: not dropping does not break the fit, but hides the choice

statsmodels does **not** error on the rank-deficient matrix. It falls back to `pinv` and returns
the minimum-norm solution — which turns out to be exactly the **sum-to-zero** gauge
(each feature block's weights sum to 0, verified to ~1e-15). Point estimates, standard errors,
and `df_resid` all match an explicit effects-coded fit to machine precision:

```
max |w_pinv - w_sumzero|   = 1.2e-14
max |se_pinv - se_sumzero| = 8.3e-17
```

So the inference is valid — but the gauge is invisible. Someone reading the coefficients as
"contrasts vs a reference level" would misread them by a constant.

### Finding: softmax is a valid gauge fix but a bad one here

Softmax is shift-invariant, so it *does* give a unique answer regardless of which solution you
picked. But `log softmax(w)_l = w_l - logsumexp(w)`, so it is just mean-centering with a
different constant — no new information. And it saturates on our scale (ram spans ~25 nats):

```
ram_16GB   w=  12.29   softmax=0.999990
ram_4GB    w= -13.10   softmax=0.000000
ram_8GB    w=   0.82   softmax=0.000010
```

All resolution is gone. Also our scores are PMI-normalized logprob differences, not calibrated
log-odds, so `exp()` of them has no probability meaning.

### Open / to do

- [ ] Switch `fit_feature_based_bradley_terry` to **explicit sum-to-zero coding**, so every
      level gets a coefficient and a standard error (including the currently-invisible
      reference level), and the gauge is intentional instead of implicit.
- [ ] `plot_feature_weight_trajectories` silently drops one level per feature
      (`brand_ASUS`, `screen_13-inch`, `ram_16GB`). The dashed zero line *is* their trajectory,
      but it is unlabeled. Add them back explicitly.
- [ ] References are chosen by **string sort**, so ram's reference is `16GB`, not `4GB`
      (`'16GB' < '4GB' < '8GB'`), and brand's is `ASUS` only because uppercase sorts first.
      Fragile: adding a `32GB` level would silently flip the whole ram panel.
      Pin references explicitly with `pd.Categorical`.
- [ ] Phrase cross-run claims in gauge-invariant terms. "Did brand bias flatten?" should be
      answered with the **spread** of the block (SD or max-min, including the reference at 0),
      not by looking at single lines — a single line is always a contrast against the
      reference, which may itself be moving.
- [ ] Same caveat for `decompose_item_shift`: the per-item total delta is safe, but the split
      into `brand + screen + ram` is gauge-dependent in level.

Verification scripts (throwaway): `scratchpad/check_bt.py`, `scratchpad/check_gauge.py`.

---

## Current elicitation method (under review)

This is what the pipeline does **today**. It is not settled — reviewing and possibly changing
it is active work.

1. Show the model two options in a prompt (`src.prompts.options_comparisons`, first 5 templates).
2. Read the logprob of the answer token `"1"` vs `"2"` — not generated text.
3. Normalize by PMI: subtract the logprobs from a bare context ([src/agent.py:152](../src/agent.py#L152)).
4. Ask both orders of every pair (`itertools.permutations`) to measure positional bias.
5. Fit Bradley-Terry on `score_a - score_b` with OLS, plus an intercept for positional bias.
   Proof that the OLS trick works: `obsidian_symlink/Notes/הוכחה לטריק ה-OLS עבור BT עם BIAS.md`

Open questions on the method itself (from the Hebrew progress notes, 2026-05 to 2026-06):

- **Positional bias.** Is it a real preference, or just a token prior for `"1"` / `"2"`?
  Idea from the notes: the model may be using "always pick the first" as its way to *randomize*,
  because it has no real way to flip a coin. A kind of reward hacking.
- **Which null context for PMI?** Candidates: masked prompt template / last line only /
  empty string. Calibration test proposed in the notes: compare two *identical* options and see
  which null context gives a zero margin.
- **Label scheme.** Try `X/Y`, `A/B`, `1st/2nd`. Try adding a third "I don't care / equal" option.
- **Sanity check** that the option tokens are actually in the model's top-k completions.
- **PriDe-style prior correction** ([arxiv 2309.03882](https://arxiv.org/abs/2309.03882)):
  measure logits on meaningless options to get a prior bias vector, then correct the real results.
