# XGBoost baseline: truno (hidden: copytrading)

Trained on 49385 rows (4551 buys); scored on 13721 held-out rows (1249 buys) from 2 held-out weeks it never saw.

Set aside before anything: 329 of 6129 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 480 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.8775 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1249 moments) |
| AUC | 0.9848 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8516 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4148 and picks the bought coin 0.1105 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| tape_curve_tokens_out | 0.2398 |
| tape_curve_progress | 0.1725 |
| holders | 0.1009 |
| tape_buyers_30s | 0.0943 |
| tape_sol_out_30s | 0.0495 |
| tape_sol_in_30s | 0.0344 |
| info_twitter_kind | 0.0312 |
| tape_mcap_sol | 0.0174 |
| creator_coins_bought_before | 0.0118 |
| tape_price_sol | 0.0117 |
| tape_sol_in_5s | 0.0105 |
| holders_top1_share | 0.0097 |
| coin_mayhem | 0.0092 |
| info_tweet_age_s | 0.0087 |
| tape_secs_since_last_trade | 0.0081 |
| creator_prior_coins | 0.0075 |
| holders_60s_ago | 0.007 |
| tape_sol_out | 0.0069 |
| tape_buys_5s | 0.0063 |
| coin_age_slots | 0.0063 |
| tape_buys | 0.0062 |
| tape_buyers | 0.0053 |
| tape_price_30s_ago_sol | 0.0053 |
| tape_buys_30s | 0.0051 |
| holders_top10_share | 0.005 |
