# Playbook: 9qz7

Made by: single-prompt. 1 turns, $0.98.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Launch-block snipe | Buy in the coin's launch moment (age under 1 second) when the coin is not in mayhem mode. In these rows about two thirds of its buys are at age 0. Among the skipped coins shown, essentially none were at age 0. Most of these launches come with a tweet link and a creator whose earlier coins often reached 2x. | 1.0 | 0.5887 | 10.5901 | 1.0 | 0.6332 |
| Hot tool launch from a proven creator, first minute | The coin was launched with J7 Tracker or Uxento (or has no metadata host) and links a tweet. Its creator already has 100 or more earlier coins that hit 2x. The coin is at most 60 seconds old, not mayhem, and has 20 or more SOL of buying so far. In these rows this is about 8 buys against about 13 skips, so it is weaker than the launch-block rule. | 0.2194 | 0.082 | 2.3237 | 0.2387 | 0.0739 |
| Older runner still filling its curve | The coin is at least 2 minutes old, not mayhem and not yet graduated. Its bonding curve is between 55% and 95% full, and at least 5 SOL came in over the last 30 seconds. In these rows this is 4 buys against 1 skip, so it rests on very few cases. | 0.75 | 0.0484 | 7.9425 | 0.8107 | 0.0444 |
| **any rule** | | **0.7003** | **0.7191** | 7.4158 | 0.7529 | 0.7495 |

Buys no rule explains (held-out): **0.2809**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Rule `Launch-block snipe`: Buy in the coin's launch moment (age under 1 second) when the coin is not in mayhem mode. In these rows about two thirds of its buys are at age 0. Among the skipped coins shown, essentially none were at age 0. Most of these launches come with a tweet link and a creator whose earlier coins often reached 2x.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None:
        return False
    m = str(row.get('coin_mayhem')).lower()
    if m in ('true', '1'):
        return False
    return float(age) < 1
```

Rule `Hot tool launch from a proven creator, first minute`: The coin was launched with J7 Tracker or Uxento (or has no metadata host) and links a tweet. Its creator already has 100 or more earlier coins that hit 2x. The coin is at most 60 seconds old, not mayhem, and has 20 or more SOL of buying so far. In these rows this is about 8 buys against about 13 skips, so it is weaker than the launch-block rule.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None or float(age) > 60:
        return False
    if str(row.get('coin_mayhem')).lower() in ('true', '1'):
        return False
    host = row.get('coin_launch_host') or ''
    if host and ('j7tracker' not in host and 'uxento' not in host):
        return False
    if (row.get('info_twitter_kind') or '') != 'tweet':
        return False
    p2 = row.get('creator_prior_hit_2x') or 0
    sol = row.get('tape_sol_in') or 0
    return float(p2) >= 100 and float(sol) >= 20
```

Rule `Older runner still filling its curve`: The coin is at least 2 minutes old, not mayhem and not yet graduated. Its bonding curve is between 55% and 95% full, and at least 5 SOL came in over the last 30 seconds. In these rows this is 4 buys against 1 skip, so it rests on very few cases.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None or float(age) < 120:
        return False
    if str(row.get('coin_mayhem')).lower() in ('true', '1'):
        return False
    if str(row.get('tape_on_amm')).lower() in ('true', '1'):
        return False
    cp = row.get('tape_curve_progress')
    s30 = row.get('tape_sol_in_30s') or 0
    if cp is None:
        return False
    return 0.55 <= float(cp) <= 0.95 and float(s30) >= 5
```

