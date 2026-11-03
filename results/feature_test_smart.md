# Candidate columns: smart

Wallets: human. Held-out time; percent.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------------:|----------------:|
| decu    |        88.3 |              88.5 |               79.2 |                     79.4 |              8.1 |            1378 |
| 5yrg    |        63.1 |              63.1 |               55.7 |                     56.2 |             10.2 |             352 |
| 3pwx    |        82.8 |              83.3 |               89.3 |                     88.6 |              6.1 |             670 |
| 3vun    |        72   |              71.7 |               55.8 |                     56.6 |              7.4 |            1375 |
| pxgq    |        54.2 |              53.3 |               58.4 |                     58.6 |              8   |            1191 |
| truno   |        87.3 |              87   |               71.9 |                     71.5 |             12.2 |            1249 |
| cented  |        81.1 |              81.1 |               69   |                     69.7 |              5.4 |            1266 |
| tried   |        92.7 |              90.2 |               87.1 |                     85.4 |              4.9 |              41 |
| sneakky |        84.5 |              84.5 |               71.2 |                     69.4 |              3.4 |              58 |
| mean    |        78.4 |              78.1 |               70.8 |                     70.6 |              7.3 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                    |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:-------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| smart_big_buy      |           0.649 |            0.194 |         0.06  |          0.023 |       0.73  |
| smart_buyers_30s   |           1     |            1     |         0.733 |          0.15  |       0.672 |
| smart_first_buyers |           1     |            1     |         0.884 |          0.27  |       0.682 |
| smart_prev_buy     |           1     |            1     |         0.034 |          0.028 |       0.506 |
