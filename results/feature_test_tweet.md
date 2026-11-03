# Candidate columns: tweet

Wallets: human, moments from 2026-10-03. Held-out time; percent.

|         |   XGB picks |   XGB picks + set |   XGB P at agent R |   XGB P at agent R + set |   shuffled |   shuffled + set |   held-out buys |
|:--------|------------:|------------------:|-------------------:|-------------------------:|-----------:|-----------------:|----------------:|
| decu    |        87.3 |              86.7 |               76.7 |                     76.6 |       18.8 |             18.8 |             931 |
| 5yrg    |        58.9 |              56.5 |               46.1 |                     44.3 |        4.7 |              2.8 |             214 |
| 3pwx    |        81.9 |              80.6 |               82.4 |                     80.1 |        4.4 |              4.4 |             408 |
| 3vun    |        69.7 |              67.8 |               51.3 |                     51.4 |        7.1 |              9.7 |             986 |
| pxgq    |        53.9 |              53.5 |               58.8 |                     58.6 |       12.2 |             10.7 |             813 |
| truno   |        86.1 |              87   |               68.6 |                     67.5 |        2.6 |              2.3 |             822 |
| cented  |        78.8 |              78.5 |               64.8 |                     64.9 |        6.3 |              6.4 |             764 |
| sneakky |        78.6 |              81   |               57.1 |                     60.3 |        7.1 |              9.5 |              42 |
| mean    |        74.4 |              73.9 |               63.2 |                     62.9 |        7.9 |              8.1 |             nan |

## Each new column, bought against skipped coins (all wallets above pooled by mean)

|                        |   filled bought |   filled skipped |    mean bought |   mean skipped |   alone AUC |
|:-----------------------|----------------:|-----------------:|---------------:|---------------:|------------:|
| tw_feeds               |           0.315 |            0.153 |    1.681       |    1.799       |       0.579 |
| tw_followers           |           0.315 |            0.153 |    1.08372e+07 |    1.63906e+07 |       0.577 |
| tw_has_image           |           0.315 |            0.153 |    0.512       |    0.448       |       0.583 |
| tw_has_video           |           0.315 |            0.153 |    0.052       |    0.068       |       0.581 |
| tw_in_feed             |           0.625 |            0.326 |    0.486       |    0.47        |       0.653 |
| tw_kind                |           0     |            0     |  nan           |  nan           |     nan     |
| tw_launch_after_feed_s |           0.315 |            0.153 | 2030.79        | 6832.77        |       0.576 |
| tw_name_in_text        |           0.315 |            0.153 |    0.558       |    0.464       |       0.584 |
| tw_secs_in_feed        |           0.315 |            0.153 | 4418.01        | 7426.27        |       0.579 |
| tw_text_len            |           0.315 |            0.153 |  154.622       |  146.475       |       0.584 |
| tw_verified            |           0     |            0     |  nan           |  nan           |     nan     |
