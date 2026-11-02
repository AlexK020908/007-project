# XGBoost baseline: pxgq (hidden: offchain)

Trained on 27296 rows (2483 buys); scored on 13101 held-out rows (1191 buys) from 2 held-out weeks it never saw.

Set aside before anything: 2165 of 5839 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 86304 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.5239 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (1191 moments) |
| AUC | 0.8761 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.469 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4727 and picks the bought coin 0.0688 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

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
| holders | 0.2247 |
| tape_curve_progress | 0.0842 |
| coin_mayhem | 0.0418 |
| holders_top10_share | 0.0293 |
| tape_mcap_sol | 0.0291 |
| holders_top1_share | 0.0225 |
| tape_curve_tokens_out | 0.0218 |
| tape_price_sol | 0.018 |
| tape_buyers_30s | 0.0177 |
| tape_sol_in_30s | 0.017 |
| creator_coins_bought_before | 0.0167 |
| tape_change_30s | 0.0166 |
| launch_sol_in_1s | 0.0145 |
| creator_prior_hit_2x | 0.0143 |
| tape_price_30s_ago_sol | 0.0137 |
| waiters_failed_wallets | 0.0135 |
| tape_change_since_first | 0.0128 |
| lead_prev_wallet_followed | 0.0126 |
| tape_secs_since_first_trade | 0.012 |
| tape_sol_out_30s | 0.0107 |
| tape_traders | 0.0102 |
| creator_prior_coins | 0.0098 |
| trend_same_ticker_6h | 0.0097 |
| lead_prev_slots_before | 0.0092 |
| coin_age_s | 0.0092 |
