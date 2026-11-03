-- Candidate columns for a batch of rows (F13 dev sold, F14 snipers still holding, F16 price path), each
-- from the row's coin's own trades in pump.fun's log, counting only trades in whole seconds before the
-- row's moment. PAIRS: an id, the coin, the moment (unix seconds). Prices come from the curve's reserves,
-- so they are right whatever the coin is priced in.
with
pairs (id, coin, t_epoch) as (
  values {{PAIRS}}
),
p as (
  select id, coin, from_unixtime(t_epoch) as t from pairs
),
coins as (
  select distinct coin from pairs
),
tr as (
  select mint as coin, user as trader, creator, is_buy, evt_block_time as ts, evt_block_slot as slot,
         evt_block_slot * 100000 + evt_tx_index as ord,
         cast(token_amount as double) / 1e6 as tok,
         cast(virtual_sol_reserves as double) / nullif(cast(virtual_token_reserves as double), 0) as price
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{SCAN0}} and evt_block_time < {{SCAN1}}
    and mint in (select coin from coins)
),
first_slot as (
  select coin, min(slot) as s0 from tr group by 1
),
-- launch-block buyers other than the creator
snipers as (
  select distinct tr.coin, tr.trader
  from tr join first_slot f on f.coin = tr.coin
  where tr.slot = f.s0 and tr.is_buy and tr.trader <> tr.creator
),
j as (
  select p.id, p.t, tr.coin, tr.trader, tr.creator, tr.is_buy, tr.ts, tr.ord, tr.tok, tr.price,
         if(s.trader is not null, 1, 0) as is_sniper
  from p
  join tr on tr.coin = p.coin and tr.ts < p.t
  left join snipers s on s.coin = tr.coin and s.trader = tr.trader
)
select
  id,
  sum(if(trader = creator and not is_buy, tok, 0)) as dev_sold_tok,
  sum(if(trader = creator and is_buy, tok, 0)) as dev_bought_tok,
  count_if(trader = creator and not is_buy) as dev_sells,
  to_unixtime(max(if(trader = creator and not is_buy, ts))) as dev_last_sell,
  count(distinct if(is_sniper = 1, trader)) as snipers,
  sum(if(is_sniper = 1 and is_buy, tok, 0)) as sniper_bought_tok,
  sum(if(is_sniper = 1 and not is_buy, tok, 0)) as sniper_sold_tok,
  max_by(price, ord) as p_now,
  max_by(price, if(ts < t - interval '60' second, ord)) as p_60,
  max_by(price, if(ts < t - interval '300' second, ord)) as p_300,
  max(if(ts >= t - interval '300' second, price)) as p_max_5m,
  min(if(ts >= t - interval '300' second, price)) as p_min_5m,
  to_unixtime(max_by(ts, if(ts >= t - interval '300' second, price))) as t_max_5m,
  count_if(ts >= t - interval '300' second) as trades_5m,
  count_if(ts >= t - interval '300' second and is_buy) as buys_5m,
  to_unixtime(max(ts)) as last_trade
from j
group by id
