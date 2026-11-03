# Candidate columns: market,dev_sold,snipers_left,price_path,bundles,fresh,koth,kol,smart,themes,tweet,engagement,fomo_feed

Wallets: human, moments from 2026-10-03. Held-out time; percent.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        87.3 |              88.3 |               76.7 |                     76.9 |       18.8 |             14.1 |             931 |
| 5yrg    |        58.9 |              54.7 |               46.1 |                     44.9 |        4.7 |              3.3 |             214 |
| 3pwx    |        81.9 |              80.2 |               82.4 |                     79.1 |        4.4 |              5.4 |             408 |
| 3vun    |        69.7 |              66.3 |               51.3 |                     50.9 |        7.1 |             10.4 |             986 |
| pxgq    |        53.9 |              51.3 |               58.8 |                     54.9 |       12.2 |             12.3 |             813 |
| truno   |        86.1 |              85.9 |               68.6 |                     68   |        2.6 |              4.1 |             822 |
| cented  |        78.8 |              78.9 |               64.8 |                     64.4 |        6.3 |              8.5 |             764 |
| sneakky |        78.6 |              81   |               57.1 |                     67.3 |        7.1 |              7.1 |              42 |
| mean    |        74.4 |              73.3 |               63.2 |                     63.3 |        7.9 |              8.2 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                        |   filled bought |   filled skipped |     mean bought |    mean skipped |   alone AUC |
|:-----------------------|----------------:|-----------------:|----------------:|----------------:|------------:|
| bundle_shared_max      |           1     |            1     |     0.572       |     0.266       |       0.608 |
| bundled_buyers         |           1     |            1     |     0.281       |     0.107       |       0.523 |
| bundled_share          |           0.9   |            0.5   |     0.064       |     0.05        |       0.706 |
| buy_share_5m           |           0.853 |            0.947 |     0.633       |     0.625       |       0.581 |
| desc_ai                |           1     |            1     |     0.041       |     0.036       |       0.51  |
| desc_cjk               |           1     |            1     |     0.001       |     0.001       |       0.501 |
| desc_community         |           1     |            1     |     0.006       |     0.02        |       0.507 |
| desc_cto               |           1     |            1     |     0           |     0           |       0.5   |
| desc_has_link          |           1     |            1     |     0.083       |     0.058       |       0.514 |
| desc_promise           |           1     |            1     |     0.012       |     0.017       |       0.504 |
| dev_secs_since_sell    |           0.15  |            0.298 |  1125.97        |   326.244       |       0.573 |
| dev_sells              |           0.998 |            1     |     0.435       |     0.5         |       0.574 |
| dev_sold_any           |           1     |            1     |     0.15        |     0.298       |       0.577 |
| dev_sold_share         |           0.569 |            0.758 |     0.22        |     0.374       |       0.629 |
| drawdown_5m            |           0.645 |            0.81  |    -0.213       |    -0.269       |       0.604 |
| eng_likes              |           0.004 |            0.004 |     0           |     0           |     nan     |
| eng_quotes             |           0.004 |            0.004 |     0           |     0           |     nan     |
| eng_replies            |           0.004 |            0.004 |     0.019       |     0.01        |       0.501 |
| eng_reposts            |           0.004 |            0.004 |    94.931       |   192.729       |       0.501 |
| eng_updates            |           0.315 |            0.153 |     0.088       |     0.158       |       0.581 |
| eng_views              |           0.004 |            0.004 | 52663.8         | 90434.2         |       0.501 |
| fomo_buys              |           0.835 |            0.835 |     0.272       |     0.007       |       0.528 |
| fomo_secs_since_last   |           0.047 |            0.001 |  3242.06        |  4946.68        |       0.552 |
| fomo_traders           |           0.835 |            0.835 |     0.077       |     0.002       |       0.528 |
| fomo_usd               |           0.835 |            0.835 |   334.621       |     3.816       |       0.519 |
| fresh_buyers           |           1     |            1     |     2.905       |     1.146       |       0.67  |
| fresh_share            |           0.799 |            0.621 |     0.12        |     0.204       |       0.613 |
| funded_by_creator      |           1     |            1     |     0.04        |     0.014       |       0.506 |
| kol_big_buy            |           0.575 |            0.179 |     0.002       |     0           |       0.782 |
| kol_buyers_30s         |           1     |            1     |     0.003       |     0           |       0.502 |
| kol_first_buyers       |           1     |            1     |     0           |     0           |       0.5   |
| kol_prev_buy           |           1     |            1     |     0           |     0           |     nan     |
| koth_hot_coins         |           1     |            1     |   842.122       |   842.386       |       0.5   |
| koth_is_king           |           1     |            1     |     0           |     0           |       0.5   |
| koth_rank              |           1     |            1     |    20.382       |    20.848       |       0.522 |
| launch_buyers          |           1     |            1     |     3.851       |     1.753       |       0.751 |
| mkt_active_coins_30s   |           1     |            1     |   328.783       |   328.859       |       0.5   |
| mkt_rank_buyers_30s    |           1     |            1     |    16.929       |    20.258       |       0.649 |
| mkt_rank_buys_5s       |           1     |            1     |    16.032       |    20.051       |       0.666 |
| name_all_caps          |           1     |            1     |     0.083       |     0.207       |       0.562 |
| name_cjk               |           1     |            1     |     0           |     0           |     nan     |
| name_has_digit         |           1     |            1     |     0.04        |     0.042       |       0.506 |
| name_has_emoji         |           1     |            1     |     0           |     0           |     nan     |
| name_theme             |           0     |            0     |   nan           |   nan           |     nan     |
| name_theme_dist        |           1     |            1     |     0.78        |     0.776       |       0.522 |
| name_words             |           1     |            1     |     1.754       |     1.76        |       0.52  |
| range_5m               |           0.645 |            0.81  |     1.69        |    21.992       |       0.595 |
| recent_buyers          |           1     |            1     |    24.07        |     5.541       |       0.752 |
| ret_1m                 |           0.32  |            0.337 |     0.16        |    -0.043       |       0.559 |
| ret_5m                 |           0.112 |            0.092 |     0.57        |    -0.041       |       0.529 |
| secs_since_high_5m     |           0.853 |            0.947 |    62.676       |    60.554       |       0.65  |
| sib_copies_6h          |           1     |            1     |    16.354       |    15.102       |       0.56  |
| sib_hotter_copy        |           1     |            1     |     0.123       |     0.083       |       0.523 |
| smart_big_buy          |           0.575 |            0.179 |     0.043       |     0.012       |       0.688 |
| smart_buyers_30s       |           1     |            1     |     0.548       |     0.11        |       0.647 |
| smart_first_buyers     |           1     |            1     |     0.488       |     0.172       |       0.622 |
| smart_prev_buy         |           1     |            1     |     0.029       |     0.017       |       0.506 |
| snipers                |           0.998 |            1     |     3.849       |     1.753       |       0.749 |
| snipers_left_share     |           0.898 |            0.5   |     0.286       |     0.296       |       0.713 |
| snipers_supply_share   |           0.998 |            1     |     0.048       |     0.021       |       0.668 |
| ticker_is_name         |           1     |            1     |     0.412       |     0.367       |       0.523 |
| trades_5m              |           0.853 |            0.948 |   220.774       |    57.451       |       0.714 |
| tw_feeds               |           0.315 |            0.153 |     1.681       |     1.799       |       0.579 |
| tw_followers           |           0.315 |            0.153 |     1.08372e+07 |     1.63906e+07 |       0.577 |
| tw_has_image           |           0.315 |            0.153 |     0.512       |     0.448       |       0.583 |
| tw_has_video           |           0.315 |            0.153 |     0.052       |     0.068       |       0.581 |
| tw_in_feed             |           0.625 |            0.326 |     0.486       |     0.47        |       0.653 |
| tw_kind                |           0     |            0     |   nan           |   nan           |     nan     |
| tw_launch_after_feed_s |           0.315 |            0.153 |  2030.79        |  6832.77        |       0.576 |
| tw_name_in_text        |           0.315 |            0.153 |     0.558       |     0.464       |       0.584 |
| tw_secs_in_feed        |           0.315 |            0.153 |  4418.01        |  7426.27        |       0.579 |
| tw_text_len            |           0.315 |            0.153 |   154.622       |   146.475       |       0.584 |
| tw_verified            |           0     |            0     |   nan           |   nan           |     nan     |
