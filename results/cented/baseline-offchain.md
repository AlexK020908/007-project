# XGBoost baseline: cented (hidden: offchain)

Trained on 57527 rows (5286 buys); scored on 13888 held-out rows (1266 buys) from 2 held-out weeks it never saw.

Set aside before anything: 565 of 7117 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 809 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8144 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1266 moments) |
| AUC | 0.9687 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.7682 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3831 and picks the bought coin 0.066 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| lead_prev_slots_before | 0.8258 | lower |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_sol_in_5s | 0.2462 |
| tape_curve_tokens_out | 0.127 |
| tape_curve_progress | 0.0977 |
| tape_sol_out | 0.0287 |
| coin_mayhem | 0.0216 |
| tape_mcap_sol | 0.0198 |
| creator_coins_bought_before | 0.0195 |
| holders_60s_ago | 0.0186 |
| waiters_secs_since_first_fail | 0.018 |
| coin_age_s | 0.0179 |
| tape_traders | 0.0177 |
| tape_buys | 0.0175 |
| tape_secs_since_last_trade | 0.0174 |
| tape_price_first_sol | 0.0152 |
| tape_secs_since_first_trade | 0.0141 |
| tape_sol_in_30s | 0.0137 |
| tape_sellers | 0.009 |
| coin_age_slots | 0.0088 |
| creator_prior_coins | 0.0088 |
| tape_largest_buy_sol | 0.0083 |
| tape_sells | 0.0071 |
| tape_change_since_first | 0.0069 |
| coin_cashback | 0.0066 |
| tape_sol_in | 0.0063 |
| lead_prev_slots_before | 0.0059 |
