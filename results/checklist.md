# A checklist learned without a language model

Up to 10 single-column signs per wallet, chosen greedily on the training weeks; a coin's score is the
number of signs it shows. Held-out weeks. *Each coin alone*: yes when the score reaches the first threshold.
*One pick*: the top-scoring coin of each moment, when it reaches the second (ties: the column named).

| wallet | kind | signs | each coin alone P / R (F1) | one pick P / R (F1) | thresholds | tie |
|---|---|---|---|---|---|---|
| decu | human | 10 | 67% / 79% (72%) | 83% / 83% (83%) | 7+ alone, 3+ to pick | tape_sol_in_5s |
| 5yrg | human | 10 | 62% / 40% (49%) | 67% / 61% (63%) | 8+ alone, 6+ to pick | holders |
| 3pwx | human | 10 | 58% / 54% (56%) | 64% / 64% (64%) | 7+ alone, 4+ to pick | tape_trades |
| 3vun | human | 10 | 49% / 66% (56%) | 60% / 59% (60%) | 8+ alone, 6+ to pick | tape_trades |
| pxgq | human | 10 | 30% / 42% (35%) | 32% / 32% (32%) | 7+ alone, 5+ to pick | tape_change_30s |
| truno | human | 10 | 74% / 71% (73%) | 82% / 82% (82%) | 7+ alone, 1+ to pick | tape_mcap_sol |
| buek | copytrader | 7 | 99% / 88% (93%) | 99% / 99% (99%) | 6+ alone, 1+ to pick | tape_largest_buy_sol |
| cented | human | 10 | 63% / 58% (61%) | 72% / 73% (73%) | 7+ alone, 3+ to pick | tape_sol_in_5s |
| fhbh | copytrader | 10 | 84% / 94% (89%) | 96% / 96% (96%) | 7+ alone, 1+ to pick | tape_largest_buy_sol |
| 9qz7 | bot | 10 | 90% / 97% (93%) | 99% / 99% (99%) | 5+ alone, 1+ to pick | tape_buys_5s |
| tried | human | 10 | 72% / 63% (68%) | 89% / 78% (83%) | 7+ alone, 6+ to pick | tape_sol_in_5s |
| sneakky | human | 10 | 69% / 74% (72%) | 83% / 83% (83%) | 8+ alone, 4+ to pick | tape_trades |
| *mean, bot* | (1) | | 90% / 97% (93%) | 99% / 99% (99%) | | |
| *mean, copytrader* | (2) | | 92% / 91% (91%) | 97% / 97% (97%) | | |
| *mean, human* | (9) | | 60% / 61% (60%) | 70% / 68% (69%) | | |

## The signs

**decu**: tape_sol_in_5s >= 0.94 (87% of buys, 13% of skipped); creator_coins_bought_before >= 2 (61% of buys, 11% of skipped); holders >= 9 (87% of buys, 14% of skipped); waiters_failed_txs >= 19 (88% of buys, 30% of skipped); lead_big_slots_before >= 0 (84% of buys, 22% of skipped); tape_mcap_sol >= 41 (88% of buys, 18% of skipped); tape_sol_out_30s >= 2.9 (92% of buys, 24% of skipped); coin_age_slots < 47 (50% of buys, 22% of skipped); holders_60s_ago >= 12 (20% of buys, 4% of skipped); tape_sol_out >= 7.1 (85% of buys, 24% of skipped)

**5yrg**: holders >= 24 (84% of buys, 25% of skipped); tape_sol_out_30s >= 1.7 (69% of buys, 21% of skipped); waiters_secs_since_first_fail >= 200 (77% of buys, 33% of skipped); waiters_failed_txs >= 7 (82% of buys, 42% of skipped); tape_buys_30s >= 11 (65% of buys, 21% of skipped); holders_top10_share >= 0.14 (88% of buys, 36% of skipped); creator_prior_coins >= 26 (56% of buys, 44% of skipped); tape_secs_since_first_trade >= 340 (75% of buys, 37% of skipped); lead_big_sol >= 0.034 (48% of buys, 12% of skipped); vamp_best_similarity < 0.68 (63% of buys, 51% of skipped)

**3pwx**: lead_same_block_sol >= 0.043 (36% of buys, 2% of skipped); tape_buyers >= 27 (84% of buys, 20% of skipped); creator_coins_bought_before >= 1 (62% of buys, 11% of skipped); lead_big_places_before >= 1 (33% of buys, 1% of skipped); holders >= 8 (86% of buys, 20% of skipped); info_tweet_age_s < 310 (88% of buys, 28% of skipped); tape_drawdown_from_max < -0.061 (89% of buys, 57% of skipped); tape_secs_since_last_trade < 5 (84% of buys, 39% of skipped); lead_prev_sol >= 0.097 (71% of buys, 37% of skipped); vamp_rising_similar < 2 (91% of buys, 80% of skipped)

**3vun**: holders >= 10 (88% of buys, 24% of skipped); tape_change_30s >= 0.02 (55% of buys, 13% of skipped); creator_coins_bought_before >= 1 (44% of buys, 12% of skipped); tape_mcap_sol >= 40 (84% of buys, 24% of skipped); vamp_best_similarity < 0.92 (85% of buys, 71% of skipped); tape_buyers_30s >= 4 (81% of buys, 26% of skipped); waiters_secs_since_first_fail >= 33 (87% of buys, 44% of skipped); creator_launches_7d < 220 (91% of buys, 84% of skipped); waiters_failed_wallets >= 5 (77% of buys, 27% of skipped); tape_drawdown_from_max >= -0.66 (95% of buys, 78% of skipped)

**pxgq**: holders >= 6 (83% of buys, 32% of skipped); tape_change_30s >= 0.013 (46% of buys, 13% of skipped); creator_coins_bought_before >= 1 (43% of buys, 13% of skipped); tape_change_since_first >= 0.051 (84% of buys, 36% of skipped); waiters_secs_since_first_fail >= 20 (84% of buys, 45% of skipped); meta_best_similarity_6h < 0.96 (59% of buys, 47% of skipped); tape_buyers_30s >= 4 (71% of buys, 27% of skipped); tape_secs_since_first_trade >= 99 (65% of buys, 43% of skipped); tape_sol_out_30s >= 0.54 (72% of buys, 31% of skipped); vamp_best_similarity < 0.89 (83% of buys, 71% of skipped)

**truno**: holders >= 10 (92% of buys, 13% of skipped); creator_coins_bought_before >= 1 (74% of buys, 13% of skipped); tape_buys_5s >= 3 (90% of buys, 21% of skipped); tape_sol_out_30s >= 3.9 (92% of buys, 18% of skipped); tape_mcap_sol >= 41 (93% of buys, 18% of skipped); info_tweet_age_s < 190 (89% of buys, 27% of skipped); coin_age_slots < 62 (53% of buys, 28% of skipped); holders_60s_ago >= 14 (21% of buys, 3% of skipped); who_secs_since_known_buy >= 1 (20% of buys, 1% of skipped); waiters_failed_wallets >= 4 (87% of buys, 20% of skipped)

**buek**: lead_same_block_sol >= 0.036 (86% of buys, 2% of skipped); lead_prev_wallet_followed >= 1 (88% of buys, 4% of skipped); lead_big_sol >= 0.78 (97% of buys, 4% of skipped); lead_big_wallet_followed >= 1 (84% of buys, 7% of skipped); coin_mayhem < 1 (100% of buys, 72% of skipped); lead_prev_slots_before < 2 (99% of buys, 9% of skipped); tape_curve_tokens_out >= 1.3e+08 (95% of buys, 18% of skipped)

**cented**: tape_sol_in_5s >= 1.6 (85% of buys, 13% of skipped); creator_coins_bought_before >= 1 (69% of buys, 19% of skipped); tape_secs_since_first_trade < 11 (76% of buys, 23% of skipped); holders >= 4 (83% of buys, 28% of skipped); tape_mcap_sol >= 34 (88% of buys, 29% of skipped); lead_big_wallet_followed >= 1 (19% of buys, 9% of skipped); coin_mayhem < 1 (100% of buys, 74% of skipped); coin_age_slots < 39 (77% of buys, 25% of skipped); tape_price_30s_ago_sol >= 6.8e-08 (9% of buys, 2% of skipped); info_tweet_author_bought_before >= 0 (84% of buys, 43% of skipped)

**fhbh**: lead_same_block_sol >= 0.00091 (77% of buys, 3% of skipped); lead_big_sol >= 0.22 (94% of buys, 8% of skipped); lead_prev_wallet_followed >= 1 (56% of buys, 7% of skipped); lead_prev_slots_before < 2 (95% of buys, 9% of skipped); coin_quote_to_sol < 1 (49% of buys, 10% of skipped); lead_prev_sol >= 0.36 (85% of buys, 24% of skipped); tape_secs_since_last_trade < 1 (95% of buys, 17% of skipped); waiters_failed_txs < 42 (91% of buys, 84% of skipped); coin_mayhem < 1 (100% of buys, 71% of skipped); tape_buys_5s >= 1 (100% of buys, 43% of skipped)

**9qz7**: lead_big_places_before < 620 (74% of buys, 2% of skipped); lead_big_sol >= 0.49 (93% of buys, 5% of skipped); lead_prev_wallet_followed >= 1 (73% of buys, 5% of skipped); lead_big_slots_before < 2 (97% of buys, 6% of skipped); coin_age_s < 2 (68% of buys, 3% of skipped); lead_prev_slots_before < 2 (100% of buys, 9% of skipped); coin_mayhem < 1 (100% of buys, 66% of skipped); lead_big_wallet_followed >= 4 (54% of buys, 0% of skipped); holders_60s_ago >= 4 (11% of buys, 5% of skipped); tape_trades < 6 (62% of buys, 40% of skipped)

**tried**: lead_big_sol >= 0.25 (81% of buys, 6% of skipped); waiters_failed_wallets >= 8 (94% of buys, 25% of skipped); tape_sol_in_30s >= 6.6 (89% of buys, 13% of skipped); tape_sol_in >= 72 (88% of buys, 19% of skipped); creator_prior_completed >= 3 (76% of buys, 27% of skipped); tape_change_30s >= 0.013 (55% of buys, 11% of skipped); tape_sol_in_5s >= 0.44 (91% of buys, 13% of skipped); creator_coins_bought_before >= 1 (30% of buys, 6% of skipped); tape_change_since_first >= 0.66 (93% of buys, 18% of skipped); tape_drawdown_from_max < -0.02 (95% of buys, 67% of skipped)

**sneakky**: tape_sol_out_30s >= 3.5 (83% of buys, 14% of skipped); tape_curve_progress >= 0.58 (94% of buys, 24% of skipped); waiters_failed_wallets >= 14 (83% of buys, 20% of skipped); tape_change_30s >= 0.016 (62% of buys, 13% of skipped); lead_big_sol >= 0.013 (74% of buys, 14% of skipped); tape_price_30s_ago_sol >= 9.3e-08 (90% of buys, 20% of skipped); holders_top10_share >= 0.18 (96% of buys, 34% of skipped); waiters_failed_txs >= 10 (92% of buys, 46% of skipped); tape_on_amm >= 1 (71% of buys, 18% of skipped); vamp_rising_similar < 2 (87% of buys, 79% of skipped)

