# Playbook: buek

Made by: agent, without copytrading columns. 33 turns, $1.33.

## What the agent found

### In one sentence
Wallet buek is a fast bot that buys big (median 4.2 SOL) into brand-new pump.fun coins in the second they're being bought hard. It favours third-party launches (mostly j7tracker) that link a tweet, are priced in a token other than SOL, and come from creators it has traded before. It reacts to any big buying rather than copying a fixed list of wallets.

### The coins it buys
Figures are from the rows I explored: 3,326 buys and 32,710 skipped coins.
- **Never mayhem mode:** 99.8% of its buys vs 72% of skipped coins (mayhem coins: 0.2% vs 28%).
- **A big creator buy at launch:** creator bought 2.94 SOL or more in its own launch block in 67% of its buys vs 21% of skipped coins. Under 0.57 SOL: 9% vs 54%.
- **Snipers at launch:** at least one sniper in 87% of its buys vs 39% of skipped coins.
- **Third-party launch tool:** pump.fun's own site (ipfs.io) is only 22% of its buys vs 63% of skipped coins. j7tracker is 48% vs 17% (22% of those rows bought). Smaller tools are also above average: uxento 7.7% vs 4.8%, rapidlaunch 3.3% vs 1.3%, sdfgsdfsdf.uk 2.2% vs 0.6%.
- **Links a specific tweet:** 84% of its buys vs 40% of skipped coins. No Twitter link: 7% vs 44%. A profile link: 8% vs 15%. The description is mostly empty (63% vs 51%), and long descriptions (48+ characters) are avoided (6% vs 17%).
- **A creator it knows:** it had bought this creator's coins before in 63% of its buys vs 17% of skipped coins. The creator already had 38+ coins reach 5x in 46% vs 14%. It had also bought coins off the same tweet author before in 56% vs 20%.
- **Priced in a token other than SOL:** 43% of its buys vs 15% of skipped coins. The PUMP token alone is 9.0% vs 2.8%. Within coins already trading hot, being non-SOL lifts the buy rate from 55% to 83%.
- **Name and ticker:** length doesn't matter (each length band holds 24–26% of buys and 22–27% of skipped coins).
  - **News races:** it often buys one of several identical names launched seconds apart, e.g. "The Fart Left" ×5 in the 40 seconds before, and "Save The Polar Bears" ×5 in 3–8 minutes. So it chases news and tweet events, not a word theme.
  - **Same name in the hour:** 1+ coins with the same ticker in the last hour in 69% of its buys vs 55% of skipped coins.
  - **Vamps:** neutral, 35% vs 32%.

### Who it copies
It does not follow a fixed list. It reacts to any big buy.
- Its buys line up with 9,975 big buys (0.5+ SOL) by other wallets, 3 per buy of its own. That is because hot launches are full of big buyers, not because it chooses whom to follow.
- **How far behind:** 76% of those land in the same block, but on average about 213 places behind. That is not a tight copy bot sitting right behind one leader.
- **Rate rises with size:** the follow rate for 5+ SOL buys is 2.9× that for 0.5–1 SOL buys. It is about 10× higher for curve buys priced in another token, and near zero on PumpSwap.
- **Wallets it lands behind most:**

| Wallet | Name | Times followed | Follow rate | Places behind (same block) |
|---|---|---|---|---|
| CyaE1Vxv… | cented | 231 | 3.1% | ~100 |
| 5hAgYC8T… | – | 212 | 8.6% | ~162 |
| 4vw54Bm… | decu | 178 | 4.1% | ~128 |
| ardinRsN… | truno | 178 | 4.0% | ~121 |
| GrCixK6b… | – | 107 | 12.8% | ~139 |

- **Why that isn't copying:** no wallet's follow rate goes above 13%, and these are busy launch-snipers that sit in the same hot coins.
- **The data can't test the buy just before it:** the lead_* columns aren't in this dataset. No sign in the playbook depends on same-block trades.

### When it buys
- **Right now, while it's being bought:** the last trade was in the same second in 97% of its buys vs 16% of skipped coins. The coin had 3.6+ SOL bought in the last 5 seconds in 89% vs 7.5% (median 11.6 SOL vs 0).
- **The buying is a fresh burst:** at least half of the last 30 seconds' buying came in the last 5 seconds in 53% of its buys vs 13% of skipped coins.
- **Already well up the curve:** curve progress of at least 0.17 in 95% of its buys vs 18% of skipped coins. Market cap is above 42 SOL in 90% vs 18% (median 77 vs 29 SOL).
- **Very young:** 52% of its buys are 13 seconds old or less, vs 23% of skipped coins. It still buys older coins (25% are older than 53 seconds) when they surge again.
- **Concentrated holders:** the top 10 hold at least 15% in 94% of its buys vs 18% of skipped coins.

### What it avoids
- Mayhem coins.
- Quiet coins: none of its buys came after a gap of 4 seconds or more without a trade, while 54% of skipped coins had one.
- Coins with low creator buys.
- Coins with no Twitter link.
- USDC-priced coins (0.5% of its buys vs 2.0% of skipped coins).
- Among hot coins, its wrong picks were busier and fading: 12% below their high vs 4%, and 20 sells in the last 30 seconds vs 10. Crowded, already-dumping coins are less often its choice.

### Traits that don't matter
Name and ticker length, telegram links, the cashback and create-kind launch options, hour of day, vamp status, and how many holders there are.

### The playbook
| Sign | Points | Buys showing it | Skipped coins showing it |
|---|---|---|---|
| 1.5+ SOL bought in the last 5 seconds | 2 | 97% | 12% |
| Last trade in the same second | 2 | 97% | 16% |
| Priced in a token other than SOL | 2 | 43% | 15% |
| It bought this creator before, or the creator had 20+ coins reach 5x | 1 | 66% | 25% |
| Not mayhem mode | 1 | 99.8% | 72% |
| At least half of the last 30 seconds' buying came in the last 5 seconds | 1 | 53% | 13% |
| Curve at least 30% along | 1 | 82% | 11% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more out of 10. For one pick per moment, it takes the top-scoring coin if the score is 1 or more. Ties go to the coin with more total SOL bought so far.
- **Validation:** each coin alone, precision 0.75, recall 0.86, F1 0.80. One pick per moment, F1 0.91.
- **Against the simple learner's checklist:** that bar was 0.75 and 0.87, so the final playbook beats it on both. It has been submitted as final.

### Left unexplained and caveats
- **What's still missed:** XGBoost picks the right coin in 94% of moments vs 89% for the playbook. Of the 378 moments the playbook gets wrong, XGBoost gets 69% right. Most are moments with two hot coins at once, where the bought one is less crowded and nearer its high. A drawdown-based sign helped on fit but not on validation, so I dropped it.
- **Age bias:** skipped coins are older on average. Some "busy right now" signals partly mean "younger", though coins over 53 seconds old are bought at about the same share as they're skipped (25%).
- **Creator and tweet-author history** only counts within the collected window, so returning creators may be undercounted early on.
- **Signs I left out:** the tweet-link and j7tracker signs are strong as a profile, but they didn't improve validation on top of the trading signs, so they aren't in the playbook.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_5s (2 points) | 1.5+ SOL bought in the last 5 seconds | 0.499 | 0.9667 | 5.4719 | 0.4623 | 0.9746 |
| trade_now (2 points) | traded in the same second | 0.3998 | 0.9697 | 4.3845 | 0.3814 | 0.9667 |
| creator_proven (1 point) | bought this creator before, or creator had 20+ coins hit 5x | 0.2123 | 0.6386 | 2.3287 | 0.2141 | 0.6663 |
| no_mayhem (1 point) | not mayhem mode | 0.122 | 0.998 | 1.338 | 0.1234 | 0.9976 |
| non_sol (2 points) | priced in a token other than SOL | 0.2506 | 0.324 | 2.7481 | 0.2359 | 0.4578 |
| burst (1 point) | half of last 30s buying came in last 5s | 0.2943 | 0.4725 | 3.2277 | 0.2865 | 0.5216 |
| curve_30 (1 point) | curve 30%+ along | 0.4238 | 0.8181 | 4.6472 | 0.4244 | 0.8105 |
| **a score of 7 or more** | | **0.7548** | **0.7484** | 8.2771 | 0.7127 | 0.84 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in | **0.8868** | **0.8868** | 9.7256 | 0.8918 | 0.8918 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2516**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9929, picks the bought coin 0.9458 of the time.

## Exact rules

Feature `burst_share`: share of the last 30s buying that came in the last 5s

```python
def feature(row):
    a=row.get('tape_sol_in_5s') or 0
    b=row.get('tape_sol_in_30s') or 0
    if b<=0: return 0
    return a/b
```

Feature `at_high`: price within 2% of its high

```python
def feature(row):
    d=row.get('tape_drawdown_from_max')
    return d is not None and d>=-0.02
```

Feature `familiar`: it bought this creator or this tweet author before

```python
def feature(row):
    c=row.get('creator_coins_bought_before') or 0
    t=row.get('info_tweet_author_bought_before') or 0
    return c>=1 or t>=1
```

Rule `hot_5s`: 1.5+ SOL bought in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=1.5
```

Rule `trade_now`: traded in the same second

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<1
```

Rule `creator_proven`: bought this creator before, or creator had 20+ coins hit 5x

```python
def rule(row):
    v=row.get('creator_coins_bought_before') or 0
    h=row.get('creator_prior_hit_5x') or 0
    return v>=1 or h>=20
```

Rule `no_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `non_sol`: priced in a token other than SOL

```python
def rule(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Rule `burst`: half of last 30s buying came in last 5s

```python
def rule(row):
    v=row.get('burst_share')
    return v is not None and v>=0.5
```

Rule `curve_30`: curve 30%+ along

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.3
```

