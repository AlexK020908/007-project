# Playbook: 3vun

Made by: single-prompt. 1 turns, $1.12.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Known co-buyer cluster is in | Bot-style copy signal. In the sample, at least one wallet from a fixed set of recurring early buyers turns up in roughly 30 of the ~42 buys and almost never in the skipped coins. The rule fires when one of those wallets appears among the last 30 s of buyers or the first buyers. The coin must also be priced in SOL, not in mayhem mode, and partway up the curve (20% to 98%, not graduated). This is read from the CSV sample by eye, not computed with tools. | 0.5641 | 0.048 | 6.2051 | 0.6178 | 0.0908 |
| Mid-curve coin with fresh rising inflow | Person-readable trigger. The coin is priced in SOL, not in mayhem mode, and at least 30 s old, with 15 or more holders. It sits mid-curve: 25% to 97% progress, which is roughly 40 to 330 SOL market cap. In the last 30 s, between 4 and 25 SOL has come in, and the price is up over that window. The wallet skips dead fresh launches (curve near 0, ~28 SOL cap), graduated coins, and coins in a frenzy taking more than 25 SOL in 30 s. | 0.5795 | 0.3047 | 6.3748 | 0.5899 | 0.2849 |
| **any rule** | | **0.5731** | **0.328** | 6.3037 | 0.5795 | 0.3207 |

Buys no rule explains (held-out): **0.672**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Rule `Known co-buyer cluster is in`: Bot-style copy signal. In the sample, at least one wallet from a fixed set of recurring early buyers turns up in roughly 30 of the ~42 buys and almost never in the skipped coins. The rule fires when one of those wallets appears among the last 30 s of buyers or the first buyers. The coin must also be priced in SOL, not in mayhem mode, and partway up the curve (20% to 98%, not graduated). This is read from the CSV sample by eye, not computed with tools.

```python
def rule(row):
    cluster = ['Dxy25rUvvU3P5dsur1w7N3ogWsWTSfqKRKbQ4b9rwBKN','qKupXGnhasR1yZh5Q6CHrvZz4DYq9REMieL7GkVLHVi','F8qsmrfvCo5YiwiBWhEUrCsu5RMJD6R6UchGyhUUzZ7V','FLQxQNZKDbqBYb8rihyvBLMF2YtLaUgPhzvLwLubwEvr','64hU2QDg1vA4C2tXFYcg541zw2P3jXLqjqnXLkePrkCG','CwS2bxeUefnKLqfxdm1MSkejYz5TRmfA1JJHjXhF6MqH','26raUr6xYEsC8FKS4FPGYBZQPX51duBfHBvJeCRBpomo','EJ2iwgq3FvBmNSu6sjmA4UWHTGWhDHHbKg46Jzo5rHUY','29eqkEKRNcuGqaDo2C2Bs9AE99aRLKU5BdUsu4tSo25h','56S29mZ3wqvw8hATuUUFqKhGcSGYFASRRFNT38W8q7G3','9EGEoLk1S947Fa29WbvYBvqJHK4WCYt2dc91CxKJGonz','53RYD566EFWoGLMnh337ffXkMUwG8zr1hHzWQbWjzGBZ','G9upanzBdDvxE8MBRe5h3s58BZjEpHzyvY6qyeZTR9Nc','8dtx2tr4TuJsYpri2suggFu1pg3DVjFLBBVmhtDy1MEF','C7DRMBQiqM5tFqAqxzEdoKWbPQFxfs6cfq73SvMCwU4m','7777P2fkxsNCi3DLbfyv16c4PDRaZ1FJDZngvcv5FVu6','CP2R3tfG7sJvBe17n5XNtjzt3FrR5cesmHKaNsJCDnzh','DhWHbyRna55vPQaSyMFVHuZWWatxqYNXztxRP9ruf9Z4','AQoBjBteEuSze5J2V51isteLyLY8zuWeSyCxxoVY6T74','Aeg9rNNqNPw6qQ2RgzBHvz25AF1fPqiVBKupd6YQNZmT','4zvLAvMbDqV69TXB67s2mF4miPnJG8QncxLC5YhxDiaF','5zAXkR5bt7W1kejtx6vtLCfVeNfPTG4v1rrsYEnHBwRp','AgNaa6DLja2Nc5KEu3oEJ9Aan7shFFDB96fg6N7unxWS','9MNciQTWchr4ybquxophPwgkowoYfU28ExUKyNdEJ3ym','DjQ5U31K1XfGTrZNczTtmYG76tvn4FZu7VzunhUjhehC']
    if str(row.get('coin_mayhem')) == 'True':
        return False
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    cp = row.get('tape_curve_progress')
    if cp is None or cp < 0.2 or cp > 0.98:
        return False
    s = (row.get('who_buyers_30s') or '') + '|' + (row.get('who_first_buyers') or '')
    return any(w in s for w in cluster)
```

Rule `Mid-curve coin with fresh rising inflow`: Person-readable trigger. The coin is priced in SOL, not in mayhem mode, and at least 30 s old, with 15 or more holders. It sits mid-curve: 25% to 97% progress, which is roughly 40 to 330 SOL market cap. In the last 30 s, between 4 and 25 SOL has come in, and the price is up over that window. The wallet skips dead fresh launches (curve near 0, ~28 SOL cap), graduated coins, and coins in a frenzy taking more than 25 SOL in 30 s.

```python
def rule(row):
    if str(row.get('coin_mayhem')) == 'True':
        return False
    q = row.get('coin_quote')
    if q not in (None, 'SOL'):
        return False
    if row.get('tape_on_amm') in (True, 'True'):
        return False
    cp = row.get('tape_curve_progress')
    if cp is None or cp < 0.25 or cp > 0.97:
        return False
    age = row.get('coin_age_s') or 0
    if age < 30:
        return False
    h = row.get('holders') or 0
    if h < 15:
        return False
    s30 = row.get('tape_sol_in_30s') or 0
    if s30 < 4 or s30 > 25:
        return False
    ch = row.get('tape_change_30s')
    return ch is not None and ch > 0
```

