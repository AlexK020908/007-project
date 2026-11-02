# Playbook: 3vun

Made by: fake. 7 turns, $0.00.

## What the agent found

Scripted run: buys coins with heavy buying in the last 30 seconds.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot | more than 5 SOL bought in the last 30 seconds | 0.3142 | 0.5665 | 3.4566 | 0.3055 | 0.5738 |
| crowded | 30 or more buyers so far | 0.2453 | 0.8531 | 2.6988 | 0.2369 | 0.8502 |
| **any rule** | | **0.2254** | **0.8989** | 2.4792 | 0.2155 | 0.8893 |

Buys no rule explains (held-out): **0.1011**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `hot_30s`: more than 5 SOL bought in the last 30 s

```python
def feature(row):
    return (row.get('tape_sol_in_30s') or 0) > 5
```

Rule `hot`: more than 5 SOL bought in the last 30 seconds

```python
def rule(row):
    return bool(row.get('hot_30s'))
```

Rule `crowded`: 30 or more buyers so far

```python
def rule(row):
    return (row.get('tape_buyers') or 0) >= 30
```

