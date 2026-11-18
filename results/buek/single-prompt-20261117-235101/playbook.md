# Playbook: buek

Made by: single-prompt. 1 turns, $1.02.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Bonding curve well under way (3 points) | The coin is a regular pump.fun pair (not mayhem mode) whose bonding curve is between 15% and 97% filled. It has real traction but has not graduated yet. | 0.4153 | 0.9542 | 4.5542 | 0.374 | 0.8776 |
| Instantly filled launch (3 points) | The creator bought 50 SOL or more in its own launch block and the coin is at most 2 seconds old. The wallet jumps on these at birth; the same kind of coin seen later is skipped. | 0.0 | 0.0 | 0.0 | 0.9585 | 0.0444 |
| Heavy buying in last 30s (2 points) | At least 10 SOL of buys went in during the last 30 seconds, so the coin is hot right now. | 0.4015 | 0.8003 | 4.403 | 0.3706 | 0.8452 |
| Buy right behind a followed wallet (2 points) | The buy just before it, or the biggest buy in the 2 seconds before, came from a wallet this wallet has followed at least 5 times before. This is a copy-trade signal and relies on same-block data a person could not see in time. | 0.9633 | 0.8225 | 10.5643 | 0.9396 | 0.8553 |
| Broad holder base (1 point) | 15 or more wallets already hold the coin. | 0.3727 | 0.6996 | 4.0872 | 0.3575 | 0.5895 |
| Third-party launch tool (1 point) | The coin was launched through j7tracker, uxento or a pinata host rather than pump.fun's own site. | 0.2224 | 0.5834 | 2.4386 | 0.1977 | 0.5835 |
| Links a specific tweet (1 point) | The coin's Twitter link points to a specific tweet. | 0.1928 | 0.804 | 2.1147 | 0.1769 | 0.8352 |
| Known wallet already in (1 point) | At least one wallet from the known list (truno, cented, decu, fhbh_copybot, 9qz7 and others) bought before this moment. | 0.5613 | 0.3348 | 6.1552 | 0.587 | 0.3894 |
| Market cap in climbing range (1 point) | The market cap is between 40 and 500 SOL: past the start, well short of graduation size. | 0.353 | 0.8878 | 3.8714 | 0.3146 | 0.8719 |
| **a score of 9 or more** | | **0.785** | **0.7588** | 8.609 | 0.7413 | 0.7478 |
| **one pick per moment** | the top score of the moment, if 2 or more, ties to the higher tape_sol_in_5s | **0.8817** | **0.8838** | 9.6695 | 0.8556 | 0.856 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2412**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Rule `Bonding curve well under way`: The coin is a regular pump.fun pair (not mayhem mode) whose bonding curve is between 15% and 97% filled. It has real traction but has not graduated yet.

```python
def rule(row):
    p = row.get('tape_curve_progress')
    m = row.get('coin_mayhem')
    if p is None:
        return False
    if m in (True, 'True', 'true', 1):
        return False
    return 0.15 <= float(p) <= 0.97
```

Rule `Instantly filled launch`: The creator bought 50 SOL or more in its own launch block and the coin is at most 2 seconds old. The wallet jumps on these at birth; the same kind of coin seen later is skipped.

```python
def rule(row):
    d = row.get('launch_dev_buy_sol')
    a = row.get('coin_age_s')
    if d is None or a is None:
        return False
    return float(d) >= 50 and float(a) <= 2
```

Rule `Heavy buying in last 30s`: At least 10 SOL of buys went in during the last 30 seconds, so the coin is hot right now.

```python
def rule(row):
    v = row.get('tape_sol_in_30s')
    return v is not None and float(v) >= 10
```

Rule `Buy right behind a followed wallet`: The buy just before it, or the biggest buy in the 2 seconds before, came from a wallet this wallet has followed at least 5 times before. This is a copy-trade signal and relies on same-block data a person could not see in time.

```python
def rule(row):
    a = row.get('lead_prev_wallet_followed') or 0
    b = row.get('lead_big_wallet_followed') or 0
    try:
        return float(a) >= 5 or float(b) >= 5
    except Exception:
        return False
```

Rule `Broad holder base`: 15 or more wallets already hold the coin.

```python
def rule(row):
    h = row.get('holders')
    return h is not None and float(h) >= 15
```

Rule `Third-party launch tool`: The coin was launched through j7tracker, uxento or a pinata host rather than pump.fun's own site.

```python
def rule(row):
    h = (row.get('coin_launch_host') or '').lower()
    return ('j7tracker' in h) or ('uxento' in h) or ('pinata' in h)
```

Rule `Links a specific tweet`: The coin's Twitter link points to a specific tweet.

```python
def rule(row):
    return (row.get('info_twitter_kind') or '') == 'tweet'
```

Rule `Known wallet already in`: At least one wallet from the known list (truno, cented, decu, fhbh_copybot, 9qz7 and others) bought before this moment.

```python
def rule(row):
    n = row.get('who_known_names')
    return n is not None and str(n).strip() != ''
```

Rule `Market cap in climbing range`: The market cap is between 40 and 500 SOL: past the start, well short of graduation size.

```python
def rule(row):
    m = row.get('tape_mcap_sol')
    return m is not None and 40 <= float(m) <= 500
```

