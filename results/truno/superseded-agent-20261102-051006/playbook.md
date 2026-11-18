# Playbook: truno

Made by: agent. 15 turns, $0.58.

## What the agent found

### In one sentence
truno is a momentum buyer of coins linked to a tweet. It buys non-mayhem coins, usually made with a third-party launch tool (J7 Tracker, Uxento, RapidLaunch, fast-ipfs) by a creator it has bought from before, once the bonding curve is 15–70% full and the coin is still trading every second. It does not copy any fixed set of wallets.

### The coins it buys
- **A link to a specific tweet:** 94% of its buys vs 38% of the coins it skipped. Coins with no Twitter link make up 1.5% of buys vs 48% of skipped, and a Twitter profile link 3.5% vs 12.6%.
- **Mayhem mode is never on:** 0% of its buys vs 30% of skipped coins. It never bought a mayhem coin.
- **Third-party launch tool:** J7 Tracker 45% vs 15%, Uxento 17% vs 5.5%, RapidLaunch 4.7% vs 1.5%, fast-ipfs 3.6% vs 0.3% (58% of fast-ipfs coins get bought). Pump.fun's own site (ipfs.io) is only 16% of buys vs 66% of skipped.
- **A creator it has bought from before.** Among tweet coins, 76% of buys come from such a creator vs 32% of skipped; 3 or more earlier buys is 56% vs 17%. The creator's earlier coins also did well: 14 or more filled their curve in 33% vs 12% of cases, and none reached 5× in only 11% vs 48%.
- **Fresh tweet:** among tweet coins, the tweet was under 8 seconds old when the coin launched in 43% of buys vs 20% of skipped. A tweet older than 170 seconds is 6% vs 30%.
- **Busy launch:** among tweet coins, 5+ snipers in the launch block in 33% of buys vs 12% of skipped, and 16.6+ SOL in the first 5 seconds in 61% vs 16%. A creator buy of 2.9+ SOL at launch is 76% of all buys vs 20% of skipped.
- **Tracked wallets already holding it:** among tweet coins, 20% of buys vs 3% of skipped. The main names are decu (7.8% of all buys vs 0.14% of skipped), cented (4.8% vs 0.25%), fhbh_copybot (3.3% vs 0.4%) and 9qz7 (2.4% vs 0.4%).
- **Bots waiting:** 10+ wallets with failed transactions on the coin in 61% of buys vs 14% of skipped (among tweet coins).
- **Pricing:** 87% of buys are priced in SOL vs 91% of skipped. It avoids USDC-priced coins (0.3% vs 3.3%) but slightly favours coins priced in the pump token and some other tokens (about 20% bought).

### Who it copies
It does not copytrade.
- **It often lands right behind a buy:** 79% of its buys come within 4 blocks of another wallet's buy (vs 20% of skipped coins), and 24% are in the same block, an average of about 390 places behind (vs 3% of skipped). That reflects buying into heavy activity, not following anyone.
- **No wallet stands out:** of all 0.5+ SOL buys by other wallets it followed about 0.01%, and the rate falls as the buy gets bigger (lift 1.14 at 0.5–1 SOL, 0.58 at 2–5 SOL, 0.24 at 5+ SOL).
- **The top "leaders" are weak:** 64hP97…4AEz was followed 71 times out of 127,784 big buys (lift 4.7), sssssDdM…exe7d 62 times (3.3), omegoMAe…XAfq 54 times (3.2), and fhbh_copybot 15 times (8.9).
- **The high-lift wallets are rare:** 3Gd1fgCG…1Xbid (lift 56) and 5Gzm9fTN…VTF (lift 29) were followed only 11 and 19 times.

None of the rules below depends on same-block data.

### When it buys
Among tweet, non-mayhem coins:
- **Curve progress is the main trigger:** at 34% or more full it covers 78% of buys vs 11% of skipped, and under 6% full it almost never buys (0.9% vs 63%). The sweet spot is 40–70% full, where 66% of such coins get bought; above 70% fewer do (36%).
- **The coin must be trading right now:** the last trade was 0 seconds earlier in 65% of buys vs 12% of skipped, and almost never 18+ seconds earlier (0.02% vs 32%).
- **Many recent buyers:** 25+ buyers in the last 30 seconds in 76% of buys vs 12% of skipped, and 7+ buys in the last 5 seconds in 72% vs 8%.
- **Usually very young:** under 15 seconds old in 47% of buys vs 23% of skipped. It also buys older coins (54–480 seconds is 24% vs 25%), but rarely at 30–55 seconds.
- **Market cap above about 41 SOL** in 93% of buys vs 18% of skipped.

### What it avoids
- Mayhem coins.
- Coins with no Twitter link or only a profile link.
- Plain pump.fun-site launches with no tweet.
- USDC-priced coins.
- Coins that have gone quiet for 5+ seconds.
- Coins still near the start of the curve.
- Creators it has never bought from and whose earlier coins never reached 5×.

### Traits that don't matter
Name and ticker length, metas and trend counts, vamps (72% of buys vs 73% of skipped with none), name themes (similar_launches showed no common theme), telegram, website, how much the creator holds now, 30-second price change, hour of day, and how long since its own last buy.

### The playbook
Scored on the training part; together the four rules have 59% precision and 91% recall, leaving 9% of buys unexplained.
1. **Core:** a coin linked to a tweet, not mayhem, curve at least 15% full, a trade within the last 3 seconds, and 10+ buyers in the last 30 seconds. Precision 61%, recall 87%.
2. **Sweet spot:** a coin linked to a tweet or a community, not mayhem, curve 40–70% full, a trade within the last 3 seconds. Precision 69%, recall 49%.
3. **Repeat creator on a launch tool:** a coin linked to a tweet, launched with J7 Tracker, Uxento, RapidLaunch or fast-ipfs, by a creator it has bought from 3+ times, curve at least 15% full. Precision 70%, recall 44%.
4. **Tracked wallet already in:** at least one wallet from the known list holds it, not mayhem, curve at least 15% full, a trade within the last 3 seconds. Precision 76%, recall 20%.

### Left unexplained and caveats
- **Accuracy limit:** the skipped coins that pass these rules look almost the same as the ones it buys. My spot check of 12 of them found no visible difference, so precision seems stuck around 60–70%, probably because it only has time for one coin per moment.
- **Rules fall short of the model:** XGBoost reaches AUC 0.98 and picks the bought coin 88% of the time, mostly from fine-grained curve and buyer counts that simple rules can't match.
- **Circular history columns:** `creator_coins_bought_before` and `lead_*_followed` come from the wallet's own past buys. They may weaken when new creators appear.
- **Age bias:** skipped coins tend to be older, so part of the "young" signal is how the sample was drawn. Curve progress and trade activity separate buys well even within the same age band.
- **Not covered:** about 6% of buys are coins without a tweet link, and the playbook mostly misses them.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Core | tweet coin, curve>=15%, traded within 3s, 10+ buyers in 30s | 0.612 | 0.8271 | 6.7228 | 0.6081 | 0.8671 |
| SweetSpot | tweet/community coin, curve 40-70%, traded within 3s | 0.6591 | 0.4628 | 7.2402 | 0.6878 | 0.488 |
| RepeatCreatorTool | tweet coin from J7/Uxento/RapidLaunch/fast-ipfs by a creator it bought 3+ times, curve>=15% | 0.7055 | 0.4796 | 7.7507 | 0.7033 | 0.4412 |
| KnownIn | known wallet already in, curve>=15%, traded within 3s | 0.7071 | 0.2706 | 7.7681 | 0.7556 | 0.1997 |
| **any rule** | | **0.5789** | **0.8815** | 6.3592 | 0.5866 | 0.9062 |

Buys no rule explains (held-out): **0.1185**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Feature `cp_bin`: 

```python
def feature(row):
    c=row.get('tape_curve_progress') or 0
    for t in [0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.7,0.9]:
        if c<t: return t
    return 1.0
```

Feature `tool_group`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    if h=='ipfs.io': return 'pumpfun'
    if h in ('metadata.j7tracker.io','meta.uxento.io','m.rapidlaunch.io','fast-ipfs.com'): return 'fasttool'
    return 'other'
```

Rule `Core`: tweet coin, curve>=15%, traded within 3s, 10+ buyers in 30s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.15 and s is not None and s<=3 and (row.get('tape_buyers_30s') or 0)>=10
```

Rule `SweetSpot`: tweet/community coin, curve 40-70%, traded within 3s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    c=row.get('tape_curve_progress') or 0
    return row.get('info_twitter_kind') in ('tweet','community') and not row.get('coin_mayhem') and 0.4<=c<0.7 and s is not None and s<=3
```

Rule `RepeatCreatorTool`: tweet coin from J7/Uxento/RapidLaunch/fast-ipfs by a creator it bought 3+ times, curve>=15%

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return row.get('info_twitter_kind')=='tweet' and h in ('metadata.j7tracker.io','meta.uxento.io','m.rapidlaunch.io','fast-ipfs.com') and (row.get('creator_coins_bought_before') or 0)>=3 and (row.get('tape_curve_progress') or 0)>=0.15
```

Rule `KnownIn`: known wallet already in, curve>=15%, traded within 3s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (row.get('who_known_buyers') or 0)>=1 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.15 and s is not None and s<=3
```

