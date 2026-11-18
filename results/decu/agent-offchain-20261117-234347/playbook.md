# Playbook: decu

Made by: agent, without offchain columns. 26 turns, $1.31.

## What the agent found

### In one sentence
The decu wallet buys new pump.fun coins in their first minute while they are already being bought hard (curve at least 15% filled, about 10 SOL in the last 5 seconds, crowded with bots). It favours coins made with third-party launch tools and by creators it has bought from before, and some of its buys come right behind a small set of wallets it follows. It never buys mayhem-mode coins.

### The coins it buys
All figures are from the training rows: 3,256 buys and 32,413 skipped coins.
- **Curve already moving:** curve progress is 0.15 or more in 94% of its buys vs 18% of skipped coins (median 0.51 vs 0.02). Market cap is above 39.5 SOL in 88% vs 19%.
- **Creators it returns to:** it had bought 2 or more earlier coins from the same creator in 59% of buys vs 11% of skipped coins, and 12 or more in 30% vs 4%. It avoids first-time creators: among already-hot coins, creators with no earlier launches make up 12% of buys vs 36% of skipped coins. Creators whose earlier coins hit 5x appear more often in buys, but that added nothing as a sign.
- **Launch tool:** coins from third-party tools make up 76% of buys vs 33% of skipped coins. j7tracker is 47% vs 17% and uxento 12% vs 5%. pump.fun's own site (ipfs.io) is only 18% of buys vs 63% of skipped coins. This still holds among coins that are already hot (18% vs 51%).
- **Launch:** the creator's own buy at launch is 3 SOL or more in 67% of buys vs 21%. There are 2 or more snipers in the launch block in 76% vs 24%. 8 SOL or more comes in during the first second in 72% vs 20%.
- **Bots waiting on the coin:** 5 or more wallets with failed transactions in 83% of buys vs 20% (15 or more: 47% vs 4%).
- **Known wallets:** one of the known wallets (truno, cented, 9qz7, fhbh_copybot) bought in the last 30 seconds in 12% of buys vs 1%. truno is the strongest: among hot coins, 84% of coins truno is in get bought.
- **Mayhem mode:** 0% of buys vs 27% of skipped coins, so mayhem coins are excluded outright.
- **What it's priced in:** SOL in 89% of buys vs 91% of skipped coins. Coins priced in USDC are avoided (0.4% vs 2.9%); coins priced in pump's own token are slightly favoured (2.5% vs 1.2%).

### Who it copies
It does copy, partly, and mostly from a short list of wallets.
- **How close behind:** 84% of its buys come within 5 blocks of the previous buy on that coin, vs 21% for skipped coins; 55% come within 1 block. 25% land in the same block right behind other buys, vs 3%. That is something only a bot can do; a person couldn't see those trades in time.
- **Behind a wallet it followed before:** in 22% of buys, the biggest buy in the 2 seconds before came from a wallet it had followed earlier, vs 1% of skipped coins.
- **Any big buy?** No. The follow rate for big buys in general is 0.02% and does not rise with size: 2–5 SOL buys have a lift of 0.75 and 5+ SOL buys 0.23.
- **The wallets it follows** (none has a known name):

| Wallet | Times followed | Follow rate | Lift vs any big buy |
|---|---|---|---|
| CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL | 20 of 110 big buys | 18% | 734× |
| FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk | 82 of 1,163 | 7.1% | 284× |
| 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU | 33 of 514 | 6.4% | 259× |
| 6AHvixSibGaLQfWUcttAPSRKLkDJb26aRX22EUHH2sM | 21 of 5,762 | 0.4% | 15× |

- **Wallets that only show up from volume:** large bot wallets like 64hP97…, omego… and ssss… were followed often but have lift of only 2–4.
- **Timing:** on average it buys 0.6 blocks behind; about 38% of follows are in the same block.
- **How much it explains:** one of the four listed wallets buying in the last 30 seconds marks 11% of buys vs 0.1% of skipped coins. Copying explains roughly a fifth of its buys; the rest is momentum buying.

### When it buys
- **Age:** very young coins. Median age is 14 seconds vs 30 for skipped coins, and 51% of buys are under 14 seconds old vs 24%.
- **Buying right now:**
  - 8 or more buys in the last 5 seconds in 71% of buys vs 7%.
  - About 3 SOL or more in the last 5 seconds in 76% vs 8% (median 9.3 SOL vs 0).
  - 8 or more buyers in the last 30 seconds in 93% vs 19%.
  - A trade in the very same second in 68% vs 36% (among hot coins).
- **Size and spread:** market cap 60 SOL or more in 64% vs 9%; 20 or more holders in 69% vs 7%.
- **Choosing between hot coins at one moment:** it takes the one with more SOL in the last 5 seconds, more holders and more failed-transaction wallets.

### What it avoids
- Mayhem-mode coins (never bought).
- Dead coins: no buys in the last 5 seconds is 3% of buys vs 63% of skipped coins.
- Coins still near launch price: market cap under 28 SOL is 0.2% vs 28%.
- Creators with no history, and coins from pump.fun's own site that nobody is buying.
- Coins priced in USDC.
- Heavily vamped names: 3 or more rising look-alikes is 3% of buys vs 7%.

### Traits that don't matter
Name and ticker length, name themes (the bought names are generic news and meme names, and it buys originals and copies alike), meta size, trend counts, its own buying habits and time since its last buy. Socials (Twitter link kind, website, telegram, description) were not in the columns I could see, so I couldn't test them.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Curve progress ≥ 0.15 | 3 | 94% | 18% |
| One of the 4 listed leaders bought in the last 30 seconds | 3 | 11% | 0.1% |
| It bought 2+ earlier coins from this creator | 2 | 59% | 11% |
| Biggest buy in the last 2 seconds came from a wallet it followed before | 2 | 22% | 1% |
| Third-party launch tool (not ipfs.io, googleapis or pinata) | 1 | 76% | 33% |
| Under 15 seconds old with 5+ SOL bought in the last 5 seconds | 1 | 44% | 4% |
| Market cap ≥ 60 SOL | 1 | 64% | 9% |
| 20+ holders | 1 | 69% | 7% |
| 5+ wallets with failed transactions | 1 | 83% | 20% |
| 15+ wallets with failed transactions | 1 | 47% | 4% |
| Previous buy within 1 block (relies on same-block or next-block trades) | 1 | 55% | 9% |
| A known wallet bought in the last 30 seconds | 1 | 12% | 1% |

- **Thresholds:** a coin judged alone counts as a buy at 8 points or more. For one pick per moment, the playbook takes the top-scoring coin if it has at least 1 point; ties go to more SOL bought in the last 5 seconds.
- **Validation:**
  - Each coin alone: precision 0.72, recall 0.75, F1 0.736.
  - One pick per moment: precision 0.82, recall 0.82, F1 0.824.
  - The simple-learner checklist I had to beat scored 0.707 and 0.796.
- **Status:** the playbook has been submitted as final.

### Left unexplained and caveats
- **Close calls between hot coins:** about 19% of moments still go to the wrong coin. Usually two hot coins are close, and XGBoost picks the right one in only about half of those.
- **Weaker momentum buys are missed:** these have about 20 buyers in 30 seconds instead of 46, and curve near 0.3.
- **Bot-only signs:** "previous buy within 1 block", "follows_big" and the leader timing all depend on same-block or next-block trades.
- **Signs that depend on history:** the leader list and the creator-repeat counts come from training time. New leaders and new favourite creators will appear, so these signs will wear out.
- **Age bias:** skipped coins are older on average. The curve and activity signs partly just reflect that bought coins are young and hot.
- **Not tested:** the socials columns were not available to me.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (3 points) | curve progress >= 0.15 | 0.369 | 0.9644 | 4.0538 | 0.3456 | 0.9381 |
| holders20 (1 point) | 20+ holders | 0.4929 | 0.7329 | 5.4157 | 0.4899 | 0.6926 |
| waiters5 (1 point) | 5+ wallets with failed txs | 0.3453 | 0.7583 | 3.7942 | 0.3024 | 0.7937 |
| waiters15 (1 point) | 15+ wallets with failed txs | 0.5321 | 0.439 | 5.8462 | 0.5192 | 0.4525 |
| last_buy_now (1 point) | previous buy within 1 block | 0.404 | 0.5363 | 4.4392 | 0.3785 | 0.5571 |
| creator_repeat (2 points) | it bought this creator's coins before (2+) | 0.3783 | 0.606 | 4.1568 | 0.3681 | 0.6114 |
| follows_big (2 points) | biggest buy in last 2s from a wallet it followed before | 0.815 | 0.1887 | 8.9549 | 0.6978 | 0.2139 |
| leader_listed (3 points) | a listed leader bought in last 30s | 0.9522 | 0.1734 | 10.4617 | 0.8904 | 0.0912 |
| third_party (1 point) | launched through a third-party tool | 0.2226 | 0.7192 | 2.4462 | 0.1954 | 0.7586 |
| young_hot (1 point) | under 15s old with 5+ SOL bought in last 5s | 0.5993 | 0.4644 | 6.5839 | 0.5405 | 0.4466 |
| known_in (1 point) | a known wallet bought in the last 30s | 0.5775 | 0.1488 | 6.3446 | 0.5745 | 0.1149 |
| mcap60 (1 point) | market cap >= 60 SOL | 0.4261 | 0.6343 | 4.6819 | 0.4206 | 0.6525 |
| **a score of 8 or more** | | **0.7234** | **0.7554** | 7.9482 | 0.7025 | 0.7481 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.833** | **0.836** | 9.1518 | 0.812 | 0.8132 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2446**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8868 of the time.

## Exact rules

Feature `leader_listed`: one of the high-lift leaders bought in the last 30s

```python
L={'FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk','7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU','CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL','6AHvixSibGaLQfWUcttAPSRKLkDJb26aRX22EUHH2sM'}
def feature(row):
    w=row.get('who_buyers_30s') or ''
    for x in L:
        if x in w:
            return True
    return False
```

Feature `third_party_host`: 

```python
def feature(row):
    h=row.get('coin_launch_host')
    return h is not None and h not in ('ipfs.io','storage.googleapis.com','pump.mypinata.cloud')
```

Rule `curve_15`: curve progress >= 0.15

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.15
```

Rule `holders20`: 20+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=20
```

Rule `waiters5`: 5+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=5
```

Rule `waiters15`: 15+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=15
```

Rule `last_buy_now`: previous buy within 1 block

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=1
```

Rule `creator_repeat`: it bought this creator's coins before (2+)

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=2
```

Rule `follows_big`: biggest buy in last 2s from a wallet it followed before

```python
def rule(row):
    v=row.get('lead_big_wallet_followed')
    return v is not None and v>=1
```

Rule `leader_listed`: a listed leader bought in last 30s

```python
def rule(row):
    return bool(row.get('leader_listed'))
```

Rule `third_party`: launched through a third-party tool

```python
def rule(row):
    return bool(row.get('third_party_host'))
```

Rule `young_hot`: under 15s old with 5+ SOL bought in last 5s

```python
def rule(row):
    a=row.get('coin_age_s'); s=row.get('tape_sol_in_5s')
    return a is not None and a<=15 and s is not None and s>=5
```

Rule `known_in`: a known wallet bought in the last 30s

```python
def rule(row):
    v=row.get('who_known_buyers_30s')
    return v is not None and v>=1
```

Rule `mcap60`: market cap >= 60 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=60
```

