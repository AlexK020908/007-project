# Playbook: 3vun

Made by: agent. 22 turns, $1.13.

## What the agent found

### In one sentence
Wallet 3vun doesn't copytrade. It buys new pump.fun coins that are mid-curve and already proven (market cap 40–150 SOL, 10+ holders who were mostly there a minute earlier, steady inflow, rising price), never mayhem coins, and it favours creators it has bought from before.

### The coins it buys
- **Market cap 40–150 SOL (mid-curve):** 72% of its buys vs 16% of skipped coins. Among coins that already have 10+ holders, a cap of 68–144 SOL is 48% of buys vs 16% of skipped. Both tiny caps (under 28 SOL: 1% vs 27%) and coins that have already run (above 144 SOL) are avoided.
- **Traction already there:** 10+ holders in 87% of its buys vs 25% of skipped (median 55 holders vs 2). Curve progress of 26% or more in 79% vs 20%. Top-10 holders own 15–35% in 80% vs 16%.
- **Never mayhem mode:** 0% of its buys vs 27% of skipped. This is an absolute filter.
- **Creators it has bought from before:** 40% vs 13%. Five or more earlier coins from the same creator: 18% vs 3.6%.
- **Bots waiting on the coin (5+ wallets with failed transactions):** 77% vs 29%.
- **Busy launch:** 11+ buys in the first 5 seconds in 51% vs 21%. Launch-block snipers present in 76% vs 44%. Creator's own launch buy over 0.6 SOL in 77% vs 50%.
- **Twitter link:** a tweet in 64% vs 38%, none in 11% vs 44%. Coins off tweets by authors it has bought from 6+ times: 12% vs 3%. This overlaps the traction signs and added nothing to the score.
- **Launch tool:** meta.uxento.io 13% vs 5%, j7tracker 20% vs 15%, pump.fun's own site (ipfs.io) 54% vs 66%. Mild, and gone once traction is counted.
- **Priced in another token** (not SOL, not USDC): 20% vs 9%. USDC-priced coins are avoided (0.5% vs 2.4%).
- **A known wallet already in:** 22% vs 6%. It overlaps traction and didn't help the score.
- **Names:** it buys the meta of the moment, often a copy of something already moving. Examples are "Twump Digitul Guld" after a GULD version had taken off, "Pump Fun Pepe" after a "Pumpfun Pepe" that took off, and HaggleBot with 25 earlier same-name copies. Even so, coins with 4+ rising similar names are only 3% of buys vs 8% of skipped. Name length, ticker style and meta counts make no difference.

### Who it copies
It doesn't copy. Only 416 of about 30.5 million big buys (0.5+ SOL) were followed in the same or next block. The rate doesn't rise with size (lift 1.22 at 0.5–1 SOL, falling to 0.58 at 5+ SOL). The most-followed wallet, omegoMAe1AMY5MFKQQr3JwXVy8F4eCvmBAfcpo8XAfq (no known name), was followed 9 times out of 103,220 big buys. No other wallet was followed more than 7 times, so there is no fixed list.

About 10% of its buys have a same-block buy just ahead (vs 3% of skipped). That is busy tape, not following a leader. 57% of its buys come within 10 blocks of the previous buy (vs 23%), which means it buys coins that are trading right now. No sign depends on same-block data.

### When it buys
- **Age:** after a few minutes, not at launch. Coin age is over 279 s in 47% of its buys vs 23% of skipped, and under 47 s in only 7% vs 27%.
- **Sustained holders:** 20+ holders a minute before the buy in 65% vs 15%.
- **Steady flow:** 1–15 SOL bought in the last 30 seconds in 62% vs 21%. Frantic flow above that is not preferred.
- **Rising price:** up 2%+ over 30 seconds in 55% vs 13%.
- **Pullbacks:** a moderate dip from the high (4–50%) is common.
- **Two modes:** it switches between a 0.01 SOL size with about 300 buys a day and a 1–4 SOL size. Most of the playbook's wrong picks happen in the small, high-frequency mode.

### What it avoids
- Mayhem-mode coins, without exception.
- Coins with fewer than 3 holders or a market cap under 30 SOL.
- Coins that have already run past about 150 SOL market cap.
- USDC-priced coins.
- Quiet coins with no trade in 30+ seconds.
- Coins with no Twitter link.
- Serial launchers (36+ launches in 24 h) are slightly avoided: 12% of buys vs 23% of skipped.

### Traits that don't matter
Website, telegram, description length, name and ticker length, meta counts and trend counts, the creator's prior launch count or 5x hits, already graduated to PumpSwap, hour of day, and the lead_* "followed" columns.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Market cap 40–150 SOL | 2 | 72% | 16% |
| Not mayhem mode | 1 | 100% | 73% |
| 10+ holders | 1 | 87% | 25% |
| Already 20+ holders a minute earlier | 1 | 65% | 15% |
| 1–15 SOL bought in the last 30 s | 1 | 62% | 21% |
| Price up 2%+ in 30 s | 1 | 55% | 13% |
| 5+ waiting bot wallets (failed transactions) | 1 | 77% | 29% |
| Wallet bought this creator's coins before | 1 | 40% | 13% |
| …5 or more of them | +1 | 18% | 3.6% |
| Priced in a non-SOL, non-USDC token | 1 | 20% | 9% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more (out of 11). For one pick per moment, the top-scoring coin is taken if it scores 1 or more; ties go to more SOL bought in the last 30 s.
- **Validation:** each coin alone F1 0.638 (precision 0.59, recall 0.69); one pick per moment F1 0.694. The simple-learner baseline was 0.603 and 0.640. Fit scores are 0.569 and 0.616.

### Left unexplained and caveats
- In about 40% of moments the playbook picks the wrong coin, and XGBoost gets 42% of those right. Most of these misses are in the 0.01 SOL mode, where it trades about 300 times a day and seems less selective.
- The buys it misses are quieter coins (about 8 buyers in 30 s vs 17 for the ones it catches). Some buys of almost-empty coins (0–2 holders) look random.
- Skipped coins are younger on average, so the traction signs partly mean "older". The 20+-holders-a-minute-ago sign is the fairest test of that.
- "Bought this creator before" depends on the collected window and will drift as creators rotate.
- The not-mayhem sign barely changes the score once market cap is counted, but it's kept because the wallet never buys mayhem coins.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (1 point) | not a mayhem-mode coin | 0.1195 | 1.0 | 1.3148 | 0.1212 | 1.0 |
| mcap_band (2 points) | market cap 40-150 SOL | 0.326 | 0.728 | 3.5855 | 0.309 | 0.7412 |
| holders_10 (1 point) | 10+ holders | 0.271 | 0.8735 | 2.9808 | 0.2643 | 0.8757 |
| rising_30s (1 point) | price up 2%+ in 30s | 0.2972 | 0.5469 | 3.2696 | 0.2956 | 0.5454 |
| creator_bought_before (1 point) | wallet bought this creator's coins before | 0.2203 | 0.3462 | 2.423 | 0.2655 | 0.4415 |
| creator_loyal (1 point) | wallet bought 5+ of this creator's coins before | 0.3442 | 0.1615 | 3.786 | 0.4022 | 0.2123 |
| waiters (1 point) | 5+ wallets with failed txs waiting | 0.2386 | 0.7855 | 2.6248 | 0.2216 | 0.7707 |
| held_a_minute (1 point) | already 20+ holders a minute earlier | 0.3052 | 0.6458 | 3.3567 | 0.3036 | 0.639 |
| alt_quote (1 point) | priced in a non-SOL, non-USDC token | 0.166 | 0.1571 | 1.8263 | 0.1821 | 0.2026 |
| steady_flow (1 point) | 1-15 SOL bought in the last 30s | 0.2351 | 0.6516 | 2.5862 | 0.2256 | 0.6118 |
| **a score of 7 or more** | | **0.5279** | **0.6196** | 5.8067 | 0.5414 | 0.6419 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.6161** | **0.6175** | 6.7772 | 0.6352 | 0.6373 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3804**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `mcap_band`: market cap between 40 and 150 SOL (mid-curve)

```python
def feature(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 40<=v<=150
```

Feature `top10_band`: top 10 holders own 15-35%

```python
def feature(row):
    v=row.get('holders_top10_share')
    return v is not None and 0.15<=v<=0.35
```

Feature `pullback`: price 4-50% below its high

```python
def feature(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and -0.5<=v<=-0.04
```

Feature `recent_trade`: last trade within 5s

```python
def feature(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=5
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `mcap_band`: market cap 40-150 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 40<=v<=150
```

Rule `holders_10`: 10+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `rising_30s`: price up 2%+ in 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.02
```

Rule `creator_bought_before`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_loyal`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=5
```

Rule `waiters`: 5+ wallets with failed txs waiting

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=5
```

Rule `held_a_minute`: already 20+ holders a minute earlier

```python
def rule(row):
    v=row.get('holders_60s_ago')
    return v is not None and v>=20
```

Rule `alt_quote`: priced in a non-SOL, non-USDC token

```python
def rule(row):
    q=row.get('coin_quote')
    return q not in (None,'SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

Rule `steady_flow`: 1-15 SOL bought in the last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and 1<=v<=15
```

