# Playbook: tried

Made by: agent, without offchain columns. 17 turns, $0.61.

## What the agent found

### In one sentence
This wallet is a momentum buyer, not a new-pair sniper: it buys a coin that has already proven itself, meaning a market cap of 50+ SOL, SOL still pouring in during the last few seconds, usually launched with a third-party tool by a creator whose earlier coins filled their curve. It lands right behind a big buy, but never behind any particular wallet.

### The coins it buys
All figures are from the training part (101 buys, 1,009 skipped coins).
- **Already big:** 93% of its buys had a market cap of 52+ SOL and were 39%+ along the curve, vs 18% of skipped coins. 46% of its buys had already graduated to PumpSwap, vs 10% of skipped.
- **Busy right now:** 77% of its buys had 2.4+ SOL come in during the last 5 seconds, vs 5% of skipped. 91% had 5+ SOL in the last 30 seconds, vs 14%. 91% had a trade in the last second, vs 25%. 92% had 20+ holders, vs 18%.
- **Creator with a track record:** 88% of its buys came from a creator with at least one earlier coin that filled its curve, vs 42% of skipped. 51% came from creators with 10+ such coins, vs 12%. 57% came from creators with 280+ earlier launches, vs 22%.
- **Launch tool:** only 13% of its buys came from pump.fun's own site (ipfs.io), vs 60% of skipped coins.
  - J7 Tracker: 42% vs 18%.
  - Smaller tools (rapidlaunch, extraction.live, sdfgsdfsdf.uk, fast-ipfs): about 7% of buys each, vs 1–2% of skipped.
  - Uxento: 8% vs 6%.
  - This still matters among coins that are already busy: 85% of those buys used a third-party tool, vs 47% of the busy coins it skipped.
- **Real launch money:** the creator bought 1+ SOL at launch in 92% of its buys, vs 46% of skipped. 87% of its buys had launch snipers, vs 50% of skipped.
- **Bots waiting:** 67% of its buys had 1,000+ failed transactions from bots, vs 17% of skipped.
- **Known wallets already in:** 39% of its buys, vs 3% of skipped. These were cented (12% vs 0.6%), decu (9% vs 0.9%), truno (5%) and fhbh_copybot (4%).
- **Names in a wave:** 69% of its buys had 3+ similar names launched in the last hour, vs 32% of skipped. 73% had an exact or near-exact name twin in the last 6 hours, vs 45%. The names are news or tweet phrases launched many times over ("The Five Survivors", "Digital Goods Media" with 11 copies, "Social Coin"). It buys whichever copy is winning, not necessarily the original.
- **Cashback on:** 55% of its buys vs 34% of skipped. This is a weaker signal.

### Who it copies
It buys right behind other wallets' buys, but it is not following a fixed list.
- 46% of its buys land in the same block as an earlier buy, vs 4% of skipped coins, and another 28% land in the next block.
- In 69% of its buys there was a buy of 0.5+ SOL in the 2 seconds before, vs 4% of skipped coins:
  - 0.5–2 SOL: 37% of buys
  - 2–5 SOL: 25%
  - 5+ SOL: 8%
- In the same block, its place behind the earlier buy varies from 1 to more than 1,000.
- **No list of leaders:**
  - It followed 365 different wallets, and none more than 5 times.
  - The best-looking pair (28kX8M…, 4 of 7 big buys followed, and 9YkzUh…, 3 of 5) is too few trades to call a list.
  - The study's "followed before" count was 0 for every row.
  - The follow rate rises only modestly with size: about 1.9 times the average for 2–5 SOL buys.
- So it reacts to any big flow on a hot coin. The same-block signals are the bot-speed part of this; a person couldn't see them in time.

### When it buys
- It buys in the middle of a surge: the price is up over the last 30 seconds in 56% of its buys, vs 15% of skipped coins.
- Age doesn't decide it. 45% of its buys were on coins older than 5 minutes (vs 23% of skipped), but 21% were under 32 seconds old.
- The trigger is flow, not age: SOL bought in the last 5 seconds was the strongest single column in the XGBoost model, which picks the bought coin at 86% of its moments.

### What it avoids
- Mayhem-mode coins: 0% of its buys vs 22% of skipped.
- Coins priced in another token, such as USDC: 0% vs 3.7%.
- Quiet coins. It almost never buys with nothing traded in the last 5 seconds (5% of buys vs 71% of skipped) or under 28 SOL market cap (1% vs 28%).
- Brand-new creators with no earlier coins: 7% of buys vs 26% of skipped.

### Traits that don't matter
- Name and ticker length, and hour of day, made no difference.
- Being a vamp of a coin that took off made no difference either (vamp_rising_similar > 0 in 25% of buys vs 28% of skipped).
- I couldn't check the socials family (Twitter link kind, website, telegram, description) because those columns weren't in the data.

### The playbook
All four rules require a market cap of 50+ SOL.
1. **Momentum on a coin from a launch tool:** launched with a third-party tool (not pump.fun's own site), and 2+ SOL bought in the last 5 seconds. Precision 77%, recall 67%.
2. **Proven creator, still hot:** the creator has filled at least one curve before, 5+ SOL came in over the last 30 seconds, and the last trade was within 1 second. Precision 78%, recall 75%.
3. **Big buy just landed:** a 1+ SOL buy in the last 2 seconds, on a coin from a creator who has filled a curve before. Precision 87%, recall 51%. At bot speed, this one depends on near-same-block timing.
4. **A known wallet is already in:** cented, decu, truno or a similar listed wallet has bought. Precision 76%, recall 38%.

Together the four rules have 70% precision and catch 82% of buys (lift 7.7, F1 0.75). This playbook is submitted as final; its held-out score isn't shown here.

### Left unexplained and caveats
- **Missed buys:** 18% of buys fit no rule. Most are either very fresh launches (7–10 seconds old, about 3 SOL dev buy, proven creator, under 50 SOL market cap) or quiet graduated coins it bought at 80–230 SOL market cap with little recent flow. A separate "fresh launch from a proven creator" rule only reached 27% precision, so I left it out.
- **Busy coins it skips:** most false positives are rival hot coins at the same moment, often copies of the same name. Nothing in the data shows why it picks one copy over another.
- **Sample size:** with only 101 buys, the known-wallet and launch-tool shares rest on small counts.
- **No socials data:** the Twitter-link question is unanswered.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| 1_tool_momentum | third-party launch tool, mcap>=50 SOL, 2+ SOL bought in last 5s | 0.68 | 0.4146 | 7.48 | 0.7727 | 0.6733 |
| 2_proven_creator_hot | creator filled 1+ curve before, mcap>=50, 5+ SOL in 30s, trade within last 1s | 0.6667 | 0.5366 | 7.3333 | 0.7755 | 0.7525 |
| 3_big_buy_trigger | mcap>=50, a 1+ SOL buy in last 2s, creator filled 1+ curve | 0.6923 | 0.2195 | 7.6154 | 0.8667 | 0.5149 |
| 4_known_wallet_in | a known wallet (cented/decu/truno/...) already bought, mcap>=50 | 0.5 | 0.2195 | 5.5 | 0.76 | 0.3762 |
| **any rule** | | **0.5833** | **0.6829** | 6.4167 | 0.6975 | 0.8218 |

Buys no rule explains (held-out): **0.3171**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9874, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'storage.googleapis.com')
```

Feature `prev_gap`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s==0: return 'same block'
    if s<=1: return 'next block'
    if s<=5: return '2-5 blocks'
    return '6+ blocks'
```

Feature `big_lead_size`: 

```python
def feature(row):
    b=row.get('lead_big_sol')
    if b is None: return 'none in 2s'
    if b<0.5: return '<0.5'
    if b<2: return '0.5-2'
    if b<5: return '2-5'
    return '5+'
```

Rule `1_tool_momentum`: third-party launch tool, mcap>=50 SOL, 2+ SOL bought in last 5s

```python
def rule(row):
    return row.get('third_party_host') and (row.get('tape_mcap_sol') or 0)>=50 and (row.get('tape_sol_in_5s') or 0)>=2
```

Rule `2_proven_creator_hot`: creator filled 1+ curve before, mcap>=50, 5+ SOL in 30s, trade within last 1s

```python
def rule(row):
    return (row.get('creator_prior_completed') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=50 and (row.get('tape_sol_in_30s') or 0)>=5 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=1
```

Rule `3_big_buy_trigger`: mcap>=50, a 1+ SOL buy in last 2s, creator filled 1+ curve

```python
def rule(row):
    return (row.get('tape_mcap_sol') or 0)>=50 and (row.get('lead_big_sol') or 0)>=1 and (row.get('creator_prior_completed') or 0)>=1
```

Rule `4_known_wallet_in`: a known wallet (cented/decu/truno/...) already bought, mcap>=50

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=50
```

