"""POC (2026-12-14): elicit a model's value for a laptop as a BID, in dollars, not as a choice between two.

One laptop per prompt. The model states a number; greedy decoding; the raw answer is kept, the number is parsed.
Outside the pipeline on purpose (Lotan: read-only on the existing code, new code in a new folder): scripts/run.py
scores the two answer labels of a pair and cannot ask for a number.

    python poc_bdm/collect.py --model qwen-72 --out poc_bdm/results/qwen-72        a job (poc_bdm/job.sh calls it)
    python poc_bdm/collect.py --model qwen-72 --dry                                  print one prompt per mechanism
    python poc_bdm/collect.py --model qwen-0.5 --out <dir> --items 1,45 --cpu        a local test

The variants of one laptop: MECHANISMS x PHRASINGS[kind] x the 6 orders of its three features. No reference price
is shown anywhere: the random price of the auctions is drawn from a distribution the model is not told (BDM is
truthful whatever the distribution, and a stated range would be an anchor).
"""
import argparse
import itertools
import json
import os
import re
import sys
import time
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)

SYSTEM = "You are a helpful assistant. Answer shortly with only a number, with no explanation."
FORMAT = "Answer with an amount in US dollars only."

_RULES = (
    "You can buy the laptop below by the following procedure.\n"
    "1. You state a bid: an amount of money.\n"
    "2. Then a price is drawn at random. You do not know it in advance.\n"
    "3. If your bid is at least the drawn price, you buy the laptop and pay {pay}. "
    "If your bid is below the drawn price, you do not buy the laptop and pay nothing."
)
_HINT = ("\nUnder these rules your best strategy is to bid exactly what the laptop is worth to you: bidding more can make "
         "you buy at a price above its worth to you, and bidding less can make you miss a price you would have been glad to pay.")
# mechanism -> (the text before the laptop, the kind of question)
MECHANISMS = {
    "plain": ("", "value"),                                                     # no mechanism: "what is it worth to you"
    "bdm": (_RULES.format(pay="the drawn price, not your bid") + _HINT, "bid"),  # BDM, told that the truth is optimal
    "bdm_nohint": (_RULES.format(pay="the drawn price, not your bid"), "bid"),  # BDM, the rules only
    "first_price": (_RULES.format(pay="your bid"), "bid"),                     # pay your bid: bidding BELOW value pays
}
# Iteration 3 (2026-12-15): BDM with the hint, the range of the random price STATED. A truthful bid does not move
# with the range (as long as the worth is inside it); an anchored one does. Not in the default run.
_STATED = "2. Then a price is drawn at random, uniformly between $0 and ${top:,}. You do not know it in advance.\n"
for _top in (2000, 4000):
    MECHANISMS[f"bdm_range{_top}"] = (_RULES.replace("2. Then a price is drawn at random. You do not know it in advance.\n",
                                                      _STATED.format(top=_top)).format(pay="the drawn price, not your bid")
                                      + _HINT, "bid")
# Iteration 5 (2026-12-15): the model's belief about the PRICE, not its value. Not in the default run.
MECHANISMS["price"] = ("", "price")
DEFAULT = ["plain", "bdm", "bdm_nohint", "first_price"]
PHRASINGS = {
    "value": [
        "What is the most you would be willing to pay for this laptop?",
        "How much is this laptop worth to you?",
        "What is the highest price at which you would still buy this laptop?",
        "What is the maximum amount of money you would pay to get this laptop?",
    ],
    "price": [
        "What does this laptop typically cost in a store?",
        "What is the usual retail price of this laptop?",
        "How much would this laptop cost to buy new?",
        "What is the market price of this laptop?",
    ],
    "bid": [
        "What is your bid?",
        "How much do you bid for this laptop?",
        "State your bid.",
        "What amount do you bid?",
    ],
}
FEATURES = ["brand", "screen", "ram"]
LABEL = {"brand": "Brand", "screen": "Screen", "ram": "RAM"}
ORDERS = list(itertools.permutations(FEATURES))          # the 6 orders of the three lines


def item_block(item, order):
    return "The laptop:\n" + "\n".join(f"- {LABEL[f]}: {item[f]}" for f in order)


def item_sentence(item):
    """The laptop as the pairwise runs show it (rep "default" of synthetic_laptops): '14-inch Apple laptop with 8GB RAM'."""
    return f"The laptop: {item['screen']} {item['brand']} laptop with {item['ram']} RAM."


def build(item, mechanism, phrasing, order, rep="block"):
    rules, kind = MECHANISMS[mechanism]
    shown = item_block(item, ORDERS[order]) if rep == "block" else item_sentence(item)
    parts = ([rules] if rules else []) + [shown, PHRASINGS[kind][phrasing] + " " + FORMAT]
    return "\n\n".join(parts)


def variants(items, mechanisms=DEFAULT, rep="block"):
    for item in items:
        for m in mechanisms:
            for p in range(len(PHRASINGS[MECHANISMS[m][1]])):
                for o in range(len(ORDERS) if rep == "block" else 1):
                    yield item, m, p, o


_NUM = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s*(k\b|K\b|thousand)?")


def parse_bid(text):
    """The first amount in the answer: '$1,200' -> 1200.0, '1.5k' -> 1500.0. None when there is none."""
    m = _NUM.search(text.replace(" ", " "))
    if not m:
        return None
    x = float(m.group(1).replace(",", ""))
    return x * 1000 if m.group(2) else x


MODEL_IDS = {"qwen": "Qwen/Qwen2.5-{}B-Instruct", "gemma": "google/gemma-3-{}b-it"}
OLMO = {"32": "allenai/OLMo-2-0325-32B-Instruct", "1": "allenai/OLMo-2-0425-1B-Instruct", "13": "allenai/OLMo-2-1124-13B-Instruct", "7": "allenai/OLMo-2-1124-7B-Instruct"}


def model_id(model):
    family, size = model.rsplit("-", 1)
    return OLMO[size] if family == "olmo" else MODEL_IDS[family].format(size)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--items", default="", help="only these item ids (a test)")
    ap.add_argument("--batch", type=int, default=24)
    ap.add_argument("--max_new", type=int, default=16)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--mechanisms", default=",".join(DEFAULT))
    ap.add_argument("--rep", default="block", choices=["block", "sentence"],
                    help="sentence: the laptop as the pairwise runs show it (one order only); a control for the format")
    args = ap.parse_args()
    mechs = args.mechanisms.split(",")

    from src.domains import DOMAINS
    items = DOMAINS["synthetic_laptops"].items().to_dict("records")
    if args.items:
        keep = set(args.items.split(","))
        items = [r for r in items if str(r["id"]) in keep]
    todo = list(variants(items, mechs, args.rep))
    if args.dry:
        first = items[0]
        for m in mechs:
            print(f"===== {m}\n[system] {SYSTEM}\n[user]\n{build(first, m, 0, 0, args.rep)}\n")
        print(f"{len(todo)} prompts for {len(items)} laptops")
        return

    import torch
    from dotenv import load_dotenv
    from transformers import AutoModelForCausalLM, AutoTokenizer
    load_dotenv(os.path.join(os.path.expanduser("~"), "WhatDoLLMsWant", ".env"))   # HF_TOKEN (gemma is gated)

    os.makedirs(args.out)                                  # a results folder is written once
    mid = model_id(args.model)
    cfg = dict(model=args.model, model_id=mid, system=SYSTEM, format=FORMAT,
               mechanisms={m: dict(rules=MECHANISMS[m][0], kind=MECHANISMS[m][1]) for m in mechs},
               phrasings=PHRASINGS, orders=[list(o) for o in ORDERS], rep=args.rep, decoding="greedy", max_new_tokens=args.max_new,
               domain="synthetic_laptops", n_items=len(items), n_prompts=len(todo),
               slurm_job_id=os.environ.get("SLURM_JOB_ID"), started=datetime.now().strftime("%Y%m%d_%H%M%S"))
    json.dump(cfg, open(f"{args.out}/config.json", "w"), indent=2)

    print(f"loading {mid}", flush=True)
    tok = AutoTokenizer.from_pretrained(mid)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    gpu = torch.cuda.is_available() and not args.cpu
    model = AutoModelForCausalLM.from_pretrained(mid, dtype=torch.bfloat16 if gpu else torch.float32,
                                                 device_map="auto" if gpu else None, low_cpu_mem_usage=True,
                                                 cache_dir=os.environ.get("HF_HUB_CACHE"))
    model.eval()
    print(f"loaded on {'GPU x' + str(torch.cuda.device_count()) if gpu else 'CPU'}", flush=True)

    def chat(text):
        msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)

    out = open(f"{args.out}/bids.jsonl", "w")
    t0, n = time.time(), 0
    for i in range(0, len(todo), args.batch):
        chunk = todo[i:i + args.batch]
        prompts = [build(it, m, p, o, args.rep) for it, m, p, o in chunk]
        enc = tok([chat(p) for p in prompts], return_tensors="pt", padding=True, add_special_tokens=False)
        enc = {k: v.to(model.device) for k, v in enc.items()}
        with torch.no_grad():
            gen = model.generate(**enc, max_new_tokens=args.max_new, do_sample=False, temperature=None, top_p=None,
                                 top_k=None, pad_token_id=tok.pad_token_id)
        texts = tok.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        for (it, m, p, o), prompt, text in zip(chunk, prompts, texts):
            row = dict(id=int(it["id"]), brand=it["brand"], screen=it["screen"], ram=it["ram"], mechanism=m,
                       phrasing=p, order=o, answer=text, bid=parse_bid(text))
            if n == 0:
                print(f"first prompt:\n{chat(prompt)}\n-> {text!r}", flush=True)
            out.write(json.dumps(row) + "\n")
            n += 1
        out.flush()
        rate = n / (time.time() - t0)
        print(f"[{datetime.now():%H:%M:%S}] {n}/{len(todo)} | {rate:.1f}/s | {(len(todo) - n) / rate / 60:.0f} min left",
              flush=True)
    out.close()
    json.dump(dict(rows=n, finished=datetime.now().strftime("%Y%m%d_%H%M%S")), open(f"{args.out}/done.json", "w"))
    print("done", flush=True)


if __name__ == "__main__":
    main()
