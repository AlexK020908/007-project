# Playbook: tried

Made by: single-prompt. 1 turns, $1.02.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Hot pair with real crowd | Not a mayhem coin and priced in SOL. Market cap is between 70 and 3,000 SOL, at least 30 holders, and the top 10 holders own under half the supply. At least 10 SOL was bought in the last 30 seconds. This is the wallet's core entry: it buys a new pair that is already taking off, not a fresh launch. | 0.7241 | 0.5122 | 7.9655 | 0.7931 | 0.6832 |
| Big runner still pumping | Market cap is already above 3,000 SOL, but at least 100 SOL came in over the last 30 seconds. Supply is spread out: the top 10 hold under half and there are at least 500 holders. Not a mayhem coin. This catches large established runners like apeonfone and OTC while the buying is still intense. | None | 0.0 | None | 1.0 | 0.0396 |
| Known wallet already in, steady inflow | A wallet from the known list (cented, decu, truno, 9qz7 and others) has already bought. At least 5 SOL came in over the last 30 seconds. Market cap is between 70 and 3,000 SOL with at least 50 holders and the top 10 under half. Not a mayhem coin. This covers buys made with a smaller burst when a tracked wallet is present. | 0.7143 | 0.122 | 7.8571 | 0.9062 | 0.2871 |
| **any rule** | | **0.7** | **0.5122** | 7.7 | 0.8065 | 0.7426 |

Buys no rule explains (held-out): **0.4878**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Rule `Hot pair with real crowd`: Not a mayhem coin and priced in SOL. Market cap is between 70 and 3,000 SOL, at least 30 holders, and the top 10 holders own under half the supply. At least 10 SOL was bought in the last 30 seconds. This is the wallet's core entry: it buys a new pair that is already taking off, not a fresh launch.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v) if v is not None else 0.0
        except Exception:
            return 0.0
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    mcap = f('tape_mcap_sol')
    return (70 <= mcap <= 3000 and f('holders') >= 30 and f('holders_top10_share') < 0.5 and f('tape_sol_in_30s') >= 10)
```

Rule `Big runner still pumping`: Market cap is already above 3,000 SOL, but at least 100 SOL came in over the last 30 seconds. Supply is spread out: the top 10 hold under half and there are at least 500 holders. Not a mayhem coin. This catches large established runners like apeonfone and OTC while the buying is still intense.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v) if v is not None else 0.0
        except Exception:
            return 0.0
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    return f('tape_mcap_sol') > 3000 and f('tape_sol_in_30s') >= 100 and f('holders_top10_share') < 0.5 and f('holders') >= 500
```

Rule `Known wallet already in, steady inflow`: A wallet from the known list (cented, decu, truno, 9qz7 and others) has already bought. At least 5 SOL came in over the last 30 seconds. Market cap is between 70 and 3,000 SOL with at least 50 holders and the top 10 under half. Not a mayhem coin. This covers buys made with a smaller burst when a tracked wallet is present.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v) if v is not None else 0.0
        except Exception:
            return 0.0
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    names = row.get('who_known_names')
    if not names or str(names).strip() == '':
        return False
    mcap = f('tape_mcap_sol')
    return 70 <= mcap <= 3000 and f('tape_sol_in_30s') >= 5 and f('holders') >= 50 and f('holders_top10_share') < 0.5
```

