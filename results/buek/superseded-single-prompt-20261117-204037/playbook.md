# Playbook: buek

Made by: single-prompt. 1 turns, $1.05.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Instant full-curve launch | Buy a coin in its first 2 seconds when it is already at or near a full bonding curve (curve progress 0.95 or more), usually from a huge creator buy or a swarm of launch-block snipers, as long as it is not a mayhem-mode coin. In the sample, all 5 such coins aged 2 s or less were bought; the full-curve coins it skipped were 8 s or older. | 0.125 | 0.0007 | 1.3708 | 0.9574 | 0.0648 |
| Third-party tweet launch with live momentum | Buy a coin made with a third-party launch tool (any host other than pump.fun's own ipfs.io, e.g. J7 Tracker, uxento, pinata), priced normally (not mayhem), whose Twitter link is a specific tweet. It must be partway up its curve (0.15 to 0.97 progress) with at least 5 SOL of buying in the last 30 seconds, so the coin is climbing now rather than stalling. | 0.564 | 0.6501 | 6.1852 | 0.5108 | 0.6617 |
| Fast young third-party coin | Buy a coin under 15 seconds old, made with a third-party launch tool (not ipfs.io) and linked to a tweet, once 10 SOL or more has come in and the curve is at least 0.2 filled. This catches early pushes before they show up as 30-second momentum. | 0.6777 | 0.3031 | 7.4322 | 0.6272 | 0.3512 |
| **any rule** | | **0.5615** | **0.6507** | 6.1574 | 0.5318 | 0.7265 |

Buys no rule explains (held-out): **0.3493**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Rule `Instant full-curve launch`: Buy a coin in its first 2 seconds when it is already at or near a full bonding curve (curve progress 0.95 or more), usually from a huge creator buy or a swarm of launch-block snipers, as long as it is not a mayhem-mode coin. In the sample, all 5 such coins aged 2 s or less were bought; the full-curve coins it skipped were 8 s or older.

```python
def rule(row):
    age = row.get('coin_age_s')
    curve = row.get('tape_curve_progress')
    if age is None or curve is None:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    return age <= 2 and curve >= 0.95

```

Rule `Third-party tweet launch with live momentum`: Buy a coin made with a third-party launch tool (any host other than pump.fun's own ipfs.io, e.g. J7 Tracker, uxento, pinata), priced normally (not mayhem), whose Twitter link is a specific tweet. It must be partway up its curve (0.15 to 0.97 progress) with at least 5 SOL of buying in the last 30 seconds, so the coin is climbing now rather than stalling.

```python
def rule(row):
    host = row.get('coin_launch_host')
    if host == 'ipfs.io':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    curve = row.get('tape_curve_progress')
    sol30 = row.get('tape_sol_in_30s')
    if curve is None or sol30 is None:
        return False
    return 0.15 <= curve <= 0.97 and sol30 >= 5

```

Rule `Fast young third-party coin`: Buy a coin under 15 seconds old, made with a third-party launch tool (not ipfs.io) and linked to a tweet, once 10 SOL or more has come in and the curve is at least 0.2 filled. This catches early pushes before they show up as 30-second momentum.

```python
def rule(row):
    host = row.get('coin_launch_host')
    if host == 'ipfs.io':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    age = row.get('coin_age_s')
    sol = row.get('tape_sol_in')
    curve = row.get('tape_curve_progress')
    if age is None or sol is None or curve is None:
        return False
    return age <= 15 and sol >= 10 and curve >= 0.2

```

