# XGBoost baseline: tried

Trained on 1110 rows (101 buys); scored on 451 held-out rows (41 buys) from 2 held-out weeks it never saw.

Set aside before anything: 57 of 199 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 85907 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9268 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (41 moments) |
| AUC | 0.9868 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8764 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4532 and picks the bought coin 0.0488 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_5s | 0.9389 | higher |
| tape_sol_in_30s | 0.9389 | higher |
| tape_buys_5s | 0.9309 | higher |
| tape_buyers_30s | 0.9296 | higher |
| tape_buys_30s | 0.9253 | higher |
| tape_sol_out_30s | 0.922 | higher |
| holders | 0.9146 | higher |
| lead_prev_slots_before | 0.9131 | lower |
| tape_sells_30s | 0.9059 | higher |
| tape_price_sol | 0.9037 | higher |
| tape_mcap_sol | 0.9037 | higher |
| tape_secs_since_last_trade | 0.9031 | lower |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_sol_in_5s | 0.2059 |
| tape_sol_in_30s | 0.0777 |
| tape_price_sol | 0.0538 |
| holders_60s_ago | 0.0459 |
| holders | 0.0413 |
| tape_sellers | 0.0343 |
| tape_curve_tokens_out | 0.0289 |
| tape_price_max_sol | 0.0221 |
| tape_sol_out | 0.0192 |
| tape_traders | 0.0191 |
| creator_launches_24h | 0.0187 |
| holders_creator_share_60s_ago | 0.0182 |
| waiters_failed_txs | 0.0172 |
| waiters_failed_wallets | 0.017 |
| coin_age_s | 0.0157 |
| tape_secs_since_first_trade | 0.015 |
| tape_change_since_first | 0.0144 |
| lead_big_sol | 0.0104 |
| meta_similar_1h | 0.0099 |
| tape_largest_buy_sol | 0.0093 |
| tape_secs_since_last_trade | 0.0093 |
| tape_curve_progress | 0.0091 |
| creator_launches_7d | 0.0089 |
| launch_buys_5s | 0.0086 |
| launch_snipers | 0.0085 |
