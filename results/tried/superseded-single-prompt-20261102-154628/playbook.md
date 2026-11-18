# Playbook: tried

Made by: single-prompt. 1 turns, $1.05.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Hot non-mayhem coin with heavy recent buying | SOL-priced, non-mayhem coin that is at least half way up its bonding curve (or graduated), has 50+ holders, and took 10+ SOL of buys in the last 30 seconds. The top 10 holders must own under 50%, which excludes the oddly concentrated migrated tokens it ignores. | 0.75 | 0.5122 | 8.25 | 0.7955 | 0.6931 |
| Fresh third-party launch filling fast | Coin under 60 seconds old, launched with a third-party tool (not pump.fun's own ipfs.io), non-mayhem and priced in SOL. It has already taken 25+ SOL of buys from 10+ buyers and reached at least 40% curve progress. | 0.4 | 0.0488 | 4.4 | 0.7353 | 0.2475 |
| **any rule** | | **0.6875** | **0.5366** | 7.5625 | 0.7647 | 0.7723 |

Buys no rule explains (held-out): **0.4634**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Rule `Hot non-mayhem coin with heavy recent buying`: SOL-priced, non-mayhem coin that is at least half way up its bonding curve (or graduated), has 50+ holders, and took 10+ SOL of buys in the last 30 seconds. The top 10 holders must own under 50%, which excludes the oddly concentrated migrated tokens it ignores.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v) if v is not None else None
        except Exception:
            return None
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    q = row.get('coin_quote')
    if q is not None and q != 'SOL':
        return False
    sol30 = f('tape_sol_in_30s') or 0
    curve = f('tape_curve_progress') or 0
    holders = f('holders') or 0
    top10 = f('holders_top10_share')
    if top10 is None:
        top10 = 0
    return sol30 >= 10 and curve >= 0.5 and holders >= 50 and top10 < 0.5
```

Rule `Fresh third-party launch filling fast`: Coin under 60 seconds old, launched with a third-party tool (not pump.fun's own ipfs.io), non-mayhem and priced in SOL. It has already taken 25+ SOL of buys from 10+ buyers and reached at least 40% curve progress.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v) if v is not None else None
        except Exception:
            return None
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    q = row.get('coin_quote')
    if q is not None and q != 'SOL':
        return False
    host = row.get('coin_launch_host') or ''
    if host == '' or host == 'ipfs.io':
        return False
    age = f('coin_age_s')
    if age is None or age > 60:
        return False
    sol = f('tape_sol_in') or 0
    buyers = f('tape_buyers') or 0
    curve = f('tape_curve_progress') or 0
    return sol >= 25 and buyers >= 10 and curve >= 0.4
```

