# Playbook: 5yrg

Made by: single-prompt. 1 turns, $1.11.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Live runner with fresh money | Buy a coin that already has a real crowd and new money coming in right now. It needs at least 40 holders and at least 40% bonding-curve progress (graduated coins count). The top 10 wallets must hold no more than 60% of supply and the creator under 40%, which rules out fake 'RST/USMS'-style coins where the creator still owns about 79%. At least 5 SOL must have been spent buying in the last 30 seconds, and it must not be a mayhem coin. On the example rows this catches about 24 of 40 buys against about 16 skipped coins, roughly 60% precision and 60% recall. Third-party launch tools, J7 Tracker above all, are heavily over-represented among these buys. | 0.508 | 0.4517 | 5.5879 | 0.4955 | 0.4955 |
| Copy a wallet it keeps following | Buy right behind a wallet this trader has repeatedly followed. The previous buy on the coin must come from a wallet it bought right after at least 10 times in training, and that buy must have landed in the same block or the one before. Mayhem coins are excluded. This depends on same-block or next-block visibility, so it only works for a copy bot, not a human. It is meant to catch the tiny, seconds-old coins the profile rule misses. | None | 0.0 | None | None | 0.0 |
| **any rule** | | **0.508** | **0.4517** | 5.5879 | 0.4955 | 0.4955 |

Buys no rule explains (held-out): **0.5483**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Rule `Live runner with fresh money`: Buy a coin that already has a real crowd and new money coming in right now. It needs at least 40 holders and at least 40% bonding-curve progress (graduated coins count). The top 10 wallets must hold no more than 60% of supply and the creator under 40%, which rules out fake 'RST/USMS'-style coins where the creator still owns about 79%. At least 5 SOL must have been spent buying in the last 30 seconds, and it must not be a mayhem coin. On the example rows this catches about 24 of 40 buys against about 16 skipped coins, roughly 60% precision and 60% recall. Third-party launch tools, J7 Tracker above all, are heavily over-represented among these buys.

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
    holders = f('holders')
    curve = f('tape_curve_progress')
    top10 = f('holders_top10_share', 1.0)
    creator = f('holders_creator_share', 1.0)
    sol30 = f('tape_sol_in_30s')
    return holders >= 40 and curve >= 0.4 and top10 <= 0.6 and creator < 0.4 and sol30 >= 5

```

Rule `Copy a wallet it keeps following`: Buy right behind a wallet this trader has repeatedly followed. The previous buy on the coin must come from a wallet it bought right after at least 10 times in training, and that buy must have landed in the same block or the one before. Mayhem coins are excluded. This depends on same-block or next-block visibility, so it only works for a copy bot, not a human. It is meant to catch the tiny, seconds-old coins the profile rule misses.

```python
def rule(row):
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    try:
        fol = float(row.get('lead_prev_wallet_followed') or 0)
    except Exception:
        fol = 0.0
    s = row.get('lead_prev_slots_before')
    try:
        s = float(s) if s is not None else None
    except Exception:
        s = None
    return fol >= 10 and s is not None and s <= 1

```

