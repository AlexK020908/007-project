"""F3 `calls`: public Telegram "call" channels that posted a coin's address before the moment.

Not run (the team chose not to; see docs/experiments.md, F3). Would need a Telegram account's API key (my.telegram.org -> API development tools) in .env as
TELEGRAM_API_ID and TELEGRAM_API_HASH, and a list of public channels, one username per line, in
data/candidates/call_channels.txt. The first run asks, in the terminal, for the phone number and the
login code Telegram sends; the session is saved next to the list (keep it private, like .env).

Message times are Telegram's own, so "before the moment" is exact. Columns: calls_channels (channels
that posted the coin before the moment), calls_msgs, calls_secs_since_first, calls_secs_since_last.

    pip install telethon==1.36.0
    python -m collect.candidates.calls fetch      # reads each channel's history over the study window
    python -m collect.candidates.calls build
"""
import argparse, os, re
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from project_paths import DATA_DIR, env_value
from .common import humans, rows, write

FOLDER = os.path.join(DATA_DIR, "candidates")
CHANNELS = os.path.join(FOLDER, "call_channels.txt")
SEEN = os.path.join(FOLDER, "calls.csv")
SESSION = os.path.join(FOLDER, "telegram")
WINDOW = (datetime(2026, 8, 23, tzinfo=timezone.utc), datetime(2026, 10, 22, tzinfo=timezone.utc))
ADDRESS = re.compile(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b")
COLUMNS = ["calls_channels", "calls_msgs", "calls_secs_since_first", "calls_secs_since_last"]


def fetch():
    from telethon.sync import TelegramClient
    api_id, api_hash = env_value("TELEGRAM_API_ID"), env_value("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        raise SystemExit("TELEGRAM_API_ID and TELEGRAM_API_HASH are not in .env (my.telegram.org -> API development tools)")
    if not os.path.exists(CHANNELS):
        raise SystemExit(f"no channel list: put one public channel username per line in {CHANNELS}")
    channels = [c.strip().lstrip("@") for c in open(CHANNELS, encoding="utf-8") if c.strip() and not c.startswith("#")]
    coins = set()
    for name in humans():
        coins |= set(rows(name)["coin"])
    out = []
    with TelegramClient(SESSION, int(api_id), api_hash) as client:
        for ch in channels:
            n = 0
            for msg in client.iter_messages(ch, offset_date=WINDOW[1]):
                if msg.date < WINDOW[0]:
                    break
                for mint in set(ADDRESS.findall(msg.message or "")) & coins:
                    out.append({"channel": ch, "t": int(msg.date.timestamp()), "coin": mint})
                    n += 1
            print(f"  {ch}: {n} calls of the study's coins", flush=True)
    pd.DataFrame(out, columns=["channel", "t", "coin"]).to_csv(SEEN, index=False)
    print(f"{len(out):,} calls -> {SEEN}")


def build():
    calls = pd.read_csv(SEEN)
    by_coin = {c: g.sort_values("t") for c, g in calls.groupby("coin")}
    for name in humans():
        df = rows(name)
        vals = []
        for coin, t in zip(df["coin"], df["t_epoch"]):
            g = by_coin.get(coin)
            g = g[g["t"] < t] if g is not None else None
            if g is None or g.empty:
                vals.append([0, 0, np.nan, np.nan])
            else:
                vals.append([g["channel"].nunique(), len(g), t - g["t"].iloc[0], t - g["t"].iloc[-1]])
        df[COLUMNS] = np.array(vals, dtype=float)
        write(name, "calls", df, COLUMNS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "build"])
    a = ap.parse_args()
    fetch() if a.step == "fetch" else build()


if __name__ == "__main__":
    main()
