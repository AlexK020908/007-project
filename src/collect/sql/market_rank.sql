-- How a coin compared with the whole pump.fun market at each moment. For every moment (unix seconds,
-- MOMENTS), every coin bought in the 30 whole seconds before it (the moment's own second left out, so a
-- buy at the moment, including the wallet's, is never counted) is measured: distinct buyers and buys
-- in those 30 s, and buys in the last 5 s. Only the top TOP coins per moment are returned, by buyers
-- and by recent buys, each as "coin prefix:buyers 30s:buys 30s:buys 5s", so a row's coin is ranked
-- against the market from these numbers alone.
--
-- Curve buys come from pump.fun's own log (it has the coin and the buyer for every quote token);
-- PumpSwap buys from Dune's trade list (a buy pays SOL for the coin).
with
moments (t_epoch) as (
  values {{MOMENTS}}
),
-- each moment's 30 preceding seconds, so trades join on the exact second instead of a time range
secs as (
  select m.t_epoch, s.k, from_unixtime(m.t_epoch - s.k) as sec
  from moments m
  cross join unnest(sequence(1, 30)) as s(k)
),
curve as (
  select mint as coin, user as trader, date_trunc('second', evt_block_time) as sec
  from pumpdotfun_solana.pump_evt_tradeevent
  where is_buy
    and evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{SCAN0}} and evt_block_time < {{SCAN1}}
),
amm as (
  select token_bought_mint_address as coin, trader_id as trader, date_trunc('second', block_time) as sec
  from dex_solana.trades
  where project in ({{AMM_PROJECTS}})
    and block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{SCAN0}} and block_time < {{SCAN1}}
    and token_sold_mint_address = '{{WSOL}}' and token_bought_mint_address <> '{{WSOL}}'
    and token_bought_amount > 0 and token_sold_amount > 0
),
buys as (
  select * from curve
  union all
  select * from amm
),
per_coin as (
  select s.t_epoch, b.coin,
         count(distinct b.trader) as buyers_30s,
         count(*) as buys_30s,
         count_if(s.k <= 5) as buys_5s
  from secs s
  join buys b on b.sec = s.sec
  group by 1, 2
)
select
  t_epoch,
  count(*) as active_coins_30s,
  array_join(slice(array_agg(substr(coin, 1, 12) || ':' || cast(buyers_30s as varchar) || ':' || cast(buys_30s as varchar)
                             || ':' || cast(buys_5s as varchar) order by buyers_30s desc, buys_30s desc), 1, {{TOP}}), ' ') as top_by_buyers_30s,
  array_join(slice(array_agg(substr(coin, 1, 12) || ':' || cast(buyers_30s as varchar) || ':' || cast(buys_30s as varchar)
                             || ':' || cast(buys_5s as varchar) order by buys_5s desc, buyers_30s desc), 1, {{TOP}}), ' ') as top_by_buys_5s
from per_coin
group by 1
order by 1
