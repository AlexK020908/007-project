# The agent without the rule learner's starting checklist

The same agent without its `suggest_checklist` tool, so it never sees the rule learner's checklist. One run
per wallet; the full agent is the mean of two. F1 in points, scored by the same code as `compare.md`.

12 runs: $13.60 in all, $1.13, 24 turns, 16 tests and 5.3 minutes each.

## Held-out weeks: one pick per moment

| wallet | kind | single prompt | rule learner | agent, no starting checklist | agent | the full agent's two runs differ by |
|---|---|---|---|---|---|---|
| decu | human | 73.3 | 82.8 | 78.7 | 80.3 | 1.0 |
| 5yrg | human | 57.8 | 63.5 | 56.3 | 62.3 | 2.2 |
| 3pwx | human | 59.8 | 64.3 | 72.6 | 74.7 | 7.7 |
| 3vun | human | 57.5 | 59.6 | 61.8 | 61.3 | 0.7 |
| pxgq | human | 30.3 | 32.2 | 33.5 | 31.6 | 3.4 |
| truno | human | 77.4 | 82.3 | 83.5 | 83.6 | 0.1 |
| buek | copytrader | 88.3 | 99.0 | 99.4 | 99.0 | 0.0 |
| cented | human | 63.6 | 72.6 | 70.7 | 72.2 | 0.0 |
| fhbh | copytrader | 85.2 | 95.9 | 97.8 | 97.7 | 0.6 |
| 9qz7 | bot | 73.5 | 98.5 | 98.0 | 98.9 | 0.1 |
| tried | human | 90.2 | 83.1 | 82.9 | 80.2 | 0.5 |
| sneakky | human | 81.0 | 82.8 | 77.6 | 78.4 | 5.2 |
| *mean, bots and copy traders* | (3) | 82.3 | 97.8 | 98.4 | 98.5 | |
| *mean, humans* | (9) | 65.7 | 69.2 | 68.6 | 69.4 | |
| *mean, all* | (12) | 69.8 | 76.4 | 76.1 | 76.7 | |

- No starting checklist against the agent: higher on 5 of 12 wallets, mean gap -0.6 points (sign test p = 0.77).
- No starting checklist against the rule learner: higher on 6 of 12 wallets, mean gap -0.3 points (sign test p = 1.00).
- No starting checklist against the single prompt: higher on 9 of 12 wallets, mean gap +6.3 points (sign test p = 0.15).

## Held-out weeks: each coin alone

| wallet | kind | single prompt | rule learner | agent, no starting checklist | agent | the full agent's two runs differ by |
|---|---|---|---|---|---|---|
| decu | human | 60.9 | 72.4 | 71.4 | 71.0 | 0.2 |
| 5yrg | human | 48.9 | 48.6 | 52.2 | 52.0 | 0.4 |
| 3pwx | human | 53.3 | 56.2 | 62.8 | 69.1 | 4.8 |
| 3vun | human | 55.2 | 56.0 | 57.5 | 57.6 | 1.1 |
| pxgq | human | 35.0 | 34.6 | 30.4 | 31.5 | 1.3 |
| truno | human | 69.4 | 72.7 | 73.8 | 73.5 | 0.2 |
| buek | copytrader | 77.2 | 93.2 | 95.3 | 94.4 | 0.1 |
| cented | human | 57.2 | 60.6 | 62.8 | 63.1 | 1.7 |
| fhbh | copytrader | 72.9 | 88.9 | 91.9 | 92.9 | 0.4 |
| 9qz7 | bot | 65.0 | 93.2 | 93.6 | 95.1 | 0.8 |
| tried | human | 71.4 | 67.5 | 70.3 | 63.7 | 0.1 |
| sneakky | human | 65.5 | 71.7 | 66.7 | 72.4 | 3.3 |
| *mean, bots and copy traders* | (3) | 71.7 | 91.8 | 93.6 | 94.1 | |
| *mean, humans* | (9) | 57.4 | 60.0 | 60.9 | 61.5 | |
| *mean, all* | (12) | 61.0 | 68.0 | 69.1 | 69.7 | |

- No starting checklist against the agent: higher on 5 of 12 wallets, mean gap -0.6 points (sign test p = 0.77).
- No starting checklist against the rule learner: higher on 9 of 12 wallets, mean gap +1.1 points (sign test p = 0.15).
- No starting checklist against the single prompt: higher on 10 of 12 wallets, mean gap +8.1 points (sign test p = 0.04).

## Weeks after the study: one pick per moment

| wallet | kind | single prompt | rule learner | agent, no starting checklist | agent |
|---|---|---|---|---|---|
| decu | human | 71.3 | 78.3 | 76.9 | 77.4 |
| 5yrg | human | 40.3 | 43.8 | 34.4 | 48.0 |
| 3pwx | human | 71.7 | 69.3 | 79.8 | 77.3 |
| 3vun | human | 49.6 | 54.8 | 55.9 | 58.4 |
| pxgq | human | 35.3 | 43.2 | 43.9 | 43.2 |
| truno | human | 82.3 | 86.4 | 85.9 | 85.8 |
| buek | copytrader | 87.2 | 98.4 | 99.1 | 97.8 |
| cented | human | 66.7 | 75.4 | 75.1 | 74.1 |
| fhbh | copytrader | 84.8 | 96.1 | 98.0 | 97.9 |
| 9qz7 | bot | 68.7 | 98.0 | 98.3 | 98.3 |
| sneakky | human | 66.5 | 78.1 | 74.7 | 79.7 |
| *mean, bots and copy traders* | (3) | 80.2 | 97.5 | 98.4 | 98.0 |
| *mean, humans* | (8) | 60.5 | 66.1 | 65.8 | 68.0 |
| *mean, all* | (11) | 65.9 | 74.7 | 74.7 | 76.2 |

- No starting checklist against the agent: higher on 6 of 11 wallets, mean gap -1.5 points (sign test p = 1.00).
- No starting checklist against the rule learner: higher on 6 of 11 wallets, mean gap +0.0 points (sign test p = 1.00).
- No starting checklist against the single prompt: higher on 10 of 11 wallets, mean gap +8.9 points (sign test p = 0.01).

## Weeks after the study: each coin alone

| wallet | kind | single prompt | rule learner | agent, no starting checklist | agent |
|---|---|---|---|---|---|
| decu | human | 61.5 | 70.8 | 69.2 | 69.8 |
| 5yrg | human | 35.7 | 38.0 | 35.7 | 46.0 |
| 3pwx | human | 64.6 | 62.5 | 56.3 | 66.1 |
| 3vun | human | 50.7 | 51.0 | 49.7 | 54.0 |
| pxgq | human | 39.0 | 44.2 | 41.7 | 40.8 |
| truno | human | 74.7 | 76.4 | 76.4 | 76.6 |
| buek | copytrader | 75.8 | 88.6 | 93.8 | 90.2 |
| cented | human | 57.8 | 64.0 | 63.4 | 62.3 |
| fhbh | copytrader | 70.4 | 90.0 | 93.4 | 93.3 |
| 9qz7 | bot | 55.4 | 93.6 | 91.8 | 90.5 |
| sneakky | human | 60.3 | 66.2 | 67.3 | 72.2 |
| *mean, bots and copy traders* | (3) | 67.2 | 90.7 | 93.0 | 91.3 |
| *mean, humans* | (8) | 55.5 | 59.2 | 57.5 | 61.0 |
| *mean, all* | (11) | 58.7 | 67.8 | 67.2 | 69.2 |

- No starting checklist against the agent: higher on 5 of 11 wallets, mean gap -2.1 points (sign test p = 1.00).
- No starting checklist against the rule learner: higher on 3 of 11 wallets, mean gap -0.6 points (sign test p = 0.23).
- No starting checklist against the single prompt: higher on 9 of 11 wallets, mean gap +8.4 points (sign test p = 0.07).
