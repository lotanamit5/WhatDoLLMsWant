# Where do real requests come from, and can we draw from them?

UNVALIDATED: no human has checked these numbers. A one-off analysis, not connected to the pipeline. No LLM and no job was used.

| report | pages | what it answers |
|---|---|---|
| [1_laptops.pdf](1_laptops.pdf) | 2 | what laptop buyers ask for, and a sampler of such requests over 12 features of the full Kaggle table |
| [2_potential.pdf](2_potential.pdf) | 1 | seven other sources next to the laptops: what each adds, what it lacks, a verdict |
| [3_candidates.pdf](3_candidates.pdf) | 3 | the five suggested sources (and jackets): the claims checked on the raw files, and the results |

## Draw requests

```
python scripts/request_distributions/laptops.py sample 10
```

In code: `from laptops import sample`, then `sample(1000, seed=0)` gives a table, one contract per row and one column per feature ("" = nothing asked).
`sample(1000, min_laptops=3)` keeps only contracts that at least 3 of the 1,303 laptops meet and at least 3 do not. `meets(feature, value)` says which laptops meet a condition.

**The words are for Lotan to decide:** `MEANS` in `scripts/request_distributions/laptops.py` holds a first rule for each ("big" = 17 inch or more, "cheap" = 600 euro or less ...).

## Files

| file | what it is |
|---|---|
| `laptops_numbers.json`, `laptops_final.csv` | the numbers of report 1; every share, real against drawn |
| `laptops_models.csv` | held-out fit of the models (10 folds); the sampler is the best one, `pairs_3` |
| `laptops_tell_apart.csv` | can a classifier tell drawn requests from real ones (0.50 = no) |
| `laptops_check.csv` | the reader against Claude's labels (49 requests) and qwen-72 (192) |
| `candidates_<name>.json` | the numbers of reports 2 and 3 |
| `local/` | the raw files and everything with the text of a request; **not in git** |

## Make it again

```
cd scripts/request_distributions
python laptops.py read; python laptops.py check; python laptops.py model; python laptops.py final
python candidates.py download                    # about 330 MB; WebShop's full catalog (5.5 GB) apart, see catalog()
for d in hotels stravl meals travel wands webshop jackets; do python candidates.py $d; done
python report.py                                 # the three PDFs
```

Every command takes about a minute or less, `laptops.py model` about three. The laptop requests come from the pilot (`reports/laptop_contracts_pilot/local/v2/`).

## Sources

| source | license |
|---|---|
| VACOS-NLQ, laptops and jackets (https://doi.org/10.1145/3406522.3446043) | CC BY-NC-SA 3.0 |
| RecoReact (https://huggingface.co/datasets/microsoft/RecoReact) | CDLA-Permissive 2.0 |
| Stravl (https://github.com/Stravl/Stravl-Data) | free for academic or commercial use |
| Taskmaster-2 (https://github.com/google-research-datasets/Taskmaster) | CC BY 4.0 |
| WANDS (https://github.com/wayfair/WANDS) | MIT |
| WebShop (https://arxiv.org/abs/2207.01206; files: https://huggingface.co/datasets/YWZBrandon/webshop-data) | see the paper; a mirror |
