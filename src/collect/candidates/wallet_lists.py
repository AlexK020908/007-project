"""F4 `kol` and F15 `smart`: buyers from a list of wallets, found among the buyer addresses each row
already has (its last 30 recent buyers, its first 10 buyers, the last buy and the biggest buy just
before the moment). No new data is needed beyond the list.

- kol: the FOMO app's public roster of traders (data/fomo_roster.csv, 185 wallets);
- smart: the 500 most profitable pump.fun wallets of the two weeks before the study window
  (python -m collect.candidates.wallet_lists smart-list; one small Dune query), so no list looks ahead.

Columns, with <p> the set's name: <p>_buyers_30s, <p>_first_buyers, <p>_prev_buy, <p>_big_buy.

    python -m collect.candidates.wallet_lists smart-list
    python -m collect.candidates.wallet_lists build --set kol|smart
"""
import argparse, os

import numpy as np
import pandas as pd

from project_paths import DATA_DIR
from .common import config, humans, rows, write

LISTS = {"kol": os.path.join(DATA_DIR, "fomo_roster.csv"), "smart": os.path.join(DATA_DIR, "candidates", "smart_wallets.csv")}
SMART_SQL = """
-- The most profitable wallets on pump.fun's curve in the two weeks before the study window (SOL-priced
-- coins only): SOL received from sells minus SOL spent on buys, over wallets that traded 20+ coins.
select user as wallet,
       sum(if(is_buy, 0, cast(sol_amount as double))) / 1e9 - sum(if(is_buy, cast(sol_amount as double), 0)) / 1e9 as net_sol,
       count(distinct mint) as coins
from pumpdotfun_solana.pump_evt_tradeevent
where evt_block_date >= date '2026-08-10' and evt_block_date < date '2026-08-24'
  and (quote_mint is null or quote_mint in ('11111111111111111111111111111111', 'So11111111111111111111111111111111111111112'))
group by 1
having count(distinct mint) >= 20
order by net_sol desc
limit 500
"""


def smart_list():
    from collect.run import Runner, load_env
    from project_paths import ENV_FILE
    path = LISTS["smart"]
    args = argparse.Namespace(show_sql=False, force=False)
    Runner(config(), load_env(ENV_FILE), args).query("smart-list (2026-08-10 to 08-24)", SMART_SQL, path)
    df = pd.read_csv(path)
    print(f"{len(df)} wallets; net SOL from {df.net_sol.min():.0f} to {df.net_sol.max():.0f}; median coins {df.coins.median():.0f}")


def addresses(set_name):
    df = pd.read_csv(LISTS[set_name])
    return set(df["wallet"].astype(str))


def build(set_name):
    listed = addresses(set_name)
    p = set_name
    cols = [f"{p}_buyers_30s", f"{p}_first_buyers", f"{p}_prev_buy", f"{p}_big_buy"]
    for name in humans():
        own = next(w["address"] for w in config()["wallets"] if w["name"] == name)
        mine = listed - {own}
        df = rows(name, ["who_buyers_30s", "who_first_buyers", "lead_prev_wallet", "lead_big_wallet"])
        count = lambda s: s.fillna("").astype(str).map(lambda v: sum(a in mine for a in v.split("|") if a))
        df[cols[0]] = count(df["who_buyers_30s"])
        df[cols[1]] = count(df["who_first_buyers"])
        df[cols[2]] = df["lead_prev_wallet"].isin(mine).astype(int).where(df["lead_prev_wallet"].notna(), np.nan)
        df[cols[3]] = df["lead_big_wallet"].isin(mine).astype(int).where(df["lead_big_wallet"].notna(), np.nan)
        write(name, set_name, df, cols)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["smart-list", "build"])
    ap.add_argument("--set", choices=list(LISTS), default="kol")
    a = ap.parse_args()
    smart_list() if a.step == "smart-list" else build(a.set)


if __name__ == "__main__":
    main()
