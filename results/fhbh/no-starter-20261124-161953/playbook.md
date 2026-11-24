# Playbook: fhbh

Made by: no-starter. 18 turns, $0.84.

## What the agent found

### In one sentence
Wallet fhbh is a copy bot. It buys new pump.fun coins priced in a token other than SOL, usually a few seconds after launch, in the same block right behind a buy of about 1–1.5 SOL by someone else. It reacts to any big buy of that kind, not to a fixed list of wallets.

### The coins it buys
- **Priced in a token other than SOL** (pumpCm…, SPCX…, Xsc9…, XsDo… and others): 95% of its buys vs 15% of skipped coins. On the curve, the wallet follows big buys 14× more often on these coins than on all coins. It follows big buys on SOL-priced curves at a lift of only 0.09.
- **Never mayhem mode:** 0% of its buys vs 30% of skipped coins. Even among non-SOL coins it never buys mayhem (0% vs 6.9%).
- **Very young coins:** 68% of its buys are 9 s old or younger, vs 22% of skipped coins. 51% of buys are 3 s old or younger, vs 7%.
- **Larger creator buy at launch:** 2+ SOL in 67% of its buys vs 21% of skipped coins. Under 0.07 SOL in 4% vs 27%. This is mostly the "younger and busier" effect: it didn't help as a playbook sign.
- **Links a specific tweet:** 85% of its buys vs 38% of skipped coins. No Twitter link: 8% vs 44%. Among non-SOL coins the gap shrinks to 85% vs 66%.
- **Made with a third-party launch tool:**
  - j7tracker: 43% of its buys vs 16% of skipped coins.
  - uxento: 9% vs 3.6%.
  - rapidlaunch: 6.4% vs 0.9%.
  - pump.fun's own site (ipfs.io): 26% vs 65%.
  
  Most of this comes along with the non-SOL pricing.
- **Launch snipers present:** 73% of its buys had at least one sniper, vs 38% of skipped coins.
- **A known wallet already in:** 17% of its buys vs 2.4% of skipped coins.
- **No description:** 76% of its buys vs 52% of skipped coins.
- **Creator:** 43% of its buys come from creators with 577+ earlier coins, vs 24% of skipped coins. Creators with 42+ earlier coins that hit 5×: 42% vs 15%. These are serial launchers, but the sign was weak once pricing was accounted for.

### Who it copies
- **It copies.**
  - In 98% of its buys, the previous buy landed 0–4 blocks earlier (19% of skipped coins).
  - 76% of its buys come right after a buy of 0.5+ SOL (20% of skipped coins).
  - 76% of its buys have another buy in the same block just ahead of it (3.6% of skipped coins).
  - In the 2 s before a buy, the biggest buy has a median size of 1.48 SOL (0.10 SOL for skipped coins).
- **How far behind:** on average 0.29 blocks after the leader's buy. 71% of the time it is in the same block, on average about 190 places later. That is bot speed, not human speed.
- **It reacts to any big buy, not a fixed list.**
  - Its overall follow rate on big buys is 0.18%, about flat by size: 0.5–1 SOL 0.16%, 1–2 SOL 0.23%, 2–5 SOL 0.16%, 5+ SOL 0.10%.
  - It followed 7,982 different wallets at least once.
  - What really matters is where the buy happens: 2.6% on non-SOL curves vs 0.02% on SOL curves.
- **Most-followed leaders** are mostly the busiest buyers in that market:

| Wallet | Name | Times followed | Follow rate | Lift |
|---|---|---|---|---|
| 9qz7cWBq… | "9qz7" | 197 | 1.9% | 10.7 |
| CyaE1Vxv… | "cented" | 68 | 4.9% | 27 |
| BuekUk3Y… | – | 65 | 3.9% | 21.6 |
| ardinRsN… | "truno" | 53 | 6.2% | 35 |
| 4vw54Bmo… | "decu" | 51 | 5.5% | 30 |

  Repeats show anyway: in 52% of its buys the biggest recent buyer is a wallet it had followed before (1.2% of skipped coins).

### When it buys
- In the first seconds of a non-SOL coin's life: median age 3 s, vs 21 s for skipped coins.
- Right behind a 0.5–2 SOL buy, in the same block or one block later.
- The coin is already moving:
  - Market cap is above 37 SOL in 70% of its buys (20% of skipped coins).
  - Curve progress is above 0.13 in 84% of its buys (19% of skipped coins).
  - At least 2.6 SOL was bought in the last 5 s in 78% of its buys (10% of skipped coins).

### What it avoids
- SOL-priced coins: 85% of skipped coins vs 5% of its buys.
- Mayhem-mode coins.
- Coins quiet in the last 5 s: 58% of skipped coins had no buys then, vs 0.1% of its buys.
- Older, busy coins with lots of selling: these are where the playbook's wrong picks come from (median 15 sells in the last 30 s, vs 1 for its right picks).

### Traits that don't matter
- Name and ticker length, name themes and metas.
- Copies of coins already taking off (vamps): 31% of its buys had a rising look-alike vs 30% of skipped coins.
- Telegram and website links.
- How many coins the creator launched recently, failed transactions from bots waiting on the coin, and whether it had bought from the tweet's author before (weak).
- The names it buys are news- and tweet-driven, often one of many copies of the same ticker (for example, 12 "No Risk No Rari" before its buy). It shows no theme of its own.

### The playbook
| Sign | Points | Its buys | Skipped coins |
|---|---|---|---|
| Priced in a token other than SOL | 3 | 95% | 15% |
| Last buy before it was 0–2 blocks ago | 2 | 96% | 13% |
| A buy of 0.3+ SOL in the same block just ahead (bot-only, same-block signal) | 3 | 72% | 1.0% |
| A buy of 0.5+ SOL exactly one block before (the version a person could act on) | 2 | 16% | 0.8% |
| Biggest buyer in the last 2 s is a wallet it followed before | 1 | 52% | 1.2% |
| Coin is 3 s old or younger | 1 | 51% | 7% |
| A known wallet already bought | 1 | 17% | 2.4% |

- **Thresholds:** a coin judged alone counts as a buy at 6 points or more. For one pick per moment, the playbook takes the top-scoring coin if it has at least 1 point; ties go to the coin with more buyers in the last 30 s.
- **Validation scores:**
  - Each coin alone: precision 0.913, recall 0.949, F1 0.931.
  - One pick per moment: F1 0.986.
  - On the rows explored the scores were 0.916 and 0.974.
- This version was submitted as final.

### Left unexplained and caveats
- The same-block sign carries much of the accuracy. Without it, each-coin F1 drops to 0.88 and one-pick F1 to 0.96. A person couldn't see those trades in time, so a human version would rely on the one-block-late and "last buy within 2 blocks" signs.
- About 2.5% of moments still go to the wrong coin. Those are usually older, busy coins that also had a recent buy. The buys it misses came after smaller leaders (median 0.74 SOL vs 1.5 SOL) or 1–2 blocks behind.
- XGBoost still catches about 80% of those misses, so some fine detail about trade size and timing is not captured.
- Skipped coins tend to be older, so the "young coin" sign partly just measures age.
- The "followed before" counts are computed on training time, so they may overstate how well that sign holds up later.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| non_sol_quote (3 points) | Priced in a token other than SOL | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| prev_buy_close (2 points) | Last buy before was 0-2 blocks before | 0.4372 | 0.9661 | 4.7267 | 0.4284 | 0.967 |
| same_block_buy (3 points) | A buy of 0.3+ SOL landed in the same block just ahead (bot-only signal) | 0.8856 | 0.7361 | 9.5747 | 0.888 | 0.7275 |
| next_block_big (2 points) | A buy of 0.5+ SOL landed exactly one block before (copy one block late) | 0.6557 | 0.1749 | 7.0895 | 0.6907 | 0.1641 |
| followed_wallet (1 point) | Biggest recent buyer is a wallet it followed before | 0.8468 | 0.5678 | 9.1549 | 0.8129 | 0.5237 |
| very_young (1 point) | Coin is 3 s old or younger | 0.433 | 0.5033 | 4.6814 | 0.4232 | 0.5127 |
| known_buyer (1 point) | A known wallet already bought | 0.4025 | 0.1781 | 4.3513 | 0.412 | 0.1661 |
| **a score of 6 or more** | | **0.9048** | **0.9344** | 9.7818 | 0.9096 | 0.9296 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_buyers_30s | **0.9776** | **0.9776** | 10.5693 | 0.977 | 0.9772 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0656**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Rule `non_sol_quote`: Priced in a token other than SOL

```python
def rule(row):
    return row.get('coin_quote') not in (None,'SOL')
```

Rule `prev_buy_close`: Last buy before was 0-2 blocks before

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=2
```

Rule `same_block_buy`: A buy of 0.3+ SOL landed in the same block just ahead (bot-only signal)

```python
def rule(row):
    return (row.get('lead_same_block_buys') or 0)>=1 and (row.get('lead_same_block_sol') or 0)>=0.3
```

Rule `next_block_big`: A buy of 0.5+ SOL landed exactly one block before (copy one block late)

```python
def rule(row):
    return row.get('lead_big_slots_before')==1 and (row.get('lead_big_sol') or 0)>=0.5
```

Rule `followed_wallet`: Biggest recent buyer is a wallet it followed before

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0)>=1
```

Rule `very_young`: Coin is 3 s old or younger

```python
def rule(row):
    return (row.get('coin_age_s') or 0)<=3
```

Rule `known_buyer`: A known wallet already bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1
```

