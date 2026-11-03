# Candidate columns: price_path

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.6 |               79.5 |                     80.1 |        8.8 |              8.1 |            1378 |
| 5yrg    |        63.8 |              65.2 |               55   |                     56.5 |        9.4 |              8.8 |             352 |
| 3pwx    |        83.4 |              83.1 |               89.5 |                     89.6 |        6.9 |              6   |             670 |
| 3vun    |        72   |              72.8 |               55.9 |                     57.4 |        9.6 |              7.4 |            1375 |
| pxgq    |        53.5 |              53.6 |               57.9 |                     59.2 |        6.9 |              6   |            1191 |
| truno   |        87.5 |              87.2 |               71.4 |                     70.7 |       12.9 |             11.8 |            1249 |
| cented  |        81   |              81.4 |               69.6 |                     69.7 |        6.5 |              7.4 |            1266 |
| tried   |        92.7 |              89.4 |               88.2 |                     88.5 |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     72.2 |        3.4 |              3.4 |              58 |
| mean    |        78.5 |              78.3 |               70.9 |                     71.6 |        7.7 |              7.3 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                    |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:-------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| buy_share_5m       |           0.814 |            0.928 |         0.633 |          0.624 |       0.587 |
| drawdown_5m        |           0.683 |            0.83  |        -0.22  |         -0.266 |       0.6   |
| range_5m           |           0.683 |            0.83  |         2.058 |         26.227 |       0.596 |
| ret_1m             |           0.347 |            0.359 |         0.308 |         -0.036 |       0.564 |
| ret_5m             |           0.144 |            0.103 |         0.686 |         -0.007 |       0.534 |
| secs_since_high_5m |           0.814 |            0.928 |        58.087 |         63.05  |       0.673 |
| trades_5m          |           0.814 |            0.928 |       266.586 |         57.959 |       0.711 |
