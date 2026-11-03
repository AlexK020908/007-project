"""F13 `dev_sold`, F14 `snipers_left`, F16 `price_path`: from each row coin's own trades before the moment.

fetch (Dune, sql/candidate_rows.sql): every human wallet's rows, in time order, 2000 per query, under
the [dune] credit caps; each query reads pump.fun's log only for its rows' coins and time span.

build (local), one side file per set:
- dev_sold: dev_sold_any, dev_sold_share (of what the creator bought), dev_sells, dev_secs_since_sell;
- snipers_left: snipers, snipers_left_share (of what they bought), snipers_supply_share (of 1 billion);
- price_path: ret_1m, ret_5m, drawdown_5m (from the 5-minute high), secs_since_high_5m, range_5m,
  trades_5m, buy_share_5m.

The dev and sniper columns need the coin's whole history, so they are left empty when the coin was
launched more than LOOKBACK_DAYS before its batch; the price path is left empty once a coin trades on
PumpSwap (the log covers the curve only).

    python -m collect.candidates.coin_trades fetch [--max-batches 1]
    python -m collect.candidates.coin_trades build
"""
import argparse, glob, os
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from project_paths import DATA_DIR, ENV_FILE
from collect.run import Runner, day, load_env, render, ts
from .common import config, epochs, humans, rows, write

OUT = os.path.join(DATA_DIR, "dune", "candidate_rows")
BATCH = 2000
LOOKBACK_DAYS = 3


def all_rows():
    """Every human wallet's rows with a global id (wallet number * 10^7 + row number), in time order."""
    parts = []
    for i, name in enumerate(humans()):
        df = rows(name, ["coin_created_at", "tape_on_amm"])
        df["wallet"] = name
        df["id"] = i * 10**7 + np.arange(len(df))
        df["created_epoch"] = epochs(df["coin_created_at"].fillna("1970-01-01 00:00:00.000 UTC"))
        parts.append(df)
    return pd.concat(parts, ignore_index=True).sort_values(["t_epoch", "id"]).reset_index(drop=True)


def batch_sql(b):
    t0, t1 = int(b["t_epoch"].min()), int(b["t_epoch"].max())
    created = b["created_epoch"]
    oldest = int(created[created > 0].min()) if (created > 0).any() else t0
    scan0 = max(oldest, t0 - LOOKBACK_DAYS * 86400) - 1
    start = datetime.fromtimestamp(scan0, timezone.utc).replace(tzinfo=None)
    end = datetime.fromtimestamp(t1, timezone.utc).replace(tzinfo=None)
    pairs = ", ".join(f"({i}, '{c}', {t})" for i, c, t in zip(b["id"], b["coin"], b["t_epoch"]))
    return render("candidate_rows.sql", {"PAIRS": pairs, "SCAN0": ts(start), "SCAN1": ts(end),
                                         "DATE0": day(start), "DATE1": day(end)}), scan0


def fetch(max_batches):
    df = all_rows()
    batches = [df.iloc[i:i + BATCH] for i in range(0, len(df), BATCH)]
    print(f"{len(df):,} rows of {len(humans())} human wallets in {len(batches)} batches", flush=True)
    runner = Runner(config(), load_env(ENV_FILE), argparse.Namespace(show_sql=False, force=False))
    for k, b in enumerate(batches):
        if max_batches and k >= max_batches:
            break
        sql, _ = batch_sql(b)
        path = os.path.join(OUT, f"rows_{int(b['id'].iloc[0])}_{int(b['t_epoch'].iloc[0])}.csv")
        span = tuple(datetime.fromtimestamp(int(x), timezone.utc).strftime("%Y-%m-%d %H:%M") for x in (b["t_epoch"].min(), b["t_epoch"].max()))
        runner.query(f"candidate rows {k + 1}/{len(batches)} ({span[0]} to {span[1]})", sql, path, span=span)


def build():
    df = all_rows()
    got = pd.concat([pd.read_csv(p) for p in glob.glob(os.path.join(OUT, "rows_*.csv"))], ignore_index=True)
    df = df.merge(got, on="id", how="left")
    # the batch's scan start, to tell whether a coin's whole history was read
    scan0 = {}
    for i in range(0, len(df), BATCH):
        b = df.iloc[i:i + BATCH]
        scan0.update(dict.fromkeys(b["id"], batch_sql(b)[1]))
    full = (df["created_epoch"] > 0) & (df["created_epoch"] > df["id"].map(scan0))
    t = df["t_epoch"].astype(float)
    # F13 dev sold
    df["dev_sells"] = df["dev_sells"].where(full)
    df["dev_sold_any"] = (df["dev_sells"] > 0).astype(float).where(full)
    df["dev_sold_share"] = (df["dev_sold_tok"] / df["dev_bought_tok"].replace(0, np.nan)).clip(upper=1).where(full)
    df["dev_secs_since_sell"] = (t - df["dev_last_sell"]).where(full)
    # F14 snipers still holding
    df["snipers_left_share"] = (1 - df["sniper_sold_tok"] / df["sniper_bought_tok"].replace(0, np.nan)).clip(lower=0).where(full)
    df["snipers_supply_share"] = ((df["sniper_bought_tok"] - df["sniper_sold_tok"]).clip(lower=0) / 1e9).where(full)
    df["snipers"] = df["snipers"].where(full)
    # F16 price path, on the curve only
    curve = df["tape_on_amm"].fillna(0) == 0
    df["ret_1m"] = (df["p_now"] / df["p_60"] - 1).where(curve)
    df["ret_5m"] = (df["p_now"] / df["p_300"] - 1).where(curve)
    df["drawdown_5m"] = (df["p_now"] / df["p_max_5m"] - 1).where(curve)
    df["secs_since_high_5m"] = (t - df["t_max_5m"]).where(curve)
    df["range_5m"] = (df["p_max_5m"] / df["p_min_5m"] - 1).where(curve)
    df["trades_5m"] = df["trades_5m"].where(curve)
    df["buy_share_5m"] = (df["buys_5m"] / df["trades_5m"].replace(0, np.nan)).where(curve)
    sets = {"dev_sold": ["dev_sold_any", "dev_sold_share", "dev_sells", "dev_secs_since_sell"],
            "snipers_left": ["snipers", "snipers_left_share", "snipers_supply_share"],
            "price_path": ["ret_1m", "ret_5m", "drawdown_5m", "secs_since_high_5m", "range_5m", "trades_5m", "buy_share_5m"]}
    for name in humans():
        part = df[df["wallet"] == name].sort_values("id")
        for set_name, cols in sets.items():
            write(name, set_name, part, cols)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    ap.add_argument("--max-batches", type=int, default=0)
    a = ap.parse_args()
    fetch(a.max_batches) if a.step == "fetch" else build()


if __name__ == "__main__":
    main()
