# Playbook: truno

Made by: single-prompt. 1 turns, $1.10.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Mid bonding curve (3 points) | The coin is part-way up its bonding curve: progress between 25% and 95% (not dead, not already graduated). | 0.4729 | 0.8887 | 5.1956 | 0.494 | 0.8906 |
| Heavy buying in last 30s (2 points) | At least 15 SOL of buys landed in the last 30 seconds. | 0.4777 | 0.7878 | 5.2475 | 0.4838 | 0.7963 |
| Very heavy buying in last 30s (1 point) | At least 40 SOL of buys landed in the last 30 seconds. | 0.5388 | 0.3395 | 5.9185 | 0.5498 | 0.3507 |
| Real holder base (2 points) | At least 10 wallets already hold the coin. | 0.4 | 0.8935 | 4.3942 | 0.4178 | 0.9196 |
| Crowd of buyers (1 point) | At least 30 distinct wallets have bought it so far. | 0.388 | 0.7558 | 4.2624 | 0.4074 | 0.7829 |
| Healthy market cap (1 point) | Market cap between 40 and 250 SOL: pumped off the launch floor but not graduated. | 0.372 | 0.9175 | 4.0862 | 0.3624 | 0.9284 |
| Not a mayhem coin (1 point) | Launched without mayhem mode. | 0.1228 | 1.0 | 1.349 | 0.1268 | 1.0 |
| Third-party launch tool (1 point) | Launched through a third-party tool (j7tracker, uxento, rapidlaunch and similar), not pump.fun's own site (ipfs.io). | 0.2212 | 0.795 | 2.4296 | 0.2081 | 0.8042 |
| Links a tweet (1 point) | Its Twitter link points to a specific tweet. | 0.211 | 0.9159 | 2.3174 | 0.199 | 0.9402 |
| Known wallet already in (1 point) | A wallet from the known list (cented, decu, 9qz7, fhbh_copybot and others) bought before the moment. | 0.53 | 0.2762 | 5.8219 | 0.6104 | 0.2041 |
| **a score of 10 or more** | | **0.6061** | **0.8118** | 6.6583 | 0.6378 | 0.8321 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7738** | **0.775** | 8.5004 | 0.7788 | 0.7816 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1882**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Rule `Mid bonding curve`: The coin is part-way up its bonding curve: progress between 25% and 95% (not dead, not already graduated).

```python
def rule(row):
    p = row.get('tape_curve_progress')
    return p is not None and 0.25 <= p <= 0.95
```

Rule `Heavy buying in last 30s`: At least 15 SOL of buys landed in the last 30 seconds.

```python
def rule(row):
    v = row.get('tape_sol_in_30s')
    return v is not None and v >= 15
```

Rule `Very heavy buying in last 30s`: At least 40 SOL of buys landed in the last 30 seconds.

```python
def rule(row):
    v = row.get('tape_sol_in_30s')
    return v is not None and v >= 40
```

Rule `Real holder base`: At least 10 wallets already hold the coin.

```python
def rule(row):
    h = row.get('holders')
    return h is not None and h >= 10
```

Rule `Crowd of buyers`: At least 30 distinct wallets have bought it so far.

```python
def rule(row):
    b = row.get('tape_buyers')
    return b is not None and b >= 30
```

Rule `Healthy market cap`: Market cap between 40 and 250 SOL: pumped off the launch floor but not graduated.

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    return m is not None and 40 <= m <= 250
```

Rule `Not a mayhem coin`: Launched without mayhem mode.

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `Third-party launch tool`: Launched through a third-party tool (j7tracker, uxento, rapidlaunch and similar), not pump.fun's own site (ipfs.io).

```python
def rule(row):
    h = row.get('coin_launch_host')
    return h is not None and h != '' and h != 'ipfs.io'
```

Rule `Links a tweet`: Its Twitter link points to a specific tweet.

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `Known wallet already in`: A wallet from the known list (cented, decu, 9qz7, fhbh_copybot and others) bought before the moment.

```python
def rule(row):
    n = row.get('who_known_names')
    return n is not None and str(n).strip() != ''
```

