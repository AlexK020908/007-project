# Playbook: 3vun

Made by: single-prompt. 1 turns, $0.95.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Mid-curve (2 points) | Bonding curve is between 25% and 90% filled: past the dead-start stage but not yet graduated | 0.3927 | 0.7389 | 4.3201 | 0.3794 | 0.752 |
| Fresh buying pressure (2 points) | At least 1.5 SOL of buys landed in the last 30 seconds | 0.2589 | 0.8051 | 2.8484 | 0.2572 | 0.798 |
| Real, spread-out holder base (2 points) | At least 20 holders, and the top 10 hold no more than 45% of supply | 0.3955 | 0.7389 | 4.3503 | 0.3934 | 0.7605 |
| Market cap in the sweet spot (1 point) | Market cap between 40 and 400 SOL | 0.3129 | 0.7927 | 3.4424 | 0.3029 | 0.8178 |
| Plain SOL launch, no mayhem (1 point) | Priced in SOL and not a mayhem-mode coin | 0.1141 | 0.8429 | 1.2552 | 0.1123 | 0.7934 |
| Bots are fighting to get in (1 point) | 100 or more failed transactions on the coin, a sign that many bots are racing for it | 0.222 | 0.5367 | 2.4415 | 0.1993 | 0.6708 |
| Broad buyer count (1 point) | At least 40 distinct wallets have bought so far | 0.2651 | 0.8153 | 2.9165 | 0.2562 | 0.8087 |
| Recurring fast wallets just bought (1 point) | One of the wallets seen again and again just before its buys (ssssswdk..., omegoMAe1..., 5veTCy9e..., 64hP97Bw...) is among the last 30 seconds of buyers | 0.4962 | 0.0953 | 5.4583 | 0.4686 | 0.2582 |
| Bought right behind a wallet it follows (3 points) | The last buy before the moment came from a wallet this trader has followed at least 3 times before | 0.4737 | 0.0065 | 5.2105 | 0.2626 | 0.0148 |
| Creator has sold out (1 point) | The creator holds under 5% of supply and the coin is not dev-heavy | 0.1932 | 0.8087 | 2.1247 | 0.1806 | 0.8036 |
| **a score of 8 or more** | | **0.4522** | **0.7091** | 4.9745 | 0.4455 | 0.7287 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_change_30s | **0.5735** | **0.576** | 6.3085 | 0.5661 | 0.5687 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2909**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Rule `Mid-curve`: Bonding curve is between 25% and 90% filled: past the dead-start stage but not yet graduated

```python
def rule(row):
    p = row.get('tape_curve_progress')
    return p is not None and 0.25 <= p <= 0.9
```

Rule `Fresh buying pressure`: At least 1.5 SOL of buys landed in the last 30 seconds

```python
def rule(row):
    v = row.get('tape_sol_in_30s')
    return v is not None and v >= 1.5
```

Rule `Real, spread-out holder base`: At least 20 holders, and the top 10 hold no more than 45% of supply

```python
def rule(row):
    h = row.get('holders')
    t = row.get('holders_top10_share')
    return h is not None and h >= 20 and t is not None and t <= 0.45
```

Rule `Market cap in the sweet spot`: Market cap between 40 and 400 SOL

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    return m is not None and 40 <= m <= 400
```

Rule `Plain SOL launch, no mayhem`: Priced in SOL and not a mayhem-mode coin

```python
def rule(row):
    q = row.get('coin_quote')
    return q == 'SOL' and not row.get('coin_mayhem')
```

Rule `Bots are fighting to get in`: 100 or more failed transactions on the coin, a sign that many bots are racing for it

```python
def rule(row):
    f = row.get('waiters_failed_txs')
    return f is not None and f >= 100
```

Rule `Broad buyer count`: At least 40 distinct wallets have bought so far

```python
def rule(row):
    b = row.get('tape_buyers')
    return b is not None and b >= 40
```

Rule `Recurring fast wallets just bought`: One of the wallets seen again and again just before its buys (ssssswdk..., omegoMAe1..., 5veTCy9e..., 64hP97Bw...) is among the last 30 seconds of buyers

```python
def rule(row):
    s = row.get('who_buyers_30s') or ''
    keys = ['ssssswdk4RR8', 'omegoMAe1AMY', '5veTCy9eDaL6', '64hP97Bwr5Pu']
    return any(k in s for k in keys)
```

Rule `Bought right behind a wallet it follows`: The last buy before the moment came from a wallet this trader has followed at least 3 times before

```python
def rule(row):
    f = row.get('lead_prev_wallet_followed')
    return f is not None and f >= 3
```

Rule `Creator has sold out`: The creator holds under 5% of supply and the coin is not dev-heavy

```python
def rule(row):
    c = row.get('holders_creator_share')
    return c is not None and c < 0.05 and (row.get('tape_trades') or 0) >= 50
```

