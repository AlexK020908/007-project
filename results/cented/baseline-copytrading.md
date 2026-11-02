# XGBoost baseline: cented (hidden: copytrading)

Trained on 57527 rows (5286 buys); scored on 13888 held-out rows (1266 buys) from 2 held-out weeks it never saw.

Set aside before anything: 565 of 7117 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 809 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.812 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1266 moments) |
| AUC | 0.9699 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.7661 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3953 and picks the bought coin 0.0648 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_price_30s_ago_sol | 0.9382 | higher |
| tape_sol_in_5s | 0.9048 | higher |
| tape_curve_tokens_out | 0.8744 | higher |
| tape_curve_progress | 0.8744 | higher |
| holders_top10_share | 0.8708 | higher |
| tape_buys_5s | 0.8651 | higher |
| tape_sol_in_30s | 0.8522 | higher |
| tape_price_sol | 0.8492 | higher |
| tape_mcap_sol | 0.8492 | higher |
| launch_sol_in_5s | 0.8348 | higher |
| holders_top1_share | 0.828 | higher |
| tape_change_since_first | 0.8256 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_sol_in_5s | 0.2662 |
| tape_curve_progress | 0.1266 |
| tape_curve_tokens_out | 0.0699 |
| coin_mayhem | 0.0254 |
| tape_sol_out | 0.0223 |
| tape_secs_since_first_trade | 0.0218 |
| creator_coins_bought_before | 0.0213 |
| tape_sol_in_30s | 0.0207 |
| info_twitter_kind | 0.0199 |
| coin_age_s | 0.0179 |
| tape_secs_since_last_trade | 0.0178 |
| holders_60s_ago | 0.0159 |
| tape_buys | 0.0158 |
| tape_mcap_sol | 0.0152 |
| info_tweet_age_s | 0.0151 |
| tape_buyers | 0.0151 |
| tape_price_first_sol | 0.0135 |
| tape_sol_in | 0.0115 |
| coin_age_slots | 0.0099 |
| tape_price_sol | 0.0085 |
| launch_dev_buy_sol | 0.0083 |
| creator_prior_coins | 0.008 |
| tape_change_since_first | 0.0079 |
| tape_trades | 0.0071 |
| tape_sellers | 0.0071 |
