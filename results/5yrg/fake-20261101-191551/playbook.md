# Playbook: 5yrg

Made by: fake. 7 turns, $0.00.

## What the agent found

Scripted run: buys coins with heavy buying in the last 30 seconds.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot | more than 5 SOL bought in the last 30 seconds | 0.3213 | 0.6051 | 3.5339 | 0.3059 | 0.5787 |
| crowded | 30 or more buyers so far | 0.1871 | 0.8636 | 2.0578 | 0.1835 | 0.9114 |
| **any rule** | | **0.1792** | **0.9205** | 1.9712 | 0.1708 | 0.9259 |

Buys no rule explains (held-out): **0.0795**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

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

