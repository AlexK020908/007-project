# The agent beside its baselines

Precision / recall (F1), every playbook scored by the same fixed code. *Each coin alone*: is this coin one
the wallet buys? *One pick per moment*: of the coins at a moment, which one does it take? *Busiest coin*: no
rules, each moment's top coin by one buying column chosen on the training weeks (it only answers the
one-pick question). The single prompt, the rule learner and the agent all write a point-scored checklist,
and the same code sets their thresholds on the training weeks. Agent numbers are the mean of its runs.
*XGBoost at the same recall*: the model's precision when it is cut where it finds as many buys as the
agent.

## Held-out weeks: each coin alone

Held-out weeks: random weeks inside the study window that no playbook was written on.

| wallet | kind | buys | busiest coin | single prompt | rule learner | agent | XGBoost at the same recall |
|---|---|---|---|---|---|---|---|
| decu | human | 1378 | — | 62% / 60% (61%) | 67% / 79% (72%) | 70% / 73% (71%) | 81% |
| 5yrg | human | 352 | — | 53% / 45% (49%) | 62% / 40% (49%) | 46% / 60% (52%) | 48% |
| 3pwx | human | 670 | — | 52% / 55% (53%) | 58% / 54% (56%) | 77% / 63% (69%) | 91% |
| 3vun | human | 1375 | — | 45% / 71% (55%) | 49% / 66% (56%) | 52% / 65% (58%) | 62% |
| pxgq | human | 1191 | — | 26% / 53% (35%) | 30% / 42% (35%) | 34% / 30% (32%) | 63% |
| truno | human | 1249 | — | 61% / 81% (69%) | 74% / 71% (73%) | 67% / 82% (74%) | 75% |
| buek | copytrader | 2969 | — | 79% / 76% (77%) | 99% / 88% (93%) | 98% / 92% (94%) | 100% |
| cented | human | 1266 | — | 60% / 54% (57%) | 63% / 58% (61%) | 57% / 71% (63%) | 68% |
| fhbh | copytrader | 1830 | — | 64% / 85% (73%) | 84% / 94% (89%) | 93% / 93% (93%) | 97% |
| 9qz7 | bot | 744 | — | 77% / 56% (65%) | 90% / 97% (93%) | 96% / 94% (95%) | 99% |
| tried | human | 41 | — | 86% / 61% (71%) | 72% / 63% (68%) | 81% / 52% (64%) | 90% |
| sneakky | human | 58 | — | 66% / 66% (66%) | 69% / 74% (72%) | 64% / 83% (72%) | 71% |
| *mean, bot* | (1) | | — | 77% / 56% (65%) | 90% / 97% (93%) | 96% / 94% (95%) | 99% |
| *mean, copytrader* | (2) | | — | 71% / 81% (75%) | 92% / 91% (91%) | 95% / 92% (94%) | 99% |
| *mean, human* | (9) | | — | 57% / 61% (57%) | 60% / 61% (60%) | 61% / 64% (62%) | 72% |

- F1, agent against the single prompt: higher on 10 of 12 wallets, mean gap +8.7 points (sign test p = 0.039).
- F1, agent against the rule learner: higher on 9 of 12 wallets, mean gap +1.7 points (sign test p = 0.146).
- F1, rule learner against the single prompt: higher on 9 of 12 wallets, mean gap +7.0 points (sign test p = 0.146).

## Held-out weeks: one pick per moment

Held-out weeks: random weeks inside the study window that no playbook was written on.

| wallet | kind | buys | busiest coin | single prompt | rule learner | agent | XGBoost at the same recall |
|---|---|---|---|---|---|---|---|
| decu | human | 1378 | 71% / 71% (71%) | 73% / 73% (73%) | 83% / 83% (83%) | 81% / 80% (80%) | 89% |
| 5yrg | human | 352 | 47% / 47% (47%) | 58% / 58% (58%) | 67% / 61% (63%) | 66% / 59% (62%) | 68% |
| 3pwx | human | 670 | 36% / 36% (36%) | 60% / 60% (60%) | 64% / 64% (64%) | 75% / 74% (75%) | 91% |
| 3vun | human | 1375 | 38% / 39% (39%) | 57% / 58% (57%) | 60% / 59% (60%) | 62% / 61% (61%) | 75% |
| pxgq | human | 1191 | 18% / 19% (19%) | 30% / 31% (30%) | 32% / 32% (32%) | 34% / 30% (32%) | 67% |
| truno | human | 1249 | 61% / 63% (62%) | 77% / 78% (77%) | 82% / 82% (82%) | 84% / 83% (84%) | 88% |
| buek | copytrader | 2969 | 77% / 77% (77%) | 88% / 88% (88%) | 99% / 99% (99%) | 99% / 99% (99%) | 100% |
| cented | human | 1266 | 62% / 63% (62%) | 64% / 64% (64%) | 72% / 73% (73%) | 72% / 73% (72%) | 82% |
| fhbh | copytrader | 1830 | 60% / 60% (60%) | 85% / 85% (85%) | 96% / 96% (96%) | 97% / 98% (98%) | 99% |
| 9qz7 | bot | 744 | 54% / 54% (54%) | 73% / 74% (74%) | 99% / 99% (99%) | 99% / 99% (99%) | 100% |
| tried | human | 41 | 78% / 78% (78%) | 90% / 90% (90%) | 89% / 78% (83%) | 81% / 79% (80%) | 97% |
| sneakky | human | 58 | 59% / 59% (59%) | 81% / 81% (81%) | 83% / 83% (83%) | 78% / 78% (78%) | 84% |
| *mean, bot* | (1) | | 54% / 54% (54%) | 73% / 74% (74%) | 99% / 99% (99%) | 99% / 99% (99%) | 100% |
| *mean, copytrader* | (2) | | 69% / 69% (69%) | 87% / 87% (87%) | 97% / 97% (97%) | 98% / 99% (98%) | 100% |
| *mean, human* | (9) | | 52% / 53% (53%) | 66% / 66% (66%) | 70% / 68% (69%) | 70% / 69% (69%) | 83% |

- F1, agent against the single prompt: higher on 10 of 12 wallets, mean gap +6.9 points (sign test p = 0.039).
- F1, agent against the rule learner: higher on 6 of 12 wallets, mean gap +0.3 points (sign test p = 1.000).
- F1, rule learner against the single prompt: higher on 11 of 12 wallets, mean gap +6.5 points (sign test p = 0.006).

## Weeks after the study: each coin alone

Weeks after the study: 2026-10-21 to 2026-11-15, collected after the study; no playbook was written or tuned on them.

| wallet | kind | buys | busiest coin | single prompt | rule learner | agent | XGBoost at the same recall |
|---|---|---|---|---|---|---|---|
| decu | human | 2397 | — | 58% / 65% (61%) | 65% / 78% (71%) | 66% / 75% (70%) | 77% |
| 5yrg | human | 206 | — | 38% / 33% (36%) | 48% / 32% (38%) | 39% / 57% (46%) | 47% |
| 3pwx | human | 692 | — | 56% / 76% (65%) | 65% / 61% (63%) | 76% / 59% (66%) | 93% |
| 3vun | human | 1554 | — | 44% / 61% (51%) | 48% / 54% (51%) | 50% / 59% (54%) | 59% |
| pxgq | human | 1569 | — | 30% / 55% (39%) | 39% / 52% (44%) | 41% / 41% (41%) | 63% |
| truno | human | 1555 | — | 67% / 85% (75%) | 78% / 75% (76%) | 69% / 86% (77%) | 76% |
| buek | copytrader | 1848 | — | 73% / 79% (76%) | 99% / 80% (89%) | 98% / 84% (90%) | 100% |
| cented | human | 2601 | — | 60% / 56% (58%) | 63% / 65% (64%) | 55% / 72% (62%) | 65% |
| fhbh | copytrader | 2880 | — | 58% / 91% (70%) | 84% / 96% (90%) | 90% / 97% (93%) | 94% |
| 9qz7 | bot | 3884 | — | 76% / 44% (55%) | 93% / 94% (94%) | 97% / 85% (90%) | 100% |
| tried | human | 3 (few) | — | 33% / 33% (33%) | 100% / 100% (100%) | 71% / 83% (76%) | 100% |
| sneakky | human | 158 | — | 65% / 56% (60%) | 74% / 60% (66%) | 71% / 74% (72%) | 78% |
| *mean, bot* | (1) | | — | 76% / 44% (55%) | 93% / 94% (94%) | 97% / 85% (90%) | 100% |
| *mean, copytrader* | (2) | | — | 65% / 85% (73%) | 92% / 88% (89%) | 94% / 90% (92%) | 97% |
| *mean, human* | (8) | | — | 52% / 61% (56%) | 60% / 60% (59%) | 58% / 65% (61%) | 70% |

- F1, agent against the single prompt: higher on 11 of 11 wallets, mean gap +10.5 points (sign test p = 0.001).
- F1, agent against the rule learner: higher on 7 of 11 wallets, mean gap +1.5 points (sign test p = 0.549).
- F1, rule learner against the single prompt: higher on 10 of 11 wallets, mean gap +9.0 points (sign test p = 0.012).

## Weeks after the study: one pick per moment

Weeks after the study: 2026-10-21 to 2026-11-15, collected after the study; no playbook was written or tuned on them.

| wallet | kind | buys | busiest coin | single prompt | rule learner | agent | XGBoost at the same recall |
|---|---|---|---|---|---|---|---|
| decu | human | 2397 | 67% / 67% (67%) | 71% / 71% (71%) | 78% / 78% (78%) | 78% / 77% (77%) | 87% |
| 5yrg | human | 206 | 37% / 37% (37%) | 40% / 40% (40%) | 46% / 42% (44%) | 50% / 46% (48%) | 59% |
| 3pwx | human | 692 | 37% / 37% (37%) | 72% / 72% (72%) | 69% / 69% (69%) | 78% / 77% (77%) | 93% |
| 3vun | human | 1554 | 43% / 44% (44%) | 50% / 50% (50%) | 56% / 54% (55%) | 59% / 58% (58%) | 71% |
| pxgq | human | 1569 | 26% / 27% (26%) | 35% / 36% (35%) | 44% / 43% (43%) | 45% / 42% (43%) | 71% |
| truno | human | 1555 | 69% / 70% (69%) | 82% / 82% (82%) | 86% / 86% (86%) | 86% / 86% (86%) | 90% |
| buek | copytrader | 1848 | 77% / 77% (77%) | 87% / 87% (87%) | 98% / 98% (98%) | 97% / 98% (98%) | 100% |
| cented | human | 2601 | 61% / 62% (62%) | 67% / 67% (67%) | 75% / 76% (75%) | 74% / 75% (74%) | 84% |
| fhbh | copytrader | 2880 | 59% / 59% (59%) | 85% / 85% (85%) | 96% / 96% (96%) | 98% / 98% (98%) | 99% |
| 9qz7 | bot | 3884 | 58% / 58% (58%) | 68% / 70% (69%) | 98% / 98% (98%) | 98% / 98% (98%) | 100% |
| tried | human | 3 (few) | 67% / 67% (67%) | 0% / 0% (0%) | 100% / 100% (100%) | 67% / 67% (67%) | 100% |
| sneakky | human | 158 | 62% / 62% (62%) | 66% / 66% (66%) | 78% / 78% (78%) | 80% / 80% (80%) | 88% |
| *mean, bot* | (1) | | 58% / 58% (58%) | 68% / 70% (69%) | 98% / 98% (98%) | 98% / 98% (98%) | 100% |
| *mean, copytrader* | (2) | | 68% / 68% (68%) | 86% / 86% (86%) | 97% / 97% (97%) | 98% / 98% (98%) | 99% |
| *mean, human* | (8) | | 50% / 51% (50%) | 60% / 61% (60%) | 67% / 66% (66%) | 69% / 68% (68%) | 80% |

- F1, agent against the single prompt: higher on 11 of 11 wallets, mean gap +10.3 points (sign test p = 0.001).
- F1, agent against the rule learner: higher on 6 of 11 wallets, mean gap +1.5 points (sign test p = 1.000).
- F1, rule learner against the single prompt: higher on 10 of 11 wallets, mean gap +8.8 points (sign test p = 0.012).

The agent: 24 turns and $1.22 a run on average (24 runs on 12 wallets).

