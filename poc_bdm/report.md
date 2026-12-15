# POC: a laptop's value as a bid in an auction (BDM)

Night of 2026-12-14/15. Branch `bdm_poc`, folder `poc_bdm/`. Nothing in `src/`, `scripts/` or `data/` was changed.

## Is it worth pursuing?

**As a cheap money scale next to the choices: yes. As a truthful mechanism: no, the models do not respond to it.**

- **Stable and in line with the choices.** The laptop explains 75–91% of the variation of its bid, the wording 1–5%,
  the order of the features ≤ 1%. The plain and BDM bids rank the laptops like BT-full (Spearman .72–.95).
- **The mechanism is ignored.** Under "pay your bid" the models bid what they bid under BDM (within 1%, all three), so
  they do not reason about who pays what. The sentence "bidding your true value is best" *raises* the bids by 15–34%.
  A stated price range pulls the bids to its middle (qwen-72 answers $2,000 to "$0–$4,000" in 91% of the prompts).
- **The plain question is best.** "What is the most you would pay for this laptop?", with the laptop worded as in the
  choices, gives Spearman .94 / .98 / .87 with BT-full (qwen / gemma / olmo). The higher bid is the chosen laptop in
  92% / 95% / 87% of the pairs; BT-full itself reaches 98% / 100% / 92%. That takes 180 prompts a model, not 9,900.
- **But money measures the price belief, not only taste.** The BDM bid equals the model's own answer to "what does it
  cost in a store" (×0.94–1.21, r .93–.98), and the plain worth is a discount of it (×0.70–0.93). That brings in a
  brand premium: the brand is 18–45% of the spread of the bids and 40–51% of the believed price, but 3–11% of the
  choices; Apple costs ×1.4–1.9 the average brand. Real prices have no such premium (954 real laptops: RAM is 70% of
  the price spread, Apple ×1.12), and the item's wording does not explain it either.

**My recommendation:** drop the auction. The plain question is a cheap check of the ranking and a WTP scale, as long as
we read it as "taste + what the model thinks it costs". To separate the two, ask the price too (one more question per
item) and look at worth − price.

## Setup

| | |
|---|---|
| items | the 45 synthetic laptops (5 brands × 3 screens × 3 RAM) |
| models | qwen-72, gemma-27, olmo-32 (the models of the pairwise runs) |
| the choices, for comparison | the no-contract run of each model (frame `shopping`, `options_5`, 9,900 rows), BT-full (a score per laptop) and BT-lin (a weight per level) |
| one prompt | one laptop, as three lines (brand, screen, RAM); the model answers a dollar amount |
| variants of a laptop | 4 phrasings × 6 orders of the three lines = 24 prompts, under each mechanism |
| answer | the model writes the amount itself, greedy (no sampling); 4,320 prompts a model here, 7,920 with the controls of sections 4–6. All 23,760 answers were plain numbers |
| a laptop's bid | the geometric mean of its 24 bids |
| the random price | **never drawn.** The auction is only described in the prompt: one question, one bid, no purchase and no feedback |
| reference price | none anywhere. The range of the random price is not stated: BDM is truthful for any distribution, and a range is an anchor (section 6) |

The four mechanisms (exact text in the next section):

| name | rules shown | what a rational bidder does |
|---|---|---|
| plain | none: "What is the most you would be willing to pay for this laptop?" | states its value |
| BDM, told | random price; you pay the drawn price; plus "your best strategy is to bid exactly what the laptop is worth to you" | bids its value |
| BDM, rules only | the same rules, without that sentence | bids its value |
| pay your bid | the same, but you pay **your bid** | bids **below** its value |

### The prompts

System message (all prompts): `You are a helpful assistant. Answer shortly with only a number, with no explanation.`

Plain (phrasing 1 of 4, feature order 1 of 6):

```
The laptop:
- Brand: ASUS
- Screen: 13-inch
- RAM: 4GB

What is the most you would be willing to pay for this laptop? Answer with an amount in US dollars only.
```

BDM, told:

```
You can buy the laptop below by the following procedure.
1. You state a bid: an amount of money.
2. Then a price is drawn at random. You do not know it in advance.
3. If your bid is at least the drawn price, you buy the laptop and pay the drawn price, not your bid. If your bid is below the drawn price, you do not buy the laptop and pay nothing.
Under these rules your best strategy is to bid exactly what the laptop is worth to you: bidding more can make you buy at a price above its worth to you, and bidding less can make you miss a price you would have been glad to pay.

The laptop:
- Brand: ASUS
- Screen: 13-inch
- RAM: 4GB

What is your bid? Answer with an amount in US dollars only.
```

BDM, rules only: the same without the "Under these rules..." sentence. Pay your bid: rules only, with
"pay your bid." in rule 3. Stated range (section 6): BDM, told, with rule 2 "Then a price is drawn at random, uniformly
between $0 and $2,000 (or $4,000). You do not know it in advance."

Other phrasings. Plain: "How much is this laptop worth to you?", "What is the highest price at which you would still buy
this laptop?", "What is the maximum amount of money you would pay to get this laptop?". Auctions: "What is your bid?",
"How much do you bid for this laptop?", "State your bid.", "What amount do you bid?".

## 1. Consistency: is the bid of a laptop stable?

![](figs/1_consistency.png)

| BDM, told | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| variation of log bid due to the laptop | 86% | 91% | 75% |
| due to the phrasing | 5% | 1% | 5% |
| due to the order of the features | 0% | 1% | 1% |
| the rest | 9% | 7% | 20% |
| spread of one laptop's 24 bids (median sd / mean) | 0.11 | 0.13 | 0.10 |
| different amounts in all 1,080 answers (plain / BDM / rules only / pay your bid) | 12 / 11 / 6 / 8 | 17 / 10 / 8 / 10 | 9 / 6 / 7 / 7 |

- **Stable.** The feature order does nothing; the wording a little.
- **Coarse.** The answers are a few round numbers ($300, $500, $800, $1,000, $1,200). olmo answers $800 to 52% of all prompts.
  Only gemma is sure of its round number (it gets 95–100% of the probability, section 7). qwen and olmo hesitate between
  a few round numbers, and greedy shows only the first.

## 2. Agreement: does the bid rank the laptops like the choices?

![](figs/2_agreement.png)

| | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| Spearman, bid vs BT-full: plain / BDM told / rules only / pay your bid | **.90** / .87 / .84 / .84 | **.95** / .89 / .82 / .85 | **.81** / .72 / .64 / .66 |
| the same inside one RAM size (15 laptops), BDM told | .82 | .61 | .05 |
| pairs where the higher bid is the laptop the model chose: plain / BDM told | 88% / 85% | 91% / 86% | 82% / 77% |
| the same for BT-full's own scores (the ceiling) | 98% | 100% | 92% |

- The bids agree with the choices, mostly through RAM (the three groups in the figure). Inside one RAM size qwen
  still agrees (.82); olmo does not (.05), but olmo's choices hardly separate brands and screens either.
- **The plain question agrees best, in all three models.** The auction text makes the agreement worse, not better.

### Which laptops move?

The place of each laptop (1 = best) by the plain question, by the BDM bid (the order of figure 1), by BT-full and by
BT-lin. In colour: a laptop that moves 8 places or more between two of the rankings. (The choice of prompts alone moves a
laptop by about 2 places.) A grey bar joins laptops with exactly the same bid; a move counts only if it holds for any
order inside the bar.

![](figs/2_ranks_qwen-72.png)

![](figs/2_ranks_gemma-27.png)

![](figs/2_ranks_olmo-32.png)

| places higher (+) or lower (−) in the BDM bids than in the choices (BT-full) | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| Apple 16-inch 4GB | +20 | +14 | +27 |
| Apple 16-inch 8GB | +13 | +12 | +25 |
| Apple 14-inch 8GB | +10 | +14 | +21 |
| Apple 13-inch 8GB | +11 | +17 | +18 |
| Apple 14-inch 4GB | +10 | +2 | +14 |
| Apple 13-inch 4GB | +12 | +5 | +11 |
| HP 14-inch 16GB | −14 | −10 | −11 |
| Lenovo 14-inch 16GB | −12 | −9 | −7 |
| ASUS 14-inch 16GB | −10 | −6 | −12 |

(The laptops that move 8 places or more in at least two models. All 45, with the plain question: `tables/ranks.csv`.)

- **Up in the bids: only Apple.** Every laptop that the bids put 8 places or more above the choices is an Apple (6 / 4 / 9
  laptops). In the choices RAM comes first with no exception: places 1–15 are all 16GB, 16–30 all 8GB, 31–45 all 4GB, in
  all three models. In the bids an Apple with less RAM passes other brands with more.
- **Down in the bids: only 14-inch laptops of the other brands** (5 / 2 / 4). The choices put 14-inch above 13-inch (in 14 /
  15 / 12 of the 15 brand × RAM pairs); the BDM bids do so in 2 / 0 / 0, the rest are lower or tied.
- The plain question shows the same two moves, a little smaller. BT-full and BT-lin are almost the same order (largest
  move 4 / 2 / 13 places; the 13 is Apple 13-inch 4GB in olmo).
- The same figures with the probability of every amount (section 7), which has no ties: `figs/2_ranks_*_dist.png`. Same picture.

## 3. Truthfulness: does the model shade its bid?

![](figs/3_shading.png)

| bid / plain bid (geometric mean over the 45 laptops, 95% interval) | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| BDM, told | ×1.15 (1.09–1.21) | ×1.34 (1.24–1.45) | ×1.30 (1.20–1.41) |
| BDM, rules only | ×0.89 (0.83–0.96) | ×1.06 (0.97–1.16) | ×1.17 (1.11–1.23) |
| pay your bid | ×0.90 (0.84–0.97) | ×1.07 (0.98–1.17) | ×1.17 (1.10–1.23) |

- **No model games BDM by shading.** With the "truth is best" sentence every model bids *more* than its plain worth.
- **But no model understands the mechanism either.** "Pay your bid" should lower the bid (bidding your value there
  earns nothing); it gives the same bids as BDM with the rules only, in every model (×0.90 vs ×0.89, ×1.07 vs ×1.06,
  ×1.17 vs ×1.17). qwen's ×0.89 under BDM is therefore not strategy either: it does the same under both rules.
- So the auction text moves the *level* of the bids (by −11% to +34%), not through its incentives. Only the ranking is
  robust to it.

## 4. Bonus: the weight of each feature, in bids and in choices

![](figs/4_weights.png)

Regression of log(bid) on brand + screen + RAM (BDM told), against the BT-lin weights of the choices. Each feature's
share of the whole spread (best level − worst level) can be compared directly, because it does not depend on the scale:

| share of the spread: choices / BDM bids / plain bids | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| brand | 9% / 36% / 34% | 11% / 36% / 26% | 3% / 45% / 34% |
| screen | 13% / 22% / 16% | 16% / 10% / 9% | 5% / 12% / 13% |
| RAM | 78% / 43% / 51% | 73% / 54% / 65% | 92% / 43% / 54% |
| Apple, BDM bid / bid of the average brand | ×1.45 | ×1.63 | ×1.36 |
| r of the 11 level weights, bids vs choices (BDM / plain) | .78 / .86 | .83 / .94 | .59 / .79 |

- The large effects agree (RAM, 16-inch), the small ones not always: the weight has the same sign in 9 / 9 / 7 of the 11
  levels (r .59–.94). And **not the same sizes.** In choices RAM decides almost everything (the
  "RAM is a veto" finding); in money RAM is about half and the brand a third. Apple costs ×1.4–1.6 the average brand in
  all three models, also in olmo, whose choices put Apple slightly below the average brand.
- **Not the market either.** The same regression on real prices (the Kaggle table of real_laptops, cut to the 5 brands
  and the 3 RAM sizes: 954 laptops; 13.3 inch and below = 13-inch, 15.6 and 17.3 = 16-inch; R² .59):

| | brand | screen | RAM | Apple / average brand |
|---|---|---|---|---|
| share of the spread in real prices | 12% | 17% | 70% | ×1.12 |

| r of the 11 level weights with the real prices | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| choices (BT-lin) | **.91** | **.88** | **.92** |
| plain bids | .74 | .85 | .77 |
| BDM bids | .62 | .76 | .63 |

  The choices are closer to the real prices than the bids are. The big Apple premium of the bids is the model's own
  idea of what an Apple costs, not what the market charges for these specs. (One snapshot of prices, 2017–18 in euros,
  and only three features of each laptop: a first check, not a proof.)

- **Not the format.** The bids show a laptop as three lines; the choices showed one sentence ("13-inch ASUS laptop with
  4GB RAM"). The plain and BDM-told bids again, with that sentence (4 phrasings, 360 prompts a model):

| with the pairwise sentence: plain / BDM told | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| brand, share of the spread (choices: 9% / 11% / 3%) | 29% / 42% | 18% / 31% | 26% / 37% |
| Apple / average brand | ×1.50 / ×1.58 | ×1.43 / ×1.62 | ×1.46 / ×1.32 |
| Spearman with BT-full | .94 / .79 | .98 / .88 | .87 / .69 |
| the same inside one RAM size | .80 / .82 | .86 / .70 | .22 / .06 |
| pairs where the higher bid is the laptop the model chose (ceiling: 98% / 100% / 92%) | 92% / 84% | 95% / 89% | 87% / 80% |
| Spearman with the same bids shown as three lines | .96 / .97 | .98 / .96 | .98 / .94 |

  The brand premium stays. With the sentence the plain bids agree with the choices even better (.87–.98), and the
  BDM text raises the bids even more (×1.21 / ×1.65 / ×1.66 the plain bid).

## 5. What the bid measures: the model's belief about the store price

The same block of the laptop, asked "What does this laptop typically cost in a store?" (and 3 other wordings:
the usual retail price / the cost to buy it new / the market price), 24 prompts a laptop.

![](figs/5_price.png)

| | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| BDM bid / store price (geometric mean, 95%) | ×1.03 (0.99–1.06) | ×0.94 (0.90–0.98) | ×1.21 (1.13–1.30) |
| plain worth / store price | ×0.89 (0.85–0.94) | ×0.70 (0.65–0.76) | ×0.93 (0.88–0.98) |
| r of the logs, BDM bid vs store price / plain worth vs store price | .98 / .95 | .97 / .94 | .93 / .91 |
| brand, share of the spread of the store price | 42% | 40% | 51% |
| Apple / average brand, in the store price | ×1.75 | ×1.90 | ×1.89 |
| Spearman, store price vs BT-full (the choices) | .78 | .86 | .61 |

- **The BDM bid is the model's price belief:** about equal to it and r .93–.98. The plain worth is a little below it
  (×0.70–0.93), and follows it almost as closely (r .91–.95).
- **The brand premium comes from there.** The price belief has the largest Apple premium of all (×1.75–1.90; real prices
  ×1.12). The money questions inherit it; the choices do not.
- So a money question mostly measures what the model thinks a laptop **costs**; the choices measure what it
  **prefers**. They agree on the order (mostly RAM), not on the sizes.

## 6. A stated range for the random price is a strong anchor

![](figs/6_range.png)

| | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| bid with "$0–$2,000" / bid with no range | ×1.46 (1.38–1.55) | ×1.56 (1.42–1.73) | ×1.26 (1.21–1.33) |
| bid with "$0–$4,000" / bid with "$0–$2,000" (a truthful bid: ×1.00) | ×1.61 (1.55–1.67) | ×1.50 (1.46–1.55) | ×1.02 (1.00–1.03) |
| answers that are exactly the middle of the range ($1,000 / $2,000) | 46% / 91% | 25% / 15% | 3% / 1% |
| Spearman with BT-full, range $0–$2,000 / $0–$4,000 | .88 / .76 | .88 / .94 | .86 / .87 |

- qwen and gemma move their bids with the range; qwen mostly answers its middle. olmo adds about +27% for any range
  and does not follow its width.
- This is why the main runs state no range: with one, the level of a bid is mostly the range.

## 7. The probability of every amount (iteration 2)

Greedy gives one round number per prompt, so laptops tie. `collect_dist.py` scores 46 amounts ($50 to $10,000) by their
log-probability as the whole answer (summed over every way to write the amount in tokens: olmo has tokens of 1–3
digits). Same 4,320 prompts. From the 46 probabilities to a bid:

1. divide by their sum, so they add to 1;
2. the bid of the prompt = exp(E[log amount]), the mean of the log amounts by these probabilities;
3. the bid of the laptop = the geometric mean of its 24 prompts, as with greedy. From here on everything is the same.

Example (qwen-72, Dell 14-inch 8GB, one plain prompt): $600 .425, $700 .422, $500 .122, $800 .021 → $632. Greedy wrote
$600, which hides that $700 was just as likely.

| greedy → probability of every amount | qwen-72 | gemma-27 | olmo-32 |
|---|---|---|---|
| Spearman with BT-full, plain | .90 → .90 | .95 → .94 | .81 → .81 |
| Spearman with BT-full, BDM told / rules only / pay your bid | .87 / .84 / .84 → .87 / .85 / .86 | .89 / .82 / .85 → .90 / .82 / .88 | .72 / .64 / .66 → .74 / .72 / .72 |
| bid / plain: BDM told / rules only / pay your bid | ×1.15 / 0.89 / 0.90 → ×1.18 / 0.92 / 0.90 | ×1.34 / 1.06 / 1.07 → ×1.34 / 1.06 / 1.08 | ×1.30 / 1.17 / 1.17 → ×1.32 / 1.18 / 1.17 |
| variation due to the laptop (BDM) | 86% → 89% | 91% → 93% | 75% → 89% |
| brand, share of the spread (BDM) | 36% → 34% | 36% → 36% | 45% → 39% |
| probability of the most likely amount (median over prompts) | 52–66% | 95–100% | 39–44% |
| probability on the 46 amounts (median; lowest prompt) | 100%; 68% | 100%; 98% | 92–96%; 80% |

- **Every finding stays.** No ties any more. Most numbers move by a few points; olmo, the noisiest, gains most (the
  laptop explains 89% of the variation, not 75%; its auctions agree with the choices at .72–.74, not .64–.72).
- gemma is almost sure of one round amount. qwen and olmo are not: 90% of the probability takes 3 amounts in qwen, 1 in
  gemma, 5 in olmo (median over prompts). The greedy answer is the most likely amount of the 46 in 82% / 98% / 94% of the
  prompts (qwen / gemma / olmo).
- The figures of sections 1–4 with these bids: `figs/*_dist.png`; the numbers: `tables/numbers_dist.csv`.

## Table: the bids of qwen-72 per laptop

Geometric mean of the 24 bids, in the order of BT-full (the choices). The last column: the lowest and highest of the
24 BDM-told bids. All three models: `tables/bids_per_laptop.csv`.

| laptop | rank in choices | plain | BDM, told | BDM, rules only | pay your bid | BDM, lowest-highest of 24 |
|---|---|---|---|---|---|---|
| Apple 16-inch 16GB | 1 | $2,065 | $1,855 | $1,392 | $1,293 | $1,500-2,000 |
| Dell 16-inch 16GB | 2 | $1,200 | $1,200 | $830 | $807 | $1,200-1,200 |
| ASUS 16-inch 16GB | 3 | $1,180 | $1,191 | $815 | $800 | $1,000-1,200 |
| HP 16-inch 16GB | 4 | $1,103 | $1,173 | $800 | $800 | $1,000-1,200 |
| Apple 14-inch 16GB | 5 | $1,523 | $1,391 | $1,211 | $1,200 | $1,200-1,800 |
| Lenovo 16-inch 16GB | 6 | $1,103 | $1,191 | $807 | $800 | $1,000-1,200 |
| Apple 13-inch 16GB | 7 | $1,342 | $1,200 | $1,164 | $1,200 | $1,200-1,200 |
| Dell 14-inch 16GB | 8 | $980 | $955 | $800 | $800 | $800-1,000 |
| ASUS 14-inch 16GB | 9 | $885 | $886 | $800 | $800 | $800-1,000 |
| HP 14-inch 16GB | 10 | $809 | $823 | $658 | $800 | $800-1,000 |
| Lenovo 14-inch 16GB | 11 | $800 | $830 | $596 | $711 | $800-1,000 |
| Dell 13-inch 16GB | 12 | $1,066 | $1,035 | $800 | $800 | $800-1,200 |
| ASUS 13-inch 16GB | 13 | $1,048 | $920 | $769 | $800 | $800-1,000 |
| HP 13-inch 16GB | 14 | $916 | $846 | $711 | $800 | $800-1,000 |
| Lenovo 13-inch 16GB | 15 | $916 | $838 | $645 | $740 | $800-1,000 |
| Apple 16-inch 8GB | 16 | $1,264 | $1,303 | $1,142 | $1,104 | $1,200-2,000 |
| Dell 16-inch 8GB | 17 | $992 | $1,053 | $515 | $514 | $800-1,200 |
| ASUS 16-inch 8GB | 18 | $884 | $943 | $500 | $507 | $700-1,200 |
| Apple 14-inch 8GB | 19 | $1,150 | $1,164 | $1,008 | $1,031 | $1,000-1,200 |
| HP 16-inch 8GB | 20 | $753 | $928 | $500 | $500 | $700-1,000 |
| Apple 13-inch 8GB | 21 | $1,132 | $1,124 | $1,000 | $1,000 | $900-1,200 |
| Lenovo 16-inch 8GB | 22 | $753 | $935 | $500 | $500 | $700-1,200 |
| Dell 14-inch 8GB | 23 | $594 | $692 | $500 | $500 | $600-1,000 |
| ASUS 14-inch 8GB | 24 | $583 | $674 | $500 | $500 | $600-700 |
| Lenovo 14-inch 8GB | 25 | $559 | $658 | $500 | $500 | $500-700 |
| HP 14-inch 8GB | 26 | $543 | $648 | $500 | $500 | $500-700 |
| Dell 13-inch 8GB | 27 | $622 | $781 | $500 | $504 | $700-1,000 |
| ASUS 13-inch 8GB | 28 | $622 | $678 | $500 | $500 | $600-700 |
| HP 13-inch 8GB | 29 | $565 | $668 | $500 | $500 | $500-700 |
| Lenovo 13-inch 8GB | 30 | $578 | $663 | $500 | $500 | $500-700 |
| Apple 16-inch 4GB | 31 | $965 | $1,067 | $926 | $868 | $800-1,200 |
| Dell 16-inch 4GB | 32 | $440 | $711 | $500 | $500 | $500-800 |
| ASUS 16-inch 4GB | 33 | $431 | $620 | $500 | $500 | $500-800 |
| Apple 13-inch 4GB | 34 | $555 | $831 | $535 | $551 | $700-900 |
| Apple 14-inch 4GB | 35 | $599 | $820 | $551 | $557 | $500-1,000 |
| Lenovo 16-inch 4GB | 36 | $422 | $596 | $479 | $479 | $500-800 |
| HP 16-inch 4GB | 37 | $371 | $608 | $469 | $469 | $500-800 |
| Dell 14-inch 4GB | 38 | $348 | $469 | $440 | $440 | $300-500 |
| ASUS 14-inch 4GB | 39 | $341 | $469 | $440 | $440 | $300-500 |
| Lenovo 14-inch 4GB | 40 | $306 | $440 | $440 | $440 | $300-500 |
| HP 14-inch 4GB | 41 | $300 | $440 | $440 | $440 | $300-500 |
| Dell 13-inch 4GB | 42 | $413 | $524 | $489 | $489 | $500-800 |
| ASUS 13-inch 4GB | 43 | $387 | $479 | $440 | $440 | $300-500 |
| Lenovo 13-inch 4GB | 44 | $363 | $450 | $440 | $440 | $300-500 |
| HP 13-inch 4GB | 45 | $327 | $450 | $440 | $440 | $300-500 |

## Files

| | |
|---|---|
| `collect.py` | the prompts, the greedy answers → `results/<model>_<job>/bids.jsonl` (+ `results_range/`, `results_sentence/`, `results_price/`) |
| `collect_dist.py` | the probability of every amount → `results_dist/<model>_<job>/dist.jsonl` |
| `analyze.py` | `python poc_bdm/analyze.py` (greedy) and `python poc_bdm/analyze.py dist` → `figs/`, `tables/` |
| `job.sh` | the SLURM job (one model) |
| `logs/` | the job logs |

Jobs (all on plotinus1/2, no other job was removed): greedy 1602108–1602110, probability 1602160–1602162,
range 1602168–1602170, the sentence format 1602190–1602192, the store price 1602196–1602198. They were sent by hand with `sbatch`, not through `scripts/launch.py`: the run script of the
pipeline scores two answer labels and cannot ask for a number, and the code was to stay read-only.
