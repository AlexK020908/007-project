# Playbook: 3vun

Made by: agent, without offchain columns. 23 turns, $1.15.

## What the agent found

### In one sentence
Wallet 3vun doesn't copy anyone. It buys pump.fun coins that are already working: still on the bonding curve, a market cap of about 45–250 SOL, 15 or more holders, 2–20 SOL of steady buying in the last 30 seconds. It never buys mayhem-mode coins, and it keeps coming back to creators it has bought from before.

### The coins it buys
- **Mid-curve, not yet graduated:** 72% of its buys are still on the curve with a market cap of 45–250 SOL, against 13% of the coins it skipped. Overall, 77% of buys are above 45 SOL against 20% of skipped coins, and 79% are past 26% of the curve against 20%. Among coins that are already active, it turns away graduated coins (5% of buys vs 39% of skipped) and market caps above 250 SOL (6% vs 34%). The sweet spot is 45–65% of the curve.
- **Never mayhem mode:** 0% of buys vs 27% of skipped coins.
- **Has a crowd:** 82% of buys have 15 or more holders vs 20% of skipped coins (median 55 holders vs 2). 87% of buys have 10 or more.
- **Bots are waiting on it:** 77% of buys have 5 or more wallets with failed transactions vs 29%.
- **Creators it already knows:** 40% of buys come from a creator whose coins it bought before, vs 13% of skipped coins. 18% come from a creator it bought 5 or more times, vs 4%.
- **Launch:** buys more often have launch snipers (76% vs 44%) and a dev buy above 0.6 SOL (77% vs 47%).
- **Launch tool (weak):** meta.uxento.io is 13% of buys vs 5% of skipped coins; j7tracker is 20% vs 15%; pump.fun's own ipfs.io is 54% vs 66%. As a playbook sign it did not help on validation.
- **Known wallets already in (weak):** 22% of buys vs 6%. It did not help on validation either.

### Who it copies
Nobody. On the leaders check, it followed only 416 of about 30.5 million big buys (0.5 SOL or more), spread over 748 different wallets. No wallet was followed more than 9 times. The top one, omegoMAe…, was followed 9 times out of 103,220 big buys. The rate does not rise with size: lift is 1.22 for 0.5–1 SOL buys and 0.58 for 5+ SOL buys.

57% of its buys land within 10 blocks of the previous trade. That is because it buys busy coins, not because it trails a leader. There is no same-block copy pattern, and no rule in the playbook depends on same-block trades.

### When it buys
- **Age:** 47% of buys are on coins older than about 4.5 minutes, vs 23% of skipped coins. 70% are older than 2 minutes, vs 44%.
- **Recent activity:** 71% of buys had a buy in the last 5 seconds, vs 30%. 62% had 2–20 SOL of buying in the last 30 seconds, vs 16%. Moderate flow beats a frenzy of 20+ SOL.
- **Price movement:** the price moved in the last 30 seconds (58% of buys were up more than 0.4%), while flat coins are avoided. Coins already 18–40% off their high are slightly preferred.

### What it avoids
- Mayhem-mode coins.
- Fresh launches with 1 or 2 holders or a market cap under 30 SOL.
- Graduated (PumpSwap) or very large coins.
- Close copies of a name that already took off: a vamp similarity of 0.96 or more is 11% of buys vs 30% of skipped coins, among active coins.
- Coins that have gone quiet.

### Traits that don't matter
These made little or no difference: name and ticker length, metas and same-ticker trends, how many coins the creator launched or how many took off, cashback, hour of day and weekday. The quote token gives only a small lift, and no Twitter, website or telegram columns were available to check. In the five name examples I looked at, it bought both themed copies (Callout Pad, Nascat, Grok Bot) and an exact repeat of a coin that had already taken off (insane), so there was no clear lean toward originals.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| On the curve, market cap 45–250 SOL | 3 | 72% | 13% |
| Not mayhem mode | 2 | 100% | 73% |
| 15 or more holders | 1 | 82% | 20% |
| Coin is 2 minutes old or more | 1 | 70% | 44% |
| 2–20 SOL bought in the last 30 seconds | 1 | 62% | 16% |
| 5 or more wallets with failed transactions | 1 | 77% | 29% |
| It bought this creator's coins before | 1 | 40% | 13% |
| It bought 5 or more of this creator's coins before | 1 | 18% | 4% |
| No near-copy (similarity under 0.95) of a coin that took off | 1 | 86% | 72% |

**Thresholds:** a coin judged alone counts as a buy at 9 points or more (out of 12). For one pick per moment, the playbook takes the top-scoring coin if it has 5 points or more; ties go to the coin with more holders.

**Validation:** each coin alone, F1 0.649 (precision 0.59, recall 0.72). One pick per moment, F1 0.699. The simple-learner baseline was 0.603 and 0.640. The final playbook has been submitted; its held-out score is not shown here.

### Left unexplained and caveats
- In 501 moments the playbook picked a skipped coin, and XGBoost picked the bought coin in 43% of those. These misses cluster in periods when the wallet is buying small (median buy around 0.01 SOL) and often (about 320 buys a day). In that mode it seems to pick among several similar active coins with no rule I could find.
- Bought coins are older and busier than the skipped ones, so part of the "active coin" signal comes from how the skipped coins were sampled.
- Social links weren't available to test.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| sweet_curve (3 points) | still on the bonding curve, market cap 45-250 SOL | 0.355 | 0.6982 | 3.9053 | 0.3479 | 0.7338 |
| not_mayhem (2 points) | not a mayhem-mode coin | 0.1195 | 1.0 | 1.3148 | 0.1212 | 1.0 |
| holders15 (1 point) | 15+ holders | 0.2982 | 0.8007 | 3.2803 | 0.2951 | 0.8195 |
| age2m (1 point) | coin is 2+ minutes old | 0.1414 | 0.6822 | 1.5553 | 0.1362 | 0.6754 |
| flow30 (1 point) | 2-20 SOL bought in last 30s | 0.2835 | 0.6516 | 3.118 | 0.2818 | 0.6317 |
| waiters (1 point) | 5+ wallets with failed txs | 0.2386 | 0.7855 | 2.6248 | 0.2216 | 0.7707 |
| creator_repeat (1 point) | wallet bought this creator's coins before | 0.2203 | 0.3462 | 2.423 | 0.2655 | 0.4415 |
| creator_favorite (1 point) | wallet bought 5+ of this creator's coins before | 0.3442 | 0.1615 | 3.786 | 0.4022 | 0.2123 |
| not_vamp (1 point) | no near-identical name that already took off | 0.1022 | 0.8204 | 1.1242 | 0.1062 | 0.8644 |
| **a score of 9 or more** | | **0.5318** | **0.6204** | 5.8498 | 0.5353 | 0.6549 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher holders | **0.6197** | **0.6116** | 6.8172 | 0.6335 | 0.6328 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3796**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9516, picks the bought coin 0.7309 of the time.

## Exact rules

Rule `sweet_curve`: still on the bonding curve, market cap 45-250 SOL

```python
def rule(row):
    m=row.get('tape_mcap_sol')
    return (not row.get('tape_on_amm')) and m is not None and 45<=m<250
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `holders15`: 15+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=15
```

Rule `age2m`: coin is 2+ minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=120
```

Rule `flow30`: 2-20 SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and 2<=v<20
```

Rule `waiters`: 5+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=5
```

Rule `creator_repeat`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_favorite`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=5
```

Rule `not_vamp`: no near-identical name that already took off

```python
def rule(row):
    v=row.get('vamp_best_similarity')
    return v is not None and v<0.95
```

