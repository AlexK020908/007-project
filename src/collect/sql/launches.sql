-- Every pump.fun launch in [L0, L1), with the first time it reached each milestone, read from
-- pump.fun's own trade log up to SCAN1. Shared by every wallet: the creator's track record, metas
-- and vamps all come from it. Milestones are times, so each row can count only what had happened
-- before its moment. Times are Unix seconds, to keep the download small (Dune charges by the MB).
--
-- Price multiples come from the curve's virtual coin reserves, which start at 1,073,000,000 coins
-- for every coin, whatever it's priced in: the price is (start / reserves now)^2 times the start.
with
launches as (
  select
    mint,
    min(created_at) as created_at,
    min_by(creator, created_at) as creator,
    min_by(name, created_at) as name,
    min_by(symbol, created_at) as symbol,
    min_by(mayhem, created_at) as mayhem
  from (
    select account_mint as mint, call_block_time as created_at,
           coalesce(nullif(creator, ''), account_user) as creator, name, symbol,
           coalesce(is_mayhem_mode, false) as mayhem
    from pumpdotfun_solana.pump_call_create_v2
    where call_block_time >= {{L0}} and call_block_time < {{L1}}
    union all
    select account_mint, call_block_time, coalesce(nullif(creator, ''), account_user), name, symbol, false
    from pumpdotfun_solana.pump_call_create
    where call_block_time >= {{L0}} and call_block_time < {{L1}}
  )
  group by mint
),

curve as (
  select mint, evt_block_time as ts,
         cast(virtual_token_reserves as double) as vt,
         cast(real_token_reserves as double) as rt,
         quote_mint
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{L0}} and evt_block_time < {{SCAN1}}
)

select
  l.mint,
  cast(to_unixtime(l.created_at) as bigint) as created_at,
  l.creator,
  l.name,
  l.symbol,
  l.mayhem,
  coalesce(max_by(if(c.quote_mint = '11111111111111111111111111111111', '{{WSOL}}', c.quote_mint), c.ts), '') as quote_mint,
  cast(to_unixtime(min(c.ts)) as bigint) as first_trade_at,
  cast(to_unixtime(min(if(c.vt <= 1.073e15 / sqrt(2), c.ts))) as bigint) as x2_at,
  cast(to_unixtime(min(if(c.vt <= 1.073e15 / sqrt(5), c.ts))) as bigint) as x5_at,
  cast(to_unixtime(min(if(c.rt = 0, c.ts))) as bigint) as completed_at,
  -- AFTER: only for outcomes, never as a feature.
  round(power(1.073e15 / min(if(c.ts < l.created_at + interval '1' day, c.vt)), 2), 2) as peak_x_24h,
  count_if(c.ts < l.created_at + interval '1' hour) as trades_1h
from launches l
left join curve c on c.mint = l.mint
group by l.mint, l.created_at, l.creator, l.name, l.symbol, l.mayhem
order by l.created_at, l.mint
