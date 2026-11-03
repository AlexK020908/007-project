# Sharpening a finished playbook (no new runs)

Held-out time; precision / recall; means of the agent's runs. *One pick*: when the playbook says yes to
several coins of a moment, keep the strongest rule's coin, then the one with the most buying (column chosen
on training time). *Hottest coin*: no rules, each moment's top coin by one column. *XGBoost at that recall*:
XGBoost's top coin per moment, keeping its most confident moments, at the one-pick playbook's recall.

| wallet | kind | as is | one pick | drop weak rules | both runs agree | hottest coin | XGBoost at that recall | tie-break |
|---|---|---|---|---|---|---|---|---|
| decu | human | 64% / 77% | 81% / 68% | 65% / 75% | 69% / 69% | 71% / 71% | 91% | tape_buys_5s/tape_sol_in_5s |
| 5yrg | human | 47% / 52% | 58% / 42% | 47% / 50% | 49% / 47% | 47% / 47% | 77% | holders/tape_trades |
| 3pwx | human | 66% / 68% | 83% / 64% | 69% / 66% | 74% / 60% | 36% / 36% | 94% | holders/tape_trades |
| 3vun | human | 44% / 74% | 61% / 55% | 49% / 61% | 52% / 64% | 38% / 39% | 78% | tape_change_30s/tape_trades |
| pxgq | human | 30% / 36% | 37% / 28% | 33% / 34% | 35% / 27% | 18% / 19% | 69% | tape_buys_5s/tape_sol_in_5s |
| truno | human | 59% / 87% | 79% / 74% | 59% / 87% | 62% / 85% | 60% / 61% | 89% | tape_buys_5s/tape_mcap_sol |
| buek | copytrader | 92% / 95% | 99% / 94% | 96% / 92% | 95% / 92% | 77% / 77% | 100% | tape_curve_progress/tape_sol_in_5s |
| cented | human | 53% / 69% | 70% / 57% | 54% / 68% | 57% / 61% | 62% / 63% | 84% | tape_sol_in_5s |
| fhbh | copytrader | 89% / 92% | 96% / 91% | 89% / 92% | 96% / 87% | 60% / 60% | 99% | tape_change_30s/tape_sol_in_5s |
| 9qz7 | bot | 93% / 90% | 99% / 89% | 93% / 90% | 95% / 83% | 54% / 54% | 100% | tape_change_30s/tape_largest_buy_sol |
| tried | human | 69% / 65% | 79% / 56% | 69% / 57% | 76% / 61% | 78% / 78% | 97% | tape_buys_5s/tape_sol_in_5s |
| sneakky | human | 60% / 81% | 74% / 68% | 60% / 81% | 61% / 71% | 59% / 59% | 85% | tape_change_30s/tape_curve_progress |
| *mean, bot* | (1) | 93% / 90% | 99% / 89% | 93% / 90% | 95% / 83% | 54% / 54% | 100% | |
| *mean, copytrader* | (2) | 91% / 94% | 98% / 93% | 93% / 92% | 95% / 90% | 69% / 69% | 100% | |
| *mean, human* | (9) | 55% / 68% | 69% / 57% | 56% / 64% | 60% / 61% | 52% / 53% | 85% | |
