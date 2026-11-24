# Playbook: cented

Made by: no-starter. 24 turns, $1.15.

## What the agent found

### In one sentence
Wallet `cented` is a fast new-pair bot: it buys a coin within seconds of launch (median 4 s old) when the coin was made with a third-party launch tool (mostly j7tracker), links to a specific tweet, has a creator whose coins it has bought before, and is already taking in a lot of SOL (median 10 SOL in the last 5 s). It reacts to that rush of buying in general; it does not follow a fixed list of wallets.

### The coins it buys
These numbers come from 4,265 buys and 42,223 skipped coins.
- **Heavy buying right now:** 3.5+ SOL bought in the last 5 s in 78% of its buys vs 10% of skipped coins. In 6% of its buys there was no buy at all in the last 5 s, vs 57% of skipped coins.
- **Curve already moving:** at least 14% of the curve filled in 83% vs 19%. Market cap above 39 SOL in 76% vs 20%.
- **Very young:** under 9 s old in 74% vs 21%.
- **Launch tool:** j7tracker in 54% vs 18%; other third-party tools (uxento, rapidlaunch, sdfgsdfsdf, launchblitz and others) about 30% vs 20%. pump.fun's own site (ipfs.io) in only 16% vs 61%.
- **Tweet link:** a link to a specific tweet in 86% vs 45%. No Twitter link in 5% vs 41%; a profile link in 7% vs 13%. The tweets are fresh: under 32 s old at creation in 57% of buys vs 21% of skipped coins.
- **A creator it has bought from before:** 69% vs 20%. Creators it has bought 13+ times appear in 34% vs 5%. These are big serial launchers: 343+ earlier coins in 54% vs 24%, and 33+ earlier coins that reached 5x in 48% vs 14%.
- **Strong launch:** the creator's own buy is 3+ SOL in 61% vs 21%. 8+ SOL went in during the first second in 66% vs 21%. There were 2+ launch-block snipers in 68% vs 24%. Bots had failed transactions waiting on the coin in 88% vs 45%.
- **Tweet author it has bought from before:** 55% vs 23%.
- **Cashback option on:** 37% vs 20%. **Known wallets already in:** 9% vs 2% (weak).

### Who it copies
It buys right behind other buyers but does not copy a fixed list.
- **How close behind:** in 67% of its buys the previous buy on that coin landed 0–4 blocks earlier (vs 22% of skipped coins). In 19% there were buys in the same block just ahead of it (vs 4%). When it does land in the same block as a leader, it is on average 230–500 places behind.
- **Size of the buy ahead:** a 1.2+ SOL buy in the 2 s before shows up in 41% of buys vs 4%.
- **Across all big buys:** it follows only 0.06% of all 0.5+ SOL buys. The rate barely changes with size (lift 0.87 for 0.5–1 SOL, 1.14 for 1–2 SOL, 0.85 for 5+ SOL). It is somewhat higher on bonding-curve coins than on PumpSwap (lift 1.6–2.0 vs 0.6).
- **Wallets with high lift:** a few stand out:
  - `8cmGffUS…aE1aU`: followed 49 of 467 big buys (10.5%, lift 185)
  - `8VY2NwpC…8oDrK`: 47 of 1,897 (2.5%, lift 44)
  - `4cTuSjRo…EhZbr`: 78 of 3,953 (2.0%, lift 35)
  - `GpWzQoGQ…zZu18g`: 77 of 4,927 (1.6%, lift 27)
  - `niggerd5…m5zS`: 49 of 3,504 (1.4%, lift 25)
  
  None has a known name. Taken together, these wallets were the buyer just before it, or the biggest buyer in the prior 2 s, in only 1.8% of its buys.
- **Bottom line:** it reacts to the rush of buying at launch, not to particular wallets. The "right behind" and same-block signals are bot-speed, and a person could not see them in time.

### When it buys
- **Age:** median 4 s after launch (skipped coins: median 22 s).
- **Activity:** median 10 SOL and 11 buys in the last 5 s. The last trade is in the same second in 56% of buys vs 17% of skipped coins.
- **Size:** the curve is about a third filled (median 0.33) and market cap is usually above 39 SOL.
- **Graduated coins:** it rarely buys these (5%).
- **How it picks between hot coins:** among coins with 3+ SOL in the last 5 s it buys about 45%. The ones it takes are younger (0–2 s old: 60% bought; 13 s+: 28%) and launched with j7tracker (58% bought vs 28% for pump.fun's own site).

### What it avoids
- **Mayhem-mode coins:** 0% of its buys vs 26% of skipped coins.
- **Quiet coins:** curve under 2.5% filled in 3% of buys vs 55% of skipped coins.
- **Coins with no Twitter link:** 5% vs 41%.
- **Plain pump.fun-site launches:** 16% vs 61%.
- **storage.googleapis launches:** 0.1% vs 0.9%.
- **USDC-priced coins:** 0.8% vs 2.8%. It does mildly favour coins priced in other tokens, such as pump and SPCX (4% vs 1.6% and 1.6% vs 0.5%).
- **Coins past about 30 s old:** 11% vs 25%.

### Traits that don't matter
Name and ticker length, name style, metas and same-ticker trends (31% vs 42% had none), vamps (31% vs 29%), website, telegram, create kind (v1/v2), and its own recent buying pace.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 3+ SOL bought in the last 5 s, not a mayhem coin | 3 | 81% | 10% |
| 10+ SOL bought in the last 5 s | 1 | 51% | 4% |
| Under 5 s old with 5+ SOL in the last 5 s | 1 | 52% | 4% |
| Curve at least 15% filled | 2 | 82% | 19% |
| Launched with j7tracker | 2 | 54% | 18% |
| Launched with another third-party tool (not ipfs.io or googleapis) | 1 | 30% | 20% |
| Twitter link is a specific tweet | 2 | 86% | 45% |
| It has bought this creator's coins before | 2 | 69% | 20% |
| Under 15 s old, creator bought 1+ SOL at launch, not mayhem | 1 | 73% | 13% |
| Under 10 s old, not mayhem | 1 | 76% | 17% |
| A 1+ SOL buy in the 2 s before (bot-speed; partly same-block) | 2 | 45% | 4% |

- **Thresholds:** judged alone, a coin counts as a buy at 10+ points (out of 18). In one pick per moment, the playbook takes the top-scoring coin if it has 3+ points; ties go to more SOL in the last 5 s.
- **Validation, each coin alone:** precision 0.58, recall 0.72, F1 0.638.
- **Validation, one pick per moment:** precision 0.73, recall 0.74, F1 0.734.
- **XGBoost for comparison:** on all columns it picks the bought coin in 76% of moments; the playbook gets about 71% on the explored rows.

### Left unexplained and caveats
- **Hot coins in the same moment:** when two hot, young, tool-launched coins are trading at the same time, the playbook picks the wrong one in about 29% of moments. Its wrong picks are slightly older (6 s vs 4 s) and come from creators it has bought from less.
- **Buys on quiet coins:** about 6% of buys come with no buying in the last 5 s. These are young j7tracker coins with a tweet and a 1–5 SOL creator buy, and the playbook misses them.
- **Bot speed:** the recent-buying signs (last 5 s, the 1+ SOL buy in the 2 s before, same-block buys) work at bot speed. A person reacting by hand would see these coins later and at higher prices.
- **"Younger" is partly a sampling effect:** skipped coins are a sample that tends to be older, so part of the age effect comes from how the rows were drawn.
- **Bought-before signs only look back over the collected window:** "bought this creator before" and "tweet author bought before" count only what fell inside it.
- **The launch-tool mix can shift:** j7tracker's share may change from week to week.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_5s (3 points) | 3+ SOL bought in the last 5 s, not a mayhem coin | 0.4828 | 0.7978 | 5.2962 | 0.4582 | 0.8021 |
| very_hot_5s (1 point) | 10+ SOL bought in the last 5 s | 0.5713 | 0.4621 | 6.267 | 0.5558 | 0.5119 |
| hot_at_birth (1 point) | 5+ SOL in the last 5 s and under 5 s old | 0.6142 | 0.4866 | 6.7373 | 0.5858 | 0.507 |
| curve_15 (2 points) | curve at least 15% filled | 0.3296 | 0.8357 | 3.6157 | 0.3107 | 0.8222 |
| j7tracker (2 points) | launched with the j7tracker tool | 0.2564 | 0.485 | 2.8123 | 0.2307 | 0.5284 |
| other_tool (1 point) | launched with another third-party tool | 0.1478 | 0.3254 | 1.6211 | 0.1368 | 0.312 |
| tweet_link (2 points) | twitter link is a specific tweet | 0.1782 | 0.7615 | 1.9544 | 0.1662 | 0.8458 |
| known_creator (2 points) | wallet bought this creator's coins before | 0.2901 | 0.6145 | 3.1822 | 0.2647 | 0.6873 |
| fresh_dev_backed (1 point) | under 15 s old, creator bought 1+ SOL, not mayhem | 0.4032 | 0.6682 | 4.4235 | 0.3717 | 0.7295 |
| young_normal (1 point) | under 10 s old and not mayhem | 0.3182 | 0.7662 | 3.4911 | 0.3111 | 0.7607 |
| big_buy_2s (2 points) | a 1+ SOL buy in the 2 s before | 0.5382 | 0.3949 | 5.9042 | 0.5149 | 0.4457 |
| **a score of 10 or more** | | **0.5784** | **0.688** | 6.3445 | 0.5334 | 0.737 |
| **one pick per moment** | the top score of the moment, if 3 or more, ties to the higher tape_sol_in_5s | **0.7049** | **0.7093** | 7.7324 | 0.7116 | 0.716 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.312**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Feature `rise_since_30s`: 

```python
def feature(row):
    p=row.get('tape_price_sol'); q=row.get('tape_price_30s_ago_sol')
    if not p or not q: return None
    return p/q
```

Feature `author_known`: 

```python
def feature(row):
    return (row.get('info_tweet_author_bought_before') or 0) >= 1
```

Feature `leader_listed`: 

```python
L={'8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU','4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr','GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g','8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK','niggerd597QYedtvjQDVHZTCCGyJrwHNm2i49dkm5zS','CFt926D6bJSFKFt34VJDTAqrPRMLQJVLA5vP1oeL3GTt','Anubis512ho5t7S6LNSwoxUWdeQmX2kf3RvZ8ApHHF5w'}
def feature(row):
    return row.get('lead_prev_wallet') in L or row.get('lead_big_wallet') in L
```

Feature `big_followed`: 

```python
def feature(row):
    return max(row.get('lead_big_wallet_followed') or 0, row.get('lead_prev_wallet_followed') or 0)
```

Feature `heat_per_age`: 

```python
def feature(row):
    s=row.get('tape_sol_in_5s') or 0
    a=row.get('coin_age_s') or 0
    return s/(5+a)
```

Rule `hot_5s`: 3+ SOL bought in the last 5 s, not a mayhem coin

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 3 and str(row.get('coin_mayhem'))!='True'
```

Rule `very_hot_5s`: 10+ SOL bought in the last 5 s

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 10
```

Rule `hot_at_birth`: 5+ SOL in the last 5 s and under 5 s old

```python
def rule(row):
    a=row.get('coin_age_s')
    return a is not None and a <= 5 and (row.get('tape_sol_in_5s') or 0) >= 5
```

Rule `curve_15`: curve at least 15% filled

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15
```

Rule `j7tracker`: launched with the j7tracker tool

```python
def rule(row):
    return row.get('coin_launch_host')=='metadata.j7tracker.io'
```

Rule `other_tool`: launched with another third-party tool

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','storage.googleapis.com','metadata.j7tracker.io')
```

Rule `tweet_link`: twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `fresh_dev_backed`: under 15 s old, creator bought 1+ SOL, not mayhem

```python
def rule(row):
    a=row.get('coin_age_s')
    return a is not None and a <= 15 and (row.get('launch_dev_buy_sol') or 0)>=1 and str(row.get('coin_mayhem'))!='True'
```

Rule `young_normal`: under 10 s old and not mayhem

```python
def rule(row):
    a=row.get('coin_age_s')
    return a is not None and a <= 10 and str(row.get('coin_mayhem'))!='True'
```

Rule `big_buy_2s`: a 1+ SOL buy in the 2 s before

```python
def rule(row):
    return (row.get('lead_big_sol') or 0) >= 1
```

