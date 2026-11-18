# Playbook: fhbh

Made by: single-prompt. 1 turns, $1.08.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| priced_in_other_token (3 points) | The coin is priced in a token other than SOL (a pump/SPCX/Xs-style quote token). Nearly all of its buys have this, while most skipped coins are priced in SOL. | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| curve_filling (2 points) | The bonding curve is already at least 15% filled, meaning real money came in fast. | 0.2997 | 0.8131 | 3.2402 | 0.319 | 0.8054 |
| very_young (1 point) | The coin is 10 seconds old or younger at the moment of the buy. | 0.2303 | 0.6869 | 2.4895 | 0.2267 | 0.6947 |
| brand_new (1 point) | The coin is 3 seconds old or younger, so it is bought right at launch. | 0.433 | 0.5033 | 4.6814 | 0.4232 | 0.5127 |
| tweet_link (1 point) | The coin's Twitter link points to a specific tweet. | 0.1783 | 0.8847 | 1.9277 | 0.1842 | 0.852 |
| not_mayhem (1 point) | The coin was not launched in mayhem mode. | 0.1256 | 1.0 | 1.3584 | 0.1257 | 1.0 |
| sniped_launch (1 point) | At least one wallet other than the creator bought in the launch block. | 0.1711 | 0.7585 | 1.8494 | 0.1658 | 0.7356 |
| heavy_recent_buying (1 point) | At least 5 SOL of buys came in over the last 30 seconds. | 0.2367 | 0.8 | 2.5595 | 0.2437 | 0.7551 |
| other_token_and_fresh (2 points) | The coin is priced in a non-SOL token and is 5 seconds old or younger: a fresh pair it hits right at launch. | 0.7353 | 0.5721 | 7.9492 | 0.7436 | 0.5742 |
| dev_bought_meaningfully (1 point) | The creator spent at least 1 SOL buying in its own launch block. | 0.2029 | 0.8257 | 2.1934 | 0.201 | 0.7781 |
| **a score of 9 or more** | | **0.6356** | **0.8541** | 6.872 | 0.6656 | 0.848 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.852** | **0.8525** | 9.2113 | 0.8662 | 0.8665 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1459**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Rule `priced_in_other_token`: The coin is priced in a token other than SOL (a pump/SPCX/Xs-style quote token). Nearly all of its buys have this, while most skipped coins are priced in SOL.

```python
def rule(row):
    q = row.get('coin_quote')
    return q is not None and str(q).strip() != '' and str(q).upper() != 'SOL'
```

Rule `curve_filling`: The bonding curve is already at least 15% filled, meaning real money came in fast.

```python
def rule(row):
    p = row.get('tape_curve_progress')
    return p is not None and p >= 0.15
```

Rule `very_young`: The coin is 10 seconds old or younger at the moment of the buy.

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 10
```

Rule `brand_new`: The coin is 3 seconds old or younger, so it is bought right at launch.

```python
def rule(row):
    a = row.get('coin_age_s')
    return a is not None and a <= 3
```

Rule `tweet_link`: The coin's Twitter link points to a specific tweet.

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `not_mayhem`: The coin was not launched in mayhem mode.

```python
def rule(row):
    m = row.get('coin_mayhem')
    return m is not None and str(m).lower() in ('false', '0')
```

Rule `sniped_launch`: At least one wallet other than the creator bought in the launch block.

```python
def rule(row):
    s = row.get('launch_snipers')
    return s is not None and s >= 1
```

Rule `heavy_recent_buying`: At least 5 SOL of buys came in over the last 30 seconds.

```python
def rule(row):
    s = row.get('tape_sol_in_30s')
    return s is not None and s >= 5
```

Rule `other_token_and_fresh`: The coin is priced in a non-SOL token and is 5 seconds old or younger: a fresh pair it hits right at launch.

```python
def rule(row):
    q = row.get('coin_quote')
    a = row.get('coin_age_s')
    return q is not None and str(q).upper() != 'SOL' and a is not None and a <= 5
```

Rule `dev_bought_meaningfully`: The creator spent at least 1 SOL buying in its own launch block.

```python
def rule(row):
    d = row.get('launch_dev_buy_sol')
    return d is not None and d >= 1
```

