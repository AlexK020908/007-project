# XGBoost baseline: sneakky (hidden: copytrading)

Trained on 2156 rows (196 buys); scored on 638 held-out rows (58 buys) from 2 held-out weeks it never saw.

Set aside before anything: 105 of 359 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86383 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8621 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (58 moments) |
| AUC | 0.9656 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.7415 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3694 and picks the bought coin 0.0345 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_30s | 0.9158 | higher |
| holders | 0.904 | higher |
| tape_sol_out | 0.8964 | higher |
| tape_buyers | 0.8918 | higher |
| tape_traders | 0.8906 | higher |
| tape_sellers | 0.89 | higher |
| tape_buyers_30s | 0.89 | higher |
| tape_sol_out_30s | 0.8836 | higher |
| tape_sol_in | 0.8788 | higher |
| tape_buys_30s | 0.8779 | higher |
| tape_sells | 0.8726 | higher |
| tape_curve_progress | 0.872 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_mcap_sol | 0.326 |
| tape_change_since_first | 0.1103 |
| holders | 0.0825 |
| tape_price_sol | 0.043 |
| holders_top10_share | 0.0271 |
| tape_sol_in_30s | 0.0253 |
| tape_sol_out_30s | 0.0221 |
| tape_curve_progress | 0.0212 |
| tape_sol_in_5s | 0.0183 |
| tape_curve_tokens_out | 0.0137 |
| tape_sells | 0.0136 |
| tape_sol_out | 0.0133 |
| launch_sol_in_1s | 0.0105 |
| tape_price_30s_ago_sol | 0.0097 |
| tape_secs_since_last_trade | 0.0094 |
| tape_largest_buy_sol | 0.0089 |
| holders_top1_share | 0.0075 |
| coin_age_slots | 0.0072 |
| launch_sniper_share | 0.0066 |
| tape_buyers | 0.0064 |
| coin_ticker_len | 0.0064 |
| tape_sellers | 0.0063 |
| coin_age_s | 0.0062 |
| holders_creator_share | 0.0062 |
| launch_sol_in_5s | 0.0061 |
