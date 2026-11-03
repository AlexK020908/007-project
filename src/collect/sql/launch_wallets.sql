-- Candidate columns F11 (bundled launch) and F12 (fresh wallets) for a batch of rows. PAIRS: an id, the
-- coin, the moment (unix seconds). From pump.fun's log and SOL transfers; nothing at or after a row's
-- moment counts.
--
-- F11: the coin's launch-block buyers (other than the creator) and who sent them 0.05+ SOL in the hour
-- before the launch. Several launch buyers funded by one wallet, or by the creator, is a bundled launch.
-- F12: the coin's buyers in the 30 s before the moment, and whether each first traded on pump.fun within
-- the 24 h before it (looking back LOOKBACK days).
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
  select mint as coin, user as trader, creator, is_buy, evt_block_time as ts, evt_block_slot as slot
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{DATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{SCAN0}} and evt_block_time < {{SCAN1}}
    and mint in (select coin from coins)
),
first_slot as (
  select coin, min(slot) as s0, min(ts) as created from tr group by 1
),
launch_buyers as (
  select distinct tr.coin, tr.trader, tr.creator, f.created
  from tr join first_slot f on f.coin = tr.coin
  where tr.slot = f.s0 and tr.is_buy and tr.trader <> tr.creator
),
funding as (
  select lb.coin, lb.creator, lb.trader, x.account_from as funder
  from launch_buyers lb
  join system_program_solana.system_program_call_transfer x
    on x.account_to = lb.trader
   and x.call_block_time >= lb.created - interval '60' minute and x.call_block_time < lb.created
  where x.call_block_date >= {{FDATE0}} and x.call_block_date <= {{FDATE1}}
    and x.call_block_time >= {{FSCAN0}} and x.call_block_time < {{FSCAN1}}
    and x.lamports >= 50000000
),
per_funder as (
  select coin, funder, max(creator) as creator, count(distinct trader) as n
  from funding group by 1, 2
),
bundle as (
  select coin,
         max(n) as bundle_shared_max,
         sum(if(n >= 2, n, 0)) as bundled_buyers,
         sum(if(funder = creator, n, 0)) as funded_by_creator
  from per_funder group by 1
),
launch_count as (
  select coin, count(*) as launch_buyers from launch_buyers group by 1
),
recent as (
  select p.id, p.t, tr.trader
  from p join tr on tr.coin = p.coin and tr.is_buy and tr.ts >= p.t - interval '30' second and tr.ts < p.t
  group by 1, 2, 3
),
first_seen as (
  select user as trader, min(evt_block_time) as first_ts
  from pumpdotfun_solana.pump_evt_tradeevent
  where evt_block_date >= {{LDATE0}} and evt_block_date <= {{DATE1}}
    and evt_block_time >= {{LSCAN0}} and evt_block_time < {{SCAN1}}
    and user in (select trader from recent)
  group by 1
),
fresh as (
  select r.id, count(*) as recent_buyers, count_if(f.first_ts >= r.t - interval '24' hour) as fresh_buyers
  from recent r left join first_seen f on f.trader = r.trader
  group by 1
)
select p.id,
       coalesce(lc.launch_buyers, 0) as launch_buyers,
       coalesce(b.bundle_shared_max, 0) as bundle_shared_max,
       coalesce(b.bundled_buyers, 0) as bundled_buyers,
       coalesce(b.funded_by_creator, 0) as funded_by_creator,
       coalesce(fr.recent_buyers, 0) as recent_buyers,
       coalesce(fr.fresh_buyers, 0) as fresh_buyers,
       if(fs.coin is null, 0, 1) as seen
from p
left join first_slot fs on fs.coin = p.coin
left join launch_count lc on lc.coin = p.coin
left join bundle b on b.coin = p.coin
left join fresh fr on fr.id = p.id
