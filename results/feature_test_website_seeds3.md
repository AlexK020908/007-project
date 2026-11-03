# Candidate columns: website

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.6 |               79.5 |                     80   |        8.8 |              9   |            1378 |
| 5yrg    |        63.8 |              63.4 |               55   |                     58.5 |        9.4 |              8.8 |             352 |
| 3pwx    |        83.4 |              83.9 |               89.5 |                     89.6 |        6.9 |              6.6 |             670 |
| 3vun    |        72   |              72.2 |               55.9 |                     57.3 |        9.6 |              8.2 |            1375 |
| pxgq    |        53.5 |              55.7 |               57.9 |                     61.7 |        6.9 |              6.4 |            1191 |
| truno   |        87.5 |              87.3 |               71.4 |                     71.1 |       12.9 |             10.2 |            1249 |
| cented  |        81   |              81.5 |               69.6 |                     69.9 |        6.5 |              5.2 |            1266 |
| tried   |        92.7 |              92.7 |               88.2 |                     86.9 |        4.9 |              2.4 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     71.6 |        3.4 |              3.4 |              58 |
| mean    |        78.5 |              78.8 |               70.9 |                     71.8 |        7.7 |              6.7 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                          |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:-------------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| site_domain_age_days     |           0.421 |            0.236 |      1069.48  |       1447.98  |       0.589 |
| site_domain_coins_before |           0.44  |            0.255 |       281.131 |        167.229 |       0.599 |
| site_kind                |           0     |            0     |       nan     |        nan     |     nan     |
