# How far to trust the evaluation table

Each playbook scored again on held-out time. 95% ranges come from 2,000 resamples of whole held-out
days (hours for 9qz7, whose held-out part is hours), the same resamples for every playbook of a wallet, so
a gap between two playbooks has its own range. The agent's numbers are the mean of its repeat runs; *runs*
lists each run, which the ranges do not cover (they cover which days were held out). F1 combines precision
and recall (their harmonic mean).

## The agent against the single prompt: each coin alone

| wallet | kind | held-out buys | agent P | 95% | runs | agent R | 95% | runs | agent F1 | 95% | single prompt P | 95% | R | 95% | F1 | F1 gap, agent minus single |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decu | human | 1378 | 70% | 68–71 | 68% / 71% | 73% | 70–75 | 75% / 70% | 71% | 70–72 | 62% | 61–64 | 60% | 56–62 | 61% | +10 (+9 to +12) |
| 5yrg | human | 352 | 46% | 43–49 | 46% / 46% | 60% | 53–68 | 59% / 61% | 52% | 48–56 | 53% | 47–58 | 45% | 40–51 | 49% | +3 (+1 to +5) |
| 3pwx | human | 670 | 77% | 74–79 | 74% / 79% | 63% | 58–68 | 69% / 57% | 69% | 65–72 | 52% | 49–55 | 55% | 49–60 | 53% | +16 (+11 to +21) |
| 3vun | human | 1375 | 52% | 50–53 | 51% / 53% | 65% | 61–69 | 68% / 62% | 58% | 55–60 | 45% | 44–46 | 71% | 66–76 | 55% | +2 (+1 to +4) |
| pxgq | human | 1191 | 34% | 30–37 | 33% / 34% | 30% | 25–35 | 29% / 30% | 32% | 27–36 | 26% | 25–27 | 53% | 50–57 | 35% | -3 (-7 to +0) |
| truno | human | 1249 | 67% | 65–69 | 68% / 65% | 82% | 79–85 | 80% / 84% | 74% | 72–75 | 61% | 58–63 | 81% | 78–84 | 69% | +4 (+3 to +6) |
| buek | copytrader | 2969 | 98% | 97–98 | 97% / 98% | 92% | 90–93 | 92% / 91% | 94% | 94–95 | 79% | 77–80 | 76% | 72–79 | 77% | +17 (+15 to +19) |
| cented | human | 1266 | 57% | 55–59 | 58% / 55% | 71% | 68–73 | 71% / 71% | 63% | 61–65 | 60% | 58–63 | 54% | 52–57 | 57% | +6 (+5 to +7) |
| fhbh | copytrader | 1830 | 93% | 92–93 | 93% / 93% | 93% | 90–97 | 93% / 94% | 93% | 92–95 | 64% | 62–67 | 85% | 84–87 | 73% | +20 (+18 to +22) |
| 9qz7 | bot | 744 | 96% | 94–98 | 96% / 96% | 94% | 93–96 | 93% / 95% | 95% | 93–97 | 77% | 72–82 | 56% | 53–60 | 65% | +30 (+27 to +33) |
| tried | human | 41 | 81% | 74–88 | 79% / 84% | 52% | 30–73 | 54% / 51% | 64% | 44–77 | 86% | 78–96 | 61% | 50–72 | 71% | -8 (-24 to +3) |
| sneakky | human | 58 | 64% | 55–78 | 64% / 65% | 83% | 75–90 | 79% / 86% | 72% | 65–80 | 66% | 55–76 | 66% | 52–78 | 66% | +7 (+2 to +13) |

Across wallets (each wallet counts once):

- **precision, agent vs single-prompt:** the agent is higher on 8 of 12 wallets; mean gap +8.6 points, median +7.0; sign test p = 0.388, Wilcoxon signed-rank p = 0.034.
- **recall, agent vs single-prompt:** the agent is higher on 9 of 12 wallets; mean gap +7.8 points, median +10.8; sign test p = 0.146, Wilcoxon signed-rank p = 0.110.
- **f1, agent vs single-prompt:** the agent is higher on 10 of 12 wallets; mean gap +8.7 points, median +6.4; sign test p = 0.039, Wilcoxon signed-rank p = 0.021.

## The agent against the single prompt: one pick per moment

| wallet | kind | held-out buys | agent P | 95% | runs | agent R | 95% | runs | agent F1 | 95% | single prompt P | 95% | R | 95% | F1 | F1 gap, agent minus single |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| decu | human | 1378 | 81% | 79–82 | 80% / 81% | 80% | 79–81 | 79% / 81% | 80% | 79–82 | 73% | 71–75 | 73% | 72–75 | 73% | +7 (+5 to +9) |
| 5yrg | human | 352 | 66% | 60–72 | 64% / 68% | 59% | 52–67 | 59% / 60% | 62% | 56–69 | 58% | 53–62 | 58% | 53–62 | 58% | +5 (-1 to +11) |
| 3pwx | human | 670 | 75% | 72–78 | 80% / 71% | 74% | 70–77 | 77% / 71% | 75% | 71–78 | 60% | 55–64 | 60% | 55–64 | 60% | +15 (+11 to +20) |
| 3vun | human | 1375 | 62% | 59–65 | 62% / 62% | 61% | 58–64 | 60% / 62% | 61% | 58–64 | 57% | 54–61 | 58% | 54–61 | 57% | +4 (+1 to +7) |
| pxgq | human | 1191 | 34% | 29–38 | 30% / 37% | 30% | 26–35 | 29% / 30% | 32% | 27–36 | 30% | 27–33 | 31% | 27–34 | 30% | +1 (-1 to +4) |
| truno | human | 1249 | 84% | 81–86 | 84% / 84% | 83% | 81–86 | 84% / 83% | 84% | 81–86 | 77% | 75–81 | 78% | 75–81 | 77% | +6 (+4 to +8) |
| buek | copytrader | 2969 | 99% | 98–99 | 99% / 99% | 99% | 99–99 | 99% / 99% | 99% | 99–99 | 88% | 87–90 | 88% | 87–90 | 88% | +11 (+9 to +12) |
| cented | human | 1266 | 72% | 70–74 | 71% / 72% | 73% | 70–75 | 73% / 72% | 72% | 70–74 | 64% | 60–68 | 64% | 60–68 | 64% | +9 (+5 to +12) |
| fhbh | copytrader | 1830 | 97% | 95–99 | 97% / 98% | 98% | 97–99 | 98% / 98% | 98% | 96–99 | 85% | 84–86 | 85% | 84–86 | 85% | +12 (+12 to +13) |
| 9qz7 | bot | 744 | 99% | 98–100 | 99% / 99% | 99% | 98–100 | 99% / 99% | 99% | 98–100 | 73% | 70–76 | 74% | 71–77 | 74% | +25 (+22 to +28) |
| tried | human | 41 | 81% | 71–93 | 82% / 80% | 79% | 68–92 | 78% / 80% | 80% | 69–92 | 90% | 84–98 | 90% | 84–98 | 90% | -10 (-21 to +1) |
| sneakky | human | 58 | 78% | 68–89 | 81% / 76% | 78% | 68–89 | 81% / 76% | 78% | 68–89 | 81% | 72–91 | 81% | 72–91 | 81% | -3 (-12 to +6) |

Across wallets (each wallet counts once):

- **precision, agent vs single-prompt:** the agent is higher on 10 of 12 wallets; mean gap +7.5 points, median +7.7; sign test p = 0.039, Wilcoxon signed-rank p = 0.016.
- **recall, agent vs single-prompt:** the agent is higher on 9 of 12 wallets; mean gap +6.3 points, median +6.3; sign test p = 0.146, Wilcoxon signed-rank p = 0.042.
- **f1, agent vs single-prompt:** the agent is higher on 10 of 12 wallets; mean gap +6.9 points, median +6.6; sign test p = 0.039, Wilcoxon signed-rank p = 0.021.

## Ablations, each coin alone: the change from hiding a group of columns

Points of precision, recall and F1, the ablated agent (one run) minus the full agent (mean of runs), with
the 95% range of that gap over held-out days. A gap smaller than the spread between the full agent's own
runs is not evidence that the columns matter.

| wallet | kind | without off-chain P | R | F1 | without copy-trading P | R | F1 | full agent's own run spread, F1 |
|---|---|---|---|---|---|---|---|---|
| decu | human | +3 (+1 to +4) | +3 (+0 to +6) | +3 (+1 to +5) | -4 (-5 to -3) | +1 (-0 to +3) | -1 (-2 to -0) | 0 points |
| 5yrg | human | +5 (+3 to +7) | -13 (-16 to -10) | -3 (-5 to -1) | -2 (-4 to +0) | -5 (-8 to +0) | -3 (-6 to -0) | 0 points |
| 3pwx | human | +1 (-3 to +4) | -12 (-15 to -9) | -7 (-10 to -5) | -12 (-14 to -9) | -10 (-15 to -5) | -10 (-14 to -7) | 5 points |
| 3vun | human | +1 (+0 to +2) | -3 (-5 to -1) | -0 (-2 to +1) | -1 (-2 to +1) | +1 (-1 to +3) | -0 (-1 to +1) | 1 points |
| pxgq | human | +1 (-1 to +3) | +1 (-1 to +2) | +1 (-1 to +3) | -3 (-5 to +0) | +3 (+1 to +6) | +0 (-2 to +3) | 1 points |
| truno | human | +2 (+0 to +3) | +3 (+1 to +5) | +2 (+1 to +3) | +1 (-1 to +4) | +1 (-0 to +3) | +1 (-0 to +3) | 0 points |
| buek | copytrader | +0 (-0 to +0) | +2 (+1 to +2) | +1 (+0 to +1) | -22 (-24 to -21) | -17 (-22 to -12) | -19 (-22 to -17) | 0 points |
| cented | human | +5 (+4 to +6) | -6 (-7 to -4) | +0 (-1 to +1) | +0 (-1 to +1) | -1 (-3 to +0) | -0 (-1 to +1) | 2 points |
| fhbh | copytrader | -0 (-1 to +1) | +2 (+1 to +2) | +1 (+0 to +1) | -7 (-8 to -5) | -2 (-9 to +2) | -4 (-8 to -3) | 0 points |
| 9qz7 | bot | -2 (-3 to -1) | +4 (+3 to +5) | +1 (+0 to +2) | -8 (-12 to -5) | -23 (-26 to -20) | -17 (-19 to -14) | 1 points |
| tried | human | +1 (-5 to +8) | +4 (-2 to +10) | +3 (-2 to +8) | -16 (-26 to -3) | +21 (+1 to +47) | +5 (-10 to +30) | 0 points |
| sneakky | human | +1 (-4 to +8) | -7 (-13 to +0) | -2 (-6 to +2) | +6 (+0 to +15) | -16 (-20 to -11) | -3 (-7 to -0) | 3 points |

## Ablations, one pick per moment: the change from hiding a group of columns

Points of precision, recall and F1, the ablated agent (one run) minus the full agent (mean of runs), with
the 95% range of that gap over held-out days. A gap smaller than the spread between the full agent's own
runs is not evidence that the columns matter.

| wallet | kind | without off-chain P | R | F1 | without copy-trading P | R | F1 | full agent's own run spread, F1 |
|---|---|---|---|---|---|---|---|---|
| decu | human | +3 (+1 to +4) | +4 (+2 to +5) | +3 (+2 to +5) | -2 (-4 to -1) | -1 (-3 to +0) | -2 (-3 to -0) | 1 points |
| 5yrg | human | -7 (-11 to -2) | -8 (-12 to -3) | -7 (-11 to -3) | -3 (-6 to +2) | -1 (-5 to +2) | -2 (-5 to +2) | 2 points |
| 3pwx | human | -3 (-6 to +0) | -7 (-10 to -4) | -5 (-8 to -2) | -11 (-14 to -7) | -12 (-15 to -8) | -11 (-15 to -8) | 8 points |
| 3vun | human | +0 (-2 to +2) | +0 (-2 to +2) | +0 (-2 to +2) | +1 (-1 to +3) | -1 (-2 to +1) | +0 (-1 to +2) | 1 points |
| pxgq | human | +2 (+0 to +4) | -3 (-5 to -2) | -1 (-3 to +1) | -3 (-5 to -1) | -1 (-2 to +1) | -2 (-3 to +0) | 3 points |
| truno | human | -1 (-2 to +1) | -1 (-2 to +0) | -1 (-2 to +0) | +1 (-1 to +2) | +1 (-0 to +2) | +1 (-0 to +2) | 0 points |
| buek | copytrader | +0 (+0 to +1) | +0 (-0 to +0) | +0 (-0 to +0) | -10 (-12 to -9) | -11 (-12 to -9) | -10 (-12 to -9) | 0 points |
| cented | human | +2 (+0 to +4) | +1 (-1 to +3) | +1 (-0 to +3) | -1 (-3 to +1) | -1 (-3 to +1) | -1 (-3 to +1) | 0 points |
| fhbh | copytrader | +1 (-0 to +1) | -0 (-0 to +0) | +0 (-0 to +1) | -2 (-3 to -1) | -2 (-3 to -2) | -2 (-3 to -1) | 1 points |
| 9qz7 | bot | -0 (-1 to +0) | +0 (-0 to +1) | +0 (-0 to +0) | -8 (-11 to -6) | -4 (-5 to -2) | -6 (-8 to -4) | 0 points |
| tried | human | -1 (-7 to +8) | +1 (-4 to +10) | +0 (-5 to +9) | -3 (-13 to +6) | -1 (-11 to +7) | -2 (-12 to +6) | 0 points |
| sneakky | human | -3 (-11 to +5) | -3 (-11 to +5) | -3 (-11 to +5) | -8 (-22 to +0) | -8 (-22 to +0) | -8 (-22 to +0) | 5 points |
