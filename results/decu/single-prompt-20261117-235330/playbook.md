# Playbook: decu

Made by: single-prompt. 1 turns, $1.08.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| strong_recent_inflow (3 points) | At least 15 SOL of buying in the last 30 seconds, while the curve is not yet full (progress under 0.97) | 0.4851 | 0.7228 | 5.3302 | 0.4522 | 0.735 |
| mid_curve (2 points) | Bonding curve between 15% and 95% filled: it is moving but has not graduated | 0.3913 | 0.939 | 4.2991 | 0.3652 | 0.9074 |
| bots_waiting_and_active (2 points) | At least 100 failed transactions from bots waiting on the coin, and at least 5 SOL bought in the last 30 seconds | 0.4676 | 0.6081 | 5.1379 | 0.3847 | 0.7879 |
| many_buyers (1 point) | At least 15 distinct buyers so far | 0.2966 | 0.8759 | 3.2583 | 0.2938 | 0.859 |
| many_holders (1 point) | At least 10 wallets hold the coin | 0.3983 | 0.8897 | 4.3762 | 0.3997 | 0.8512 |
| third_party_launcher (1 point) | Launched through a third-party tool (j7tracker, uxento, rapidlaunch and similar) rather than pump.fun's own site | 0.2482 | 0.6052 | 2.7271 | 0.2173 | 0.6882 |
| tweet_link (1 point) | Twitter link points to a specific tweet | 0.1948 | 0.8208 | 2.1399 | 0.1761 | 0.8847 |
| sniped_launch_with_dev_buy (1 point) | At least 2 snipers in the launch block and a creator buy of at least 1.5 SOL | 0.3167 | 0.6923 | 3.4799 | 0.2847 | 0.7467 |
| healthy_mcap (1 point) | Market cap between 35 and 400 SOL | 0.3064 | 0.9485 | 3.3669 | 0.2738 | 0.9381 |
| young (1 point) | Coin is at most 60 seconds old | 0.0865 | 0.7467 | 0.9504 | 0.0891 | 0.784 |
| not_mayhem (1 point) | Not a mayhem-mode coin | 0.1211 | 1.0 | 1.331 | 0.1217 | 1.0 |
| busy_first_seconds (1 point) | At least 10 buys in the coin's first 5 seconds | 0.3265 | 0.7576 | 3.5867 | 0.3145 | 0.7664 |
| **a score of 13 or more** | | **0.6236** | **0.5951** | 6.8512 | 0.5989 | 0.669 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_sol_in_5s | **0.7326** | **0.7337** | 8.0491 | 0.7221 | 0.7226 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4049**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Rule `strong_recent_inflow`: At least 15 SOL of buying in the last 30 seconds, while the curve is not yet full (progress under 0.97)

```python
def rule(row):
    s = row.get('tape_sol_in_30s') or 0
    p = row.get('tape_curve_progress')
    p = 0 if p is None else p
    return s >= 15 and p < 0.97
```

Rule `mid_curve`: Bonding curve between 15% and 95% filled: it is moving but has not graduated

```python
def rule(row):
    p = row.get('tape_curve_progress')
    return p is not None and 0.15 <= p <= 0.95
```

Rule `bots_waiting_and_active`: At least 100 failed transactions from bots waiting on the coin, and at least 5 SOL bought in the last 30 seconds

```python
def rule(row):
    w = row.get('waiters_failed_txs') or 0
    s = row.get('tape_sol_in_30s') or 0
    return w >= 100 and s >= 5
```

Rule `many_buyers`: At least 15 distinct buyers so far

```python
def rule(row):
    return (row.get('tape_buyers') or 0) >= 15
```

Rule `many_holders`: At least 10 wallets hold the coin

```python
def rule(row):
    return (row.get('holders') or 0) >= 10
```

Rule `third_party_launcher`: Launched through a third-party tool (j7tracker, uxento, rapidlaunch and similar) rather than pump.fun's own site

```python
def rule(row):
    h = (row.get('coin_launch_host') or '').lower()
    return any(k in h for k in ['j7tracker','uxento','rapidlaunch','fast-ipfs','sdfgsdfsdf','mwmwmw'])
```

Rule `tweet_link`: Twitter link points to a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `sniped_launch_with_dev_buy`: At least 2 snipers in the launch block and a creator buy of at least 1.5 SOL

```python
def rule(row):
    return (row.get('launch_snipers') or 0) >= 2 and (row.get('launch_dev_buy_sol') or 0) >= 1.5
```

Rule `healthy_mcap`: Market cap between 35 and 400 SOL

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    return m is not None and 35 <= m <= 400
```

Rule `young`: Coin is at most 60 seconds old

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 60
```

Rule `not_mayhem`: Not a mayhem-mode coin

```python
def rule(row):
    return row.get('coin_mayhem') in (False, 'False', None, 0)
```

Rule `busy_first_seconds`: At least 10 buys in the coin's first 5 seconds

```python
def rule(row):
    return (row.get('launch_buys_5s') or 0) >= 10
```

