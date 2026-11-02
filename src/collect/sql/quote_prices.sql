-- What each token that pump.fun coins are priced in (other than SOL) was worth in SOL, hour by
-- hour in [P0, P1): the median price of its trades against SOL on any exchange. Used to turn every
-- amount into SOL, so coins priced in PUMP or a tokenized stock compare with coins priced in SOL.
with
quotes as (
  select distinct quote_mint as mint
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{P0}} and evt_block_time < {{P1}}
    and quote_mint is not null and quote_mint not in ('{{WSOL}}', '11111111111111111111111111111111')
),
swaps as (
  select
    date_trunc('hour', block_time) as hour,
    if(token_sold_mint_address = '{{WSOL}}', token_bought_mint_address, token_sold_mint_address) as mint,
    if(token_sold_mint_address = '{{WSOL}}', token_sold_amount / token_bought_amount,
       token_bought_amount / token_sold_amount) as sol_per_unit
  from dex_solana.trades
  where block_month >= {{MONTH0}} and block_month <= {{MONTH1}}
    and block_date >= {{DATE0}} and block_date <= {{DATE1}}
    and block_time >= {{P0}} and block_time < {{P1}}
    and token_bought_amount > 0 and token_sold_amount > 0
    and (
      (token_sold_mint_address = '{{WSOL}}' and token_bought_mint_address in (select mint from quotes))
      or (token_bought_mint_address = '{{WSOL}}' and token_sold_mint_address in (select mint from quotes))
    )
)
select
  cast(to_unixtime(hour) as bigint) as hour,
  mint,
  approx_percentile(sol_per_unit, 0.5) as sol_per_unit,
  count(*) as trades
from swaps
group by hour, mint
order by hour, mint
