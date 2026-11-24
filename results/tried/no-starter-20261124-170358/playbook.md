# Playbook: tried

Made by: no-starter. 16 turns, $0.76.

## What the agent found

### In one sentence
This wallet is a momentum buyer that doesn't copy anyone. It puts about 3–5 SOL into coins that already have traction (curve 40%+ full or already on PumpSwap, 20+ holders, 5+ SOL of buying in the last 30 s). It prefers coins made with third-party launch tools, linked to a specific tweet, and launched by creators whose earlier coins often took off.

### The coins it buys
These figures come from the rows I explored: 81 buys and 809 skipped coins.
- **Already moving.** 91% of its buys are 40%+ along the curve or already on PumpSwap, vs 18% of skipped coins. 43% are already on PumpSwap, vs 10% of skipped. Market cap is 53+ SOL for 91% of buys vs 18% of skipped (median 199 vs 29 SOL).
- **Many holders.** 91% of buys have 20+ holders, vs 19% of skipped (median 180 vs 2).
- **Third-party launch tool.** 85% of buys vs 35% of skipped. Only 12% of buys came from pump.fun's own site (ipfs.io), which made up 61% of skipped coins. metadata.j7tracker.io alone is 47% of buys vs 18% of skipped. Smaller tools (rapidlaunch, sdfgsdfsdf.uk, extraction.live, fast-ipfs) are each bought at 26–40% of their rows.
- **Twitter link to a specific tweet.** 83% of buys vs 49% of skipped. Coins with no Twitter link are 7% of buys vs 38% of skipped.
- **Creator whose earlier coins took off.** A creator with 30+ earlier coins that reached 5× shows up in 58% of buys vs 13–14% of skipped. Creators with 273+ earlier launches account for 62% of buys vs 22% of skipped. The wallet had already bought the same creator's coins before in 33% of buys vs 6% of skipped.
- **Heavy launch.** The launch-block dev buy was 1+ SOL in 93% of buys vs 45% of skipped. 20+ SOL went in during the first 5 s for 72% of buys vs 19% of skipped. 86% of buys had at least one sniper, vs 49% of skipped.
- **Bots waiting.** 1,000+ failed transactions from waiting bots in 65% of buys vs 17% of skipped.
- **Known wallets already in.** 38% of buys vs 3% of skipped (for example "cented", "decu", "truno").
- **Hot themes.** The same ticker appeared 11+ times in the last 6 h for 44% of buys vs 19% of skipped. In the five buys I sampled by name, it bought one of several same-name copies inside an active wave (for example "Quantum Safe Bitcoin" after 6 copies, "The Pillheads" after 5). It doesn't seem to wait for the original.

### Who it copies
It does not copy a fixed list of wallets.
- **Follow rates are near zero for everyone.** It followed 292 of about 50 million big buys. The rate barely changes with size: lift is 0.66 for 0.5–1 SOL buys, 1.05 for 1–2, 1.86 for 2–5 and 1.13 for 5+.
- **No wallet stands out.** The most-followed wallets have only 3–5 follows each. Examples: F53Y9sbc… 5 of 1,228 big buys (0.4%); 28kX8MiA… 4 of 7, all in the same block; 9YkzUhuq… 3 of 5. None has a known name. The study's `lead_*_followed` counts are 0 for every buy.
- **Buying right behind others is crowd-following, not copying.** 86% of its buys come within 5 blocks of the previous buy, vs 19% of skipped coins. In 42% of buys there were other buys earlier in the same block, vs 4% of skipped. A buy of 0.5+ SOL landed in the 2 s before 65% of its buys, vs 4% of skipped. Those buys come from whoever is piling in, not from particular wallets.

### When it buys
- **Coin age:** 46% of buys are on coins older than 310 s, vs 23% of skipped. But 22% are on coins under 30 s old that already have 13+ holders and a 60+ SOL market cap.
- **Activity at that moment:**
  - 5+ SOL bought in the last 30 s: 89% of buys vs 16% of skipped (median 49 vs 0.06 SOL).
  - 8+ buys in the last 5 s: 74% of buys vs 6% of skipped.
  - Last trade 1 s ago or less: 89% of buys vs 24% of skipped.
  - Price up over the last 30 s: 52% of buys vs 15% of skipped.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 21% of skipped.
- Coins priced in something other than SOL, such as USDC: 0% vs 4%.
- Dead or quiet coins: 0% of buys where the last trade was 25–60 s ago, vs 27% of skipped.
- Tiny launches: dev buy under 1 SOL in 7% of buys vs 55% of skipped.
- Plain pump.fun-site launches with no socials.

### Traits that don't matter
Name and ticker length, description, website, telegram (0% of buys have one), vamp similarity and hour of day made no difference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 5+ SOL bought in last 30 s | 3 | 89% | 16% |
| Curve 40%+ or on PumpSwap | 2 | 91% | 18% |
| 20+ holders | 2 | 91% | 19% |
| Third-party launch tool (not ipfs.io, googleapis or blank) | 1 | 85% | 35% |
| Twitter link is a specific tweet | 1 | 83% | 49% |
| 8+ buys in last 5 s | 1 | 74% | 6% |
| Buy of 0.5+ SOL in the prior 2 s (same-block/bot-speed signal) | 1 | 65% | 4% |
| Creator has 30+ earlier coins that hit 5× | 1 | 58% | 14% |
| Known wallet already bought | 1 | 38% | 3% |
| Wallet bought this creator before | 1 | 33% | 6% |
| Last trade 1 s ago or less | 1 | 89% | 24% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 11 or more out of 15. For one pick per moment, the top-scoring coin is taken if it scores 5 or more; ties go to more buys in the last 5 s.
- **Validation:** each coin alone, precision 0.91, recall 1.00, F1 0.95. One pick per moment, F1 1.00.
- **Fit:** 0.78 judged alone and 0.89 for one pick.
- It has been submitted as final.

### Left unexplained and caveats
- **Validation is small.** It covers about 20 moments, so its F1 of 1.00 is optimistic. Fit (0.78 / 0.89) is a more realistic expectation.
- **Momentum looks partly like a "younger coin" effect, but isn't.** Skipped coins are mostly dead or quiet, not just older; the wallet buys older coins more often than the skipped ones.
- **Some signs need bot-speed data.** "Buy of 0.5+ SOL in the prior 2 s" and "last trade 1 s ago" partly rely on same-block activity a person couldn't see in time. Leaving them out cost little on validation.
- **Remaining errors.** About 10 of 81 moments are still missed or picked wrong. These include quiet buys of old graduated coins with no recent flow, such as "Mermaid" and "Double Disinflation", and hot coins it skipped, such as "PumpFun Pills" and "Undeads". I found no rule separating them.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| third_party_tool (1 point) | Launched with a third-party tool (not ipfs.io / pump.fun site) | 0.1912 | 0.6341 | 2.1029 | 0.1879 | 0.8317 |
| tweet_link (1 point) | Twitter link is a specific tweet | 0.1747 | 0.7073 | 1.9217 | 0.1505 | 0.8614 |
| far_along_curve (2 points) | Curve 40%+ or already on PumpSwap | 0.322 | 0.9268 | 3.5424 | 0.3394 | 0.9307 |
| many_holders (2 points) | 20+ holders | 0.3391 | 0.9512 | 3.7304 | 0.3321 | 0.9208 |
| hot_30s (3 points) | 5+ SOL bought in last 30s | 0.4667 | 0.8537 | 5.1333 | 0.377 | 0.9109 |
| burst_5s (1 point) | 8+ buys in last 5s | 0.5577 | 0.7073 | 6.1346 | 0.554 | 0.7624 |
| proven_creator (1 point) | Creator had 30+ earlier coins reach 5x | 0.2632 | 0.3659 | 2.8947 | 0.2792 | 0.5446 |
| big_buy_2s (1 point) | A buy of 0.5+ SOL in the 2 seconds before | 0.6 | 0.5122 | 6.6 | 0.6195 | 0.6931 |
| known_wallet_in (1 point) | A known wallet already bought | 0.3333 | 0.2195 | 3.6667 | 0.5493 | 0.3861 |
| creator_bought_before (1 point) | Wallet bought this creator's coins before | 0.4138 | 0.2927 | 4.5517 | 0.3333 | 0.297 |
| trading_now (1 point) | Last trade 1 second ago or less | 0.2667 | 0.878 | 2.9333 | 0.2698 | 0.9109 |
| **a score of 11 or more** | | **0.7879** | **0.6341** | 8.6667 | 0.8 | 0.8317 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_buys_5s | **0.8293** | **0.8293** | 9.122 | 0.9192 | 0.901 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3659**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `score1`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    s=0
    s+= 1 if h not in ('', 'ipfs.io', 'storage.googleapis.com') else 0
    s+= 1 if row.get('info_twitter_kind')=='tweet' else 0
    s+= 2 if ((row.get('tape_curve_progress') or 0)>=0.4 or row.get('tape_on_amm')) else 0
    s+= 2 if (row.get('holders') or 0)>=20 else 0
    s+= 2 if (row.get('tape_sol_in_30s') or 0)>=5 else 0
    s+= 1 if (row.get('tape_buys_5s') or 0)>=8 else 0
    s+= 1 if (row.get('waiters_failed_txs') or 0)>=1000 else 0
    s+= 1 if (row.get('creator_prior_hit_5x') or 0)>=30 else 0
    return s
```

Rule `third_party_tool`: Launched with a third-party tool (not ipfs.io / pump.fun site)

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('', 'ipfs.io', 'storage.googleapis.com')
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `far_along_curve`: Curve 40%+ or already on PumpSwap

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0)>=0.4 or row.get('tape_on_amm')
```

Rule `many_holders`: 20+ holders

```python
def rule(row):
    return (row.get('holders') or 0)>=20
```

Rule `hot_30s`: 5+ SOL bought in last 30s

```python
def rule(row):
    return (row.get('tape_sol_in_30s') or 0)>=5
```

Rule `burst_5s`: 8+ buys in last 5s

```python
def rule(row):
    return (row.get('tape_buys_5s') or 0)>=8
```

Rule `proven_creator`: Creator had 30+ earlier coins reach 5x

```python
def rule(row):
    return (row.get('creator_prior_hit_5x') or 0)>=30
```

Rule `big_buy_2s`: A buy of 0.5+ SOL in the 2 seconds before

```python
def rule(row):
    return (row.get('lead_big_sol') or 0)>=0.5
```

Rule `known_wallet_in`: A known wallet already bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1
```

Rule `creator_bought_before`: Wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1
```

Rule `trading_now`: Last trade 1 second ago or less

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=1
```

