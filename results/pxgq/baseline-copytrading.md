# XGBoost baseline: pxgq (hidden: copytrading)

Trained on 27296 rows (2483 buys); scored on 13101 held-out rows (1191 buys) from 2 held-out weeks it never saw.

Set aside before anything: 2165 of 5839 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86304 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.529 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1191 moments) |
| AUC | 0.8813 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.4745 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4936 and picks the bought coin 0.073 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| holders | 0.7917 | higher |
| tape_buyers | 0.7643 | higher |
| tape_traders | 0.7639 | higher |
| tape_curve_tokens_out | 0.7637 | higher |
| tape_curve_progress | 0.7633 | higher |
| tape_price_sol | 0.759 | higher |
| tape_mcap_sol | 0.759 | higher |
| tape_change_since_first | 0.7552 | higher |
| tape_sol_in_30s | 0.7497 | higher |
| tape_buyers_30s | 0.7474 | higher |
| holders_top10_share | 0.7439 | higher |
| tape_sol_in | 0.7429 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| holders | 0.181 |
| tape_curve_progress | 0.0949 |
| coin_mayhem | 0.0509 |
| tape_mcap_sol | 0.0403 |
| holders_top10_share | 0.0304 |
| tape_buyers_30s | 0.0299 |
| tape_curve_tokens_out | 0.0291 |
| creator_coins_bought_before | 0.02 |
| info_twitter_kind | 0.0186 |
| tape_price_30s_ago_sol | 0.0178 |
| holders_top1_share | 0.0177 |
| tape_price_sol | 0.0174 |
| tape_buyers | 0.0171 |
| tape_change_30s | 0.0144 |
| tape_change_since_first | 0.0143 |
| launch_sol_in_1s | 0.0141 |
| creator_prior_hit_2x | 0.0129 |
| tape_sol_out_30s | 0.0127 |
| tape_sellers | 0.0125 |
| tape_sol_in_30s | 0.0125 |
| tape_buys_30s | 0.0119 |
| tape_secs_since_first_trade | 0.0118 |
| tape_drawdown_from_max | 0.0107 |
| creator_prior_coins | 0.0106 |
| coin_age_s | 0.0095 |
