# XGBoost baseline: decu (hidden: offchain)

Trained on 47737 rows (4362 buys); scored on 15140 held-out rows (1378 buys) from 2 held-out weeks it never saw.

Set aside before anything: 341 of 6081 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 570 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8868 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1378 moments) |
| AUC | 0.9853 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8552 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3683 and picks the bought coin 0.0856 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| tape_curve_progress | 0.416 |
| tape_curve_tokens_out | 0.1159 |
| tape_sol_out_30s | 0.0564 |
| tape_sol_in_30s | 0.0459 |
| tape_sol_in_5s | 0.0388 |
| tape_mcap_sol | 0.0171 |
| tape_buyers_30s | 0.0144 |
| coin_mayhem | 0.0129 |
| waiters_secs_since_first_fail | 0.0127 |
| tape_buys_5s | 0.0124 |
| tape_secs_since_last_trade | 0.0114 |
| holders_60s_ago | 0.0113 |
| holders | 0.011 |
| waiters_failed_wallets | 0.0106 |
| creator_coins_bought_before | 0.0099 |
| tape_sol_out | 0.0085 |
| coin_age_s | 0.0079 |
| tape_price_sol | 0.0075 |
| waiters_failed_txs | 0.0066 |
| tape_change_since_first | 0.0061 |
| tape_price_first_sol | 0.005 |
| launch_dev_buy_sol | 0.0049 |
| lead_prev_slots_before | 0.0048 |
| holders_top1_share | 0.0048 |
| tape_sellers | 0.0043 |
