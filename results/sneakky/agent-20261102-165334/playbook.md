# Playbook: sneakky

Made by: agent. 17 turns, $0.71.

## What the agent found

### In one sentence
sneakky doesn't buy fresh launches: it buys coins that have already run, typically between 100 and 10,000 SOL market cap with 70+ holders, often already graduated to PumpSwap. It buys while they are being bought hard, and it favours coins made with J7 Tracker or uXento, coins with a tweet link, and coins that tracked wallets (decu, cented, 9qz7) already hold. It also copies two specific wallets now and then, landing in the same block as them.

### The coins it buys
All figures below are from the training part: 196 buys and 1,960 skipped coins.
- **Already pumped:**
  - 89% of its buys were up 2.5× or more from their first price, vs 19% of skipped coins.
  - 88% had a market cap above 115 SOL, vs 19%.
  - 89% had more than 73 holders, vs 18%.
  - 82% had curve progress above 0.83, vs 19%, and 71% had already graduated to PumpSwap, vs 18%.
  - It is not a young-coin buyer: 54% of its buys were older than 21 minutes, vs 22% of skipped coins.
- **Market cap sweet spot:** among coins above 100 SOL, it buys the 235–11,000 SOL range. 76% of its buys fall there vs 38% of skipped coins, and only 3% of its buys are above 11,000 SOL, vs 35%.
- **Tracked wallets already in:** 45% of its buys already had a buyer from the known wallet list, vs 7% of skipped coins.
  - decu: 10% vs 1%
  - cented: 10% vs 0.7%
  - 9qz7: 8% vs 1.5%
  - truno and fhbh_copybot appear less often.
  - These buys usually came minutes earlier, not seconds, so this is "smart money holds it", not copying.
- **Launch tool:**
  - J7 Tracker: 33% of buys vs 18% of skipped coins.
  - uXento: 8% vs 5%.
  - rapidlaunch: 4% vs 1.5%.
  - pump.fun's own site (ipfs.io): 40% vs 63%.
- **Twitter link:**
  - A specific tweet: 57% of buys vs 44% of skipped coins.
  - A profile: 24% vs 16%.
  - No link: 17% vs 38%.
  - A website link: 64% vs 42%.
- **Launch strength:**
  - 5 or more snipers: 29% of buys vs 13% of skipped coins.
  - 24 SOL or more in the first 5 seconds: 42% vs 23%.
  - Dev buy of 1 SOL or more: 69% vs 48%.
  - But launches with more than 100 SOL in the first 5 seconds are avoided (see below).
- **Creator:** a creator with 12 or more earlier coins that filled their curve: 22% of buys vs 12% of skipped coins.
- **Priced in the pump token (pumpCm…):** 6% of buys vs 1.6% of skipped coins, a small edge.

### Who it copies
Mostly it doesn't.
- **Overall:** across all big buys (0.5 SOL or more), the follow rate is near zero. It rises with size: 2.6× the average for buys of 5 SOL or more, and 0.8× for buys of 0.5–1 SOL. That pattern means it reacts to big buys in general, not to a list.
- **Just before its buys:**
  - 27% of its buys had another buy in the same block just ahead, vs 3.5% of skipped coins.
  - 77% came within 7 blocks of the previous trade, vs 20%.
  - 36% had a buy of 1 SOL or more in the 2 seconds before, vs 3%.
  - Most of this reflects busy coins, not a leader.
- **Two real leaders:**
  - 2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M (unnamed): followed 8 of its 54 big buys (15%). Every time it landed in the same block, about 10 places behind, after buys of 1–5 SOL. These are often small fresh coins of 30–120 SOL market cap.
  - 777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983 (unnamed): followed 4 of its 20 big buys (20%), also same block, about 7 places behind.
  - Together they explain about 5% of its buys. Being same-block, this is bot behaviour a person couldn't see in time.

### When it buys
It buys into live momentum:
- 82% of its buys had 4.85 SOL or more come in over the last 30 seconds, vs 14% of skipped coins.
- 63% had 2 SOL or more in the last 5 seconds, vs 6%.
- 66% had the price rising over the last 30 seconds, vs 17%.
- It usually buys after a pullback from the peak: 49% were 1–29% below their high, vs 23%.
- Age doesn't matter once a coin is a runner. Among those, buys are spread evenly from 1 minute to 1 day old.

### What it avoids
- Mayhem-mode coins: 0% of its buys vs 19% of skipped coins.
- Flat, unbought coins: 0% of buys sit within ±4% of the first price, vs 27% of skipped coins.
- Coins with fewer than 6 holders.
- Coins launched with no snipers: 15% of buys vs 45%.
- Dev buys under 0.1 SOL: 8% vs 27%.
- Mega-caps above 11,000 SOL market cap.
- Launches with more than 100 SOL in the first 5 seconds.
- Coins with no metadata host.
- USDC-priced coins: 1% vs 4%.

### Traits that don't matter
Telegram links, description length, name and ticker length or style, metas and same-ticker trends (only a slight lean), vamps (slightly avoided), creator launch rate in the last 24 hours, and the tweet author's history. The name similarity tool showed no clear theme.

### The playbook
Precision is the share of a rule's picks the wallet actually bought; recall is the share of all its buys the rule catches. All figures are on the training part. In every rule, a "runner" means a market cap of 100–10,000 SOL and 70+ holders.
1. **Hot runner:** a runner with 10+ SOL bought in the last 30 seconds, a normal launch (under 100 SOL in the first 5 seconds) and a metadata host. Precision 76%, recall 55%.
2. **Pumping runner:** a runner whose price is up 10%+ in the last 30 seconds. Precision 75%, recall 42%.
3. **Smart money in:** a runner that a known wallet (decu, cented, 9qz7, truno…) already bought. Precision 67%, recall 39%.
4. **Third-party tool + tweet:** a runner launched with a third-party tool (J7 Tracker, uXento, rapidlaunch…) that links to a specific tweet. Precision 61%, recall 35%.
5. **Copy leader (same-block, bot only):** the last buy, or the biggest buy in the last 2 seconds, was by 2NxsrG… or 777ADin…. Precision 100%, recall 5% (9 of 9 cases).

Any rule firing: precision 65%, recall 78%, lift 7.2. I submitted this as the final playbook; I don't have its held-out score.

### Left unexplained and caveats
- **Missed buys:** 22% of its buys fit no rule. Most are early coins still on the curve, at 30–100 SOL market cap, with active buying. I tried a rule for those, but its precision was only 14% (8 of 56), so I left it out.
- **Small samples:** the copy rule rests on just 9 rows and two wallets, and those leaders could change.
- **Leaky column:** the `lead_*_followed` columns are counted over the training period only, so I used fixed wallet addresses instead.
- **The comparison is skewed:** skipped coins are a sample of young, mostly dead launches. Some of the runner signal is simply "this coin is alive", which explains why the tree model reaches 0.97 AUC.
- **Known wallets:** these are holdings from minutes earlier, not a timing trigger.
- **Buy size:** its usual buy is large, about 10 SOL.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_runner | mcap 100-10000 SOL, 70+ holders, 10+ SOL bought in last 30s, normal launch (<100 SOL in first 5s, has metadata host) | 0.7556 | 0.5862 | 8.3111 | 0.7606 | 0.551 |
| pumping_runner | mcap 100-10000 SOL, 70+ holders, price up 10%+ in last 30s | 0.6071 | 0.2931 | 6.6786 | 0.7523 | 0.4184 |
| known_in_runner | mcap 100-10000 SOL, 70+ holders, a known wallet (decu, cented, 9qz7, truno...) already bought | 0.561 | 0.3966 | 6.1707 | 0.6726 | 0.3878 |
| tool_tweet_runner | mcap 100-10000 SOL, 70+ holders, launched via third-party tool with a tweet link | 0.5946 | 0.3793 | 6.5405 | 0.6053 | 0.352 |
| copy_leader | bot signal: last or biggest recent buy was by 2NxsrG... or 777ADin... | 1.0 | 0.0172 | 11.0 | 1.0 | 0.0459 |
| **any rule** | | **0.5921** | **0.7759** | 6.5132 | 0.6524 | 0.7755 |

Buys no rule explains (held-out): **0.2241**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Feature `runner`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    h = row.get('holders') or 0
    return 100 <= m <= 10000 and h >= 70
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('', 'ipfs.io')
```

Feature `behind_leader`: 

```python
def feature(row):
    L = ('2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M', '777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983')
    buyers = row.get('who_buyers_30s') or ''
    return row.get('lead_prev_wallet') in L or row.get('lead_big_wallet') in L
```

Feature `leader_in_30s`: 

```python
def feature(row):
    buyers = row.get('who_buyers_30s') or ''
    return ('2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M' in buyers) or ('777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983' in buyers)
```

Feature `runner2`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    h = row.get('holders') or 0
    return 100 <= m <= 10000 and h >= 70 and (row.get('launch_sol_in_5s') or 0) < 100 and bool(row.get('coin_launch_host'))
```

Rule `hot_runner`: mcap 100-10000 SOL, 70+ holders, 10+ SOL bought in last 30s, normal launch (<100 SOL in first 5s, has metadata host)

```python
def rule(row):
    return row.get('runner') and (row.get('tape_sol_in_30s') or 0) >= 10 and (row.get('launch_sol_in_5s') or 0) < 100 and bool(row.get('coin_launch_host'))
```

Rule `pumping_runner`: mcap 100-10000 SOL, 70+ holders, price up 10%+ in last 30s

```python
def rule(row):
    return row.get('runner') and (row.get('tape_change_30s') or 0) >= 0.1
```

Rule `known_in_runner`: mcap 100-10000 SOL, 70+ holders, a known wallet (decu, cented, 9qz7, truno...) already bought

```python
def rule(row):
    return row.get('runner') and (row.get('who_known_buyers') or 0) >= 1
```

Rule `tool_tweet_runner`: mcap 100-10000 SOL, 70+ holders, launched via third-party tool with a tweet link

```python
def rule(row):
    return row.get('runner') and row.get('third_party_tool') and row.get('info_twitter_kind') == 'tweet'
```

Rule `copy_leader`: bot signal: last or biggest recent buy was by 2NxsrG... or 777ADin...

```python
def rule(row):
    return row.get('behind_leader')
```

