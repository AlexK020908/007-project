# Playbook: truno

Made by: agent, without copytrading columns. 31 turns, $1.41.

## What the agent found

### In one sentence
truno buys pump.fun coins made from a fresh tweet, usually through a third-party launch tool and often by a creator whose coins it has bought before, and it buys them while they are already busy: either in the first 20 seconds after launch or later as a runner that kept its crowd. It does not copy a fixed list of wallets.

### The coins it buys
Figures are from the 3,270 buys and 32,322 skipped coins I explored.
- **Busy trading at the moment it buys.** This is the strongest signal.
  - Curve progress of 0.14 or more: 98% of its buys vs 18% of skipped coins.
  - 8 or more buyers in the last 30 seconds: 96% vs 18%.
  - 10 or more holders: 93% vs 13%.
  - Price up at least 30% since the first trade: 92% vs 18%.
  - At least 4.3 SOL of selling in the last 30 seconds: 93% vs 18%.
  - Market cap above 40 SOL: 93% vs 18%.
- **Twitter link to a specific tweet:** 94.5% of buys vs 40% of skipped coins. A profile link appears on 3% vs 13%, and no Twitter link on 1.5% vs 47%.
  - The tweet is fresh: under 340 seconds old when the coin launched on 92% of buys vs 30% of skipped coins, and under 8 seconds old on 42% vs 8%.
- **Creators it already buys from.** It had bought this creator's coins before on 72% of buys vs 13% of skipped coins. It had bought at least 1% of that creator's earlier coins on 55% vs 5%.
  - It also returns to tweet authors: it had bought coins made from this author's tweets before on 65% of buys vs 18% of skipped coins.
  - The creators launch a lot and have earlier coins that reached 5x: at least one such coin on 87% of buys vs 47% of skipped coins.
- **Launch tool:**
  - metadata.j7tracker.io: 46% of buys vs 16% of skipped coins.
  - meta.uxento.io: 16% vs 5%.
  - fast-ipfs.com: 4% vs 0.3%. A coin from this tool was bought 58% of the time.
  - pump.fun's own site (ipfs.io): only 16% of buys vs 66% of skipped coins.
- **A loud launch:**
  - 3 or more snipers in the launch block: 79% of buys vs 22% of skipped coins.
  - The creator's own buy at launch was 3 SOL or more: 76% vs 20%. Among coins that were already busy, the sweet spot is a creator buy of 1.5–5 SOL.
- **Mayhem mode:** never bought. It is 0% of buys vs 30% of skipped coins.

### Who it copies
It does not copytrade a list of wallets.
- About 3,550 of its buys came right after someone else's buy of 0.5 SOL or more. On average it was 0.6 slots behind; 37% were in the same block, about 400 places back.
- Big buys of every size are followed at about the same tiny rate (lift 1.1 at 0.5–2 SOL). The rate does not rise with size, and very large buys of 5 SOL or more are followed less (lift 0.2).
- The top "leaders" are only incidental overlaps:
  - 64hP97Bw…AEz: followed 64 times out of 101k big buys.
  - sssssDdM…e7d: followed 44 times out of 124k.
  - omegoMAe…Xfq: followed 40 times out of 103k.
  - DVPi8iHK…TPS: followed 9 times out of 1,068 (lift 72, but too few cases to matter).
- None of these wallets has a known name.
- Its buys land behind other buyers because it enters busy coins, not because it mirrors anyone. No sign in the playbook depends on trades in the same block.

### When it buys
- **Two moments of entry:**
  - Launch burst: 48% of buys come when the coin is under 15 seconds old, vs 23% of skipped coins.
  - Second wave: 23% come after 53 seconds, usually as runners that had 13 or more holders a minute earlier (20% of buys vs 3.5% of skipped coins).
  - It rarely buys at 31–53 seconds: 9% of buys vs 27% of skipped coins.
- **Into live buying:**
  - 5 or more buys in the last 5 seconds: 85% of buys vs 15% of skipped coins.
  - Last trade under 2 seconds ago: 94% vs 29%.
  - Typical values on bought coins: 18 buys and 7.3 SOL in the last 5 seconds; 47 buyers and 31 SOL in the last 30 seconds.
  - Typical curve progress is 0.49 and market cap about 70 SOL. Among coins that were already busy, it prefers 0.33–0.66 of the curve.

### What it avoids
- Mayhem-mode coins.
- Coins with no Twitter link or only a profile link.
- Plain pump.fun-site launches.
- Quiet coins: 1–4 trades, under 28 SOL market cap, no buys in the last 5 seconds.
- Coins priced in USDC: 0.2% of buys vs 3.5% of skipped coins.
- Coins where the creator still holds a share: among busy coins, creator share above 0 on 26% of buys vs 51% of skipped coins.

### Traits that don't matter
Name and ticker length, metas and trends, vamps, telegram, website, description, the wallet's own recent habits, and pricing in a non-SOL token other than USDC all made little or no difference.

### The playbook
Each sign is worth 1 point. Shares are of buys vs skipped coins.

| Sign | Buys | Skipped |
|---|---|---|
| 10 or more holders | 93% | 13% |
| Wallet bought this creator's coins before | 72% | 13% |
| Wallet bought at least 1% of this creator's earlier coins | 55% | 5% |
| 5 or more buys in the last 5 seconds | 85% | 15% |
| At least 4.3 SOL of selling in the last 30 seconds | 93% | 18% |
| Price up 30% or more since the first trade | 92% | 18% |
| Links a tweet under 340 seconds old at launch | 92% | 30% |
| Coin under 20 seconds old | 55% | 29% |
| Runner: 13 or more holders a minute ago | 20% | 3.5% |
| Last trade under 2 seconds ago | 94% | 29% |
| 16 or more sells so far | 79% | 26% |
| Third-party launch tool, or a tweet author it bought from before | 91% | 38% |

- **Thresholds:**
  - Judged alone, a coin counts as a buy at 8 points or more.
  - For one pick per moment, the top-scoring coin is taken if it has at least 1 point. Ties go to the coin with more SOL bought in the last 5 seconds.
- **Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.67 | 0.84 | 0.742 |
| One pick per moment | 0.83 | 0.83 | 0.832 |

  The starting checklist from the simple learner scored 0.736 and 0.824. The improvement came mainly from the creator-loyalty and launch-tool/tweet-author signs.

### Left unexplained and caveats
- In about 16% of moments the playbook picks the wrong busy coin. XGBoost gets about 45% of those right. The missed buys had less buying in the last 5 seconds (7 vs 18 buys), and the wrong picks had weaker creator loyalty.
- Most signs describe how busy the coin is, which partly just means "young and alive". Skipped coins are older on average.
- The creator and tweet-author history only covers the collected window, so these signs will be weaker for new creators.
- No sign depends on trades in the same block.
- The playbook has now been submitted with `final=true`. Two later variants I tried scored lower or the same on validation.
- A rounder version (tweet under 300 seconds, selling of at least 4 SOL) scored almost the same, 0.741 and 0.832, and is a fine stand-in.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders10 (1 point) | >=10 holders | 0.4 | 0.8935 | 4.3942 | 0.4178 | 0.9196 |
| creator_known (1 point) | wallet bought this creator's coins before | 0.387 | 0.791 | 4.2514 | 0.3641 | 0.737 |
| creator_loyal (1 point) | wallet bought >=1% of this creator's earlier coins | 0.5242 | 0.5893 | 5.7588 | 0.5065 | 0.5717 |
| buys5 (1 point) | >=5 buys in last 5s | 0.3729 | 0.807 | 4.0967 | 0.371 | 0.829 |
| sells30 (1 point) | >=4.3 SOL sold in last 30s | 0.3484 | 0.9071 | 3.8274 | 0.3491 | 0.9172 |
| up30 (1 point) | price up >=30% since first trade | 0.3356 | 0.9103 | 3.6867 | 0.3394 | 0.9165 |
| tweet_fresh (1 point) | tweet < 340s | 0.2575 | 0.8783 | 2.8283 | 0.2428 | 0.9097 |
| young (1 point) | coin age < 20s | 0.1579 | 0.5588 | 1.7344 | 0.1604 | 0.5474 |
| runner (1 point) | >=13 holders a minute ago | 0.3904 | 0.241 | 4.2888 | 0.3655 | 0.2083 |
| live (1 point) | last trade < 2s ago | 0.2472 | 0.9151 | 2.7161 | 0.2445 | 0.9292 |
| sells16 (1 point) | >=16 sells so far | 0.2274 | 0.7326 | 2.498 | 0.2341 | 0.7732 |
| tool_or_author (1 point) | third-party launch tool or tweet author it bought before | 0.2029 | 0.9191 | 2.2294 | 0.2021 | 0.9191 |
| **a score of 8 or more** | | **0.681** | **0.8343** | 7.4817 | 0.6687 | 0.8475 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.8432** | **0.8439** | 9.263 | 0.8389 | 0.8407 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1657**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8775 of the time.

## Exact rules

Feature `creator_buy_ratio`: share of creator's prior coins this wallet bought

```python
def feature(row):
    b=row.get('creator_coins_bought_before'); p=row.get('creator_prior_coins')
    if b is None or not p:
        return 0.0
    return b/max(p,1)
```

Feature `activity_score`: graded count of activity thresholds

```python
def feature(row):
    s=0
    a=row.get('tape_buys_5s') or 0
    b=row.get('tape_buyers_30s') or 0
    h=row.get('holders') or 0
    c=row.get('tape_curve_progress') or 0
    i=row.get('tape_sol_in_30s') or 0
    s+= (a>=5)+(a>=15)+(b>=10)+(b>=40)+(h>=10)+(h>=40)+(c>=0.15)+(c>=0.35)+(i>=10)+(i>=30)
    return s
```

Rule `holders10`: >=10 holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_loyal`: wallet bought >=1% of this creator's earlier coins

```python
def rule(row):
    b=row.get('creator_coins_bought_before') or 0
    p=row.get('creator_prior_coins') or 0
    return b>=1 and b>=0.01*max(p,1)
```

Rule `buys5`: >=5 buys in last 5s

```python
def rule(row):
    v=row.get('tape_buys_5s')
    return v is not None and v>=5
```

Rule `sells30`: >=4.3 SOL sold in last 30s

```python
def rule(row):
    v=row.get('tape_sol_out_30s')
    return v is not None and v>=4.3
```

Rule `up30`: price up >=30% since first trade

```python
def rule(row):
    v=row.get('tape_change_since_first')
    return v is not None and v>=0.3
```

Rule `tweet_fresh`: tweet < 340s

```python
def rule(row):
    v=row.get('info_tweet_age_s')
    return v is not None and v<340
```

Rule `young`: coin age < 20s

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<20
```

Rule `runner`: >=13 holders a minute ago

```python
def rule(row):
    v=row.get('holders_60s_ago')
    return v is not None and v>=13
```

Rule `live`: last trade < 2s ago

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<2
```

Rule `sells16`: >=16 sells so far

```python
def rule(row):
    v=row.get('tape_sells')
    return v is not None and v>=16
```

Rule `tool_or_author`: third-party launch tool or tweet author it bought before

```python
def rule(row):
    h=row.get('coin_launch_host')
    a=row.get('info_tweet_author_bought_before') or 0
    return h not in ('ipfs.io','storage.googleapis.com') or a>=1
```

