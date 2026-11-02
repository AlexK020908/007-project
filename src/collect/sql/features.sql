-- Step 2 of 2: each row's coin described at the row's moment, and what the coin did in the hour
-- after. PAIRS lists the rows from step 1: an id, the coin, the buy's position on chain (t_ord),
-- its time, and the coin's launch block and creator.
--
-- after_* columns happen after the moment. They describe the outcome and must never be used to
-- predict the decision.
with
pairs (id, coin, t_ord, t_epoch, created_slot, creator) as (
  values {{PAIRS}}
),
p as (
  select id, coin, t_ord, from_unixtime(t_epoch) as t_ts, created_slot, creator from pairs
),
coins as (
  select distinct coin from pairs
),
known (name, addr) as (
  values {{KNOWN}}
),

raw as (
  select block_time as ts, block_slot as slot, tx_index, tx_id, trader_id as trader, project,
         token_bought_mint_address as bought, token_sold_mint_address as sold,
         token_bought_amount as bought_amount, token_sold_amount as sold_amount
  from dex_solana.trades
  where project in ({{PROJECTS}})
    and block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{SCAN0}} and block_time < {{SCAN1}}
    and (token_bought_mint_address in (select coin from coins) or token_sold_mint_address in (select coin from coins))
),

-- Dune's trade list shows trades of coins priced in a token other than SOL as "0 SOL". pump.fun's
-- own log has the real token and amount, so those are filled in from it.
log_raw as (
  select evt_tx_id as tx_id, mint as coin, user as trader, is_buy, cast(token_amount as double) / 1e6 as tok,
         quote_mint, cast(quote_amount as double) as quote_raw
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{SCAN0}} and evt_block_time < {{SCAN1}}
    and mint in (select coin from coins)
    and quote_mint is not null and quote_mint not in ('{{WSOL}}', '11111111111111111111111111111111')
),
quote_decimals as (
  select token_mint_address as mint, max(decimals) as decimals
  from tokens_solana.fungible
  where token_mint_address in (select quote_mint from log_raw)
  group by 1
),
-- Coins that pump.fun's log shows priced in another token. On their curve, a trade Dune calls "SOL"
-- that no log entry matched (e.g. sent through a trading tool, so the trader differs) has the wrong
-- token, so its amount is left unknown rather than trusted.
coin_quotes as (
  select coin, max(quote_mint) as quote_mint from log_raw group by coin
),
log as (
  select g.tx_id, g.coin, g.trader, g.is_buy, g.tok, g.quote_mint,
         g.quote_raw / power(10, coalesce(d.decimals, 6)) as quote_amount
  from log_raw g
  left join quote_decimals d on d.mint = g.quote_mint
),

-- Trades of these coins, seen from the coin's side. side 1: someone bought it, -1: sold it.
-- tok: coins moved. q: what was paid or received, in the coin's quote (SOL for most coins).
-- ord: position on chain (slot, then place in block).
trades as (
  select coin, ts, slot, ord, trader, venue, side, tok, q, quote, q / tok as price
  from (
    select
      u.m as coin, r.ts, r.slot, r.slot * 100000 + r.tx_index as ord, r.trader,
      if(r.project in ({{AMM_PROJECTS}}), 'amm', 'curve') as venue,
      if(u.m = r.bought, 1, -1) as side,
      if(u.m = r.bought, r.bought_amount, r.sold_amount) as tok,
      case
        when g.quote_amount is not null then g.quote_amount
        when cq.coin is not null and if(u.m = r.bought, r.sold, r.bought) = '{{WSOL}}' then null
        else nullif(if(u.m = r.bought, r.sold_amount, r.bought_amount), 0)
      end as q,
      coalesce(g.quote_mint, if(cq.coin is not null and if(u.m = r.bought, r.sold, r.bought) = '{{WSOL}}',
                                cq.quote_mint, if(u.m = r.bought, r.sold, r.bought))) as quote
    from raw r
    cross join unnest(array[r.bought, r.sold]) as u (m)
    join coins c on c.coin = u.m
    left join coin_quotes cq on cq.coin = u.m
    left join log g
      on g.tx_id = r.tx_id and g.coin = u.m and g.trader = r.trader and g.is_buy = (u.m = r.bought)
     and abs(g.tok - if(u.m = r.bought, r.bought_amount, r.sold_amount)) <= 1e-6 * g.tok + 1
  )
  where tok > 0
),

-- Each row's coin trades from COIN_HOURS before the moment to an hour after.
joined as (
  select
    p.id, p.t_ts, p.t_ord, p.created_slot, p.creator,
    x.ts, x.ord, x.slot, x.trader, x.side, x.tok, x.q, x.price, x.venue, x.quote,
    date_diff('millisecond', x.ts, p.t_ts) / 1000.0 as ago,
    x.ord < p.t_ord as before,
    x.ord > p.t_ord as after
  from p
  join trades x
    on x.coin = p.coin
   and x.ts >= p.t_ts - interval '{{COIN_HOURS}}' hour
   and x.ts <= p.t_ts + interval '1' hour
),

-- Trading so far, the launch block and first seconds (in slots: a slot is 0.4 s), and the hour after.
per_row as (
  select
    id,
    count_if(before) as tape_trades,
    count_if(before and side = 1) as tape_buys,
    count_if(before and side = -1) as tape_sells,
    sum(if(before and side = 1, q, 0)) as tape_quote_in,
    sum(if(before and side = -1, q, 0)) as tape_quote_out,
    count(distinct if(before and side = 1, trader)) as tape_buyers,
    count(distinct if(before and side = -1, trader)) as tape_sellers,
    count(distinct if(before, trader)) as tape_traders,
    count_if(before and side = 1 and ago <= 5) as tape_buys_5s,
    count_if(before and side = 1 and ago <= 30) as tape_buys_30s,
    count_if(before and side = -1 and ago <= 30) as tape_sells_30s,
    sum(if(before and side = 1 and ago <= 5, q, 0)) as tape_quote_in_5s,
    sum(if(before and side = 1 and ago <= 30, q, 0)) as tape_quote_in_30s,
    sum(if(before and side = -1 and ago <= 30, q, 0)) as tape_quote_out_30s,
    count(distinct if(before and side = 1 and ago <= 30, trader)) as tape_buyers_30s,
    max(if(before and side = 1, q)) as tape_largest_buy,
    max_by(if(before and price is not null, price), if(before and price is not null, ord)) as tape_price,
    min_by(if(before and price is not null, price), if(before and price is not null, ord)) as tape_price_first,
    max(if(before, price)) as tape_price_max,
    max_by(if(before and ago >= 30 and price is not null, price),
           if(before and ago >= 30 and price is not null, ord)) as tape_price_30s_ago,
    max(if(before, ago)) as tape_secs_since_first_trade,
    min(if(before, ago)) as tape_secs_since_last_trade,
    sum(if(before and venue = 'curve', side * tok, 0)) as tape_curve_tokens_out,
    count_if(before and venue = 'amm') > 0 as tape_on_amm,
    max_by(if(before, quote), if(before, ord)) as coin_quote_mint,

    count(distinct if(before and side = 1 and slot = created_slot and trader <> creator, trader)) as launch_snipers,
    sum(if(before and side = 1 and slot = created_slot and trader <> creator, tok, 0)) / 1e9 as launch_sniper_share,
    sum(if(before and side = 1 and slot = created_slot and trader = creator, q, 0)) as launch_dev_buy,
    count_if(before and side = 1 and slot <= created_slot + 2) as launch_buys_1s,
    sum(if(before and side = 1 and slot <= created_slot + 2, q, 0)) as launch_quote_in_1s,
    count_if(before and side = 1 and slot <= created_slot + 12) as launch_buys_5s,
    sum(if(before and side = 1 and slot <= created_slot + 12, q, 0)) as launch_quote_in_5s,
    count(distinct if(before and side = 1 and slot <= created_slot + 12 and trader <> creator, trader)) as launch_buyers_5s,

    -- Who bought just before: the last buy before the moment, every buy in the same block before it,
    -- and the biggest buy in the 5 slots (2 s) before it. Copy bots land right behind such a buy.
    max(if(before and side = 1, ord)) as lead_prev_ord,
    max_by(if(before and side = 1, trader), if(before and side = 1, ord)) as lead_prev_wallet,
    max_by(if(before and side = 1, q), if(before and side = 1, ord)) as lead_prev_quote,
    count_if(before and side = 1 and slot = t_ord / 100000) as lead_same_block_buys,
    sum(if(before and side = 1 and slot = t_ord / 100000, q, 0)) as lead_same_block_quote,
    max_by(if(before and side = 1 and slot >= t_ord / 100000 - 5, trader),
           if(before and side = 1 and slot >= t_ord / 100000 - 5, q)) as lead_big_wallet,
    max(if(before and side = 1 and slot >= t_ord / 100000 - 5, q)) as lead_big_quote,
    max_by(if(before and side = 1 and slot >= t_ord / 100000 - 5, ord),
           if(before and side = 1 and slot >= t_ord / 100000 - 5, q)) as lead_big_ord,

    max(if(after and ts <= t_ts + interval '5' minute, price)) as after_max_price_5m,
    min(if(after and ts <= t_ts + interval '5' minute, price)) as after_min_price_5m,
    max_by(if(after and ts <= t_ts + interval '5' minute and price is not null, price),
           if(after and ts <= t_ts + interval '5' minute and price is not null, ord)) as after_price_5m,
    max(if(after, price)) as after_max_price_1h,
    max_by(if(after and price is not null, price), if(after and price is not null, ord)) as after_price_1h,
    count_if(after) as after_trades_1h,
    count_if(after and venue = 'amm') > 0 as after_on_amm_1h
  from joined
  group by id
),

-- Each trader's position in each row's coin before the moment.
per_trader as (
  select
    j.id, j.trader,
    arbitrary(j.t_ts) as t_ts,
    arbitrary(j.creator) as creator,
    sum(j.side * j.tok) as net,
    sum(if(j.ago >= 60, j.side * j.tok, 0)) as net_60s_ago,
    min(if(j.side = 1, j.ord)) as first_buy_ord,
    max(if(j.side = 1 and j.ago <= 30, j.ord)) as last_buy_ord_30s,
    max(if(j.side = 1, j.ts)) as last_buy_ts
  from joined j
  where j.before
  group by j.id, j.trader
),

-- Holders (from coins bought minus sold), who was in, and who bought just before.
per_row_holders as (
  select
    t.id,
    count_if(t.net > 1) as holders,
    sum(if(t.n <= 10 and t.net > 0, t.net, 0)) / 1e9 as holders_top10_share,
    greatest(max(t.net), 0) / 1e9 as holders_top1_share,
    coalesce(sum(if(t.trader = t.creator, t.net)), 0) / 1e9 as holders_creator_share,
    count_if(t.net_60s_ago > 1) as holders_60s_ago,
    coalesce(sum(if(t.trader = t.creator, t.net_60s_ago)), 0) / 1e9 as holders_creator_share_60s_ago,
    array_join(slice(array_agg(t.trader order by t.last_buy_ord_30s desc)
                     filter (where t.last_buy_ord_30s is not null), 1, 30), '|') as who_buyers_30s,
    array_join(slice(array_agg(t.trader order by t.first_buy_ord)
                     filter (where t.first_buy_ord is not null and t.trader <> t.creator), 1, 10), '|') as who_first_buyers,
    count(distinct if(t.first_buy_ord is not null and t.trader <> '{{WALLET}}', k.name)) as who_known_buyers,
    count(distinct if(t.last_buy_ord_30s is not null and t.trader <> '{{WALLET}}', k.name)) as who_known_buyers_30s,
    array_join(array_sort(array_agg(distinct k.name)
                          filter (where k.name is not null and t.first_buy_ord is not null and t.trader <> '{{WALLET}}')), '|') as who_known_names,
    date_diff('millisecond', max(if(k.name is not null and t.trader <> '{{WALLET}}', t.last_buy_ts)), arbitrary(t.t_ts)) / 1000.0 as who_secs_since_known_buy
  from (select *, row_number() over (partition by id order by net desc) as n from per_trader) t
  left join known k on k.addr = t.trader
  group by t.id
),

-- Bots waiting on the coin: pump.fun transactions naming it that failed before the moment.
-- Gate bots send buys that fail until a wallet they watch has bought. Dune doesn't decode every
-- transaction format, so this can undercount. Set waiters = false in wallets.toml to skip it.
failed_calls as (
  select f.block_slot as slot, f.block_time as ts, f.tx_signer as signer, f.tx_id, u.acct
  from solana.instruction_calls f
  cross join unnest(slice(f.account_arguments, 1, 6)) as u (acct)
  where {{WAITERS}}
    and f.executing_account = '{{PUMP_PROGRAM}}'
    and f.tx_success = false
    and f.tx_signer <> '{{WALLET}}'
    and f.is_inner = false
    and f.block_date >= {{DATE0}} and f.block_date <= {{T1_DATE}}
    and f.block_time >= {{SCAN0}} and f.block_time < {{T1}}
),
waiters as (
  select
    p.id,
    count(distinct w.tx_id) as waiters_failed_txs,
    count(distinct w.signer) as waiters_failed_wallets,
    count(distinct if(w.ts >= p.t_ts - interval '30' second, w.tx_id)) as waiters_failed_txs_30s,
    date_diff('millisecond', min(w.ts), p.t_ts) / 1000.0 as waiters_secs_since_first_fail
  from p
  join failed_calls w
    on w.acct = p.coin
   and w.slot < p.t_ord / 100000
   and w.ts >= p.t_ts - interval '{{COIN_HOURS}}' hour
  group by p.id, p.t_ts
)

select
  p.id,
  r.coin_quote_mint,
  coalesce(r.tape_trades, 0) as tape_trades,
  coalesce(r.tape_buys, 0) as tape_buys,
  coalesce(r.tape_sells, 0) as tape_sells,
  coalesce(r.tape_quote_in, 0) as tape_quote_in,
  coalesce(r.tape_quote_out, 0) as tape_quote_out,
  coalesce(r.tape_buyers, 0) as tape_buyers,
  coalesce(r.tape_sellers, 0) as tape_sellers,
  coalesce(r.tape_traders, 0) as tape_traders,
  coalesce(r.tape_buys_5s, 0) as tape_buys_5s,
  coalesce(r.tape_buys_30s, 0) as tape_buys_30s,
  coalesce(r.tape_sells_30s, 0) as tape_sells_30s,
  coalesce(r.tape_quote_in_5s, 0) as tape_quote_in_5s,
  coalesce(r.tape_quote_in_30s, 0) as tape_quote_in_30s,
  coalesce(r.tape_quote_out_30s, 0) as tape_quote_out_30s,
  coalesce(r.tape_buyers_30s, 0) as tape_buyers_30s,
  r.tape_largest_buy,
  r.tape_price,
  r.tape_price_first,
  r.tape_price_max,
  r.tape_price_30s_ago,
  r.tape_secs_since_first_trade,
  r.tape_secs_since_last_trade,
  coalesce(r.tape_curve_tokens_out, 0) as tape_curve_tokens_out,
  coalesce(r.tape_on_amm, false) as tape_on_amm,

  coalesce(h.holders, 0) as holders,
  coalesce(h.holders_top10_share, 0) as holders_top10_share,
  coalesce(h.holders_top1_share, 0) as holders_top1_share,
  coalesce(h.holders_creator_share, 0) as holders_creator_share,
  coalesce(h.holders_60s_ago, 0) as holders_60s_ago,
  coalesce(h.holders_creator_share_60s_ago, 0) as holders_creator_share_60s_ago,

  coalesce(r.launch_snipers, 0) as launch_snipers,
  coalesce(r.launch_sniper_share, 0) as launch_sniper_share,
  coalesce(r.launch_dev_buy, 0) as launch_dev_buy,
  coalesce(r.launch_buys_1s, 0) as launch_buys_1s,
  coalesce(r.launch_quote_in_1s, 0) as launch_quote_in_1s,
  coalesce(r.launch_buys_5s, 0) as launch_buys_5s,
  coalesce(r.launch_quote_in_5s, 0) as launch_quote_in_5s,
  coalesce(r.launch_buyers_5s, 0) as launch_buyers_5s,

  coalesce(h.who_known_buyers, 0) as who_known_buyers,
  coalesce(h.who_known_buyers_30s, 0) as who_known_buyers_30s,
  coalesce(h.who_known_names, '') as who_known_names,
  h.who_secs_since_known_buy,
  coalesce(h.who_buyers_30s, '') as who_buyers_30s,
  coalesce(h.who_first_buyers, '') as who_first_buyers,

  r.lead_prev_wallet,
  r.lead_prev_quote,
  p.t_ord / 100000 - r.lead_prev_ord / 100000 as lead_prev_slots_before,
  if(r.lead_prev_ord / 100000 = p.t_ord / 100000, p.t_ord - r.lead_prev_ord) as lead_prev_places_before,
  coalesce(r.lead_same_block_buys, 0) as lead_same_block_buys,
  coalesce(r.lead_same_block_quote, 0) as lead_same_block_quote,
  r.lead_big_wallet,
  r.lead_big_quote,
  p.t_ord / 100000 - r.lead_big_ord / 100000 as lead_big_slots_before,
  if(r.lead_big_ord / 100000 = p.t_ord / 100000, p.t_ord - r.lead_big_ord) as lead_big_places_before,

  coalesce(w.waiters_failed_txs, 0) as waiters_failed_txs,
  coalesce(w.waiters_failed_wallets, 0) as waiters_failed_wallets,
  coalesce(w.waiters_failed_txs_30s, 0) as waiters_failed_txs_30s,
  w.waiters_secs_since_first_fail,

  r.after_max_price_5m,
  r.after_min_price_5m,
  r.after_price_5m,
  r.after_max_price_1h,
  r.after_price_1h,
  coalesce(r.after_trades_1h, 0) as after_trades_1h,
  coalesce(r.after_on_amm_1h, false) as after_on_amm_1h
from p
left join per_row r on r.id = p.id
left join per_row_holders h on h.id = p.id
left join waiters w on w.id = p.id
order by p.id
