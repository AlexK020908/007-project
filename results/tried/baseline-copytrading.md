# XGBoost baseline: tried (hidden: copytrading)

Trained on 1110 rows (101 buys); scored on 451 held-out rows (41 buys) from 2 held-out weeks it never saw.

Set aside before anything: 57 of 199 buys whose coin no skipped coin could resemble (launch not on record, or older than the oldest skipped coin, 85907 s).

| Score on held-out time | Value | What it means |
|---|---|---|
| Picks the bought coin | 0.9268 | out of each buy and the coins skipped at that moment, how often the bought one scores highest (41 moments) |
| AUC | 0.9866 | 0.5 is chance, 1.0 is perfect |
| Average precision | 0.8908 | chance is about 0.091 |

**Leakage test:** trained on shuffled answers, the same model gets AUC 0.4566 and picks the bought coin 0.0732 of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real signal is strong: most shuffled "buys" are really skipped coins, so the model learns what skipped coins look like.

## Single columns that separate bought from skipped on their own

AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).

| Column | AUC alone | Bought coins have it |
|---|---|---|
| tape_sol_in_5s | 0.9389 | higher |
| tape_sol_in_30s | 0.9389 | higher |
| tape_buys_5s | 0.9309 | higher |
| tape_buyers_30s | 0.9296 | higher |
| tape_buys_30s | 0.9253 | higher |
| tape_sol_out_30s | 0.922 | higher |
| holders | 0.9146 | higher |
| tape_sells_30s | 0.9059 | higher |
| tape_price_sol | 0.9037 | higher |
| tape_mcap_sol | 0.9037 | higher |
| tape_secs_since_last_trade | 0.9031 | lower |
| tape_change_since_first | 0.9016 | higher |

## Columns that matter most

| Column | Share of the model's gain |
|---|---|
| tape_sol_in_5s | 0.1522 |
| tape_sol_in_30s | 0.0869 |
| holders | 0.0589 |
| tape_curve_progress | 0.0489 |
| tape_curve_tokens_out | 0.0346 |
| tape_change_since_first | 0.0336 |
| tape_price_sol | 0.0332 |
| tape_sol_out | 0.029 |
| holders_60s_ago | 0.0286 |
| tape_mcap_sol | 0.0261 |
| tape_traders | 0.0222 |
| tape_price_max_sol | 0.0181 |
| tape_secs_since_first_trade | 0.0175 |
| coin_age_s | 0.0168 |
| holders_creator_share_60s_ago | 0.0158 |
| tape_buyers | 0.0151 |
| creator_launches_24h | 0.015 |
| creator_prior_hit_5x | 0.0142 |
| tape_sellers | 0.0141 |
| creator_launches_7d | 0.013 |
| tape_largest_buy_sol | 0.0128 |
| holders_top10_share | 0.0126 |
| launch_snipers | 0.012 |
| vamp_rising_similar | 0.0118 |
| tape_secs_since_last_trade | 0.0107 |
