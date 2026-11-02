# XGBoost baseline: fhbh (hidden: copytrading)

Trained on 55169 rows (5087 buys); scored on 19785 held-out rows (1830 buys) from 3 held-out days it never saw.

Set aside before anything: 406 of 7323 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 390 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9716 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1830 moments) |
| AUC | 0.9966 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.967 | chance is about 0.092 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3452 and picks the bought coin 0.059 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_5s | 0.9307 | higher |
| tape_secs_since_last_trade | 0.9069 | lower |
| tape_curve_tokens_out | 0.87 | higher |
| tape_curve_progress | 0.87 | higher |
| holders_top10_share | 0.8652 | higher |
| tape_buys_5s | 0.848 | higher |
| tape_price_30s_ago_sol | 0.8274 | higher |
| holders_top1_share | 0.8248 | higher |
| tape_sol_in_30s | 0.8204 | higher |
| tape_price_sol | 0.807 | higher |
| tape_mcap_sol | 0.807 | higher |
| tape_change_since_first | 0.7904 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_secs_since_last_trade | 0.2822 |
| coin_mayhem | 0.1466 |
| tape_sol_in_5s | 0.1128 |
| tape_curve_tokens_out | 0.0442 |
| tape_curve_progress | 0.0425 |
| coin_quote_to_sol | 0.0337 |
| info_twitter_kind | 0.0276 |
| tape_mcap_sol | 0.0259 |
| coin_age_slots | 0.022 |
| tape_secs_since_first_trade | 0.0167 |
| tape_buys_5s | 0.0138 |
| launch_buys_1s | 0.0118 |
| tape_drawdown_from_max | 0.0085 |
| tape_sol_out_30s | 0.0083 |
| tape_sol_out | 0.008 |
| tape_sells | 0.008 |
| coin_age_s | 0.0073 |
| launch_buyers_5s | 0.0072 |
| creator_prior_hit_2x | 0.0069 |
| creator_prior_coins | 0.0061 |
| holders_60s_ago | 0.006 |
| tape_buyers_30s | 0.0059 |
| tape_trades | 0.0055 |
| tape_largest_buy_sol | 0.0055 |
| launch_sol_in_5s | 0.0051 |
