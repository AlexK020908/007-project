# XGBoost baseline: 9qz7 (hidden: copytrading)

Trained on 32638 rows (3086 buys); scored on 7879 held-out rows (744 buys) from 19 held-out hours it never saw.

Set aside before anything: 300 of 4130 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 1049 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9664 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (744 moments) |
| AUC | 0.9963 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.9694 | chance is about 0.094 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3632 and picks the bought coin 0.0336 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_5s | 0.9181 | higher |
| tape_price_30s_ago_sol | 0.896 | higher |
| tape_secs_since_last_trade | 0.8956 | lower |
| tape_curve_tokens_out | 0.835 | higher |
| tape_curve_progress | 0.835 | higher |
| holders_top10_share | 0.824 | higher |
| holders_top1_share | 0.8192 | higher |
| coin_age_slots | 0.8046 | lower |
| coin_age_s | 0.8041 | lower |
| tape_secs_since_first_trade | 0.804 | lower |
| tape_price_sol | 0.7735 | higher |
| tape_mcap_sol | 0.7735 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_secs_since_last_trade | 0.3646 |
| coin_mayhem | 0.0883 |
| coin_age_slots | 0.0583 |
| tape_curve_progress | 0.0553 |
| tape_sol_in_5s | 0.0549 |
| tape_change_since_first | 0.0391 |
| tape_curve_tokens_out | 0.029 |
| info_twitter_kind | 0.0266 |
| tape_price_30s_ago_sol | 0.0155 |
| coin_age_s | 0.0137 |
| creator_prior_coins | 0.0136 |
| holders_top10_share | 0.0128 |
| tape_mcap_sol | 0.012 |
| tape_drawdown_from_max | 0.0119 |
| tape_secs_since_first_trade | 0.0111 |
| holders_creator_share | 0.0107 |
| holders_60s_ago | 0.0074 |
| tape_sol_out | 0.0069 |
| tape_buys_5s | 0.0066 |
| creator_launches_7d | 0.0059 |
| creator_coins_bought_before | 0.0048 |
| tape_price_first_sol | 0.0047 |
| launch_sol_in_5s | 0.0047 |
| holders_top1_share | 0.0046 |
| info_tweet_age_s | 0.0041 |
