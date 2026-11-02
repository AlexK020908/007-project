# XGBoost baseline: buek (hidden: copytrading)

Trained on 45174 rows (4168 buys); scored on 32560 held-out rows (2969 buys) from 2 held-out weeks it never saw.

Set aside before anything: 446 of 7583 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 5580 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9458 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (2969 moments) |
| AUC | 0.9929 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.9205 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4493 and picks the bought coin 0.1021 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_5s | 0.965 | higher |
| tape_curve_tokens_out | 0.926 | higher |
| tape_curve_progress | 0.926 | higher |
| tape_sol_in_30s | 0.9203 | higher |
| tape_secs_since_last_trade | 0.9152 | lower |
| holders_top10_share | 0.9152 | higher |
| tape_price_sol | 0.9117 | higher |
| tape_mcap_sol | 0.9117 | higher |
| tape_buys_5s | 0.9095 | higher |
| tape_change_since_first | 0.8943 | higher |
| tape_sol_in | 0.8892 | higher |
| tape_price_30s_ago_sol | 0.8883 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_sol_in_5s | 0.3388 |
| tape_secs_since_last_trade | 0.0812 |
| tape_curve_tokens_out | 0.0604 |
| tape_curve_progress | 0.0472 |
| coin_mayhem | 0.0435 |
| tape_mcap_sol | 0.0237 |
| tape_price_30s_ago_sol | 0.0178 |
| tape_largest_buy_sol | 0.0153 |
| tape_buys_5s | 0.0133 |
| tape_price_first_sol | 0.0129 |
| holders_top10_share | 0.0114 |
| tape_price_sol | 0.0103 |
| coin_quote_to_sol | 0.01 |
| coin_cashback | 0.0098 |
| info_tweet_age_s | 0.0098 |
| creator_coins_bought_before | 0.0097 |
| tape_sol_in | 0.0093 |
| coin_age_slots | 0.0088 |
| tape_drawdown_from_max | 0.0085 |
| coin_age_s | 0.0084 |
| holders_creator_share | 0.0079 |
| creator_prior_coins | 0.0074 |
| tape_buys_30s | 0.007 |
| creator_launches_7d | 0.007 |
| holders | 0.0069 |
