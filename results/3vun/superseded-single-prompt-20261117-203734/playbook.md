# Playbook: 3vun

Made by: single-prompt. 1 turns, $0.96.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Mid-curve runner with fresh flow | Normal pump.fun coin (not mayhem mode) that has a Twitter link (a tweet or a profile). It is at least 60 seconds old, a quarter to 90% of the way up its bonding curve, with a market cap between 40 and 400 SOL. At least 1.5 SOL of buying came in over the last 30 seconds. The wallet buys these mid-curve coins that are still drawing money, not fresh launches or dead ones. | 0.563 | 0.5295 | 6.1933 | 0.5629 | 0.5057 |
| Graduated coin with known wallets and heavy flow | Coin whose bonding curve is already full (graduated), with at least one wallet from the known list already in, and 15 or more SOL of buying in the last 30 seconds. The wallet chases graduated coins that smart money is still piling into. | 0.2381 | 0.0073 | 2.619 | 0.431 | 0.0142 |
| Early climber with steady buying | Normal coin (not mayhem mode) priced in SOL, 2 to 30 minutes old, still early on its curve (10% to 25%). At least 3 SOL came in over the last 30 seconds from 8 or more buyers, and it has at least 10 holders. This catches its occasional earlier entries on coins that are picking up. | 0.4375 | 0.0102 | 4.8125 | 0.2258 | 0.004 |
| **any rule** | | **0.5501** | **0.5469** | 6.0512 | 0.552 | 0.5238 |

Buys no rule explains (held-out): **0.4531**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Rule `Mid-curve runner with fresh flow`: Normal pump.fun coin (not mayhem mode) that has a Twitter link (a tweet or a profile). It is at least 60 seconds old, a quarter to 90% of the way up its bonding curve, with a market cap between 40 and 400 SOL. At least 1.5 SOL of buying came in over the last 30 seconds. The wallet buys these mid-curve coins that are still drawing money, not fresh launches or dead ones.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('info_twitter_kind') not in ('tweet', 'profile'):
        return False
    prog = f('tape_curve_progress')
    mcap = f('tape_mcap_sol')
    return (f('coin_age_s') >= 60 and 0.25 <= prog <= 0.9 and 40 <= mcap <= 400
            and f('tape_sol_in_30s') >= 1.5 and f('tape_buyers') >= 20)

```

Rule `Graduated coin with known wallets and heavy flow`: Coin whose bonding curve is already full (graduated), with at least one wallet from the known list already in, and 15 or more SOL of buying in the last 30 seconds. The wallet chases graduated coins that smart money is still piling into.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    names = row.get('who_known_names')
    has_known = bool(names) and str(names).strip() != ''
    return f('tape_curve_progress') >= 0.99 and f('tape_sol_in_30s') >= 15 and has_known

```

Rule `Early climber with steady buying`: Normal coin (not mayhem mode) priced in SOL, 2 to 30 minutes old, still early on its curve (10% to 25%). At least 3 SOL came in over the last 30 seconds from 8 or more buyers, and it has at least 10 holders. This catches its occasional earlier entries on coins that are picking up.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if row.get('coin_quote') != 'SOL':
        return False
    age = f('coin_age_s')
    prog = f('tape_curve_progress')
    return (120 <= age <= 1800 and 0.1 <= prog < 0.25 and f('tape_sol_in_30s') >= 3
            and f('tape_buyers_30s') >= 8 and f('holders') >= 10)

```

