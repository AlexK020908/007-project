# Playbook: truno

Made by: single-prompt. 1 turns, $1.12.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Tweet-linked coin climbing the curve | The core profile. The coin's Twitter link points to a specific tweet, it is not a mayhem-mode coin, and it is partway up the bonding curve (25% to 95%, so not graduated). It already has real participation: at least 10 holders, at least 15 distinct buyers and at least 15 SOL in. Most of the wallet's buys in the sample fit this. | 0.6393 | 0.7494 | 7.0236 | 0.6503 | 0.795 |
| Known callers already in | A known wallet named cented or decu has already bought the coin. The coin is at least 25% up the curve and not graduated. | 0.85 | 0.1361 | 9.3378 | 0.8375 | 0.1404 |
| Fast fresh launch with heavy inflow | A brand-new coin, 20 seconds old or less, that already has 20+ SOL of buying from 15+ distinct buyers. It is between 25% and 95% of the way up the curve and not mayhem mode. The wallet buys within the first seconds of a hot launch. | 0.7061 | 0.3923 | 7.7564 | 0.7354 | 0.4061 |
| Older runner near graduation | A coin at least 4 minutes old that has kept running. It is 70% to 95% up the curve and has 100+ holders. The wallet buys these established runners whatever their social links are. | 0.8 | 0.0256 | 8.7885 | 0.8896 | 0.0301 |
| **any rule** | | **0.6241** | **0.795** | 6.8565 | 0.6407 | 0.831 |

Buys no rule explains (held-out): **0.205**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Rule `Tweet-linked coin climbing the curve`: The core profile. The coin's Twitter link points to a specific tweet, it is not a mayhem-mode coin, and it is partway up the bonding curve (25% to 95%, so not graduated). It already has real participation: at least 10 holders, at least 15 distinct buyers and at least 15 SOL in. Most of the wallet's buys in the sample fit this.

```python
def rule(row):
    kind = row.get('info_twitter_kind')
    prog = row.get('tape_curve_progress') or 0
    holders = row.get('holders') or 0
    buyers = row.get('tape_buyers') or 0
    sol_in = row.get('tape_sol_in') or 0
    mayhem = row.get('coin_mayhem')
    if mayhem in (True, 'True', 'true', 1):
        return False
    return kind == 'tweet' and 0.25 <= prog < 0.95 and holders >= 10 and buyers >= 15 and sol_in >= 15

```

Rule `Known callers already in`: A known wallet named cented or decu has already bought the coin. The coin is at least 25% up the curve and not graduated.

```python
def rule(row):
    names = (row.get('who_known_names') or '').lower()
    prog = row.get('tape_curve_progress') or 0
    if not ('cented' in names or 'decu' in names):
        return False
    return 0.25 <= prog < 0.95

```

Rule `Fast fresh launch with heavy inflow`: A brand-new coin, 20 seconds old or less, that already has 20+ SOL of buying from 15+ distinct buyers. It is between 25% and 95% of the way up the curve and not mayhem mode. The wallet buys within the first seconds of a hot launch.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None:
        return False
    sol_in = row.get('tape_sol_in') or 0
    buyers = row.get('tape_buyers') or 0
    prog = row.get('tape_curve_progress') or 0
    mayhem = row.get('coin_mayhem')
    if mayhem in (True, 'True', 'true', 1):
        return False
    return age <= 20 and sol_in >= 20 and buyers >= 15 and 0.25 <= prog < 0.95

```

Rule `Older runner near graduation`: A coin at least 4 minutes old that has kept running. It is 70% to 95% up the curve and has 100+ holders. The wallet buys these established runners whatever their social links are.

```python
def rule(row):
    age = row.get('coin_age_s') or 0
    prog = row.get('tape_curve_progress') or 0
    holders = row.get('holders') or 0
    return age >= 240 and 0.70 <= prog < 0.95 and holders >= 100

```

