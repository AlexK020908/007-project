-- pump.fun's "King of the hill" board at each moment: the curve coins (priced in SOL, not yet graduated)
-- with the highest market cap, each as of the last full minute before the moment (so nothing at or after
-- the moment counts), among coins traded in the 10 minutes before. MOMENTS: unix seconds. Returns the
-- top TOP coins per moment as "coin prefix:market cap in SOL", so a row's coin is ranked from these alone.
with
moments (t_epoch) as (
  values {{MOMENTS}}
),
m as (
  select t_epoch, floor(t_epoch / 60) - 1 as minute from moments
),
states as (
  select mint as coin,
         floor(to_unixtime(evt_block_time) / 60) as minute,
         max_by(cast(virtual_sol_reserves as double) / nullif(cast(virtual_token_reserves as double), 0) * 1e6,
                evt_block_slot * 100000 + evt_tx_index) as mcap,
         max_by(cast(real_token_reserves as double), evt_block_slot * 100000 + evt_tx_index) as left_tok
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{SCAN0}} and evt_block_time < {{SCAN1}}
    and (quote_mint is null or quote_mint in ('11111111111111111111111111111111', '{{WSOL}}'))
  group by 1, 2
),
hot as (
  select * from states where mcap >= {{MIN_MCAP}} and left_tok > 0
),
per as (
  select m.t_epoch, h.coin, max_by(h.mcap, h.minute) as mcap
  from m join hot h on h.minute between m.minute - 9 and m.minute
  group by 1, 2
)
select
  t_epoch,
  count(*) as hot_coins,
  array_join(slice(array_agg(substr(coin, 1, 12) || ':' || cast(round(mcap, 1) as varchar) order by mcap desc), 1, {{TOP}}), ' ')
    as top_by_mcap
from per
group by 1
order by 1
