# Candidate columns: image

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| 5yrg    |        63.8 |              62.8 |               55   |                     55.1 |        9.4 |              8.5 |             352 |
| tried   |        92.7 |              92.7 |               88.2 |                     88.2 |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     70.3 |        3.4 |              3.4 |              58 |
| mean    |        80.1 |              79.8 |               71.5 |                     71.2 |        5.9 |              6.4 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                  |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:-----------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| img_animated     |            0.96 |            0.962 |         0.002 |          0.005 |       0.507 |
| img_brightness   |            0.96 |            0.962 |       120.11  |        113.565 |       0.529 |
| img_colorfulness |            0.96 |            0.962 |        50.619 |         53.307 |       0.527 |
| img_dup_before   |            0.96 |            0.962 |         0.146 |          0.848 |       0.547 |
| img_found        |            1    |            1     |         0.96  |          0.962 |       0.507 |
| img_height       |            0.96 |            0.962 |       487.275 |        562.441 |       0.567 |
| img_width        |            0.96 |            0.962 |       491.173 |        571.153 |       0.565 |
