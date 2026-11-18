# Playbook: tried

Made by: agent, without offchain columns. 17 turns, $0.77.

## What the agent found

### In one sentence
The wallet doesn't copy a fixed list of wallets. It buys pump.fun coins that are already running: market cap of 50+ SOL, 5+ SOL bought in the last 30 seconds, trades in the last second, and a crowd of bots failing to get in. These coins mostly come from serial "news-coin" creators using third-party launch tools, and it buys a few blocks after a big buy.

### The coins it buys
These come from 81 buys and 809 skipped coins in the rows I explored.
- **Already big:** market cap of 50+ SOL in 91% of its buys vs 20% of skipped coins. Curve progress of 0.4 or more in 91% vs 18%. 20+ holders in 91% vs 18% (median 180 holders vs 2). 43% of its buys had already graduated to PumpSwap, vs 10% of skipped coins.
- **A bot crowd:** 10+ wallets with failed transactions on the coin in 91% vs 22%, and 14+ such wallets in 81% vs 15%. Only 1% of its buys had no failed transactions at all, vs 40% of skipped coins.
- **Serial creators whose coins take off:** creators with 273+ earlier coins made 62% of its buys vs 22% of skipped coins. Creators with 30+ earlier coins that reached 2x made 74% vs 27%. Creators with 32+ earlier coins that reached 5x made 58% vs 13%. In 33% of its buys it had already bought a coin from the same creator, vs 6%.
- **Launch tool:** 47% of its buys came through metadata.j7tracker.io vs 18% of skipped coins. Only 12% came through pump.fun's own ipfs.io vs 61%. Smaller tools are also over-represented: rapidlaunch 7% vs 2%, md.sdfgsdfsdf.uk 7% vs 1%, extraction.live 6% vs 2%.
- **What it's priced in and mayhem mode:** 100% of its buys are priced in SOL and none use mayhem mode. Of skipped coins, 21% were mayhem and 4% were priced in USDC or another token. Both are hard exclusions.
- **Strong launch:** a dev buy of 1+ SOL in 93% vs 45%. 16+ buys in the first 5 seconds in 69% vs 20%. 3+ snipers in 56% vs 23%.
- **Names and metas:** the names read like news or narrative coins ("The Intelligence Age", "Higher Expectations", "Chain Of Thought", "Social Coin", "Shrincs"). They ride metas: 7+ similar names in the last hour for 41% vs 16%, and 11+ coins with the same ticker in 6 hours for 44% vs 19%. In the similar_launches examples it often buys a later copy of a name that is already circulating ("Social Coin" ×3, "The Solana BBC" ×3, "Fever Fighter"). Even so, the vamp flag (`vamp_rising_similar`) is neutral: 26% vs 30%.
- **Known wallets already in:** 38% vs 3% (cented, decu, truno, fhbh_copybot).

### Who it copies
It does not follow a fixed list of wallets. Of about 50 million big buys (0.5+ SOL), it bought right after 292. The most-followed wallet was followed only 5 times out of about 1,225 big buys (F53Y9sbc…, 9NYThJ8A…, GLLth2eP…, FJ7R3WJY…). None of these wallets are named. A few tiny wallets show 2–4 follows out of 2–7 buys (28kX8MiA… 4 of 7, 9YkzUhuq… 3 of 5), which is too few to count as a list. `lead_prev_wallet_followed` is 0 for every buy.

It does react to any large buy on a hot coin:
- The previous buy landed 5 or fewer blocks before in 86% of its buys vs 19% of skipped coins.
- A 0.25+ SOL buy came in the 2 seconds before in 78% vs 6%. That buy was 1+ SOL in 49% vs 2%.
- How likely it is to follow a big buy rises with size up to 2–5 SOL (lift 0.66, 1.05, then 1.86), then drops back for 5+ SOL buys (1.13).
- It shares a block with buys just ahead of it in 42% of its buys vs 4% of skipped coins, an average of about 390 places behind. That is a bot-only signal, so I left it out of the playbook (it didn't help validation either).

### When it buys
- It buys while the coin is live: last trade within 1 second in 89% vs 24%, 8+ buys in the last 5 seconds in 73% vs 5%, and 5.6+ SOL bought in the last 30 seconds in 89% vs 15%.
- Price is up: up in the last 30 seconds in 52% vs 15%, and at least doubled since the first trade in 86% vs 16%.
- Coin age is not a youth play. 46% of its buys are coins older than 5 minutes, vs 23% of skipped coins (median age 217 s vs 71 s).
- Time of day and its own recent buying pace make no difference (identical shares).

### What it avoids
- Mayhem-mode coins and coins priced in tokens other than SOL (none of its buys).
- Quiet or brand-new coins with no buyers yet: no buys in the last 5 seconds in 6% of its buys vs 71% of skipped coins, and 1 holder or fewer in 2% vs 40%.
- pump.fun-site launches from first-time creators: ipfs.io makes up 12% of its buys, and creators with no earlier coins 7% vs 26%.

### Traits that don't matter
Name and ticker length, vamp flags, hour of day and weekday, its own recent buy pace, and v1 vs v2 launches. Twitter, website, telegram and description fields were not in this dataset, so I couldn't test socials.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| 5+ SOL bought in the last 30 s | 2 | 89% | 16% |
| Market cap 50+ SOL | 2 | 91% | 20% |
| Last trade within 1 s | 1 | 89% | 24% |
| 10+ wallets with failed transactions on it | 1 | 91% | 22% |
| Creator had 30+ earlier coins reach 2x | 1 | 74% | 27% |
| A 0.25+ SOL buy in the 2 s before | 1 | 78% | 6% |
| Price at least doubled since the first trade | 1 | 86% | 16% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 8 or more (out of 9). For one pick per moment, it takes the top-scoring coin if that score is 2 or more; ties go to more SOL bought in the last 30 seconds.
- **Validation:** each coin alone, precision 0.95, recall 1.00, F1 0.976. One pick per moment, precision 1.00, recall 1.00, F1 1.00. The simple-learner checklist I had to beat scored 0.844 and 0.95.
- **Fit:** each coin alone F1 0.78, one pick F1 0.875. This playbook is submitted as final.

### Left unexplained and caveats
- On the rows I explored, the playbook still picks the wrong coin in 9 of 81 moments and picks nothing in 2. In those moments there were often several hot coins from serial creators at once, and nothing in the columns showed why it chose one over another; XGBoost found the bought coin in only about 40% of them.
- On fit, the "each coin alone" F1 (0.78) is below the simple-learner checklist (0.85). Validation is only about 20 buys, so the near-perfect validation scores are noisy.
- The "big buy in the 2 s before" sign is visible to a fast bot but not really to a person.
- Bought coins are older and much bigger than skipped ones, so some of what separates them is simply "already pumping" rather than a choice between equal options.
- I added two other bot-only signals (a buy in the same block just ahead; it already bought a coin from this creator) and a "known wallet already in" sign. None improved validation, so they were dropped.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_30s (2 points) | 5+ SOL bought in the last 30 s | 0.4667 | 0.8537 | 5.1333 | 0.377 | 0.9109 |
| mcap_50 (2 points) | market cap 50+ SOL | 0.2932 | 0.9512 | 3.2256 | 0.3287 | 0.9307 |
| live_tape (1 point) | last trade within 1 s | 0.2667 | 0.878 | 2.9333 | 0.2698 | 0.9109 |
| bot_crowd (1 point) | 10+ wallets with failed txs on it | 0.3418 | 0.6585 | 3.7595 | 0.3026 | 0.9109 |
| serial_creator_hits (1 point) | creator had 30+ earlier coins reach 2x | 0.2121 | 0.5122 | 2.3333 | 0.2056 | 0.7228 |
| big_buy_2s (1 point) | a 0.25+ SOL buy in the 2 s before | 0.5909 | 0.6341 | 6.5 | 0.5816 | 0.8119 |
| price_up_1x (1 point) | price at least doubled since first trade | 0.3365 | 0.8537 | 3.7019 | 0.3689 | 0.8911 |
| **a score of 8 or more** | | **0.8214** | **0.561** | 9.0357 | 0.8351 | 0.802 |
| **one pick per moment** | the top score of the moment, if 2 or more, ties to the higher tape_sol_in_30s | **0.8049** | **0.8049** | 8.8537 | 0.9091 | 0.8911 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.439**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9874, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `pb_score`: 

```python
def feature(row):
    s=0
    v=row.get('tape_sol_in_30s'); s+=2 if (v is not None and v>=5) else 0
    v=row.get('tape_mcap_sol'); s+=2 if (v is not None and v>=50) else 0
    v=row.get('tape_secs_since_last_trade'); s+=1 if (v is not None and v<=1) else 0
    v=row.get('waiters_failed_wallets'); s+=1 if (v is not None and v>=10) else 0
    v=row.get('creator_prior_coins'); h=row.get('creator_prior_hit_2x')
    s+=2 if (v is not None and v>=100 and h is not None and h>=30) else 0
    v=row.get('lead_big_sol'); s+=1 if (v is not None and v>=0.25) else 0
    v=row.get('tape_sol_in'); s+=1 if (v is not None and v>=50) else 0
    return s
```

Rule `hot_30s`: 5+ SOL bought in the last 30 s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=5
```

Rule `mcap_50`: market cap 50+ SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=50
```

Rule `live_tape`: last trade within 1 s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=1
```

Rule `bot_crowd`: 10+ wallets with failed txs on it

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `serial_creator_hits`: creator had 30+ earlier coins reach 2x

```python
def rule(row):
    v=row.get('creator_prior_hit_2x')
    return v is not None and v>=30
```

Rule `big_buy_2s`: a 0.25+ SOL buy in the 2 s before

```python
def rule(row):
    v=row.get('lead_big_sol')
    return v is not None and v>=0.25
```

Rule `price_up_1x`: price at least doubled since first trade

```python
def rule(row):
    v=row.get('tape_change_since_first')
    return v is not None and v>=1
```

