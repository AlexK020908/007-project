# Playbook: 3pwx

Made by: single-prompt. 1 turns, $0.94.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Live tweet coin with real money in, before graduation | Coin links a specific tweet, is priced in SOL and is not a mayhem launch. The creator bought at least 1.5 SOL in its own launch. At least 25 SOL has come in from 40 or more buyers, and 10 or more wallets still hold it. The bonding curve is 2% to 65% filled and market cap is under 100 SOL, so it is alive but not yet graduated or overheated. | 0.6275 | 0.3746 | 6.8978 | 0.634 | 0.5171 |
| Google-storage launch tool getting early flow | Coin was launched through the tool whose metadata sits on storage.googleapis.com, and it is not a mayhem launch. It is at most 2 minutes old and at least 8 SOL has already come in. This tool shows up in many of its early buys and almost never among skipped coins. | 0.9708 | 0.1985 | 10.6716 | 0.9633 | 0.1215 |
| Fast early tweet launch | Tweet-linked coin priced in SOL, not mayhem, and at most 60 seconds old. The creator bought at least 1.5 SOL at launch. In that first minute at least 10 SOL has come in from 18 or more buyers, and the curve is still under 35% filled. | 0.3991 | 0.1299 | 4.3869 | 0.4261 | 0.1301 |
| **any rule** | | **0.5911** | **0.5522** | 6.4972 | 0.5892 | 0.6345 |

Buys no rule explains (held-out): **0.4478**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Rule `Live tweet coin with real money in, before graduation`: Coin links a specific tweet, is priced in SOL and is not a mayhem launch. The creator bought at least 1.5 SOL in its own launch. At least 25 SOL has come in from 40 or more buyers, and 10 or more wallets still hold it. The bonding curve is 2% to 65% filled and market cap is under 100 SOL, so it is alive but not yet graduated or overheated.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None and v != '' else d
        except Exception:
            return d
    may = str(row.get('coin_mayhem')).lower() in ('true', '1')
    if may:
        return False
    if (row.get('coin_quote') or 'SOL') != 'SOL':
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    curve = f('tape_curve_progress')
    return (f('tape_sol_in') >= 25 and f('holders') >= 10 and f('tape_buyers') >= 40
            and 0.02 <= curve <= 0.65 and f('tape_mcap_sol') < 100
            and f('launch_dev_buy_sol') >= 1.5)
```

Rule `Google-storage launch tool getting early flow`: Coin was launched through the tool whose metadata sits on storage.googleapis.com, and it is not a mayhem launch. It is at most 2 minutes old and at least 8 SOL has already come in. This tool shows up in many of its early buys and almost never among skipped coins.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None and v != '' else d
        except Exception:
            return d
    may = str(row.get('coin_mayhem')).lower() in ('true', '1')
    if may:
        return False
    host = (row.get('coin_launch_host') or '').lower()
    return 'storage.googleapis.com' in host and f('tape_sol_in') >= 8 and f('coin_age_s', 999) <= 120
```

Rule `Fast early tweet launch`: Tweet-linked coin priced in SOL, not mayhem, and at most 60 seconds old. The creator bought at least 1.5 SOL at launch. In that first minute at least 10 SOL has come in from 18 or more buyers, and the curve is still under 35% filled.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None and v != '' else d
        except Exception:
            return d
    may = str(row.get('coin_mayhem')).lower() in ('true', '1')
    if may:
        return False
    if (row.get('coin_quote') or 'SOL') != 'SOL':
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    return (f('coin_age_s', 999) <= 60 and f('tape_sol_in') >= 10 and f('tape_buyers') >= 18
            and f('tape_curve_progress') < 0.35 and f('launch_dev_buy_sol') >= 1.5)
```

