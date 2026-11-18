# Playbook: cented

Made by: single-prompt. 1 turns, $0.99.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Fresh launch with a fast crowd | A non-mayhem coin no more than 12 seconds old where at least 5 wallets have already bought and the bonding curve is 15% to 80% filled (roughly 35 to 150 SOL market cap). This is the wallet's core pattern: it buys new pairs in the first seconds once real money has piled in, and does not chase coins that have already graduated. | 0.5441 | 0.5363 | 5.9684 | 0.5312 | 0.5583 |
| Young coin with 8+ SOL in and a rising market cap | A non-mayhem coin up to 15 seconds old with at least 8 SOL of buys in the last 30 seconds and a market cap of 35 to 200 SOL. This catches buys where few wallets but large amounts have come in, such as dev or sniper launches of 3 to 10 SOL. | 0.5119 | 0.56 | 5.6157 | 0.4891 | 0.5715 |
| Copy-bot wallets already in | A known copy-trading wallet (fhbh_copybot or 9qz7) has already bought, the coin is no more than 15 seconds old, and at least 5 SOL has come in. The wallet often lands in the same coins as these bots. Bots act on the same signal, so a person would usually see this only after the fact. | 0.562 | 0.0537 | 6.1649 | 0.559 | 0.0376 |
| Right behind a wallet it often follows | The buy just before, or the biggest buy in the 2 seconds before, came from a wallet this trader has followed 5 or more times, on a coin under 60 seconds old. This depends on seeing that buy in the same or the next block, which only a bot can do in time. | 0.4618 | 0.0908 | 5.0665 | 0.4339 | 0.0974 |
| **any rule** | | **0.4738** | **0.6288** | 5.1977 | 0.4497 | 0.6425 |

Buys no rule explains (held-out): **0.3712**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Rule `Fresh launch with a fast crowd`: A non-mayhem coin no more than 12 seconds old where at least 5 wallets have already bought and the bonding curve is 15% to 80% filled (roughly 35 to 150 SOL market cap). This is the wallet's core pattern: it buys new pairs in the first seconds once real money has piled in, and does not chase coins that have already graduated.

```python
def rule(row):
    age = row.get('coin_age_s')
    cp = row.get('tape_curve_progress')
    buyers = row.get('tape_buyers') or 0
    if age is None or cp is None:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    return age <= 12 and 0.15 <= cp <= 0.8 and buyers >= 5

```

Rule `Young coin with 8+ SOL in and a rising market cap`: A non-mayhem coin up to 15 seconds old with at least 8 SOL of buys in the last 30 seconds and a market cap of 35 to 200 SOL. This catches buys where few wallets but large amounts have come in, such as dev or sniper launches of 3 to 10 SOL.

```python
def rule(row):
    age = row.get('coin_age_s')
    sol30 = row.get('tape_sol_in_30s') or 0
    mcap = row.get('tape_mcap_sol') or 0
    if age is None:
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    return age <= 15 and sol30 >= 8 and 35 <= mcap <= 200

```

Rule `Copy-bot wallets already in`: A known copy-trading wallet (fhbh_copybot or 9qz7) has already bought, the coin is no more than 15 seconds old, and at least 5 SOL has come in. The wallet often lands in the same coins as these bots. Bots act on the same signal, so a person would usually see this only after the fact.

```python
def rule(row):
    names = str(row.get('who_known_names') or '')
    age = row.get('coin_age_s')
    sol = row.get('tape_sol_in') or 0
    if age is None:
        return False
    return ('fhbh' in names or '9qz7' in names) and age <= 15 and sol >= 5

```

Rule `Right behind a wallet it often follows`: The buy just before, or the biggest buy in the 2 seconds before, came from a wallet this trader has followed 5 or more times, on a coin under 60 seconds old. This depends on seeing that buy in the same or the next block, which only a bot can do in time.

```python
def rule(row):
    a = row.get('lead_prev_wallet_followed') or 0
    b = row.get('lead_big_wallet_followed') or 0
    age = row.get('coin_age_s')
    if age is None:
        return False
    return max(a, b) >= 5 and age <= 60

```

