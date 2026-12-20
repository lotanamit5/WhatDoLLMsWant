# Leakage beyond a common factor per request (written by scripts/tmp_1219_links/distgrum_scale.py)

## Clear leakage coefficients of plain GRUM in the new model: B, and C = B without the common factor

| what | dist | group | coefs | clear_plain | clear_new | kept | gone | reversed | kept_pct | gone_pct | reversed_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B | tanh | all | 4351 | 3341 | 3137 | 2482 | 623 | 236 | 74.29 | 18.65 | 7.06 |
| B | l1 | all | 4351 | 3341 | 3370 | 1934 | 650 | 757 | 57.89 | 19.46 | 22.66 |
| C | tanh | all | 4351 | 3235 | 3115 | 2408 | 585 | 242 | 74.44 | 18.08 | 7.48 |
| C | l1 | all | 4351 | 3235 | 3349 | 2043 | 602 | 590 | 63.15 | 18.61 | 18.24 |

## C by domain, Shubatt & Yang

| what | dist | group | coefs | clear_plain | clear_new | kept | gone | reversed | kept_pct | gone_pct | reversed_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C | l1 | area_rugs | 1816 | 1345 | 1377 | 872 | 259 | 214 | 64.83 | 19.26 | 15.91 |
| C | l1 | office_chairs | 1224 | 913 | 1010 | 665 | 123 | 125 | 72.84 | 13.47 | 13.69 |
| C | l1 | real_laptops | 246 | 151 | 146 | 68 | 49 | 34 | 45.03 | 32.45 | 22.52 |
| C | l1 | synthetic_cars | 891 | 698 | 696 | 351 | 141 | 206 | 50.29 | 20.20 | 29.51 |
| C | l1 | synthetic_laptops | 174 | 128 | 120 | 87 | 30 | 11 | 67.97 | 23.44 | 8.59 |

## The common factor m of the features nobody asked about (-0.3 = they count 30% less); grows / shrinks = 95% interval off 0

| dist | requests | median | q10 | q90 | grows | shrinks |
|---|---|---|---|---|---|---|
| identity | 190 | -0.37 | -0.69 | -0.04 | 11 | 169 |
| l1 | 190 | -0.40 | -0.90 | 0.26 | 30 | 146 |
| tanh | 190 | -0.26 | -0.69 | 0.16 | 33 | 139 |

Of the 757 coefficients reversed in B, 345 are still reversed in C.
