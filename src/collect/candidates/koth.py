"""F17 `koth`: where a coin stood on pump.fun's "King of the hill" board (the curve coins closest to
graduating, shown on the front page) at the moment, from sql/koth.sql in chunks of moments, like the
market ranks (collect.market_rank).

Columns: koth_rank (1 = king; TOP + 1 when not among the top TOP curve coins above MIN_MCAP SOL),
koth_is_king, koth_hot_coins (curve coins above MIN_MCAP SOL then).

    python -m collect.candidates.koth fetch [--max-chunks 1]
    python -m collect.candidates.koth build
"""
import argparse, glob, os
from datetime import datetime, timezone

import pandas as pd

from project_paths import DATA_DIR, ENV_FILE
from collect.market_rank import chunks, moments_of
from collect.run import Runner, day, load_env, render, ts
from .common import config, humans, rows, write

OUT = os.path.join(DATA_DIR, "dune", "koth")
TOP, MIN_MCAP = 20, 25
WSOL = "So11111111111111111111111111111111111111112"
COLUMNS = ["koth_rank", "koth_is_king", "koth_hot_coins"]


def chunk_sql(chunk):
    first = datetime.fromtimestamp(chunk[0] - 11 * 60, timezone.utc).replace(tzinfo=None)
    last = datetime.fromtimestamp(chunk[-1], timezone.utc).replace(tzinfo=None)
    return render("koth.sql", {"MOMENTS": ", ".join(f"({e})" for e in chunk), "TOP": TOP, "MIN_MCAP": MIN_MCAP, "WSOL": WSOL,
                               "SCAN0": ts(first), "SCAN1": ts(last), "DATE0": day(first), "DATE1": day(last)})


def fetch(max_chunks):
    todo = chunks(moments_of(humans()))
    runner = Runner(config(), load_env(ENV_FILE), argparse.Namespace(show_sql=False, force=False))
    for i, chunk in enumerate(todo):
        if max_chunks and i >= max_chunks:
            break
        span = tuple(datetime.fromtimestamp(x, timezone.utc).strftime("%Y-%m-%d %H:%M") for x in (chunk[0], chunk[-1]))
        runner.query(f"koth {i + 1}/{len(todo)} ({len(chunk)} moments)", chunk_sql(chunk),
                     os.path.join(OUT, f"koth_{chunk[0]}_{chunk[-1]}.csv"), span=span)


def build():
    board = {}
    for path in glob.glob(os.path.join(OUT, "koth_*.csv")):
        for r in pd.read_csv(path).itertuples(index=False):
            top = [item.split(":") for item in str(r.top_by_mcap or "").split()]
            board[int(r.t_epoch)] = (int(r.hot_coins), {p: k + 1 for k, (p, _) in enumerate(top)})
    for name in humans():
        df = rows(name)
        got = [board.get(int(t)) for t in df["t_epoch"]]
        df["koth_rank"] = [(b[1].get(c[:12], TOP + 1) if b else TOP + 1) for b, c in zip(got, df["coin"])]
        df["koth_is_king"] = (df["koth_rank"] == 1).astype(int)
        df["koth_hot_coins"] = [b[0] if b else 0 for b in got]
        write(name, "koth", df, COLUMNS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    ap.add_argument("--max-chunks", type=int, default=0)
    a = ap.parse_args()
    fetch(a.max_chunks) if a.step == "fetch" else build()


if __name__ == "__main__":
    main()
