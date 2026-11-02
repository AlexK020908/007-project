-- Who the wallet copies. Every buy worth MIN_SOL or more by another wallet in [C0, C1), on any pump.fun
-- coin, on its bonding curve or on PumpSwap, whatever it is priced in, and whether this wallet bought
-- the same coin within FOLLOW_SLOTS slots after it (0 = same block only).
--
-- Curve buys come from pump.fun's own trade log, which has the real token and amount for every coin
-- (Dune's general trade list mislabels coins priced in other tokens). PumpSwap buys come from Dune's
-- trade list. Amounts in other tokens are turned into SOL at that hour's median price against SOL.
--
-- One row per hour for each wallet it followed at least once, plus totals per hour for all big buys,
-- by size and by where the buy happened. A wallet followed far more often than big buys in general
-- means a list; a follow rate that rises with size, the same for everyone, means it reacts to size.
with
launches as (
  select distinct account_mint as mint
  from (
    select account_mint from pumpdotfun_solana.pump_call_create_v2
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{C1}}
    union all
    select account_mint from pumpdotfun_solana.pump_call_create
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{C1}}
  )
),

-- Curve buys, from pump.fun's log. SOL appears there as the system program.
curve_raw as (
  select mint as coin, user as trader, evt_block_time as ts, evt_block_slot as slot,
         evt_block_slot * 100000 + evt_tx_index as ord,
         if(quote_mint is null or quote_mint in ('{{SYSTEM}}', '{{WSOL}}'), '{{WSOL}}', quote_mint) as quote,
         coalesce(nullif(cast(quote_amount as double), 0), cast(sol_amount as double)) as quote_raw
  from pumpdotfun_solana.pump_evt_tradeevent
  where is_buy
    and evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{C0}} and evt_block_time < {{SCAN1}}
),
quote_decimals as (
  select token_mint_address as mint, max(decimals) as decimals
  from tokens_solana.fungible
  where token_mint_address in (select distinct quote from curve_raw where quote <> '{{WSOL}}')
  group by 1
),
curve as (
  select c.coin, c.trader, c.ts, c.slot, c.ord, c.quote, 'curve' as venue,
         c.quote_raw / power(10, if(c.quote = '{{WSOL}}', 9, coalesce(d.decimals, 6))) as amount
  from curve_raw c
  left join quote_decimals d on d.mint = c.quote
),

-- PumpSwap buys of pump.fun coins, from Dune's trade list (amounts already in whole tokens).
amm as (
  select x.token_bought_mint_address as coin, x.trader_id as trader, x.block_time as ts, x.block_slot as slot,
         x.block_slot * 100000 + x.tx_index as ord, x.token_sold_mint_address as quote, 'pumpswap' as venue,
         x.token_sold_amount as amount
  from dex_solana.trades x
  join launches l on l.mint = x.token_bought_mint_address
  where x.project in ({{AMM_PROJECTS}})
    and x.block_month >= {{MONTH0}} and x.block_month <= {{MONTH1}}
    and x.block_date >= {{DATE0}} and x.block_date <= {{DATE1}}
    and x.block_time >= {{C0}} and x.block_time < {{SCAN1}}
    and x.token_bought_amount > 0 and x.token_sold_amount > 0
),
buys_raw as (
  select * from curve
  union all
  select * from amm
),

-- What each token other than SOL was worth in SOL, hour by hour.
rates as (
  select date_trunc('hour', block_time) as hour,
         if(token_sold_mint_address = '{{WSOL}}', token_bought_mint_address, token_sold_mint_address) as mint,
         approx_percentile(if(token_sold_mint_address = '{{WSOL}}', token_sold_amount / token_bought_amount,
                              token_bought_amount / token_sold_amount), 0.5) as sol_per_unit
  from dex_solana.trades
  where block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{C0}} and block_time < {{SCAN1}}
    and token_bought_amount > 0 and token_sold_amount > 0
    and (
      (token_sold_mint_address = '{{WSOL}}'
       and token_bought_mint_address in (select distinct quote from buys_raw where quote <> '{{WSOL}}'))
      or (token_bought_mint_address = '{{WSOL}}'
       and token_sold_mint_address in (select distinct quote from buys_raw where quote <> '{{WSOL}}'))
    )
  group by 1, 2
),
buys as (
  select b.coin, b.trader, b.ts, b.slot, b.ord, b.venue,
         if(b.quote = '{{WSOL}}', 'SOL', 'other token') as priced_in,
         if(b.quote = '{{WSOL}}', b.amount, b.amount * r.sol_per_unit) as sol
  from buys_raw b
  left join rates r on r.mint = b.quote and r.hour = date_trunc('hour', b.ts)
),

mine as (
  select coin, slot, ord from buys where trader = '{{WALLET}}'
),
big as (
  select * from buys
  where trader <> '{{WALLET}}' and sol >= {{MIN_SOL}} and ts >= {{C0}} and ts < {{C1}}
),
followed as (
  select b.trader, b.coin, b.ord, b.slot, b.sol, b.venue, b.priced_in, date_trunc('{{BUCKET}}', b.ts) as hour,
         min(m.ord) as follow_ord
  from big b
  left join mine m
    on m.coin = b.coin
   and m.ord > b.ord
   and m.slot <= b.slot + {{FOLLOW_SLOTS}}
  group by b.trader, b.coin, b.ord, b.slot, b.sol, b.venue, b.priced_in, date_trunc('{{BUCKET}}', b.ts)
),
measured as (
  select *,
         follow_ord / 100000 - slot as slots_after,
         if(follow_ord / 100000 = slot, follow_ord - ord) as places_after,
         case when sol < 1 then '(size 0.5-1 SOL)' when sol < 2 then '(size 1-2 SOL)'
              when sol < 5 then '(size 2-5 SOL)' else '(size 5+ SOL)' end as size_group,
         '(where ' || venue || ', priced in ' || priced_in || ')' as venue_group,
         -- Per-wallet rows only for wallets it followed at least once in the window.
         if(max(if(follow_ord is not null, 1, 0)) over (partition by trader) = 1, trader) as leader
  from followed
),
-- One pass: per leader, per size, per venue and in total, each per hour.
summary as (
  select
    hour,
    case
      when grouping(leader) = 0 then leader
      when grouping(size_group) = 0 then size_group
      when grouping(venue_group) = 0 then venue_group
      else '(all big buys)'
    end as leader,
    grouping(leader) = 0 and leader is null as unnamed,
    count(*) as big_buys,
    count(follow_ord) as followed,
    sum(sol) as sol,
    sum(slots_after) as slots_after_sum,
    count(places_after) as same_block_follows,
    sum(places_after) as places_after_sum
  from measured
  group by grouping sets ((hour, leader), (hour, size_group), (hour, venue_group), (hour))
)
select cast(to_unixtime(hour) as bigint) as hour, leader, big_buys, followed, sol, slots_after_sum,
       same_block_follows, places_after_sum
from summary
where not unnamed
order by 1, 4 desc
