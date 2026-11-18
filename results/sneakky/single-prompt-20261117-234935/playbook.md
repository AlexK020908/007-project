# Playbook: sneakky

Made by: single-prompt. 1 turns, $1.07.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Real crowd (2 points) | At least 100 distinct buyers so far and at least 30 current holders: a coin with real trading, not a dead fresh launch. | 0.3053 | 1.0 | 3.3579 | 0.2787 | 0.9286 |
| Far along the curve, genuinely (2 points) | Bonding curve at least half filled, top 10 holders own under 80%, and the creator holds under 50%. This leaves out the fake 'graduated' clones where the creator still holds about 79%. | 0.3958 | 0.9828 | 4.3542 | 0.3832 | 0.9286 |
| Spread-out holders (2 points) | Top 10 holders own under half the supply, with at least 30 holders. | 0.3457 | 0.9655 | 3.8025 | 0.3189 | 0.8622 |
| Sane market cap (1 point) | Market cap between 40 and 50,000 SOL: past launch level but not an absurd fake valuation. | 0.2522 | 0.9828 | 2.7743 | 0.2322 | 0.9796 |
| Money flowing in now (2 points) | At least 10 SOL of buys in the last 30 seconds. | 0.4457 | 0.7069 | 4.9022 | 0.4765 | 0.7245 |
| Heavy buying now (1 point) | At least 30 SOL of buys in the last 30 seconds, and at least 10 distinct buyers in that window. | 0.7442 | 0.5517 | 8.186 | 0.6543 | 0.5408 |
| Price rising (1 point) | Price up more than 10% over the last 30 seconds. | 0.3279 | 0.3448 | 3.6066 | 0.395 | 0.4796 |
| Known wallet in (1 point) | At least one wallet from the known list (cented, truno, decu, 9qz7 and others) has already bought. | 0.268 | 0.4483 | 2.9485 | 0.3982 | 0.449 |
| Bots crowding in (1 point) | At least 200 failed transactions on the coin: many bots competing to get in. | 0.2375 | 0.6552 | 2.6125 | 0.1918 | 0.7398 |
| Right behind a followed wallet (3 points) | The buy just before it came from a wallet it has followed at least 3 times before, landing within 2 blocks. Same-block cases are only visible to a copy bot. | 1.0 | 0.0172 | 11.0 | 1.0 | 0.0357 |
| Behind a big followed buy (2 points) | The biggest buy in the 2 seconds before was at least 1 SOL, from a wallet it has followed at least 2 times before. | 1.0 | 0.0172 | 11.0 | 1.0 | 0.0306 |
| Normal launch (1 point) | Not a mayhem-mode coin, and it has a name. | 0.1057 | 0.8966 | 1.1626 | 0.1119 | 0.9694 |
| **a score of 11 or more** | | **0.6552** | **0.6552** | 7.2069 | 0.6868 | 0.6378 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_mcap_sol | **0.8103** | **0.8103** | 8.9138 | 0.801 | 0.801 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3448**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Rule `Real crowd`: At least 100 distinct buyers so far and at least 30 current holders: a coin with real trading, not a dead fresh launch.

```python
def rule(row):
    b = row.get('tape_buyers') or 0
    h = row.get('holders') or 0
    return b >= 100 and h >= 30
```

Rule `Far along the curve, genuinely`: Bonding curve at least half filled, top 10 holders own under 80%, and the creator holds under 50%. This leaves out the fake 'graduated' clones where the creator still holds about 79%.

```python
def rule(row):
    c = row.get('tape_curve_progress') or 0
    t = row.get('holders_top10_share')
    cs = row.get('holders_creator_share') or 0
    return c >= 0.5 and t is not None and t < 0.8 and cs < 0.5
```

Rule `Spread-out holders`: Top 10 holders own under half the supply, with at least 30 holders.

```python
def rule(row):
    t = row.get('holders_top10_share')
    h = row.get('holders') or 0
    return t is not None and t < 0.5 and h >= 30
```

Rule `Sane market cap`: Market cap between 40 and 50,000 SOL: past launch level but not an absurd fake valuation.

```python
def rule(row):
    m = row.get('tape_mcap_sol') or 0
    return 40 <= m <= 50000
```

Rule `Money flowing in now`: At least 10 SOL of buys in the last 30 seconds.

```python
def rule(row):
    return (row.get('tape_sol_in_30s') or 0) >= 10
```

Rule `Heavy buying now`: At least 30 SOL of buys in the last 30 seconds, and at least 10 distinct buyers in that window.

```python
def rule(row):
    return (row.get('tape_sol_in_30s') or 0) >= 30 and (row.get('tape_buyers_30s') or 0) >= 10
```

Rule `Price rising`: Price up more than 10% over the last 30 seconds.

```python
def rule(row):
    c = row.get('tape_change_30s')
    return c is not None and c > 0.1
```

Rule `Known wallet in`: At least one wallet from the known list (cented, truno, decu, 9qz7 and others) has already bought.

```python
def rule(row):
    n = row.get('who_known_names')
    k = row.get('who_known_buyers') or 0
    return bool(n) or k >= 1
```

Rule `Bots crowding in`: At least 200 failed transactions on the coin: many bots competing to get in.

```python
def rule(row):
    return (row.get('waiters_failed_txs') or 0) >= 200
```

Rule `Right behind a followed wallet`: The buy just before it came from a wallet it has followed at least 3 times before, landing within 2 blocks. Same-block cases are only visible to a copy bot.

```python
def rule(row):
    f = row.get('lead_prev_wallet_followed') or 0
    s = row.get('lead_prev_slots_before')
    return f >= 3 and s is not None and s <= 2
```

Rule `Behind a big followed buy`: The biggest buy in the 2 seconds before was at least 1 SOL, from a wallet it has followed at least 2 times before.

```python
def rule(row):
    f = row.get('lead_big_wallet_followed') or 0
    s = row.get('lead_big_sol') or 0
    return f >= 2 and s >= 1
```

Rule `Normal launch`: Not a mayhem-mode coin, and it has a name.

```python
def rule(row):
    m = row.get('coin_mayhem')
    return (m is False or m in (0, 'False', 'false', None)) and bool(row.get('coin_name'))
```

