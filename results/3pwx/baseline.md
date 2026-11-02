# XGBoost baseline: 3pwx

Trained on 18955 rows (1729 buys); scored on 7365 held-out rows (670 buys) from 2 held-out weeks it never saw.

Set aside before anything: 133 of 2532 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 570 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8284 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (670 moments) |
| AUC | 0.9675 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8556 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3381 and picks the bought coin 0.0687 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| lead_big_places_before | 0.9181 | lower |
| lead_prev_places_before | 0.8927 | lower |
| tape_buyers | 0.8832 | higher |
| tape_traders | 0.8829 | higher |
| tape_sol_out | 0.8821 | higher |
| waiters_failed_wallets | 0.8798 | higher |
| tape_sol_in | 0.874 | higher |
| tape_sellers | 0.8738 | higher |
| waiters_failed_txs | 0.8621 | higher |
| holders | 0.859 | higher |
| launch_buyers_5s | 0.8458 | higher |
| launch_buys_5s | 0.8374 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| holders | 0.1514 |
| tape_sol_in | 0.1111 |
| tape_traders | 0.0786 |
| tape_buyers | 0.0533 |
| tape_curve_progress | 0.0366 |
| info_twitter_kind | 0.0305 |
| lead_prev_wallet_followed | 0.0277 |
| info_tweet_age_s | 0.0276 |
| lead_big_wallet_followed | 0.0261 |
| tape_curve_tokens_out | 0.023 |
| launch_sol_in_5s | 0.0219 |
| waiters_failed_wallets | 0.0192 |
| launch_dev_buy_sol | 0.0152 |
| creator_coins_bought_before | 0.0125 |
| tape_sells_30s | 0.0121 |
| tape_secs_since_last_trade | 0.0118 |
| waiters_failed_txs | 0.0115 |
| lead_big_sol | 0.0113 |
| tape_sellers | 0.0102 |
| coin_mayhem | 0.0101 |
| tape_sol_out_30s | 0.0099 |
| holders_top1_share | 0.0091 |
| tape_mcap_sol | 0.0088 |
| coin_cashback | 0.0085 |
| launch_buys_1s | 0.0083 |
