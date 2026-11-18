# Playbook: pxgq

Made by: agent, without offchain columns. 26 turns, $1.15.

## What the agent found

### In one sentence
Wallet pxgq doesn't copy anyone. It buys normal (non-mayhem) pump.fun coins that have already caught on, with about 15–300 holders and a 35–200 SOL market cap. It strongly prefers creators whose coins it has bought before, and it buys while the coin is still being bought and is up over the last 30 seconds.

### The coins it buys
- **Never mayhem mode:** 0.2% of its buys are mayhem coins vs 27% of the coins it skipped. Only 1 of about 5,000 mayhem coins was bought.
- **Market cap of 35–200 SOL:** 68% of its buys vs 22% of skipped coins. Fresh coins under 28 SOL make up only 2% of its buys vs 28% of skipped coins. It mostly passes on coins of 500+ SOL (2% vs 5%).
- **Has 15–300 holders:** 61% of its buys vs 16% of skipped coins. Coins with 0–1 holders are 6% of its buys vs 38% of skipped. The top-10 holders' share is above 0.175 for 59% of its buys vs 22% of skipped.
- **Creators it has bought from before (it returns to creators):** it had already bought at least one earlier coin from the creator in 39% of its buys vs 13% of skipped coins, and 5 or more in 20% vs 4%. This is the strongest single sign on validation; removing it costs about 0.04–0.07 F1.
- **A light launch:** under 10 SOL bought in the first 5 seconds for 57% of its buys vs 75% of skipped coins. That looks unfavourable overall, but among coins that already fit the profile, the lightest quarter of launches (under 7 SOL) is 32% of its buys vs 21% of skipped. On average its buys had a moderate creator buy (0.5 SOL or more in 73% of buys vs 48% of skipped) and some snipers (1 or more in 72% vs 43%), but neither helped as a sign.
- **Launch tool:** across all coins this barely matters (pump.fun's own site, ipfs.io: 63% of buys vs 67% of skipped). Among coins that fit the profile, it favours ipfs.io (61% vs 45%) over metadata.j7tracker.io (17% vs 25%) and meta.uxento.io (7% vs 11%). The tool md.sdfgsdfsdf.uk (1.6% vs 0.7%) and the usepaid.app tool (1.4% vs 0.7%) are slightly favoured.
- **Priced in SOL vs another token:** USDC-priced coins are almost avoided (0.4% vs 2.5%). Everything else priced in another token is too small to matter.
- **Names, metas and vamps:** it mildly avoids copies of a coin that is already rising (no such copy for 81% of its buys vs 70% of skipped). It also mildly avoids crowded tickers (12 or more of the same ticker in 6 hours: 14% vs 20%). In the sample of names I looked at, there was no consistent theme, and the coins were mostly originals or loose variations.

### Who it copies
It doesn't copytrade. Of about 30.5 million buys of 0.5 SOL or more by other wallets, it bought right after only 265. No single wallet was followed more than 4 times. The two wallets with the most big buys (ARu4n5…, sssssDd…) had 4 follows each, at a lift of only 1.05 and 3.7. The high lifts (up to 14,000×) come from wallets with tiny counts (2–3 follows each). The follow rate falls as buy size grows (lift 1.41 for 0.5–1 SOL buys, 0.23 for 5+ SOL), which is the opposite of reacting to big buys.

It does trade in busy coins: in 52% of its buys someone else bought within the previous 9 blocks (vs 23% of skipped coins). That reflects activity in the coin, not following a list. No sign in the playbook depends on same-block information.

### When it buys
- **Coin age:** it buys a little after launch, not at it. 42% of its buys are coins over 216 seconds old (vs 23% of skipped), and only 14% are under 39 seconds (vs 27%).
- **Recent buying:** at least one buy in the last 5 seconds for 65% of its buys vs 30% of skipped. Price up over the last 30 seconds for 51% vs 20%. 4 or more buyers in the last 30 seconds for 73% vs 27%.
- **Pulled back, but less than half:** the price is off its high by up to 50% for 72% of its buys vs 45% of skipped. It rarely buys coins sitting exactly at their high or down more than 55%.
- **Curve progress:** over 20% for 63% of its buys vs 21% of skipped.
- **Waiting bots:** 83% of its buys had a bot failing transactions on the coin for 20 seconds or more, vs 45% of skipped.

### What it avoids
- Mayhem-mode coins.
- Brand-new coins with 1 holder and a market cap under 30 SOL.
- Dead tapes (no trade for 28 seconds or more: 5% of buys vs 26% of skipped).
- Heavy launches of more than 25 SOL in the first 5 seconds.
- Coins priced in USDC.
- Copies of a coin that is already rising.

### Traits that don't matter
Hour of day and weekday, creator type (v1/v2), name and ticker length, how many coins the creator launched in the last hour, whether the creator's earlier coins took off or graduated, known-wallet buyers once the profile is fixed, and the wallet's own recent buying pace. I didn't check socials (tweet, profile or community links, website, telegram, description) because the dataset had no columns for them.

### The playbook
| Sign | Points | Share of its buys | Share of skipped coins |
|---|---|---|---|
| Not a mayhem coin | 1 | 99.8% | 73% |
| 15–300 holders | 2 | 61% | 16% |
| Market cap of 35–200 SOL | 2 | 68% | 22% |
| It has bought this creator's coins before (1 or more) | 2 | 39% | 13% |
| …5 or more of them | +1 | 20% | 4% |
| Price up over the last 30 seconds | 1 | 51% | 20% |
| Bots failing transactions on it for 20 seconds or more | 1 | 83% | 45% |
| At least 60 seconds old | 1 | 77% | 60% |
| Launched from pump.fun's own site (ipfs.io) | 1 | 63% | 67% |
| At least one buy in the last 5 seconds | 1 | 65% | 30% |
| Under 10 SOL bought in the first 5 seconds | 1 | 57% | 75% |
| Off its high, but by less than half | 1 | 72% | 45% |

- **Thresholds:** a coin judged alone counts as a buy at 10 points or more (out of 15). For one pick per moment, the playbook takes the top-scoring coin if it has 9 or more; ties go to the coin with more SOL bought in the last 5 seconds.
- **Validation, each coin alone:** precision 0.47, recall 0.61, F1 0.53.
- **Validation, one pick per moment:** precision 0.60, recall 0.54, F1 0.57.
- **Against the simple checklist** (0.46 alone and 0.48 one pick), that is a sum of 1.09 vs 0.94. This playbook has been submitted as final.

### Left unexplained and caveats
- **About a quarter of its buys are quiet, cheap coins** (under 35 SOL, low top-10 share, low curve progress) that the playbook misses. They look like opportunistic or random buys with no clear trigger.
- **XGBoost does better.** It picks the bought coin in 65% of moments vs 50% for the playbook, so some of the signal is in combinations the checklist can't express.
- **Several signs are weak.** Waiters, age, held-up and the pump.fun-site sign each move validation by less than 0.01, so treat them as noise-level.
- **Skipped coins are older on average,** but these signs point to "has caught on", not just "younger".
- **Creator repeat-buying depends on the collection window** and needs the creator to be known. A new week with new creators will weaken that sign.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (1 point) | not a mayhem-mode coin | 0.1213 | 0.9941 | 1.3339 | 0.1205 | 0.9988 |
| holders_15_300 (2 points) | 15 to 300 holders | 0.2103 | 0.356 | 2.3135 | 0.2722 | 0.6073 |
| mcap_35_200 (2 points) | market cap 35-200 SOL | 0.1731 | 0.4433 | 1.9036 | 0.2301 | 0.7008 |
| creator_bought_before (2 points) | wallet bought this creator's coins before | 0.1291 | 0.2099 | 1.4205 | 0.2458 | 0.4301 |
| creator_bought_5 (1 point) | wallet bought 5+ of this creator's coins before | 0.1704 | 0.1083 | 1.8745 | 0.3487 | 0.232 |
| rising_30s (1 point) | price up over last 30s | 0.1755 | 0.3846 | 1.931 | 0.1953 | 0.4978 |
| waiters (1 point) | bots failing txs on it for 20s+ | 0.1491 | 0.6742 | 1.6397 | 0.1565 | 0.8357 |
| age_60 (1 point) | coin at least 60s old | 0.107 | 0.597 | 1.1773 | 0.1138 | 0.7733 |
| pump_site (1 point) | launched from pump.fun's own site (ipfs.io) | 0.0915 | 0.6977 | 1.0062 | 0.0854 | 0.6307 |
| buys_5s (1 point) | at least one buy in last 5s | 0.1299 | 0.4559 | 1.4289 | 0.1716 | 0.6299 |
| light_launch (1 point) | under 10 SOL bought in first 5s | 0.0846 | 0.7313 | 0.9302 | 0.0722 | 0.5791 |
| held_up (1 point) | below its high but less than half off it | 0.1251 | 0.6751 | 1.3759 | 0.1394 | 0.7141 |
| **a score of 10 or more** | | **0.346** | **0.3048** | 3.8065 | 0.4748 | 0.5578 |
| **one pick per moment** | the top score of the moment, if 9 or more, ties to the higher tape_sol_in_5s | **0.3578** | **0.2662** | 3.9357 | 0.575 | 0.5079 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.6952**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8761, picks the bought coin 0.5239 of the time.

## Exact rules

Feature `mcap_band`: 

```python
def feature(row):
    v=row.get('tape_mcap_sol')
    if v is None: return None
    for t in [28,30,35,40,50,70,100,200,500]:
        if v<t: return '<'+str(t)
    return '>=500'
```

Feature `holders_band`: 

```python
def feature(row):
    v=row.get('holders') or 0
    for t in [2,5,10,15,20,30,50,100,300]:
        if v<t: return '<'+str(t)
    return '>=300'
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return str(row.get('coin_mayhem')) != 'True'
```

Rule `holders_15_300`: 15 to 300 holders

```python
def rule(row):
    v=row.get('holders') or 0
    return 15<=v<300
```

Rule `mcap_35_200`: market cap 35-200 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol') or 0
    return 35<=v<200
```

Rule `creator_bought_before`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before') or 0
    return v>=1
```

Rule `creator_bought_5`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before') or 0
    return v>=5
```

Rule `rising_30s`: price up over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>0
```

Rule `waiters`: bots failing txs on it for 20s+

```python
def rule(row):
    v=row.get('waiters_secs_since_first_fail')
    return v is not None and v>=20
```

Rule `age_60`: coin at least 60s old

```python
def rule(row):
    v=row.get('coin_age_s') or 0
    return v>=60
```

Rule `pump_site`: launched from pump.fun's own site (ipfs.io)

```python
def rule(row):
    return row.get('coin_launch_host')=='ipfs.io'
```

Rule `buys_5s`: at least one buy in last 5s

```python
def rule(row):
    v=row.get('tape_buys_5s') or 0
    return v>=1
```

Rule `light_launch`: under 10 SOL bought in first 5s

```python
def rule(row):
    v=row.get('launch_sol_in_5s')
    return v is not None and v<10
```

Rule `held_up`: below its high but less than half off it

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and -0.5<=v<-0.001
```

