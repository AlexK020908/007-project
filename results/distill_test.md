# A playbook-sized translation of XGBoost against the agent's rules

Precision on held-out time at the agent's recall, human wallets, percent.

| wallet   |   agent rules |   XGBoost |   XGBoost as 8 rules |   XGBoost as 16 rules |   16 rules learned from the trades |
|:---------|--------------:|----------:|---------------------:|----------------------:|-----------------------------------:|
| decu     |            64 |        80 |                   63 |                    64 |                                 68 |
| 5yrg     |            47 |        55 |                   44 |                    48 |                                 45 |
| 3pwx     |            66 |        89 |                   64 |                    77 |                                 65 |
| 3vun     |            44 |        56 |                   46 |                    50 |                                 45 |
| pxgq     |            30 |        57 |                   29 |                    34 |                                 30 |
| truno    |            59 |        71 |                   57 |                    61 |                                 59 |
| cented   |            53 |        69 |                   54 |                    50 |                                 53 |
| tried    |            69 |        86 |                   57 |                    57 |                                 66 |
| sneakky  |            60 |        76 |                   53 |                    55 |                                 63 |
| mean     |            55 |        71 |                   52 |                    55 |                                 55 |
