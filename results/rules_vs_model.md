# The playbook against XGBoost on the same question

Held-out time. XGBoost scores every row; a threshold makes it say yes or no like a playbook. *XGBoost P at the
agent's R*: its precision when it finds as many of the wallet's buys as the playbook did. *XGBoost R at the
agent's P*: how many buys it finds while being as precise as the playbook. The gap is what readability costs.
*Says yes*: the share of held-out coins the playbook says yes to (the wallet bought about 9%), and yes answers
per real buy (a playbook saying yes to everything would give 11).

| wallet | kind | agent P | agent R | says yes | yes per real buy | XGBoost P at the agent's R | XGBoost R at the agent's P |
|---|---|---|---|---|---|---|---|
| decu | human | 64% | 77% | 11% | 1.21 | 79% | 95% |
| 5yrg | human | 47% | 52% | 10% | 1.11 | 56% | 62% |
| 3pwx | human | 66% | 68% | 10% | 1.05 | 89% | 82% |
| 3vun | human | 44% | 74% | 16% | 1.74 | 56% | 91% |
| pxgq | human | 30% | 36% | 11% | 1.21 | 58% | 77% |
| truno | human | 59% | 87% | 13% | 1.47 | 72% | 96% |
| buek | copytrader | 92% | 95% | 9% | 1.03 | 99% | 99% |
| cented | human | 53% | 69% | 12% | 1.29 | 69% | 91% |
| fhbh | copytrader | 89% | 92% | 10% | 1.04 | 97% | 99% |
| 9qz7 | bot | 93% | 90% | 9% | 0.96 | 100% | 99% |
| tried | human | 69% | 65% | 9% | 0.94 | 87% | 93% |
| sneakky | human | 60% | 81% | 12% | 1.35 | 71% | 91% |
| *mean, bot* | (1) | 93% | 90% | 9% | 0.96 | 100% | 99% |
| *mean, copytrader* | (2) | 91% | 94% | 9% | 1.03 | 98% | 99% |
| *mean, human* | (9) | 55% | 68% | 11% | 1.26 | 71% | 86% |
