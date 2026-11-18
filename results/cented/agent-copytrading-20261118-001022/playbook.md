# Playbook: cented

Made by: agent, without copytrading columns. 30 turns, $1.52.

## What the agent found

### In one sentence
The wallet cented is a launch-sniping bot. It buys pump.fun coins in their first few seconds when they come with a tweet, often from a third-party launch tool like j7tracker, have a big launch-block buy, and are taking heavy buying (8+ SOL in the last 5 s). It does not copy a fixed list of wallets.

### The coins it buys
These are from 4,265 buys and 42,223 skipped coins.
- **Heavy buying right now (the strongest sign):** 8+ SOL bought in the last 5 s on 61% of its buys vs 5% of skipped coins. 2+ SOL: 84% vs 12%. 3+ SOL in the last 30 s: 94% vs 35%. Coins with no buys in the last 5 s are 6% of buys vs 57% of skipped.
- **Brand new:** 3 s old or less on 43% vs 7%; under 10 s on 74% vs 21%.
- **Big launch:**
  - 10+ SOL spent in the first 5 s on 67% vs 21%.
  - The creator's own launch buy is 3+ SOL on 61% vs 21%.
  - 2+ snipers on 68% vs 24%.
  - The top 10 holders own 12%+ on 82% vs 19%.
  - Market cap 40+ SOL on 74% vs 19%.
- **Twitter link to a specific tweet:** 86% vs 45%. No Twitter link: 5% vs 41%. A profile link: 7% vs 13%. A community link barely appears (0.4% vs 0.5%).
- **Launch tool:** metadata.j7tracker.io on 54% vs 18%. pump.fun's own ipfs.io on 16% vs 61%. Other third-party tools lean slightly towards buys too (uxento 7% vs 5%, rapidlaunch 3.5% vs 1.7%, sdfgsdfsdf 3.3% vs 1.1%).
- **Creators it already knows:**
  - It had bought this creator's coins before on 69% vs 20% (13+ earlier coins: 34% vs 5%).
  - The creator has launched 343+ coins on 54% vs 24%.
  - The creator had 33+ earlier coins reach 5x on 48% vs 14%.
- **Never mayhem mode:** 0% of buys vs 26% of skipped coins.
- **What it's priced in barely matters:** SOL on 82% vs 90%. It leans a little towards coins priced in the pump token or SPCX-type tokens and away from USDC (0.75% vs 2.75%).
- **Cashback turned on:** 37% vs 20% (a weak sign).

### Who it copies
It does not copytrade a fixed list. Across all 0.5+ SOL buys by other wallets it followed only 0.06% (lift 1.0). That rate is flat by size: 0.05% at 0.5–1 SOL, 0.07% at 1–5 SOL and 0.05% at 5+ SOL. When it does land right after a big buy, it is 0.54 slots behind on average, in the same block 46% of the time, about 377 places back.

A few wallets show high lift, but each accounts for only a few dozen buys:
- 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU: followed 49 of 467 big buys (10.5%, lift 185)
- 8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK: 47 of 1,897 (2.5%)
- 4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr: 78 of 3,953 (2.0%)
- GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g: 77 of 4,927 (1.6%)
- niggerd597QYedtvjQDVHZTCCGyJrwHNm2i49dkm5zS: 49 of 3,504 (1.4%)

None of these wallets is a known name. They most likely buy the same kind of tweet launches rather than being leaders it follows. The data had no lead_* columns, so the playbook has no copy sign and no rule depends on same-block trades.

### When it buys
- Within seconds of launch: median age 4 s vs 22 s for skipped coins. 92% of buys come within 3 s of the coin's last trade, against 40% of skipped coins.
- Usually at 15%+ curve progress (82% vs 19%) and a 40+ SOL market cap.
- A smaller group (about 10% of buys) are coins 30 s+ old that are already running: 60+ SOL market cap and 5+ SOL bought in the last 30 s. That's 9.9% of buys vs 1.6% of skipped coins, but a sign for it didn't improve validation.
- Hour of day and its own recent buying pace make no difference.

### What it avoids
- Mayhem coins: never bought.
- Quiet coins: no buys in the last 5 s (6% vs 57%) or 13+ s since the last trade (0.5% vs 28%).
- Coins with no Twitter link, or launched from pump.fun's own site.
- Coins with no launch-block buying: dev buy under 0.1 SOL is 3% vs 27%; zero snipers is 11% vs 60%.

### Traits that don't matter
Name and ticker length, metas (meta_similar_*, trend_*), vamps (vamp_*), telegram, coin_create_kind, hour and weekday, and its own buying pace. Websites and descriptions add almost nothing. Name similarity shows it buys both originals and same-minute copies.

### The playbook
Each line gives the points, then its share of buys vs share of skipped coins.
1. **3+ SOL bought in the last 30 s** (2 pts): 94% vs 35%
2. **8+ SOL bought in the last 5 s** (2 pts): 61% vs 5%
3. **2+ SOL bought in the last 5 s** (1 pt): 84% vs 12%
4. **Coin 3 s old or less** (2 pts): 43% vs 7%
5. **Coin under 10 s old** (1 pt): 74% vs 21%
6. **Twitter link is a specific tweet** (1 pt): 86% vs 45%
7. **Launched with j7tracker** (1 pt): 54% vs 18%
8. **It bought this creator's coins before** (1 pt): 69% vs 20%
9. **Market cap 40+ SOL** (1 pt): 74% vs 19%
10. **Not mayhem mode** (1 pt): 100% vs 74%

**Thresholds:** judged alone, a coin counts as a buy at a score of 8 or more (out of 13). For one pick per moment, it takes the top-scoring coin if it scores 1 or more, with ties going to more SOL bought in the last 5 s.

**Validation (submitted as final):**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.58 | 0.71 | 0.638 |
| One pick per moment | 0.74 | 0.74 | 0.738 |

The simple learner's bar was 0.616 and 0.727.

### Left unexplained and caveats
- **The right-coin picks:** in about 28% of moments it picks the wrong coin. Two coins often launch at once off the same tweet (for example "What The Dog Doing" vs "What the dog doing?!!"). The right pick usually comes from a creator it has bought more often (median 5–6 earlier coins vs 1–2) with more past hits. XGBoost gets the right coin in about 43% of these, so some signal is still uncaptured. Signs for creator loyalty (5+ earlier coins) and creator hit counts didn't improve validation.
- **Missed buys:** these have little buying in the last 5 s because most of the launch buying fell earlier (median 3.9 SOL in the last 5 s vs 12 for buys it caught).
- **Age bias:** skipped coins are older than bought ones, so the age signs partly reflect how the sample was drawn.
- **Shifting launch tools:** the j7tracker share may change if the trade moves to other launch tools.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_30s (2 points) | 3+ SOL bought in the last 30 seconds | 0.2331 | 0.9289 | 2.5576 | 0.2181 | 0.9432 |
| very_hot_5s (2 points) | 8+ SOL bought in the last 5 seconds | 0.568 | 0.564 | 6.2312 | 0.5387 | 0.6022 |
| hot_5s (1 point) | 2+ SOL bought in the last 5 seconds | 0.4261 | 0.8381 | 4.6744 | 0.4125 | 0.8383 |
| tweet (1 point) | Twitter link is a specific tweet | 0.1782 | 0.7615 | 1.9544 | 0.1662 | 0.8458 |
| j7 (1 point) | launched with j7tracker | 0.2564 | 0.485 | 2.8123 | 0.2307 | 0.5284 |
| creator_known (1 point) | wallet bought this creator's coins before | 0.2901 | 0.6145 | 3.1822 | 0.2647 | 0.6873 |
| young (1 point) | coin under 10 s old | 0.2681 | 0.7417 | 2.9406 | 0.2663 | 0.7378 |
| brand_new (2 points) | coin 3 s old or less | 0.3957 | 0.4313 | 4.3403 | 0.3784 | 0.4158 |
| mcap (1 point) | market cap 40+ SOL | 0.2939 | 0.7299 | 3.224 | 0.2765 | 0.7503 |
| not_mayhem (1 point) | not a mayhem-mode coin | 0.1195 | 1.0 | 1.3111 | 0.1198 | 0.9998 |
| **a score of 8 or more** | | **0.5688** | **0.6959** | 6.2392 | 0.5325 | 0.7285 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7113** | **0.7141** | 7.8024 | 0.7183 | 0.7217 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3041**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9699, picks the bought coin 0.812 of the time.

## Exact rules

Feature `age_bucket`: 

```python
def feature(row):
    v=row.get('coin_age_s')
    if v is None: return None
    for t in [1,2,3,4,5,6,8,10,15,20,30,60]:
        if v<=t: return 'le%02d'%t
    return 'gt60'
```

Feature `sol5_bucket`: 

```python
def feature(row):
    v=row.get('tape_sol_in_5s')
    if v is None: return None
    for t in [0,0.5,1,2,3,5,8,12,20,40]:
        if v<=t: return 'le%05.1f'%t
    return 'gt40'
```

Feature `runner`: 

```python
def feature(row):
    a=row.get('coin_age_s') or 0
    m=row.get('tape_mcap_sol') or 0
    s=row.get('tape_sol_in_30s') or 0
    return a>=30 and m>=60 and s>=5
```

Rule `hot_30s`: 3+ SOL bought in the last 30 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=3
```

Rule `very_hot_5s`: 8+ SOL bought in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=8
```

Rule `hot_5s`: 2+ SOL bought in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=2
```

Rule `tweet`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `j7`: launched with j7tracker

```python
def rule(row):
    return row.get('coin_launch_host')=='metadata.j7tracker.io'
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `young`: coin under 10 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<10
```

Rule `brand_new`: coin 3 s old or less

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<=3
```

Rule `mcap`: market cap 40+ SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=40
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return not row.get('coin_mayhem')
```

