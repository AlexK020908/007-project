# Playbook: decu

Made by: agent. 28 turns, $1.39.

## What the agent found

### In one sentence
Wallet decu buys new pump.fun coins that are already running hot: launched off a tweet link, usually through a third-party launch tool (j7tracker or uxento), often by a creator it has bought from before, with the curve 15%+ filled and a crowd buying in the last few seconds. It isn't mainly a copytrader, though about a fifth of its buys come right behind a wallet it has followed before.

### The coins it buys
- **Curve already moving:** 94% of its buys have the curve at least 15% filled, vs 18% of skipped coins. The middle buy is at 51% filled. 88% are above 40 SOL market cap, vs 19% of skipped coins.
- **Linked to a tweet:** 89% of its buys link a specific tweet (plus 1% a community), vs 43% of skipped coins. Only 3% have no Twitter link, vs 43% of skipped coins. The tweet is usually fresh: 64% of buys link a tweet posted 30 s or less before the coin, vs 19% of skipped coins.
- **Third-party launch tool:** 82% of its buys come from tools other than pump.fun's own site, vs 37% of skipped coins. j7tracker alone is 47% of buys vs 17% of skipped, and uxento 12% vs 5%. pump.fun's own site (ipfs.io) is 18% of buys vs 63% of skipped coins.
- **Creators it returns to:** 68% of its buys are from a creator whose coins it bought before, vs 15% of skipped coins. For 5 or more earlier coins it's 46% vs 7%. Creators with 300+ earlier launches are 45% of buys vs 24% of skipped. Creators whose earlier coins reached 5x 31+ times are 44% vs 14%.
- **Big launch:** the creator's own buy is 3+ SOL in 67% of its buys vs 21% of skipped coins. 10+ SOL goes in during the first 5 s in 80% vs 19%. It has 3+ snipers in 76% vs 24%.
- **Bots waiting:** 5+ wallets with failed transactions in 83% of its buys vs 20% of skipped coins; 15+ wallets in 47% vs 4%.
- **Known wallets already in:** 18% of its buys vs 2% of skipped coins.
- **Never mayhem mode:** 0% of its buys vs 27% of skipped coins.

### Who it copies
Mostly it doesn't.
- **Big buys in general:** of 30.5 million big buys (0.5+ SOL) by other wallets, it followed only 7,565. Its follow rate doesn't rise with size; it actually falls for buys of 5+ SOL. Its timing is right behind trades: in 84% of its buys the previous buy landed 5 or fewer blocks earlier, vs 21% of skipped coins. When it follows, it's 0.67 blocks behind on average, 33% in the same block and about 400 places back.
- **Repeat leaders:** in 22% of its buys (vs 1% of skipped coins) the biggest buy in the 2 s before came from a wallet it had followed before. There is a short list with very high lift:

| Wallet | Times followed | Follow rate | Lift |
|---|---|---|---|
| CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL | 20 | 18% | 734× |
| FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk | 82 | 7% | 284× |
| 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU | 33 | 6% | 259× |

- None of these is a known (named) wallet.
- When FBPE or 7NAr was the biggest buyer in the last 2 s, it bought every time (59 and 49 rows).
- Their buy sizes are odd, repeating amounts (0.987654, 1.975309, 2.469136 SOL). That suggests they may be linked to the same operator, but I haven't verified it.
- High-volume wallets like 64hP… and omego… were followed more often (90 and 74 times), but at only about 3× lift. That is just how often they buy.
- 25% of its buys have another buy in the same block just ahead, vs 3% of skipped coins. That is copy-bot behaviour, which a person couldn't see in time.

### When it buys
- **Age:** half its buys (51%) are coins under 14 s old, vs 24% of skipped coins. A quarter are 50–570 s old.
- **Last few seconds:** 10+ buys in the last 5 s in 69% of its buys vs 6% of skipped coins. 10+ SOL in the last 5 s in 48% vs 3%. Within a moment, the busier coin wins: its wrong picks had fewer recent buys and fewer waiting bots than its right ones.
- **Crowd:** 25+ holders in 62% of its buys vs 6% of skipped coins. The middle buy has 37 holders and about 41 buyers in the last 30 s.
- **Curve:** 40%+ filled in 67% of its buys vs 7% of skipped coins.
- **Graduated coins:** it mostly leaves them alone. Already on PumpSwap is 3% of buys vs 10% of the hot coins it skipped.

### What it avoids
- Coins with no Twitter link, or only a profile link.
- Mayhem mode.
- Coins launched from pump.fun's own site with a small creator buy: a creator buy under 0.6 SOL is 6% of its buys vs 54% of skipped coins.
- Dead tapes: no buys in the last 5 s is 3% of its buys vs 63% of skipped coins.
- Coins priced in USDC (EPjF…): 0.4% of its buys vs 3% of skipped coins.

### Traits that don't matter
Name and ticker length, name themes, metas and trends (meta_*, trend_*), vamps, telegram, website, description, and hour of day all looked about the same for buys and skipped coins. The names it buys are generic memes with no theme it chases.

### The playbook
| Sign | Points | Its buys | Skipped coins |
|---|---|---|---|
| Curve at least 15% filled | 3 | 94% | 18% |
| Curve at least 40% filled | 1 | 67% | 7% |
| 10+ SOL bought in the last 5 s | 1 | 48% | 3% |
| 10+ buys in the last 5 s | 1 | 69% | 6% |
| 25+ holders | 1 | 62% | 6% |
| 5+ wallets with failed transactions waiting | 1 | 83% | 20% |
| 15+ wallets with failed transactions waiting | 1 | 47% | 4% |
| Links a tweet or a community | 2 | 90% | 44% |
| Launched with j7tracker or uxento | 1 | 59% | 22% |
| It bought this creator's coins before | 1 | 68% | 15% |
| It bought 5+ of this creator's coins before | 1 | 46% | 7% |
| Biggest buy in the last 2 s came from a wallet it followed before (often same block, so a bot signal) | 2 | 22% | 1% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 9 or more (out of 16). One pick per moment takes the top coin if it scores 6 or more; ties go to the coin with more buys in the last 5 s.
- **Validation:** each coin alone, precision 0.69, recall 0.78, F1 0.733. One pick per moment, precision 0.82, recall 0.81, F1 0.818.
- **Against the simple learner's checklist:** that bar was F1 0.707 alone and 0.796 per pick, so this beats it on both.
- **Submitted:** this is the version I submitted as final. Its held-out score isn't in this report.

### Left unexplained and caveats
- **Wrong picks:** in about 19% of moments the playbook picks a skipped coin. XGBoost gets about half of those right, so there's some ranking signal among hot coins that I didn't capture.
- **Missed buys:** the buys it misses are quieter coins (median 18 buyers in the last 30 s vs 49 for the ones it catches). They are usually tweet-linked j7tracker coins from creators it returns to.
- **Rules that depend on same-block trades:** the "wallet it followed before" sign and the "right behind" timing rely on trades in the same or the previous block, which only a bot could see in time.
- **The leader list:**
  - It is small, 20 to 82 follows per wallet.
  - Adding it as a sign hurt validation, so it isn't in the playbook.
  - The odd repeating buy sizes of FBPE and 7NAr suggest they belong to the same group, possibly decu's own helper wallets, but I haven't checked.
- **Bias toward hot, young coins:** skipped coins are a sample of what was available and tend to be older, so "hot and young" is partly built into the comparison.
- **Signs that may not last:** "creator bought before" and "tweet author bought before" only cover the collected window and could drift.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (3 points) | bonding curve at least 15% filled | 0.369 | 0.9644 | 4.0538 | 0.3456 | 0.9381 |
| curve_40 (1 point) | bonding curve at least 40% filled | 0.4907 | 0.6909 | 5.3915 | 0.4788 | 0.6694 |
| very_hot_5s (1 point) | at least 10 SOL bought in the last 5 seconds | 0.6785 | 0.4855 | 7.4546 | 0.6221 | 0.4842 |
| busy_5s (1 point) | 10+ buys in last 5 seconds | 0.5333 | 0.6749 | 5.8589 | 0.5298 | 0.6834 |
| holders_25 (1 point) | 25+ holders | 0.5143 | 0.6669 | 5.6502 | 0.5144 | 0.6254 |
| waiters_5 (1 point) | 5+ wallets with failed txs waiting | 0.3453 | 0.7583 | 3.7942 | 0.3024 | 0.7937 |
| waiters_15 (1 point) | 15+ wallets with failed txs | 0.5321 | 0.439 | 5.8462 | 0.5192 | 0.4525 |
| tweet (2 points) | Twitter link is a tweet or community | 0.1938 | 0.8222 | 2.1297 | 0.1769 | 0.8973 |
| pro_tool (1 point) | launched with j7tracker or uxento | 0.2529 | 0.5653 | 2.7788 | 0.2178 | 0.5958 |
| creator_known (1 point) | wallet bought this creator's coins before | 0.349 | 0.6509 | 3.8347 | 0.3275 | 0.6965 |
| creator_regular (1 point) | wallet bought 5+ of this creator's coins before | 0.4164 | 0.5298 | 4.5753 | 0.409 | 0.4771 |
| followed_big (2 points) | biggest buy in last 2s came from a wallet it followed before | 0.815 | 0.1887 | 8.9549 | 0.6978 | 0.2139 |
| **a score of 9 or more** | | **0.6783** | **0.7467** | 7.4526 | 0.6733 | 0.7889 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher tape_buys_5s | **0.8037** | **0.7932** | 8.8299 | 0.8098 | 0.7992 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2533**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Feature `creator_id`: 

```python
def feature(row):
    return row.get('coin_creator')
```

Feature `big_wallet_id`: 

```python
def feature(row):
    return row.get('lead_big_wallet')
```

Feature `follows_listed`: 

```python
L = {'FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk','7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU','CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL','6AHvixSibGaLQfWUcttAPSRKLkDJb26aRX22EUHH2sM','CFt926D6bJSFKFt34VJDTAqrPRMLQJVLA5vP1oeL3GTt','3N1KKNyjKBxmRN66zF2jZwdtLaR8D3zXcAgKvuuFAdiS','CCCCQCrL6zVjnDeucDzcxJgxAs5ahNmrhw1CDexPhqrd','3XSYLa8VqkTV4RxKGG92nQb3gPziFFFEVLCYkEaEtZ5k','DULT2qC5mH15gxTKbrFgxEVHrNeKbkAkNYoq4gU5knL8'}
def feature(row):
    w = (row.get('who_buyers_30s') or '')
    ws = set(re.split(r'[\\\s,|]+', w))
    return bool(ws & L) or row.get('lead_big_wallet') in L or row.get('lead_prev_wallet') in L
```

Rule `curve_15`: bonding curve at least 15% filled

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15
```

Rule `curve_40`: bonding curve at least 40% filled

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.4
```

Rule `very_hot_5s`: at least 10 SOL bought in the last 5 seconds

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 10
```

Rule `busy_5s`: 10+ buys in last 5 seconds

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0) >= 10
```

Rule `holders_25`: 25+ holders

```python
def rule(row):
    return (row.get('holders') or 0) >= 25
```

Rule `waiters_5`: 5+ wallets with failed txs waiting

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 5
```

Rule `waiters_15`: 15+ wallets with failed txs

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 15
```

Rule `tweet`: Twitter link is a tweet or community

```python
def rule(row):
    return row.get('info_twitter_kind') in ('tweet','community')
```

Rule `pro_tool`: launched with j7tracker or uxento

```python
def rule(row):
    return row.get('coin_launch_host') in ('metadata.j7tracker.io','meta.uxento.io')
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `creator_regular`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 5
```

Rule `followed_big`: biggest buy in last 2s came from a wallet it followed before

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0) >= 1
```

