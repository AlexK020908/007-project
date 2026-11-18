# Playbook: pxgq

Made by: agent, without copytrading columns. 27 turns, $1.29.

## What the agent found

### In one sentence
Wallet pxgq doesn't copy other wallets. It buys pump.fun coins that are already working: not mayhem-mode, usually from a creator whose coins it has bought before, with 8+ holders, a market cap of 30+ SOL, and live two-way trading with the price ticking up in the last 30 seconds, usually 2–5+ minutes after launch.

### The coins it buys
- **Not mayhem mode** is close to a hard filter: 0.2% of its buys vs 27% of skipped coins.
- **A creator it already knows:** it had bought this creator's coins before in 39% of its buys vs 13% of skipped coins. With 5+ earlier buys from the same creator it's 20% vs 4%, and 37% of coins from such creators get bought. No single creator dominates; the most common one is bwamJzzt…, bought 20% of the times its coins came up.
- **A crowd is already in:** 8+ holders in 79% vs 27%, and 10+ holders a minute earlier in 59% vs 20%.
- **Price is already up:** market cap ≥30 SOL in 89% vs 41%, and curve progress ≥0.2 in 63% vs 21%. Median price is up 51% since the first trade, against flat for skipped coins.
- **Twitter link:** a tweet in 54% vs 37%, a profile in 27% vs 18%, none in 18% vs 45%. Tweets posted 10–37 s before the coin show up in 19% vs 8%. But a Twitter sign made validation worse, so it's a profile trait only, not a sign.
- **Launch:** snipers in the launch block in 72% vs 43%. The creator's own buy is ≥0.5 SOL in 73% vs 48%, but that also hurt validation. Coins with a modest first second (0.1–8 SOL in) help as a sign, at 58% vs 49%.
- **Creator isn't spamming:** 2 or fewer other launches in the last hour in 80% vs 62%. Creators with 8+ launches in the last hour make up 6% of buys vs 19% of skipped coins.
- **Names:** it doesn't buy close copies of coins that already took off. A copy of a risen coin (vamp_rising_similar ≥1) shows up in 16% vs 27%, and a near-identical name in the last 6 hours (similarity ≥0.98) in 40% vs 53%. The example names I looked at were one-off jokes (e.g. "The Wolf Of Jeet Street", "Lil Stacy", "Grok Screen Peek"), not one theme it keeps chasing.
- **Launch tool:** small tilt only. ipfs.io (pump.fun's own site) is 63% vs 67%; j7tracker 15% vs 14%; uxento 6.2% vs 5.0%.
- **Priced in another token:** about the same overall (SOL 89% vs 91%). It avoids USDC pairs (0.4% vs 2.5%) and slightly favours SPCX and pump-token pairs.

### Who it copies
It doesn't copytrade.
- Only 265 of its buys came right after any 0.5+ SOL buy by another wallet, within about 0.7 slots on average, 31% of them in the same block, around 340 places behind.
- No wallet was followed more than 4 times. The largest counts are ARu4n5mF… (4 of 439,197 big buys, lift 1.05) and sssssDdM… (4 of 124,175, lift 3.7). None are known wallets.
- Its follow rate falls as the buy gets bigger: lift 1.41 for 0.5–1 SOL buys, 0.23 for 5+ SOL. So it isn't chasing big buys either.
- The data had no lead_* columns, so the playbook uses no same-block or copy signals.

### When it buys
- **Age:** older than most coins on offer. 42% of its buys are past 216 s vs 23% of skipped coins; only 14% are under 39 s vs 27%.
- **Live buying right then:**
  - last trade ≤1 s ago in 51% vs 25%
  - 4+ buyers in the last 30 s in 73% vs 27%
  - median 10 buyers and 4.1 SOL in over the last 30 s, vs 1 buyer and 0.04 SOL for skipped coins
- **Price direction:** up over the last 30 s in 49% vs 16%.
- **Two-way trading:** at least 0.5 SOL sold in the last 30 s in 74% vs 32%, so there are sellers as well as buyers.
- **Not dumped:** down less than 66% from its high in 94% vs 79%.

### What it avoids
- Mayhem-mode coins
- Coins at about 28 SOL market cap with 0–1 holders, i.e. untouched launches (6% of its buys vs 37% of skipped coins have 0–1 holders)
- Creators spamming launches
- Close copies of coins that already took off, especially copies of hits from many hours earlier
- USDC-priced coins
- Coins down more than 66% from their high

### Traits that don't matter
Telegram, website and description length, name or ticker length, metas (`meta_similar_*`, `trend_*`), the hour or weekday, how long since its own last buy, and the creator's lifetime record of hits (barely different).

### The playbook
Each line gives the sign, its points, then the share of its buys vs skipped coins that show it:
1. The wallet bought this creator's coins before (2 points): 39% vs 13%
2. It bought 5+ of this creator's coins before (+1 point): 20% vs 4.2%
3. 8+ holders (1 point): 79% vs 27%
4. 10+ holders a minute ago (1 point): 59% vs 20%
5. Market cap ≥30 SOL (1 point): 89% vs 41%
6. Price up ≥1% over the last 30 s (1 point): 48% vs 14%
7. ≥0.5 SOL sold in the last 30 s (1 point): 74% vs 32%
8. Coin 5+ minutes old (1 point): 34% vs 18%
9. Not down more than 66% from its high (1 point): 94% vs 79%
10. Launch second took in 0.1–8 SOL (1 point): 58% vs 49%
11. Creator launched 2 or fewer other coins in the last hour (1 point): 80% vs 62%
12. No near-identical name (similarity <0.98) in the last 6 h (1 point): 60% vs 47%

**Thresholds:** judged alone, a coin counts as a buy at a score of 8 or more (out of 13). For one pick per moment, it takes the top-scoring coin if it scores 6 or more, with ties going to more SOL bought in the last 30 s (`tape_sol_in_30s`).

**Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.42 | 0.68 | 0.518 |
| One pick per moment | 0.56 | 0.56 | 0.560 |

The two F1s add to 1.078, against 0.942 for the simple-learner checklist. This version is submitted as final.

### Left unexplained and caveats
- **XGBoost finds the bought coin more often:** in 1,223 of 1,844 moments, against 967 for the playbook. The gap is mostly in how much buying is happening right then: the buys the playbook misses have quieter tapes (median 4 buyers in 30 s vs 14) and lower curve progress (0.18 vs 0.40).
- **Wrong picks are younger and often copies:** the playbook's wrong picks are younger coins (median 108 s vs 185 s) and often copy a hit from hours earlier.
- **Fragile signs:** Twitter link, creator dev buy, fresh tweet, launch crowd and a mention-of-old-hit sign all looked good on the training rows but lowered validation, so they were dropped. Several kept signs move the total by only about 0.01, so expect some drift on held-out time.
- **Age is part sampling:** skipped coins are drawn from what was available, which skews old and empty. Some of the "established coin" signal (holders, market cap, age) may partly reflect how the sample was drawn.
- **No copy columns:** the lead_* columns didn't exist in this dataset. The no-copytrading conclusion rests on the leaders tool alone. No rule depends on same-block information.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders_8 (1 point) | 8+ holders | 0.1995 | 0.5542 | 2.194 | 0.2256 | 0.7886 |
| rising (1 point) | price up 1%+ over last 30s | 0.2012 | 0.3392 | 2.2131 | 0.2494 | 0.4648 |
| creator_known (2 points) | wallet bought this creator's coins before | 0.1291 | 0.2099 | 1.4205 | 0.2458 | 0.4301 |
| creator_regular (1 point) | wallet bought 5+ of this creator's coins before | 0.1704 | 0.1083 | 1.8745 | 0.3487 | 0.232 |
| age_300 (1 point) | 5+ minutes old | 0.157 | 0.1965 | 1.7275 | 0.1589 | 0.3443 |
| sells_30s (1 point) | 0.5+ SOL sold in last 30s | 0.1563 | 0.6373 | 1.7193 | 0.1856 | 0.7257 |
| mcap_30 (1 point) | market cap 30+ SOL | 0.1545 | 0.728 | 1.6994 | 0.1728 | 0.8985 |
| unique_name (1 point) | no near-identical name in 6h | 0.1074 | 0.55 | 1.1811 | 0.1127 | 0.6097 |
| modest_launch (1 point) | launch second took in 0.1-8 SOL (not a mega-snipe, not dead) | 0.1136 | 0.6683 | 1.2498 | 0.1068 | 0.588 |
| no_dump (1 point) | not down >66% from high | 0.1037 | 0.9572 | 1.1408 | 0.1062 | 0.9368 |
| creator_not_spamming (1 point) | creator launched under 3 other coins in the last hour | 0.1177 | 0.8455 | 1.2942 | 0.1138 | 0.7982 |
| held_a_minute (1 point) | already had 10+ holders a minute ago | 0.2039 | 0.3652 | 2.2433 | 0.2258 | 0.5872 |
| **a score of 8 or more** | | **0.3088** | **0.3241** | 3.3968 | 0.4162 | 0.6077 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher tape_sol_in_30s | **0.3053** | **0.293** | 3.3587 | 0.5377 | 0.5336 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.6759**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8813, picks the bought coin 0.529 of the time.

## Exact rules

Feature `creator_id`: 

```python
def feature(row):
    return row.get('coin_creator')
```

Feature `tweet_author`: 

```python
def feature(row):
    return row.get('info_tweet_author')
```

Rule `holders_8`: 8+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=8
```

Rule `rising`: price up 1%+ over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.01
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_regular`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=5
```

Rule `age_300`: 5+ minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=300
```

Rule `sells_30s`: 0.5+ SOL sold in last 30s

```python
def rule(row):
    v=row.get('tape_sol_out_30s')
    return v is not None and v>=0.5
```

Rule `mcap_30`: market cap 30+ SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=30
```

Rule `unique_name`: no near-identical name in 6h

```python
def rule(row):
    v=row.get('meta_best_similarity_6h')
    return v is not None and v<0.98
```

Rule `modest_launch`: launch second took in 0.1-8 SOL (not a mega-snipe, not dead)

```python
def rule(row):
    v=row.get('launch_sol_in_1s')
    return v is not None and 0.1<=v<8
```

Rule `no_dump`: not down >66% from high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v>=-0.66
```

Rule `creator_not_spamming`: creator launched under 3 other coins in the last hour

```python
def rule(row):
    v=row.get('creator_launches_1h')
    return v is not None and v<=2
```

Rule `held_a_minute`: already had 10+ holders a minute ago

```python
def rule(row):
    v=row.get('holders_60s_ago')
    return v is not None and v>=10
```

