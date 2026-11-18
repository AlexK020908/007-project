# Playbook: 3pwx

Made by: single-prompt. 1 turns, $0.88.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Busy crowd, not graduated (3 points) | At least 100 distinct buyers so far and the bonding curve is still below 80% (not graduated, not about to be). | 0.5019 | 0.3985 | 5.5169 | 0.5354 | 0.5113 |
| Real holder base at a live market cap (2 points) | At least 25 buyers and 8 holders, market cap 30 to 150 SOL, curve below 80%. | 0.4422 | 0.7134 | 4.8607 | 0.4638 | 0.7698 |
| Young coin with a fast inflow (2 points) | Under 60 seconds old, at least 5 SOL bought in the last 30 seconds by at least 7 buyers, curve below 50%. | 0.3289 | 0.3328 | 3.6155 | 0.2916 | 0.2562 |
| Not mayhem mode (1 point) | The coin was not launched in mayhem mode; the wallet never buys mayhem coins. | 0.1249 | 1.0 | 1.3733 | 0.1288 | 1.0 |
| Links a specific tweet (1 point) | The coin's Twitter link points to a specific tweet. | 0.1931 | 0.7746 | 2.1224 | 0.1991 | 0.9173 |
| Recent buying (1 point) | At least 2 SOL bought in the last 30 seconds. | 0.2614 | 0.7866 | 2.8735 | 0.2412 | 0.6992 |
| Strong launch (1 point) | The creator bought at least 2 SOL in its own launch block, or at least 2 snipers bought at launch. | 0.1931 | 0.8493 | 2.1224 | 0.1967 | 0.9156 |
| Third-party launch tool (1 point) | Launched through a third-party tool such as j7tracker, uxento, rapidlaunch, vortexdeployer, usepaid or googleapis, not pump.fun's own site. | 0.262 | 0.6119 | 2.8798 | 0.2375 | 0.7045 |
| Creator with past hits (1 point) | At least 10 of the creator's earlier coins had reached 2x by the moment. | 0.1376 | 0.5567 | 1.513 | 0.1655 | 0.734 |
| Bots waiting on it (1 point) | At least 100 failed transactions, meaning many bots were trying to get in. | 0.2813 | 0.5537 | 3.0919 | 0.2769 | 0.7392 |
| **a score of 9 or more** | | **0.5184** | **0.5478** | 5.6981 | 0.5503 | 0.7021 |
| **one pick per moment** | the top score of the moment, if 4 or more, ties to the higher tape_trades | **0.6** | **0.5955** | 6.5955 | 0.6644 | 0.664 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4522**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Rule `Busy crowd, not graduated`: At least 100 distinct buyers so far and the bonding curve is still below 80% (not graduated, not about to be).

```python
def rule(row):
    b = row.get('tape_buyers') or 0
    c = row.get('tape_curve_progress')
    c = 1.0 if c is None else c
    return b >= 100 and c < 0.8
```

Rule `Real holder base at a live market cap`: At least 25 buyers and 8 holders, market cap 30 to 150 SOL, curve below 80%.

```python
def rule(row):
    b = row.get('tape_buyers') or 0
    h = row.get('holders') or 0
    m = row.get('tape_mcap_sol') or 0
    c = row.get('tape_curve_progress')
    c = 1.0 if c is None else c
    return b >= 25 and h >= 8 and 30 <= m <= 150 and c < 0.8
```

Rule `Young coin with a fast inflow`: Under 60 seconds old, at least 5 SOL bought in the last 30 seconds by at least 7 buyers, curve below 50%.

```python
def rule(row):
    a = row.get('coin_age_s')
    a = 9999 if a is None else a
    s = row.get('tape_sol_in_30s') or 0
    b = row.get('tape_buyers') or 0
    c = row.get('tape_curve_progress')
    c = 1.0 if c is None else c
    return a <= 60 and s >= 5 and b >= 7 and c < 0.5
```

Rule `Not mayhem mode`: The coin was not launched in mayhem mode; the wallet never buys mayhem coins.

```python
def rule(row):
    v = row.get('coin_mayhem')
    return not (v is True or str(v).lower() == 'true')
```

Rule `Links a specific tweet`: The coin's Twitter link points to a specific tweet.

```python
def rule(row):
    return (row.get('info_twitter_kind') or '') == 'tweet'
```

Rule `Recent buying`: At least 2 SOL bought in the last 30 seconds.

```python
def rule(row):
    return (row.get('tape_sol_in_30s') or 0) >= 2
```

Rule `Strong launch`: The creator bought at least 2 SOL in its own launch block, or at least 2 snipers bought at launch.

```python
def rule(row):
    d = row.get('launch_dev_buy_sol') or 0
    s = row.get('launch_snipers') or 0
    return d >= 2 or s >= 2
```

Rule `Third-party launch tool`: Launched through a third-party tool such as j7tracker, uxento, rapidlaunch, vortexdeployer, usepaid or googleapis, not pump.fun's own site.

```python
def rule(row):
    h = (row.get('coin_launch_host') or '').lower()
    keys = ['j7tracker', 'uxento', 'rapidlaunch', 'vortexdeployer', 'googleapis', 'usepaid', 'extraction']
    return any(k in h for k in keys)
```

Rule `Creator with past hits`: At least 10 of the creator's earlier coins had reached 2x by the moment.

```python
def rule(row):
    return (row.get('creator_prior_hit_2x') or 0) >= 10
```

Rule `Bots waiting on it`: At least 100 failed transactions, meaning many bots were trying to get in.

```python
def rule(row):
    return (row.get('waiters_failed_txs') or 0) >= 100
```

