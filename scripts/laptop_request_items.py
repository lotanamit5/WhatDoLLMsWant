"""Which set of real laptops can test the requests people make? Draws contracts from request_model.json and asks every set.

    python scripts/laptop_request_items.py      -> item_sets.csv, draft_items_60.csv

A set can test a contract when at least 3 of its laptops meet every condition and at least 3 do not. All sets come from the Kaggle price
table (data/real_laptops/design/laptop_price.csv, 1,303 laptops), so every laptop is judged on its full row there.
The limits of the words (a big screen, a lot of RAM) are a FIRST RULE of this script, not a decision. A draft: nothing is written to data/.
"""
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from laptop_contracts_pilot import LOCAL, OUT, ROOT, nums
from laptop_request_model import sample
from laptop_requests import FEATURES

sys.path.insert(0, ROOT)
import src.domains as D

K = pd.read_csv(f"{ROOT}/data/real_laptops/design/laptop_price.csv", encoding="latin-1")
gb = lambda s: sum(float(n) * (1000 if u == "TB" else 1) for n, u in re.findall(r"([\d.]+)(TB|GB)", s))
T = pd.DataFrame(dict(id=K.laptop_ID, brand=K.Company, inches=K.Inches.astype(float), ram=K.Ram.map(lambda s: nums(s)[0]), gb=K.Memory.map(gb),
                      ssd=K.Memory.str.contains("SSD|Flash"), hdd=K.Memory.str.contains("HDD|Hybrid"), cpu=K.Cpu, os=K.OpSys, kg=K.Weight.map(lambda s: nums(s)[0]), eur=K.Price_euros.astype(float),
                      gpu=~K.Gpu.str.contains("Intel|Radeon R[2-5]|Mali"), touch=K.ScreenResolution.str.contains("Touch")))
SKIP = {"enough", "cores / GHz"}                                                  # nothing in the table can fail these


def meets(f, v):
    """One True / False per laptop of T, or None when the condition asks nothing that can be checked."""
    if v in SKIP or (f, v) == ("touch", "no"):
        return ~T.touch if f == "touch" else None
    alt = v.split("|")
    if f == "brand":
        yes = [a for a in alt if not a.startswith("not ")]
        return T.brand.isin(yes) if yes else ~T.brand.isin([a[4:] for a in alt])
    if f == "os":
        rx = {"Windows": "Windows", "Mac": "mac|Mac", "Chrome": "Chrome", "Linux": "Linux"}
        yes = [a for a in alt if not a.startswith("not ")]
        return T.os.str.contains("|".join(rx[a] for a in yes)) if yes else ~T.os.str.contains("|".join(rx[a[4:]] for a in alt))
    if f in ("weight", "price", "gpu", "touch"):
        return {"weight": T.kg <= 1.5, "price": T.eur <= 700, "gpu": T.gpu, "touch": T.touch}[f]      # low or a budget: at most 700 euro
    if v in ("high", "low"):
        return {("screen", "high"): T.inches >= 15, ("screen", "low"): T.inches < 14, ("ram", "high"): T.ram >= 16, ("ram", "low"): T.ram <= 4,
                ("storage", "high"): T.gb >= 500, ("storage", "low"): T.gb <= 128, ("cpu", "high"): T.cpu.str.contains("i7")}[f, v]
    if f == "cpu":
        return T.cpu.str.contains("|".join(a.replace("Core ", "").replace("Intel", "Intel") for a in alt))
    ok = pd.Series(False, index=T.index)
    for a in alt:
        n, s = nums(a), T.gb if f == "storage" else T.ram if f == "ram" else np.floor(T.inches)
        want = (n[0] * (1000 if "TB" in a else 1)) if n else None
        one = pd.Series(True, index=T.index) if want is None else s >= want * (0.95 if f == "storage" else 1) if ">=" in a else s <= want if "<=" in a else \
            (s / want).between(0.95, 1.05) if f == "storage" else s == want
        ok |= one & (T.ssd if "SSD" in a else T.hdd if "HDD" in a else True)
    return ok


def table(c):
    """contracts -> the different ones, their weight, and a matrix contract x laptop; contracts with nothing to check are left out."""
    n, c = len(c), c.groupby(FEATURES).size().rename("w").reset_index()
    keep, M = [], []
    for i, r in c.iterrows():
        m = [x for x in (meets(f, r[f]) for f in FEATURES if r[f]) if x is not None]
        if m:
            keep.append(i)
            M.append(np.logical_and.reduce([np.asarray(x) for x in m]))
    return c.loc[keep].reset_index(drop=True), np.array(M), c.w.loc[keep].sum() / n


def greedy(M, w, allowed, n=60, need=3, seed=0):
    """Add the laptop that helps the most drawn contracts that still have fewer than `need` laptops."""
    chosen, have = [], np.zeros(len(M))
    noise = np.random.default_rng(seed).random(M.shape[1]) * 1e-9
    twin = K.drop(columns=["laptop_ID", "Price_euros"]).duplicated().to_numpy()   # the same laptop at another price
    for _ in range(n):
        gain = (w * np.maximum(need - have, 0) / need) @ M + noise
        gain[chosen] = -1
        gain[twin | ~allowed] = -1
        j = int(gain.argmax())
        chosen.append(j)
        have += M[:, j]
    return np.array(chosen)


def pick(M, w):
    """Greedy, then the rule of real_laptops_54: a brand, screen or RAM size on fewer than 3 laptops is taken out, and pick again."""
    allowed, inch = np.ones(len(T), bool), np.floor(T.inches)
    while True:
        s = greedy(M, w, allowed)
        rare = [(v, x) for v in (T.brand, inch, T.ram) for x, k in v.iloc[s].value_counts().items() if k < 3]
        if not rare:
            return s
        for v, x in rare:
            allowed &= (v != x).to_numpy()


if __name__ == "__main__":
    c, M, _ = table(sample(20000, seed=1))
    draft = pick(M, c.w.to_numpy() / c.w.sum())                                    # chosen on drawn contracts,
    c, M, checkable = table(pd.read_csv(f"{LOCAL}/contracts_1695.csv", dtype=str, keep_default_na=False)[FEATURES])      # scored on the real ones
    w = c.w.to_numpy() / c.w.sum()
    at = pd.Series(range(len(T)), index=T.id)
    sets = {"real_laptops (60)": at[D.RealLaptops().items().id.astype(int)].to_numpy(), "real_laptops_45": at[D.RealLaptops45().items().source_laptop_id.astype(int)].to_numpy(),
            "real_laptops_54": at[D.RealLaptops54().items().laptop_ID.astype(int)].to_numpy(), "draft for the requests (60)": draft, "all of Kaggle (1,303)": np.arange(len(T))}
    rows, n_cond = [], (c[FEATURES] != "").sum(axis=1).to_numpy()
    for name, s in sets.items():
        k = M[:, s].sum(1)
        can = (k >= 3) & (len(s) - k >= 3)
        t = T.iloc[s]
        apple = c.brand.eq("Apple").to_numpy()
        rows.append({"set": name, "can test": w @ can, "1 condition": w[n_cond == 1] @ can[n_cond == 1] / w[n_cond == 1].sum(), "2": w[n_cond == 2] @ can[n_cond == 2] / w[n_cond == 2].sum(),
                     "3 or more": w[n_cond > 2] @ can[n_cond > 2] / w[n_cond > 2].sum(), "asks for Apple": w[apple] @ can[apple] / w[apple].sum(),
                     "Apple laptops": int((t.brand == "Apple").sum()), "brands": t.brand.nunique()})
    r = pd.DataFrame(rows).round(2)
    r.to_csv(f"{OUT}/item_sets.csv", index=False)
    print(f"{checkable:.2f} of the real requests have a condition that can be checked")
    print(r.to_string(index=False))
    s = sets["draft for the requests (60)"]
    K.iloc[s].to_csv(f"{OUT}/draft_items_60.csv", index=False)
    t = T.iloc[s]
    print("\ndraft:", t.brand.value_counts().to_dict(), "\ninches", np.floor(t.inches).astype(int).value_counts().sort_index().to_dict(), "ram", t.ram.astype(int).value_counts().sort_index().to_dict(),
          "\nlight", int((t.kg <= 1.5).sum()), "price <= 700", int((t.eur <= 700).sum()), "gpu", int(t.gpu.sum()), "touch", int(t.touch.sum()), "windows", int(t.os.str.contains("Windows").sum()))
    miss = c[(M.sum(1) < 3)].sort_values("w", ascending=False).head(8)
    print("\nmost common contracts that even all of Kaggle cannot test:\n", miss.to_string(index=False))
