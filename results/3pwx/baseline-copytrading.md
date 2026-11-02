# XGBoost baseline: 3pwx (hidden: copytrading)

Trained on 18955 rows (1729 buys); scored on 7365 held-out rows (670 buys) from 2 held-out weeks it never saw.

Set aside before anything: 133 of 2532 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 570 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8239 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (670 moments) |
| AUC | 0.9664 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8298 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4083 and picks the bought coin 0.0701 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_buyers | 0.8832 | higher |
| tape_traders | 0.8829 | higher |
| tape_sol_out | 0.8821 | higher |
| tape_sol_in | 0.874 | higher |
| tape_sellers | 0.8738 | higher |
| holders | 0.859 | higher |
| launch_buyers_5s | 0.8458 | higher |
| launch_buys_5s | 0.8374 | higher |
| launch_sol_in_5s | 0.8369 | higher |
| tape_buys | 0.8366 | higher |
| tape_trades | 0.8338 | higher |
| tape_sol_out_30s | 0.8294 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| holders | 0.1367 |
| tape_traders | 0.121 |
| tape_sol_in | 0.1193 |
| tape_buyers | 0.0612 |
| info_tweet_age_s | 0.0303 |
| tape_curve_progress | 0.0272 |
| launch_sol_in_5s | 0.0248 |
| tape_curve_tokens_out | 0.0234 |
| tape_mcap_sol | 0.0202 |
| tape_secs_since_last_trade | 0.0168 |
| creator_coins_bought_before | 0.0167 |
| launch_dev_buy_sol | 0.0143 |
| tape_sol_in_5s | 0.0143 |
| tape_largest_buy_sol | 0.0142 |
| tape_sol_in_30s | 0.012 |
| tape_sol_out | 0.012 |
| coin_mayhem | 0.0119 |
| tape_sells_30s | 0.0114 |
| info_twitter_kind | 0.0109 |
| tape_sellers | 0.0109 |
| holders_top1_share | 0.0108 |
| launch_buyers_5s | 0.0102 |
| tape_sol_out_30s | 0.0099 |
| tape_price_sol | 0.0095 |
| holders_top10_share | 0.0094 |
