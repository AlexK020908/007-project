# Playbook: sneakky

Made by: agent, without offchain columns. 20 turns, $0.97.

## What the agent found

### In one sentence
sneakky is a discretionary momentum buyer, not a new-pair sniper or a copy bot: it buys pump.fun coins that have already worked. They have graduated or are nearly through the curve, sit at 100–5,000 SOL market cap, have many wallets crowding in, often have a known trader already in, and it buys while the price is moving up and trading is heavy right now. Its usual buy is about 6–13 SOL.

### The coins it buys
All figures below are from the 161 buys and 1,610 skipped coins in the training rows I explored.
- **Market cap 100–5,000 SOL:** 84% of its buys vs 12% of skipped coins. No buy was under 28 SOL (that band is 28% of skipped coins). It also mostly avoids the largest, established coins: of coins already over 100 SOL, only 4% of buys were above about 5,800 SOL vs 34% of skipped. Curve progress over 0.78: 82% vs 19%.
- **Already graduated to PumpSwap:** 68% vs 17%.
- **Crowded coins:** at least 10 wallets had failed transactions on the coin, 88% vs 26%. Over 700 failed transactions: 52% vs 19%. Zero failed transactions: 2% vs 36%.
- **A known wallet already in:** 46% vs 7%. Names seen: cented (11% of buys vs 0.6%), 9qz7 (9% vs 1.8%), decu (9% vs 1.2%), plus fhbh_copybot and truno.
- **Many holders, but concentrated:** over 73 holders, 88% vs 19%. Top 10 holding at least 17%, 97% vs 35%.
- **Never mayhem mode:** 0% of buys vs 19% of skipped.
- **Launch tool (weak):** third-party tools are over-represented. metadata.j7tracker.io is 35% of buys vs 19% of skipped, meta.uxento.io 9% vs 5%, and pump.fun's own site (ipfs.io) 38% vs 61%. As a sign this did not help validation, so it is not in the playbook.
- **Busy launch (weak, partly because the coins that worked had busy launches):** at least 17 buys in the first 5 seconds, 47% vs 22%. Snipers over 5, 30% vs 14%. Creator buy under 0.1 SOL, 8% vs 27%.
- **Names:** it buys whichever coin in a theme has taken off (for example KIMCHI and onboard, each with many copies around it) rather than the fresh copies. A very close match to a coin that already took off (similarity over 0.93) is 16% of buys vs 25% of skipped. A theme with at least one similar launch in the last 6 hours is 89% vs 73%. Name and ticker length make no difference.
- **Creator (weak):** creators whose earlier coins filled their curve 11 or more times, 25% vs 13%. Creators whose coins it had bought before, 14% vs 5%.
- **Priced in another token:** about 89% of both groups are priced in SOL; I didn't use this.

### Who it copies
It does not copytrade a fixed list. Across all big buys of 0.5 SOL or more, its follow rate is essentially zero. It followed 243 different wallets at least once, and the top ones only a handful of times:
- 2NxsrGQt…JM3M: 8 of 53 big buys (15%), all in the same block, about 10 places behind.
- 777ADin7…5983: 4 of 20 (20%), same block, about 7 places behind.
- 8MSADAkM…RoM: 3 times.

No known names appear among these.

What the data does show is that it buys into bursts of buying:
- Of its buys, 75% came within 7 blocks of the previous buy (20% of skipped), and 28% had another buy in the same block just ahead of it (3% of skipped).
- Its pick rate rises with the size of the biggest buy in the 2 seconds before: 58% when that buy was over 1 SOL, vs 3% when there was none.
- Its lift is also higher for bigger leader buys: 0.8 for 0.5–1 SOL, 1.6 for 2–5 SOL, 2.7 for 5 SOL and up.

So it reacts to big buys in general. Same-block signals are bot-only evidence and are not in the playbook.

### When it buys
- **Heavy trading right now:** at least 5 SOL bought in the last 30 seconds, 80% vs 14%. At least 7 buys in the last 5 seconds, 51% vs 7%. Last trade 1 second ago or less, 80% vs 24%.
- **Price going up:** up more than 0.5% over the last 30 seconds, 67% vs 17%. It almost never buys a coin sitting at its all-time high: 4% of buys vs 27% of skipped.
- **Age:** more than 22 minutes old in 55% of buys vs 22% of skipped. It is not chasing brand-new launches.
- Its own timing habits (hour of day, time since its last buy) make no difference.

### What it avoids
- Coins under 30 SOL market cap or with almost no curve progress.
- Coins with no failed transactions and no buys in the last 30 seconds: 3% of buys vs 44% of skipped.
- Mayhem-mode coins.
- Huge, established coins of several thousand SOL and up.
- Flat or quiet tape.

### Traits that don't matter
I checked and found no difference for: name and ticker length, cashback flag, v1/v2 create kind, creator launch count in the last 24 hours, number of earlier creator coins, hour and weekday, and the priced-in token (89% SOL for both). I could not check the socials columns (Twitter link kind, website, telegram, description) because they weren't in the dataset.

### The playbook
Nine signs, 1 point each:

| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| At least 4 SOL taken out by sellers in the last 30 s | 1 | 79% | 13% |
| Market cap 100–5,000 SOL | 1 | 84% | 12% |
| At least 10 wallets with failed transactions | 1 | 88% | 26% |
| Price up at least 2% over 30 s | 1 | 61% | 12% |
| Price 30 s ago already at least 9e-8 SOL (market cap about 90 SOL or more) | 1 | 88% | 20% |
| At least 5 failed transactions | 1 | 96% | 52% |
| Graduated to PumpSwap | 1 | 68% | 17% |
| Top 10 hold at least 17% | 1 | 97% | 35% |
| A known wallet already bought | 1 | 46% | 7% |

- **Thresholds:** judged alone, a coin counts as a buy at a score of 7 or more (out of 9). For one pick per moment, the top-scoring coin is taken at a score of 1 or more, with ties going to the coin with more SOL bought in the last 30 seconds.
- **Validation:** each coin alone, precision 0.85, recall 0.83, F1 0.84. One pick per moment, F1 0.94. Together 1.78, against 1.63 for the baseline checklist from the simple learner.
- **Fit (the rows I explored):** F1 0.69 for each coin alone and 0.81 for one pick per moment.

### Left unexplained and caveats
- The validation set is small (about 35 moments), so one coin moves F1 by about 0.03. Several signs overlap (the two failed-transaction signs; market cap band and price 30 s ago), and dropping the top-10 sign changed nothing on validation.
- About 20% of buys have quiet tape: under 5 SOL bought in the last 30 seconds, and often a known wallet already in, or an older coin that had graduated. These are probably discretionary or conviction buys, and the playbook mostly misses them.
- When it picks wrong, it is usually choosing between two hot graduated coins; the wrong pick tends to have a flatter price over 30 s (about +1% vs +12%) and is younger.
- Skipped coins are only a sample of what was trading, and they skew younger and pre-curve, which inflates how strong the market-cap and graduation signs look.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| sells_30s (1 point) | SOL received selling in last 30s >= 4 | 0.3333 | 0.7586 | 3.6667 | 0.3844 | 0.8061 |
| mcap_band (1 point) | market cap 100-5000 SOL | 0.4322 | 0.8793 | 4.7542 | 0.4169 | 0.8571 |
| waiters (1 point) | >=10 wallets with failed txs | 0.2537 | 0.8966 | 2.7902 | 0.2564 | 0.8673 |
| rising (1 point) | price up >2% over 30s | 0.3056 | 0.569 | 3.3611 | 0.3251 | 0.6071 |
| price_30s_ago (1 point) | already priced high 30s ago (mcap ~90+) | 0.3667 | 0.9483 | 4.0333 | 0.3015 | 0.9031 |
| failed_txs (1 point) | >=5 failed txs | 0.1713 | 0.9483 | 1.8847 | 0.1586 | 0.9541 |
| on_amm (1 point) | graduated to PumpSwap | 0.328 | 0.7069 | 3.608 | 0.2872 | 0.7092 |
| top10 (1 point) | top 10 hold >= 17% | 0.2113 | 0.9655 | 2.3245 | 0.2175 | 0.9745 |
| known_in (1 point) | a known wallet bought | 0.268 | 0.4483 | 2.9485 | 0.3982 | 0.449 |
| **a score of 7 or more** | | **0.6567** | **0.7586** | 7.2239 | 0.6971 | 0.7398 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.7586** | **0.7586** | 8.3448 | 0.8316 | 0.8316 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2414**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.973, picks the bought coin 0.8621 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','')
```

Feature `mcap_band`: 

```python
def feature(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 100<=v<=5000
```

Feature `burst_5s`: 

```python
def feature(row):
    return row.get('tape_sol_in_5s') or 0
```

Rule `sells_30s`: SOL received selling in last 30s >= 4

```python
def rule(row):
    v=row.get('tape_sol_out_30s')
    return v is not None and v>=4
```

Rule `mcap_band`: market cap 100-5000 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 100<=v<=5000
```

Rule `waiters`: >=10 wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `rising`: price up >2% over 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.02
```

Rule `price_30s_ago`: already priced high 30s ago (mcap ~90+)

```python
def rule(row):
    v=row.get('tape_price_30s_ago_sol')
    return v is not None and v>=9e-08
```

Rule `failed_txs`: >=5 failed txs

```python
def rule(row):
    v=row.get('waiters_failed_txs')
    return v is not None and v>=5
```

Rule `on_amm`: graduated to PumpSwap

```python
def rule(row):
    return bool(row.get('tape_on_amm'))
```

Rule `top10`: top 10 hold >= 17%

```python
def rule(row):
    v=row.get('holders_top10_share')
    return v is not None and v>=0.17
```

Rule `known_in`: a known wallet bought

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

