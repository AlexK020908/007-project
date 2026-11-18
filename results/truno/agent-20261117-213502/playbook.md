# Playbook: truno

Made by: agent. 26 turns, $1.43.

## What the agent found

### In one sentence
truno is a fast, bot-like buyer of pump.fun coins that link a fresh tweet. It buys them in their first seconds, once the coin is already roughly 15–65% along its bonding curve with a crowd piling in, and it strongly favours creators whose coins it has bought before. It does not copy a fixed list of wallets.

### The coins it buys
(All figures come from 35,592 explored rows: 3,270 buys and 32,322 skipped coins.)
- **Already hot on the curve (strongest trait).** Curve progress was at least 0.14 for 97.5% of its buys vs 17.7% of skipped coins (median 0.49 vs 0.016). It had 8 or more buyers in the last 30 s for 96% vs 18%. Market cap was above 40 SOL for 93% vs 18%. It had 7 or more holders for 95% vs 16%.
- **The Twitter link is a specific tweet:** 94.5% vs 39.8%. It almost never buys coins with no Twitter link (1.5% vs 46.5%) or a profile link (3.1% vs 12.9%). The tweet is fresh: posted less than 60 s before the coin (or after it) for 80% vs 21%.
- **Creators it has bought from before:** 72% vs 13%. For 32% of its buys it had already bought 12 or more of that creator's coins, vs 3% of skipped coins. Creators are serial launchers: 47% of buys come from creators with more than 290 earlier coins, vs 23%. A brand-new creator wallet appears in only 8% of buys vs 39% among the hot coins.
- **Third-party launch tools rather than pump.fun's own site:** 83% vs 33%. By tool: j7tracker 45.5% vs 16.2%, uxento 15.6% vs 5.1%, rapidlaunch 4.0% vs 1.5%, fast-ipfs 4.3% vs 0.3% (58% of fast-ipfs coins were bought). ipfs.io (pump.fun's own site) is only 16% vs 66%.
- **Big buy by the creator at launch:** at least 1.5 SOL for 88% vs 29%; at least 2.96 SOL for 76% vs 20%.
- **A busy launch:** 4 or more snipers in the launch block for 46% vs 10%. 15 or more buyers in the first 5 s for 60% vs 9%.
- **Bots waiting on the coin:** 10 or more wallets with failed transactions for 67% vs 8%.
- **Never mayhem mode:** 0% of buys vs 30% of skipped coins. The cashback option is on for 40% vs 17%.
- **Known wallets already in:** 22.6% vs 1.5%. The main ones are decu (8.4% vs 0.14%), cented (5.4% vs 0.3%), 9qz7 and fhbh_copybot.

### Who it copies
- **No fixed list of wallets.** Its follow rate after big buys (0.5 SOL or more) is about 0.0001 for every wallet. The top leaders were followed only 9–64 times out of thousands to hundreds of thousands of big buys. The highest lift is 72× for DVPi8iHK…TPS, but that is 9 follows out of 1,068 big buys. None of the leaders are named wallets.
- **The rate does not rise with buy size;** 5+ SOL buys are followed less often. It is higher on bonding-curve coins priced in SOL (lift 2.3) than on PumpSwap coins (0.28).
- **What it reacts to is crowd activity on hot coins.** A buy within 2 blocks before it lands for 67% of its buys vs 14% of skipped coins. A same-block buy ahead of it, the copy-bot pattern, appears in 25.6% vs 3.4%, a median 1 slot behind and about 400 places back in the block.
- The 2-second biggest-buy wallet is one it has followed before in 18% vs 0.8%. A buy of about 1 SOL or more in the 2 s before shows in 40% vs 3.6%.
- These are bot-speed signals that a person could not see in time. I treat them as a sign the wallet is fast and automated, not as copying named leaders.

### When it buys
- **Very young coins:** under 15 s old for 48% of buys vs 23%, and under 20 s for 55% vs 29%.
- **During a live burst:** 8 or more buys in the last 5 s for 72% vs 7%; the last trade 0 s ago for 69% vs 48% among hot coins.
- **Mid-curve:** progress of 0.46–0.65 is the sweet spot among hot coins (35% vs 17%); market cap mostly 50–106 SOL.
- **Not at the very top:** it skips coins whose price is at its high more often (15% of buys vs 34% at less than 4% below the peak). This is a weak effect.
- Time of day and the gap since its own last buy make no difference.

### What it avoids
- Mayhem-mode coins: never bought.
- Coins with no Twitter link or only a profile link.
- Coins from ipfs.io or storage.googleapis launchers.
- Coins already graduated to PumpSwap: 0.4% vs 16% among hot coins.
- Brand-new creators.
- Long descriptions (more than 44 characters): 7% vs 17%.
- Coins priced in USDC: 0.2% vs 3.5%.
- Vamps of coins already taking off: 3 or more rising look-alikes in 3.4% vs 6.6%.

### Traits that don't matter
Telegram link (almost never present) and website don't matter. Nor do name length, ticker length and name themes: the names are news and tweet-driven with no fixed theme (Memeless, GLITCH, Real World Assets…). Metas and repeated tickers barely matter, and neither do the hour or weekday.

### The playbook
Each sign's shares are of its buys vs skipped coins.

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Hot curve: progress ≥ 15% and ≥ 10 buyers in the last 30 s | 3 | 94% | 11% |
| Very hot: progress ≥ 30% and ≥ 30 buyers in the last 30 s | 1 | 67% | 4.5% |
| Twitter link is a specific tweet | 2 | 94.5% | 40% |
| Tweet posted less than 60 s before the coin (or after it) | 1 | 80% | 21% |
| Coin under 20 s old | 1 | 55% | 29% |
| The wallet has bought this creator's coins before | 2 | 72% | 13% |
| ≥ 10 wallets with failed transactions waiting on it | 1 | 67% | 8% |
| ≥ 10 buys in the last 5 s | 1 | 68% | 6% |
| A buy landed within the last 2 blocks (bot-speed signal) | 1 | 67% | 14% |
| A known wallet already bought | 1 | 23% | 1.5% |
| Creator bought ≥ 1.5 SOL at launch | 1 | 88% | 29% |
| Third-party launch tool (not ipfs.io or googleapis) | 1 | 83% | 33% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 10 or more out of 16. For one pick per moment, it takes the top-scoring coin if that score is 6 or more; ties go to the higher curve progress.
- **Validation, each coin alone:** precision 0.686, recall 0.805, F1 0.740.
- **Validation, one pick per moment:** precision 0.824, recall 0.821, F1 0.823.
- **Against the automatic baseline:** the two F1s add up to 1.563 vs 1.536. The gain comes from scoring each coin alone (0.740 vs 0.709). On one pick per moment the playbook is slightly below the baseline (0.823 vs 0.828).
- **Submitted:** this playbook (from the 16th of 17 checklists tested) went in with final=true, and its held-out score was not shown.

### Left unexplained and caveats
- **Choosing between two hot coins at the same moment is the main gap.** The playbook picks a skipped coin in about 549 of 3,270 moments. In those, the wrong pick tends to have fewer waiting wallets (11 vs 17), fewer launch buyers, and a creator it has bought from less often. XGBoost gets about 47% of those moments right, and it picks the bought coin 88% of the time overall vs 83% for the playbook.
- **Missed buys are quieter coins:** a median of 26 buyers in the last 30 s vs 51 for the buys it catches.
- **Several signs depend on what happened in the last blocks before the buy:** the recent-buy, busy-5-second and waiting-wallet signs. These capture bot-speed reactions a person couldn't act on in time.
- **The hotness signs partly measure "younger and busier".** Skipped coins are older on average.
- **The creator and tweet-author history signs depend on the collection window,** so they will be weaker for creators new to the data.
- **Many variants scored within ±0.005 of each other on validation,** so the exact points of the 1-point signs are not robust.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_curve (3 points) | curve progress >= 15% and 10+ buyers in last 30s | 0.469 | 0.9071 | 5.1518 | 0.4725 | 0.9279 |
| very_hot (1 point) | curve progress >= 30% and 30+ buyers in last 30s | 0.5749 | 0.6117 | 6.3153 | 0.5969 | 0.6519 |
| tweet_link (2 points) | Twitter link is a specific tweet | 0.211 | 0.9159 | 2.3174 | 0.199 | 0.9402 |
| fresh_tweet (1 point) | tweet posted under 60s before the coin (or after) | 0.3 | 0.763 | 3.2953 | 0.2827 | 0.7983 |
| young (1 point) | coin under 20 seconds old | 0.1579 | 0.5588 | 1.7344 | 0.1604 | 0.5474 |
| repeat_creator (2 points) | wallet bought this creator's coins before | 0.387 | 0.791 | 4.2514 | 0.3641 | 0.737 |
| many_waiters (1 point) | 10+ wallets with failed txs waiting on it | 0.4453 | 0.5669 | 4.8917 | 0.4693 | 0.6447 |
| busy_5s (1 point) | 10+ buys in last 5s | 0.5417 | 0.6293 | 5.9508 | 0.5311 | 0.6515 |
| trade_just_now (1 point) | a buy landed within the last 2 blocks | 0.3462 | 0.6125 | 3.8027 | 0.3285 | 0.6585 |
| known_in (1 point) | a known wallet already bought | 0.53 | 0.2762 | 5.8219 | 0.6104 | 0.2041 |
| dev_buy (1 point) | creator bought 1.5+ SOL at launch | 0.2639 | 0.8719 | 2.8995 | 0.2387 | 0.8831 |
| third_party_tool (1 point) | launched via a third-party tool (not ipfs.io) | 0.2129 | 0.8615 | 2.3384 | 0.2066 | 0.8405 |
| **a score of 10 or more** | | **0.6814** | **0.7998** | 7.4861 | 0.6802 | 0.8394 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher tape_curve_progress | **0.8378** | **0.8351** | 9.2032 | 0.8292 | 0.8279 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2002**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Rule `hot_curve`: curve progress >= 15% and 10+ buyers in last 30s

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15 and (row.get('tape_buyers_30s') or 0) >= 10
```

Rule `very_hot`: curve progress >= 30% and 30+ buyers in last 30s

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.3 and (row.get('tape_buyers_30s') or 0) >= 30
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `fresh_tweet`: tweet posted under 60s before the coin (or after)

```python
def rule(row):
    v = row.get('info_tweet_age_s')
    return v is not None and v < 60
```

Rule `young`: coin under 20 seconds old

```python
def rule(row):
    v = row.get('coin_age_s')
    return v is not None and v < 20
```

Rule `repeat_creator`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `many_waiters`: 10+ wallets with failed txs waiting on it

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 10
```

Rule `busy_5s`: 10+ buys in last 5s

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0) >= 10
```

Rule `trade_just_now`: a buy landed within the last 2 blocks

```python
def rule(row):
    v = row.get('lead_prev_slots_before')
    return v is not None and v <= 2
```

Rule `known_in`: a known wallet already bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0) >= 1
```

Rule `dev_buy`: creator bought 1.5+ SOL at launch

```python
def rule(row):
    return (row.get('launch_dev_buy_sol') or 0) >= 1.5
```

Rule `third_party_tool`: launched via a third-party tool (not ipfs.io)

```python
def rule(row):
    return row.get('coin_launch_host') not in ('ipfs.io','storage.googleapis.com')
```

