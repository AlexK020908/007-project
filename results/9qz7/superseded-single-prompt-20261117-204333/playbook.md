# Playbook: 9qz7

Made by: single-prompt. 1 turns, $1.00.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Fresh launch, same second | Buy a coin in the same second it launches (age under 1 s), as long as it is not a mayhem-mode coin. Most buys are block-0 launches. These usually come from J7 Tracker, Uxento or pump.fun, carry a tweet or profile link and have a few snipers in the launch block. Skipped coins are almost never this young. | 1.0 | 0.5887 | 10.5901 | 1.0 | 0.6332 |
| Smart-wallet follow | Buy when one of the tracked wallets cented, decu or truno has already bought the coin, the coin is not mayhem mode, and it is under about 10 minutes old. These named wallets show up in many of the later, non-launch buys. | 0.562 | 0.0914 | 5.9514 | 0.566 | 0.0625 |
| Young third-party tweet launch with real holders | Buy a coin under 20 seconds old that was launched with J7 Tracker or Uxento from a tweet link, is priced in SOL, is not mayhem mode, and already has 10 or more holders. | 0.1847 | 0.039 | 1.9561 | 0.2039 | 0.0408 |
| **any rule** | | **0.7493** | **0.711** | 7.935 | 0.7882 | 0.7294 |

Buys no rule explains (held-out): **0.289**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Rule `Fresh launch, same second`: Buy a coin in the same second it launches (age under 1 s), as long as it is not a mayhem-mode coin. Most buys are block-0 launches. These usually come from J7 Tracker, Uxento or pump.fun, carry a tweet or profile link and have a few snipers in the launch block. Skipped coins are almost never this young.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None:
        return False
    m = row.get('coin_mayhem')
    mayhem = (m is True) or (str(m).lower() == 'true')
    return age < 1 and not mayhem
```

Rule `Smart-wallet follow`: Buy when one of the tracked wallets cented, decu or truno has already bought the coin, the coin is not mayhem mode, and it is under about 10 minutes old. These named wallets show up in many of the later, non-launch buys.

```python
def rule(row):
    names = str(row.get('who_known_names') or '').lower()
    if not names:
        return False
    hit = any(n in names for n in ['cented', 'decu', 'truno'])
    m = row.get('coin_mayhem')
    mayhem = (m is True) or (str(m).lower() == 'true')
    age = row.get('coin_age_s') or 0
    return hit and not mayhem and age <= 600
```

Rule `Young third-party tweet launch with real holders`: Buy a coin under 20 seconds old that was launched with J7 Tracker or Uxento from a tweet link, is priced in SOL, is not mayhem mode, and already has 10 or more holders.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None or age > 20:
        return False
    host = str(row.get('coin_launch_host') or '')
    if host not in ('metadata.j7tracker.io', 'meta.uxento.io'):
        return False
    if str(row.get('info_twitter_kind') or '') != 'tweet':
        return False
    if str(row.get('coin_quote') or '') != 'SOL':
        return False
    m = row.get('coin_mayhem')
    if (m is True) or (str(m).lower() == 'true'):
        return False
    return (row.get('holders') or 0) >= 10
```

