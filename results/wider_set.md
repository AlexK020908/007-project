# The slow traders on a wider comparison set

Skipped coins up to 3 days old (the study: 1 day) and quiet up to 15 minutes (the study: 60 s), over the
study's own weeks, so fewer buys are set aside. Playbooks as submitted, scored by the judge's fixed code;
XGBoost refitted on the training weeks. *Recovered*: buys the study set aside that this set keeps; the
agent never saw them, in any week. *Skipped beyond the study*: skipped coins older or quieter than any
the study compared with. The bought coins are the same, so a precision that rises with that share says
the comparison got easier, not that the playbook explains more. Agent numbers are the mean of its runs.

| wallet | set aside study → wider | skipped beyond the study | held-out buys study → wider | agent P study → wider | R study → wider | agent R on recovered buys (all weeks) | XGBoost picks study → wider | on recovered held-out buys | shuffled wider | XGBoost P at agent's R |
|---|---|---|---|---|---|---|---|---|---|---|
| 5yrg | 36% → 25% | 67% | 352 → 403 | 47% → 72% | 52% → 47% | 13% of 166 | 63% → 76% | 63% of 51 | 6% | 84% |
| pxgq | 37% → 32% | 48% | 1191 → 1278 | 30% → 42% | 36% → 34% | 13% of 319 | 54% → 61% | 25% of 87 | 8% | 72% |
| tried | 29% → 26% | 49% | 41 → 47 | 69% → 82% | 65% → 57% | 8% of 6 | 93% → 91% | 67% of 6 | 15% | 93% |
| sneakky | 29% → 23% | 72% | 58 → 64 | 60% → 80% | 81% → 79% | 50% of 21 | 84% → 95% | 83% of 6 | 8% | 91% |

Held-out weeks are the study's own for every wallet.
