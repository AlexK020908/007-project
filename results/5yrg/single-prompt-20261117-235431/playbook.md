# Playbook: 5yrg

Made by: single-prompt. 1 turns, $1.04.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Real crowd (2 points) | At least 100 distinct wallets have bought and at least 50 wallets still hold it | 0.2887 | 0.6619 | 3.176 | 0.2895 | 0.7288 |
| Healthy spread of holders (2 points) | Top 10 holders own between 10% and 50%, the creator holds under 10%, and it is not a mayhem-mode launch. This rules out the 85-SOL dev-buy coins where 79% sits with the creator, and dead coins that are fully dispersed. | 0.2509 | 0.8267 | 2.7595 | 0.2708 | 0.8481 |
| Market cap alive (1 point) | Market cap is at least 50 SOL: the coin has climbed well off the starting curve and is not a dead coin sitting near 28 SOL | 0.2477 | 0.7614 | 2.7246 | 0.2306 | 0.7884 |
| Buying right now (2 points) | At least 5 SOL of buys in the last 30 seconds | 0.3203 | 0.6051 | 3.5233 | 0.3056 | 0.5787 |
| Heavy buying right now (1 point) | At least 30 SOL of buys in the last 30 seconds | 0.5033 | 0.2188 | 5.5359 | 0.4139 | 0.1826 |
| Right behind a wallet it follows (3 points) | The previous buy, or the biggest buy in the last 2 seconds, came from a wallet this trader has bought right after at least 3 times before. This is a copytrade signal and can rely on same-block trades. | 1.0 | 0.0199 | 11.0 | 0.8571 | 0.0108 |
| Third-party launch tool (1 point) | Launched through j7tracker, uxento, rapidlaunch or extraction rather than pump.fun's own site | 0.1731 | 0.358 | 1.9038 | 0.1431 | 0.358 |
| Twitter link (1 point) | Has a Twitter link: a tweet, a profile or a community | 0.1271 | 0.858 | 1.3976 | 0.1162 | 0.7722 |
| Known trader in a live coin (1 point) | A wallet from the known list has bought, and the coin has at least 100 buyers | 0.3671 | 0.2983 | 4.0385 | 0.3308 | 0.2351 |
| Big buy just landed (1 point) | The biggest buy in the last 2 seconds was at least 2 SOL | 0.5306 | 0.0739 | 5.8367 | 0.4386 | 0.0904 |
| **a score of 8 or more** | | **0.5281** | **0.4545** | 5.8086 | 0.4952 | 0.4665 |
| **one pick per moment** | the top score of the moment, if 3 or more, ties to the higher tape_largest_buy_sol | **0.5783** | **0.5767** | 6.3618 | 0.5164 | 0.5136 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.5455**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Rule `Real crowd`: At least 100 distinct wallets have bought and at least 50 wallets still hold it

```python
def rule(row):
    b = row.get('tape_buyers') or 0
    h = row.get('holders') or 0
    return b >= 100 and h >= 50
```

Rule `Healthy spread of holders`: Top 10 holders own between 10% and 50%, the creator holds under 10%, and it is not a mayhem-mode launch. This rules out the 85-SOL dev-buy coins where 79% sits with the creator, and dead coins that are fully dispersed.

```python
def rule(row):
    t = row.get('holders_top10_share')
    c = row.get('holders_creator_share') or 0
    if t is None:
        return False
    return 0.1 <= t <= 0.5 and c < 0.1 and not row.get('coin_mayhem')
```

Rule `Market cap alive`: Market cap is at least 50 SOL: the coin has climbed well off the starting curve and is not a dead coin sitting near 28 SOL

```python
def rule(row):
    m = row.get('tape_mcap_sol') or 0
    return m >= 50
```

Rule `Buying right now`: At least 5 SOL of buys in the last 30 seconds

```python
def rule(row):
    s = row.get('tape_sol_in_30s') or 0
    return s >= 5
```

Rule `Heavy buying right now`: At least 30 SOL of buys in the last 30 seconds

```python
def rule(row):
    s = row.get('tape_sol_in_30s') or 0
    return s >= 30
```

Rule `Right behind a wallet it follows`: The previous buy, or the biggest buy in the last 2 seconds, came from a wallet this trader has bought right after at least 3 times before. This is a copytrade signal and can rely on same-block trades.

```python
def rule(row):
    a = row.get('lead_prev_wallet_followed') or 0
    b = row.get('lead_big_wallet_followed') or 0
    return max(a, b) >= 3
```

Rule `Third-party launch tool`: Launched through j7tracker, uxento, rapidlaunch or extraction rather than pump.fun's own site

```python
def rule(row):
    h = (row.get('coin_launch_host') or '').lower()
    return any(k in h for k in ['j7tracker', 'uxento', 'rapidlaunch', 'extraction'])
```

Rule `Twitter link`: Has a Twitter link: a tweet, a profile or a community

```python
def rule(row):
    k = row.get('info_twitter_kind')
    return k in ('tweet', 'profile', 'community')
```

Rule `Known trader in a live coin`: A wallet from the known list has bought, and the coin has at least 100 buyers

```python
def rule(row):
    n = row.get('who_known_names')
    b = row.get('tape_buyers') or 0
    return bool(n) and b >= 100
```

Rule `Big buy just landed`: The biggest buy in the last 2 seconds was at least 2 SOL

```python
def rule(row):
    s = row.get('lead_big_sol') or 0
    return s >= 2
```

