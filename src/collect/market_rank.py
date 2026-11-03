"""How each row's coin compared with the whole market at its moment (an extension, tested after the
main study: human traders seem to pick the hottest of several coins that all fit their style).

fetch (Dune, chunks of moments in time order, under the [dune] credit caps): for every distinct
moment of the wallets, the TOP coins of the whole pump.fun market by buyers in the 30 s before it and
by buys in the 5 s before it (sql/market_rank.sql). The moment's own second is never counted.

build (local): data/final/<wallet>_market.csv, one row per row of the wallet's table:
- mkt_rank_buyers_30s, mkt_rank_buys_5s: the coin's rank in the market (1 = most); TOP + 1 when it is
  not among the top TOP coins;
- mkt_active_coins_30s: how many coins were bought in those 30 s;
- sib_copies_6h: coins with the same name or ticker launched in the 6 h before the moment;
- sib_hotter_copy: 1 when a copy of the same name or ticker ranks above the coin in the market.

    python -m collect.market_rank fetch [--wallet decu ...] [--max-chunks 1] [--show-sql]
    python -m collect.market_rank build [--wallet decu ...]
"""
import argparse, bisect, glob, os, re, tomllib
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

from project_paths import CONFIG, DATA_DIR
from .run import Runner, day, load_env, month, quoted, render, ts, ENV_FILE as _ENV

TOP = 20
CHUNK_MOMENTS = 2000
CHUNK_DAYS = 3
SIBLING_WINDOW_S = 6 * 3600
WSOL = "So11111111111111111111111111111111111111112"
OUT = os.path.join(DATA_DIR, "dune", "market")


def config():
    with open(CONFIG, "rb") as f:
        return tomllib.load(f)


def wallets(cfg, names):
    """The named wallets, or every human wallet in the study."""
    ws = [w["name"] for w in cfg["wallets"] if not w.get("exclude")]
    if names:
        return [n for n in names if n in ws]
    return [w["name"] for w in cfg["wallets"] if not w.get("exclude") and w.get("kind") == "human"]


def epochs(series):
    t = pd.to_datetime(series.astype(str).str.replace(" UTC", "", regex=False), utc=True)
    return ((t - pd.Timestamp(0, tz="UTC")) // pd.Timedelta(seconds=1)).astype(np.int64)  # whatever unit pandas stores


def moments_of(names):
    out = set()
    for name in names:
        t = pd.read_csv(os.path.join(DATA_DIR, "final", f"{name}.csv"), usecols=["t"], low_memory=False)["t"]
        out.update(epochs(t).tolist())
    return sorted(out)


def chunks(moments):
    """Runs of moments in time order: at most CHUNK_MOMENTS each, spanning at most CHUNK_DAYS."""
    out, cur = [], []
    for e in moments:
        if cur and (len(cur) >= CHUNK_MOMENTS or e - cur[0] > CHUNK_DAYS * 86400):
            out.append(cur)
            cur = []
        cur.append(e)
    return out + ([cur] if cur else [])


def chunk_sql(cfg, chunk):
    first = datetime.fromtimestamp(chunk[0] - 31, timezone.utc).replace(tzinfo=None)
    last = datetime.fromtimestamp(chunk[-1], timezone.utc).replace(tzinfo=None)
    return render("market_rank.sql", {
        "MOMENTS": ", ".join(f"({e})" for e in chunk), "TOP": TOP, "WSOL": WSOL,
        "SCAN0": ts(first), "SCAN1": ts(last), "DATE0": day(first), "DATE1": day(last),
        "MONTH0": month(first), "MONTH1": month(last), "AMM_PROJECTS": quoted(cfg["dune"]["amm_projects"]),
    })


def fetch(args):
    cfg = config()
    names = wallets(cfg, args.wallet)
    todo = chunks(moments_of(names))
    print(f"market ranks for {', '.join(names)}: {sum(map(len, todo)):,} distinct moments in {len(todo)} chunks", flush=True)
    runner = Runner(cfg, load_env(_ENV), args)
    for i, chunk in enumerate(todo):
        if args.max_chunks and i >= args.max_chunks:
            break
        path = os.path.join(OUT, f"market_{chunk[0]}_{chunk[-1]}.csv")
        span = (datetime.fromtimestamp(chunk[0], timezone.utc).strftime("%Y-%m-%d %H:%M"),
                datetime.fromtimestamp(chunk[-1], timezone.utc).strftime("%Y-%m-%d %H:%M"))
        runner.query(f"market {i + 1}/{len(todo)} ({len(chunk)} moments, {span[0]} to {span[1]})", chunk_sql(cfg, chunk), path,
                     span=span)


def parse_top(text):
    """'prefix:buyers:buys30:buys5 ...' -> [(prefix, buyers, buys30, buys5)] in rank order."""
    out = []
    for item in str(text or "").split():
        p, b, n30, n5 = item.split(":")
        out.append((p, int(b), int(n30), int(n5)))
    return out


def rank_in(top, prefix, value_index):
    """1 + coins with a strictly higher value; TOP + 1 when the coin is not in the list."""
    mine = next((r for r in top if r[0] == prefix), None)
    if mine is None:
        return TOP + 1, None
    return 1 + sum(1 for r in top if r[value_index] > mine[value_index]), mine


def name_key(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower()) if isinstance(name, str) else ""


def launch_keys():
    """{key: (sorted creation times, mints)} for every launch, keyed by its name and by its ticker."""
    groups = defaultdict(list)
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "launches", "launches_*.csv"))):
        df = pd.read_csv(path, usecols=["mint", "created_at", "name", "symbol"], low_memory=False)
        for mint, created, name, symbol in zip(df["mint"], df["created_at"], df["name"], df["symbol"]):
            for key in {"n:" + name_key(name), "s:" + name_key(symbol)}:
                if len(key) > 2:
                    groups[key].append((float(created), mint))
    out = {}
    for key, items in groups.items():
        items = sorted(set(items))
        out[key] = ([c for c, _ in items], [m for _, m in items])
    return out


def build(args):
    cfg = config()
    names = wallets(cfg, args.wallet)
    market = {}
    for path in glob.glob(os.path.join(OUT, "market_*.csv")):
        for row in pd.read_csv(path).itertuples(index=False):
            market[int(row.t_epoch)] = (int(row.active_coins_30s), parse_top(row.top_by_buyers_30s), parse_top(row.top_by_buys_5s))
    print(f"{len(market):,} moments with market ranks; reading the launch list for copies of each name", flush=True)
    keys = launch_keys()
    for name in names:
        df = pd.read_csv(os.path.join(DATA_DIR, "final", f"{name}.csv"),
                         usecols=["decision_id", "coin", "t", "coin_name", "coin_ticker"], low_memory=False)
        df["t_epoch"] = epochs(df["t"])
        rows, missing = [], 0
        for r in df.itertuples(index=False):
            got = market.get(int(r.t_epoch))
            if got is None:
                missing += 1
                rows.append((r.decision_id, r.coin, None, None, None, None, None))
                continue
            active, by_buyers, by_buys5 = got
            prefix = r.coin[:12]
            rank_b, mine = rank_in(by_buyers, prefix, 1)
            rank_5, _ = rank_in(by_buys5, prefix, 3)
            # copies: same name or ticker, launched in the 6 h before the moment, not the coin itself
            copies = set()
            for key in ("n:" + name_key(r.coin_name), "s:" + name_key(r.coin_ticker)):
                if key in keys and len(key) > 2:
                    created, mints = keys[key]
                    lo = bisect.bisect_left(created, r.t_epoch - SIBLING_WINDOW_S)
                    hi = bisect.bisect_left(created, r.t_epoch)
                    copies.update(m for m in mints[lo:hi] if m != r.coin)
            my_buyers = mine[1] if mine else -1
            copy_prefixes = {m[:12] for m in copies}
            hotter = int(any(p in copy_prefixes and b > my_buyers for p, b, _, _ in by_buyers))
            rows.append((r.decision_id, r.coin, rank_b, rank_5, active, len(copies), hotter))
        out = pd.DataFrame(rows, columns=["decision_id", "coin", "mkt_rank_buyers_30s", "mkt_rank_buys_5s",
                                          "mkt_active_coins_30s", "sib_copies_6h", "sib_hotter_copy"])
        path = os.path.join(DATA_DIR, "final", f"{name}_market.csv")
        out.to_csv(path, index=False)
        print(f"{name}: {len(out):,} rows -> {path}" + (f" ({missing:,} rows without market ranks)" if missing else ""), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    ap.add_argument("--wallet", action="append")
    ap.add_argument("--max-chunks", type=int, default=0, help="fetch: stop after this many chunks (to measure the cost)")
    ap.add_argument("--show-sql", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    fetch(a) if a.step == "fetch" else build(a)


if __name__ == "__main__":
    main()
