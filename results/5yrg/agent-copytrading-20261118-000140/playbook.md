# Playbook: 5yrg

Made by: agent, without copytrading columns. 29 turns, $1.36.

## What the agent found

### In one sentence
Wallet 5yrg doesn't snipe brand-new launches and doesn't copy a wallet list. It buys a pump.fun coin that has already proven itself: at least 5 minutes old (usually around 15), already worth about 40 SOL or more (median 141 SOL, about 76% along its curve), with about 145 holders, buying in the last few seconds, and launched normally by a creator who launches often.

### The coins it buys
- **Many holders already:** 78% of its buys have 43 or more holders, vs 20% of skipped coins. 2% of buys have 0–1 holders, vs 29% of skipped. Median holders are 145 for buys and 4 for skipped coins.
- **Far along the bonding curve and already up:**
  - Curve progress of 0.56 or more: 64% of buys vs 21% of skipped (median 0.76 vs 0.05).
  - Price at least 2.2× its first trade: 69% vs 21%.
  - Market cap of 69 SOL or more: 69% vs 21%. Only 2% of buys are under 28 SOL, vs 27% of skipped.
  - Already graduated to PumpSwap: 36% vs 15%.
- **Holders are reasonably concentrated:** the top 10 hold 15% or more in 88% of buys vs 35% of skipped; the top holder has 3% or more in 89% vs 49%.
- **Mayhem mode is never bought:** 0% of buys vs 22% of skipped. This is the cleanest exclusion in the data.
- **Normal launches only:** 96% of buys had under 75 SOL spent in the first 5 seconds, vs 90% of skipped. Among coins with 25 or more holders, buys with 75+ SOL in the first 5 seconds are 4% vs 32% of skipped. Those are mostly coins where the creator bought 85 SOL at launch and graduated instantly.
- **Creator:**
  - Creator launched another coin in the previous 7 days: 75% vs 66%. Among coins with 25+ holders the gap is bigger: 74% vs 42%.
  - Creator had an earlier coin reach 5×: 68% vs 46%.
  - Wallet had bought this creator's coins before: 25% vs 10%.
  - Creator's own buy at launch of 1–3 SOL: 40% vs 22%.
- **The launch itself was strong:** 3 or more snipers in 51% of buys vs 31%. Median SOL in the first second is 8.0 vs 2.8.
- **Launch tool (a secondary trait):**
  - j7tracker: 25% vs 15%.
  - uxento: 9% vs 5%.
  - rapidlaunch: 3% vs 1.4%.
  - pump.fun's own site (ipfs.io): 49% vs 66%.
- **Twitter link (also secondary):** a link to a specific tweet in 60% vs 39%; a community link in 2.2% vs 0.6%; no link in 18% vs 40%. A profile link is neutral (19% vs 20%).
- **Name metas:** buys tend to sit inside a cluster of same-name launches. Two or more same-ticker coins in the past hour shows up in about 47% of buys vs 28% among coins with 25+ holders. The similar_launches tool shows it buys the copy that is winning a burst of identical names launched minutes apart (e.g. "password reset" ×7, "MaggieCoin", "AcornCoin", "catonboard"), not necessarily the first one.

### Who it copies
It does not copytrade.
- The leaders tool found 740 big-buy follows spread over 967 different wallets. Relative to big buys in general, the follow rate is about the same at every size (lift 0.93 to 1.01 below 5 SOL), rising to 2.05 only for buys of 5 SOL or more, and it is higher on PumpSwap (lift 1.47).
- It lands about 0.6 slots behind, and when in the same block, about 310 places behind.
- The highest-lift wallets are small and noisy, so they can't be called a follow list:
  - 2UtpXJ7Z…7ouT: followed 10 of its 105 big buys (9.5%).
  - 7cE28kTT…vNdn: followed 6 of 125.
  - EuWqGoYk…oocS: followed 3 of 25.
  - None of them is a known wallet.
- The pattern is "buy into busy coins", which naturally puts it near big buys. The dataset has no lead_* columns, so no rule in the playbook depends on same-block signals.

### When it buys
It buys into a coin that is active right now:
- A buy in the last 5 seconds: 70% vs 26%.
- 15 or more distinct buyers in the last 30 seconds: 57% vs 13%.
- Last trade at most 1 second ago: 62% vs 25%.

Age matters a lot:
- Coins at most 65 seconds old: only 5% of buys vs 27% of skipped.
- Coins older than 803 seconds: 53% vs 22%.

Price was usually already high 30 seconds earlier: a price of 4e-8 SOL or more (about 40 SOL market cap) in 87% vs 30%. Within a moment, it picks the older and bigger coin.

### What it avoids
- Mayhem-mode coins (0% of buys).
- Fresh launches under about 1 minute old, with almost no holders and nothing on the curve.
- Coins with 75+ SOL bought in the first 5 seconds, including creator buys big enough to graduate the coin at once.
- Coins with no trading in the last 30 seconds: 13% of buys vs 43% of skipped.
- Coins priced in USDC (EPjF…): 0.2% vs 2.8%.
- Heavy copies of a name that has already taken off: 3 or more risen look-alikes in 2.4% of buys vs 9.2% of skipped.

### Traits that don't matter
Name and ticker length, description length, telegram link, website link, hour of day, and the wallet's own recent buying pace. A profile-type Twitter link is neutral. Adding a combined "tweet link or third-party tool" sign lowered validation, so I didn't keep it.

### The playbook
Each sign is worth 1 point, out of 9.

| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| 15 or more distinct buyers in the last 30 s | 1 | 57% | 13% |
| Trading for 5 minutes or more | 1 | 78% | 40% |
| Trading for 15 minutes or more | 1 | 50% | 21% |
| Some SOL bought in the last 5 s (0.01 or more) | 1 | 70% | 26% |
| Price 30 s ago at least 4e-8 SOL (about 40 SOL market cap) | 1 | 87% | 30% |
| Top holder has 3% or more | 1 | 89% | 49% |
| Creator held under 8% a minute ago | 1 | 96% | 89% |
| Normal launch: under 75 SOL bought in the first 5 s | 1 | 96% | 90% |
| Creator launched another coin in the prior 7 days | 1 | 75% | 66% |

- **Thresholds:** judged alone, a coin counts as a buy at 7 or more. For one pick per moment, the playbook takes the top-scoring coin if it scores 6 or more; ties go to the older coin (`coin_age_s`).
- **Validation:**
  - Each coin alone: precision 0.46, recall 0.65, F1 0.54.
  - One pick per moment: precision 0.72, recall 0.65, F1 0.68.
  - The simple learner's checklist scored 0.49 and 0.61, so this beats it on both.
- **Fit (the rows I explored):** F1 0.59 alone and 0.66 one pick.
- **Submitted:** this is the final playbook; its held-out score is not shown to me.

### Left unexplained and caveats
- **Missed buys:** the main gap is about 30% of buys that land on a quiet coin (median 3 buyers in the last 30 s, about 50 holders). These are often from serial creators (hundreds of earlier coins, several earlier 5× hits), and may be a second, creator-driven habit.
- **Wrong picks:** they are usually a younger, smaller coin that out-scored the bought one (median 94 vs 225 holders).
- **XGBoost does better:** it picks the bought coin in 68% of moments, against 63% for the checklist on the explored rows.
- **Noisy validation:** it covers about 100 moments, and dropping or adding one sign moved the summed score by about 0.05. Small differences between checklists may be noise.
- **The age caveat runs the other way here:** the brief warns that skipped coins tend to be older, but for this wallet bought coins are older. So the "older" signs are real preference, not leakage, though they partly stand in for "already proven".
- **Profile traits are weak:** launch tool, tweet links and metas separate buys a little, but add nothing once trading activity is known.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| busy_30s (1 point) | 15+ distinct buyers in last 30s | 0.2922 | 0.4972 | 3.2137 | 0.3126 | 0.5732 |
| older_5min (1 point) | trading 5 min+ | 0.1529 | 0.6477 | 1.6821 | 0.1634 | 0.7722 |
| older_15min (1 point) | trading 15 min+ | 0.1965 | 0.5085 | 2.1614 | 0.1952 | 0.5027 |
| buy_5s (1 point) | buy in last 5s | 0.2086 | 0.6903 | 2.2944 | 0.2092 | 0.6962 |
| creator_low_share (1 point) | creator held <8% a minute ago | 0.0944 | 0.9517 | 1.0386 | 0.0979 | 0.9638 |
| price_30s_ago (1 point) | price 30s ago >= 4e-8 | 0.2315 | 0.7898 | 2.5462 | 0.2201 | 0.8608 |
| top1_3 (1 point) | top holder >= 3% | 0.1545 | 0.875 | 1.6999 | 0.1536 | 0.8807 |
| not_bundled (1 point) | less than 75 SOL bought in first 5s | 0.0945 | 0.9602 | 1.0391 | 0.0967 | 0.9602 |
| serial_creator (1 point) | creator launched another coin in the prior 7 days | 0.0943 | 0.6392 | 1.0377 | 0.0989 | 0.7306 |
| **a score of 7 or more** | | **0.4392** | **0.554** | 4.8311 | 0.4924 | 0.6998 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher coin_age_s | **0.6324** | **0.5767** | 6.9564 | 0.6848 | 0.6365 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.446**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9075, picks the bought coin 0.6307 of the time.

## Exact rules

Feature `creator_5x_rate`: 

```python
def feature(row):
    p=row.get('creator_prior_coins') or 0
    h=row.get('creator_prior_hit_5x') or 0
    if p<3: return None
    return h/p
```

Feature `mcap_x_progress`: 

```python
def feature(row):
    m=row.get('tape_mcap_sol') or 0
    return m>=40
```

Rule `busy_30s`: 15+ distinct buyers in last 30s

```python
def rule(row):
    v=row.get('tape_buyers_30s')
    return v is not None and v>=15
```

Rule `older_5min`: trading 5 min+

```python
def rule(row):
    v=row.get('tape_secs_since_first_trade')
    return v is not None and v>=300
```

Rule `older_15min`: trading 15 min+

```python
def rule(row):
    v=row.get('tape_secs_since_first_trade')
    return v is not None and v>=900
```

Rule `buy_5s`: buy in last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=0.01
```

Rule `creator_low_share`: creator held <8% a minute ago

```python
def rule(row):
    v=row.get('holders_creator_share_60s_ago')
    return v is not None and v<0.08
```

Rule `price_30s_ago`: price 30s ago >= 4e-8

```python
def rule(row):
    v=row.get('tape_price_30s_ago_sol')
    return v is not None and v>=4e-8
```

Rule `top1_3`: top holder >= 3%

```python
def rule(row):
    v=row.get('holders_top1_share')
    return v is not None and v>=0.03
```

Rule `not_bundled`: less than 75 SOL bought in first 5s

```python
def rule(row):
    v=row.get('launch_sol_in_5s')
    return v is not None and v<75
```

Rule `serial_creator`: creator launched another coin in the prior 7 days

```python
def rule(row):
    v=row.get('creator_launches_7d')
    return v is not None and v>=1
```

