-- Step 1 of 2 for one wallet: which rows there will be.
--
-- FIRSTS lists a batch of the wallet's first buys (worked out on this computer from its trades), each
-- with its own window: skipped coins are drawn from coins launched in the `window` seconds before the
-- buy, so they are about as young as the coin bought (a launch snipe is compared with other brand-new
-- launches). Coins still trading in the last ALIVE seconds are drawn in a fixed random order and the
-- first OVERSAMPLE kept; this computer then drops coins the wallet bought and keeps SKIPPED_PER_BUY.
-- Each row comes back with the coin's launch details.
with
firsts (coin, t_ord, t_epoch, window_s) as (
  values {{FIRSTS}}
),

launches as (
  select
    mint,
    min(created_at) as created_at,
    cast(date_trunc('minute', min(created_at)) as timestamp(3)) as created_minute,
    min_by(created_slot, created_at) as created_slot,
    min_by(creator, created_at) as creator,
    min_by(name, created_at) as name,
    min_by(symbol, created_at) as symbol,
    min_by(uri, created_at) as uri,
    min_by(mayhem, created_at) as mayhem,
    min_by(cashback, created_at) as cashback,
    min_by(create_kind, created_at) as create_kind
  from (
    select account_mint as mint, call_block_time as created_at, call_block_slot as created_slot,
           coalesce(nullif(creator, ''), account_user) as creator, name, symbol, uri,
           coalesce(is_mayhem_mode, false) as mayhem,
           cast(is_cashback_enabled as varchar) as cashback, 'v2' as create_kind
    from pumpdotfun_solana.pump_call_create_v2
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{C1}}
    union all
    select account_mint, call_block_time, call_block_slot,
           coalesce(nullif(creator, ''), account_user), name, symbol, uri, false, cast(null as varchar), 'v1'
    from pumpdotfun_solana.pump_call_create
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{C1}}
  )
  group by mint
),

firsts_t as (
  select coin, t_ord, from_unixtime(t_epoch) as t_ts, window_s from firsts
),

-- Launches in each buy's window, matched minute by minute so Dune can join them quickly.
-- Trade times carry a time zone and launch times don't; both are UTC, so it's dropped here.
first_minutes as (
  select f.coin, f.t_ord, f.t_ts, f.window_s, m as minute
  from firsts_t f
  cross join unnest(sequence(
    cast(date_trunc('minute', f.t_ts - f.window_s * interval '1' second) as timestamp(3)),
    cast(date_trunc('minute', f.t_ts) as timestamp(3)),
    interval '1' minute
  )) as u (m)
),
in_window as (
  select f.coin as decision_coin, l.mint as coin, f.t_ord, f.t_ts
  from first_minutes f
  join launches l
    on l.created_minute = f.minute
   and l.created_at < f.t_ts
   and l.created_at >= f.t_ts - f.window_s * interval '1' second
  where l.mint <> f.coin
),

-- Those with a trade in the ALIVE seconds before the moment.
recent as (
  select block_slot * 100000 + tx_index as ord, block_time as ts,
         token_bought_mint_address as bought, token_sold_mint_address as sold
  from dex_solana.trades
  where project in ({{PROJECTS}})
    and block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{SCAN0}} and block_time < {{C1}}
),
alive as (
  select distinct decision_coin, coin, t_ord, t_ts
  from (
    select c.*
    from in_window c
    join recent x on x.bought = c.coin and x.ord < c.t_ord and x.ts >= c.t_ts - interval '{{ALIVE}}' second
    union all
    select c.*
    from in_window c
    join recent x on x.sold = c.coin and x.ord < c.t_ord and x.ts >= c.t_ts - interval '{{ALIVE}}' second
  )
),
candidates as (
  select decision_coin, coin, t_ord, t_ts, rk
  from (
    select a.*,
           row_number() over (
             partition by a.decision_coin
             order by from_big_endian_64(xxhash64(to_utf8(a.coin || a.decision_coin || '{{SEED}}')))
           ) as rk
    from alive a
  )
  where rk <= {{OVERSAMPLE}}
),

chosen as (
  select coin as decision_coin, coin, t_ord, t_ts, 1 as label, 0 as rk
  from firsts_t
  union all
  select decision_coin, coin, t_ord, t_ts, 0, rk
  from candidates
)

select
  c.decision_coin as decision_id,
  c.label,
  c.coin,
  c.t_ts as t,
  c.t_ord,
  c.t_ord / 100000 as t_slot,
  c.t_ord % 100000 as t_place_in_block,
  c.rk as sample_rank,
  l.created_at as coin_created_at,
  l.created_slot as coin_created_slot,
  date_diff('millisecond', l.created_at, c.t_ts) / 1000.0 as coin_age_s,
  c.t_ord / 100000 - l.created_slot as coin_age_slots,
  l.creator as coin_creator,
  l.name as coin_name,
  l.symbol as coin_ticker,
  l.uri as coin_uri,
  l.mayhem as coin_mayhem,
  l.cashback as coin_cashback,
  l.create_kind as coin_create_kind
from chosen c
left join launches l on l.mint = c.coin
order by c.t_ord, c.decision_coin, c.label desc, c.rk
