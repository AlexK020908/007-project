# XGBoost baseline: 5yrg

Trained on 6083 rows (553 buys); scored on 3872 held-out rows (352 buys) from 2 held-out weeks it never saw.

Set aside before anything: 516 of 1421 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86357 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.6307 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (352 moments) |
| AUC | 0.9116 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.5882 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4425 and picks the bought coin 0.0938 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| holders | 0.842 | higher |
| tape_buyers | 0.8236 | higher |
| tape_traders | 0.8229 | higher |
| tape_sellers | 0.8183 | higher |
| tape_sol_out | 0.8154 | higher |
| holders_60s_ago | 0.8101 | higher |
| tape_change_since_first | 0.8072 | higher |
| tape_price_sol | 0.802 | higher |
| tape_mcap_sol | 0.802 | higher |
| waiters_failed_wallets | 0.7982 | higher |
| tape_curve_progress | 0.7967 | higher |
| tape_sol_in | 0.7954 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| holders | 0.1532 |
| tape_change_since_first | 0.045 |
| tape_mcap_sol | 0.0443 |
| launch_sol_in_1s | 0.0323 |
| tape_price_30s_ago_sol | 0.027 |
| holders_top10_share | 0.0233 |
| tape_sellers | 0.0201 |
| coin_mayhem | 0.0171 |
| tape_buyers | 0.017 |
| coin_quote_to_sol | 0.0162 |
| tape_sol_out_30s | 0.0155 |
| tape_buyers_30s | 0.015 |
| launch_sol_in_5s | 0.0145 |
| habit_new_coins_1h | 0.0134 |
| tape_sol_in_30s | 0.013 |
| creator_prior_coins | 0.0128 |
| coin_age_slots | 0.012 |
| tape_secs_since_first_trade | 0.011 |
| waiters_failed_wallets | 0.0109 |
| launch_sniper_share | 0.0105 |
| creator_prior_hit_2x | 0.0102 |
| tape_buys_30s | 0.0102 |
| coin_cashback | 0.0101 |
| tape_drawdown_from_max | 0.01 |
| coin_age_s | 0.0099 |
