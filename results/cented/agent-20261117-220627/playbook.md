# Playbook: cented

Made by: agent. 28 turns, $1.30.

## What the agent found

### In one sentence
Wallet cented buys coins in their first 10 to 20 seconds when the coin was launched off a fresh tweet, usually with a third-party tool (j7tracker most of all), often by a creator it has bought from before, and it buys as a few SOL pour in at launch. It does not copy any particular wallet.

### The coins it buys
Figures are from the 4,265 buys and 42,223 skipped coins I explored.
- **Heavy buying in the last 5 seconds:** 3 SOL or more came in for 81% of its buys vs 10% of skipped coins, and 10 SOL or more for 51% vs 4%. It is the strongest single sign.
- **Very young and already moving:** 74% of buys were under 10 s old vs 21% of skipped (median age 4 s vs 22 s). The curve was at least 15% filled for 82% vs 19%, and the first second of trading drew 1.5 SOL or more for 96% vs 45%.
- **Links a tweet:** 86% of buys vs 45% of skipped, and 79% vs 32% when the tweet was under 3 minutes old. Profile links (7% vs 13%) and no Twitter link (5% vs 41%) are avoided.
- **Third-party launch tool:** 84% of buys vs 39% of skipped. j7tracker alone is 54% vs 18%, and still 56% vs 33% among coins that already have the 3-SOL burst. pump.fun's own site (ipfs.io) is only 16% of buys vs 61% of skipped.
- **Creators it returns to:**
  - It had bought this creator's coins before for 69% of buys vs 20% of skipped, and had bought 2% or more of the creator's earlier coins for 28% vs 3%.
  - The creator 8YcbyX92… alone is 15% of its buys, and 90% of that creator's coins in the data were bought.
  - Its creators have a track record: 48% of buys had creators with 33 or more earlier coins that reached 5× (vs 14%).
- **Big launch:** the creator's own buy at launch was 3 SOL or more for 61% of buys vs 21%. There was at least one sniper in the launch block for 89% vs 40%.
- **Never mayhem mode:** 0% of buys vs 26% of skipped.
- **Names follow tweets, not metas:** similar_launches shows it buys one of several same-name coins launched seconds apart off the same tweet (NEET PEPE, CT BRO, Proof Of Human). Its pick is whichever copy is drawing money, not necessarily the first.

### Who it copies
It does not copytrade.
- **No list of leaders.** Its buys are spread across 9,008 different leaders. Across all big buys (0.5 SOL or more) it followed 0.06% (1 in 1,700), and the rate barely changes with size (lift 0.85 to 1.14).
- **The few high-lift wallets are a sliver.** 8cmGffUS… (49 of 467, 10%, lift 185), 4cTuSjRo… (78 of 3,953, lift 35) and GpWzQoGQ… (77 of 4,927, lift 27) together account for under 1% of its buys. None is a known wallet.
- **Same-block buys are crowding, not copying.** 19% of its buys land in the same block right behind another buy (vs 4% of skipped). That reflects crowded launches, and as a sign it did not improve validation.

### When it buys
- Within the first 10 s (74% of buys) and almost always within 20 s (86%).
- While money is still pouring in: 3 SOL or more in the last 5 s, or 5 SOL or more in the last 30 s (90% of buys vs 29%).
- With a market cap above 39 SOL (76% of buys).
- When several coins fit at once, it takes the one with the most SOL in the last 5 s and the youngest.

### What it avoids
- Mayhem-mode coins (never bought).
- Quiet coins: no buys in the last 5 s is 57% of skipped vs 6% of buys.
- Coins older than 20 s.
- Coins launched on pump.fun's own site with no tweet.
- Coins priced in USDC (1% of buys vs 3% of skipped).

### Traits that don't matter
Website, telegram, description length, name or ticker length, meta and trend counts, vamp scores, hour of day, its own recent buying pace, and known-wallet buyers (only 9% of its buys).

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 3 SOL or more bought in the last 5 s | 3 | 81% | 10% |
| 10 SOL or more bought in the last 5 s | 1 | 51% | 4% |
| 5 SOL or more bought in the last 30 s | 1 | 90% | 29% |
| Coin under 10 s old | 2 | 74% | 21% |
| Coin under 20 s old | 1 | 86% | 44% |
| Links a tweet under 3 min old | 1 | 79% | 32% |
| Launched with j7tracker | 1 | 54% | 18% |
| Wallet bought this creator's coins before | 1 | 69% | 20% |
| Wallet bought 2% or more of this creator's earlier coins | 1 | 28% | 3% |
| Curve 15% or more filled | 1 | 82% | 19% |

- **Thresholds:** a coin judged alone counts as a buy at 8 points or more (out of 13). One pick per moment takes the top-scoring coin if it has at least 3 points, with ties going to the most SOL in the last 5 s.
- **No sign depends on same-block trades.**
- **Validation:**

| | Each coin alone | One pick per moment |
|---|---|---|
| Precision | 0.56 | 0.74 |
| Recall | 0.72 | 0.74 |
| F1 | 0.63 | 0.74 |
| Bar from the simple checklist | 0.63 | 0.72 |

- **Submitted** as final; the held-out score isn't shown to me.

### Left unexplained and caveats
- **Ties at a moment:** in about 1,190 of 4,265 moments the playbook picks the wrong coin, usually another young coin with a burst. XGBoost gets 38% of those right, mostly from finer creator history and price level.
- **Quiet buys are missed:** about 19% of its buys had under 3 SOL in the last 5 s, and the playbook misses many of them.
- **Age needs care:** skipped coins are older by design, so the age signs partly reflect how the skipped sample was drawn.
- **Creator signs are running counts:** they reward creators already bought from, so they will be weaker on brand-new creators next week.
- **Small gains:** the improvement over the simple checklist is about 0.02 in one-pick F1, close to the noise between my test runs.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| burst5s (3 points) | 3+ SOL bought in last 5s | 0.472 | 0.7978 | 5.1774 | 0.448 | 0.8023 |
| burst5s_big (1 point) | 10+ SOL bought in last 5s | 0.5713 | 0.4621 | 6.267 | 0.5558 | 0.5119 |
| flow30 (1 point) | 5+ SOL bought in last 30s | 0.2657 | 0.8799 | 2.9145 | 0.2446 | 0.8973 |
| young (2 points) | coin under 10s old | 0.2681 | 0.7417 | 2.9406 | 0.2663 | 0.7378 |
| youngish (1 point) | coin under 20s old | 0.1631 | 0.8428 | 1.7898 | 0.1647 | 0.8553 |
| tweet_fresh (1 point) | links a tweet under 3 min old | 0.2246 | 0.6919 | 2.4634 | 0.2 | 0.762 |
| j7 (1 point) | launched via j7tracker | 0.2564 | 0.485 | 2.8123 | 0.2307 | 0.5284 |
| known_creator (1 point) | wallet bought this creator's coins before | 0.2901 | 0.6145 | 3.1822 | 0.2647 | 0.6873 |
| fav_creator (1 point) | wallet bought 2%+ of this creator's prior coins | 0.5767 | 0.2464 | 6.3265 | 0.4932 | 0.2694 |
| curve15 (1 point) | curve progress >=15% | 0.3296 | 0.8357 | 3.6157 | 0.3107 | 0.8222 |
| **a score of 8 or more** | | **0.5524** | **0.7117** | 6.0601 | 0.5176 | 0.7446 |
| **one pick per moment** | the top score of the moment, if 3 or more, ties to the higher tape_sol_in_5s | **0.7205** | **0.7227** | 7.9036 | 0.7229 | 0.724 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2883**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Feature `neg_age`: negative coin age for tie-breaking (younger wins)

```python
def feature(row):
    v=row.get('coin_age_s')
    return -v if v is not None else -9999
```

Feature `creator_buy_rate`: share of creator's prior coins that the wallet bought

```python
def feature(row):
    b=row.get('creator_coins_bought_before')
    p=row.get('creator_prior_coins')
    if b is None or not p:
        return 0
    return b/p
```

Feature `tweet_fresh`: links a tweet posted < 3 minutes before launch

```python
def feature(row):
    if row.get('info_twitter_kind')!='tweet':
        return False
    a=row.get('info_tweet_age_s')
    return a is not None and a<180
```

Feature `lead_listed`: last buy or biggest 2s buy came from a high-lift leader

```python
L={'8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU','4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr','GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g','8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK','niggerd597QYedtvjQDVHZTCCGyJrwHNm2i49dkm5zS','CFt926D6bJSFKFt34VJDTAqrPRMLQJVLA5vP1oeL3GTt'}
def feature(row):
    return row.get('lead_prev_wallet') in L or row.get('lead_big_wallet') in L
```

Feature `same_block_follow`: buy(s) in the same block just ahead

```python
def feature(row):
    v=row.get('lead_same_block_buys')
    return v is not None and v>=1
```

Rule `burst5s`: 3+ SOL bought in last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=3
```

Rule `burst5s_big`: 10+ SOL bought in last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=10
```

Rule `flow30`: 5+ SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=5
```

Rule `young`: coin under 10s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<10
```

Rule `youngish`: coin under 20s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<20
```

Rule `tweet_fresh`: links a tweet under 3 min old

```python
def rule(row):
    return bool(row.get('tweet_fresh'))
```

Rule `j7`: launched via j7tracker

```python
def rule(row):
    return row.get('coin_launch_host')=='metadata.j7tracker.io'
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `fav_creator`: wallet bought 2%+ of this creator's prior coins

```python
def rule(row):
    v=row.get('creator_buy_rate')
    return v is not None and v>=0.02
```

Rule `curve15`: curve progress >=15%

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.15
```

