# Playbook: buek

Made by: agent. 19 turns, $0.95.

## What the agent found

### In one sentence
Wallet buek is a copy bot. 99.9% of its buys land 0–1 blocks after another wallet's buy, usually in the same block (86% of buys) and usually behind a large buy (median 2.7 SOL) from a wallet it has followed many times before. The coins it ends up holding are the ones its leaders buy: tweet-linked, made with third-party launch tools, never mayhem mode, already 20–70% up the bonding curve.

### The coins it buys
These traits mostly come from what its leaders buy. Within copy situations most of them stop separating bought from skipped, but they describe the coins well.
- **Not mayhem mode:** 99.8% of its buys vs 72% of skipped coins (mayhem coins: 0.2% of buys vs 28% of skipped). It almost never touches them.
- **Twitter link to a specific tweet:** 84% of buys vs 40% of skipped. No Twitter link: 7% vs 44%. Profile link: 8% vs 15%. Among buys whose link is a tweet, 56% are off tweet authors it had bought from before, vs 20% of skipped coins.
- **Third-party launch tool:** metadata.j7tracker.io 48% vs 17%, meta.uxento.io 8% vs 5%, rapidlaunch, sdfgsdfsdf, extraction.live 2–3% each vs under 1.5%. pump.fun's own site (ipfs.io) is only 22% vs 63%.
- **Priced in another token:** 43% of buys vs 15% (pumpCm… 9% vs 3%, SPCX… 4% vs 1%). Big buys on curves priced in another token are followed about 10× more often than big buys in general.
- **Already-moving curve:** curve 17%+ filled in 95% of buys vs 18% of skipped; market cap 42+ SOL in 90% vs 18%.
- **Hot launch:** 10+ SOL in the first 5 s in 76% vs 20%. Creator bought 2.9+ SOL in its own launch block in 67% vs 21%. 1+ sniper in the launch block in 87% vs 39%.
- **Prolific creators:** creator had 393+ earlier coins in 47% of buys vs 24%; 38+ of those had hit 5× in 46% vs 14%.
- **Known wallets already in:** 38% vs 3%.

### Who it copies
It copytrades: a fixed list of leaders, plus a weaker reaction to any big buy.
- **How close behind:** 99.9% of buys come 0–4 blocks after the previous buy, and 99.4% within 0–1 blocks. 86% have buys in the same block just ahead (vs 3.6% of skipped coins). The median buy sits about 55 places behind the previous buy in the block, vs 224 for skipped coins.
- **Size of the buy it follows:** the biggest buy in the 2 s before is 0.5+ SOL in 98% of buys (2+ SOL in 62%), vs 6% of skipped coins.
- **Repeat leaders:** the last or biggest recent buyer is a wallet it had followed before in 95% of buys vs 11% of skipped coins. In 77% it had followed that wallet 3+ times, vs 0.6%.
- **Not just any big buy:** across all big buys the follow rate is only 0.03%. It rises with size (0.5–1 SOL: lift 0.5; 5+ SOL: lift 2.9) and is near zero on PumpSwap. Its leaders show lift of 100–460×:

| Leader | Name | Times followed | Follow rate |
|---|---|---|---|
| CyaE1Vxv… | cented | 231 | 3.1% |
| 5hAgYC8T… | – | 212 | 8.6% |
| 4vw54BmA… | decu | 178 | 4.1% |
| ardinRsN… | truno | 178 | 4.1% |
| Bi4rd5FH… | – | 136 | 6.1% |
| JEBy7VuM… | – | 115 | 7.7% |
| 4yo9CUuT… | – | 115 | 7.5% |
| 3BLjRcxW… | – | 113 | 5.0% |
| GrCixK6b… | – | 107 | 12.8% |

8MaVa9kd…, PUMPRLSw…, HodLXSGK… and TWiNYzgn… are each followed about 92–96 times at about 7.6%, with 91% in the same block. They look like one group of wallets acting together.
- **Known names right before it:** when the previous buyer is cented, truno or decu, it bought 99–100% of the time.

All of this rests on same-block trades, which a person could not see in time.

### When it buys
- **Coin age:** coins under 13 s old are 52% of buys vs 23% of skipped. It also buys older coins, as long as a leader is buying them.
- **Recent buying:** 7+ buys in the last 5 s in 62% of buys vs 9% (none at all: 0% vs 60%). Median SOL bought in the last 5 s is 11.6 for buys vs 0 for skipped.
- **Curve and market cap:** median curve 53% vs 2%; median market cap 77 vs 29 SOL.
- **What actually decides the moment:** the leader's buy in the block just before. Coin age, recent buying and curve progress are side effects of that.

### What it avoids
- Mayhem-mode coins.
- Coins with no Twitter link.
- Quiet coins with no buys in the last 5 s.
- Coins still at the starting market cap (under 30 SOL).
- Coins where the big buys come from wallets it has never followed. Many skipped coins had 0.5+ SOL bought in the same block, but almost all with a follow count of 0.
- Buys on PumpSwap. Some of its coins have graduated, 9% vs 2%, but it rarely follows big buys there.

### Traits that don't matter
Name and ticker length, name themes and metas (meta_similar), vamps, telegram and website links, cashback, creator launches in the last 24h, and its own recent buying habits. Its names are tweet and news coins, often with exact copies launched seconds earlier; there is no theme preference.

### The playbook
| Sign | Points | Buys showing it | Skipped showing it |
|---|---|---|---|
| **Copy hit:** last or biggest recent buyer is a wallet it followed 10+ times, a 0.5+ SOL buy in the 2 s before, and the previous buy 0–1 blocks earlier | 3 | 73% | 0.07% |
| **Known leader:** last or biggest recent buyer is a wallet it followed at least once before | 1 | 95% | 11% |
| **Right behind:** previous buy on the coin 0–1 blocks earlier | 1 | 99.4% | 9% |
| **Not mayhem mode** | 1 | 99.8% | 72% |

- **Thresholds:** judged alone, a coin counts as a buy at a score of 3 or more. For one pick per moment, it takes the top-scoring coin if it scores 2 or more; ties go to the coin with more SOL bought in the same block just ahead (lead_same_block_sol).
- **Validation, each coin alone:** precision 0.970, recall 0.948, F1 0.959.
- **Validation, one pick per moment:** precision 0.987, recall 0.995, F1 0.991.
- **Against the simple learner's checklist:** that bar was 0.949 + 0.987; this playbook scores 0.959 + 0.991.
- **What I tried and dropped:** adding a same-block-size sign, a big-buy-just-before sign, tweet links, a curve-progress threshold, or stricter follow counts all lowered validation.

### Left unexplained and caveats
- **Bot-only signals:** the playbook depends on same-block and next-block trades, and on how often it followed each wallet before. A person could not act on these in time.
- **Follow counts may age badly:** the follow counts come from training time only. If the bot adds or drops leaders, the copy-hit sign will weaken on new time.
- **Unexplained buys:** about 5% of buys have no previously followed wallet in front. They react to an unknown big buy (median about 2 SOL) and can't be told apart from the many skipped coins with similar big buys.
- **Why some leader buys are skipped:** in some cases a followed leader bought (cented, the 2CQg… wallet with 82 follows, and others) and the wallet didn't. The data doesn't show why. It could be its own size limits, how fast it was, or a per-leader filter.
- **Profile traits are side effects:** tweet links, launch tools, quote token and creator history describe what its leaders buy rather than separate rules the bot applies, so I kept them out of the playbook.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| copy_hit (3 points) | last or biggest recent buyer is a wallet it followed 10+ times, a 0.5+ SOL buy in the 2 s before, previous buy 0-1 blocks before | 0.9963 | 0.7245 | 10.926 | 0.9916 | 0.7397 |
| followed_any (1 point) | last or biggest buyer followed before at least once | 0.4857 | 0.9246 | 5.3262 | 0.4702 | 0.9535 |
| prev_buy_adjacent (1 point) | previous buy 0-1 blocks before | 0.543 | 0.9956 | 5.9547 | 0.5287 | 0.9942 |
| not_mayhem (1 point) | not mayhem mode | 0.122 | 0.998 | 1.338 | 0.1234 | 0.9976 |
| **a score of 3 or more** | | **0.9699** | **0.9212** | 10.6361 | 0.9646 | 0.9491 |
| **one pick per moment** | the top score of the moment, if 2 or more, ties to the higher lead_same_block_sol | **0.9863** | **0.9943** | 10.8164 | 0.9833 | 0.9918 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0788**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Feature `lead_follow_max`: 

```python
def feature(row):
    a=row.get('lead_prev_wallet_followed') or 0; b=row.get('lead_big_wallet_followed') or 0
    return max(a,b)
```

Feature `same_block_big`: 

```python
def feature(row):
    return (row.get('lead_same_block_sol') or 0)>=0.5
```

Feature `third_party_host`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','pump.mypinata.cloud','storage.googleapis.com','')
```

Rule `copy_hit`: last or biggest recent buyer is a wallet it followed 10+ times, a 0.5+ SOL buy in the 2 s before, previous buy 0-1 blocks before

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return (row.get('lead_follow_max') or 0)>=10 and (row.get('lead_big_sol') or 0)>=0.5 and s is not None and s<=1
```

Rule `followed_any`: last or biggest buyer followed before at least once

```python
def rule(row):
    return (row.get('lead_follow_max') or 0)>=1
```

Rule `prev_buy_adjacent`: previous buy 0-1 blocks before

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

