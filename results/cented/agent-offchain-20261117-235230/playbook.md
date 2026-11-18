# Playbook: cented

Made by: agent, without offchain columns. 22 turns, $1.21.

## What the agent found

### In one sentence
The wallet cented is a fast bot that buys pump.fun coins in their first 10 seconds while they are being bought hard (2–5+ SOL in the last 5 s), mostly coins from creators it has bought from before, and never mayhem-mode coins. It reacts to any burst of buying rather than copying a fixed list of wallets.

### The coins it buys
- **Very young.** 74% of its buys were under 9 s old vs 21% of skipped coins; 52% were under 5 s vs 9%. The median bought coin is 4 s old; the median skipped coin is 22 s.
- **Heavy buying in the last 5 s.** 84% of buys had 2+ SOL bought in the last 5 s vs 12% of skipped coins, and 73% had 5+ SOL vs 8%. The median is 10.3 SOL vs 0. 57% of buys had 7+ buys in those 5 s vs 10%.
- **Already well along the curve.** 89% of buys were 10%+ along vs 24% of skipped coins. 76% had a market cap above 39 SOL vs 20%.
- **Creators it buys from again and again.** 69% of buys came from a creator whose coins it had bought before vs 20% of skipped coins; 29% from a creator it had bought 20+ times vs 4%.
- These creators launch a lot and their coins often take off: 48% of buys come from creators with 33+ earlier coins that reached 5x vs 14%, and 54% from creators with 343+ earlier coins vs 24%.
- **Launch tool.** 54% of buys were launched through metadata.j7tracker.io vs 18% of skipped coins. Only 16% came from pump.fun's own site (ipfs.io) vs 61%. Other third-party tools (rapidlaunch, sdfgsdfsdf.uk, launchblitz, uxento) are also slightly over-represented. Once the creator signs are in, the launch tool adds nothing: the tool mostly stands in for "repeat creator".
- **Busy launch.**
  - The creator bought 3+ SOL at launch in 61% of buys vs 21%.
  - There were snipers in the launch block in 89% of buys vs 40%.
  - There were 7+ buyers in the first 5 s in 56% of buys vs 19%.
  - Wallets with failed buys were waiting on the coin in 88% of buys vs 45%.
- **What it's priced in.** 82% of buys were priced in SOL vs 90% of skipped coins. Coins priced in the `pumpCm…`, `SPCX…` and `DJTu…` tokens are over-represented (4.0% vs 1.6%, 1.6% vs 0.5%, 1.1% vs 0.2%). Coins priced in USDC are under-represented (0.75% vs 2.75%).
- **Cashback on.** 37% of buys vs 20% of skipped coins.

### Who it copies
It does not copy a fixed list. Of the 30.5 million big buys (0.5+ SOL) by other wallets, it bought right after 0.06%. That rate is flat by size: lift 0.87 for 0.5–1 SOL buys, 1.14 for 1–2 SOL, 1.13 for 2–5 SOL and 0.85 for 5+ SOL.

It does buy right behind other buyers, in a way a person couldn't:
- **Last buy 0–1 blocks earlier:** 40% of its buys vs 10% of skipped coins.
- **Last buy within 4 blocks:** 67% vs 22%.
- **Other buys in the same block just ahead of it:** 19% of buys vs 4%. Behind leader buys it is on average 0.5 blocks later, and when it lands in the same block it averages about 377 places behind. These same-block signals only make sense for a bot.

A few wallets get followed far more than average, but they explain only a small part of its buys:

| Wallet | Times followed | Out of big buys | Follow rate | Lift |
|---|---|---|---|---|
| 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU | 49 | 467 | 10.5% | 185 |
| 4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr | 78 | 3,953 | 2.0% | 35 |
| 8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK | 47 | 1,897 | 2.5% | 44 |
| GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g | 77 | 4,927 | 1.6% | 27 |
| niggerd597QYedtvjQDVHZTCCGyJrwHNm2i49dkm5zS | 49 | 3,504 | 1.4% | 25 |

None of these wallets is on the known list. A "biggest buy came from a wallet it followed 3+ times before" sign covered 7.6% of buys vs 0.3% of skipped coins, but it did not improve validation, so I left it out. Known wallets (fhbh_copybot, 9qz7, decu) were among the earlier buyers in 9% of its buys vs 2% of skipped coins.

### When it buys
- It buys within seconds of launch, while the coin is still being bought.
- The last trade before its buy was in the same second in 56% of buys vs 17% of skipped coins. In under 1% of buys had the coin gone quiet for 13+ s, vs 28% of skipped coins.
- At that moment the market cap is usually above 39 SOL and the curve is 15%+ along (83% of buys).
- When several young, busy coins are available at once (about half of what it skips at those moments), it leans toward:
  - coins launched through j7tracker (63% of such buys vs 34%);
  - its regular creators (31% vs 8% for 23+ earlier buys);
  - the coin with the bigger 5-second inflow;
  - the coin under 2 s old.
- Hour and weekday make no difference.

### What it avoids
- **Mayhem-mode coins:** it never bought one, vs 26% of skipped coins.
- **Older or quiet coins:** coins aged 20–32 s are 3% of buys vs 28% of skipped coins.
- **Coins nobody is buying:** coins with no buys in the last 5 s are 6% of buys vs 57%.
- **Coins near the starting market cap:** caps under 28 SOL are 0.7% of buys vs 27%.
- **Launches with a creator buy under 0.1 SOL:** 3% of buys vs 27%.
- **Coins launched through pump.fun's own site** (ipfs.io) and **coins priced in USDC**.

### Traits that don't matter
These made little or no difference:
- **Name and ticker length:** near-identical shares.
- **Metas:** meta_similar_1h of 7+ is 18% of buys vs 18% of skipped coins.
- **Vamps:** vamp_rising_similar of 1+ is 28% vs 26%.
- **Same-ticker trends:** small differences only.
- **Name themes:** the bought names in the sample were random (Altcoin, blockchain, froge, MEMECOINS, X Cat).
- **Create kind (v1/v2), hour of day and weekday.**

The data has no socials columns (Twitter, website, Telegram, description), so I couldn't test them.

### The playbook
| Sign | Points | Share of buys | Share of skipped coins |
|---|---|---|---|
| Coin under 10 s old | 2 | 74% | 21% |
| Creator whose coins it bought before (1+) | 2 | 69% | 20% |
| Creator it has bought 20+ times | 1 | 29% | 4% |
| Coin under 5 s old | 1 | 52% | 9% |
| 2+ SOL bought in the last 5 s | 1 | 84% | 12% |
| 5+ SOL bought in the last 5 s | 1 | 73% | 8% |
| Curve 10%+ along | 1 | 89% | 24% |
| Last trade within 2 s | 1 | 92% | 40% |
| Previous buy landed 0–1 blocks before (bot signal, includes same block) | 1 | 40% | 10% |
| Not mayhem mode | 1 | 100% | 74% |

**Thresholds:** a coin judged alone counts as a buy at a score of 8+ out of 12. For one pick per moment, the playbook takes the top-scoring coin if it scores 4+, and ties go to the higher tape_sol_in_5s.

**Validation:**

| | F1 | Precision | Recall |
|---|---|---|---|
| Each coin alone | 0.642 | 0.62 | 0.67 |
| One pick per moment | 0.745 | 0.75 | 0.74 |

The simple learner's checklist (the bar) scored 0.618 and 0.726. The held-out score has been submitted, but I haven't seen it.

### Left unexplained and caveats
- **Younger by design.** Skipped coins tend to be older, so the age signs partly reflect how the skipped coins were sampled. Even so, among young, busy coins the playbook still favours its repeat creators and the bigger inflow.
- **Ties between hot launches.** About 27% of moments still go to a skipped coin, usually another young, busy launch from a creator it had bought from less often. XGBoost picks right in about 36% of those moments, so the remaining gap is small.
- **Bot-only signs.** "Previous buy 0–1 blocks before" and "last trade within 2 s" depend on seeing the same or the previous block, which only a bot can do.
- **Repeat creators come from this wallet's own history.** "Creator whose coins it bought before" is counted within the collected window only, so it will under-count for creators that are new to the data.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_5s (1 point) | 2+ SOL bought in the last 5 s | 0.4261 | 0.8381 | 4.6744 | 0.4125 | 0.8383 |
| very_hot_5s (1 point) | 5+ SOL bought in the last 5 s | 0.5229 | 0.7133 | 5.7359 | 0.4983 | 0.7306 |
| curve_10 (1 point) | curve 10%+ along | 0.289 | 0.8894 | 3.1705 | 0.2751 | 0.8869 |
| young (2 points) | coin under 10 s old | 0.2681 | 0.7417 | 2.9406 | 0.2663 | 0.7378 |
| very_young (1 point) | coin under 5 s old | 0.3682 | 0.515 | 4.0386 | 0.3628 | 0.5085 |
| known_creator (2 points) | creator whose coins it bought before | 0.2901 | 0.6145 | 3.1822 | 0.2647 | 0.6873 |
| regular_creator (1 point) | creator whose coins it bought 20+ times | 0.4447 | 0.2954 | 4.8784 | 0.432 | 0.2823 |
| not_mayhem (1 point) | not mayhem mode | 0.1195 | 1.0 | 1.3111 | 0.1198 | 0.9998 |
| active_now (1 point) | last trade within 2 s | 0.1933 | 0.9155 | 2.1208 | 0.1912 | 0.9187 |
| right_behind (1 point) | previous buy landed 0-1 blocks before | 0.2959 | 0.3602 | 3.2461 | 0.2857 | 0.4045 |
| **a score of 8 or more** | | **0.6148** | **0.6517** | 6.7438 | 0.5658 | 0.6844 |
| **one pick per moment** | the top score of the moment, if 4 or more, ties to the higher tape_sol_in_5s | **0.7368** | **0.7362** | 8.0822 | 0.7346 | 0.7331 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3483**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9687, picks the bought coin 0.8144 of the time.

## Exact rules

Feature `neg_age`: 

```python
def feature(row):
    a=row.get('coin_age_s')
    return None if a is None else -a
```

Feature `creator_repeat_score`: 

```python
def feature(row):
    v=row.get('creator_coins_bought_before') or 0
    return math.log1p(v)
```

Rule `hot_5s`: 2+ SOL bought in the last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=2
```

Rule `very_hot_5s`: 5+ SOL bought in the last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=5
```

Rule `curve_10`: curve 10%+ along

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.1
```

Rule `young`: coin under 10 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<10
```

Rule `very_young`: coin under 5 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<5
```

Rule `known_creator`: creator whose coins it bought before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `regular_creator`: creator whose coins it bought 20+ times

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=20
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `active_now`: last trade within 2 s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=2
```

Rule `right_behind`: previous buy landed 0-1 blocks before

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=1
```

