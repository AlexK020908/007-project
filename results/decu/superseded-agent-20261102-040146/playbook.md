# Playbook: decu

Made by: agent. 11 turns, $0.51.

## What the agent found

### In one sentence
Wallet decu is a fast momentum bot. It buys non-mayhem pump.fun coins launched from a tweet, usually with a third-party launch tool and often by creators it has bought from before, once the coin is already 15%+ along its curve and still drawing heavy buying in the last few seconds. It mostly buys within a few blocks of any active buyer rather than shadowing a fixed list of wallets.

### The coins it buys
- **Not mayhem mode:** 100% of its buys vs 73% of skipped coins. It never bought a mayhem coin (0 of 11,901).
- **Twitter link to a specific tweet:** 88% of buys vs 42% of skipped. A community link is rarer but strong (1.3% vs 0.4%, 26% of these bought). No Twitter link at all is almost an automatic skip (3% vs 45%).
- **Fresh tweet:** 38% of buys have a tweet no more than 8 seconds older than the coin, vs 9% of skipped. Tweets more than 3 minutes old: 7% vs 12%.
- **Third-party launch tool:** J7 Tracker (metadata.j7tracker.io) 47% vs 16%, Uxento 13% vs 5%, RapidLaunch 4% vs 2%. Pump.fun's own site (ipfs.io) is only 18% of buys vs 64% of skipped.
- **Creator with a track record:** the wallet had already bought from the same creator in 70% of buys vs 14% of skipped. Creators with 12+ earlier coins that filled their curve: 34% vs 11%. Creators with none: 24% vs 61%.
- **Large dev buy and a sniped launch:** dev buy of 3 SOL or more in 66% of buys vs 20%. Four or more launch snipers in 42% vs 10%. No snipers: 10% vs 62%.
- **Tweet authors it already knows:** it had bought off the same tweet author before in 61% of buys vs 19% of skipped.
- **Known wallets already in:** 17% vs 2%.
- **Priced in another token:** a small, mixed effect. Coins priced in the pump token (pumpCmXq…) are 4.5% of buys vs 1.7% of skipped. Coins priced in USDC (EPjF…) are 0.3% vs 2.8%. 83% of buys are priced in SOL anyway.

### Who it copies
**It doesn't really copy a fixed list of wallets.** It piles in right behind whoever is buying.
- **How close behind:** 84% of its buys land within 5 blocks of the previous buy, vs 22% for skipped coins.
- **Same block:** 25% land in the same block right behind another buy (vs 3% of skipped coins), and 7% have 2 or more buys just ahead of them. These are bot-only signals that a person couldn't see in time. Within a shared block it trails by about 400 places on average.
- **Size of the buy ahead:** the biggest buy in the 2 seconds before was over 1 SOL in 42% of buys vs 3% of skipped.
- **Overall follow rate:** it follows about 0.03% of all big (0.5+ SOL) buys. The rate does not rise with size: 0.5–1 SOL buys get 1.06× the average, 5+ SOL buys only 0.28×.
- **A few wallets stand out, but they are a small part of its buying:**

| Wallet | Times followed | Follow rate | Lift |
|---|---|---|---|
| FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk | 82 | 7.1% | 279× |
| 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU | 33 | 6.4% | 254× |
| CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL | 20 | 18% | 719× |

None of these is a named wallet, and together they account for about 3% of its buys. The most-followed wallets by count (64hP97…, omegoMAe… at about 100 follows each) have a lift of only about 3×.

### When it buys
- **Curve progress:** 94% of buys are 15%+ along the curve vs 18% of skipped. The market cap is above 41 SOL in 88% vs 19%.
- **Buying right now:** the last trade is no more than 1 second old in 93% of buys vs 29%. At least 6 SOL came in over the last 30 seconds in 93% vs 19%. More than 2.9 SOL came in over the last 5 seconds in 76% vs 8%. There were 8+ buys in the last 5 seconds in 71% vs 7%.
- **Bots waiting:** 7+ wallets with failed transactions on the coin in 67% vs 11%.
- **Age:** 52% of buys come when the coin is under 14 seconds old, vs 24% of skipped. Another 24% come at 50–570 seconds, so it also buys older coins that are still hot.
- **Price:** buys usually sit 10–41% below the coin's high (50% vs 21%). It is not buying fresh highs.

### What it avoids
- Mayhem coins.
- Coins with no Twitter link, and to a lesser degree profile-only links (7% vs 13%).
- Plain pump.fun-site launches with a small dev buy (under 0.6 SOL: 6% of buys vs 55% of skipped).
- Coins nobody has sniped.
- Coins that have gone quiet, and coins under 15% of the curve.
- Coins priced in USDC.

### Traits that don't matter
Name and ticker length, name style and themes, metas and same-ticker trends (it buys anything from "Twin Towers" to "QRDOGE"), vamps, telegram and website links (both rare), and the creator's launch count in the last 24 hours all made little or no difference.

### The playbook
"Hot" below means all of: not mayhem, 15%+ along the curve, 5+ SOL in over the last 30 seconds, and a trade within the last 2 seconds. On its own, "hot" catches 89% of buys at 47% precision. Each rule is scored on the training part.

1. **Repeat creator, hot:** the wallet has bought this creator's coins before. Precision 65%, recall 62%.
2. **Fresh tweet, hot:** the linked tweet was posted no more than 15 seconds before launch. Precision 62%, recall 46%.
3. **Tweet frenzy:** tweet or community link, hot, and either 15+ buys in the last 5 seconds or 8+ failed-transaction wallets. Precision 64%, recall 67%.
4. **Followed leader:** the biggest buy in the last 2 seconds came from a wallet it has followed before, and the curve is 10%+ along. Precision 77%, recall 21%. This is bot-like: about a third of these leader buys are in the same block.
5. **Known wallet in, hot:** precision 67%, recall 16%.

Taken together, the five rules have 58% precision and 84% recall, a 6.3× lift. 16% of buys fit none of them.

### Left unexplained and caveats
- **Picking between hot coins:** when several hot tweet coins are live at once, the skipped ones look much like the bought ones (same tools, same tweet authors, same creators). The rules can't say which one it picks; the XGBoost model picks the right coin 87% of the time and the rules fall short of that.
- **The rest of the buys:** 11% of buys are quieter or older coins that the "hot" condition misses.
- **Rules built on the wallet's own history:** "creator bought before", "tweet author bought before" and "followed before" count only within the collected window, so they will be weaker for creators, authors and leaders it hasn't seen yet.
- **Same-block evidence:** the 25% of buys landing in the same block as another buy point to a bot. A person couldn't act on that signal in time.
- **Held-out score:** the playbook has been submitted, but its score on the held-out period isn't reported here, so the numbers above are training-part numbers only.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| repeat_creator_hot | creator whose coins it bought before, hot | 0.6629 | 0.5994 | 7.2835 | 0.6494 | 0.6243 |
| fresh_tweet_hot | tweet posted <=15s before launch, hot | 0.6573 | 0.4245 | 7.2218 | 0.6184 | 0.4626 |
| tweet_frenzy | tweet link, hot, 15+ buys in 5s or 8+ failed waiters | 0.6701 | 0.619 | 7.362 | 0.6403 | 0.6674 |
| followed_leader | biggest buy in last 2s by wallet it followed before | 0.8355 | 0.188 | 9.1794 | 0.7683 | 0.2091 |
| known_buyer_hot | known wallet in, hot | 0.6861 | 0.1967 | 7.5379 | 0.6676 | 0.1575 |
| **any rule** | | **0.6115** | **0.8237** | 6.7188 | 0.578 | 0.8375 |

Buys no rule explains (held-out): **0.1763**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'pump.mypinata.cloud', 'storage.googleapis.com')
```

Feature `hot_now`: 

```python
def feature(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15 and (row.get('tape_sol_in_30s') or 0) >= 5 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99) <= 2
```

Rule `repeat_creator_hot`: creator whose coins it bought before, hot

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (row.get('creator_coins_bought_before') or 0)>=1 and row.get('hot_now')
```

Rule `fresh_tweet_hot`: tweet posted <=15s before launch, hot

```python
def rule(row):
    a = row.get('info_tweet_age_s')
    return (not row.get('coin_mayhem')) and a is not None and a <= 15 and row.get('hot_now')
```

Rule `tweet_frenzy`: tweet link, hot, 15+ buys in 5s or 8+ failed waiters

```python
def rule(row):
    return (not row.get('coin_mayhem')) and row.get('info_twitter_kind') in ('tweet','community') and row.get('hot_now') and ((row.get('tape_buys_5s') or 0)>=15 or (row.get('waiters_failed_wallets') or 0)>=8)
```

Rule `followed_leader`: biggest buy in last 2s by wallet it followed before

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (row.get('lead_big_wallet_followed') or 0)>=1 and (row.get('tape_curve_progress') or 0)>=0.1
```

Rule `known_buyer_hot`: known wallet in, hot

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (row.get('who_known_buyers') or 0)>=1 and row.get('hot_now')
```

