# XGBoost baseline: 5yrg (hidden: offchain)

Trained on 6083 rows (553 buys); scored on 3872 held-out rows (352 buys) from 2 held-out weeks it never saw.

Set aside before anything: 516 of 1421 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86357 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.6335 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (352 moments) |
| AUC | 0.9102 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.58 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4553 and picks the bought coin 0.0994 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| holders | 0.1454 |
| tape_change_since_first | 0.0582 |
| launch_sol_in_1s | 0.0297 |
| tape_sellers | 0.0279 |
| holders_top10_share | 0.0259 |
| tape_price_30s_ago_sol | 0.0258 |
| tape_curve_tokens_out | 0.0238 |
| coin_mayhem | 0.018 |
| tape_price_sol | 0.0176 |
| tape_buys_30s | 0.0151 |
| coin_quote_to_sol | 0.0149 |
| tape_sol_in_30s | 0.0145 |
| launch_sol_in_5s | 0.0141 |
| creator_prior_coins | 0.0137 |
| habit_new_coins_1h | 0.0136 |
| tape_sol_out_30s | 0.0134 |
| lead_same_block_buys | 0.0128 |
| coin_age_slots | 0.0124 |
| tape_secs_since_first_trade | 0.0121 |
| tape_buyers_30s | 0.0118 |
| tape_buyers | 0.0118 |
| launch_sniper_share | 0.0114 |
| holders_top1_share | 0.0109 |
| tape_traders | 0.0108 |
| tape_sol_in_5s | 0.0108 |
