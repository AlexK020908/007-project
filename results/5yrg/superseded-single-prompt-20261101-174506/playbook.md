# Playbook: 5yrg

Made by: single-prompt. 1 turns, $1.13.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Graduated organic runner | A coin that has filled its bonding curve (progress 0.99 or more) and is still SOL-priced and not in mayhem mode. Ownership is spread out: top 10 hold under 60% and the creator under 35%. That rules out the 85-SOL dev-buy 'fixed-supply' tokens where the top 10 hold about 95%. It has a real crowd (500+ distinct buyers), and 3+ SOL of buying came in over the last 30 s. In the sample rows, most of its buys look like this: graduated, top 10 at 0.2-0.45, hundreds to thousands of buyers. | 0.6377 | 0.25 | 7.0145 | 0.5721 | 0.2369 |
| Mid-curve community coin with socials | A coin on its way up the curve (progress 0.4 to 0.99), SOL-priced and not in mayhem mode. It has 150+ buyers, the top 10 hold under 40%, and the creator holds under 10%. It carries a Twitter link of any kind, and the price has not fallen more than 15% in the last 30 s. This covers buys like Zaiya, Cheesecake, Motion, The Hood Detector, MS Paint Duck and Banana Zone. | 0.2679 | 0.1278 | 2.9464 | 0.3413 | 0.1808 |
| Leader wallet ARu4 just bought | Wallet ARu4n5mFdZogZAravu7CcizaojWnS6oqka37gdLT5SZn is among the buyers of the last 30 seconds. The coin is at least half way up the curve, with the top 10 under 50% and the creator under 35%. Not mayhem mode. This wallet shows up just before many of the buys in the sample, including Low Poly Cat, NormieCoin, fih, dih, Hezbollah, Wendy, sol.jpg and blind ape. It looks like a leader the wallet trails. | 0.7015 | 0.1335 | 7.7164 | 0.6989 | 0.1175 |
| Right behind a wallet it often follows | The last buy before this one, or the biggest buy in the 2 seconds before it, came from a wallet this trader has bought right after 5 or more times in training. The coin is SOL-priced, not in mayhem mode, and has 50+ buyers. This is copytrading: it depends on seeing the leader's buy within a block or two. | None | 0.0 | None | None | 0.0 |
| **any rule** | | **0.442** | **0.4006** | 4.8621 | 0.4471 | 0.4358 |

Buys no rule explains (held-out): **0.5994**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Rule `Graduated organic runner`: A coin that has filled its bonding curve (progress 0.99 or more) and is still SOL-priced and not in mayhem mode. Ownership is spread out: top 10 hold under 60% and the creator under 35%. That rules out the 85-SOL dev-buy 'fixed-supply' tokens where the top 10 hold about 95%. It has a real crowd (500+ distinct buyers), and 3+ SOL of buying came in over the last 30 s. In the sample rows, most of its buys look like this: graduated, top 10 at 0.2-0.45, hundreds to thousands of buyers.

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
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    return (f('tape_curve_progress') >= 0.99 and f('holders_top10_share', 1) < 0.6 and f('holders_creator_share', 1) < 0.35 and f('tape_buyers') >= 500 and f('tape_sol_in_30s') >= 3)
```

Rule `Mid-curve community coin with socials`: A coin on its way up the curve (progress 0.4 to 0.99), SOL-priced and not in mayhem mode. It has 150+ buyers, the top 10 hold under 40%, and the creator holds under 10%. It carries a Twitter link of any kind, and the price has not fallen more than 15% in the last 30 s. This covers buys like Zaiya, Cheesecake, Motion, The Hood Detector, MS Paint Duck and Banana Zone.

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
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    if not row.get('info_twitter_kind'):
        return False
    cp = f('tape_curve_progress')
    return (0.4 <= cp < 0.99 and f('tape_buyers') >= 150 and f('holders_top10_share', 1) < 0.4 and f('holders_creator_share', 1) < 0.1 and f('tape_change_30s') > -0.15)
```

Rule `Leader wallet ARu4 just bought`: Wallet ARu4n5mFdZogZAravu7CcizaojWnS6oqka37gdLT5SZn is among the buyers of the last 30 seconds. The coin is at least half way up the curve, with the top 10 under 50% and the creator under 35%. Not mayhem mode. This wallet shows up just before many of the buys in the sample, including Low Poly Cat, NormieCoin, fih, dih, Hezbollah, Wendy, sol.jpg and blind ape. It looks like a leader the wallet trails.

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
    w = row.get('who_buyers_30s') or ''
    if 'ARu4n5mFdZogZAravu7CcizaojWnS6oqka37gdLT5SZn' not in str(w):
        return False
    return f('tape_curve_progress') >= 0.5 and f('holders_top10_share', 1) < 0.5 and f('holders_creator_share', 1) < 0.35
```

Rule `Right behind a wallet it often follows`: The last buy before this one, or the biggest buy in the 2 seconds before it, came from a wallet this trader has bought right after 5 or more times in training. The coin is SOL-priced, not in mayhem mode, and has 50+ buyers. This is copytrading: it depends on seeing the leader's buy within a block or two.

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
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    followed = max(f('lead_prev_wallet_followed'), f('lead_big_wallet_followed'))
    return followed >= 5 and f('tape_buyers') >= 50 and f('holders_top10_share', 1) < 0.6
```

