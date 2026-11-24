# Playbook: truno

Made by: no-starter. 26 turns, $1.49.

## What the agent found

### In one sentence
truno buys new pump.fun coins that launch with a specific tweet, usually through a third-party launch tool and often from a creator it has bought from before, and only once the coin is clearly running: at least 15% of the bonding curve filled, a crowd of buyers in the last 5–30 seconds and failed bot transactions piling up. It does not copy a fixed list of wallets.

### The coins it buys
- **Bonding curve at least 15% filled, still on the curve:** 97% of its buys vs 15% of skipped coins. At least 30% filled: 85% vs 8%. At least 50% filled: 48% vs 3%. The median bought coin is at 49%, the median skipped one at 1.6%.
- **Twitter link to a specific tweet:** 94.5% vs 40%. No Twitter link: 1.5% vs 47%. A profile link: 3% vs 13%. Community links are rare either way (0.7% vs 0.4%).
- **The tweet is fresh:** among hot coins with a tweet, the tweet was posted at most 2 s before the coin (or after it) in 29% of buys vs 16% of skipped. The wallet also returns to tweet authors it bought from before: author bought 1+ times before in 64% of buys vs 18% of skipped.
- **Third-party launch tool, not pump.fun's own site (ipfs.io):** 83% vs 33%. j7tracker 46% vs 16%, uxento 16% vs 5%, rapidlaunch 4% vs 1.5%, fast-ipfs 4.3% vs 0.3%. ipfs.io is only 16% of its buys vs 66% of skipped.
- **Creator it has bought from before:** 72% vs 13%. 12 or more earlier coins from that creator: 32% vs 3%. These are prolific creators: 291+ earlier launches in 47% of buys vs 23% of skipped, and their earlier coins often hit 5x (27+ hits in 49% vs 14%).
- **Heavy launch:** the creator's own buy is at least 3 SOL in 76% vs 20%. 4+ snipers in 46% vs 10%. 7.4+ SOL in the first second in 79% vs 20%. None of these added anything once the curve signs were in.
- **Bots waiting on it:** 100+ failed transactions in 84% vs 24%.
- **Known wallets already in:** decu or cented bought before it in 16% vs 0.5%. Any known wallet (also 9qz7, fhbh_copybot): 23% vs 1.5%.
- **Never mayhem mode:** 0% of buys vs 30% of skipped. Cashback launches: 40% vs 17%.

### Who it copies
It doesn't run a copy list; it reacts to activity in general.
- **How close behind it buys:** 26% of its buys land in the same block as another wallet's buy (vs 3% of skipped coins), 28% in the next block, and 26% two to four blocks later. In the same block it sits about 400 places behind on average.
- **Size of the buy it follows:** only 3,552 follows across 30.5M big buys (0.5+ SOL). The follow rate is flat or falling with size: lift 1.11 at 0.5–2 SOL, 0.62 at 2–5 SOL and 0.2 at 5+ SOL.
- **The most-followed wallets are only small counts:**
  - 64hP97…4AEz: 64 follows out of 101k big buys (lift 5.4)
  - sssssDdM…xe7d: 44 follows (lift 3.0)
  - omegoMAe…8XAfq: 40 follows (lift 3.3)
  - 5Gzm9fTN…MVTF: 18 of 4.3k (lift 36)
  - DVPi8iHK…FmTPS: 9 of 1.1k (lift 72)
  - None of these are named, and together they explain only a tiny share of its 3,270 buys.
- **Named wallets:** the known wallets (decu, cented) are almost never the buy right before it (under 0.3%). Their presence works as a quality signal, not as something it copies.
- **Being close behind any buy is just a busy tape.** The "follows the last wallet" count is at least 1 in 23% of buys vs 7% of skipped, which mostly reflects that.

### When it buys
- **Momentum right now:** 8+ buys in the last 5 s in 75% of its buys vs 8% of skipped; 20+ buys in 42% vs 2%. 30+ distinct buyers in the last 30 s in 72% vs 6%.
- **Quiet coins are skipped:** a trade in the same second in 67% vs 15%; quiet for more than 3 s in only 1% of buys.
- **Young coins:** under 20 s old in 55% vs 29%.
- **Market cap above 40 SOL:** 93% vs 18%.

### What it avoids
- Coins with no Twitter link or just a profile link.
- Plain pump.fun (ipfs.io) launches.
- Mayhem coins (never bought).
- Coins priced in USDC: 0.2% vs 3.5%.
- Coins already graduated to PumpSwap: 0.4% vs 12% among coins past 15% of the curve.
- Dead or quiet coins: no buys in the last 5 s in 3% vs 62%.
- First-time creators: 0–2 earlier coins in 11% vs 29%.
- Long descriptions: 44+ characters in 7% vs 17%.

### Traits that don't matter
- Name and ticker length.
- Metas: meta_similar_1h is about even (0 similar names in 37% of buys vs 43% of skipped).
- Vamps: vamp_rising_similar is 0 in 72% vs 72%.
- Same-ticker trends.
- Telegram and website links.
- Its own recent buying pace (habit_buys_1h).
- The size of the buy right before it.

### The playbook
Each sign, with its points and the share of buys vs skipped coins showing it:

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Curve at least 15% filled, not graduated | 3 | 97% | 15% |
| Curve at least 30% filled | 1 | 85% | 8% |
| Curve at least 50% filled | 1 | 48% | 3% |
| Twitter link is a specific tweet | 2 | 94.5% | 40% |
| Launched with a third-party tool (not ipfs.io or googleapis) | 1 | 83% | 33% |
| 8+ buys in the last 5 s | 1 | 75% | 8% |
| 20+ buys in the last 5 s | 1 | 42% | 2% |
| 30+ distinct buyers in the last 30 s | 1 | 72% | 6% |
| Wallet bought this creator's coins before | 2 | 72% | 13% |
| 100+ failed bot transactions on the coin | 1 | 84% | 24% |
| decu or cented already bought | 2 | 16% | 0.5% |
| Coin under 20 s old | 1 | 55% | 29% |

- **Thresholds:** a coin judged alone counts as a buy at 10 of 17 points. One pick per moment takes the top-scoring coin if it has at least 5 points; ties go to more buyers in the last 30 s.
- **Validation, each coin alone:** precision 0.69, recall 0.80, F1 0.745.
- **Validation, one pick per moment:** precision 0.84, recall 0.84, F1 0.838.
- **Submitted:** this is the best of 19 checklists tested and has been submitted for the held-out scoring, whose result isn't shown here.
- **Same-block trades:** no sign depends on them; a sign for "last buy within one block" was tested and dropped. The momentum signs come from the whole 5–30 s tape. A person could check them only if their data feed is about a second behind the chain.

### Left unexplained and caveats
- **Wrong picks:** in about 17% of moments the checklist picks a different hot coin. XGBoost gets about half of those right, picking the bought coin in 88% of moments overall vs 83% for the checklist. Its wrong picks tend to have pumped more in the last 30 s (+14% vs +4%), have fewer waiting bot wallets (11 vs 17) and come from creators it has bought from less often. A "no recent spike" sign didn't help on validation.
- **Missed buys:** these are quieter coins (a median of 7 buys in the last 5 s vs 18) that it bought on its own judgement.
- **Coin age:** skipped coins skew older, so "under 20 s old" is partly an artefact of how the skipped coins were sampled.
- **Curve progress and momentum are measured at the moment it buys,** so part of their strength is the wallet arriving inside the very rush it joins.
- **Creator, tweet-author and copy-count features** count only coins it bought inside the collected window, so they will drift as the wallet's habits change.
- **Buy size shifts over the period:** the typical buy moves between about 0.02, 0.24 and 1.9 SOL, which suggests mode changes that the checklist doesn't model.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (3 points) | Curve at least 15% filled, still on curve | 0.3922 | 0.9688 | 4.3088 | 0.401 | 0.9644 |
| curve_30 (1 point) | Curve 30%+ filled | 0.5034 | 0.8319 | 5.5301 | 0.5289 | 0.8332 |
| curve_50 (1 point) | Curve 50%+ filled | 0.5938 | 0.5092 | 6.5237 | 0.6152 | 0.4689 |
| tweet_link (2 points) | Twitter link is a specific tweet | 0.211 | 0.9159 | 2.3174 | 0.199 | 0.9402 |
| third_party_tool (1 point) | Launched via a third-party tool (not ipfs.io) | 0.2129 | 0.8615 | 2.3384 | 0.2066 | 0.8405 |
| busy_5s (1 point) | 8+ buys in the last 5s | 0.4919 | 0.703 | 5.4036 | 0.4773 | 0.7194 |
| very_busy_5s (1 point) | 20+ buys in the last 5s | 0.6164 | 0.3667 | 6.7717 | 0.6483 | 0.392 |
| crowd_30s (1 point) | 30+ distinct buyers in last 30s | 0.5205 | 0.6605 | 5.7181 | 0.5424 | 0.6979 |
| creator_known (2 points) | Wallet bought this creator's coins before | 0.387 | 0.791 | 4.2514 | 0.3641 | 0.737 |
| waiters (1 point) | 100+ failed txs from bots waiting | 0.3167 | 0.691 | 3.4791 | 0.2678 | 0.8262 |
| decu_cented_in (2 points) | decu or cented already bought it | 0.7414 | 0.1377 | 8.1445 | 0.7567 | 0.1435 |
| fresh (1 point) | Coin under 20 seconds old | 0.1579 | 0.5588 | 1.7344 | 0.1603 | 0.5469 |
| **a score of 10 or more** | | **0.6739** | **0.8159** | 7.4036 | 0.6733 | 0.8383 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_buyers_30s | **0.834** | **0.8367** | 9.162 | 0.8321 | 0.8328 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1841**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Feature `curve_bin`: 

```python
def feature(row):
    v = row.get('tape_curve_progress') or 0
    if row.get('tape_on_amm'): return 'amm'
    for t in [0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.15]:
        if v >= t: return '>=%.2f' % t
    return '<0.15'
```

Feature `lead_gap`: 

```python
def feature(row):
    v = row.get('lead_prev_slots_before')
    if v is None: return 'none'
    if v == 0: return 'same block'
    if v == 1: return 'next block'
    if v <= 4: return '2-4 blocks'
    return '5+ blocks'
```

Rule `curve_15`: Curve at least 15% filled, still on curve

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15 and not row.get('tape_on_amm')
```

Rule `curve_30`: Curve 30%+ filled

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.3 and not row.get('tape_on_amm')
```

Rule `curve_50`: Curve 50%+ filled

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.5 and not row.get('tape_on_amm')
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `third_party_tool`: Launched via a third-party tool (not ipfs.io)

```python
def rule(row):
    return row.get('coin_launch_host') not in ('ipfs.io','storage.googleapis.com')
```

Rule `busy_5s`: 8+ buys in the last 5s

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0) >= 8
```

Rule `very_busy_5s`: 20+ buys in the last 5s

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0) >= 20
```

Rule `crowd_30s`: 30+ distinct buyers in last 30s

```python
def rule(row):
    return (row.get('tape_buyers_30s') or 0) >= 30
```

Rule `creator_known`: Wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `waiters`: 100+ failed txs from bots waiting

```python
def rule(row):
    return (row.get('waiters_failed_txs') or 0) >= 100
```

Rule `decu_cented_in`: decu or cented already bought it

```python
def rule(row):
    n = row.get('who_known_names') or ''
    return 'decu' in n or 'cented' in n
```

Rule `fresh`: Coin under 20 seconds old

```python
def rule(row):
    return (row.get('coin_age_s') or 999) < 20
```

