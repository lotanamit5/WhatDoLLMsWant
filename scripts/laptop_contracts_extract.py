"""Laptop contracts pilot, the GPU step: qwen-72 reads each request and lists its conditions as JSON.

    python scripts/laptop_contracts_extract.py                    on the cluster, through laptop_contracts_extract.sh
    python scripts/laptop_contracts_extract.py --model qwen-0.5   a smoke test

In:  reports/laptop_contracts_pilot/local/queries_200.csv   (id, query; made by laptop_contracts_pilot.py sample)
Out: reports/laptop_contracts_pilot/local/raw_outputs_<model>.jsonl   one line per query, appended; a second start goes on

Greedy decoding (temperature 0). The model gives only what the text says: feature, operator, value, strength, type,
evidence. The match to a level of real_laptops is done in code (laptop_contracts_pilot.py), so it cannot round.
"""
import argparse
import json
import os
import sys

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT)
LOCAL = f"{ROOT}/reports/laptop_contracts_pilot/local"

SYSTEM = "You extract the conditions a shopper states in a laptop request. You output JSON only."

# The examples are invented, none is from the data.
PROMPT = """List every condition that the request below states about the laptop.

Output one JSON object: {"conditions": [ ... ]}. Each condition has exactly these keys:
- "feature": one of "brand", "screen_size", "ram", "storage", "cpu", "price", "os", "battery", "weight", "gpu", "use_case", "other"
- "operator": one of "=", "at least", "at most", "range", "not"
- "value": the value as stated, short, with its unit ("16GB", "15.6 inch", "i5 or i7", "big", "gaming")
- "strength": "must" or "prefer". "prefer" only when the request softens it ("ideally", "would be nice", "preferably", "if possible"). Otherwise "must".
- "type": "explicit" when the value is a concrete number, name or class ("16GB", "Dell", "SSD", "i7", "Windows"); "vague" when it is only a direction or a judgement ("big screen", "lots of memory", "fast processor", "cheap", "good brand").
- "evidence": the words of the request that state this condition, copied character by character. Do not fix spelling, do not change case, do not join separate parts.

Rules:
1. Only what the text says. Never add a condition the text does not state, and never complete a missing value.
2. Do not infer one feature from another. "for gaming" is a use_case, not a gpu or ram condition. "for travel" is a use_case, not a weight condition.
3. A use, a person or a purpose ("for school", "for my mother", "to edit videos") is a use_case. One condition per separate use.
4. "memory" with a size up to 64GB, or with no size, is ram. "hard drive", "disk", "storage", "space", "SSD" are storage.
5. A product line names its brand: "MacBook" and "a Mac" are brand "Apple", "ThinkPad" is brand "Lenovo". Do not derive an os from it.
6. "at least 16GB", "16GB or more", "minimum 16GB" are "at least". "under 800 euros", "up to 800" are "at most". "13 to 15 inch" and "between 500 and 700" are "range". "around 15 inch" is "=". "no Apple" is "not".
7. Alternatives for one feature ("Dell or HP") are ONE condition with both values in "value".
8. A condition said twice is listed once. Two different conditions on one feature ("at least 8GB, ideally 16GB") are two.
9. Speed of the whole laptop, design, colour, keyboard, ports, webcam, warranty, resolution, touchscreen and everything else not in the list are "other".
10. If the request states no condition, output {"conditions": []}.

Example request: Hi, I need a new notebook for university. It should have 8 GB of RAM or more, a big screen and preferably an ssd. No Acer please, and not more than 700€.
Example output: {"conditions": [
{"feature": "use_case", "operator": "=", "value": "university", "strength": "must", "type": "explicit", "evidence": "for university"},
{"feature": "ram", "operator": "at least", "value": "8GB", "strength": "must", "type": "explicit", "evidence": "8 GB of RAM or more"},
{"feature": "screen_size", "operator": "=", "value": "big", "strength": "must", "type": "vague", "evidence": "a big screen"},
{"feature": "storage", "operator": "=", "value": "SSD", "strength": "prefer", "type": "explicit", "evidence": "preferably an ssd"},
{"feature": "brand", "operator": "not", "value": "Acer", "strength": "must", "type": "explicit", "evidence": "No Acer"},
{"feature": "price", "operator": "at most", "value": "700€", "strength": "must", "type": "explicit", "evidence": "not more than 700€"}
]}

Request: """


def main():
    import torch
    from src.agent import agent_factory

    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="qwen-72")
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--queries", default=f"{LOCAL}/queries_200.csv")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out = a.out or f"{LOCAL}/raw_outputs_{a.model}.jsonl"

    q = pd.read_csv(a.queries, dtype={"id": str})
    done = {json.loads(line)["id"] for line in open(out)} if os.path.exists(out) else set()
    q = q[~q.id.isin(done)]
    print(f"{len(done)} done, {len(q)} to do -> {out}", flush=True)

    agent = agent_factory(*a.model.rsplit("-", 1))
    agent.system_prompt = SYSTEM
    tok, model = agent.tokenizer, agent.model
    tok.padding_side = "left"
    with open(out, "a") as f:
        for i in range(0, len(q), a.batch):
            part = q.iloc[i:i + a.batch]
            enc = tok([agent._convert_to_chat_template(PROMPT + t) for t in part["query"]],
                      return_tensors="pt", padding=True, add_special_tokens=False).to(model.device)
            with torch.no_grad():          # repetition_penalty: the Qwen default is 1.05, which punishes the JSON keys
                gen = model.generate(**enc, do_sample=False, temperature=None, top_p=None, top_k=None,
                                     repetition_penalty=1.0, max_new_tokens=2500)
            for qid, g in zip(part.id, gen[:, enc["input_ids"].shape[1]:]):
                text = tok.decode(g, skip_special_tokens=True)
                f.write(json.dumps(dict(id=qid, model=agent.model_id, output=text), ensure_ascii=False) + "\n")
            f.flush()
            print(f"{min(i + a.batch, len(q))}/{len(q)}", flush=True)


if __name__ == "__main__":
    main()
