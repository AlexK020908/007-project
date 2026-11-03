"""F11 `bundles` and F12 `fresh`: who funded a coin's launch buyers, and how new its recent buyers are
(sql/launch_wallets.sql), for every human wallet's rows in time order, 2000 per query (about 2 credits
each). `--sample` limits it to SAMPLE_DAYS, two days a week.

- bundles: launch_buyers, bundle_shared_max (most launch buyers funded by one wallet in the hour before),
  bundled_buyers (launch buyers sharing a funder), funded_by_creator, bundled_share;
- fresh: recent_buyers (in the 30 s before), fresh_buyers (first pump.fun trade in the 24 h before),
  fresh_share.

    python -m collect.candidates.launch_wallets fetch [--max-batches 1] [--sample]
    python -m collect.candidates.launch_wallets build
"""
import argparse, glob, os
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

from project_paths import DATA_DIR, ENV_FILE
from collect.run import Runner, day, load_env, render, ts
from .coin_trades import all_rows
from .common import config, humans, write

OUT = os.path.join(DATA_DIR, "dune", "launch_wallets")
BATCH = 2000
LOOKBACK_DAYS = 7
# two days a week, Monday-to-Sunday weeks of the window, so every week (and so every held-out week) has some
SAMPLE_DAYS = ["2026-08-26", "2026-08-29", "2026-09-02", "2026-09-05", "2026-09-09", "2026-09-12", "2026-09-16",
               "2026-09-19", "2026-09-23", "2026-09-26", "2026-09-30", "2026-10-03", "2026-10-07", "2026-10-10",
               "2026-10-14", "2026-10-17"]


def sampled(sample=False):
    df = all_rows()
    if not sample:
        return df
    days = pd.to_datetime(df["t_epoch"], unit="s", utc=True).dt.strftime("%Y-%m-%d")
    return df[days.isin(SAMPLE_DAYS)].reset_index(drop=True)


def batch_sql(b):
    t0, t1 = int(b["t_epoch"].min()), int(b["t_epoch"].max())
    when = lambda e: datetime.fromtimestamp(e, timezone.utc).replace(tzinfo=None)
    scan0, scan1 = when(t0 - 86400 - 3600), when(t1)          # coins launched up to a day before, and their trades
    fscan0 = when(t0 - 86400 - 2 * 3600)                     # transfers in the hour before those launches
    lscan0 = when(t0 - LOOKBACK_DAYS * 86400)                # buyers' earlier trades
    pairs = ", ".join(f"({i}, '{c}', {t})" for i, c, t in zip(b["id"], b["coin"], b["t_epoch"]))
    return render("launch_wallets.sql", {
        "PAIRS": pairs, "SCAN0": ts(scan0), "SCAN1": ts(scan1), "DATE0": day(scan0), "DATE1": day(scan1),
        "FSCAN0": ts(fscan0), "FSCAN1": ts(scan1), "FDATE0": day(fscan0), "FDATE1": day(scan1),
        "LSCAN0": ts(lscan0), "LDATE0": day(lscan0)})


def fetch(max_batches, sample=False):
    df = sampled(sample)
    batches = [df.iloc[i:i + BATCH] for i in range(0, len(df), BATCH)]
    print(f"{len(df):,} rows in {len(batches)} batches", flush=True)
    runner = Runner(config(), load_env(ENV_FILE), argparse.Namespace(show_sql=False, force=False))
    for k, b in enumerate(batches):
        if max_batches and k >= max_batches:
            break
        span = tuple(datetime.fromtimestamp(int(x), timezone.utc).strftime("%Y-%m-%d %H:%M") for x in (b["t_epoch"].min(), b["t_epoch"].max()))
        runner.query(f"launch wallets {k + 1}/{len(batches)} ({span[0]} to {span[1]})", batch_sql(b),
                     os.path.join(OUT, f"lw_{int(b['id'].iloc[0])}_{int(b['t_epoch'].iloc[0])}.csv"), span=span)


def build():
    df = all_rows()
    got = pd.concat([pd.read_csv(p) for p in glob.glob(os.path.join(OUT, "lw_*.csv"))], ignore_index=True)
    got = got.drop_duplicates("id")  # a row fetched by both a sample run and a full run
    df = df.merge(got, on="id", how="left")
    seen = df["seen"] == 1
    for c in ["launch_buyers", "bundle_shared_max", "bundled_buyers", "funded_by_creator", "recent_buyers", "fresh_buyers"]:
        df[c] = df[c].where(seen)
    df["bundled_share"] = df["bundled_buyers"] / df["launch_buyers"].replace(0, np.nan)
    df["fresh_share"] = df["fresh_buyers"] / df["recent_buyers"].replace(0, np.nan)
    for name in humans():
        part = df[df["wallet"] == name].sort_values("id")
        write(name, "bundles", part, ["launch_buyers", "bundle_shared_max", "bundled_buyers", "funded_by_creator", "bundled_share"])
        write(name, "fresh", part, ["recent_buyers", "fresh_buyers", "fresh_share"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    ap.add_argument("--max-batches", type=int, default=0)
    ap.add_argument("--sample", action="store_true", help="only the rows of SAMPLE_DAYS")
    a = ap.parse_args()
    fetch(a.max_batches, a.sample) if a.step == "fetch" else build()


if __name__ == "__main__":
    main()
