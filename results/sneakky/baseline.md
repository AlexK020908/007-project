# XGBoost baseline: sneakky

Trained on 2156 rows (196 buys); scored on 638 held-out rows (58 buys) from 2 held-out weeks it never saw.

Set aside before anything: 105 of 359 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86383 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8448 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (58 moments) |
| AUC | 0.9732 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.769 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3743 and picks the bought coin 0.0345 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| tape_mcap_sol | 0.2005 |
| holders | 0.1112 |
| tape_change_since_first | 0.0883 |
| tape_price_sol | 0.0671 |
| lead_big_places_before | 0.0371 |
| tape_sol_in_30s | 0.0286 |
| tape_curve_tokens_out | 0.0254 |
| holders_top10_share | 0.0236 |
| tape_sol_out_30s | 0.0208 |
| tape_curve_progress | 0.0175 |
| tape_sells | 0.0143 |
| lead_big_sol | 0.0141 |
| lead_same_block_sol | 0.0125 |
| tape_buyers | 0.0124 |
| lead_big_wallet_followed | 0.011 |
| tape_traders | 0.0108 |
| waiters_secs_since_first_fail | 0.0096 |
| who_known_buyers | 0.0094 |
| waiters_failed_wallets | 0.0088 |
| launch_sol_in_1s | 0.0084 |
| who_secs_since_known_buy | 0.0083 |
| who_known_buyers_30s | 0.0082 |
| tape_largest_buy_sol | 0.0077 |
| lead_prev_wallet_followed | 0.0077 |
| holders_top1_share | 0.0074 |
