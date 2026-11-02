# Playbook: tried

Made by: agent. 11 turns, $0.50.

## What the agent found

### In one sentence
This wallet buys news coins that already have momentum: coins launched from a tweet through a third-party launch tool (mostly J7 Tracker) by a creator whose earlier coins filled their curve. It buys while 2+ SOL a second is coming in and market cap is already above 50 SOL, often right behind a cluster of other buyers. It doesn't copy a fixed list of wallets.

### The coins it buys
Training data: 101 buys and 1,009 skipped coins.
- **Already moving.** The traits below describe the moment, not the coin, but they separate buys from skips most strongly:
  - Market cap of 52 SOL or more (curve at least 39% done): 93% of its buys vs 18% of skipped coins.
  - 5.4 SOL or more bought in the last 30 seconds: 91% vs 14%.
  - 10 or more buyers in the last 30 seconds: 88% vs 14%.
  - 14 or more wallets with failed buy transactions on the coin: 83% vs 14%.
  - Already graduated to PumpSwap: 46% vs 10%.
- **Launched from a tweet:** 86% vs 49%. Profile links are 5% vs 12%, and no Twitter link at all is 6% vs 38%. Most bought tweets were very fresh: 33% of buys were posted under 5 seconds before the coin was created (or after it), vs 11%.
- **Third-party launch tool:** 83% vs 36%.
  - J7 Tracker: 42% vs 18%.
  - Smaller tools together (rapidlaunch, extraction.live, sdfgsdfsdf.uk, fast-ipfs): 24% vs 5%. Each of these is bought 29–39% of the time it appears.
  - pump.fun's own site (ipfs.io): only 13% vs 60%.
- **Proven, high-volume creator:**
  - At least one earlier coin that filled its curve: 88% vs 42%. Ten or more such coins: 50% vs 12%.
  - 280 or more earlier launches: 57% vs 22%.
  - A creator whose coins it had bought before: 30% vs 6%.
- **Big launch:**
  - The creator spent more than 1 SOL on its own launch buy: 92% vs 46%.
  - 18 SOL or more came in during the first 5 seconds: 75% vs 20%.
  - At least one sniper in the launch block: 87% vs 50%.
- **A tracked wallet already in:** 39% vs 3%. The names are cented (12% vs 0.6%), decu (9% vs 0.9%), truno and fhbh_copybot.
- **Part of a news meta, and it buys inside the race.** 46% of buys had 12 or more coins with the same ticker in the last 6 hours, vs 19% of skipped coins. In the examples I looked at, it bought one of many same-name copies launched within the same minute (16 TRENCHLANA, 4 XPA, two "Jewcoin" bought 18 seconds apart). It picks whichever copy draws the money, not necessarily the first one.
- **Other launch options:** cashback was on for 55% vs 34%.

### Who it copies
- It doesn't follow a fixed list of wallets. The leaders tool found 365 different wallets it bought behind at least once. The most-followed wallets (F53Y9s…, 9NYThJ…, GLLth2…, FJ7R3W…) were followed only 5 times each, out of about 1,225 big buys each (0.4%).
- How often it buys behind any big buy rises a little with size: 0.66× the average rate for 0.5–1 SOL buys, 1.05× for 1–2 SOL and 1.86× for 2–5 SOL.
- What it reacts to is a crowd buying:
  - The previous buy on the coin landed within one block: 73% of buys vs 9% of skipped coins.
  - That previous buy was in the same block: 46% vs 4%, typically hundreds of places behind (the leaders tool averages about 390).
  - Someone bought 1+ SOL in the 2 seconds before: 58% vs 2%. The biggest buy in that window was usually 2–5 blocks earlier.
- Same-block buys are a copy-bot signal; a person couldn't see them in time. My playbook does not use them.

### When it buys
- In the middle of a burst: 2+ SOL in the last 5 seconds (77% of buys vs 5% of skipped coins), with a trade in the same second (85% vs 58%, among already-active coins).
- Price rising over the last 30 seconds: 56% vs 15%. Drawdown from the peak under 27%: 47% vs 23%.
- Age is not a trigger. Buys are spread from 5 seconds to more than 20 hours, and 45% come after 5 minutes (vs 23% of skipped coins). Skipped coins are not systematically older here.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 22% of skipped coins.
- Coins priced in another token, such as USDC: 0% vs 4%.
- Quiet coins under 50 SOL market cap with nothing traded in the last 5 seconds.
- pump.fun-site launches with no socials, and creators with no completed coins.
- Long descriptions over 45 characters: 6% vs 17%.

### Traits that don't matter
Name and ticker length, vamp flags (72% vs 70% with none), Telegram, website, hour of day and its own recent buying pace made no difference.

### The playbook
Scored on the training part; the final submission's held-out score was not shown to me. Together the four rules have 68% precision and 88% recall, about 7.5× better than chance.
1. **Hot tool or tweet coin:** launched with a third-party tool or from a tweet, not mayhem mode, 2+ SOL bought in the last 5 seconds, market cap 50+ SOL. Precision 72%, recall 75%.
2. **Tweet coin from a proven creator:** tweet link, the creator has filled the curve at least once before, 5+ SOL bought in the last 30 seconds, market cap 50+ SOL. Precision 76%, recall 71%.
3. **A tracked wallet is in:** one of cented, decu, truno or fhbh_copybot has bought, market cap 50+ SOL, 1+ SOL bought in the last 30 seconds. Precision 84%, recall 38%.
4. **A creator it has bought before:** it has bought this creator's coins before, 3+ SOL bought in the last 30 seconds, market cap 40+ SOL. Precision 82%, recall 28%.

### Left unexplained and caveats
- **Unexplained buys:** 12% of buys fit no rule. Some are quiet relaunches of older coins, and one is a 0-second buy of a pump.fun-site coin with no socials.
- **Hot coins it passes on:** about 30% of hot, tool-launched tweet coins weren't bought. Most of these sat next to a hotter coin at the same moment, so it seems to pick the single hottest coin. Fixed thresholds can't fully capture that.
- **Copy signal:** about half its buys land in the same block as other buyers, which looks like a bot reacting to flow. Any rule built on that signal couldn't be followed by a person in time.
- **Stability:** the launch-tool domains change often (several one-off .uk hosts), so the "third-party tool" group may need refreshing. The known-wallet list may also go stale.
- **Small sample:** with 101 buys, the numbers for smaller groups (individual tools, individual tracked wallets) are noisy.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| A_hot_tool_or_tweet | third-party tool or tweet link; 2+ SOL in last 5s; mcap>=50 | 0.7188 | 0.561 | 7.9062 | 0.7238 | 0.7525 |
| B_tweet_proven_flow30 | tweet link, creator with 1+ completed coin, 5+ SOL in last 30s, mcap>=50 | 0.7037 | 0.4634 | 7.7407 | 0.7579 | 0.7129 |
| C_known_wallet_in | a tracked KOL bought; mcap>=50; 1+ SOL in last 30s | 0.6364 | 0.1707 | 7.0 | 0.8444 | 0.3762 |
| D_repeat_creator | creator it bought before, active flow | 0.8462 | 0.2683 | 9.3077 | 0.8235 | 0.2772 |
| **any rule** | | **0.6829** | **0.6829** | 7.5122 | 0.6846 | 0.8812 |

Buys no rule explains (held-out): **0.3171**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'storage.googleapis.com')
```

Feature `hot_5s`: 

```python
def feature(row):
    return (row.get('tape_sol_in_5s') or 0) >= 2 and (row.get('tape_mcap_sol') or 0) >= 50
```

Feature `proven_creator`: 

```python
def feature(row):
    return (row.get('creator_prior_completed') or 0) >= 1
```

Feature `prev_buy_within_1slot`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    return s is not None and s <= 1
```

Feature `big_buy_1sol_2s`: 

```python
def feature(row):
    return (row.get('lead_big_sol') or 0) >= 1
```

Rule `A_hot_tool_or_tweet`: third-party tool or tweet link; 2+ SOL in last 5s; mcap>=50

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    tool = h not in ('ipfs.io','','storage.googleapis.com')
    return (tool or row.get('info_twitter_kind')=='tweet') and (row.get('tape_sol_in_5s') or 0)>=2 and (row.get('tape_mcap_sol') or 0)>=50 and not row.get('coin_mayhem')
```

Rule `B_tweet_proven_flow30`: tweet link, creator with 1+ completed coin, 5+ SOL in last 30s, mcap>=50

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('creator_prior_completed') or 0)>=1 and (row.get('tape_sol_in_30s') or 0)>=5 and (row.get('tape_mcap_sol') or 0)>=50
```

Rule `C_known_wallet_in`: a tracked KOL bought; mcap>=50; 1+ SOL in last 30s

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=50 and (row.get('tape_sol_in_30s') or 0)>=1
```

Rule `D_repeat_creator`: creator it bought before, active flow

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('tape_sol_in_30s') or 0)>=3 and (row.get('tape_mcap_sol') or 0)>=40
```

