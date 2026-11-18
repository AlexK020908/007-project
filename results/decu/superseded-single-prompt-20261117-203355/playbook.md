# Playbook: decu

Made by: single-prompt. 1 turns, $1.10.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Third-party launch from a tweet, already moving | The coin was made with a third-party launch tool such as J7 Tracker, Uxento, RapidLaunch or fast-ipfs, not pump.fun's own ipfs.io site, or it has no metadata host at all. Its Twitter link points to a specific tweet, and it is not a mayhem-mode coin. Buy once real money has come in: the bonding curve is between 12% and 97% filled, so roughly 4 or more SOL has entered and it has not yet graduated. This avoids dead launches stuck at the starting ~28 SOL market cap and coins already about to graduate. | 0.5014 | 0.6691 | 5.5084 | 0.4772 | 0.7043 |
| pump.fun-site launch from a tweet with a real crowd | The coin was launched on pump.fun's own site (ipfs.io) with a tweet link and is not a mayhem-mode coin. Buy only when it already has a crowd: the curve is 40% to 97% filled and at least 20 wallets hold it. | 0.5084 | 0.066 | 5.5855 | 0.4886 | 0.0834 |
| Fresh launch flooded with money | A very young coin, 15 seconds old or less, that has already taken in 15 SOL or more from at least 15 different buyers. It must not be a mayhem-mode coin and its curve must be below 97%. This rule does not depend on the launch tool. | 0.6579 | 0.3824 | 7.2286 | 0.6455 | 0.3723 |
| **any rule** | | **0.5011** | **0.828** | 5.5055 | 0.4727 | 0.8464 |

Buys no rule explains (held-out): **0.172**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Rule `Third-party launch from a tweet, already moving`: The coin was made with a third-party launch tool such as J7 Tracker, Uxento, RapidLaunch or fast-ipfs, not pump.fun's own ipfs.io site, or it has no metadata host at all. Its Twitter link points to a specific tweet, and it is not a mayhem-mode coin. Buy once real money has come in: the bonding curve is between 12% and 97% filled, so roughly 4 or more SOL has entered and it has not yet graduated. This avoids dead launches stuck at the starting ~28 SOL market cap and coins already about to graduate.

```python
def rule(row):
    host = row.get('coin_launch_host') or ''
    if host == 'ipfs.io':
        return False
    if (row.get('info_twitter_kind') or '') != 'tweet':
        return False
    m = row.get('coin_mayhem')
    if m is True or str(m).lower() == 'true':
        return False
    cp = row.get('tape_curve_progress')
    if cp is None:
        return False
    return 0.12 <= cp <= 0.97

```

Rule `pump.fun-site launch from a tweet with a real crowd`: The coin was launched on pump.fun's own site (ipfs.io) with a tweet link and is not a mayhem-mode coin. Buy only when it already has a crowd: the curve is 40% to 97% filled and at least 20 wallets hold it.

```python
def rule(row):
    if (row.get('coin_launch_host') or '') != 'ipfs.io':
        return False
    if (row.get('info_twitter_kind') or '') != 'tweet':
        return False
    m = row.get('coin_mayhem')
    if m is True or str(m).lower() == 'true':
        return False
    cp = row.get('tape_curve_progress')
    h = row.get('holders') or 0
    if cp is None:
        return False
    return 0.4 <= cp <= 0.97 and h >= 20

```

Rule `Fresh launch flooded with money`: A very young coin, 15 seconds old or less, that has already taken in 15 SOL or more from at least 15 different buyers. It must not be a mayhem-mode coin and its curve must be below 97%. This rule does not depend on the launch tool.

```python
def rule(row):
    m = row.get('coin_mayhem')
    if m is True or str(m).lower() == 'true':
        return False
    age = row.get('coin_age_s')
    si = row.get('tape_sol_in') or 0
    b = row.get('tape_buyers') or 0
    cp = row.get('tape_curve_progress')
    if age is None or cp is None:
        return False
    return age <= 15 and si >= 15 and b >= 15 and cp <= 0.97

```

