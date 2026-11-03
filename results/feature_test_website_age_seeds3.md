# Candidate columns: website_age

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        88.4 |              88.5 |               79.5 |                     80.1 |        8.8 |              7.6 |            1378 |
| 5yrg    |        63.8 |              63.5 |               55   |                     56.7 |        9.4 |              8.2 |             352 |
| 3pwx    |        83.4 |              84   |               89.5 |                     89.3 |        6.9 |              6.4 |             670 |
| 3vun    |        72   |              72.5 |               55.9 |                     56.9 |        9.6 |              7.8 |            1375 |
| pxgq    |        53.5 |              55.9 |               57.9 |                     61.5 |        6.9 |              5.9 |            1191 |
| truno   |        87.5 |              87.1 |               71.4 |                     70.8 |       12.9 |             10.4 |            1249 |
| cented  |        81   |              81.5 |               69.6 |                     70   |        6.5 |              5.8 |            1266 |
| tried   |        92.7 |              92.7 |               88.2 |                     87.5 |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     73.2 |        3.4 |              5.2 |              58 |
| mean    |        78.5 |              78.8 |               70.9 |                     71.8 |        7.7 |              7.2 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                      |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:---------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| site_domain_age_days |           0.421 |            0.236 |       1069.48 |        1447.98 |       0.589 |
| site_kind            |           0     |            0     |        nan    |         nan    |     nan     |
