# Playbook: decu

Made by: no-starter. 27 turns, $1.26.

## What the agent found

### In one sentence
Wallet decu is a fast momentum bot. It buys brand-new coins that launch with a real tweet attached, made with a third-party launch tool and with a big buy from the creator. It buys when the coin is already more than 15% along its bonding curve and a crowd of buyers is piling in. It also leans heavily on creators it has bought from before. It copies only a little.

### The coins it buys
All figures come from 3,256 buys and 32,413 skipped coins.
- **Already moving on the curve:** curve progress is above 15% in 94% of its buys vs 18% of skipped coins. Market cap is above about 40 SOL in 88% vs 19%. The typical bought coin is 51% of the way along the curve; the typical skipped coin is 2%.
- **Linked to a specific tweet:** 89% of its buys vs 43% of skipped coins. A link to a profile appears in 7% vs 13%, and no Twitter link in 3% vs 43%. Community links are rare (1.3% vs 0.4%) but get bought 25% of the time.
- **Never mayhem mode:** 0% of its buys vs 27% of skipped coins.
- **Made with a third-party launch tool, not pump.fun's own site:** pump.fun's own site (ipfs.io) made only 18% of its buys vs 63% of skipped coins. metadata.j7tracker.io made 47% vs 17%, and meta.uxento.io 12% vs 5%. Other tools (rapidlaunch, sdfgsdfsdf, extraction.live, fast-ipfs) also run about 2× their share.
- **Creators it already knows:** it had bought this creator's coins before in 68% of its buys vs 15% of skipped coins, and in 30% of its buys it had bought 12 or more. Creators with 300+ earlier coins make up 45% vs 24%, and creators with 31+ earlier 5× hits 44% vs 14%. These are serial launch teams.
- **Big creator buy at launch:** 3 SOL or more in 66% of its buys vs 21% of skipped coins. Under 0.6 SOL in only 6% vs 54%.
- **Snipers at launch:** 4 or more snipers in 43% of its buys vs 11%; none in 8% vs 61%.
- **Tweet authors it has bought from before:** 59% of its buys vs 19% of skipped coins. As a checklist sign this was redundant with the known-creator sign and hurt validation, so I dropped it.
- **Names:** the names follow news and tweets. Several copies of the same name launch within seconds of each other (for example "Feels Good Man" ×3 and "RBUX/RBUCKS" ×20), and it buys whichever copy gets the volume. Being a copy of a coin that already took off (vamp_rising_similar ≥3) slightly lowers the odds: 3% of its buys vs 7% of skipped coins.

### Who it copies
It copies a little, but mostly it reacts to any busy coin.
- **Same block:** 25% of its buys land in the same block right behind another buy, vs 3% of skipped coins. In 84% of its buys the previous buy came 0–5 blocks earlier.
- **Behind a big buy:** in 42% of its buys a buy of 1 SOL or more landed in the 2 seconds before, vs 3% of skipped coins.
- **Big buys in general:** across all big buys of 0.5 SOL or more on pump.fun, it followed only 0.02%. On average it came 0.67 blocks after, 33% of the time in the same block. The rate does not rise with size (5+ SOL buys have lift 0.23), so it is not simply chasing whales.
- **A short list of wallets it follows far more than chance:**
  - FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk: followed 82 of its 1,163 big buys (7.1%, lift 284)
  - 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU: 33 of 514 (6.4%, lift 259)
  - CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL: 20 of 110 (18%, lift 734)
  - 6AHvix…2sM: 21 of 5,762 (lift 15)
  - CFt926…GTt: 24 of 12,426 (lift 8)
  - None of these are named. It typically buys 1 block behind them.
- **How much the list explains:** a buy by one of these five in the previous 30 seconds shows up in 13% of its buys vs 0.3% of skipped coins. As a checklist sign it added nothing on validation. Having followed the biggest recent buyer before (lead_big_wallet_followed ≥1) covers 22% of its buys vs 1%.

### When it buys
- **Coin age:** very early. 51% of its buys come when the coin is 14 seconds old or less, vs 24% of skipped coins.
- **Busy right now:** 8 or more buys in the last 5 seconds in 71% of its buys vs 7%. A trade within the last second in 93% vs 29%.
- **Money flowing in:** about 30 SOL bought in the last 30 seconds for a typical buy, vs 0.4 SOL.
- **Crowd waiting:** 10 or more wallets with failed buy transactions in 62% of its buys vs 9%.
- **Price:** it buys after a pullback. Price is typically 10–30% below its peak.
- **Holders:** about 37 for a typical buy.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins with no Twitter link.
- pump.fun-site launches with a tiny creator buy.
- Dead coins with no trades for 5+ seconds: under 1% of its buys.
- Coins priced in USDC (0.4% vs 2.9%).
- Coins already graduated to PumpSwap (4% vs 13% among busy coins).
- Coins where one holder has too much: top-10 share above 32%.

### Traits that don't matter
Name and ticker length, Telegram links, the website link, meta wave size (meta_*, trend_*), quote tokens other than USDC, and the time since its own last buy.

### The playbook
| Sign | Points | Share of its buys | Share of skipped coins |
|---|---|---|---|
| Curve progress above 15% | 3 | 94% | 18% |
| 10+ buys in the last 5 seconds | 2 | 69% | 6% |
| 4+ buys in the last 5 seconds | 1 | 88% | 17% |
| Twitter link is a tweet or a community | 2 | 90% | 44% |
| Wallet bought this creator's coins before | 2 | 68% | 15% |
| Biggest buy in the last 2 seconds is by a wallet it has followed before* | 2 | 22% | 1% |
| A buy of 1+ SOL in the last 2 seconds* | 1 | 43% | 3% |
| Third-party launch tool | 1 | 81% | 36% |
| 10+ wallets failing to buy | 1 | 62% | 9% |
| 20+ wallets failing to buy | 1 | 35% | 3% |
| Creator bought 3+ SOL at launch | 1 | 66% | 21% |
| A trade within the last second | 1 | 93% | 29% |

\*These two lean on trades 0–2 blocks before, often in the same block. A bot can act on that; a person couldn't see it in time.

- **Thresholds:** a coin judged alone counts as a buy at 11 points or more (out of 18). In one-pick mode the top-scoring coin of each moment is taken at 1 point or more, with ties going to the most SOL bought in the last 5 seconds.
- **Validation:** each coin alone, precision 0.69, recall 0.75, F1 0.715. One pick per moment, F1 0.808. This is the best of 16 checklists I tested, and it has been submitted for the held-out scoring.

### Left unexplained and caveats
- **Wrong picks:** in about 20% of moments the checklist picks a different busy coin that looks just as good on paper (same creators, same tools, same level of activity). Those coins have somewhat fewer holders and waiting wallets. They may be coins it bought at another moment. XGBoost gets about half of these right, and its overall AUC is 0.98.
- **Missed buys:** the buys it misses are quieter (median 7 buys in the last 5 seconds).
- **Bias toward young coins:** skipped coins skew older. The age and curve signs partly reflect that, though curve progress still separates buys from skipped coins among young coins.
- **Lists may go stale:** the followed-wallet and known-creator signs depend on history from the training period. If the wallet's creator or leader list changes, they will weaken.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (3 points) | curve progress above 15% | 0.369 | 0.9644 | 4.0538 | 0.3456 | 0.9381 |
| buys_5s_4 (1 point) | 4+ buys in last 5s | 0.3462 | 0.8723 | 3.8037 | 0.3368 | 0.8746 |
| buys_5s (2 points) | 10+ buys in last 5s | 0.5333 | 0.6749 | 5.8589 | 0.5298 | 0.6834 |
| tweet (2 points) | twitter link is a tweet or community | 0.1938 | 0.8222 | 2.1297 | 0.1769 | 0.8973 |
| tool (1 point) | third-party launch tool | 0.1989 | 0.7859 | 2.1857 | 0.1887 | 0.8155 |
| waiters (1 point) | 10+ wallets failing to buy | 0.4568 | 0.5711 | 5.0184 | 0.4278 | 0.5949 |
| waiters_20 (1 point) | 20+ wallets failing to buy | 0.5758 | 0.3251 | 6.3267 | 0.5688 | 0.345 |
| followed_big (2 points) | biggest buy in last 2s by wallet it has followed before | 0.815 | 0.1887 | 8.9549 | 0.6978 | 0.2139 |
| known_creator (2 points) | wallet bought this creator's coins before | 0.349 | 0.6509 | 3.8347 | 0.3275 | 0.6965 |
| dev_buy (1 point) | creator bought 3+ SOL at launch | 0.3006 | 0.6103 | 3.3024 | 0.2504 | 0.6564 |
| big_buy (1 point) | a 1+ SOL buy in the 2s before | 0.6229 | 0.4376 | 6.8441 | 0.5609 | 0.4255 |
| live (1 point) | last trade within 1 second | 0.2546 | 0.9303 | 2.7975 | 0.2431 | 0.9257 |
| **a score of 11 or more** | | **0.7095** | **0.7177** | 7.7949 | 0.6754 | 0.7524 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7858** | **0.7881** | 8.6337 | 0.7963 | 0.7976 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2823**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', 'storage.googleapis.com')
```

Feature `leader_list_30s`: 

```python
L = ['FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk','7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU','CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL','6AHvixSibGaLQfWUcttAPSRKLkDJb26aRX22EUHH2sM','CFt926D6bJSFKFt34VJDTAqrPRMLQJVLA5vP1oeL3GTt']
def feature(row):
    s = (row.get('who_buyers_30s') or '') + ' ' + (row.get('lead_big_wallet') or '') + ' ' + (row.get('lead_prev_wallet') or '')
    return any(w in s for w in L)
```

Feature `big_followed_or_same_block`: 

```python
def feature(row):
    return (row.get('lead_big_wallet_followed') or 0) >= 1 or (row.get('lead_prev_wallet_followed') or 0) >= 3
```

Rule `curve_15`: curve progress above 15%

```python
def rule(row): return (row.get('tape_curve_progress') or 0) > 0.15
```

Rule `buys_5s_4`: 4+ buys in last 5s

```python
def rule(row): return (row.get('tape_buys_5s') or 0) >= 4
```

Rule `buys_5s`: 10+ buys in last 5s

```python
def rule(row): return (row.get('tape_buys_5s') or 0) >= 10
```

Rule `tweet`: twitter link is a tweet or community

```python
def rule(row): return row.get('info_twitter_kind') in ('tweet','community')
```

Rule `tool`: third-party launch tool

```python
def rule(row): return row.get('third_party_tool')
```

Rule `waiters`: 10+ wallets failing to buy

```python
def rule(row): return (row.get('waiters_failed_wallets') or 0) >= 10
```

Rule `waiters_20`: 20+ wallets failing to buy

```python
def rule(row): return (row.get('waiters_failed_wallets') or 0) >= 20
```

Rule `followed_big`: biggest buy in last 2s by wallet it has followed before

```python
def rule(row): return (row.get('lead_big_wallet_followed') or 0) >= 1
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row): return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `dev_buy`: creator bought 3+ SOL at launch

```python
def rule(row): return (row.get('launch_dev_buy_sol') or 0) >= 3
```

Rule `big_buy`: a 1+ SOL buy in the 2s before

```python
def rule(row): return (row.get('lead_big_sol') or 0) >= 1
```

Rule `live`: last trade within 1 second

```python
def rule(row):
    v = row.get('tape_secs_since_last_trade')
    return v is not None and v <= 1
```

