# Playbook: fhbh

Made by: single-prompt. 1 turns, $1.13.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Fresh non-SOL pair in its first 2 seconds | Buy a coin priced in a token other than SOL (SPCX, PUMP, xStocks and similar), without mayhem mode, while it is at most 2 seconds old, once at least 0.7 SOL has gone in (usually just the creator's launch buy). This is a sniper pattern on non-SOL launches. | 0.8751 | 0.406 | 9.4616 | 0.8797 | 0.4081 |
| Non-SOL pair whose creator bought and is still holding | Coin priced in a non-SOL token, not mayhem, at most 20 seconds old. The creator bought at least 0.7 SOL in its own launch block and still holds more than 1% of supply. The many skipped non-SOL coins usually had a dev who had already sold, or only a dust dev buy. | 0.6715 | 0.5104 | 7.2595 | 0.6828 | 0.4879 |
| Non-SOL pair already running up the curve | Coin priced in a non-SOL token, not mayhem, at most 20 seconds old, with bonding-curve progress already at 30% or more and at least 8 SOL bought in. These are fast movers on non-SOL launches. | 0.782 | 0.3705 | 8.4546 | 0.782 | 0.3554 |
| Known wallets cented or decu already in | Buy any young coin (at most 30 seconds old, not mayhem) where the known wallets 'cented' or 'decu' have already bought. These names show up only on coins it bought, never on coins it skipped. 9qz7 appears on both, so it is not a signal. | 0.6286 | 0.0481 | 6.7958 | 0.6644 | 0.0389 |
| **any rule** | | **0.675** | **0.6639** | 7.2977 | 0.6948 | 0.6524 |

Buys no rule explains (held-out): **0.3361**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Rule `Fresh non-SOL pair in its first 2 seconds`: Buy a coin priced in a token other than SOL (SPCX, PUMP, xStocks and similar), without mayhem mode, while it is at most 2 seconds old, once at least 0.7 SOL has gone in (usually just the creator's launch buy). This is a sniper pattern on non-SOL launches.

```python
def rule(row):
    q = row.get('coin_quote')
    if q is None or q == 'SOL':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    sol = row.get('tape_sol_in') or 0
    return age is not None and age <= 2 and sol >= 0.7

```

Rule `Non-SOL pair whose creator bought and is still holding`: Coin priced in a non-SOL token, not mayhem, at most 20 seconds old. The creator bought at least 0.7 SOL in its own launch block and still holds more than 1% of supply. The many skipped non-SOL coins usually had a dev who had already sold, or only a dust dev buy.

```python
def rule(row):
    q = row.get('coin_quote')
    if q is None or q == 'SOL':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    if age is None or age > 20:
        return False
    dev = row.get('launch_dev_buy_sol') or 0
    cs = row.get('holders_creator_share') or 0
    return dev >= 0.7 and cs > 0.01

```

Rule `Non-SOL pair already running up the curve`: Coin priced in a non-SOL token, not mayhem, at most 20 seconds old, with bonding-curve progress already at 30% or more and at least 8 SOL bought in. These are fast movers on non-SOL launches.

```python
def rule(row):
    q = row.get('coin_quote')
    if q is None or q == 'SOL':
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    if age is None or age > 20:
        return False
    cp = row.get('tape_curve_progress') or 0
    sol = row.get('tape_sol_in') or 0
    return cp >= 0.3 and sol >= 8

```

Rule `Known wallets cented or decu already in`: Buy any young coin (at most 30 seconds old, not mayhem) where the known wallets 'cented' or 'decu' have already bought. These names show up only on coins it bought, never on coins it skipped. 9qz7 appears on both, so it is not a signal.

```python
def rule(row):
    names = (row.get('who_known_names') or '').lower()
    if 'cented' not in names and 'decu' not in names:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    return age is not None and age <= 30

```

