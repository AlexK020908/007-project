# XGBoost baseline: bezel

Trained on 330 rows (30 buys); scored on 187 held-out rows (17 buys) from 2 held-out weeks it never saw.

Set aside before anything: 16 of 63 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 84523 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.7059 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (17 moments) |
| AUC | 0.9478 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.7554 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.7713 and picks the bought coin 0.4118 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_buyers_30s | 0.9169 | higher |
| tape_sol_in_30s | 0.9103 | higher |
| tape_change_since_first | 0.9091 | higher |
| holders | 0.9091 | higher |
| tape_buys_30s | 0.9068 | higher |
| lead_prev_slots_before | 0.9006 | lower |
| tape_price_sol | 0.8986 | higher |
| tape_mcap_sol | 0.8986 | higher |
| tape_curve_tokens_out | 0.8958 | higher |
| tape_sol_out_30s | 0.8938 | higher |
| tape_curve_progress | 0.8923 | higher |
| tape_price_30s_ago_sol | 0.8889 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_change_since_first | 0.1159 |
| tape_buyers_30s | 0.1098 |
| holders | 0.0549 |
| info_description_len | 0.0368 |
| tape_sol_in_30s | 0.0331 |
| launch_sol_in_1s | 0.0294 |
| tape_buys_5s | 0.026 |
| holders_creator_share_60s_ago | 0.0257 |
| tape_curve_tokens_out | 0.0247 |
| lead_big_sol | 0.0244 |
| tape_buyers | 0.0242 |
| tape_largest_buy_sol | 0.0218 |
| tape_sol_in_5s | 0.0217 |
| tape_price_sol | 0.0209 |
| lead_prev_slots_before | 0.0202 |
| tape_buys_30s | 0.0184 |
| tape_price_max_sol | 0.0183 |
| coin_launch_host | 0.018 |
| info_tweet_age_s | 0.0178 |
| tape_sol_out_30s | 0.0168 |
| tape_sells | 0.0154 |
| launch_buyers_5s | 0.0141 |
| launch_sol_in_5s | 0.0141 |
| lead_prev_places_before | 0.0136 |
| creator_launches_24h | 0.0132 |
