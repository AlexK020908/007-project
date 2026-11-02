"""Rank a roster of wallets by what they made on pump.fun and PumpSwap over the study's window,
from Dune: SOL spent and received, net SOL, new coins bought, weeks active, how long after launch
they buy, their usual first buy. For picking wallets to study.

    python -m study.fomo_rank [--roster data/fomo_roster.csv] [--start 2026-08-24] [--end 2026-10-21]
"""
import argparse, csv, os
from collect.dune import Dune

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
WSOL = "So11111111111111111111111111111111111111112"


def key():
    env = ENV_FILE
    return next(l.split("=", 1)[1].strip().strip('"') for l in open(env, encoding="utf-8") if l.startswith("DUNE_API_KEY="))


def sql(roster, start, end, projects):
    values = ",\n    ".join(f"('{h}', '{w}')" for h, w in roster)
    month0, month1 = start[:7] + "-01", end[:7] + "-01"
    project_filter = "" if projects == "all" else "and x.project in ('pumpdotfun', 'pumpswap')"
    return f"""
with roster(handle, wallet) as (values
    {values}
),
t as (
  select r.handle, x.trader_id as wallet, x.block_time as ts,
         x.token_bought_mint_address as bought, x.token_sold_mint_address as sold,
         x.token_bought_amount as bought_amount, x.token_sold_amount as sold_amount, x.project
  from dex_solana.trades x
  join roster r on r.wallet = x.trader_id
  where x.block_month >= date '{month0}' and x.block_month <= date '{month1}'
    and x.block_date >= date '{start}' and x.block_date < date '{end}'
    and x.block_time >= timestamp '{start} 00:00:00' and x.block_time < timestamp '{end} 00:00:00'
    {project_filter}
    and (x.token_bought_mint_address = '{WSOL}' or x.token_sold_mint_address = '{WSOL}')
),
buys as (
  select handle, wallet, bought as mint, min(ts) as first_buy, sum(sold_amount) as sol_in
  from t where sold = '{WSOL}' group by 1, 2, 3
),
created as (
  select mint, min(evt_block_time) as created_at
  from pumpdotfun_solana.pump_evt_createevent
  where evt_block_date >= date '{start}' - interval '7' day and evt_block_date < date '{end}'
  group by mint
),
per_coin as (
  select b.handle, b.wallet, b.mint, b.first_buy, b.sol_in,
         date_diff('second', c.created_at, b.first_buy) as age_s
  from buys b left join created c on c.mint = b.mint
),
agg as (
  select handle, wallet,
         count(*) as coins,
         count(distinct date_trunc('week', first_buy)) as weeks_active,
         count_if(age_s is not null) as new_coins,
         approx_percentile(age_s, 0.5) as med_age_s,
         approx_percentile(sol_in, 0.5) as med_first_buy_sol
  from per_coin group by 1, 2
),
flows as (
  select handle, wallet,
         sum(if(sold = '{WSOL}', sold_amount, 0)) as sol_spent,
         sum(if(bought = '{WSOL}', bought_amount, 0)) as sol_received,
         count(*) as trades,
         count_if(bought = '{WSOL}') as sells
  from t group by 1, 2
)
select a.handle, a.wallet, a.coins, a.new_coins, a.weeks_active, a.med_age_s,
       round(a.med_first_buy_sol, 2) as med_first_buy_sol,
       round(f.sol_spent, 0) as sol_spent, round(f.sol_received, 0) as sol_received,
       round(f.sol_received - f.sol_spent, 0) as net_sol,
       round((f.sol_received - f.sol_spent) / nullif(f.sol_spent, 0) * 100, 0) as net_pct,
       f.trades, f.sells
from agg a join flows f on f.wallet = a.wallet
order by net_sol desc"""


def run(roster_path, start, end, projects):
    with open(roster_path, newline="", encoding="utf-8") as f:
        roster = [(r["handle"], r["wallet"]) for r in csv.DictReader(f) if r["wallet"]]
    out = os.path.join(DATA_DIR, f"fomo_rank_{projects}_{start}_{end}.csv")
    d = Dune(key(), performance="medium")
    d.run_to_csv(sql(roster, start, end, projects), out)
    with open(out, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"{len(rows)} of {len(roster)} wallets traded pump.fun or PumpSwap between {start} and {end} -> {out}\n")
    print(f"{'handle':24} {'coins':>5} {'new':>5} {'wks':>3} {'age_s':>6} {'1st SOL':>7} {'spent':>7} {'recvd':>7} {'net':>7} {'net%':>5} {'trades':>6}")
    for r in rows:
        print(f"{r['handle'][:24]:24} {r['coins']:>5} {r['new_coins']:>5} {r['weeks_active']:>3} {r['med_age_s'] or '':>6} {r['med_first_buy_sol']:>7} "
              f"{r['sol_spent']:>7} {r['sol_received']:>7} {r['net_sol']:>7} {r['net_pct'] or '':>5} {r['trades']:>6}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--roster", default=os.path.join(DATA_DIR, "fomo_roster.csv"))
    ap.add_argument("--start", default="2026-08-24")
    ap.add_argument("--end", default="2026-10-21")
    ap.add_argument("--projects", default="pump", choices=["pump", "all"], help="pump: pump.fun and PumpSwap only; all: every exchange Dune knows")
    a = ap.parse_args()
    run(a.roster, a.start, a.end, a.projects)
