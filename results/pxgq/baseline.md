# XGBoost baseline: pxgq

Trained on 27296 rows (2483 buys); scored on 13101 held-out rows (1191 buys) from 2 held-out weeks it never saw.

Set aside before anything: 2165 of 5839 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86304 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.5424 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1191 moments) |
| AUC | 0.8838 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.4794 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4707 and picks the bought coin 0.0688 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| holders | 0.7917 | higher |
| tape_buyers | 0.7643 | higher |
| tape_traders | 0.7639 | higher |
| tape_curve_tokens_out | 0.7637 | higher |
| tape_curve_progress | 0.7633 | higher |
| waiters_failed_wallets | 0.7619 | higher |
| tape_price_sol | 0.759 | higher |
| tape_mcap_sol | 0.759 | higher |
| tape_change_since_first | 0.7552 | higher |
| tape_sol_in_30s | 0.7497 | higher |
| tape_buyers_30s | 0.7474 | higher |
| holders_top10_share | 0.7439 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| holders | 0.2095 |
| tape_curve_progress | 0.0988 |
| coin_mayhem | 0.0451 |
| holders_top10_share | 0.0352 |
| tape_price_sol | 0.024 |
| holders_top1_share | 0.0185 |
| tape_curve_tokens_out | 0.0177 |
| creator_coins_bought_before | 0.0177 |
| tape_sol_in_30s | 0.0175 |
| tape_buyers_30s | 0.0168 |
| tape_change_30s | 0.016 |
| info_twitter_kind | 0.0158 |
| tape_price_30s_ago_sol | 0.0142 |
| creator_prior_hit_2x | 0.0136 |
| tape_secs_since_first_trade | 0.012 |
| lead_prev_wallet_followed | 0.0119 |
| tape_change_since_first | 0.0117 |
| tape_sol_out_30s | 0.0112 |
| tape_sellers | 0.011 |
| launch_sol_in_1s | 0.0107 |
| waiters_failed_wallets | 0.0102 |
| tape_buys_30s | 0.0101 |
| lead_prev_slots_before | 0.009 |
| habit_median_buy_sol_20 | 0.0089 |
| creator_prior_coins | 0.0089 |
