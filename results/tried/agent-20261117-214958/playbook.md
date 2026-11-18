# Playbook: tried

Made by: agent. 21 turns, $0.96.

## What the agent found

### In one sentence
This wallet doesn't buy fresh, quiet launches. It buys news coins that are already running: launched through third-party tools with a link to a specific tweet, often by creators who launch hundreds of coins, and only once there are 10+ SOL of buying in the last 30 seconds, 50+ SOL market cap, 20+ holders and a crowd of bots failing to get in. It doesn't copy any fixed list of wallets.

### The coins it buys
All figures are from the 890 rows explored: 81 buys and 809 skipped coins.
- **Heavy recent buying.** 89% of its buys had 5.6+ SOL bought in the last 30 seconds, against 15% of skipped coins. 73% had 8+ buys in the last 5 seconds, against 5%. 89% had a trade in the last second, against 24%.
- **Already well up the curve.** 91% of buys had a market cap of 53+ SOL and curve progress of 0.4+, against 18%. 91% had 20+ holders, against 18%. 43% were already on PumpSwap, against 10%.
- **Many bots waiting.** 81% of buys had 14+ wallets with failed transactions on the coin, against 15%.
- **Launch tool.** Only 12% of buys came from pump.fun's own site (ipfs.io), against 61% of skipped coins. j7tracker made 47% of buys, against 18%. Smaller tools also lean its way: rapidlaunch 7% vs 2%, sdfgsdfsdf.uk 7% vs 1%, extraction.live 6% vs 2%. uxento is neutral (5% vs 6%).
- **Twitter link to a specific tweet.** 83% of buys vs 49%. 35% of buys had a tweet posted at or after the coin's creation, against 11%: these are news-reaction launches.
- **Serial creators whose coins work.** 62% of buys came from creators with 273+ earlier coins, against 22%. 52% from creators with 10+ earlier coins that filled their curve, against 11%. 33% were from a creator whose coins it had bought before, against 6%.
- **A strong launch.** 75% of buys had 18+ SOL bought in the first 5 seconds, against 20%. 86% had at least one sniper, against 49%. 93% had a creator buy of 1+ SOL, against 45%.
- **Known wallets already in.** 38% of buys vs 3% (cented, decu, truno, 9qz7 and others).
- **Metas.** 69% of buys had 3+ similar names launched in the last hour, against 32%. In the similar-name searches, the coins it bought sat among several same-name copies launched seconds apart ("collective", "charityless", "Trump $2.44 Dollar"). It buys whichever copy wins the race, not necessarily the first one. Vamps of coins that had already taken off don't matter (21% vs 21%).

### Who it copies
It doesn't copytrade a list of wallets.
- **Leaders tool:** it followed 292 of about 50 million big buys. The follow rate rises only weakly with size (lift 0.66 for 0.5–1 SOL, 1.86 for 2–5 SOL).
- **Top followed wallets:** none was followed more than 5 times (for example F53Y9sbc…, 9NYThJ8A…, GLLth2eP…: 5 of about 1,225 each). A few tiny wallets were followed in the same block (28kX8MiA… 4 of 7, 9YkzUhuq… 3 of 5, Ac6bG3gb… 2 of 2). These look like other bots buying the same news coin, not leaders.
- **Followed-before counter:** `lead_prev_wallet_followed` is 0 for all 81 buys.

It does land inside bursts of buying:
- 86% of its buys came within 5 blocks of the previous buy, against 19% of skipped coins.
- 42% landed in the same block behind 1+ other buys, against 4%.
- 65% came within 2 seconds of a 0.5+ SOL buy, against 4.5%.

Together this is a bot reacting to buying volume, not to who is buying. The same-block evidence only fits a bot; a person couldn't see those trades in time.

### When it buys
- **Age varies widely.** The median bought coin is 217 seconds old (skipped: 71 s), but 22% of buys are under 30 seconds and 46% are over 5 minutes, including coins already on PumpSwap.
- **The trigger is a burst of buying**, not age. Typical bought coin: 12 SOL bought in the last 5 seconds (skipped: 0), 49 SOL in the last 30 seconds, market cap about 199 SOL, curve about 0.9, price up 0.7×+ since the first trade (91% vs 18%).
- **It buys pullbacks too.** 52% of buys came with the price up over the last 30 seconds (vs 15%), but most were also 0–59% below the coin's high.
- **No time-of-day or pacing pattern.** Hour of day and time since its own last buy are spread evenly.

### What it avoids
- **Mayhem-mode coins:** 0% of buys vs 21% of skipped coins.
- **Coins priced in another token** (USDC and others): 0% vs 4%.
- **Quiet coins:** 6% of buys had no buys in the last 5 seconds, against 71% of skipped coins.
- **Near-empty coins** with 1–3 holders: 0% vs 19%.
- **Plain pump.fun-site launches without a tweet link:** only 7% of buys had no Twitter link at all, against 38%.
- **Very high snipes:** in sampled wrong picks, hot coins with fewer than 10 holders were usually passed over.

### Traits that don't matter
Telegram, website, description length, name and ticker length, vamps, tweet authors it had bought before (weak), create version, hour of day and its own buying rhythm made little or no difference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 10+ SOL bought in the last 30 s | 3 | 83% | 10% |
| 20+ holders and at least 1 buy in the last 5 s | 2 | 86% | 10% |
| 15+ wallets with failed transactions waiting on it | 2 | 81% | 15% |
| Launched with a third-party tool (not ipfs.io) | 1 | 85% | 37% |
| Twitter link is a specific tweet | 1 | 83% | 49% |
| Creator has 3+ earlier coins that filled their curve | 1 | 78% | 26% |
| A 0.5+ SOL buy in the 2 s before (see note below) | 1 | 65% | 4% |
| A known wallet already bought | 1 | 38% | 3% |
| The wallet bought this creator's coins before | 1 | 33% | 6% |
| Priced in SOL and not mayhem | 1 | 100% | 77% |

The 0.5+ SOL buy sign is often a same-block bot signal.

**Thresholds:** a coin judged alone counts as a buy at a score of 9+ out of 14. For one pick per moment, take the top-scoring coin if it scores 6+, with ties going to more SOL bought in the last 30 s.

**Scores (submitted as final):**
| | Each coin alone | One pick per moment |
|---|---|---|
| Validation F1 | 0.952 (precision 0.91, recall 1.0) | 1.00 |
| Fit F1 | 0.775 | 0.893 |

The baseline checklist built from single columns scored 0.844 and 0.95 on validation, so this playbook beats it on both.

### Left unexplained and caveats
- **Validation is small** (about 20 moments), so its scores are noisy. Several changes moved validation by only one coin.
- **Rival hot coins:** on the explored rows, 7 moments picked another hot coin, usually a sister copy of the same news launched at the same time. Nothing here tells which copy it will choose.
- **Few-holder misses:** some buys were of quiet or older coins with few holders (for example "slowlana", "pump.si"), and the playbook misses those.
- **Same-block signals:** the 0.5+ SOL buy sign and the 42% same-block share depend on trades a person couldn't see in time.
- **Age bias:** skipped coins skew younger at the explored moments (median 71 s vs 217 s for buys). The "hot and already up the curve" signs partly reflect that.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_tape (3 points) | 10+ SOL bought in last 30 s | 0.5593 | 0.8049 | 6.1525 | 0.4728 | 0.8614 |
| crowd (2 points) | 20+ holders and a buy in the last 5 s | 0.4557 | 0.878 | 5.0127 | 0.4709 | 0.8812 |
| third_party_tool (1 point) | launched via a third-party tool, not pump.fun site | 0.1871 | 0.6341 | 2.0576 | 0.1836 | 0.8416 |
| tweet_link (1 point) | Twitter link is a specific tweet | 0.1747 | 0.7073 | 1.9217 | 0.1505 | 0.8614 |
| serial_creator (1 point) | creator had 3+ earlier coins fill their curve | 0.1979 | 0.4634 | 2.1771 | 0.2206 | 0.7624 |
| waiters (2 points) | 15+ wallets with failed txs waiting on it | 0.4127 | 0.6341 | 4.5397 | 0.3668 | 0.8317 |
| big_buy_2s (1 point) | a buy of 0.5+ SOL in the 2 s before | 0.6 | 0.5122 | 6.6 | 0.6195 | 0.6931 |
| known_in (1 point) | a known wallet already bought | 0.3333 | 0.2195 | 3.6667 | 0.5493 | 0.3861 |
| creator_bought_before (1 point) | wallet bought this creator's coins before | 0.4138 | 0.2927 | 4.5517 | 0.3333 | 0.297 |
| not_mayhem_sol (1 point) | priced in SOL and not mayhem | 0.114 | 0.7561 | 1.2537 | 0.1158 | 1.0 |
| **a score of 9 or more** | | **0.7857** | **0.5366** | 8.6429 | 0.7632 | 0.8614 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher tape_sol_in_30s | **0.8205** | **0.7805** | 9.0256 | 0.9286 | 0.901 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4634**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `pb_score`: 

```python
def feature(row):
    s = 0
    if (row.get('tape_sol_in_30s') or 0) >= 10: s += 3
    if (row.get('tape_sol_in_5s') or 0) >= 5: s += 1
    if (row.get('tape_mcap_sol') or 0) >= 50: s += 2
    h = row.get('coin_launch_host') or ''
    if h not in ('ipfs.io',''): s += 1
    if row.get('info_twitter_kind') == 'tweet': s += 1
    if (row.get('creator_prior_completed') or 0) >= 3: s += 1
    if (row.get('waiters_failed_wallets') or 0) >= 10: s += 1
    if (row.get('lead_big_sol') or 0) >= 0.5: s += 2
    if (row.get('who_known_buyers') or 0) >= 1: s += 1
    if row.get('coin_quote') == 'SOL' and not row.get('coin_mayhem'): s += 1
    return s
```

Feature `pb2`: 

```python
def feature(row):
    s = 0
    if (row.get('tape_sol_in_30s') or 0) >= 10: s += 3
    if (row.get('tape_mcap_sol') or 0) >= 50: s += 2
    h = row.get('coin_launch_host') or ''
    if h not in ('ipfs.io',''): s += 1
    if row.get('info_twitter_kind') == 'tweet': s += 1
    if (row.get('creator_prior_completed') or 0) >= 3: s += 1
    if (row.get('waiters_failed_wallets') or 0) >= 15: s += 2
    if (row.get('lead_big_sol') or 0) >= 0.5: s += 1
    if (row.get('who_known_buyers') or 0) >= 1: s += 1
    if (row.get('creator_coins_bought_before') or 0) >= 1: s += 1
    if row.get('coin_quote') == 'SOL' and not row.get('coin_mayhem'): s += 1
    return s
```

Rule `hot_tape`: 10+ SOL bought in last 30 s

```python
def rule(row):
    return (row.get('tape_sol_in_30s') or 0) >= 10
```

Rule `crowd`: 20+ holders and a buy in the last 5 s

```python
def rule(row):
    return (row.get('holders') or 0) >= 20 and (row.get('tape_buys_5s') or 0) >= 1
```

Rule `third_party_tool`: launched via a third-party tool, not pump.fun site

```python
def rule(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','')
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind') == 'tweet'
```

Rule `serial_creator`: creator had 3+ earlier coins fill their curve

```python
def rule(row):
    return (row.get('creator_prior_completed') or 0) >= 3
```

Rule `waiters`: 15+ wallets with failed txs waiting on it

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 15
```

Rule `big_buy_2s`: a buy of 0.5+ SOL in the 2 s before

```python
def rule(row):
    return (row.get('lead_big_sol') or 0) >= 0.5
```

Rule `known_in`: a known wallet already bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0) >= 1
```

Rule `creator_bought_before`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `not_mayhem_sol`: priced in SOL and not mayhem

```python
def rule(row):
    return row.get('coin_quote') == 'SOL' and not row.get('coin_mayhem')
```

