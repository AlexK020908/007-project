# Playbook: pxgq

Made by: single-prompt. 1 turns, $0.95.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Known co-buyer cluster is in | In the last 30 seconds, at least one wallet from a small group that keeps showing up right before its buys has bought the coin. The coin is priced in SOL, is not in mayhem mode, and its curve is between 5% and 97%. The group is Cxkx..jVjV8, LkXj..nPcY, 97jv..6GRmL, 4wbr..4qpVgq, EtZW..yre, 9hj5..q4C9, GZmU..VS9p, 8onx..KPse, B1ZM..sQnX and BS5Z..Jum7. These wallets act as leaders or co-followers. This is not same-block copying, so a person could check it by hand. | 0.5641 | 0.0924 | 6.2051 | 0.7619 | 0.2578 |
| Mid-curve momentum with healthy holders | A SOL-priced, non-mayhem coin on the bonding curve between 20% and 75%. It has 3 or more SOL of buying in the last 30 seconds, its price is up over those 30 seconds, and it has 20 or more holders. The creator holds under 5% and the top 10 holders hold under 45%. | 0.3333 | 0.0974 | 3.6667 | 0.5238 | 0.2086 |
| Old coin waking up | A SOL-priced, non-mayhem coin that launched more than about 17 minutes ago (over 1000 seconds) and never graduated. Its curve is between 5% and 55%, it has 0.5 or more SOL of fresh buying in the last 30 seconds, and its price is up over those 30 seconds. This catches revivals of stale launches. | 0.7778 | 0.0176 | 8.5556 | 0.7293 | 0.0391 |
| **any rule** | | **0.4062** | **0.1763** | 4.4681 | 0.5887 | 0.377 |

Buys no rule explains (held-out): **0.8237**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Rule `Known co-buyer cluster is in`: In the last 30 seconds, at least one wallet from a small group that keeps showing up right before its buys has bought the coin. The coin is priced in SOL, is not in mayhem mode, and its curve is between 5% and 97%. The group is Cxkx..jVjV8, LkXj..nPcY, 97jv..6GRmL, 4wbr..4qpVgq, EtZW..yre, 9hj5..q4C9, GZmU..VS9p, 8onx..KPse, B1ZM..sQnX and BS5Z..Jum7. These wallets act as leaders or co-followers. This is not same-block copying, so a person could check it by hand.

```python
def rule(row):
    lead = {'CxkxCQYLWVRStkWwdCcsAX6BWcPnMeKGQ3zm2m6jVjV8','LkXjwCDEH9WycfPB71ncgrQWjfn3wGVdzCBNmgZnPcY','97jv9pjCf5D7VUZEyj6XnXBC5JF23Vsagc3bvSF6GRmL','4wbrLxXe4pwZe1u4g56BcKBN8uWi8xNoqwwN5tktgpVq','EtZWfmdyziLMK4kwYs56DWEz4Gfj1z7oDs4XPKGDyre','9hj5iy6DN37Ks2ye8qB9pHAyp24EgyqYQHeDAAAaq4C9','GZmUDsn8W1rtopeTgwVgab9rsRGMLVVMfsXwWKD1VS9p','8onxzPhFeCTkwELU1d4Y3qaT4VXVNZ1zrTYtevqkPKse','B1ZMARC6qhJYJrvBJywUYdtf6hq2WBkTgvbbnGuQsQnX','BS5ZZpkieC2N8MJhSDuydRWmvX654F3cEMboz4JkJum7'}
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if (row.get('coin_quote') or 'SOL') != 'SOL':
        return False
    cp = row.get('tape_curve_progress') or 0
    if cp < 0.05 or cp > 0.97:
        return False
    w = row.get('who_buyers_30s') or ''
    ws = set(re.split(r'[|\\,\s]+', str(w)))
    return len(ws & lead) > 0
```

Rule `Mid-curve momentum with healthy holders`: A SOL-priced, non-mayhem coin on the bonding curve between 20% and 75%. It has 3 or more SOL of buying in the last 30 seconds, its price is up over those 30 seconds, and it has 20 or more holders. The creator holds under 5% and the top 10 holders hold under 45%.

```python
def rule(row):
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if (row.get('coin_quote') or 'SOL') != 'SOL':
        return False
    cp = row.get('tape_curve_progress') or 0
    s30 = row.get('tape_sol_in_30s') or 0
    ch = row.get('tape_change_30s')
    h = row.get('holders') or 0
    cs = row.get('holders_creator_share') or 0
    t10 = row.get('holders_top10_share') or 0
    return 0.2 <= cp <= 0.75 and s30 >= 3 and ch is not None and ch > 0 and h >= 20 and cs < 0.05 and t10 < 0.45
```

Rule `Old coin waking up`: A SOL-priced, non-mayhem coin that launched more than about 17 minutes ago (over 1000 seconds) and never graduated. Its curve is between 5% and 55%, it has 0.5 or more SOL of fresh buying in the last 30 seconds, and its price is up over those 30 seconds. This catches revivals of stale launches.

```python
def rule(row):
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    if (row.get('coin_quote') or 'SOL') != 'SOL':
        return False
    age = row.get('coin_age_s') or 0
    cp = row.get('tape_curve_progress') or 0
    s30 = row.get('tape_sol_in_30s') or 0
    ch = row.get('tape_change_30s')
    return age > 1000 and 0.05 <= cp <= 0.55 and s30 >= 0.5 and ch is not None and ch > 0
```

