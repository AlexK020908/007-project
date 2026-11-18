# Evaluation: what the playbooks recover, wallet by wallet

Every number is on held-out time the agent never saw (a random 20% of the wallet's weeks; days or hours
on short data). A playbook is a checklist of signs worth points, scored two ways. *Each coin alone*: a
coin is a yes when its score reaches the playbook's first threshold. *One pick*: the top-scoring coin of a
moment, when it reaches the second (a wallet buys one coin at a moment). *Precision*: of the coins the
playbook says yes to, the share the wallet bought. *Recall*: of the coins it bought, the share the
playbook says yes to. *Unexplained*: the share of its buys the playbook, judging each coin alone, says no
to. XGBoost's number is a different question, the ceiling: given a coin it bought and the coins it skipped
at that moment, how often the model picks the bought one. The shuffled-label test is the same model on
scrambled labels; it should sit near chance (1 in 11, about 9%). *Set aside*: buys of a coin no skipped
coin could resemble (launch not on record, or older than every skipped coin), left out of training and
scoring because any rule would tell them apart by construction. The agent's numbers are the mean of its
runs on the wallet (two each); results/uncertainty.md has each run and 95% ranges.

## The playbooks against the baselines (precision / recall)

| wallet | kind | buys | set aside | held out | XGBoost picks | shuffled | agent, each coin alone | unexplained | agent, one pick | signs | $ | single prompt, each coin alone | single prompt, one pick |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decu | human | 5740 | 6% | 2 weeks, 1378 buys | 88% | 9% | 70% / 73% | 27% | 81% / 80% | 12 | $1.26 | 62% / 60% | 73% / 73% |
| 5yrg | human | 905 | 36% | 2 weeks, 352 buys | 63% | 9% | 46% / 60% | 40% | 66% / 59% | 10.5 | $1.35 | 53% / 45% | 58% / 58% |
| 3pwx | human | 2399 | 5% | 2 weeks, 670 buys | 83% | 7% | 77% / 63% | 37% | 75% / 74% | 8.5 | $1.20 | 52% / 55% | 60% / 60% |
| 3vun | human | 3137 | 12% | 2 weeks, 1375 buys | 72% | 10% | 52% / 65% | 35% | 62% / 61% | 9.5 | $1.56 | 45% / 71% | 57% / 58% |
| pxgq | human | 3674 | 37% | 2 weeks, 1191 buys | 54% | 7% | 34% / 30% | 70% | 34% / 30% | 9.5 | $1.39 | 26% / 53% | 30% / 31% |
| truno | human | 5800 | 5% | 2 weeks, 1249 buys | 87% | 13% | 67% / 82% | 18% | 84% / 83% | 10.5 | $1.35 | 61% / 81% | 77% / 78% |
| buek | copytrader | 7137 | 6% | 2 weeks, 2969 buys | 100% | 9% | 98% / 92% | 8% | 99% / 99% | 4.5 | $1.31 | 78% / 76% | 88% / 88% |
| cented | human | 6552 | 8% | 2 weeks, 1266 buys | 81% | 6% | 57% / 71% | 29% | 72% / 73% | 10 | $1.32 | 60% / 54% | 64% / 64% |
| fhbh | copytrader | 6917 | 6% | 3 days, 1830 buys | 99% | 8% | 93% / 93% | 7% | 97% / 98% | 6.5 | $0.94 | 64% / 85% | 85% / 85% |
| 9qz7 | bot | 3830 | 7% | 19 hours, 744 buys | 99% | 6% | 96% / 94% | 6% | 99% / 99% | 8.5 | $1.11 | 76% / 56% | 73% / 74% |
| tried | human | 142 | 29% | 2 weeks, 41 buys | 93% | 5% | 81% / 52% | 48% | 81% / 79% | 9 | $0.98 | 86% / 61% | 90% / 90% |
| sneakky | human | 254 | 29% | 2 weeks, 58 buys | 84% | 3% | 64% / 83% | 17% | 78% / 78% | 9 | $0.90 | 66% / 66% | 81% / 81% |

## Ablations: the agent without a group of columns (precision / recall)

Off-chain: the coin's description, image and links. Copy-trading: who bought just before, and the bots
waiting on the coin. XGBoost without the same columns is beside each, so the loss is the data's, not
the agent's.

| wallet | kind | agent, each coin alone | one pick | without off-chain, each coin alone | one pick | XGBoost picks | without copy-trading, each coin alone | one pick | XGBoost picks |
|---|---|---|---|---|---|---|---|---|---|
| decu | human | 70% / 73% | 81% / 80% | 72% / 76% | 83% / 84% | 89% | 66% / 74% | 78% / 79% | 88% |
| 5yrg | human | 46% / 60% | 66% / 59% | 51% / 47% | 59% / 51% | 63% | 44% / 55% | 63% / 58% | 63% |
| 3pwx | human | 77% / 63% | 75% / 74% | 77% / 52% | 72% / 67% | 83% | 65% / 53% | 65% / 62% | 82% |
| 3vun | human | 52% / 65% | 62% / 61% | 53% / 62% | 62% / 61% | 73% | 51% / 66% | 63% / 60% | 72% |
| pxgq | human | 34% / 30% | 34% / 30% | 35% / 30% | 36% / 27% | 52% | 31% / 32% | 31% / 29% | 53% |
| truno | human | 67% / 82% | 84% / 83% | 68% / 85% | 83% / 82% | 88% | 68% / 83% | 84% / 84% | 88% |
| buek | copytrader | 98% / 92% | 99% / 99% | 98% / 93% | 99% / 99% | 100% | 75% / 75% | 89% / 89% | 95% |
| cented | human | 57% / 71% | 72% / 73% | 61% / 65% | 74% / 74% | 81% | 57% / 70% | 71% / 71% | 81% |
| fhbh | copytrader | 93% / 93% | 97% / 98% | 92% / 95% | 98% / 98% | 99% | 86% / 91% | 96% / 96% | 97% |
| 9qz7 | bot | 96% / 94% | 99% / 99% | 94% / 98% | 99% / 99% | 100% | 88% / 71% | 90% / 95% | 97% |
| tried | human | 81% / 52% | 81% / 79% | 82% / 56% | 80% / 80% | 93% | 65% / 73% | 78% / 78% | 93% |
| sneakky | human | 64% / 83% | 78% / 78% | 66% / 76% | 76% / 76% | 86% | 71% / 67% | 71% / 71% | 86% |

## By kind of wallet (means over the wallets with a playbook; precision / recall)

| kind | wallets | XGBoost picks | agent, each coin alone | unexplained | agent, one pick | single prompt, each coin alone | single prompt, one pick |
|---|---|---|---|---|---|---|---|
| bot | 1 | 99% | 96% / 94% | 6% | 99% / 99% | 76% / 56% | 73% / 74% |
| copytrader | 2 | 100% | 95% / 92% | 8% | 98% / 99% | 71% / 81% | 87% / 87% |
| human | 9 | 78% | 61% / 64% | 36% | 70% / 69% | 57% / 61% | 66% / 66% |
