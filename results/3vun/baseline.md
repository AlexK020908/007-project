# XGBoost baseline: 3vun

Trained on 19381 rows (1762 buys); scored on 15125 held-out rows (1375 buys) from 2 held-out weeks it never saw.

Set aside before anything: 436 of 3573 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 43715 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.7196 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1375 moments) |
| AUC | 0.9519 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.6754 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4434 and picks the bought coin 0.096 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| holders | 0.8639 | higher |
| tape_buyers | 0.8404 | higher |
| tape_traders | 0.8401 | higher |
| tape_curve_tokens_out | 0.8351 | higher |
| tape_curve_progress | 0.8349 | higher |
| tape_price_sol | 0.8346 | higher |
| tape_mcap_sol | 0.8346 | higher |
| tape_change_since_first | 0.8324 | higher |
| tape_sol_in | 0.8205 | higher |
| tape_sol_out | 0.8204 | higher |
| tape_sol_in_30s | 0.8192 | higher |
| tape_sellers | 0.819 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_curve_tokens_out | 0.1265 |
| holders | 0.1151 |
| tape_on_amm | 0.0451 |
| tape_change_since_first | 0.0431 |
| tape_buyers_30s | 0.0366 |
| tape_mcap_sol | 0.0283 |
| holders_top10_share | 0.0272 |
| coin_mayhem | 0.0247 |
| holders_top1_share | 0.0227 |
| creator_coins_bought_before | 0.0196 |
| tape_price_30s_ago_sol | 0.0174 |
| tape_sol_in_30s | 0.0173 |
| launch_sol_in_1s | 0.0132 |
| tape_sol_out | 0.0128 |
| coin_quote_to_sol | 0.0115 |
| tape_sellers | 0.0106 |
| waiters_failed_wallets | 0.0106 |
| tape_price_sol | 0.0105 |
| tape_sol_in | 0.0104 |
| tape_change_30s | 0.0102 |
| tape_sol_out_30s | 0.0102 |
| creator_prior_coins | 0.0099 |
| info_tweet_author_bought_before | 0.0095 |
| lead_prev_slots_before | 0.0093 |
| tape_curve_progress | 0.0089 |
