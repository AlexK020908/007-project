# Candidate columns: website

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| 5yrg    |        63.8 |              63.4 |               55   |                     58.5 |        9.4 |              8.8 |             352 |
| 3vun    |        72   |              72.2 |               55.9 |                     57.3 |        9.6 |              8.2 |            1375 |
| pxgq    |        53.5 |              55.7 |               57.9 |                     61.7 |        6.9 |              6.4 |            1191 |
| tried   |        92.7 |              92.7 |               88.2 |                     86.9 |        4.9 |              2.4 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     71.6 |        3.4 |              3.4 |              58 |
| mean    |        73.2 |              73.6 |               65.7 |                     67.2 |        6.8 |              5.8 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                          |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:-------------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| site_domain_age_days     |           0.434 |            0.254 |       778.582 |       1457.46  |       0.581 |
| site_domain_coins_before |           0.456 |            0.273 |        69.36  |         80.587 |       0.592 |
| site_kind                |           0     |            0     |       nan     |        nan     |     nan     |
