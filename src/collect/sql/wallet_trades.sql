-- Every DEX trade one wallet made in [START, END), on any exchange Dune knows.
-- For each side of a trade, the time pump.fun launched that token, if it did. Used for the
-- wallet's first buys, its own sells, its habits, the coverage report and its skip window.
--
-- Dune's trade list shows trades of coins priced in a token other than SOL as SOL (often "0 SOL");
-- the real token and amount come from pump.fun's own log (log_quote_mint, log_quote_amount).
with
launches as (
  select account_mint as mint, min(call_block_time) as created_at
  from (
    select account_mint, call_block_time
    from pumpdotfun_solana.pump_call_create_v2
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{END}}
    union all
    select account_mint, call_block_time
    from pumpdotfun_solana.pump_call_create
    where call_block_time >= {{LAUNCHES0}} and call_block_time < {{END}}
  )
  group by 1
),
log_raw as (
  select evt_tx_id as tx_id, mint, is_buy, cast(token_amount as double) / 1e6 as tok,
         quote_mint, cast(quote_amount as double) as quote_raw
  from pumpdotfun_solana.pump_evt_tradeevent
  where user = '{{WALLET}}'
    and evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{START}} and evt_block_time < {{END}}
    and quote_mint is not null and quote_mint not in ('{{WSOL}}', '11111111111111111111111111111111')
),
quote_decimals as (
  select token_mint_address as mint, max(decimals) as decimals
  from tokens_solana.fungible
  where token_mint_address in (select quote_mint from log_raw)
  group by 1
),
log as (
  select g.tx_id, g.mint, g.is_buy, g.tok, g.quote_mint, g.quote_raw / power(10, coalesce(d.decimals, 6)) as quote_amount
  from log_raw g
  left join quote_decimals d on d.mint = g.quote_mint
),
mine as (
  select *
  from dex_solana.trades
  where trader_id = '{{WALLET}}'
    and block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{START}} and block_time < {{END}}
)
select
  x.block_time as ts,
  x.block_slot as slot,
  x.tx_index,
  x.tx_id,
  x.project,
  x.version,
  x.token_bought_mint_address as bought,
  x.token_sold_mint_address as sold,
  x.token_bought_amount as bought_amount,
  x.token_sold_amount as sold_amount,
  x.amount_usd,
  lb.created_at as bought_created_at,
  ls.created_at as sold_created_at,
  g.quote_mint as log_quote_mint,
  g.quote_amount as log_quote_amount
from mine x
left join launches lb on lb.mint = x.token_bought_mint_address
left join launches ls on ls.mint = x.token_sold_mint_address
left join log g
  on g.tx_id = x.tx_id
 and (g.mint = x.token_bought_mint_address or g.mint = x.token_sold_mint_address)
 and g.is_buy = (g.mint = x.token_bought_mint_address)
 and abs(g.tok - if(g.mint = x.token_bought_mint_address, x.token_bought_amount, x.token_sold_amount)) <= 1e-6 * g.tok + 1
order by x.block_slot, x.tx_index, x.outer_instruction_index, x.inner_instruction_index
