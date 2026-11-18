# Playbook: tried

Made by: agent, without copytrading columns. 19 turns, $0.84.

## What the agent found

### In one sentence
This wallet chases momentum. It buys the copy of a tweet-driven meme coin that is already winning, usually made with a third-party launch tool such as j7tracker and priced in SOL. It buys after the coin is past about 50 SOL market cap, has 50+ holders and is drawing several SOL of buying every few seconds. It does not copy a fixed list of wallets.

### The coins it buys
All figures come from the explored rows: 81 buys and 809 skipped coins.
- **Heavy buying right now (strongest sign):** at least 2.5 SOL bought in the last 5 seconds in 73% of its buys vs 6% of skipped coins. At least 5 SOL bought in the last 30 seconds in 89% vs 16%. It traded within the last second in 89% vs 24%. Only 6% of buys had no buys at all in the last 5 seconds, against 71% of skipped coins.
- **Already well along:** market cap of 53 SOL or more in 91% of buys vs 18% of skipped coins (median 199 vs 29 SOL). Curve at least 40% filled in 91% vs 18%. Already graduated to PumpSwap in 43% vs 10%. Price up 70% or more since its first trade in 91% vs 18%.
- **Many holders:** 20 or more in 91% vs 18%, and 50 or more in 80% vs 12% (median 180 vs 2).
- **Third-party launch tool:** 85% of its buys vs 37% of skipped coins. j7tracker alone is 47% vs 18%; rapidlaunch, extraction.live and sdfgsdfsdf each make up 6–7% of buys vs about 1–2% of skipped coins. pump.fun's own site (ipfs.io) is only 12% vs 61%.
- **Link to a specific tweet:** 83% vs 49%. No Twitter link at all is only 7% vs 38%.
- **Creators that launch coins in bulk:** the creator launched 173 or more coins in the past week in 57% vs 22%. 50 or more of the creator's earlier coins hit 2× in 73% vs 20%. The wallet had bought this creator's coins before in 33% vs 6%.
- **Dev buy and snipers:** the creator bought at least 1 SOL in its own launch block in 93% vs 45%. At least one sniper bought at launch in 86% vs 49%.
- **Name waves:** at least 2 other coins with the same ticker in the last hour in 77% vs 37%. The names are copies of whatever is trending on Twitter ("The Agent Collective" had 19 copies, "The Anti DMCA Cat" 8, "SLOWLANA" 7–18, "Mr. Lean" 8). It does not buy the first launch. It buys whichever copy is pulling in the money; at "burrito", for example, it took the copy at 199 SOL market cap over one at 103 SOL.
- **SOL-priced, never mayhem mode:** 100% of its buys are priced in SOL vs 96% of skipped coins, and 0% are mayhem-mode coins vs 21%.

### Who it copies
It doesn't copytrade a fixed list. Out of about 50 million big buys (0.5 SOL or more), it bought the same coin right after only 292. On average that was 0.57 slots behind; 43% were in the same block, about 390 places back.
- **Size barely matters:** relative to big buys in general, its follow rate is 0.66× for 0.5–1 SOL buys, 1.05× for 1–2 SOL, 1.86× for 2–5 SOL and 1.13× for 5+ SOL.
- **No wallet stands out by count:** the most-followed wallets were followed only 4–5 times each (F53Y9sbc…, 9NYThJ8A…, GLLth2eP…, FJ7R3WJY…, each about 0.4% of their roughly 1,200 big buys).
- **A few tiny wallets have high rates on very few buys:** 28kX8MiA… (4 of 7), 9YkzUhuq… (3 of 5) and Ac6bG3gb… (2 of 2), always in the same block about 15 places behind. They are most likely the launch's own bundle wallets, not leaders it follows.

None of these wallets has a known name. I couldn't measure what share of its buys land right behind another wallet's buy: the lead_* columns weren't in this dataset. What it reacts to is the crowd buying, not particular wallets.

### When it buys
It buys when buying is surging, not at a set coin age. Its buys are older than the skipped coins, not younger: 46% were over 5 minutes old vs 23% of skipped coins. A few buys were bought 4–7 seconds after launch, but those coins had already hit about 50–200 SOL market cap within those seconds.
- **The trigger:** 8 or more buys in the last 5 seconds in 73% vs 5%.
- **Among already-hot coins, more is better:**
  - 25+ SOL in the last 5 seconds: 36% of buys vs 11% of skipped coins.
  - 125+ buyers in the last 30 seconds: 38% vs 9%.
  - Curve 83%+ filled: 65% vs 30%.
- **Timing of its own activity doesn't matter:** seconds since its last buy are spread the same as for skipped coins.

### What it avoids
- Mayhem-mode coins: 0 of its buys.
- Coins priced in USDC or other tokens: 0 of its buys.
- Coins nobody is buying: 6% of buys had no buys in the last 5 seconds, against 71% of skipped coins.
- Coins still near the start of the curve: market cap under 28 SOL in 1% of buys vs 27% of skipped coins; 1 holder or fewer in 2% vs 40%.
- Plain pump.fun-site launches with no tweet attached.

### Traits that don't matter
Description length, name and ticker length, website, telegram (0% of buys vs 1% of skipped coins), vamp signals (vamp_rising_similar above 0 in 23% vs 27%), launch type (v1 or v2), and its own recent buying habits.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| At least 2.5 SOL bought in the last 5 s | 2 | 73% | 6% |
| At least 5 SOL bought in the last 30 s | 2 | 89% | 16% |
| Market cap 50+ SOL | 2 | 91% | 20% |
| 50+ holders | 1 | 80% | 12% |
| Third-party launch tool (not ipfs.io, not empty) | 1 | 85% | 37% |
| Twitter link is a specific tweet | 1 | 83% | 49% |
| Wallet bought this creator's coins before | 1 | 33% | 6% |
| Priced in SOL and not mayhem mode | 1 | 100% | 77% |

- **Thresholds:** a coin judged alone counts as a buy at 8 of 11 points. For one pick per moment, the top-scoring coin is taken at a score of 1 or more, with ties going to more SOL in the last 5 seconds.
- **Validation:** each coin alone, precision 0.83, recall 1.00, F1 0.91. One pick per moment, F1 1.00. That beats the simple learner's 0.83 + 0.95.
- **On the explored rows (fit):** F1 0.74 each coin alone and 0.84 one pick per moment.
- **Submitted:** this playbook has been submitted for the final held-out score.

### Left unexplained and caveats
- **Validation is small and probably flattering.** It covers only about 20 buys. An earlier version with "50+ earlier coins hit 2×" did better on the explored rows (0.78 and 0.88) but slightly worse on validation, so the held-out score is likely to land between the two.
- **The rule judging each coin alone is the weak part.** When several copies of the same tweet are pumping together, every coin's own numbers look alike. The wallet picks the biggest, hottest one, but a single-coin rule can't see the rival copies.
- **About 15% of its buys break the pattern.** Some coins it bought were old, graduated and quiet, such as Mermaid (0 buyers in the last 30 s) or a 12-hour-old GPRO. A couple were fresh coins under 30 SOL market cap. Nothing in the columns explains these.
- **The 5-second signals may be same-block trades.** The last-5-seconds buying and the follows in the same block are most likely trades a person couldn't see in time. That points to a bot reacting to buying surges, and the strongest signs rely on that very recent flow.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_5s (2 points) | At least 2.5 SOL bought in the last 5 seconds | 0.56 | 0.6829 | 6.16 | 0.5923 | 0.7624 |
| active_30s (2 points) | At least 5 SOL bought in the last 30 seconds | 0.4667 | 0.8537 | 5.1333 | 0.377 | 0.9109 |
| big_mcap (2 points) | Market cap at least 50 SOL (curve ~40%+ or graduated) | 0.2932 | 0.9512 | 3.2256 | 0.3287 | 0.9307 |
| many_holders (1 point) | 50+ holders | 0.4337 | 0.878 | 4.7711 | 0.4109 | 0.8218 |
| third_party_tool (1 point) | Launched via a third-party tool (not ipfs.io) | 0.1871 | 0.6341 | 2.0576 | 0.1836 | 0.8416 |
| tweet_link (1 point) | Twitter link points to a specific tweet | 0.1747 | 0.7073 | 1.9217 | 0.1505 | 0.8614 |
| known_creator (1 point) | Wallet already bought this creator's coins | 0.4138 | 0.2927 | 4.5517 | 0.3333 | 0.297 |
| plain_sol_pair (1 point) | Priced in SOL and not a mayhem-mode coin | 0.114 | 0.7561 | 1.2537 | 0.1158 | 1.0 |
| **a score of 8 or more** | | **0.6522** | **0.7317** | 7.1739 | 0.6929 | 0.8713 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7805** | **0.7805** | 8.5854 | 0.8641 | 0.8812 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2683**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9866, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `factory_creator`: creator launched 100+ coins in 7d or wallet bought its coins before

```python
def feature(row):
    return (row.get('creator_launches_7d') or 0)>=100 or (row.get('creator_coins_bought_before') or 0)>=1
```

Feature `dd_from_max`: 

```python
def feature(row):
    return row.get('tape_drawdown_from_max')
```

Rule `hot_5s`: At least 2.5 SOL bought in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_5s') or 0
    return v>=2.5
```

Rule `active_30s`: At least 5 SOL bought in the last 30 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_30s') or 0
    return v>=5
```

Rule `big_mcap`: Market cap at least 50 SOL (curve ~40%+ or graduated)

```python
def rule(row):
    v=row.get('tape_mcap_sol') or 0
    return v>=50
```

Rule `many_holders`: 50+ holders

```python
def rule(row):
    v=row.get('holders') or 0
    return v>=50
```

Rule `third_party_tool`: Launched via a third-party tool (not ipfs.io)

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h!='' and h!='ipfs.io'
```

Rule `tweet_link`: Twitter link points to a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `known_creator`: Wallet already bought this creator's coins

```python
def rule(row):
    v=row.get('creator_coins_bought_before') or 0
    return v>=1
```

Rule `plain_sol_pair`: Priced in SOL and not a mayhem-mode coin

```python
def rule(row):
    return row.get('coin_quote')=='SOL' and str(row.get('coin_mayhem'))!='True'
```

