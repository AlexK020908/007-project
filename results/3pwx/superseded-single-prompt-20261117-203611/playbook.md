# Playbook: 3pwx

Made by: single-prompt. 1 turns, $0.95.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Busy tweet coin, mid-curve | Has a Twitter link (tweet, profile or community) and is not a mayhem coin. At least 50 wallets have bought and 40+ SOL has come in. The curve is 5-70% filled and market cap is under 100 SOL. In other words, a coin with real crowd interest that has not been dumped back to zero or already run away. | 0.5755 | 0.4836 | 6.3261 | 0.6109 | 0.5766 |
| Big dev buy with a tweet | Has a Twitter link and is not a mayhem coin. The creator bought 6.5+ SOL in its own launch block. At least 10 SOL has come in overall, the curve is 5-70% filled and market cap is under 100 SOL. | 0.657 | 0.203 | 7.2222 | 0.5365 | 0.1191 |
| Fresh launch from a third-party tool | Launched in the last 60 seconds through googleapis storage, Vortex Deployer, Uxento or UsePaid, with a Twitter link and not mayhem. At least 5 SOL has already come in, the curve is at least 5% filled and market cap is under 100 SOL. | 0.7792 | 0.2791 | 8.565 | 0.6623 | 0.1758 |
| **any rule** | | **0.5993** | **0.7254** | 6.5874 | 0.5862 | 0.7259 |

Buys no rule explains (held-out): **0.2746**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Rule `Busy tweet coin, mid-curve`: Has a Twitter link (tweet, profile or community) and is not a mayhem coin. At least 50 wallets have bought and 40+ SOL has come in. The curve is 5-70% filled and market cap is under 100 SOL. In other words, a coin with real crowd interest that has not been dumped back to zero or already run away.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v)
        except (TypeError, ValueError):
            return None
    tw = (row.get('info_twitter_kind') or '')
    if tw not in ('tweet', 'profile', 'community'):
        return False
    if str(row.get('coin_mayhem')).lower() in ('true', '1'):
        return False
    buyers = f('tape_buyers') or 0
    sol = f('tape_sol_in') or 0
    cp = f('tape_curve_progress')
    mc = f('tape_mcap_sol')
    if cp is None or mc is None:
        return False
    return buyers >= 50 and sol >= 40 and 0.05 <= cp <= 0.7 and mc < 100

```

Rule `Big dev buy with a tweet`: Has a Twitter link and is not a mayhem coin. The creator bought 6.5+ SOL in its own launch block. At least 10 SOL has come in overall, the curve is 5-70% filled and market cap is under 100 SOL.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v)
        except (TypeError, ValueError):
            return None
    tw = (row.get('info_twitter_kind') or '')
    if tw not in ('tweet', 'profile', 'community'):
        return False
    if str(row.get('coin_mayhem')).lower() in ('true', '1'):
        return False
    dev = f('launch_dev_buy_sol') or 0
    sol = f('tape_sol_in') or 0
    cp = f('tape_curve_progress')
    mc = f('tape_mcap_sol')
    if cp is None or mc is None:
        return False
    return dev >= 6.5 and sol >= 10 and 0.05 <= cp <= 0.7 and mc < 100

```

Rule `Fresh launch from a third-party tool`: Launched in the last 60 seconds through googleapis storage, Vortex Deployer, Uxento or UsePaid, with a Twitter link and not mayhem. At least 5 SOL has already come in, the curve is at least 5% filled and market cap is under 100 SOL.

```python
def rule(row):
    def f(k):
        v = row.get(k)
        try:
            return float(v)
        except (TypeError, ValueError):
            return None
    tw = (row.get('info_twitter_kind') or '')
    if tw not in ('tweet', 'profile', 'community'):
        return False
    if str(row.get('coin_mayhem')).lower() in ('true', '1'):
        return False
    host = (row.get('coin_launch_host') or '').lower()
    if not any(h in host for h in ('storage.googleapis.com', 'vortexdeployer', 'uxento', 'usepaid')):
        return False
    age = f('coin_age_s')
    sol = f('tape_sol_in') or 0
    cp = f('tape_curve_progress') or 0
    mc = f('tape_mcap_sol')
    if age is None or mc is None:
        return False
    return age <= 60 and sol >= 5 and cp >= 0.05 and mc < 100

```

