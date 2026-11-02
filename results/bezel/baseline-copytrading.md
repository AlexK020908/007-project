# XGBoost baseline: bezel (hidden: copytrading)

Trained on 330 rows (30 buys); scored on 187 held-out rows (17 buys) from 2 held-out weeks it never saw.

Set aside before anything: 16 of 63 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 84523 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.7059 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (17 moments) |
| AUC | 0.9471 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.7477 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.7779 and picks the bought coin 0.4118 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_buyers_30s | 0.9169 | higher |
| tape_sol_in_30s | 0.9103 | higher |
| tape_change_since_first | 0.9091 | higher |
| holders | 0.9091 | higher |
| tape_buys_30s | 0.9068 | higher |
| tape_price_sol | 0.8986 | higher |
| tape_mcap_sol | 0.8986 | higher |
| tape_curve_tokens_out | 0.8958 | higher |
| tape_sol_out_30s | 0.8938 | higher |
| tape_curve_progress | 0.8923 | higher |
| tape_price_30s_ago_sol | 0.8889 | higher |
| tape_sol_in_5s | 0.8732 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_buyers_30s | 0.1418 |
| tape_change_since_first | 0.1249 |
| holders | 0.075 |
| tape_price_sol | 0.0411 |
| creator_coins_bought_before | 0.0387 |
| launch_sol_in_1s | 0.0346 |
| tape_buys_5s | 0.0344 |
| tape_sol_in_30s | 0.0296 |
| tape_price_max_sol | 0.0279 |
| tape_sol_in_5s | 0.0238 |
| launch_dev_buy_sol | 0.0236 |
| tape_buys_30s | 0.0234 |
| coin_launch_host | 0.0221 |
| info_tweet_age_s | 0.0209 |
| tape_sol_out_30s | 0.02 |
| launch_buys_5s | 0.0176 |
| meta_similar_prev_1h | 0.0166 |
| launch_sol_in_5s | 0.0165 |
| tape_sol_in | 0.0161 |
| meta_similar_6h | 0.0161 |
| tape_trades | 0.0141 |
| launch_buyers_5s | 0.0137 |
| vamp_target_lead_s | 0.0132 |
| tape_buys | 0.0108 |
| tape_change_30s | 0.0095 |
