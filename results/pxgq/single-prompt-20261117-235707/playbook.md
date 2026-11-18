# Playbook: pxgq

Made by: single-prompt. 1 turns, $0.87.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (1 point) | Normal launch: mayhem mode is off. None of the buys in the sample were mayhem coins, while many skipped coins were. | 0.1213 | 0.9941 | 1.3339 | 0.1205 | 0.9988 |
| real_crowd (2 points) | At least 10 distinct wallets have bought and at least 5 wallets hold it. | 0.1927 | 0.6364 | 2.12 | 0.2049 | 0.8329 |
| mid_curve (2 points) | Bonding curve is between 5% and 95% filled: already moving but not graduated. | 0.18 | 0.6826 | 1.9803 | 0.2137 | 0.8437 |
| sane_mcap (1 point) | Market cap between 30 and 300 SOL. This rules out dead coins and the fake coins with huge market caps. | 0.1639 | 0.7095 | 1.8024 | 0.1909 | 0.8727 |
| fresh_buying (2 points) | At least 1 SOL was bought in the last 30 seconds and the price did not fall over those 30 seconds. | 0.1623 | 0.4274 | 1.7854 | 0.2096 | 0.5163 |
| spread_holders (1 point) | Top 10 holders own under 40% of supply and the creator owns under 10%. | 0.1393 | 0.8472 | 1.532 | 0.1524 | 0.9098 |
| sol_paired (1 point) | Priced in SOL (most of its buys) or in a pump/bonk-style token. | 0.0917 | 0.9303 | 1.0092 | 0.0894 | 0.8937 |
| young_enough (1 point) | Coin is between 15 seconds and 30 minutes old. | 0.0955 | 0.911 | 1.0502 | 0.0909 | 0.8574 |
| no_whale_dev (1 point) | Creator's own buy at launch is under 10 SOL. This excludes the 85-SOL fake reserve-style coins. | 0.0929 | 0.9832 | 1.0221 | 0.0926 | 0.9537 |
| real_volume (1 point) | At least 5 SOL of total buying so far, and the coin has not graduated to the AMM. | 0.1594 | 0.6835 | 1.7529 | 0.1762 | 0.8397 |
| **a score of 11 or more** | | **0.2599** | **0.5348** | 2.8588 | 0.324 | 0.6887 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_change_30s | **0.2992** | **0.3065** | 3.291 | 0.4473 | 0.4551 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4652**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Rule `not_mayhem`: Normal launch: mayhem mode is off. None of the buys in the sample were mayhem coins, while many skipped coins were.

```python
def rule(row):
    return row.get('coin_mayhem') in (False, 'False', 0, None)
```

Rule `real_crowd`: At least 10 distinct wallets have bought and at least 5 wallets hold it.

```python
def rule(row):
    b = row.get('tape_buyers') or 0
    h = row.get('holders') or 0
    return b >= 10 and h >= 5
```

Rule `mid_curve`: Bonding curve is between 5% and 95% filled: already moving but not graduated.

```python
def rule(row):
    p = row.get('tape_curve_progress')
    if p is None:
        return False
    return 0.05 <= p < 0.95
```

Rule `sane_mcap`: Market cap between 30 and 300 SOL. This rules out dead coins and the fake coins with huge market caps.

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    if m is None:
        return False
    return 30 <= m <= 300
```

Rule `fresh_buying`: At least 1 SOL was bought in the last 30 seconds and the price did not fall over those 30 seconds.

```python
def rule(row):
    s = row.get('tape_sol_in_30s') or 0
    c = row.get('tape_change_30s')
    return s >= 1 and (c is None or c >= 0)
```

Rule `spread_holders`: Top 10 holders own under 40% of supply and the creator owns under 10%.

```python
def rule(row):
    t = row.get('holders_top10_share')
    c = row.get('holders_creator_share')
    if t is None:
        return False
    return 0.01 < t < 0.4 and (c is None or c < 0.1)
```

Rule `sol_paired`: Priced in SOL (most of its buys) or in a pump/bonk-style token.

```python
def rule(row):
    q = row.get('coin_quote') or 'SOL'
    return q == 'SOL' or q.endswith('pump') or q.startswith('DezX')
```

Rule `young_enough`: Coin is between 15 seconds and 30 minutes old.

```python
def rule(row):
    a = row.get('coin_age_s')
    if a is None:
        return False
    return 15 <= a <= 1800
```

Rule `no_whale_dev`: Creator's own buy at launch is under 10 SOL. This excludes the 85-SOL fake reserve-style coins.

```python
def rule(row):
    d = row.get('launch_dev_buy_sol')
    return d is None or d < 10
```

Rule `real_volume`: At least 5 SOL of total buying so far, and the coin has not graduated to the AMM.

```python
def rule(row):
    s = row.get('tape_sol_in') or 0
    amm = row.get('tape_on_amm')
    return s >= 5 and amm not in (True, 'True', 1)
```

