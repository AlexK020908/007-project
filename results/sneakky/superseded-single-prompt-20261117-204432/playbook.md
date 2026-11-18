# Playbook: sneakky

Made by: single-prompt. 1 turns, $1.06.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Live runner with healthy distribution | Not a mayhem coin. Market cap between 100 and 50,000 SOL. At least 50 holders. Top-10 holders own between 15% and 65% of supply, which excludes coins that are too evenly spread (bundled or airdropped) and the dev-heavy fake 'fund' coins. At least 5 SOL of buying in the last 30 seconds. | 0.6935 | 0.7414 | 7.629 | 0.6796 | 0.7143 |
| Heavy inflow breakout | Not a mayhem coin. More than 100 SOL bought in the last 30 seconds. Market cap between 200 and 50,000 SOL. Top-10 holders own less than 80%. Catches violent breakouts even when supply is still somewhat concentrated. | 0.8667 | 0.2241 | 9.5333 | 0.8333 | 0.1786 |
| Known wallet in a near-graduated coin | A wallet from the known list (cented, truno, decu, 9qz7 and others) has already bought. Bonding curve at least 80% filled. Market cap at least 150 SOL. At least 75 holders. Top-10 holders own less than 65%. Catches older, quieter coins the wallet picks up once smart money is in. | 0.7097 | 0.3793 | 7.8065 | 0.7742 | 0.3673 |
| **any rule** | | **0.6571** | **0.7931** | 7.2286 | 0.6681 | 0.7908 |

Buys no rule explains (held-out): **0.2069**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Rule `Live runner with healthy distribution`: Not a mayhem coin. Market cap between 100 and 50,000 SOL. At least 50 holders. Top-10 holders own between 15% and 65% of supply, which excludes coins that are too evenly spread (bundled or airdropped) and the dev-heavy fake 'fund' coins. At least 5 SOL of buying in the last 30 seconds.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if str(row.get('coin_mayhem')).lower() == 'true':
        return False
    mcap = f('tape_mcap_sol')
    top10 = f('holders_top10_share', 1.0)
    return (100 <= mcap <= 50000 and f('holders') >= 50 and 0.15 <= top10 <= 0.65 and f('tape_sol_in_30s') >= 5)

```

Rule `Heavy inflow breakout`: Not a mayhem coin. More than 100 SOL bought in the last 30 seconds. Market cap between 200 and 50,000 SOL. Top-10 holders own less than 80%. Catches violent breakouts even when supply is still somewhat concentrated.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    if str(row.get('coin_mayhem')).lower() == 'true':
        return False
    mcap = f('tape_mcap_sol')
    return f('tape_sol_in_30s') >= 100 and 200 <= mcap <= 50000 and f('holders_top10_share', 1.0) < 0.8

```

Rule `Known wallet in a near-graduated coin`: A wallet from the known list (cented, truno, decu, 9qz7 and others) has already bought. Bonding curve at least 80% filled. Market cap at least 150 SOL. At least 75 holders. Top-10 holders own less than 65%. Catches older, quieter coins the wallet picks up once smart money is in.

```python
def rule(row):
    def f(k, d=0.0):
        v = row.get(k)
        try:
            return float(v) if v is not None else d
        except Exception:
            return d
    names = row.get('who_known_names')
    if not names or str(names).strip() == '':
        return False
    if str(row.get('coin_mayhem')).lower() == 'true':
        return False
    return (f('tape_curve_progress') >= 0.8 and f('tape_mcap_sol') >= 150 and f('holders') >= 75 and f('holders_top10_share', 1.0) < 0.65)

```

