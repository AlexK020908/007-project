# Candidate columns: website_age

Wallets: human. Held-out time; percent; XGBoost scores are means over 3 seeds.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| 5yrg    |        63.8 |              63.5 |               55   |                     56.7 |        9.4 |              8.2 |             352 |
| 3vun    |        72   |              72.5 |               55.9 |                     56.9 |        9.6 |              7.8 |            1375 |
| pxgq    |        53.5 |              55.9 |               57.9 |                     61.5 |        6.9 |              5.9 |            1191 |
| tried   |        92.7 |              92.7 |               88.2 |                     87.5 |        4.9 |              7.3 |              41 |
| sneakky |        83.9 |              83.9 |               71.4 |                     73.2 |        3.4 |              5.2 |              58 |
| mean    |        73.2 |              73.7 |               65.7 |                     67.2 |        6.8 |              6.9 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                      |   filled bought |   filled skipped |   mean bought |   mean skipped |   alone AUC |
|:---------------------|----------------:|-----------------:|--------------:|---------------:|------------:|
| site_domain_age_days |           0.434 |            0.254 |       778.582 |        1457.46 |       0.581 |
| site_kind            |           0     |            0     |       nan     |         nan    |     nan     |
