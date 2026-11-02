# Playbook: 3pwx

Made by: fake. 7 turns, $0.00.

## What the agent found

Scripted run: buys coins with heavy buying in the last 30 seconds.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot | more than 5 SOL bought in the last 30 seconds | 0.3016 | 0.6 | 3.3151 | 0.2594 | 0.4991 |
| crowded | 30 or more buyers so far | 0.3143 | 0.7388 | 3.4548 | 0.3113 | 0.812 |
| **any rule** | | **0.2805** | **0.9015** | 3.0838 | 0.2703 | 0.9179 |

Buys no rule explains (held-out): **0.0985**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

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

