# Playbook: sneakky

Made by: agent, without copytrading columns. 23 turns, $1.07.

## What the agent found

### In one sentence
sneakky does not snipe new launches and does not copytrade: it buys coins that already took off, usually graduated or close to it (market cap of 100+ SOL, 100+ holders, supply spread out), at a moment when SOL is pouring in and the price has risen over the last 30 seconds. Its buys are large, typically 5–12 SOL each.

### The coins it buys
- **Already big.** Market cap is 100 SOL or more in 89% of its buys vs 20% of skipped coins; the median is 419 SOL vs 30 SOL. It never bought anything under 28 SOL (0% of its buys vs 55% of skipped coins).
- **Graduated or nearly.** Bonding curve 80%+ full or already on PumpSwap: 82% of its buys vs 19% of skipped coins. Already on PumpSwap: 68% vs 17%.
- **Widely held.** 100+ holders: 82% vs 15% (median 397 vs 4).
- **Already pumped.** Price more than 1.2× above its first trade (up 120%+): 94% vs 24% (median 12× vs flat).
- **Never mayhem mode.** 0% of its buys vs 19% of skipped coins.
- **Launch tool (weak sign).** Third-party tools are favoured: metadata.j7tracker.io 35% vs 19%, meta.uxento.io 9% vs 5%, and pump.fun's own site (ipfs.io) 38% vs 61%. As a playbook sign this lowered validation, so it is a side effect of which coins become runners, not a rule.
- **Socials (weak sign).** It has a Twitter link 84% of the time vs 63% (tweet 57% vs 46%, profile 27% vs 16%). Website or telegram doesn't matter (telegram is empty for 98% of buys vs 96% of skipped). A Twitter sign also lowered validation.
- **Launch (weak sign, and it follows from being a runner).** 5+ launch-block snipers 30% vs 14%; 17+ buys in the first 5 seconds 47% vs 22%; dev buy under 0.1 SOL only 8% vs 27%.
- **Names.** Plain meme and news themes (Robot Olympics, Pokemon, MCP, Blue Elephant). It buys whichever copy is running, often a repeat of an existing ticker: 13+ same-ticker launches in the last 6 hours for 30% of its buys vs 22% of skipped coins. Vamps of an earlier runner are no more likely to be bought (`vamp_rising_similar` > 0: 22% vs 29%).

### Who it copies
It does not copytrade.
- Across the training window it bought right behind about 203 big buys (0.5+ SOL), out of 30.5 million big buys in total. On average it was 0.75 slots behind, and 25% of those were in the same block.
- Follow rates rise with buy size, which is what reacting to heavy buying looks like, not following a list. The lift against big buys in general is 0.76 for 0.5–1 SOL buys, 1.57 for 2–5 SOL and 2.68 for 5+ SOL.
- Only two wallets come up more than a couple of times:
  - 2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M (unnamed): 8 of its 53 big buys followed (15%), always in the same block, about 10 places behind.
  - 777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983 (unnamed): 4 of 20 (20%), same block, about 7 places behind.

  Those 12 buys are under 10% of its 161 buys, too few to call a follow list. They may be co-buyers on the same runners rather than leaders.
- The `lead_*` columns don't exist in this dataset, so I couldn't measure the share of buys that land right behind another wallet.
- No sign in the playbook depends on same-block trades.

### When it buys
- **Buying in the last 30 seconds.** 5+ SOL bought: 80% of its buys vs 14% of skipped coins (median 34 SOL vs 0.02 SOL).
- **Last 5 seconds.** At least one buy: 85% vs 29%.
- **Last trade.** Under 2 seconds ago: 80% vs 24%.
- **Price direction.** Up over the last 30 seconds: 68% vs 24%. Up 20% or more: 34% vs 4%.
- **Coin age.** It tends to buy older coins: 55% of its buys are over 22 minutes old vs 22% of skipped coins, and only 7% are under about a minute old vs 27%.
- **Quiet buys.** About 20% of its buys come with little recent buying: old graduated runners with thousands of buyers, bought while quiet. The playbook misses most of these.

### What it avoids
- **Mayhem-mode coins:** none bought.
- **Coins with most of the supply in a few wallets, or a dev who bought out the curve.** Among coins worth 100+ SOL, top-10 holders own over 94% for 0% of its buys vs 36% of skipped coins; 258+ SOL bought in the first second for 1% vs 36%. These are often 85 SOL dev buys at launch.
- **Fresh, flat coins:** curve under 8% for 0% of its buys vs 55% of skipped coins.
- **USDC-priced coins:** 1% vs 4%.

### Traits that don't matter
These made little or no difference: description length, website, telegram, name length, creator history (prior coins or past hits), coins from creators it bought before (14% vs 5%, too rare), tweet authors it bought before, metas (`meta_*` / `trend_*`), and the hour or day it trades.

### The playbook
The playbook takes the top-scoring coin of each moment. Ties go to the coin with more SOL bought in the last 30 seconds (`tape_sol_in_30s`).

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Market cap 100+ SOL | 3 | 89% | 20% |
| 100+ holders | 2 | 82% | 15% |
| 5+ SOL bought in the last 30 s | 2 | 80% | 14% |
| Spread supply: top-10 holders own under 90% and under 100 SOL bought in the first second | 2 | 96% | 89% |
| Price up over the last 30 s | 1 | 68% | 24% |
| Price up 20%+ over the last 30 s | 1 | 34% | 4% |
| Curve 80%+ full or on PumpSwap | 1 | 82% | 19% |
| Not mayhem mode | 1 | 100% | 81% |

**Thresholds** (maximum score 13):
- Each coin alone counts as a buy at a score of 11 or more.
- One pick per moment: the playbook takes the top-scoring coin at a score of 1 or more.

**Scores (submitted as final):**

| | F1 | Precision | Recall |
|---|---|---|---|
| Validation, each coin alone | 0.806 | 0.78 | 0.83 |
| Validation, one pick per moment | 0.943 | — | — |
| Fit, each coin alone | 0.68 | — | — |
| Fit, one pick per moment | 0.75 | — | — |

The bar to beat (the simple learner's first checklist) scored 0.677 and 0.829 on validation.

### Left unexplained and caveats
- **Several runners at once.** When a moment has two or three coins that all fit the profile, the playbook picks the wrong one in about 25% of the rows I explored (41 of 161 moments). The wrong picks have less recent flow (16 vs 45 SOL in 30 s) and flatter prices. XGBoost picks the bought coin in 84% of moments against 75% for the playbook, so some finer ranking signal remains.
- **Quiet buys.** About 20% of its buys come with little recent buying. These may come from off-chain triggers such as social posts or alerts, which this data can't see.
- **Small validation.** The validation part has only about 35 moments, so one moment moves the one-pick F1 by about 0.03. Several variants I tried scored within that noise, so I kept the simplest one.
- **Comparison set.** Skipped coins are younger and mostly dead launches. Much of the profile, such as market cap and holders, separates runners from fresh launches more than it explains the wallet's taste among runners.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| mcap100 (3 points) | market cap >= 100 SOL | 0.3873 | 0.9483 | 4.2606 | 0.3116 | 0.9031 |
| holders100 (2 points) | 100+ holders | 0.3597 | 0.8621 | 3.9568 | 0.3571 | 0.8418 |
| flow30 (2 points) | 5+ SOL bought in last 30s | 0.3622 | 0.7931 | 3.9843 | 0.3804 | 0.8112 |
| up30 (1 point) | price up in last 30s | 0.2143 | 0.6207 | 2.3571 | 0.2146 | 0.6735 |
| pump30 (1 point) | price up 20%+ in last 30s | 0.4444 | 0.2759 | 4.8889 | 0.4452 | 0.352 |
| curve (1 point) | curve 80%+ or graduated | 0.3655 | 0.9138 | 4.0207 | 0.3028 | 0.8418 |
| nomayhem (1 point) | not mayhem | 0.1103 | 1.0 | 1.2129 | 0.1101 | 1.0 |
| organic (2 points) | spread supply: top10 under 90% and under 100 SOL bought in first second | 0.0957 | 0.9655 | 1.053 | 0.099 | 0.9694 |
| **a score of 11 or more** | | **0.7091** | **0.6724** | 7.8 | 0.7158 | 0.6939 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.7069** | **0.7069** | 7.7759 | 0.7806 | 0.7806 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3276**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9656, picks the bought coin 0.8621 of the time.

## Exact rules

Feature `score6`: 

```python
def feature(row):
    s=0
    v=row.get('tape_mcap_sol') or 0
    if v>=100: s+=3
    if (row.get('holders') or 0)>=100: s+=2
    if (row.get('tape_sol_in_30s') or 0)>=5: s+=2
    t=row.get('tape_secs_since_last_trade')
    if t is not None and t<2: s+=1
    c=row.get('tape_change_30s')
    if c is not None and c>0: s+=1
    if c is not None and c>=0.2: s+=1
    p=row.get('tape_curve_progress') or 0
    if row.get('tape_on_amm') or p>=0.8: s+=1
    if not row.get('coin_mayhem'): s+=1
    tt=row.get('holders_top10_share'); l=row.get('launch_sol_in_1s')
    if tt is not None and tt<0.9 and (l is None or l<100): s+=2
    return s
```

Rule `mcap100`: market cap >= 100 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=100
```

Rule `holders100`: 100+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=100
```

Rule `flow30`: 5+ SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=5
```

Rule `up30`: price up in last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>0
```

Rule `pump30`: price up 20%+ in last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.2
```

Rule `curve`: curve 80%+ or graduated

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return bool(row.get('tape_on_amm')) or (v is not None and v>=0.8)
```

Rule `nomayhem`: not mayhem

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `organic`: spread supply: top10 under 90% and under 100 SOL bought in first second

```python
def rule(row):
    t=row.get('holders_top10_share')
    l=row.get('launch_sol_in_1s')
    return t is not None and t<0.9 and (l is None or l<100)
```

