# Candidate columns: market,dev_sold,snipers_left,price_path,bundles,fresh,koth,kol,smart,themes

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.5 |               79.5 |                     79.2 |        8.8 |              7.5 |            1378 |
| 5yrg    |        63.8 |              62.3 |               55   |                     54   |        9.4 |              8.2 |             352 |
| 3pwx    |        83.4 |              82.5 |               89.5 |                     89.5 |        6.9 |              7   |             670 |
| 3vun    |        72   |              72.7 |               55.9 |                     56.8 |        9.6 |              7.8 |            1375 |
| pxgq    |        53.5 |              54.3 |               57.9 |                     59.2 |        6.9 |              7.5 |            1191 |
| truno   |        87.5 |              87.3 |               71.4 |                     69.9 |       12.9 |             13.8 |            1249 |
| cented  |        81   |              81.9 |               69.6 |                     70   |        6.5 |              7.1 |            1266 |
| tried   |        92.7 |              85.4 |               88.2 |                     85.4 |        4.9 |             22   |              41 |
| sneakky |        83.9 |              82.8 |               71.4 |                     73.1 |        3.4 |              8.6 |              58 |
| mean    |        78.5 |              77.5 |               70.9 |                     70.8 |        7.7 |              9.9 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                      |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:---------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| bundle_shared_max    |           1     |            1     |         0.446 |          0.214 |       0.589 |
| bundled_buyers       |           1     |            1     |         0.202 |          0.101 |       0.515 |
| bundled_share        |           0.885 |            0.458 |         0.048 |          0.052 |       0.715 |
| buy_share_5m         |           0.814 |            0.928 |         0.633 |          0.624 |       0.587 |
| desc_ai              |           1     |            1     |         0.027 |          0.025 |       0.506 |
| desc_cjk             |           1     |            1     |         0     |          0.002 |       0.501 |
| desc_community       |           1     |            1     |         0.007 |          0.019 |       0.507 |
| desc_cto             |           1     |            1     |         0     |          0     |       0.5   |
| desc_has_link        |           1     |            1     |         0.095 |          0.059 |       0.519 |
| desc_promise         |           1     |            1     |         0.011 |          0.017 |       0.504 |
| dev_secs_since_sell  |           0.297 |            0.357 |      2281.44  |        490.53  |       0.529 |
| dev_sells            |           0.997 |            1     |         1.253 |          0.711 |       0.527 |
| dev_sold_any         |           1     |            1     |         0.297 |          0.357 |       0.532 |
| dev_sold_share       |           0.728 |            0.85  |         0.374 |          0.397 |       0.57  |
| drawdown_5m          |           0.683 |            0.83  |        -0.22  |         -0.266 |       0.6   |
| fresh_buyers         |           1     |            1     |         3.971 |          1.015 |       0.683 |
| fresh_share          |           0.774 |            0.6   |         0.134 |          0.209 |       0.611 |
| funded_by_creator    |           1     |            1     |         0.045 |          0.026 |       0.506 |
| kol_big_buy          |           0.649 |            0.194 |         0.001 |          0     |       0.692 |
| kol_buyers_30s       |           1     |            1     |         0.002 |          0     |       0.501 |
| kol_first_buyers     |           1     |            1     |         0     |          0     |       0.5   |
| kol_prev_buy         |           1     |            1     |         0     |          0     |       0.5   |
| koth_hot_coins       |           1     |            1     |       811.847 |        812.539 |       0.501 |
| koth_is_king         |           1     |            1     |         0.001 |          0     |       0.5   |
| koth_rank            |           1     |            1     |        19.991 |         20.84  |       0.538 |
| launch_buyers        |           1     |            1     |         4.068 |          1.673 |       0.759 |
| mkt_active_coins_30s |           1     |            1     |       294.573 |        294.732 |       0.501 |
| mkt_rank_buyers_30s  |           1     |            1     |        15.773 |         20.268 |       0.674 |
| mkt_rank_buys_5s     |           1     |            1     |        14.764 |         20.086 |       0.694 |
| name_all_caps        |           1     |            1     |         0.094 |          0.215 |       0.561 |
| name_cjk             |           1     |            1     |         0     |          0     |     nan     |
| name_has_digit       |           1     |            1     |         0.031 |          0.044 |       0.507 |
| name_has_emoji       |           1     |            1     |         0     |          0     |     nan     |
| name_theme           |           0     |            0     |       nan     |        nan     |     nan     |
| name_theme_dist      |           1     |            1     |         0.776 |          0.776 |       0.518 |
| name_words           |           1     |            1     |         1.791 |          1.827 |       0.518 |
| range_5m             |           0.683 |            0.83  |         2.058 |         26.227 |       0.596 |
| recent_buyers        |           1     |            1     |        29.044 |          5.235 |       0.752 |
| ret_1m               |           0.347 |            0.359 |         0.308 |         -0.036 |       0.564 |
| ret_5m               |           0.144 |            0.103 |         0.686 |         -0.007 |       0.534 |
| secs_since_high_5m   |           0.814 |            0.928 |        58.087 |         63.05  |       0.673 |
| sib_copies_6h        |           1     |            1     |        13.726 |         13.207 |       0.551 |
| sib_hotter_copy      |           1     |            1     |         0.103 |          0.088 |       0.515 |
| smart_big_buy        |           0.649 |            0.194 |         0.06  |          0.023 |       0.73  |
| smart_buyers_30s     |           1     |            1     |         0.733 |          0.15  |       0.672 |
| smart_first_buyers   |           1     |            1     |         0.884 |          0.27  |       0.682 |
| smart_prev_buy       |           1     |            1     |         0.034 |          0.028 |       0.506 |
| snipers              |           0.997 |            1     |         4.069 |          1.673 |       0.757 |
| snipers_left_share   |           0.883 |            0.458 |         0.27  |          0.263 |       0.729 |
| snipers_supply_share |           0.997 |            1     |         0.042 |          0.02  |       0.661 |
| ticker_is_name       |           1     |            1     |         0.405 |          0.351 |       0.528 |
| trades_5m            |           0.814 |            0.928 |       266.586 |         57.959 |       0.711 |
