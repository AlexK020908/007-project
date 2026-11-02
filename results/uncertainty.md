# How far to trust the evaluation table

Each playbook scored again on held-out time. 95% ranges come from 2,000 resamples of whole held-out
days (hours for 9qz7, whose held-out part is hours), the same resamples for every playbook of a wallet, so
a gap between two playbooks has its own range. The agent's numbers are the mean of its repeat runs; *runs*
lists each run, which the ranges do not cover (they cover which days were held out).

## The agent against the single prompt

| wallet | kind | held-out buys | agent P | 95% | runs | agent R | 95% | runs | single prompt P | 95% | R | 95% | R gap, agent minus single |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decu | human | 1378 | 64% | 62–65 | 66% / 61% | 77% | 74–79 | 71% / 82% | 56% | 55–58 | 68% | 65–71 | +9 (+6 to +13) |
| 5yrg | human | 352 | 47% | 42–50 | 46% / 47% | 52% | 44–59 | 52% / 51% | 44% | 39–51 | 40% | 34–47 | +12 (+6 to +16) |
| 3pwx | human | 670 | 66% | 63–69 | 73% / 59% | 68% | 63–72 | 64% / 72% | 59% | 56–62 | 55% | 51–60 | +13 (+8 to +18) |
| 3vun | human | 1375 | 44% | 42–45 | 48% / 39% | 74% | 71–78 | 67% / 82% | 57% | 54–61 | 33% | 28–38 | +41 (+37 to +45) |
| pxgq | human | 1191 | 30% | 27–33 | 30% / 30% | 36% | 32–42 | 35% / 38% | 41% | 35–46 | 18% | 14–22 | +19 (+15 to +23) |
| truno | human | 1249 | 59% | 57–62 | 61% / 58% | 87% | 84–90 | 86% / 88% | 61% | 58–64 | 54% | 49–59 | +33 (+29 to +39) |
| buek | copytrader | 2969 | 92% | 91–93 | 94% / 90% | 95% | 94–95 | 95% / 95% | 88% | 86–89 | 81% | 79–84 | +13 (+11 to +15) |
| cented | human | 1266 | 53% | 52–55 | 54% / 53% | 69% | 66–72 | 65% / 73% | 42% | 40–44 | 63% | 60–66 | +6 (+2 to +10) |
| fhbh | copytrader | 1830 | 89% | 89–91 | 96% / 83% | 92% | 90–94 | 92% / 92% | 67% | 66–68 | 91% | 89–93 | +1 (-3 to +5) |
| 9qz7 | bot | 744 | 93% | 91–96 | 94% / 93% | 90% | 88–91 | 92% / 87% | 70% | 66–76 | 72% | 68–76 | +18 (+14 to +22) |
| tried | human | 41 | 69% | 64–73 | 68% / 69% | 65% | 47–87 | 68% / 61% | 69% | 62–77 | 54% | 38–70 | +11 (-8 to +29) |
| sneakky | human | 58 | 60% | 49–74 | 59% / 60% | 81% | 67–91 | 78% / 84% | 73% | 61–88 | 62% | 54–72 | +19 (+5 to +30) |

Across wallets (each wallet counts once):

- **precision, agent vs single-prompt:** the agent is higher on 8 of 12 wallets; mean gap +3.2 points, median +3.3; sign test p = 0.388, Wilcoxon signed-rank p = 0.424.
- **recall, agent vs single-prompt:** the agent is higher on 12 of 12 wallets; mean gap +16.2 points, median +13.0; sign test p = 0.000, Wilcoxon signed-rank p = 0.000.

## Ablations: the change from hiding a group of columns

Points of precision and recall, the ablated agent (one run) minus the full agent (mean of runs), with the
95% range of that gap over held-out days. A gap smaller than the spread between the full agent's own runs
is not evidence that the columns matter.

| wallet | kind | without off-chain P | R | without copy-trading P | R | full agent's own run spread, P |
|---|---|---|---|---|---|---|
| decu | human | -2 (-4 to -1) | +7 (+5 to +9) | -1 (-1 to +0) | +1 (-0 to +2) | 5 points |
| 5yrg | human | -7 (-10 to -4) | +10 (+4 to +15) | -9 (-13 to -6) | +16 (+10 to +23) | 1 points |
| 3pwx | human | +2 (-0 to +4) | -1 (-5 to +1) | -14 (-17 to -10) | -1 (-6 to +3) | 14 points |
| 3vun | human | +9 (+8 to +10) | -5 (-8 to -3) | +3 (+2 to +4) | -10 (-12 to -9) | 9 points |
| pxgq | human | +1 (-0 to +2) | +9 (+8 to +10) | -4 (-6 to -3) | +7 (+5 to +9) | 1 points |
| truno | human | -2 (-4 to -1) | +4 (+2 to +6) | +2 (+1 to +3) | -4 (-5 to -2) | 3 points |
| buek | copytrader | +2 (+2 to +3) | +1 (+0 to +1) | -26 (-26 to -25) | -5 (-6 to -4) | 4 points |
| cented | human | +4 (+3 to +6) | -4 (-5 to -2) | -2 (-3 to -0) | +0 (-2 to +3) | 1 points |
| fhbh | copytrader | +5 (+4 to +7) | -1 (-1 to +1) | -4 (-4 to -3) | -1 (-6 to +3) | 13 points |
| 9qz7 | bot | -1 (-3 to +0) | +8 (+7 to +10) | -12 (-15 to -9) | -13 (-16 to -10) | 1 points |
| tried | human | -11 (-18 to -4) | +4 (+0 to +9) | +13 (+5 to +25) | -9 (-15 to +0) | 1 points |
| sneakky | human | +10 (+5 to +17) | -10 (-17 to -2) | -1 (-7 to +5) | +0 (-10 to +13) | 1 points |
