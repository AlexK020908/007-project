# Playbook: sneakky

Made by: no-starter. 23 turns, $0.91.

## What the agent found

### In one sentence
sneakky doesn't buy fresh launches: it buys coins that have already taken off (market cap about 100–5,000 SOL, usually already graduated to PumpSwap) at the moment they are busy and rising, often after a tracked wallet has bought. It's a momentum buyer, not a copytrader working from a fixed list. These numbers come from 161 buys and 1,610 skipped coins.

### The coins it buys
- **Already a runner:** market cap of at least 100 SOL in 86% of its buys vs 19% of skipped coins (median 419 SOL vs 30 SOL). Curve at least 78% full: 82% vs 19%. It almost never buys coins whose market cap is still near the ~28–32 SOL range that fresh launches trade at (1% of buys vs 27% of skipped). It also passes over the very biggest coins: of runners worth more than 5,800 SOL, only 5% were bought.
- **Graduated to PumpSwap:** 68% of buys vs 17% of skipped. This still holds among runners that are busy and have many waiters: 74% vs 43%.
- **A crowd already in:** 73 or more holders in 88% of buys vs 19% of skipped (median 397 vs 4).
- **Bots waiting on it:** 10 or more wallets with failed transactions on the coin in 88% of buys vs 26% of skipped. Among the busy runners, 10 or fewer such wallets meant only 18% of those coins were bought.
- **Tracked wallets already in:** at least one known wallet bought before it in 46% of buys vs 7% of skipped. The strongest is cented (11% of buys vs 0.6% of skipped; 64% of coins it was in were bought), then decu and 9qz7.
- **Launch tool:** third-party tools are over-represented. j7tracker is 35% of buys vs 19% of skipped, and uxento 9% vs 5%; pump.fun's own site (ipfs.io) is 38% vs 61%. This is mostly because runners often come from these tools, and as a sign it did not hold up on validation.
- **Twitter link:** any link in 84% of buys vs 63% of skipped; a link to a specific tweet in 57% vs 46%. It adds nothing once a coin is a runner, and as a sign it made validation worse.
- **Snipers and dev buy:** 5 or more launch snipers in 30% of buys vs 14% of skipped; a dev buy under 0.1 SOL in 8% vs 27%. These are side effects of the coin being a runner.

### Who it copies
It mostly does not copytrade.
- **Same-block buys:** 28% of its buys land in the same block right behind other buys (vs 3% for skipped coins). That is a bot-style signal a person couldn't see in time.
- **Close behind:** 12% of buys sit within 67 places of the previous buy in the block (vs 0.3% of skipped).
- **How far behind:** the leaders tool finds 203 buys on its part of the data that came right after a big (0.5+ SOL) buy, on average 0.75 blocks behind. A quarter of those were in the same block.
- **Who:** it followed 243 different wallets at least once. Follow rates rise with buy size (lift 0.76 for 0.5–1 SOL buys, 2.7 for 5+ SOL buys). That pattern means it reacts to big buys in general, not to a list.
- **Wallets it may follow:** only two look like real leaders, neither named.
  - 2NxsrGQt…owJ3M: followed 8 times out of 53 big buys (15%), always in the same block, about 10 places behind.
  - 777ADin7…15983: followed 4 times out of 20 (20%), same block, about 7 places behind.
- **As a sign:** buying behind a previously followed wallet covers only 4% of buys. Making it a sign (3 points) did not improve validation, so it is left out of the playbook.

### When it buys
It buys when the coin is busy and rising right now:
- **SOL bought in the last 30 seconds:** at least 5 SOL in 80% of buys vs 14% of skipped (median 34 SOL vs 0.02).
- **Trading in the last 5 seconds:** 7 or more buys in 51% of buys vs 7% of skipped.
- **Price rising:** price up at least 5% over the last 30 seconds in 55% of buys vs 9% of skipped.
- **Last trade:** within the last second in 80% of buys vs 24% of skipped.
- **Big buy just before:** a buy of 1 SOL or more in the 2 seconds before in 41% of buys vs 3% of skipped.
- **Coin age:** older than 22 minutes in 55% of buys vs 22% of skipped. Among runners, age doesn't matter by itself.

### What it avoids
- **Mayhem-mode coins:** none of its buys vs 19% of skipped coins.
- **Fresh, unbought launches:** coins with 5 or fewer holders and no trading in the last 30 seconds are 44% of skipped coins and 3% of its buys.
- **Coins priced in USDC:** 1% of buys vs 4% of skipped.
- **Huge coins:** market cap above about 5,000 SOL.

### Traits that don't matter
Description, telegram, website, name and ticker length or theme, metas, same-ticker trends, vamps (75% of its buys have no vamp target vs 67% of skipped), creator history, cashback, and hour of day made no real difference. Spot-checked buys and their look-alikes (GovCoin, Robot Olympics, New Money, Hatchan) were themes many coins launched at once, and it bought whichever one was running rather than the original.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Market cap 100–5,000 SOL | 3 | 84% | 12% |
| 3+ SOL bought in the last 30 s | 2 | 86% | 18% |
| 10+ wallets with failed transactions on it | 2 | 88% | 26% |
| Price up 5%+ over the last 30 s | 1 | 55% | 9% |
| A known wallet already bought | 1 | 46% | 7% |
| Already graduated to PumpSwap | 1 | 68% | 17% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more out of 10. For one pick per moment, it takes the top-scoring coin at any score of 1 or more; ties go to the coin with more trades.
- **Validation, each coin alone:** precision 0.78, recall 0.83, F1 0.81.
- **Validation, one pick per moment:** F1 0.94.
- **On the rows explored:** F1 0.66 each coin alone and 0.79 one pick per moment.
- I submitted this playbook as final. Its held-out score isn't shown to me.

### Left unexplained and caveats
- **Small validation set:** about 35 moments, so each one moves F1 by about 0.03. Several versions scored within that noise of each other.
- **Gap to the model:** about 20% of buys come in quiet moments (under 5 SOL bought in the last 30 seconds). The rules miss those; XGBoost gets about half of them right.
- **Skipped coins skew young:** the "runner" signs partly stand in for "older coin that already pumped". Within runners, though, coin age didn't separate buys from skips.
- **Copying evidence is bot-only:** it rests on same-block buys, which a person couldn't see in time. The two possible leaders are based on 12 follows in total.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| runner_mcap (3 points) | market cap 100 to 5000 SOL | 0.4322 | 0.8793 | 4.7542 | 0.4169 | 0.8571 |
| hot_30s (2 points) | 3+ SOL bought in last 30s | 0.3137 | 0.8276 | 3.451 | 0.338 | 0.8673 |
| rising_30s (1 point) | price up 5%+ over last 30s | 0.3375 | 0.4655 | 3.7125 | 0.3668 | 0.5408 |
| waiters (2 points) | 10+ wallets with failed txs on it | 0.2537 | 0.8966 | 2.7902 | 0.2564 | 0.8673 |
| known_in (1 point) | a known wallet bought | 0.268 | 0.4483 | 2.9485 | 0.3982 | 0.449 |
| graduated (1 point) | already graduated to PumpSwap | 0.328 | 0.7069 | 3.608 | 0.2872 | 0.7092 |
| **a score of 7 or more** | | **0.6176** | **0.7241** | 6.7941 | 0.6234 | 0.7602 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_trades | **0.7759** | **0.7759** | 8.5345 | 0.8163 | 0.8163 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2759**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Rule `runner_mcap`: market cap 100 to 5000 SOL

```python
def rule(row):
    m=row.get('tape_mcap_sol')
    return m is not None and 100<=m<=5000
```

Rule `hot_30s`: 3+ SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=3
```

Rule `rising_30s`: price up 5%+ over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.05
```

Rule `waiters`: 10+ wallets with failed txs on it

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `known_in`: a known wallet bought

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

Rule `graduated`: already graduated to PumpSwap

```python
def rule(row):
    return str(row.get('tape_on_amm'))=='True'
```

