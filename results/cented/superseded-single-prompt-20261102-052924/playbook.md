# Playbook: cented

Made by: single-prompt. 1 turns, $1.04.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Fresh launch with fast inflow | Buys a brand-new SOL-priced coin that is not in mayhem mode. The coin must be at most 10 seconds old, at least 5 SOL must have come in during the last 30 seconds, and it must already have at least 5 distinct buyers. This catches the fresh pairs it snipes just after a strong launch. | 0.4825 | 0.4352 | 5.2929 | 0.4819 | 0.4841 |
| Hot young runner still on the curve | Buys a SOL-priced coin that is not in mayhem mode, is under 40 seconds old and still on the bonding curve. In the last 30 seconds at least 20 SOL must have come in from at least 20 buyers. Market cap must be at least 35 SOL, curve progress between 15% and 90%, and price not falling more than 10% over the last 30 seconds. | 0.3136 | 0.188 | 3.4399 | 0.3041 | 0.1822 |
| Third-party tool tweet launch with early bid | Buys a coin launched through a third-party launch tool (J7 Tracker, Uxento, RapidLaunch and similar, not ipfs.io) that links a specific tweet. The coin must be at most 10 seconds old, not in mayhem mode, and have at least 8 SOL of buying already. | 0.5927 | 0.361 | 6.5023 | 0.5614 | 0.4342 |
| **any rule** | | **0.4218** | **0.6327** | 4.6271 | 0.4132 | 0.6623 |

Buys no rule explains (held-out): **0.3673**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Rule `Fresh launch with fast inflow`: Buys a brand-new SOL-priced coin that is not in mayhem mode. The coin must be at most 10 seconds old, at least 5 SOL must have come in during the last 30 seconds, and it must already have at least 5 distinct buyers. This catches the fresh pairs it snipes just after a strong launch.

```python
def rule(row):
    age = row.get('coin_age_s')
    sol30 = row.get('tape_sol_in_30s') or 0
    buyers = row.get('tape_buyers') or 0
    q = row.get('coin_quote')
    if age is None or age > 10:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if q not in (None, 'SOL'):
        return False
    return sol30 >= 5 and buyers >= 5

```

Rule `Hot young runner still on the curve`: Buys a SOL-priced coin that is not in mayhem mode, is under 40 seconds old and still on the bonding curve. In the last 30 seconds at least 20 SOL must have come in from at least 20 buyers. Market cap must be at least 35 SOL, curve progress between 15% and 90%, and price not falling more than 10% over the last 30 seconds.

```python
def rule(row):
    age = row.get('coin_age_s')
    if age is None or age > 40:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    sol30 = row.get('tape_sol_in_30s') or 0
    buyers = row.get('tape_buyers') or 0
    mcap = row.get('tape_mcap_sol') or 0
    prog = row.get('tape_curve_progress') or 0
    ch = row.get('tape_change_30s')
    if ch is not None and ch < -0.1:
        return False
    return sol30 >= 20 and buyers >= 20 and mcap >= 35 and 0.15 <= prog <= 0.9

```

Rule `Third-party tool tweet launch with early bid`: Buys a coin launched through a third-party launch tool (J7 Tracker, Uxento, RapidLaunch and similar, not ipfs.io) that links a specific tweet. The coin must be at most 10 seconds old, not in mayhem mode, and have at least 8 SOL of buying already.

```python
def rule(row):
    host = row.get('coin_launch_host') or ''
    if host in ('', 'ipfs.io'):
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    age = row.get('coin_age_s')
    if age is None or age > 10:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    return (row.get('tape_sol_in') or 0) >= 8

```

