# Playbook: pxgq

Made by: agent. 28 turns, $1.58.

## What the agent found

### In one sentence
Wallet pxgq does not copytrade. It buys coins that are a few minutes old, not in mayhem mode, already partway up the curve (35–150 SOL market cap), with buying still under way, and above all coins from creators it has bought from before.

### The coins it buys
- **Creators it comes back to.** In 39% of its buys it had already bought one of this creator's coins, against 13% of skipped coins. The stronger version counts only creators it bought often relative to how many coins they launch: at least 1 in 100 of their earlier coins. That holds for 25% of buys vs 3% of skipped. Among creators it had bought from before, a buy ratio of 1 in 50 or higher covered 56% of buys vs 16% of skipped. Mass launchers it once bought from don't count.
- **Partway up the bonding curve.** Market cap of 35–150 SOL covers 66% of buys vs 21% of skipped. Below 28 SOL it almost never buys (2% vs 27%). Above 145 SOL, or past 89% of the curve, it backs off: among coins with 10+ holders, 6% of buys vs 31% of skipped were past 89% of the curve.
- **Never mayhem mode.** 0.2% of buys vs 27% of skipped.
- **Real holders.** 12+ holders in 68% of buys vs 20% of skipped. The top 10 holders own 17–32% of supply in about 72% of buys vs 43% of skipped (among coins with 10+ holders); above 32% it avoids them.
- **Bots already queued on it.** At least one failed transaction aimed at the coin in 87% of buys vs 51% of skipped. The first failed attempt came 20+ seconds earlier in 83% vs 45%.
- **Launch.** Snipers in the launch block: 72% vs 43%. Creator's own launch buy of 0.5+ SOL: 73% vs 50%. Both are mostly a side effect of the coin having traction; adding the creator-buy sign lowered validation.
- **Socials.** A Twitter link appears in 82% of buys vs 55% of skipped (tweet 54% vs 37%, profile 27% vs 18%). A website appears in 58% vs 37%. Even so, the Twitter sign lowered validation, so it reflects traction rather than a filter the wallet applies.
- **Priced in SOL.** 89% of buys vs 91% of skipped. It avoids coins priced in USDC (0.4% vs 2.5%).

### Who it copies
It doesn't copytrade.
- Of about 30.5 million big buys (0.5+ SOL) by other wallets, it bought right behind only 265, spread across 322 different wallets. No wallet was followed more than 4 times, and none has a name in the known-wallet list.
- The follow rate doesn't rise with size: lift is 1.41 for 0.5–1 SOL buys and 0.23 for 5+ SOL buys.
- When it does land behind someone, it is on average 0.7 blocks later, and 31% of the time in the same block, about 340 places behind.
- Only 8% of buys have another buy in the same block just ahead of them, vs 4% of skipped coins.
- The lead_*_followed columns (whether the buy just before came from a wallet it followed before) hold for 14% of buys vs 2% of skipped. They add a little, but they count follows over all of training time, so they may partly count the buy itself (see caveats).

### When it buys
- **Age:** usually after the coin is 3 minutes old (47% of buys vs 27% of skipped; median age of the right picks is about 200 s).
- **Activity right now:** 5+ distinct buyers in the last 30 s (68% vs 24%), price up over the last 30 s (48% vs 14%), and a trade within the last 8 s (82% vs 47%).
- **Price level:** the median market cap at purchase is about 46 SOL, around 30% along the curve.

### What it avoids
- Mayhem-mode coins.
- Coins sitting at the launch price (under 28 SOL, almost no holders).
- Coins near graduation or already on PumpSwap (4% of buys vs 7%), or with a market cap over 150 SOL.
- Coins whose top 10 hold more than a third of supply.
- Quiet coins with no buyers in 30 s (11% vs 41%).
- Vamps of coins that already took off: 3+ such similar coins in 2% of buys vs 7% of skipped.
- Crowded tickers: 12+ coins with the same ticker in 6 h in 14% of buys vs 20% of skipped.

### Traits that don't matter
- Launch tool: ipfs.io 63% vs 67%, j7tracker 15% vs 14%, uxento 6% vs 5%.
- Telegram, description length, name or ticker length, hour of day.
- Metas: no theme it chases. Its buys are mixed names like "The Wolf Of Jeet Street", "Lil Stacy" and "HODL", and similar earlier names had mostly not taken off.
- Known-wallet presence: 13% vs 4%, but it adds nothing beyond traction.
- Creator's earlier hits (5x or a full curve).

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Creator favourite: it bought at least 1 in 100 of this creator's earlier coins | 3 | 25% | 3% |
| Mid-curve: market cap 35–150 SOL | 2 | 66% | 21% |
| 5+ distinct buyers in the last 30 s | 1 | 68% | 24% |
| Price up more than 1% over the last 30 s | 1 | 48% | 14% |
| Coin 3+ minutes old | 1 | 47% | 27% |
| Bots have failed transactions on it, the first 20+ s ago | 1 | 83% | 45% |
| Not mayhem mode | 1 | 99.8% | 73% |
| The last buy, or the biggest buy in the 2 s before, came from a wallet it followed before | 1 | 14% | 2% |

- **Thresholds:** judged alone, a coin counts as a buy at a score of 6 or more (out of 11). One pick per moment: take the top-scoring coin if it scores 5 or more; ties go to the coin with more buys in the last 5 s.
- **Validation:** each coin alone has F1 0.542 (precision 0.47, recall 0.64). One pick per moment has F1 0.602 (precision 0.60, recall 0.61).
- **Against the baseline:** the simple learner's checklist scored 0.457 and 0.484 on validation.
- **Status:** submitted as final; the held-out score isn't shown here.

### Left unexplained and caveats
- **Missed buys.** About a quarter of buys happen below 35 SOL market cap, often on coins about 20 s old with one holder and no activity. Nothing in the data separates these from the coins it skips.
- **Wrong picks.** They tend to be younger coins (median 135 s vs 200 s for right picks) on otherwise similar coins. XGBoost still picks the bought coin in 38% of the moments where the playbook gets it wrong.
- **The followed-wallet sign may be optimistic.** Its counts cover all of training time, so they may partly include the buy being scored. The stricter version (2+ earlier follows) scored lower on validation, so this sign could do worse on held-out time.
- **The "creator favourite" sign depends on history.** It needs the wallet's own buying history, so it won't fire for creators it hasn't met yet.
- **Same-block signals.** No sign depends on same-block trades; the followed-wallet sign uses the last buy, which can be in the same block.
- **Coin age.** Skipped coins tend to be older, yet among coins with traction it still prefers older ones, so "3+ minutes" is a real preference rather than a sampling effect.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (1 point) | not a mayhem-mode coin | 0.1213 | 0.9941 | 1.3339 | 0.1205 | 0.9988 |
| midcurve (2 points) | market cap 35-150 SOL | 0.1744 | 0.4299 | 1.9189 | 0.2317 | 0.681 |
| buyers30 (1 point) | 5+ distinct buyers in last 30s | 0.1801 | 0.508 | 1.9812 | 0.2167 | 0.6528 |
| creator_favorite (3 points) | it bought at least 1 in 100 of this creator's earlier coins | 0.2968 | 0.1343 | 3.2653 | 0.4692 | 0.2916 |
| rising30 (1 point) | price up over last 30s | 0.2012 | 0.3392 | 2.2131 | 0.2494 | 0.4648 |
| waiters (1 point) | bots have sent failed txs at it, first 20s+ ago | 0.1491 | 0.6742 | 1.6397 | 0.1565 | 0.8357 |
| age3m (1 point) | coin is 3+ minutes old | 0.1442 | 0.288 | 1.586 | 0.1479 | 0.4764 |
| followed_lead (1 point) | the last buy or the biggest buy in the 2s before came from a wallet it has followed before | 0.3023 | 0.0655 | 3.3256 | 0.435 | 0.147 |
| **a score of 6 or more** | | **0.3418** | **0.3039** | 3.7602 | 0.4754 | 0.5965 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_buys_5s | **0.3671** | **0.3039** | 4.0385 | 0.585 | 0.5638 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.6961**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Feature `creator_id`: 

```python
def feature(row):
    return row.get('coin_creator')
```

Feature `mcap_band`: 

```python
def feature(row):
    v=row.get('tape_mcap_sol')
    if v is None: return None
    for t in (28,35,40,50,60,80,100,150,250):
        if v<t: return '<'+str(t)
    return '>=250'
```

Feature `creator_buy_ratio`: 

```python
def feature(row):
    b=row.get('creator_coins_bought_before')
    p=row.get('creator_prior_coins')
    if b is None or p is None or p<=0: return None
    return b/p
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return str(row.get('coin_mayhem')) != 'True'
```

Rule `midcurve`: market cap 35-150 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 35<=v<150
```

Rule `buyers30`: 5+ distinct buyers in last 30s

```python
def rule(row):
    v=row.get('tape_buyers_30s')
    return v is not None and v>=5
```

Rule `creator_favorite`: it bought at least 1 in 100 of this creator's earlier coins

```python
def rule(row):
    b=row.get('creator_coins_bought_before') or 0
    p=row.get('creator_prior_coins') or 0
    return b>=1 and b*100>=p
```

Rule `rising30`: price up over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>0.01
```

Rule `waiters`: bots have sent failed txs at it, first 20s+ ago

```python
def rule(row):
    v=row.get('waiters_secs_since_first_fail')
    return v is not None and v>=20
```

Rule `age3m`: coin is 3+ minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=180
```

Rule `followed_lead`: the last buy or the biggest buy in the 2s before came from a wallet it has followed before

```python
def rule(row):
    a=row.get('lead_prev_wallet_followed') or 0
    b=row.get('lead_big_wallet_followed') or 0
    return a>=1 or b>=1
```

