# Playbook: tried

Made by: single-prompt. 1 turns, $1.00.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Heavy buying right now (3 points) | At least 30 SOL of buys landed in the last 30 seconds | 0.6944 | 0.6098 | 7.6389 | 0.7065 | 0.6436 |
| Some buying right now (1 point) | At least 5 SOL of buys in the last 30 seconds | 0.4667 | 0.8537 | 5.1333 | 0.377 | 0.9109 |
| Crowd of buyers (2 points) | At least 100 distinct wallets have bought the coin | 0.3608 | 0.8537 | 3.9691 | 0.3205 | 0.8218 |
| Real market cap, spread holders (2 points) | Market cap between 70 and 5000 SOL and the top 10 holders own under 60% of supply (not a dev-held fake graduate) | 0.5231 | 0.8293 | 5.7538 | 0.4826 | 0.8218 |
| Many holders (1 point) | At least 50 wallets hold the coin | 0.4337 | 0.878 | 4.7711 | 0.4109 | 0.8218 |
| Well along the curve (1 point) | Bonding curve at least 40% filled (or graduated) | 0.3248 | 0.9268 | 3.5726 | 0.3394 | 0.9307 |
| Known traders already in (1 point) | At least one wallet from the known list (decu, cented, truno, etc.) has bought | 0.3333 | 0.2195 | 3.6667 | 0.5493 | 0.3861 |
| Bots fighting to get in (1 point) | At least 1000 failed transactions from bots waiting on the coin | 0.4419 | 0.4634 | 4.8605 | 0.2857 | 0.6733 |
| Normal SOL coin, no mayhem (1 point) | Priced in SOL and not a mayhem-mode launch | 0.114 | 0.7561 | 1.2537 | 0.1158 | 1.0 |
| Tweet-linked, third-party launch (1 point) | Twitter link points to a specific tweet and the coin was made with a third-party launch tool (not ipfs.io) | 0.2178 | 0.5366 | 2.396 | 0.1872 | 0.7525 |
| **a score of 10 or more** | | **0.8621** | **0.6098** | 9.4828 | 0.8588 | 0.7228 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.9024** | **0.9024** | 9.9268 | 0.8641 | 0.8812 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3902**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Rule `Heavy buying right now`: At least 30 SOL of buys landed in the last 30 seconds

```python
def rule(row):
    v = row.get('tape_sol_in_30s') or 0
    return v >= 30
```

Rule `Some buying right now`: At least 5 SOL of buys in the last 30 seconds

```python
def rule(row):
    v = row.get('tape_sol_in_30s') or 0
    return v >= 5
```

Rule `Crowd of buyers`: At least 100 distinct wallets have bought the coin

```python
def rule(row):
    v = row.get('tape_buyers') or 0
    return v >= 100
```

Rule `Real market cap, spread holders`: Market cap between 70 and 5000 SOL and the top 10 holders own under 60% of supply (not a dev-held fake graduate)

```python
def rule(row):
    m = row.get('tape_mcap_sol') or 0
    t = row.get('holders_top10_share')
    if t is None:
        t = 1
    return 70 <= m <= 5000 and t < 0.6
```

Rule `Many holders`: At least 50 wallets hold the coin

```python
def rule(row):
    v = row.get('holders') or 0
    return v >= 50
```

Rule `Well along the curve`: Bonding curve at least 40% filled (or graduated)

```python
def rule(row):
    v = row.get('tape_curve_progress') or 0
    return v >= 0.4
```

Rule `Known traders already in`: At least one wallet from the known list (decu, cented, truno, etc.) has bought

```python
def rule(row):
    n = row.get('who_known_names')
    return bool(n) and str(n).strip() != ''
```

Rule `Bots fighting to get in`: At least 1000 failed transactions from bots waiting on the coin

```python
def rule(row):
    v = row.get('waiters_failed_txs') or 0
    return v >= 1000
```

Rule `Normal SOL coin, no mayhem`: Priced in SOL and not a mayhem-mode launch

```python
def rule(row):
    q = row.get('coin_quote')
    m = row.get('coin_mayhem')
    return (q is None or q == 'SOL') and not (m is True or str(m) == 'True')
```

Rule `Tweet-linked, third-party launch`: Twitter link points to a specific tweet and the coin was made with a third-party launch tool (not ipfs.io)

```python
def rule(row):
    k = row.get('info_twitter_kind')
    h = row.get('coin_launch_host') or ''
    return k == 'tweet' and h != '' and h != 'ipfs.io'
```

