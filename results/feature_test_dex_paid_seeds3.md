# Candidate columns: dex_paid

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| 5yrg    |        63.8 |              63   |               55   |                     56.6 |        9.4 |             10.8 |             352 |
| tried   |        92.7 |              92.7 |               88.2 |                     86.7 |        4.9 |              4.9 |              41 |
| sneakky |        83.9 |              83.3 |               71.4 |                     70.7 |        3.4 |              3.4 |              58 |
| mean    |        80.1 |              79.7 |               71.5 |                     71.3 |        5.9 |              6.4 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                     |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:--------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| dex_ad_before       |           1     |            1     |         0     |          0     |       0.5   |
| dex_cto_before      |           1     |            1     |         0.007 |          0     |       0.505 |
| dex_orders_before   |           1     |            1     |         0.33  |          0.049 |       0.633 |
| dex_paid_before     |           1     |            1     |         0.315 |          0.048 |       0.633 |
| dex_secs_since_paid |           0.315 |            0.048 |      8848.38  |      10843.6   |       0.632 |
