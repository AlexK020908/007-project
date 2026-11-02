# Playbook: 9qz7

Made by: agent, without copytrading columns. 21 turns, $0.79.

## What the agent found

### In one sentence
Wallet 9qz7 is a bot that snipes launches. About three quarters of its buys (75% of its 3,086 buys vs 21% of skipped coins) land on non-mayhem coins under 8 seconds old, mostly within 1 second of launch. They usually come from third-party launch tools with a tweet link and a creator who bought big at launch, and it buys in the same second as another trade. The rest of its buys follow fresh large buying into older coins with a tweet link that are well along the curve.

### The coins it buys
- **Never mayhem mode:** 0.2% of its buys vs 34% of skipped coins. This is the cleanest filter in the data.
- **Linked to a specific tweet:** 77% of its buys vs 39% of skipped coins. Coins with no Twitter link are 9% of its buys vs 47% of skipped. Profile links are neutral (13% vs 13%).
- **Third-party launch tools:** J7 Tracker (metadata.j7tracker.io) is 40% of its buys vs 17% of skipped coins, and uxento is 14% vs 4%. Rapidlaunch and extraction.live are small but bought at about 22%. pump.fun's own site (ipfs.io) is only 29% of its buys vs 64% of skipped. The same pattern holds when you compare only coins under 2 seconds old.
- **Creator bought big at launch:** a creator buy of 2 SOL or more is in 61% of its buys vs 21% of skipped coins. Creator buys under 0.5 SOL are 15% vs 54%.
- **Snipers in the launch block:** at least one sniper in 75% of its buys vs 34% of skipped coins. 1 to 4 snipers is the sweet spot, bought at 17–24%.
- **Lots of SOL in the first second:** over 5 SOL in 60% of its buys vs 21% of skipped coins.
- **Busy, proven creators:** creators whose earlier coins filled their curve 15+ times are 31% of its buys vs 14% of skipped. Creators with no completed coin are 31% vs 55%. Creators with 575+ earlier launches are 36% vs 24%.
- **Priced in another token:** a slight lean (25% of its buys vs 16% of skipped). It favours pump-token, SPCX and xStock quotes and avoids USDC (0.2% vs 2%).
- **Name themes:** none it chases. Its buys run from cat and ape memes to pump.fun tool coins. Coins with many recent copies by name are slightly less likely to be bought: a ticker with 16+ copies in 6 hours is 16% of its buys vs 23% of skipped. It neither buys vamps on purpose nor avoids them.

### Who it copies
- **Almost every buy lands right behind another trade.** In 96% of its buys the coin's last trade was in the same second (vs 19% of skipped coins).
- **How far behind:** on average 0.24 slots after the other wallet's buy, and 76% of the time in the same block, about 150 places behind it. This is how a bot trades: a person couldn't see those trades in time.
- **It mostly reacts to any big buy on the curve rather than a short list:**
  - Its follow rate for all buys of 0.5 SOL or more is 0.32%. It rises with size: 0.16% for 0.5–1 SOL, 0.47% for 1–2, 0.49% for 2–5, and 0.62% for 5+ SOL.
  - It almost never follows buys on PumpSwap (0.01%).
  - It followed 2,468 different wallets at least once.
- **A few wallets it follows far more often (all on brand-new coins):**
  - 62qEWURT… — 42 of 95 big buys (44%)
  - 6ejT3iUN… — 48 of 116 (41%)
  - 9gnJFS3L… — 37 of 99 (37%)
  - HrDLkiLC… — 49 of 204 (24%)
  - 2MJQCrvZ… — 55 of 231 (24%)
  - decu (4vw54Bm…) — 54 of 356 (15%)
  - 3h65MmPZ… — 57 of 419 (14%)
  - cented (CyaE1Vx…) — 47 of 622 (8%)
  
  Together these explain only a few hundred buys, and these wallets launched the coin in only 3% of its buys. They look like fellow early buyers on the same launches, not a list it copies.
- The lead_* columns were not in this dataset, so its history with each lead wallet couldn't be measured.

### When it buys
- **Age:** 75% of its buys are on coins under 8 seconds old (vs 21% of skipped coins), and 68% are at 0–1 seconds, essentially the launch block.
- **Curve and market cap:** curve progress of at least 13% in 74% of its buys vs 20% of skipped coins, and market cap of at least 38 SOL in 62% vs 21%. In other words, the creator's and snipers' buys have already pushed it up.
- **Buying in the last few seconds:** at least 2 SOL bought in the last 5 seconds in 79% of its buys vs 11% of skipped coins. Coins with nothing bought in that window are 0.06% of its buys vs 53% of skipped.
- **Older coins (16% of its buys are over 28 seconds old):** these almost always have a tweet link (90%), curve progress of 10% or more (99%), and at least 1 SOL bought in the last 5 seconds (97%). Most were rising over the last 30 seconds.

### What it avoids
- Mayhem coins.
- Quiet coins: no trade in the last 3 seconds (0.03% of its buys vs 51% of skipped coins).
- Coins with no Twitter link.
- Small creator buys at launch.
- pump.fun-site launches with no socials.
- USDC-priced coins.
- Anything already graduated to PumpSwap.

### Traits that don't matter
Name and ticker length, telegram (99% empty in both), website, description length (a mild lean towards none), metas (meta_similar), vamps (vamp_rising_similar), and creator launch counts in the last 24 hours all made little or no difference.

### The playbook
All three rules depend on a trade in the same second, which in practice means acting on same-block trades, as a bot does.
1. **Launch-block snipe:** the coin is at most 2 seconds old, not mayhem, has at least 0.5 SOL bought, and has a trade this second. Precision 88%, recall 60%.
2. **Momentum on an older coin:** the coin is at least 30 seconds old, has a tweet link or a third-party launch tool, is not mayhem, has curve progress of at least 10%, at least 1 SOL bought in the last 5 seconds, and a trade this second. Precision 79%, recall 13%.
3. **Following big buys on a young coin:** the coin is 3–29 seconds old, has a tweet link and a third-party launch tool, is not mayhem, the average buy in the last 5 seconds is at least 1 SOL, and there is a trade this second. Precision 47%, recall 4%.

**Whole playbook (submitted as final): precision 82%, recall 77%,** with 23% of buys unexplained.

### Left unexplained and caveats
- **Most of the unexplained buys are coins 3–29 seconds old.** Several equally active coins exist at those moments, so the training data can't tell why it picked one over another.
- **The age effect is partly built in.** Skipped coins are sampled older than bought ones. The launch tool, tweet, mayhem and creator-buy effects still hold when comparing only coins under 2 seconds old: there J7 coins are bought 72% of the time, uxento 84%, and pump.fun-site coins 44%.
- **XGBoost gets AUC 0.997.** Most of that comes from the time since the last trade, mayhem and coin age, so most of what can be predicted is timing.
- **The rules can't be followed by hand in time.** Matching it needs a bot that sees other wallets' buys in the launch block.
- **Held-out risk:** the rule for young coins is weak and may not hold up. The two main rules use round, structural thresholds and should be steadier.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| launch_block_snipe | Coin at most 2 s old, not mayhem, at least 0.5 SOL already bought, and a trade in this same second (it buys in or right after the launch block) | 0.8727 | 0.5712 | 9.2418 | 0.8808 | 0.5962 |
| older_coin_momentum | Coin 30 s+ old, tweet link or third-party launch tool, not mayhem, curve >=10%, >=1 SOL bought in last 5 s, trade this second | 0.7698 | 0.1438 | 8.1521 | 0.7901 | 0.1342 |
| young_coin_big_buy_follow | Coin 3-29 s old, tweet link, third-party launch tool, not mayhem, average buy in last 5 s >=1 SOL, trade this second | 0.5 | 0.0538 | 5.295 | 0.4674 | 0.0418 |
| **any rule** | | **0.8102** | **0.7688** | 8.58 | 0.8249 | 0.7722 |

Buys no rule explains (held-out): **0.2312**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9963, picks the bought coin 0.9664 of the time.

## Exact rules

Feature `creator_is_top_leader`: 

```python
L = set(["VJSDW6S74YXR4rRR9P4xwhMvLZJQMhrUb8XMFirUsy1","3h65MmPZksoKKyEpEjnWU2Yk2iYT5oZDNitGy5cTaxoE","2MJQCrvZjdRD1n6tym2Wf6zPPynyyGq4RCdfJc6M4nsb","4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9","HrDLkiLCoh8ZX845cYmNPH577Ds8wkLzzwTWJYFjYUTo","6ejT3iUNdR6aCyAKS76Y6NKHaupLZNeYtae9XeQaJNm8","4yFAz7dp5WwuZs3vbWKedbRiUmSFxTVGCdsLAxfEQrG3","CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o","62qEWURTpb8RNqoPCrjaoRcfU4PneigVKbiuGtin2Wb4","CgaA9a1JwAXJyfHuvZ7VW8YfTVRkdiT5mjBBSKcg7Rz5","7NAd2EpYGGeFofpyvgehSXhH5vg6Ry6VRMW2Y6jiqCu1","VTd8fTsCkWTdtxtJvURJemNDuq9RCDh5uBhggUrBU15","2fg5QD1eD7rzNNCsvnhmXFm5hqNgwTTG8p7kQ6f3rx6f","4X4udwekEWrw65ZtdkLyejthe4YSU28crfyFudSfZoCx","97K6nsFhBWDKwQf6heDDhDtsCRC4779LPHSFZkc2zqK4","9gnJFS3LDgG2Hu9rqt5nA6zwadDNGSiwWBjrqjAhna2X","BsvjGudtAhqR5YyiZ129KwQK2tugm6u78XvgULAJpTic"])
def feature(row):
    return row.get("coin_creator") in L
```

Feature `age0`: 

```python
def feature(row):
    a = row.get("coin_age_s")
    return a is not None and a <= 1
```

Feature `avg_buy_5s`: 

```python
def feature(row):
    b=row.get('tape_buys_5s') or 0
    if b<=0: return None
    return (row.get('tape_sol_in_5s') or 0)/b
```

Rule `launch_block_snipe`: Coin at most 2 s old, not mayhem, at least 0.5 SOL already bought, and a trade in this same second (it buys in or right after the launch block)

```python
def rule(row):
    a=row.get('coin_age_s')
    if a is None or a>2: return False
    if str(row.get('coin_mayhem'))=='True': return False
    if (row.get('tape_sol_in') or 0)<0.5: return False
    return row.get('tape_secs_since_last_trade')==0
```

Rule `older_coin_momentum`: Coin 30 s+ old, tweet link or third-party launch tool, not mayhem, curve >=10%, >=1 SOL bought in last 5 s, trade this second

```python
def rule(row):
    a=row.get('coin_age_s')
    if a is None or a<30: return False
    if str(row.get('coin_mayhem'))=='True': return False
    if row.get('info_twitter_kind')!='tweet' and row.get('coin_launch_host') in ('ipfs.io', None, ''): return False
    if (row.get('tape_curve_progress') or 0)<0.1: return False
    if (row.get('tape_sol_in_5s') or 0)<1: return False
    return row.get('tape_secs_since_last_trade')==0
```

Rule `young_coin_big_buy_follow`: Coin 3-29 s old, tweet link, third-party launch tool, not mayhem, average buy in last 5 s >=1 SOL, trade this second

```python
def rule(row):
    a=row.get('coin_age_s')
    if a is None or a<3 or a>=30: return False
    if str(row.get('coin_mayhem'))=='True': return False
    if row.get('info_twitter_kind')!='tweet': return False
    if row.get('coin_launch_host') in ('ipfs.io', None, ''): return False
    b=row.get('tape_buys_5s') or 0
    if b<=0 or (row.get('tape_sol_in_5s') or 0)/b<1: return False
    return row.get('tape_secs_since_last_trade')==0
```

