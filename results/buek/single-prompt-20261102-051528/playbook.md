# Playbook: buek

Made by: single-prompt. 1 turns, $1.09.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Dev bought the whole curve, coin seconds old | Buy a coin in its first few seconds when the creator's own launch-block buy is about 80 SOL or more, enough to fill the bonding curve on its own. This alone covers about half of the buys in these rows (22 of 40), all at age 0-1 s. The same kind of coin is skipped once it is older (13 s to 13 min), so the rule only holds at the start. | 0.0 | 0.0 | 0.0 | 0.8402 | 0.0441 |
| Copy a fixed list of leader wallets | Buy when one of a small, fixed set of leader wallets is among the last 4 buyers, or is the previous buy or the biggest buy in the 2 s before. The leaders are FczAV/DVMk, BQVz/Fyr3/93kk, H31v, 7WpE/FSon/2UoZ, 6QRd and 27HF/7EPa. In these rows they sit at the front of the recent-buyer list on about 17 of the 40 buys and almost never on skipped coins. Part of this is a bot signal: a person could not see a same-block leader buy in time. | 0.9693 | 0.0852 | 10.6305 | 0.9695 | 0.1144 |
| Habitual follow of the same wallet | Buy when the wallet that made the previous buy, or the biggest buy in the 2 seconds before, is one this wallet has already bought right behind 5 or more times in training. The coin must also be under 15 minutes old and not yet graduated. This catches leader wallets beyond the hand-picked list. The 5-follow threshold has not been checked on these rows, because the follow-count columns are not in them. | 0.9612 | 0.7669 | 10.5408 | 0.9349 | 0.7752 |
| Third-party tweet launch running mid-curve | Buy a coin launched with a third-party tool (not pump.fun's own ipfs.io) and linked to a tweet, once it is halfway up the curve: 55-90% progress, market cap 75-200 SOL, 30+ holders and 70+ distinct buyers. In these rows this matches about 9 buys (J7 Tracker, uxento, rapidlaunch, vortex and others) against about 2 skipped coins. | 0.6672 | 0.1418 | 7.3169 | 0.6638 | 0.1293 |
| **any rule** | | **0.8795** | **0.8137** | 9.6452 | 0.8698 | 0.8604 |

Buys no rule explains (held-out): **0.1863**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Rule `Dev bought the whole curve, coin seconds old`: Buy a coin in its first few seconds when the creator's own launch-block buy is about 80 SOL or more, enough to fill the bonding curve on its own. This alone covers about half of the buys in these rows (22 of 40), all at age 0-1 s. The same kind of coin is skipped once it is older (13 s to 13 min), so the rule only holds at the start.

```python
def rule(row):
    dev = row.get('launch_dev_buy_sol') or 0
    age = row.get('coin_age_s')
    if age is None:
        return False
    return dev >= 80 and age <= 5
```

Rule `Copy a fixed list of leader wallets`: Buy when one of a small, fixed set of leader wallets is among the last 4 buyers, or is the previous buy or the biggest buy in the 2 s before. The leaders are FczAV/DVMk, BQVz/Fyr3/93kk, H31v, 7WpE/FSon/2UoZ, 6QRd and 27HF/7EPa. In these rows they sit at the front of the recent-buyer list on about 17 of the 40 buys and almost never on skipped coins. Part of this is a bot signal: a person could not see a same-block leader buy in time.

```python
def rule(row):
    leaders = {'FczAVrSD8WPAymBhWrcFy8QsRjgDqmFkuqWa1KkAbzuD','DVMkhiQe1D8yenuEgsW44NjRn9LfVQjGEpZcez5x7Mff','BQVz7fQ1WsQmSTMY3umdPEPPTm1sdcBcX9sP7o6kPRmB','Fyr3eVTySpfyczEzUFcJ3SPtEKRwWKhxsmAWLghwP3FL','93kk52HkrH5pHEPyb2KM62mP4cWA1N5DaSgBgDzA2uT9','H31vEBxSJk1nQdUN11qZgZyhScyShhscKhvhZZU3dQoU','7WpEMRyV2Drs7FRNeD9XpdT3nCpqyqj2QYyVSJ4XKYnn','FSonjuxwRm4Je4y3ZDz2HjNtonFtgZJzGaUigurovFDu','2UoZHvfBUB2UjiDcnfhczrukqrfBWTu5JeTqLaAHSzVo','6QRdkwTSk9Kop6VdqSkSPah7a3HfqKHU5DD4BqMFCUQP','27HFmP7ccLadGswvQfvea4o3juLw75cPF4V6jWpHM3MX','7EPaCLKMzx4xtVXmxENmwdW4fk58LqAYSFbZC9MV31CD'}
    s = row.get('who_buyers_30s') or ''
    recent = [w.strip() for w in s.replace('\\','|').split('|') if w.strip()][:4]
    if any(w in leaders for w in recent):
        return True
    if row.get('lead_prev_wallet') in leaders or row.get('lead_big_wallet') in leaders:
        return True
    return False
```

Rule `Habitual follow of the same wallet`: Buy when the wallet that made the previous buy, or the biggest buy in the 2 seconds before, is one this wallet has already bought right behind 5 or more times in training. The coin must also be under 15 minutes old and not yet graduated. This catches leader wallets beyond the hand-picked list. The 5-follow threshold has not been checked on these rows, because the follow-count columns are not in them.

```python
def rule(row):
    a = row.get('lead_prev_wallet_followed') or 0
    b = row.get('lead_big_wallet_followed') or 0
    age = row.get('coin_age_s') or 0
    if row.get('tape_on_amm'):
        return False
    return max(a, b) >= 5 and age <= 900
```

Rule `Third-party tweet launch running mid-curve`: Buy a coin launched with a third-party tool (not pump.fun's own ipfs.io) and linked to a tweet, once it is halfway up the curve: 55-90% progress, market cap 75-200 SOL, 30+ holders and 70+ distinct buyers. In these rows this matches about 9 buys (J7 Tracker, uxento, rapidlaunch, vortex and others) against about 2 skipped coins.

```python
def rule(row):
    host = row.get('coin_launch_host')
    if not host or host == 'ipfs.io':
        return False
    if row.get('info_twitter_kind') != 'tweet':
        return False
    cp = row.get('tape_curve_progress') or 0
    mc = row.get('tape_mcap_sol') or 0
    h = row.get('holders') or 0
    b = row.get('tape_buyers') or 0
    return 0.55 <= cp <= 0.9 and 75 <= mc <= 200 and h >= 30 and b >= 70
```

