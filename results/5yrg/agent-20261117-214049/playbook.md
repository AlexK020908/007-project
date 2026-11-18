# Playbook: 5yrg

Made by: agent. 24 turns, $1.20.

## What the agent found

### In one sentence
Wallet 5yrg doesn't buy fresh launches. It buys the coin of the moment that has already proven itself: it has been trading for 5 minutes or more, has dozens to hundreds of holders and a market cap of roughly 70 SOL or more, and people are buying and selling it right now. It does not copy any fixed set of wallets.

### The coins it buys
- **Many holders:** 25 or more holders in 84% of its buys vs 25% of skipped coins. 100 or more in 59% vs 13%. The middle buy has 145 holders; the middle skipped coin has 4.
- **Already worth something:** market cap above 69 SOL in 69% of buys vs 21% of skipped. Price 30 s earlier was at least 4e-8 SOL (about 40 SOL market cap) in 87% vs 30%. Bonding curve more than 56% full in 64% vs 21%. Already moved to PumpSwap in 36% vs 15%.
- **Older:** trading for 280 s or more in 80% vs 41%. Older than 800 s in 53% vs 22%.
- **Busy tape:** at least 1.7 SOL sold in the last 30 s in 69% vs 21%. Some buying in the last 5 s in 70% vs 26%. Last trade within 1 s in 62% vs 25%.
- **Many failed transactions from other wallets (bots waiting on it):** 541 or more failed transactions in 49% vs 18%. Only 8% of buys have none, vs 41% of skipped.
- **Never mayhem mode:** 0% of buys vs 22% of skipped.
- **Creator has a track record:** an earlier coin from the creator reached 5× in 68% vs 46%. The wallet bought this creator's coins before in 25% vs 10%.
- **Launch tool:** third-party tools are favoured. metadata.j7tracker.io 25% vs 15%, meta.uxento.io 9% vs 5%. pump.fun's own site (ipfs.io) 49% vs 66%.
- **Twitter link:** a link to a specific tweet in 60% vs 39%. No link at all in 18% vs 40%.
- **Launch snipers:** 4 or more in 27% vs 15%. But avoids launches where 40 SOL or more went in within the first second: 95% of buys stay under that vs 89% of skipped.
- **A known wallet already bought:** 27% vs 7%. The names include 9qz7, cented and truno.
- **Original rather than copy:** it buys the leading coin of a name wave, not the late near-copies. Name similarity to a coin already taking off is 0.93 or more in 13% of buys vs 25% of skipped. Examples it bought include "password reset", "MaggieCoin", "blind ape" and "catonboard".

### Who it copies
It doesn't copytrade.
- There were 35.9M big buys (0.5 SOL or more) by other wallets in the training window. It followed 740 of them, spread across 967 different wallets.
- No wallet stands out by volume. The top leader, ARu4n5…, was followed 16 times out of 518k buys, a lift of 1.5. The high lifts elsewhere (2UtpXJ… 10 of 105 buys, 7cE28k… 6 of 125) are a handful of events each.
- Follow rate barely rises with buy size: lift 0.93 for 0.5–1 SOL, 1.0 for 1–2, 0.98 for 2–5, and 2.05 only at 5 SOL or more.
- When a buy lands in the same block ahead of it (about 40% of these follows), it is about 300 places behind. That is ordinary congestion on busy coins, not a copy bot.
- 60% of its buys come within 8 blocks of the previous buy on that coin, vs 22% of skipped coins. This only reflects how busy the coins it picks are.
- The followed counts (lead_*_wallet_followed) are 1 or more in only about 5% of buys.

### When it buys
- **Rising or dipping:** in coins with 25 or more holders, it buys after a 7–68% pullback from the high (75% of buys vs 42% of skipped). Up more than 4% in the last 30 s: 38% vs 20%. Down more than 2%: 33% vs 22%.
- **While money is flowing:** 3.9 SOL or more bought in the last 30 s in 61% vs 16%.
- **Sweet spot for size:** market cap 140–917 SOL is its best range (40% of eligible coins bought).
- Hour of day makes no difference.

### What it avoids
- Mayhem-mode coins (it never bought one).
- Brand-new coins: age under 65 s in only 5% of buys vs 27% of skipped.
- Coins with 0–1 holders: 2% vs 29%.
- Coins quoted in USDC (EPjF…): 0.2% vs 2.8%.
- Heavily bundled launches: 40 SOL or more in the first second.
- Near-copies of a coin that is already taking off.

### Traits that don't matter
Name and ticker length, description, website, telegram, metas (meta_similar_* is only mildly higher), the creator's share of supply, how many coins the creator launched in the last 24 h, and hour of the day.

### The playbook
Ten signs, 1 point each:
1. 25 or more holders — 84% of buys vs 25% of skipped.
2. At least 1.7 SOL sold in the last 30 s — 69% vs 21%.
3. Trading for 280 s or more — 80% vs 41%.
4. Some SOL bought in the last 5 s — 70% vs 26%.
5. The creator had an earlier coin reach 5× — 68% vs 46%.
6. Price 30 s ago at least 4e-8 SOL (about 40 SOL market cap) — 87% vs 30%.
7. Name not close to a coin already taking off (similarity under 0.68) — 65% vs 51%.
8. Top holder owns 2.8% or more — 92% vs 51%.
9. Creator held under 8.6% a minute ago — 96% vs 89%.
10. Under 40 SOL bought in the first second — 95% vs 89%.

**Thresholds:** a coin judged alone counts as a buy at 8 points or more. For one pick per moment, the top-scoring coin is taken if it scores 7 or more, and ties go to the larger market cap. No sign depends on same-block trades.

**Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.41 | 0.61 | 0.49 |
| One pick per moment | 0.66 | 0.57 | 0.61 |

The simple single-column checklist scored 0.43 and 0.58, so this beats it by about 0.10 in total. It has been submitted as final.

### Left unexplained and caveats
- **Weak or unstable signs:** dropping the "not a copy" sign raised validation each-alone F1 to 0.53 but lowered one-pick to 0.60. Several thresholds (1.7 SOL sold, 280 s, 2.8% top holder, 8.6% creator share) are the simple learner's cut points rather than round numbers. Rounding them scored almost the same (0.48 and 0.61).
- **Ideas that didn't help:** a third-party launch tool, a known wallet having bought, a stronger 100-holder sign, a longer 15-minute age sign, and the failed-transaction count all failed to improve validation, even though they separate buys from skips on their own.
- **Remaining misses:** wrong picks tend to be younger (about 500 s vs 1,070 s) and have fewer holders (104 vs 230) than right picks. Missed buys are quiet coins with little trading in the last 30 s, which a momentum-based checklist can't catch.
- **Not a pure copier, but…:** the wallet does favour coins where 9qz7, cented or truno already bought, so it may be watching some of the same signals they use.
- **Small validation set:** it has only about 100 moments, so differences of ±0.02 F1 are noise.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders25 (1 point) | 25+ holders | 0.2565 | 0.7841 | 2.8216 | 0.2495 | 0.8228 |
| sold30 (1 point) | 1.7+ SOL sold in last 30s | 0.2592 | 0.7216 | 2.851 | 0.2498 | 0.6908 |
| age280 (1 point) | trading 280s+ | 0.1515 | 0.6562 | 1.6662 | 0.163 | 0.7939 |
| buying5s (1 point) | SOL bought in last 5s | 0.2086 | 0.6903 | 2.2944 | 0.2088 | 0.6962 |
| creator5x (1 point) | creator had an earlier 5x coin | 0.1194 | 0.5597 | 1.3133 | 0.1248 | 0.6492 |
| price30 (1 point) | price 30s ago 4e-8+ | 0.2315 | 0.7898 | 2.5462 | 0.2201 | 0.8608 |
| novamp (1 point) | vamp sim < 0.68 | 0.1033 | 0.5824 | 1.1366 | 0.1094 | 0.6293 |
| top1 (1 point) | top holder 2.8%+ | 0.1536 | 0.9034 | 1.6899 | 0.1525 | 0.9114 |
| creatorlow (1 point) | creator share 60s ago < 8.6% | 0.094 | 0.9517 | 1.0342 | 0.0976 | 0.9638 |
| cleanlaunch (1 point) | under 40 SOL bought in first second | 0.0947 | 0.9574 | 1.0419 | 0.0961 | 0.9476 |
| **a score of 8 or more** | | **0.4612** | **0.5909** | 5.0732 | 0.4783 | 0.698 |
| **one pick per moment** | the top score of the moment, if 7 or more, ties to the higher tape_mcap_sol | **0.6417** | **0.5852** | 7.0592 | 0.6705 | 0.6257 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4091**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Rule `holders25`: 25+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=25
```

Rule `sold30`: 1.7+ SOL sold in last 30s

```python
def rule(row):
    v=row.get('tape_sol_out_30s')
    return v is not None and v>=1.7
```

Rule `age280`: trading 280s+

```python
def rule(row):
    v=row.get('tape_secs_since_first_trade')
    return v is not None and v>=280
```

Rule `buying5s`: SOL bought in last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=0.0099
```

Rule `creator5x`: creator had an earlier 5x coin

```python
def rule(row):
    v=row.get('creator_prior_hit_5x')
    return v is not None and v>=1
```

Rule `price30`: price 30s ago 4e-8+

```python
def rule(row):
    v=row.get('tape_price_30s_ago_sol')
    return v is not None and v>=4e-08
```

Rule `novamp`: vamp sim < 0.68

```python
def rule(row):
    v=row.get('vamp_best_similarity')
    return v is not None and v<0.68
```

Rule `top1`: top holder 2.8%+

```python
def rule(row):
    v=row.get('holders_top1_share')
    return v is not None and v>=0.028
```

Rule `creatorlow`: creator share 60s ago < 8.6%

```python
def rule(row):
    v=row.get('holders_creator_share_60s_ago')
    return v is not None and v<0.086
```

Rule `cleanlaunch`: under 40 SOL bought in first second

```python
def rule(row):
    v=row.get('launch_sol_in_1s')
    return v is not None and v<40
```

