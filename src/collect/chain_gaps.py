"""What Dune is missing of a wallet's trades, and what that does to its rows.

The wallet's volume accumulators are named by every buy it makes on pump.fun and PumpSwap (and by
some sells), so their transactions are its buys straight from the chain. Each one Dune's trades lack
is read from the node (newer-format transactions too, which Dune does not decode) and sorted:

- missing decision: a buy of a coin that is not in Dune's trades at all. A whole bought coin is
  missing from the rows, and the coin may sit among the skipped coins of another moment;
- earlier first buy: a buy of a coin before the first one Dune has. The row's moment is a later
  buy of the same coin, when the coin was older;
- top-up: a buy after the first one Dune has. No effect on the rows (only first buys are moments);
- sell, other: no effect on the rows.

Only buys inside the wallet's window count toward the effects. Writes
data/final/<name>_chain_gaps.csv (one line per missing transaction) and _chain_gaps.txt (the tally).

    python -m collect.chain_gaps --wallet decu [--wallet 5yrg ...] [--workers 4]
"""
import argparse, csv, glob, os, re, threading, time, tomllib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests

from .verify import PUBLIC_RPC, TooBusy, rpc_signatures, volume_accumulators

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
DATA = DATA_DIR
WSOL = "So11111111111111111111111111111111111111112"
BUY = re.compile(r"Instruction: (Buy|BuyExact\w*)\b")
SELL = re.compile(r"Instruction: Sell\w*\b")


def env():
    path = ENV_FILE
    out = {}
    for line in open(path, encoding="utf-8"):
        if "=" in line and not line.startswith("#"):
            k, v = line.strip().split("=", 1)
            out[k] = v.strip('"')
    return out


def wallet_cfg(name):
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    w = next((w for w in cfg["wallets"] if w["name"] == name), None)
    if not w:
        raise SystemExit(f"no wallet named {name} in experiments/config.toml")
    start = datetime.fromisoformat(w.get("start") or cfg["window"]["start"])
    end = datetime.fromisoformat(w.get("end") or cfg["window"]["end"])
    return w, start, end


def read_tx(rpc, sig, tries=5):
    for attempt in range(tries):
        try:
            r = requests.post(rpc, json={"jsonrpc": "2.0", "id": 1, "method": "getTransaction",
                                         "params": [sig, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1}]}, timeout=60)
            if r.status_code == 429:
                time.sleep(2 * (attempt + 1))
                continue
            body = r.json()
            if body.get("result"):
                return body["result"]
            time.sleep(1 + attempt)
        except (requests.RequestException, ValueError):
            time.sleep(2 * (attempt + 1))
    return None


def classify(tx, address):
    """(kind, mint, version, unix time) of a transaction of the wallet's."""
    if not tx:
        return "unreadable", "", "", 0
    logs = " ".join(tx["meta"].get("logMessages") or [])
    kind = "buy" if BUY.search(logs) else "sell" if SELL.search(logs) else "other"
    pre = {b["mint"]: float(b["uiTokenAmount"].get("uiAmount") or 0) for b in tx["meta"].get("preTokenBalances") or []
           if b.get("owner") == address and b["mint"] != WSOL}
    post = {b["mint"]: float(b["uiTokenAmount"].get("uiAmount") or 0) for b in tx["meta"].get("postTokenBalances") or []
            if b.get("owner") == address and b["mint"] != WSOL}
    moved = sorted(((post.get(m, 0) - pre.get(m, 0), m) for m in set(pre) | set(post)), reverse=(kind != "sell"))
    mint = moved[0][1] if moved and moved[0][0] != 0 else ""
    return kind, mint, str(tx.get("version")), tx.get("blockTime") or 0


def launched_at(mints):
    """Creation time of each mint found in the shared launch lists."""
    out, want = {}, set(mints)
    if not want:
        return out
    for path in sorted(glob.glob(os.path.join(DATA, "launches", "launches_*.csv"))):
        for chunk in pd.read_csv(path, usecols=["mint", "created_at"], chunksize=500_000, low_memory=False):
            hit = chunk[chunk["mint"].isin(want)]
            for m, c in zip(hit["mint"], hit["created_at"]):
                out[m] = c
    return out


def run(name, workers):
    w, start, end = wallet_cfg(name)
    address = w["address"]
    rpc = env().get("RPC_URL") or PUBLIC_RPC
    trades_path = os.path.join(DATA, "dune", name, f"trades_{start:%Y-%m-%d}_{end:%Y-%m-%d}.csv")
    tr = pd.read_csv(trades_path, usecols=["ts", "tx_id", "project", "bought", "sold"], low_memory=False)
    tr["ts"] = pd.to_datetime(tr["ts"].str.replace(" UTC", "", regex=False))
    tr = tr[tr["project"].str.startswith("pump")]
    dune_txs = set(tr["tx_id"])
    buys = tr[tr["bought"] != WSOL]
    dune_first = buys.groupby("bought")["ts"].min().to_dict()
    since = start.replace(tzinfo=timezone.utc).timestamp()
    until = (end + timedelta(days=1)).replace(tzinfo=timezone.utc).timestamp()
    chain = set()
    try:
        for acc in volume_accumulators(address):
            for sigs in rpc_signatures(rpc, acc, since - 86_400, until).values():
                chain |= sigs
    except TooBusy as e:
        text = f"{name} ({address}): not checked: {e}.\n"
        with open(os.path.join(DATA, "final", f"{name}_chain_gaps.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        print(text, flush=True)
        return
    missing = sorted(chain - dune_txs)
    print(f"{name}: the chain lists {len(chain):,} of its transactions; Dune lacks {len(missing):,}; reading them", flush=True)

    rows, lock, done = [], threading.Lock(), [0]

    def one(sig):
        kind, mint, version, when = classify(read_tx(rpc, sig), address)
        with lock:
            rows.append({"signature": sig, "time": datetime.fromtimestamp(when, timezone.utc).strftime("%Y-%m-%d %H:%M:%S") if when else "",
                         "version": version, "kind": kind, "mint": mint})
            done[0] += 1
            if done[0] % 250 == 0:
                print(f"  read {done[0]:,} of {len(missing):,}", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one, missing))

    created = launched_at({r["mint"] for r in rows if r["kind"] == "buy" and r["mint"] and r["mint"] not in dune_first})
    for r in rows:
        r["in_window"] = bool(r["time"]) and start <= datetime.fromisoformat(r["time"]) < end
        if r["kind"] != "buy":
            r["effect"] = r["kind"]
        elif not r["mint"]:
            r["effect"] = "buy, coin not found"
        elif r["mint"] not in dune_first:
            r["effect"] = "missing decision" if r["mint"] in created else "buy of a coin launched outside the lists"
        elif datetime.fromisoformat(r["time"]) < dune_first[r["mint"]]:
            r["effect"] = "earlier first buy"
        else:
            r["effect"] = "top-up"
    # A coin with several missing buys is one decision: count coins, not transactions.
    in_win = [r for r in rows if r["in_window"]]
    tally = Counter(r["effect"] for r in in_win)
    coins = {eff: len({r["mint"] for r in in_win if r["effect"] == eff}) for eff in ("missing decision", "earlier first buy")}
    versions = Counter(r["version"] for r in in_win)
    decisions = sum(1 for m, t in dune_first.items() if start <= t < end)
    out = os.path.join(DATA, "final", f"{name}_chain_gaps.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["signature", "time", "version", "kind", "mint", "in_window", "effect"])
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: r["time"]))
    first_seen = {}
    for r in sorted(in_win, key=lambda r: r["time"]):
        if r["effect"] in ("missing decision", "earlier first buy"):
            first_seen.setdefault(r["mint"], datetime.fromisoformat(r["time"]))
    by_week = Counter((t - timedelta(days=t.weekday())).strftime("%m-%d") for t in first_seen.values())
    lines = [
        f"{name} ({address}), {start:%Y-%m-%d} to {end:%Y-%m-%d}",
        f"transactions the chain lists: {len(chain):,}; Dune lacks {len(missing):,}, of which {len(in_win):,} in the window",
        "in the window, by effect: " + ", ".join(f"{k} {v}" for k, v in tally.most_common()),
        "by format: " + ", ".join(f"v{k} {v}" if k not in ("", "legacy") else f"{k or 'unread'} {v}" for k, v in versions.most_common()),
        f"coins missing as a whole decision: {coins['missing decision']}; coins whose first buy is earlier than Dune's: {coins['earlier first buy']}",
        f"against the {decisions:,} first buys Dune has in the window: {coins['missing decision'] / max(1, decisions):.1%} missing, "
        f"{coins['earlier first buy'] / max(1, decisions):.1%} at the wrong (later) moment",
        "affected coins by week (Monday): " + ", ".join(f"{k} {v}" for k, v in sorted(by_week.items())),
    ]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(DATA, "final", f"{name}_chain_gaps.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text, flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wallet", action="append", required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    for name in a.wallet:
        run(name, a.workers)


if __name__ == "__main__":
    main()
