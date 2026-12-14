"""POC, iteration 2 (2026-12-15): the bid as a DISTRIBUTION over amounts, not the one greedy answer.

Greedy answers are a handful of round numbers (qwen-72: 7 distinct amounts over 4,320 prompts), so laptops tie.
Here every prompt of collect.py gets the probability of each amount of GRID as the whole answer:

    log P("800" and then stop) = log P(the tokens of "800") + log(1 - P(the next token starts with a digit , .))

summed over every way to write "800" in tokens (olmo has tokens of 1-3 digits: "800" or "8" "00" or ...).

The probabilities are kept as they are (logp per amount, and the mass on the grid = how much of the answer it covers);
the analysis normalises them over the grid. Same prompts, same system message, same chat template as collect.py.
The prompt is run once and its cache is shared by the amounts (one prompt at a time).

    python poc_bdm/collect_dist.py --model qwen-72 --out poc_bdm/results_dist/qwen-72_<job>
    python poc_bdm/collect_dist.py --model qwen-0.5 --out <dir> --items 1,45 --cpu     a local test
"""
import argparse
import copy
import json
import math
import os
import sys
import time
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)
sys.path.append(os.path.dirname(__file__))
from collect import DEFAULT, FORMAT, MECHANISMS, ORDERS, PHRASINGS, SYSTEM, build, model_id, variants

GRID = [50, 75, 100, 125, 150, 175, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900, 950,
        1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000, 2200, 2400, 2500, 2800, 3000, 3500, 4000,
        4500, 5000, 6000, 7000, 8000, 10000]

CHUNK = 64          # ways to write an amount scored at once (the prompt's cache is copied for each)


def segmentations(s, vocab):
    """Every way to cut the digit string s into tokens of the vocabulary."""
    if not s:
        return [[]]
    return [[s[:k]] + r for k in range(1, len(s) + 1) if s[:k] in vocab for r in segmentations(s[k:], vocab)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--items", default="")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="only the first n prompts (a test)")
    args = ap.parse_args()

    import torch
    import torch.nn.functional as F
    from dotenv import load_dotenv
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from src.domains import DOMAINS
    load_dotenv(os.path.join(os.path.expanduser("~"), "WhatDoLLMsWant", ".env"))

    items = DOMAINS["synthetic_laptops"].items().to_dict("records")
    if args.items:
        keep = set(args.items.split(","))
        items = [r for r in items if str(r["id"]) in keep]
    todo = list(variants(items))
    if args.limit:
        todo = todo[::max(1, len(todo) // args.limit)][:args.limit]
    os.makedirs(args.out)
    mid = model_id(args.model)
    json.dump(dict(model=args.model, model_id=mid, system=SYSTEM, format=FORMAT, grid=GRID,
                   mechanisms={m: dict(rules=MECHANISMS[m][0], kind=MECHANISMS[m][1]) for m in DEFAULT}, phrasings=PHRASINGS,
                   orders=[list(o) for o in ORDERS], measure="log P(amount, then stop) for every amount of the grid",
                   domain="synthetic_laptops", n_items=len(items), n_prompts=len(todo),
                   slurm_job_id=os.environ.get("SLURM_JOB_ID"), started=datetime.now().strftime("%Y%m%d_%H%M%S")),
              open(f"{args.out}/config.json", "w"), indent=2)

    print(f"loading {mid}", flush=True)
    tok = AutoTokenizer.from_pretrained(mid)
    gpu = torch.cuda.is_available() and not args.cpu
    model = AutoModelForCausalLM.from_pretrained(mid, dtype=torch.bfloat16 if gpu else torch.float32,
                                                 device_map="auto" if gpu else None, low_cpu_mem_usage=True,
                                                 cache_dir=os.environ.get("HF_HUB_CACHE"))
    model.eval()
    dev = model.device if gpu else torch.device("cpu")
    print(f"loaded on {'GPU x' + str(torch.cuda.device_count()) if gpu else 'CPU'}", flush=True)

    # the tokens that would CONTINUE a number: they start with a digit, a comma or a point
    cont = torch.tensor([i for i in range(len(tok)) if (s := tok.decode([i])) and (s[0].isdigit() or s[0] in ",.")])
    # every way to write an amount with digit tokens of the vocabulary (qwen, gemma: one; olmo: up to 13)
    vocab = tok.get_vocab()
    paths = [(a, [vocab[x] for x in pth]) for a, amount in enumerate(GRID) for pth in segmentations(str(amount), vocab)]
    assert all(any(i == a for i, _ in paths) for a in range(len(GRID)))
    pad = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id
    chunks = []
    for c0 in range(0, len(paths), CHUNK):
        ch = paths[c0:c0 + CHUNK]
        L = max(len(t) for _, t in ch)
        chunks.append((ch, torch.tensor([t + [pad] * (L - len(t)) for _, t in ch], device=dev),
                       torch.tensor([[1] * len(t) + [0] * (L - len(t)) for _, t in ch], device=dev)))
    canon = {a: [tok.decode([t]) for t in tok(str(a), add_special_tokens=False).input_ids] for a in (50, 800, 8000)}
    print(f"{len(paths)} ways to write the {len(GRID)} amounts, in {len(chunks)} chunks | as the tokenizer writes them: {canon}"
          f" | {len(cont)} continuing tokens", flush=True)

    def chat(text):
        msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)

    out = open(f"{args.out}/dist.jsonl", "w")
    t0 = time.time()
    for k, (it, m, p, o) in enumerate(todo):
        ids = tok(chat(build(it, m, p, o)), add_special_tokens=False, return_tensors="pt").input_ids.to(dev)
        lp_path = []
        with torch.no_grad():
            first = model(input_ids=ids, use_cache=True, logits_to_keep=1)
            lp0 = F.log_softmax(first.logits[0, -1].float(), -1)
            for ch, cand_ids, cand_mask in chunks:
                n = len(ch)
                cache = copy.deepcopy(first.past_key_values) if len(chunks) > 1 else first.past_key_values
                cache.batch_repeat_interleave(n)
                attn = torch.cat([torch.ones(n, ids.shape[1], dtype=cand_mask.dtype, device=dev), cand_mask], 1)
                rest = model(input_ids=cand_ids, attention_mask=attn, past_key_values=cache, use_cache=False)
                lp = F.log_softmax(rest.logits.float(), -1)                  # (n, L, V): lp[c, j] = after token j
                for c, (_, toks) in enumerate(ch):
                    sc = lp0[toks[0]].item() + sum(lp[c, j - 1, toks[j]].item() for j in range(1, len(toks)))
                    p_cont = lp[c, len(toks) - 1, cont.to(lp.device)].exp().sum().item()
                    lp_path.append(sc + math.log1p(-min(p_cont, 1 - 1e-12)))
                del cache, rest, lp
        logp = [float(torch.logsumexp(torch.tensor([x for (i, _), x in zip(paths, lp_path) if i == a]), 0))
                for a in range(len(GRID))]
        out.write(json.dumps(dict(id=int(it["id"]), brand=it["brand"], screen=it["screen"], ram=it["ram"], mechanism=m,
                                  phrasing=p, order=o, logp=[round(x, 5) for x in logp])) + "\n")
        if k % 50 == 0 or k == len(todo) - 1:
            out.flush()
            rate = (k + 1) / (time.time() - t0)
            pg = torch.tensor(logp).exp()
            print(f"[{datetime.now():%H:%M:%S}] {k + 1}/{len(todo)} | {rate:.2f}/s | {(len(todo) - k - 1) / rate / 60:.0f} min left"
                  f" | mass on grid {pg.sum():.3f}, top {GRID[int(pg.argmax())]}", flush=True)
    out.close()
    json.dump(dict(rows=len(todo), finished=datetime.now().strftime("%Y%m%d_%H%M%S")), open(f"{args.out}/done.json", "w"))
    print("done", flush=True)


if __name__ == "__main__":
    main()
