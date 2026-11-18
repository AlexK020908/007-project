# Playbook: 9qz7

Made by: single-prompt. 1 turns, $0.94.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| fresh_launch (3 points) | Coin is brand new: at most 1 second old when the moment comes, so it is bought in its launch block or right after. | 0.7195 | 0.6344 | 7.6197 | 0.7224 | 0.6789 |
| few_trades_yet (1 point) | Very little trading so far: 10 trades or fewer, so it is still the first wave of buyers. | 0.1142 | 0.6559 | 1.2092 | 0.1208 | 0.7054 |
| not_mayhem (1 point) | Mayhem mode is off. The wallet practically never buys mayhem coins. | 0.1332 | 1.0 | 1.4102 | 0.136 | 0.9984 |
| third_party_launcher (2 points) | Launched through j7tracker or uxento, the third-party launch tools it favours. | 0.199 | 0.5269 | 2.1073 | 0.2093 | 0.5347 |
| twitter_tweet_or_profile (1 point) | Has a Twitter link that is a specific tweet or a profile. | 0.1486 | 0.9073 | 1.5735 | 0.1516 | 0.9025 |
| known_wallet_in (2 points) | At least one wallet from the known list (cented, truno, decu, fhbh_copybot and others) has already bought. | 0.5181 | 0.1344 | 5.4871 | 0.4515 | 0.0966 |
| real_dev_buy (1 point) | The creator bought at least 0.5 SOL of its own coin in the launch block. | 0.168 | 0.8763 | 1.7796 | 0.1698 | 0.8464 |
| fresh_money_flowing (1 point) | At least 2 SOL of buying in the last 30 seconds. | 0.194 | 0.8293 | 2.0547 | 0.1936 | 0.8153 |
| strong_young_runner (1 point) | Under a minute old but already running: at least 40 buyers and the curve at least 30% filled. | 0.2247 | 0.0806 | 2.3798 | 0.2044 | 0.0723 |
| late_runner_with_volume (1 point) | An older coin that is well advanced: curve at least 60% filled and at least 10 SOL bought in the last 30 seconds. | 0.414 | 0.1035 | 4.3841 | 0.4072 | 0.0881 |
| **a score of 8 or more** | | **0.765** | **0.5645** | 8.1017 | 0.7725 | 0.5567 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7298** | **0.7406** | 7.7286 | 0.7313 | 0.7417 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4355**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Rule `fresh_launch`: Coin is brand new: at most 1 second old when the moment comes, so it is bought in its launch block or right after.

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 1
```

Rule `few_trades_yet`: Very little trading so far: 10 trades or fewer, so it is still the first wave of buyers.

```python
def rule(row):
    t = row.get('tape_trades')
    return t is not None and t <= 10
```

Rule `not_mayhem`: Mayhem mode is off. The wallet practically never buys mayhem coins.

```python
def rule(row):
    m = row.get('coin_mayhem')
    return m in (False, 'False', 0, None)
```

Rule `third_party_launcher`: Launched through j7tracker or uxento, the third-party launch tools it favours.

```python
def rule(row):
    h = (row.get('coin_launch_host') or '').lower()
    return 'j7tracker' in h or 'uxento' in h
```

Rule `twitter_tweet_or_profile`: Has a Twitter link that is a specific tweet or a profile.

```python
def rule(row):
    k = (row.get('info_twitter_kind') or '').lower()
    return k in ('tweet', 'profile')
```

Rule `known_wallet_in`: At least one wallet from the known list (cented, truno, decu, fhbh_copybot and others) has already bought.

```python
def rule(row):
    n = row.get('who_known_names')
    return n is not None and str(n).strip() != ''
```

Rule `real_dev_buy`: The creator bought at least 0.5 SOL of its own coin in the launch block.

```python
def rule(row):
    d = row.get('launch_dev_buy_sol')
    return d is not None and d >= 0.5
```

Rule `fresh_money_flowing`: At least 2 SOL of buying in the last 30 seconds.

```python
def rule(row):
    s = row.get('tape_sol_in_30s')
    return s is not None and s >= 2
```

Rule `strong_young_runner`: Under a minute old but already running: at least 40 buyers and the curve at least 30% filled.

```python
def rule(row):
    a = row.get('coin_age_s'); b = row.get('tape_buyers'); c = row.get('tape_curve_progress')
    return a is not None and a <= 60 and b is not None and b >= 40 and c is not None and c >= 0.3
```

Rule `late_runner_with_volume`: An older coin that is well advanced: curve at least 60% filled and at least 10 SOL bought in the last 30 seconds.

```python
def rule(row):
    c = row.get('tape_curve_progress'); s = row.get('tape_sol_in_30s')
    return c is not None and c >= 0.6 and c < 1 and s is not None and s >= 10
```

