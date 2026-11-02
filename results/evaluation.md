# Evaluation: what the rules recover, wallet by wallet

Every number is on held-out time the agent never saw (a random 20% of the wallet's weeks; days or hours
on short data). *Precision*: of the coins the playbook says the wallet buys, the share it bought.
*Recall*: of the coins it bought, the share the playbook says yes to. *Unexplained*: the share of its buys
no rule covers. XGBoost's number is a different question, the ceiling: given a coin it bought and the
coins it skipped at that moment, how often the model picks the bought one. The shuffled-label test is
the same model on scrambled labels; it should sit near chance (1 in 11, about 9%). *Set aside*: buys of
a coin no skipped coin could resemble (launch not on record, or older than every skipped coin), left out of
training and scoring because any rule would tell them apart by construction. The agent's numbers are
the mean of its runs on the wallet (two each); results/uncertainty.md has each run and 95% ranges.

## The playbooks against the baselines

| wallet | kind | buys | set aside | held out | XGBoost picks | shuffled | agent P | R | unexplained | rules | $ | single prompt P | R | unexplained |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decu | human | 5740 | 6% | 2 weeks, 1378 buys | 88% | 9% | 64% | 77% | 23% | 5.5 | $0.58 | 56% | 68% | 32% |
| 5yrg | human | 905 | 36% | 2 weeks, 352 buys | 63% | 9% | 47% | 52% | 48% | 4.5 | $0.68 | 44% | 40% | 60% |
| 3pwx | human | 2399 | 5% | 2 weeks, 670 buys | 83% | 7% | 66% | 68% | 32% | 4.5 | $0.60 | 59% | 55% | 45% |
| 3vun | human | 3137 | 12% | 2 weeks, 1375 buys | 72% | 10% | 44% | 74% | 26% | 4.5 | $0.73 | 57% | 33% | 67% |
| pxgq | human | 3674 | 37% | 2 weeks, 1191 buys | 54% | 7% | 30% | 36% | 64% | 4 | $0.67 | 41% | 18% | 82% |
| truno | human | 5800 | 5% | 2 weeks, 1249 buys | 87% | 13% | 59% | 87% | 13% | 4 | $0.56 | 61% | 54% | 46% |
| buek | copytrader | 7137 | 6% | 2 weeks, 2969 buys | 100% | 9% | 92% | 95% | 5% | 4 | $0.46 | 88% | 81% | 19% |
| cented | human | 6552 | 8% | 2 weeks, 1266 buys | 81% | 6% | 53% | 69% | 31% | 5.5 | $0.63 | 42% | 63% | 37% |
| fhbh | copytrader | 6917 | 6% | 3 days, 1830 buys | 99% | 8% | 89% | 92% | 8% | 4 | $0.55 | 67% | 91% | 9% |
| 9qz7 | bot | 3830 | 7% | 19 hours, 744 buys | 99% | 6% | 93% | 90% | 10% | 4 | $0.58 | 70% | 72% | 28% |
| tried | human | 142 | 29% | 2 weeks, 41 buys | 93% | 5% | 69% | 65% | 35% | 3.5 | $0.58 | 69% | 54% | 46% |
| sneakky | human | 254 | 29% | 2 weeks, 58 buys | 84% | 3% | 60% | 81% | 19% | 5 | $0.65 | 73% | 62% | 38% |

## Ablations: the agent without a group of columns

Off-chain: the coin's description, image and links. Copy-trading: who bought just before, and the bots
waiting on the coin. XGBoost without the same columns is beside each, so the loss is the data's, not
the agent's.

| wallet | kind | agent P | R | without off-chain P | R | XGBoost picks | without copy-trading P | R | XGBoost picks |
|---|---|---|---|---|---|---|---|---|---|
| decu | human | 64% | 77% | 61% | 84% | 89% | 63% | 78% | 88% |
| 5yrg | human | 47% | 52% | 40% | 61% | 63% | 37% | 68% | 63% |
| 3pwx | human | 66% | 68% | 68% | 66% | 83% | 52% | 67% | 82% |
| 3vun | human | 44% | 74% | 52% | 69% | 73% | 47% | 64% | 72% |
| pxgq | human | 30% | 36% | 31% | 46% | 52% | 26% | 43% | 53% |
| truno | human | 59% | 87% | 57% | 91% | 88% | 61% | 84% | 88% |
| buek | copytrader | 92% | 95% | 95% | 95% | 100% | 67% | 90% | 95% |
| cented | human | 53% | 69% | 58% | 65% | 81% | 52% | 69% | 81% |
| fhbh | copytrader | 89% | 92% | 95% | 92% | 99% | 86% | 92% | 97% |
| 9qz7 | bot | 93% | 90% | 92% | 98% | 100% | 81% | 77% | 97% |
| tried | human | 69% | 65% | 58% | 68% | 93% | 82% | 56% | 93% |
| sneakky | human | 60% | 81% | 69% | 71% | 86% | 59% | 81% | 86% |

## By kind of wallet (means over the wallets with a playbook)

| kind | wallets | XGBoost picks | agent P | R | unexplained | single prompt P | R |
|---|---|---|---|---|---|---|---|
| bot | 1 | 99% | 93% | 90% | 10% | 70% | 72% |
| copytrader | 2 | 100% | 91% | 94% | 6% | 77% | 86% |
| human | 9 | 78% | 55% | 68% | 32% | 56% | 50% |
