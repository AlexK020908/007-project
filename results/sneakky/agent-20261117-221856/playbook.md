# Playbook: sneakky

Made by: agent. 15 turns, $0.87.

## What the agent found

### In one sentence
sneakky doesn't buy fresh launches: it buys coins that have already "made it", with a market cap of 100+ SOL, at or near the end of the bonding curve and usually already on PumpSwap. It buys them during a burst of heavy buying, often right behind another buyer and alongside known wallets (cented, decu, 9qz7), and it never buys mayhem-mode coins.

### The coins it buys
- **Market cap of 100+ SOL:** 89% of its buys vs 20% of skipped coins. The median is 419 SOL for buys vs 30 SOL for skipped coins. None of its buys were under 28 SOL, against 28% of skipped coins.
- **Curve almost finished:** 82% of buys are 78% or more along the bonding curve vs 19% of skipped. None are under 8%, against 55% of skipped. It is already on PumpSwap for 68% of buys vs 17% of skipped.
- **A crowd of bots already waiting on it:** 15 or more wallets with failed transactions on the coin in 82% of buys vs 20% of skipped; 30 or more in 57% vs 11%.
- **Known wallets already in:** at least one known wallet had bought before it in 46% of buys vs 7% of skipped. The ones it lands with most:
  - cented: 11% of buys vs 0.6% of skipped (64% of such coins bought)
  - 9qz7: 9% vs 1.8%
  - decu: 9% vs 1.2%
- **Many holders:** 73 or more in 88% of buys vs 19% of skipped.
- **Launch tool (weak):** pump.fun's own site (ipfs.io) made 38% of buys vs 61% of skipped. j7tracker made 35% vs 19%, and uxento 9% vs 5%.
- **Twitter link (weak):** a tweet link in 57% of buys vs 46% of skipped, a profile link in 27% vs 16%, and no link in 16% vs 37%.
- **Launch and creator (weak):** 5+ snipers at launch in 30% of buys vs 14% of skipped. 11+ of the creator's earlier coins had filled their curve in 25% vs 13%. Both mostly mean "a coin that drew attention".
- **Names:** no theme of its own. It buys news and narrative coins (GovCoin, Robot Olympics, New Money, OTF), usually the one that is winning among several same-named copies. Copies of a coin already taking off are slightly less common among its buys: 25% of buys vs 33% of skipped have one or more.

### Who it copies
- **It mostly reacts to whatever is hot, not to a fixed list of wallets.**
  - 75% of its buys come within 7 blocks of the previous buy (vs 20% of skipped coins).
  - 28% land in the same block right behind another buy (vs 3% of skipped). Of the 203 follows the leaders tool counted, 25% were in the same block; when they were, it was typically far back in it (average ~315 places, about 10 for curve buys).
  - The biggest buy in the 2 seconds before was 1+ SOL for 37% of buys vs 3% of skipped.
- **Follow rate rises with the leader's buy size:** lift is 0.76 for 0.5–1 SOL buys, 0.89 for 1–2, 1.57 for 2–5 and 2.68 for 5+ SOL. That pattern is what reacting to any big buy looks like.
- **Two unnamed wallets look like real leaders.** Both follows were always in the same block, about 7–10 places behind:
  - `2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M`: followed on 8 of its 53 big buys (15%).
  - `777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983`: followed on 4 of 20 (20%).
- Together these explain only about 5% of buys. The rest of the following is spread over 243 different wallets, most followed once or twice.
- Same-block following is a bot pattern; a person couldn't react that fast.

### When it buys
- **Coin age:** older than the alternatives, with 55% of buys over 22 minutes old vs 22% of skipped. Only 7% are under about a minute old.
- **Recent buying:** 5+ SOL bought in the last 30 seconds for 80% of buys vs 14% of skipped (median 34 SOL vs 0.02).
- **Activity right now:** a trade within the last second for 80% vs 24%, and 7+ buys in the last 5 seconds for 51% vs 7%.
- **Price direction:** up over the last 30 seconds in 67% of buys vs 17% of skipped, and within 30% of its high in 50% vs 22%.
- **No time-of-day or weekday pattern.**

### What it avoids
- **Mayhem-mode coins:** 0% of buys vs 19% of skipped.
- **Coins under about 30 SOL market cap:** 1% of buys vs 55% of skipped.
- **Quiet coins** with no buying in the last 30 seconds: 3% of buys vs 44% of skipped.
- **Coins with no Twitter link:** 16% of buys vs 37% of skipped.
- **Coins priced in USDC** rather than SOL: 1% of buys vs 4% of skipped.

### Traits that don't matter
These made little or no difference: name and ticker length; similar names launching at once (only a slight lean toward busier name waves); exact-same tickers; description length; website and telegram; the creator's number of earlier coins; the creator's own buy at launch beyond 1 SOL; whether it bought the creator's or the tweet author's coins before; hour and weekday.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Market cap of 100+ SOL | 2 | 89% | 20% |
| Already graduated to PumpSwap | 1 | 68% | 17% |
| 20+ SOL bought in the last 30 seconds | 1 | 61% | 5% |
| A known wallet already bought | 1 | 46% | 7% |
| 15+ wallets with failed transactions waiting on it | 1 | 82% | 20% |
| 30+ such wallets (on top of the previous sign) | 1 | 57% | 11% |
| Price up 5%+ over the last 30 seconds | 1 | 55% | 9% |
| Not mayhem mode | 1 | 100% | 81% |
| The last buy, or the biggest buy in the 2 seconds before, was by a wallet it has followed 3+ times | 3 | 5% | 0% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 6 or more. For one pick per moment, the playbook takes the top-scoring coin if it scores 1 or more; ties go to the coin with more SOL bought in the last 30 seconds.
- **Validation:** each coin alone scored precision 0.81, recall 0.86, F1 0.83. One pick per moment scored F1 0.94. Both F1s added come to 1.78, against 1.63 for the simple learner's checklist.
- **On the rows I explored:** F1 0.70 for each coin alone and 0.79 for one pick per moment.
- The checklist has been submitted for the final score on held-out time.

### Left unexplained and caveats
- **The validation set is small** (about 35 moments). Scores there moved by ±0.05 from one change, so expect held-out scores closer to the fit scores (0.70 / 0.79).
- **The followed-leader sign rests on a few rows and two wallets.** The follow counts come from training time only, and the sign never changed validation scores. It is kept for the copy story and may not fire in new time.
- **"Bigger and older" is partly a sampling effect,** because skipped coins are a sample of whatever was trading. Still, the wallet clearly prefers graduated coins over truly new ones.
- **Dropped signs:** a same-block buy, launch tool and Twitter link all showed real differences but didn't improve validation, so they're left out. The same-block sign would also need a bot's view of the block.
- **The biggest remaining gaps:**
  - About 22% of buys are quiet coins (1 buy in the last 5 seconds, about 4.5 SOL in the last 30). The playbook misses those; they may be timed by something not in the data.
  - When it picks the wrong coin, that coin has a flat price and less recent buying than the one bought. XGBoost still picks the right coin in about half of those moments.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| big_mcap (2 points) | market cap >= 100 SOL | 0.3873 | 0.9483 | 4.2606 | 0.3116 | 0.9031 |
| graduated (1 point) | already on PumpSwap | 0.328 | 0.7069 | 3.608 | 0.2872 | 0.7092 |
| hot_30s (1 point) | 20+ SOL bought in last 30s | 0.6296 | 0.5862 | 6.9259 | 0.5942 | 0.6276 |
| known_in (1 point) | a known wallet already bought | 0.268 | 0.4483 | 2.9485 | 0.3982 | 0.449 |
| waiters (1 point) | 15+ wallets with failed txs | 0.3106 | 0.8621 | 3.4161 | 0.2961 | 0.8112 |
| many_waiters (1 point) | 30+ wallets with failed txs | 0.4259 | 0.7931 | 4.6852 | 0.3602 | 0.5918 |
| rising (1 point) | price up 5%+ in last 30s | 0.3375 | 0.4655 | 3.7125 | 0.3668 | 0.5408 |
| not_mayhem (1 point) | not mayhem mode | 0.1103 | 1.0 | 1.2129 | 0.1101 | 1.0 |
| followed_leader (3 points) | last buy or biggest 2s buy was by a wallet it has followed 3+ times | 1.0 | 0.0172 | 11.0 | 1.0 | 0.0408 |
| **a score of 6 or more** | | **0.6494** | **0.8621** | 7.1429 | 0.6652 | 0.7908 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.7586** | **0.7586** | 8.3448 | 0.8122 | 0.8163 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1379**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Rule `big_mcap`: market cap >= 100 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=100
```

Rule `graduated`: already on PumpSwap

```python
def rule(row):
    return str(row.get('tape_on_amm'))=='True'
```

Rule `hot_30s`: 20+ SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=20
```

Rule `known_in`: a known wallet already bought

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

Rule `waiters`: 15+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=15
```

Rule `many_waiters`: 30+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=30
```

Rule `rising`: price up 5%+ in last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.05
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return str(row.get('coin_mayhem'))!='True'
```

Rule `followed_leader`: last buy or biggest 2s buy was by a wallet it has followed 3+ times

```python
def rule(row):
    a=row.get('lead_prev_wallet_followed') or 0
    b=row.get('lead_big_wallet_followed') or 0
    return max(a,b)>=3
```

