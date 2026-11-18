# Playbook: pxgq

Made by: single-prompt. 1 turns, $0.98.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Live runner, not mayhem | A normal (non-mayhem) coin that is already trading as a real market: market cap 40 to 1000 SOL, at least 15 holders, creator holding under 7%, top 10 holders under 36%, and price not dumping (down less than 20% over the last 30 s, or too young to tell). | 0.2324 | 0.2359 | 2.5567 | 0.36 | 0.476 |
| Early small mover, not mayhem | A normal (non-mayhem) coin under 10 minutes old that has just started to move: market cap 29 to 40 SOL, so a few SOL have come in above the untouched launch price. It has 2 to 15 holders and the creator holds under 5%. | 0.1983 | 0.3493 | 2.1811 | 0.1437 | 0.205 |
| **any rule** | | **0.2108** | **0.5852** | 2.3184 | 0.2478 | 0.681 |

Buys no rule explains (held-out): **0.4148**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Rule `Live runner, not mayhem`: A normal (non-mayhem) coin that is already trading as a real market: market cap 40 to 1000 SOL, at least 15 holders, creator holding under 7%, top 10 holders under 36%, and price not dumping (down less than 20% over the last 30 s, or too young to tell).

```python
def rule(row):
    def f(k, d=None):
        v = row.get(k)
        try:
            return float(v) if v is not None and v != '' else d
        except Exception:
            return d
    m = row.get('coin_mayhem')
    if m is True or str(m).lower() == 'true':
        return False
    mcap = f('tape_mcap_sol')
    holders = f('holders', 0)
    cs = f('holders_creator_share', 0)
    top10 = f('holders_top10_share', 1)
    ch = f('tape_change_30s')
    if mcap is None:
        return False
    if not (40 <= mcap <= 1000):
        return False
    if holders < 15 or cs >= 0.07 or top10 >= 0.36:
        return False
    if ch is not None and ch <= -0.2:
        return False
    return True

```

Rule `Early small mover, not mayhem`: A normal (non-mayhem) coin under 10 minutes old that has just started to move: market cap 29 to 40 SOL, so a few SOL have come in above the untouched launch price. It has 2 to 15 holders and the creator holds under 5%.

```python
def rule(row):
    def f(k, d=None):
        v = row.get(k)
        try:
            return float(v) if v is not None and v != '' else d
        except Exception:
            return d
    m = row.get('coin_mayhem')
    if m is True or str(m).lower() == 'true':
        return False
    mcap = f('tape_mcap_sol')
    holders = f('holders', 0)
    cs = f('holders_creator_share', 0)
    age = f('coin_age_s', 99999)
    if mcap is None:
        return False
    return (29 <= mcap < 40) and (2 <= holders <= 15) and cs < 0.05 and age < 600

```

