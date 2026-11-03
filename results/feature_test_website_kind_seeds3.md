# Candidate columns: website_kind

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.8 |               79.5 |                     79.6 |        8.8 |              7.4 |            1378 |
| 5yrg    |        63.8 |              64.6 |               55   |                     56.7 |        9.4 |              8.2 |             352 |
| 3pwx    |        83.4 |              83.2 |               89.5 |                     89.5 |        6.9 |              6.3 |             670 |
| 3vun    |        72   |              72.1 |               55.9 |                     56   |        9.6 |              8.3 |            1375 |
| pxgq    |        53.5 |              55.1 |               57.9 |                     59.9 |        6.9 |              7   |            1191 |
| truno   |        87.5 |              87.4 |               71.4 |                     71.7 |       12.9 |             12.5 |            1249 |
| cented  |        81   |              81.8 |               69.6 |                     70.1 |        6.5 |              5.2 |            1266 |
| tried   |        92.7 |              92.7 |               88.2 |                     87   |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              85.1 |               71.4 |                     72.6 |        3.4 |              5.2 |              58 |
| mean    |        78.5 |              79   |               70.9 |                     71.5 |        7.7 |              7.5 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|           |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:----------|----------------:|-----------------:|--------------:|---------------:|------------:|
| site_kind |               0 |                0 |           nan |            nan |         nan |
