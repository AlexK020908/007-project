# Playbook: cented

Made by: single-prompt. 1 turns, $1.00.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| very_young (2 points) | Coin is at most 10 seconds old at the moment (it buys brand-new pairs right after launch) | 0.2525 | 0.7662 | 2.7703 | 0.2521 | 0.7607 |
| young_ok (1 point) | Coin is at most 30 seconds old (weaker version of the youth sign) | 0.111 | 0.8697 | 1.2173 | 0.1135 | 0.8846 |
| heavy_recent_buying (2 points) | At least 5 SOL of buys in the last 30 seconds | 0.2657 | 0.8799 | 2.9145 | 0.2446 | 0.8973 |
| burst_last_5s (1 point) | At least 2 SOL of buys in the last 5 seconds (live momentum right now) | 0.4261 | 0.8381 | 4.6744 | 0.4125 | 0.8383 |
| mcap_holding_gains (2 points) | Market cap between 35 and 200 SOL: early buying has pushed it up and it has not been dumped back to launch level | 0.2597 | 0.7741 | 2.8486 | 0.237 | 0.7764 |
| curve_mid (1 point) | Bonding curve between 15% and 80% filled, so the coin is neither dead nor about to graduate | 0.3303 | 0.7417 | 3.6232 | 0.3074 | 0.7236 |
| many_holders (1 point) | At least 8 holders and at least 10 distinct buyers | 0.2575 | 0.5111 | 2.8243 | 0.2692 | 0.5216 |
| sniped_launch (1 point) | At least 2 snipers in the launch block, or at least 5 buys in the first 5 seconds | 0.1935 | 0.8831 | 2.1226 | 0.1888 | 0.9056 |
| not_mayhem (1 point) | Not a mayhem-mode coin; mayhem coins are almost never bought | 0.1195 | 1.0 | 1.3111 | 0.1198 | 0.9998 |
| not_dumped (1 point) | Price has not fallen more than 30% from its high | 0.0936 | 0.9803 | 1.0267 | 0.096 | 0.9886 |
| copybot_in (1 point) | A known copy-trading wallet (fhbh_copybot or 9qz7) has already bought | 0.3294 | 0.0885 | 3.6136 | 0.3407 | 0.0613 |
| active_now (1 point) | The last trade was at most 2 seconds ago | 0.1933 | 0.9155 | 2.1208 | 0.1912 | 0.9187 |
| **a score of 13 or more** | | **0.6046** | **0.5434** | 6.6321 | 0.5833 | 0.5524 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_sol_in_5s | **0.6359** | **0.6359** | 6.9754 | 0.6326 | 0.6337 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4566**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Rule `very_young`: Coin is at most 10 seconds old at the moment (it buys brand-new pairs right after launch)

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 10
```

Rule `young_ok`: Coin is at most 30 seconds old (weaker version of the youth sign)

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 30
```

Rule `heavy_recent_buying`: At least 5 SOL of buys in the last 30 seconds

```python
def rule(row):
    v = row.get('tape_sol_in_30s')
    return v is not None and v >= 5
```

Rule `burst_last_5s`: At least 2 SOL of buys in the last 5 seconds (live momentum right now)

```python
def rule(row):
    v = row.get('tape_sol_in_5s')
    return v is not None and v >= 2
```

Rule `mcap_holding_gains`: Market cap between 35 and 200 SOL: early buying has pushed it up and it has not been dumped back to launch level

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    return m is not None and 35 <= m <= 200
```

Rule `curve_mid`: Bonding curve between 15% and 80% filled, so the coin is neither dead nor about to graduate

```python
def rule(row):
    p = row.get('tape_curve_progress')
    return p is not None and 0.15 <= p <= 0.8
```

Rule `many_holders`: At least 8 holders and at least 10 distinct buyers

```python
def rule(row):
    h = row.get('holders') or 0
    b = row.get('tape_buyers') or 0
    return h >= 8 and b >= 10
```

Rule `sniped_launch`: At least 2 snipers in the launch block, or at least 5 buys in the first 5 seconds

```python
def rule(row):
    s = row.get('launch_snipers') or 0
    b = row.get('launch_buys_5s') or 0
    return s >= 2 or b >= 5
```

Rule `not_mayhem`: Not a mayhem-mode coin; mayhem coins are almost never bought

```python
def rule(row):
    m = row.get('coin_mayhem')
    return not (m is True or str(m).lower() == 'true')
```

Rule `not_dumped`: Price has not fallen more than 30% from its high

```python
def rule(row):
    d = row.get('tape_drawdown_from_max')
    c = row.get('tape_change_30s')
    if d is not None and d > 0.3:
        return False
    if c is not None and c < -0.3:
        return False
    return True
```

Rule `copybot_in`: A known copy-trading wallet (fhbh_copybot or 9qz7) has already bought

```python
def rule(row):
    n = str(row.get('who_known_names') or '')
    return ('fhbh' in n) or ('9qz7' in n)
```

Rule `active_now`: The last trade was at most 2 seconds ago

```python
def rule(row):
    s = row.get('tape_secs_since_last_trade')
    return s is not None and s <= 2
```

