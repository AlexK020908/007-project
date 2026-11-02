# Playbook: truno

Made by: single-prompt. 1 turns, $1.10.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Fresh tweet coin with a hot start | Coin links to a specific tweet, is priced in SOL, is not in mayhem mode, and is at most 90 seconds old. At least 12 SOL has come in over the last 30 seconds, the curve is 20-70% filled, and it has 7 or more holders. | 0.611 | 0.4428 | 6.7127 | 0.6344 | 0.548 |
| Third-party launch tool, very early momentum | Coin was made with a launch tool other than pump.fun's own site (j7tracker, uxento, rapidlaunch and others), or has no launch link, and links to a tweet. It is priced in SOL, is at most 30 seconds old, has taken 10 or more SOL in the last 30 seconds, and its curve is 15-70% filled. | 0.6291 | 0.3667 | 6.9113 | 0.6275 | 0.4116 |
| Established runner approaching graduation | Tweet-linked SOL coin, not in mayhem mode, between 100 and 600 seconds old, that has not graduated. Its curve is 45-92% filled, it has taken in 150 SOL or more in total, and it has 100 or more holders. | 0.9091 | 0.0641 | 9.9869 | 0.9283 | 0.0655 |
| **any rule** | | **0.612** | **0.538** | 6.7234 | 0.6225 | 0.6337 |

Buys no rule explains (held-out): **0.462**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Rule `Fresh tweet coin with a hot start`: Coin links to a specific tweet, is priced in SOL, is not in mayhem mode, and is at most 90 seconds old. At least 12 SOL has come in over the last 30 seconds, the curve is 20-70% filled, and it has 7 or more holders.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if row.get('info_twitter_kind') != 'tweet':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    age = f('coin_age_s', 9999)
    cp = f('tape_curve_progress')
    return age <= 90 and f('tape_sol_in_30s') >= 12 and 0.2 <= cp <= 0.7 and f('holders') >= 7

```

Rule `Third-party launch tool, very early momentum`: Coin was made with a launch tool other than pump.fun's own site (j7tracker, uxento, rapidlaunch and others), or has no launch link, and links to a tweet. It is priced in SOL, is at most 30 seconds old, has taken 10 or more SOL in the last 30 seconds, and its curve is 15-70% filled.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    host = row.get('coin_launch_host')
    if host == 'ipfs.io':
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('coin_quote') not in (None, 'SOL'):
        return False
    cp = f('tape_curve_progress')
    return f('coin_age_s', 9999) <= 30 and f('tape_sol_in_30s') >= 10 and 0.15 <= cp <= 0.7

```

Rule `Established runner approaching graduation`: Tweet-linked SOL coin, not in mayhem mode, between 100 and 600 seconds old, that has not graduated. Its curve is 45-92% filled, it has taken in 150 SOL or more in total, and it has 100 or more holders.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if row.get('info_twitter_kind') != 'tweet':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('coin_quote') not in (None, 'SOL'):
        return False
    age = f('coin_age_s', 0)
    cp = f('tape_curve_progress')
    return 100 <= age <= 600 and 0.45 <= cp <= 0.92 and f('tape_sol_in') >= 150 and f('holders') >= 100

```

