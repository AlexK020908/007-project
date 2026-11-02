# XGBoost baseline: decu

Trained on 47737 rows (4362 buys); scored on 15140 held-out rows (1378 buys) from 2 held-out weeks it never saw.

Set aside before anything: 341 of 6081 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 570 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8832 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1378 moments) |
| AUC | 0.9853 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8561 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3675 and picks the bought coin 0.0878 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_30s | 0.9292 | higher |
| tape_sol_in_5s | 0.9271 | higher |
| tape_buyers_30s | 0.926 | higher |
| tape_curve_tokens_out | 0.9259 | higher |
| tape_curve_progress | 0.9259 | higher |
| holders | 0.9254 | higher |
| tape_buys_5s | 0.9197 | higher |
| tape_price_30s_ago_sol | 0.917 | higher |
| tape_sol_in | 0.9074 | higher |
| tape_price_sol | 0.9068 | higher |
| tape_mcap_sol | 0.9068 | higher |
| holders_top10_share | 0.9045 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_curve_progress | 0.4322 |
| tape_curve_tokens_out | 0.1008 |
| tape_sol_out_30s | 0.0612 |
| tape_sol_in_30s | 0.0527 |
| tape_sol_in_5s | 0.0291 |
| tape_secs_since_last_trade | 0.0148 |
| holders | 0.0143 |
| coin_mayhem | 0.0125 |
| waiters_secs_since_first_fail | 0.0122 |
| holders_60s_ago | 0.0121 |
| tape_mcap_sol | 0.0116 |
| waiters_failed_wallets | 0.011 |
| creator_coins_bought_before | 0.0103 |
| tape_buyers_30s | 0.0093 |
| info_twitter_kind | 0.0092 |
| coin_age_s | 0.0078 |
| tape_buys_5s | 0.0074 |
| waiters_failed_txs | 0.0072 |
| tape_price_sol | 0.0068 |
| tape_sol_out | 0.0063 |
| launch_sol_in_5s | 0.0055 |
| tape_change_since_first | 0.005 |
| holders_top1_share | 0.005 |
| lead_prev_slots_before | 0.0048 |
| tape_secs_since_first_trade | 0.0045 |
