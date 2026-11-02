# XGBoost baseline: truno (hidden: offchain)

Trained on 49385 rows (4551 buys); scored on 13721 held-out rows (1249 buys) from 2 held-out weeks it never saw.

Set aside before anything: 329 of 6129 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 480 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8751 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1249 moments) |
| AUC | 0.9844 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8406 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.3967 and picks the bought coin 0.1089 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_buyers_30s | 0.9443 | higher |
| holders | 0.9416 | higher |
| tape_sol_in_30s | 0.9392 | higher |
| tape_curve_tokens_out | 0.9314 | higher |
| tape_curve_progress | 0.9314 | higher |
| tape_sol_out_30s | 0.9262 | higher |
| tape_buys_30s | 0.9228 | higher |
| tape_price_30s_ago_sol | 0.9204 | higher |
| tape_buyers | 0.9195 | higher |
| tape_traders | 0.9193 | higher |
| tape_sol_in | 0.9184 | higher |
| tape_sol_in_5s | 0.9177 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_curve_tokens_out | 0.2319 |
| tape_curve_progress | 0.1612 |
| tape_buyers_30s | 0.1092 |
| holders | 0.0864 |
| tape_sol_out_30s | 0.0541 |
| tape_sol_in_30s | 0.0418 |
| coin_mayhem | 0.015 |
| creator_coins_bought_before | 0.0127 |
| tape_price_sol | 0.0123 |
| tape_secs_since_last_trade | 0.0113 |
| tape_mcap_sol | 0.0094 |
| waiters_failed_wallets | 0.0093 |
| tape_sol_out | 0.0085 |
| holders_top1_share | 0.0083 |
| waiters_secs_since_first_fail | 0.0078 |
| holders_60s_ago | 0.0078 |
| creator_prior_coins | 0.0074 |
| tape_buys_5s | 0.0072 |
| who_known_buyers | 0.0067 |
| tape_sol_in_5s | 0.0066 |
| tape_secs_since_first_trade | 0.0061 |
| coin_age_slots | 0.0059 |
| tape_price_30s_ago_sol | 0.0055 |
| holders_top10_share | 0.0054 |
| coin_age_s | 0.0054 |
