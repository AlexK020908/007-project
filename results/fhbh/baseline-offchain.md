# XGBoost baseline: fhbh (hidden: offchain)

Trained on 55169 rows (5087 buys); scored on 19785 held-out rows (1830 buys) from 3 held-out days it never saw.

Set aside before anything: 406 of 7323 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 390 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9913 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1830 moments) |
| AUC | 0.9993 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.9927 | chance is about 0.092 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3583 and picks the bought coin 0.0858 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| lead_prev_slots_before | 0.966 | lower |
| tape_sol_in_5s | 0.9307 | higher |
| tape_secs_since_last_trade | 0.9069 | lower |
| lead_same_block_sol | 0.8769 | higher |
| lead_big_sol | 0.8722 | higher |
| lead_same_block_buys | 0.871 | higher |
| tape_curve_tokens_out | 0.87 | higher |
| tape_curve_progress | 0.87 | higher |
| holders_top10_share | 0.8652 | higher |
| lead_prev_sol | 0.8574 | higher |
| tape_buys_5s | 0.848 | higher |
| tape_price_30s_ago_sol | 0.8274 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| lead_big_sol | 0.4034 |
| lead_prev_slots_before | 0.2244 |
| tape_secs_since_last_trade | 0.0444 |
| coin_mayhem | 0.0355 |
| coin_quote_to_sol | 0.0211 |
| tape_sol_in_5s | 0.0168 |
| lead_prev_sol | 0.0167 |
| waiters_failed_txs | 0.0141 |
| lead_same_block_sol | 0.013 |
| tape_sol_out_30s | 0.0124 |
| creator_coins_bought_before | 0.012 |
| coin_age_slots | 0.0104 |
| waiters_failed_txs_30s | 0.0088 |
| coin_age_s | 0.0088 |
| tape_buyers_30s | 0.0064 |
| lead_prev_wallet_followed | 0.0063 |
| holders | 0.0053 |
| launch_buys_1s | 0.0049 |
| tape_price_sol | 0.0049 |
| lead_big_slots_before | 0.0048 |
| tape_sol_out | 0.0046 |
| tape_largest_buy_sol | 0.0045 |
| lead_big_wallet_followed | 0.0045 |
| tape_change_since_first | 0.0042 |
| lead_prev_places_before | 0.0037 |
