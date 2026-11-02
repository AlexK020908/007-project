# XGBoost baseline: 3pwx (hidden: offchain)

Trained on 18955 rows (1729 buys); scored on 7365 held-out rows (670 buys) from 2 held-out weeks it never saw.

Set aside before anything: 133 of 2532 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 570 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8299 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (670 moments) |
| AUC | 0.969 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.858 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3235 and picks the bought coin 0.0597 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| holders | 0.132 |
| tape_sol_in | 0.0899 |
| tape_buyers | 0.0689 |
| tape_traders | 0.0653 |
| waiters_failed_wallets | 0.0371 |
| lead_big_wallet_followed | 0.0359 |
| launch_sol_in_5s | 0.0329 |
| tape_curve_progress | 0.0297 |
| lead_prev_wallet_followed | 0.0235 |
| tape_curve_tokens_out | 0.0218 |
| holders_top10_share | 0.0213 |
| launch_dev_buy_sol | 0.0199 |
| lead_same_block_sol | 0.0181 |
| waiters_failed_txs | 0.0166 |
| creator_coins_bought_before | 0.0166 |
| coin_mayhem | 0.0157 |
| launch_buys_1s | 0.015 |
| launch_buyers_5s | 0.0144 |
| tape_sells_30s | 0.0136 |
| tape_sol_out_30s | 0.0135 |
| tape_secs_since_last_trade | 0.0133 |
| tape_sellers | 0.0115 |
| tape_mcap_sol | 0.011 |
| tape_sol_out | 0.0105 |
| lead_big_sol | 0.0098 |
