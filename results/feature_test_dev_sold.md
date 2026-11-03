# Candidate columns: dev_sold

Wallets: human. Held-out time; percent.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.3 |              88.7 |               79.2 |                     80.6 |        8.8 |              7.9 |            1378 |
| 5yrg    |        63.1 |              65.1 |               55.7 |                     55.2 |        9.4 |              9.9 |             352 |
| 3pwx    |        82.8 |              83.4 |               89.3 |                     90.1 |        6.9 |              7.2 |             670 |
| 3vun    |        72   |              72.4 |               55.8 |                     55.9 |        9.6 |              7.8 |            1375 |
| pxgq    |        54.2 |              54.1 |               58.4 |                     58.8 |        6.9 |              6.1 |            1191 |
| truno   |        87.3 |              87.4 |               71.9 |                     70.5 |       12.9 |             12.2 |            1249 |
| cented  |        81.1 |              81.1 |               69   |                     69.9 |        6.5 |              6.6 |            1266 |
| tried   |        92.7 |              92.7 |               87.1 |                     87.1 |        4.9 |              7.3 |              41 |
| sneakky |        84.5 |              82.8 |               71.2 |                     69.6 |        3.4 |              5.2 |              58 |
| mean    |        78.4 |              78.6 |               70.8 |                     70.9 |        7.7 |              7.8 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                     |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:--------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| dev_secs_since_sell |           0.297 |            0.357 |      2281.44  |        490.53  |       0.529 |
| dev_sells           |           0.997 |            1     |         1.253 |          0.711 |       0.527 |
| dev_sold_any        |           1     |            1     |         0.297 |          0.357 |       0.532 |
| dev_sold_share      |           0.728 |            0.85  |         0.374 |          0.397 |       0.57  |
