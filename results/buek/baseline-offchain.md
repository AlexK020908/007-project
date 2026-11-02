# XGBoost baseline: buek (hidden: offchain)

Trained on 45174 rows (4168 buys); scored on 32560 held-out rows (2969 buys) from 2 held-out weeks it never saw.

Set aside before anything: 446 of 7583 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 5580 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.997 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (2969 moments) |
| AUC | 0.9993 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.9956 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3305 and picks the bought coin 0.0664 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| lead_prev_slots_before | 0.9752 | lower |
| tape_sol_in_5s | 0.965 | higher |
| lead_prev_wallet_followed | 0.9374 | higher |
| lead_big_sol | 0.9311 | higher |
| lead_same_block_sol | 0.9287 | higher |
| tape_curve_tokens_out | 0.926 | higher |
| tape_curve_progress | 0.926 | higher |
| lead_same_block_buys | 0.9226 | higher |
| tape_sol_in_30s | 0.9203 | higher |
| tape_secs_since_last_trade | 0.9152 | lower |
| holders_top10_share | 0.9152 | higher |
| lead_big_wallet_followed | 0.9141 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| lead_big_sol | 0.3913 |
| lead_prev_slots_before | 0.2835 |
| tape_sol_in_5s | 0.0454 |
| lead_prev_wallet_followed | 0.0229 |
| coin_mayhem | 0.0211 |
| lead_big_wallet_followed | 0.0154 |
| lead_same_block_sol | 0.0136 |
| lead_same_block_buys | 0.0127 |
| tape_curve_tokens_out | 0.0103 |
| tape_secs_since_last_trade | 0.0081 |
| tape_curve_progress | 0.008 |
| who_known_buyers | 0.005 |
| tape_mcap_sol | 0.005 |
| tape_price_first_sol | 0.0048 |
| tape_traders | 0.0047 |
| holders | 0.0046 |
| lead_prev_places_before | 0.0043 |
| who_secs_since_known_buy | 0.0042 |
| tape_price_sol | 0.0041 |
| lead_big_slots_before | 0.004 |
| tape_price_30s_ago_sol | 0.0036 |
| creator_prior_hit_2x | 0.0035 |
| creator_coins_bought_before | 0.0034 |
| tape_buyers | 0.0032 |
| tape_change_30s | 0.0031 |
