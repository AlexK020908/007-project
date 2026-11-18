# Playbook: 3vun

Made by: agent. 33 turns, $1.98.

## What the agent found

### In one sentence
Wallet 3vun doesn't copy other wallets. It buys pump.fun coins that are already working, a few minutes old and 25–85% up the bonding curve with 20–150 holders and money still flowing in, and it strongly prefers coins from creators it has bought from before.

### The coins it buys
These figures cover 1,295 buys and 12,949 skipped coins.
- **Mid-curve, not graduated.** 73% of its buys were 25–85% up the curve and not yet on PumpSwap, against 12% of skipped coins. Coins near the end of the curve or already graduated are mostly skipped: 0.82–1.0 progress is only 9% of buys; on PumpSwap is 4% of buys vs 7% of skipped.
- **A creator it already favours.** In 22% of its buys it had already bought at least 2% of that creator's earlier coins, against 1.7% of skipped coins. Counting any earlier buy from the creator at all, it's 40% vs 13%. Creators who launch hundreds of coins are the exception: it has bought some of theirs, but they're mostly where the playbook picks wrong.
- **Holders.** 62% of its buys had 20–150 holders vs 12% of skipped coins. 87% had 10 or more vs 25%.
- **Ownership not too concentrated.** In 80% of its buys the top 10 holders held 15–35%, against 16% of skipped coins. This sign added nothing on validation, so I left it out of the playbook.
- **Launch.** It picks coins that had a busy launch: one or more snipers in 76% of buys vs 44% of skipped; a creator buy of 0.6 SOL or more in 77% vs 47%; 9 or more buyers in the first 5 seconds in 54% vs 22%. Many waiting bots also go with its buys: 5 or more wallets with failed transactions in 77% vs 29%.
- **Socials.** It rarely buys coins with no Twitter link: 11% of its buys vs 44% of skipped. A specific tweet is the most common: 64% vs 38%. A Twitter sign hurt validation, because the other signs already cover it.
- **Launch tool.** It leans somewhat to meta.uxento.io (13% of buys vs 5%) and j7tracker (20% vs 15%), and less to pump.fun's own ipfs.io (54% vs 66%).
- **Priced in.** Non-SOL quote tokens show up a little more (21% of buys vs 11%), but not USDC (0.5% vs 2.4%).

### Who it copies
Nobody; it is not a copytrader.
- Of 30.5 million big buys (0.5 SOL or more) by other wallets, it bought right after only 416. That rate falls as the buys get bigger (lift 1.22 at 0.5–1 SOL, down to 0.58 at 5 SOL and up).
- Its most-followed wallet was followed 9 times out of 103,220 big buys (omegoMAe1…), and the next 7 times (sssssDdM…). None of the top leaders has a known name.
- The few wallets with very high lift were followed only 2–4 times each (for example CNUWvu… 3 of 12, G6gyaJ… 4 of 565). That is coincidence, not a list it follows.
- Its buys do land shortly after another buy: the previous buy is a median 5 blocks earlier when the playbook catches it. That just reflects how busy these coins are. "Followed this wallet before" counts are above zero for only 6% of buys vs 1.4% of skipped coins.
- No sign in the playbook depends on trades in the same block.

### When it buys
- **Coin age.** It buys coins that have been trading for a while: 2 minutes or older in 70% of buys vs 44% of skipped. Under 47 seconds is only 7% of buys vs 27%.
- **Money still flowing in.** 1 SOL or more bought in the last 30 seconds in 83% of buys vs 26%.
- **Price moving.** The price moved at least 1% either way in the last 30 seconds in 88% of buys vs 41%. A trade in the last 5 seconds: 81% vs 40%.
- **Not dumped.** It was less than 67% below its high in 95% of buys vs 78%.
- **Market cap.** 77% of its buys were above 45 SOL market cap vs 20% of skipped coins.

### What it avoids
- **Mayhem-mode coins:** never bought (0% of buys vs 27% of skipped).
- **Coins that haven't started:** fewer than 2 holders, or under 9 trades (3% of buys vs 28%).
- **Coins that are done:** graduated, or more than 85% up the curve.
- **Quiet coins:** no price change in 30 seconds is 3% of buys vs 26% of skipped.
- **Copies of a coin already taking off:** some earlier similar name had taken off in 20% of buys vs 32% of skipped.
- **Serial launchers:** creators with 150+ launches in 7 days are under-represented among its buys.

### Traits that don't matter
Name and ticker length or style, how many similar names launched recently (metas), Telegram, website, description length, the creator's earlier coins hitting 2× or 5×, hour of day, and its own recent activity levels.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Bonding curve 25–85% filled and not graduated | 2 | 73% | 12% |
| Wallet has bought at least 2% of this creator's earlier coins | 3 | 22% | 1.7% |
| Wallet has bought any earlier coin from this creator | 1 | 40% | 13% |
| 20–150 holders | 1 | 62% | 12% |
| 1 SOL or more bought in the last 30 s | 1 | 83% | 26% |
| Price moved at least 1% either way in the last 30 s | 1 | 88% | 41% |
| No near-identical name that had taken off (closest similarity under 0.92) | 1 | 84% | 71% |
| Less than 67% below its high | 1 | 95% | 78% |
| Coin at least 2 minutes old | 1 | 70% | 44% |

**Thresholds:**
- **Each coin alone:** a score of 7 or more out of 12 counts as a buy.
- **One pick per moment:** take the top-scoring coin if it scores 5 or more; ties go to the coin with more holders.

**Validation scores:**

| | F1 | Precision | Recall |
|---|---|---|---|
| Each coin alone | 0.683 | 0.585 | 0.820 |
| One pick per moment | 0.761 | 0.765 | 0.758 |

Together that is 1.444, against 1.242 for the simple learner's checklist (0.603 + 0.640).

### Left unexplained and caveats
- **Two modes.** In some stretches the wallet makes about 300 buys a day of about 0.01 SOL. In others it makes about 80 a day of about 1.5 SOL. Most wrong picks come from the high-volume mode, where several coins fit the profile and the signs can't tell which one it takes. XGBoost still finds the bought coin in about 39% of the moments where the playbook picks wrong.
- **Missed buys are quieter.** The buys it misses have fewer buyers in the last 30 seconds (median 7 vs 18) and sit lower on the curve (about 30%).
- **The creator signs depend on the collection window.** They need the wallet's own buying history, so they will be weaker for new creators or a fresh window.
- **Trigger signs partly reflect age.** Skipped coins are a sample and include many brand-new coins, so signs like "2 minutes old" and "1 SOL in 30 s" partly mean "past its first seconds".
- **Final scores are on fit and validation only.** I submitted call 23's playbook as final. Call 27 added "no mayhem" and "uxento" and scored 0.001 higher on validation, which I treated as noise. The held-out score was not returned.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| mid_curve (2 points) | bonding curve 25%-85% filled, not graduated | 0.3952 | 0.7236 | 4.3467 | 0.3826 | 0.7378 |
| holders_band (1 point) | 20 to 150 holders | 0.3652 | 0.6335 | 4.0172 | 0.3511 | 0.6379 |
| flow30 (1 point) | 1+ SOL bought in last 30 s | 0.2421 | 0.8436 | 2.6628 | 0.2369 | 0.8297 |
| creator_returning (1 point) | wallet bought this creator's coins before | 0.2203 | 0.3462 | 2.423 | 0.2655 | 0.4415 |
| creator_favourite (3 points) | wallet bought 2%+ of this creator's earlier coins | 0.5395 | 0.1738 | 5.9345 | 0.6214 | 0.2673 |
| moved30 (1 point) | price moved 1%+ either way in the last 30 s | 0.1845 | 0.896 | 2.0297 | 0.179 | 0.8717 |
| not_vamp (1 point) | no near-identical rising name | 0.101 | 0.7949 | 1.1111 | 0.1059 | 0.8462 |
| not_dumped (1 point) | less than 67% below its high | 0.1051 | 0.9404 | 1.1561 | 0.1084 | 0.9574 |
| aged2m (1 point) | coin at least 2 minutes old | 0.1414 | 0.6822 | 1.5553 | 0.1362 | 0.6754 |
| **a score of 7 or more** | | **0.5099** | **0.6756** | 5.6087 | 0.5286 | 0.744 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher holders | **0.62** | **0.5993** | 6.8202 | 0.6861 | 0.6748 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3244**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `fresh_vamp`: copy of a coin that took off, launched under 1 h before

```python
def feature(row):
    r=row.get('vamp_rising_similar'); l=row.get('vamp_target_lead_s'); s=row.get('vamp_best_similarity')
    return bool(r and r>=1 and l is not None and l<3600)
```

Feature `creator_buy_ratio`: share of creator's prior coins the wallet bought

```python
def feature(row):
    b=row.get('creator_coins_bought_before'); p=row.get('creator_prior_coins')
    if b is None or p is None: return None
    return b/max(p,1)
```

Rule `mid_curve`: bonding curve 25%-85% filled, not graduated

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and 0.25<=v<0.85 and not row.get('tape_on_amm')
```

Rule `holders_band`: 20 to 150 holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and 20<=v<=150
```

Rule `flow30`: 1+ SOL bought in last 30 s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=1
```

Rule `creator_returning`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_favourite`: wallet bought 2%+ of this creator's earlier coins

```python
def rule(row):
    b=row.get('creator_coins_bought_before'); p=row.get('creator_prior_coins')
    return b is not None and b>=1 and p is not None and b/max(p,1)>=0.02
```

Rule `moved30`: price moved 1%+ either way in the last 30 s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and abs(v)>=0.01
```

Rule `not_vamp`: no near-identical rising name

```python
def rule(row):
    v=row.get('vamp_best_similarity')
    return v is not None and v<0.92
```

Rule `not_dumped`: less than 67% below its high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v>=-0.67
```

Rule `aged2m`: coin at least 2 minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=120
```

