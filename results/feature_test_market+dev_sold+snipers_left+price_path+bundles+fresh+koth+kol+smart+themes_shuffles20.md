# Candidate columns: market,dev_sold,snipers_left,price_path,bundles,fresh,koth,kol,smart,themes

Wallets: human. Held-out time; percent; shuffled scores are means over 20 shufflings.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| tried   |        92.7 |              85.4 |               87.1 |                     84.4 |        5.6 |              6.5 |              41 |
| sneakky |        84.5 |              81   |               71.2 |                     72.3 |        4.9 |              6.6 |              58 |
| mean    |        88.6 |              83.2 |               79.2 |                     78.3 |        5.3 |              6.5 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                      |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:---------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| bundle_shared_max    |           1     |            1     |         0.403 |          0.223 |       0.577 |
| bundled_buyers       |           1     |            1     |         0.155 |          0.136 |       0.511 |
| bundled_share        |           0.899 |            0.487 |         0.034 |          0.068 |       0.705 |
| buy_share_5m         |           0.42  |            0.86  |         0.604 |          0.573 |       0.689 |
| desc_ai              |           1     |            1     |         0.035 |          0.022 |       0.507 |
| desc_cjk             |           1     |            1     |         0     |          0.003 |       0.502 |
| desc_community       |           1     |            1     |         0.011 |          0.013 |       0.504 |
| desc_cto             |           1     |            1     |         0     |          0     |     nan     |
| desc_has_link        |           1     |            1     |         0.117 |          0.063 |       0.527 |
| desc_promise         |           1     |            1     |         0.01  |          0.015 |       0.505 |
| dev_secs_since_sell  |           0.344 |            0.424 |      6690.73  |       1353.87  |       0.529 |
| dev_sells            |           0.996 |            1     |         2.255 |          1.029 |       0.553 |
| dev_sold_any         |           1     |            1     |         0.344 |          0.424 |       0.54  |
| dev_sold_share       |           0.801 |            0.896 |         0.397 |          0.446 |       0.566 |
| drawdown_5m          |           0.355 |            0.768 |        -0.193 |         -0.28  |       0.709 |
| fresh_buyers         |           1     |            1     |         5.45  |          0.785 |       0.609 |
| fresh_share          |           0.429 |            0.464 |         0.146 |          0.196 |       0.554 |
| funded_by_creator    |           1     |            1     |         0.049 |          0.043 |       0.507 |
| kol_big_buy          |           0.805 |            0.181 |         0.003 |          0     |       0.784 |
| kol_buyers_30s       |           1     |            1     |         0.006 |          0     |       0.506 |
| kol_first_buyers     |           1     |            1     |         0     |          0     |     nan     |
| kol_prev_buy         |           1     |            1     |         0     |          0     |     nan     |
| koth_hot_coins       |           1     |            1     |       874.636 |        874.658 |       0.5   |
| koth_is_king         |           1     |            1     |         0.002 |          0.001 |       0.501 |
| koth_rank            |           1     |            1     |        17.97  |         20.807 |       0.614 |
| launch_buyers        |           1     |            1     |         4.333 |          1.996 |       0.741 |
| mkt_active_coins_30s |           1     |            1     |       306.231 |        306.253 |       0.5   |
| mkt_rank_buyers_30s  |           1     |            1     |        11.409 |         20.298 |       0.789 |
| mkt_rank_buys_5s     |           1     |            1     |        11.516 |         20.23  |       0.784 |
| name_all_caps        |           1     |            1     |         0.092 |          0.191 |       0.55  |
| name_cjk             |           1     |            1     |         0     |          0     |     nan     |
| name_has_digit       |           1     |            1     |         0.028 |          0.047 |       0.509 |
| name_has_emoji       |           1     |            1     |         0     |          0     |     nan     |
| name_theme           |           0     |            0     |       nan     |        nan     |     nan     |
| name_theme_dist      |           1     |            1     |         0.776 |          0.777 |       0.522 |
| name_words           |           1     |            1     |         1.742 |          1.887 |       0.53  |
| range_5m             |           0.355 |            0.768 |         3.709 |         39.192 |       0.631 |
| recent_buyers        |           1     |            1     |        35.133 |          3.915 |       0.583 |
| ret_1m               |           0.223 |            0.476 |         0.778 |         -0.057 |       0.595 |
| ret_5m               |           0.133 |            0.191 |         1.143 |         -0.023 |       0.52  |
| secs_since_high_5m   |           0.42  |            0.86  |        56.464 |         86.019 |       0.786 |
| sib_copies_6h        |           1     |            1     |        19.131 |         13.246 |       0.632 |
| sib_hotter_copy      |           1     |            1     |         0.073 |          0.099 |       0.513 |
| smart_big_buy        |           0.805 |            0.181 |         0.039 |          0.023 |       0.813 |
| smart_buyers_30s     |           1     |            1     |         0.56  |          0.13  |       0.672 |
| smart_first_buyers   |           1     |            1     |         1.122 |          0.396 |       0.693 |
| smart_prev_buy       |           1     |            1     |         0.028 |          0.038 |       0.506 |
| snipers              |           0.996 |            1     |         4.349 |          1.996 |       0.74  |
| snipers_left_share   |           0.899 |            0.487 |         0.207 |          0.191 |       0.729 |
| snipers_supply_share |           0.996 |            1     |         0.038 |          0.025 |       0.639 |
| ticker_is_name       |           1     |            1     |         0.395 |          0.34  |       0.527 |
| trades_5m            |           0.424 |            0.86  |       460.018 |         74.591 |       0.605 |
