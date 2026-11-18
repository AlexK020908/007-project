# Playbook: truno

Made by: agent. 23 turns, $1.27.

## What the agent found

### In one sentence
truno is a bot that buys new coins launched off a specific tweet, often through a third-party launch tool. It buys the ones already being bought hard, usually in their first 20 seconds, with the bonding curve already 15–60% full, many failed transactions from waiting bots, and a creator whose coins it has bought before. It reacts to the crowd and doesn't copy a fixed list of wallets.

### The coins it buys
These numbers come from 3,270 buys and 32,322 skipped coins in the training rows.
- **Bonding curve already 15%+ full:** 97% of its buys vs 17% of skipped coins. The median buy is at 49% progress and a market cap above 40 SOL (93% vs 18%).
- **Twitter link points to a specific tweet:** 94.5% of buys vs 40% of skipped. A profile link is 3% vs 13%, and no link is 1.5% vs 47%. The tweet is usually brand new: 42% of buys link a tweet less than 8 seconds older than the coin, vs 8% of skipped.
- **Heavy buying at launch:** creator's own buy of 3+ SOL (76% vs 20%), 5+ buys in the first second (71% vs 17%), 10+ SOL spent in the first 5 seconds (86% vs 19%), and 4+ snipers (46% vs 10%).
- **Bots already waiting on the coin:** 10 or more wallets with failed transactions, 67% vs 8%.
- **Creators and tweet authors it already knows:** it had bought this creator's coins before in 72% of buys vs 13% of skipped; 5 or more of them in 49% vs 6%. Creators who launch a lot and have had hits also show up more: creator_prior_hit_5x of 27+ is 49% vs 14%. Buys from tweet authors it had bought from before: 65% vs 18%.
- **Third-party launch tool:** j7tracker 46% vs 16%, uxento 16% vs 5%, fast-ipfs 4% vs 0.3%. pump.fun's own site (ipfs.io) is only 16% of buys vs 66% of skipped.
- **A known wallet already in:** 23% vs 1.5%. Mostly decu (8.4% vs 0.14%) and cented (5.4% vs 0.3%), plus 9qz7 and fhbh_copybot.
- **Cashback on:** 40% vs 17%. This is weak and probably just a sign of which launch tool made the coin.

### Who it copies
It doesn't follow a list. Of all 0.5+ SOL buys by other wallets, it bought the same coin right after about 0.01% of them (3,552 follows out of 30.5 million big buys). When it does land behind one, it's on average 0.6 blocks later, and 37% of the time in the same block, about 400 places behind.

The rate doesn't rise with buy size: 0.5–2 SOL buys have a lift of 1.1, 5+ SOL buys only 0.2. Even the wallets it lands behind most are tiny: 64hP97Bw… 64 of 101,222 big buys (lift 5), sssssDdM… 44, omegoMAe… 40, 3N1KKNyj… 22 (lift 12), and none of them is a known wallet.

Same-block buys just ahead of it appear in 26% of buys vs 3% of skipped coins, but that reflects crowded coins, not copying. I dropped the "followed leader" sign: it didn't hold up on validation, and its counts include the very buy being scored, so it overstates.

### When it buys
- **Early:** 48% of buys are in the coin's first 15 seconds vs 23% of skipped. Among coins that already fit the profile, it buys under 21 seconds (55% bought) or after 47 seconds (51%), and less in between (35%).
- **Right as buying peaks:** 10+ buys in the last 5 seconds (68% vs 6%). The last trade was in the same second in 67% of buys vs 15% of skipped.
- **When a crowd is in:** the median buy has 47 buyers in the last 30 seconds (vs 2 for skipped), 39 holders, and holders up by 30 in the last minute.
- **Among several hot coins at one moment:** it takes the one with more holders and more waiting bots.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 30% of skipped.
- Coins priced in USDC: 0.2% vs 3.5%.
- Coins already graduated to PumpSwap.
- Quiet coins with no trades in the last 4+ seconds: 1% of buys.
- Coins with no Twitter link, or only a profile link.
- Launches with a small dev buy (under 0.5 SOL): 5% of buys vs 55% of skipped.

### Traits that don't matter
These made little or no difference:
- Name and ticker length or style.
- Metas and same-ticker trends (meta_similar 0 in 37% of buys vs 43% of skipped).
- Vamps (vamp_rising_similar above 0: 24% vs 26%).
- Telegram and website links.
- What it's priced in (SOL 91.5% vs 92%).
- create kind.
- Time since its own last buy.

The names it buys are one-off tweet memes ("Hey @grok, analyze this coin", "Memeless", "GLITCH"). It often buys a fresh copy of a name that just launched, not a recognised wave.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Curve progress ≥ 15% | 3 | 97% | 17% |
| Twitter link is a specific tweet | 2 | 94.5% | 40% |
| Coin is 20 seconds old or less | 2 | 57% | 31% |
| Curve progress ≥ 40% | 1 | 69% | 7% |
| 10+ buys in the last 5 seconds | 1 | 68% | 6% |
| Wallet bought this creator's coins before | 1 | 72% | 13% |
| Wallet bought 5+ of this creator's coins before | 1 | 49% | 6% |
| 10+ wallets with failed transactions waiting | 1 | 67% | 8% |
| A known wallet (decu, cented, 9qz7…) already bought | 1 | 23% | 1.5% |

- **Thresholds:** a coin judged alone counts as a buy at 8 or more points (out of 13). For one pick per moment, the playbook takes the top-scoring coin if it has 5 or more; ties go to the coin with more holders.
- **Validation:** each coin alone, precision 0.66, recall 0.79, F1 0.72. One pick per moment, precision 0.84, recall 0.84, F1 0.84. Together that's 1.563, against 1.536 for the simple-learner checklist I had to beat. XGBoost picks the bought coin in 88% of moments; this checklist does in 85% on the explored rows.
- **Not submitted:**
  - The "followed leader" sign: it hurt validation and carries the counting problem above.
  - Others that made validation worse: third-party launch tool, dev buy of 2+ SOL, a fresh-tweet sign, 20+ sells in the last 30 seconds, holders up 20+ in a minute, and merging creator and tweet-author history.

### Left unexplained and caveats
- **Coins it skips while hot:** about half of the coins that fit the profile (tweet link, curve 15%+) were still skipped. I suspect many are coins it had already bought a few seconds earlier, which would explain the drop in buying at 21–47 seconds, but no column shows what it already holds.
- **Where the picks go wrong:** wrong picks have fewer waiting bots (median 11 wallets vs 17 on right picks). Missed buys are quieter coins (median 7 buys in 5 seconds vs 18).
- **Age signs:** the "20 seconds or less" sign partly reflects skipped coins being older. It helped on validation, but treat it carefully.
- **Signals a person couldn't act on in time:** none of the playbook's signs uses same-block trades. But "10+ buys in the last 5 seconds" and the waiting-bot count only work at bot speed.
- **Most fragile signs:** the creator-history signs depend on the collected window, and the known-wallet sign depends on the list in config.toml. These are the most likely to drift next week.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tweet_link (2 points) | Twitter link is a specific tweet | 0.211 | 0.9159 | 2.3174 | 0.199 | 0.9402 |
| curve_15 (3 points) | curve progress >= 15% | 0.3706 | 0.9712 | 4.0713 | 0.3669 | 0.9686 |
| curve_40 (1 point) | curve progress >= 40% | 0.5017 | 0.6894 | 5.512 | 0.4902 | 0.6744 |
| hot_5s (1 point) | 10+ buys in last 5s | 0.5417 | 0.6293 | 5.9508 | 0.5311 | 0.6515 |
| creator_known (1 point) | wallet bought this creator's coins before | 0.387 | 0.791 | 4.2514 | 0.3641 | 0.737 |
| creator_fav (1 point) | wallet bought 5+ of this creator's coins before | 0.4572 | 0.6293 | 5.0231 | 0.4604 | 0.5027 |
| waiters (1 point) | 10+ wallets with failed txs waiting | 0.4453 | 0.5669 | 4.8917 | 0.4693 | 0.6447 |
| known_buyer (1 point) | a known wallet bought | 0.53 | 0.2762 | 5.8219 | 0.6104 | 0.2041 |
| first_20s (2 points) | coin is 20 seconds old or less | 0.1544 | 0.5757 | 1.6961 | 0.1566 | 0.5623 |
| **a score of 8 or more** | | **0.6518** | **0.8407** | 7.1601 | 0.6531 | 0.8348 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher holders | **0.8363** | **0.8343** | 9.187 | 0.8464 | 0.8466 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1593**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Feature `familiar`: max of creator coins and tweet-author coins it bought before

```python
def feature(row):
    c = row.get('creator_coins_bought_before') or 0
    t = row.get('info_tweet_author_bought_before') or 0
    return max(c, t)
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', 'storage.googleapis.com', '')
```

Feature `holders_gain_60s`: 

```python
def feature(row):
    return (row.get('holders') or 0) - (row.get('holders_60s_ago') or 0)
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `curve_15`: curve progress >= 15%

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15
```

Rule `curve_40`: curve progress >= 40%

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.4
```

Rule `hot_5s`: 10+ buys in last 5s

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0) >= 10
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `creator_fav`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 5
```

Rule `waiters`: 10+ wallets with failed txs waiting

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 10
```

Rule `known_buyer`: a known wallet bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0) >= 1
```

Rule `first_20s`: coin is 20 seconds old or less

```python
def rule(row):
    v = row.get('coin_age_s')
    return v is not None and v <= 20
```

