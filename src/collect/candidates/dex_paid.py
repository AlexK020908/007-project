"""F5 `dex_paid`: whether a coin had paid DexScreener orders before the moment.

DexScreener's orders endpoint lists each coin's paid orders (token profile, community takeover, ads)
with the time they were paid, so "before the moment" is known. The API allows about 60 requests a
minute, so the fetch is slow and resumable (data/dexscreener/orders.jsonl); it starts with the wallets
that buy older coins, for which "dex paid" is a usual filter.

    python -m collect.candidates.dex_paid fetch [--wallet sneakky --wallet 5yrg ...]
    python -m collect.candidates.dex_paid build [--wallet ...]
"""
import argparse, json, os, time

import numpy as np
import requests

from project_paths import DATA_DIR
from .common import rows, write

CACHE = os.path.join(DATA_DIR, "dexscreener", "orders.jsonl")
URL = "https://api.dexscreener.com/orders/v1/solana/{}"
DEFAULT = ["tried", "sneakky", "5yrg"]
GAP_S = 1.05  # 60 requests a minute
COLUMNS = ["dex_paid_before", "dex_cto_before", "dex_ad_before", "dex_orders_before", "dex_secs_since_paid"]


def cached():
    out = {}
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                    out[r["coin"]] = r
                except ValueError:
                    pass
    return out


def fetch(names):
    done = cached()
    coins = sorted({c for n in names for c in rows(n)["coin"].unique()} - set(done))
    print(f"{len(coins):,} coins to ask DexScreener about ({len(done):,} already cached); about {len(coins) * GAP_S / 3600:.1f} h",
          flush=True)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    session = requests.Session()
    with open(CACHE, "a", encoding="utf-8") as out:
        for i, coin in enumerate(coins):
            for attempt in range(5):
                started = time.time()
                try:
                    r = session.get(URL.format(coin), timeout=20)
                    if r.status_code == 429:
                        time.sleep(30 * (attempt + 1))
                        continue
                    if r.status_code == 200:
                        body = r.json()
                        out.write(json.dumps({"coin": coin, "orders": body.get("orders") or [], "fetched": int(time.time())}) + "\n")
                        out.flush()
                        break
                    if r.status_code == 404:
                        out.write(json.dumps({"coin": coin, "orders": [], "fetched": int(time.time())}) + "\n")
                        break
                except (requests.RequestException, ValueError):
                    pass
                time.sleep(5 * (attempt + 1))
            time.sleep(max(0.0, GAP_S - (time.time() - started)))
            if (i + 1) % 1000 == 0:
                print(f"  {i + 1:,} of {len(coins):,}", flush=True)


def build(names):
    done = cached()
    for name in names:
        df = rows(name)
        values = []
        for coin, t in zip(df["coin"], df["t_epoch"]):
            r = done.get(coin)
            if r is None:
                values.append([np.nan] * len(COLUMNS))
                continue
            t_ms = t * 1000
            before = [o for o in r["orders"] if (o.get("paymentTimestamp") or 0) and o["paymentTimestamp"] < t_ms]
            kinds = {o.get("type") for o in before}
            paid = [o["paymentTimestamp"] for o in before if o.get("type") == "tokenProfile"]
            values.append([int("tokenProfile" in kinds), int("communityTakeover" in kinds),
                           int(bool(kinds & {"tokenAd", "trendingBarAd"})), len(before),
                           (t_ms - min(paid)) / 1000 if paid else np.nan])
        df[COLUMNS] = np.array(values, dtype=float)
        write(name, "dex_paid", df, COLUMNS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    ap.add_argument("--wallet", action="append")
    a = ap.parse_args()
    names = a.wallet or DEFAULT
    fetch(names) if a.step == "fetch" else build(names)


if __name__ == "__main__":
    main()
