# Candidate columns: dex_paid

Wallets: human. Held-out time; percent.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| 5yrg    |        63.1 |              61.1 |               55.7 |                     56   |        9.4 |             10.8 |             352 |
| tried   |        92.7 |              92.7 |               87.1 |                     86.1 |        4.9 |              4.9 |              41 |
| sneakky |        84.5 |              82.8 |               71.2 |                     73.4 |        3.4 |              3.4 |              58 |
| mean    |        80.1 |              78.8 |               71.3 |                     71.8 |        5.9 |              6.4 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                     |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:--------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| dex_ad_before       |           1     |            1     |         0     |          0     |       0.5   |
| dex_cto_before      |           1     |            1     |         0.007 |          0     |       0.505 |
| dex_orders_before   |           1     |            1     |         0.33  |          0.049 |       0.633 |
| dex_paid_before     |           1     |            1     |         0.315 |          0.048 |       0.633 |
| dex_secs_since_paid |           0.315 |            0.048 |      8848.38  |      10843.6   |       0.632 |
