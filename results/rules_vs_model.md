# The playbook against XGBoost on the same question

Held-out time. XGBoost scores every row; a threshold makes it say yes or no like a playbook. *XGBoost P at the
agent's R*: its precision when it finds as many of the wallet's buys as the playbook did. *XGBoost R at the
agent's P*: how many buys it finds while being as precise as the playbook. The gap is what readability costs.
*Says yes*: the share of held-out coins the playbook says yes to (the wallet bought about 9%), and yes answers
per real buy (a playbook saying yes to everything would give 11).

| wallet | kind | agent P | agent R | says yes | yes per real buy | XGBoost P at the agent's R | XGBoost R at the agent's P |
|---|---|---|---|---|---|---|---|
| decu | human | 70% | 73% | 9% | 1.04 | 81% | 90% |
| 5yrg | human | 46% | 60% | 12% | 1.31 | 48% | 63% |
| 3pwx | human | 77% | 63% | 8% | 0.83 | 91% | 78% |
| 3vun | human | 52% | 65% | 11% | 1.25 | 62% | 81% |
| pxgq | human | 34% | 30% | 8% | 0.88 | 63% | 71% |
| truno | human | 67% | 82% | 11% | 1.23 | 75% | 92% |
| buek | copytrader | 98% | 92% | 9% | 0.94 | 100% | 97% |
| cented | human | 57% | 71% | 11% | 1.25 | 68% | 89% |
| fhbh | copytrader | 93% | 93% | 9% | 1.00 | 97% | 98% |
| 9qz7 | bot | 96% | 94% | 9% | 0.98 | 99% | 98% |
| tried | human | 81% | 52% | 6% | 0.65 | 90% | 83% |
| sneakky | human | 64% | 83% | 12% | 1.28 | 71% | 86% |
| *mean, bot* | (1) | 96% | 94% | 9% | 0.98 | 99% | 98% |
| *mean, copytrader* | (2) | 95% | 92% | 9% | 0.97 | 99% | 98% |
| *mean, human* | (9) | 61% | 64% | 10% | 1.08 | 72% | 81% |
