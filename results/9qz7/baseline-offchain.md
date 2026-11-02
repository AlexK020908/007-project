# XGBoost baseline: 9qz7 (hidden: offchain)

Trained on 32638 rows (3086 buys); scored on 7879 held-out rows (744 buys) from 19 held-out hours it never saw.

Set aside before anything: 300 of 4130 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 1049 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.996 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (744 moments) |
| AUC | 0.9996 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.9968 | chance is about 0.094 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3199 and picks the bought coin 0.0632 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| lead_prev_slots_before | 0.9733 | lower |
| lead_big_slots_before | 0.9185 | lower |
| tape_sol_in_5s | 0.9181 | higher |
| lead_big_sol | 0.9118 | higher |
| lead_prev_sol | 0.9028 | higher |
| lead_same_block_sol | 0.9016 | higher |
| lead_same_block_buys | 0.8966 | higher |
| tape_price_30s_ago_sol | 0.896 | higher |
| tape_secs_since_last_trade | 0.8956 | lower |
| lead_big_wallet_followed | 0.8609 | higher |
| lead_prev_wallet_followed | 0.8536 | higher |
| tape_curve_tokens_out | 0.835 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| lead_big_slots_before | 0.4767 |
| lead_prev_slots_before | 0.2219 |
| coin_mayhem | 0.0582 |
| tape_mcap_sol | 0.0564 |
| lead_big_sol | 0.021 |
| tape_price_sol | 0.0178 |
| coin_age_slots | 0.014 |
| lead_same_block_sol | 0.0125 |
| lead_same_block_buys | 0.0074 |
| coin_age_s | 0.0062 |
| lead_prev_wallet_followed | 0.0054 |
| tape_secs_since_first_trade | 0.0053 |
| lead_big_wallet_followed | 0.0051 |
| lead_prev_sol | 0.0051 |
| tape_change_since_first | 0.0047 |
| tape_sells | 0.0044 |
| tape_buyers | 0.0032 |
| tape_price_30s_ago_sol | 0.0031 |
| tape_sol_out | 0.0028 |
| tape_price_max_sol | 0.0026 |
| waiters_secs_since_first_fail | 0.0024 |
| lead_prev_places_before | 0.0022 |
| tape_sol_in_5s | 0.0022 |
| tape_sol_out_30s | 0.0021 |
| tape_largest_buy_sol | 0.0019 |
