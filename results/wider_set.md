# The slow traders on a wider comparison set

Skipped coins up to 3 days old (the study: 1 day) and quiet up to 15 minutes (the study: 60 s), over the
study's own weeks, so fewer buys are set aside. Playbooks as submitted, scored by the judge's fixed code;
XGBoost refitted on the training weeks. *Recovered*: buys the study set aside that this set keeps; the
agent never saw them, in any week. *Skipped beyond the study*: skipped coins older or quieter than any
the study compared with. The bought coins are the same, so a precision that rises with that share says
the comparison got easier, not that the playbook explains more. Agent numbers are the mean of its runs.

| wallet | set aside study → wider | skipped beyond the study | held-out buys study → wider | agent, each coin alone: P study → wider | R study → wider | agent, one pick: P study → wider | R study → wider | agent R on recovered buys (each coin alone, all weeks) | XGBoost picks study → wider | on recovered held-out buys | shuffled wider | XGBoost P at agent's R (each coin alone) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5yrg | 36% → 25% | 67% | 352 → 403 | 46% → 71% | 60% → 56% | 66% → 78% | 59% → 66% | 28% of 166 | 63% → 76% | 63% of 51 | 6% | 76% |
| pxgq | 37% → 32% | 48% | 1191 → 1278 | 34% → 47% | 30% → 28% | 34% → 44% | 30% → 37% | 19% of 319 | 54% → 61% | 25% of 87 | 8% | 75% |
| tried | 29% → 26% | 49% | 41 → 47 | 81% → 90% | 52% → 46% | 81% → 84% | 79% → 78% | 0% of 6 | 93% → 91% | 67% of 6 | 15% | 92% |
| sneakky | 29% → 23% | 72% | 58 → 64 | 64% → 86% | 83% → 80% | 78% → 92% | 78% → 92% | 33% of 21 | 84% → 95% | 83% of 6 | 8% | 91% |

Held-out weeks are the study's own for every wallet.
