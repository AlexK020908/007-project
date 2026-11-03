# Candidate columns: snipers_left

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.7 |               79.5 |                     79.3 |        8.8 |              8.6 |            1378 |
| 5yrg    |        63.8 |              64.6 |               55   |                     55.6 |        9.4 |             10.5 |             352 |
| 3pwx    |        83.4 |              83.6 |               89.5 |                     88.7 |        6.9 |              6.7 |             670 |
| 3vun    |        72   |              71.8 |               55.9 |                     56.4 |        9.6 |              8.5 |            1375 |
| pxgq    |        53.5 |              53   |               57.9 |                     57.9 |        6.9 |              6.7 |            1191 |
| truno   |        87.5 |              87.3 |               71.4 |                     71.4 |       12.9 |             11.6 |            1249 |
| cented  |        81   |              81.6 |               69.6 |                     69.6 |        6.5 |              5.9 |            1266 |
| tried   |        92.7 |              92.7 |               88.2 |                     87   |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     71.1 |        3.4 |              3.4 |              58 |
| mean    |        78.5 |              78.6 |               70.9 |                     70.8 |        7.7 |              7.7 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                      |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:---------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| snipers              |           0.997 |            1     |         4.069 |          1.673 |       0.757 |
| snipers_left_share   |           0.883 |            0.458 |         0.27  |          0.263 |       0.729 |
| snipers_supply_share |           0.997 |            1     |         0.042 |          0.02  |       0.661 |
