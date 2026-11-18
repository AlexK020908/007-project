# Playbook: fhbh

Made by: agent. 11 turns, $0.48.

## What the agent found

### In one sentence
Wallet fhbh is a bot that buys pump.fun coins priced in a token other than SOL, usually linked to a specific tweet and made with a third-party launch tool, in their first seconds. In about 72% of its buys it lands in the same block right behind another buy, and it reacts to any sizeable buy on those coins rather than following a fixed list of wallets.

### The coins it buys
- **Priced in another token, not SOL.** This is the strongest trait: 95% of its buys vs 15% of skipped coins are priced in another token. Coins priced in other tokens get bought about 40% of the time; SOL coins only 0.6%. The main tokens are pumpCmX… (24% of buys vs 3.7% of skipped) and SPCX… (15% vs 2.0%), plus several Xs…/other tokens at 42–57% bought. It almost never buys coins priced in USDC (0.02% vs 1.4%).
- **Never mayhem mode.** 0% of its buys vs 29% of skipped coins.
- **A link to a specific tweet.** 85% of its buys vs 38% of skipped coins have one; no Twitter link is 8% vs 44%, and a profile link is 7% vs 18%. The tweet effect holds even among coins priced in other tokens (85% vs 72%).
- **Third-party launch tools.** J7 Tracker is 43% of its buys vs 16% of skipped coins, uxento 9% vs 3.6%, rapidlaunch 6.4% vs 0.9%, sdfgsdfsdf.uk 3.7% vs 0.8%, extraction.live 2.7% vs 0.5%. Pump.fun's own site (ipfs.io) is 26% vs 65%. Among coins priced in other tokens the gap shrinks: uxento, rapidlaunch and extraction stay favoured (58–65% bought), while J7 Tracker is neutral there.
- **Heavy launch: big creator buy and snipers.**
  - Creator bought 2+ SOL in its own launch block: 66% of its buys vs 21% of skipped coins.
  - Snipers in the launch block: none for 26% of its buys vs 62% of skipped coins; exactly 2 for 26% vs 8%.
- **Serial creators with a record.**
  - Creator has 555+ earlier coins: 45% of its buys vs 24% of skipped coins.
  - Among coins priced in other tokens, the creator had 26+ earlier coins that filled their curve in 26% of buys vs 15% of skipped, and 87+ coins that hit 5× in 30% vs 18%.
- **A known wallet already in.** At least one: 17% of its buys vs 2.4% of skipped coins.

### Who it copies
- **It copytrades, at bot speed.** For coins priced in other tokens, 76% of its buys land in the same block as the buy just before it, vs 1.8% of skipped coins. Another 24% land 1–14 blocks behind. Overall that is about 72% of all its buys in the same block.
- **How far behind in the block.** Its place behind the leader is spread widely; the quartile cut-offs are 16, 78 and 180 places, with some 1,000+ places back. The leaders tool gives an average of 0.28 slots after the leader's buy.
- **Size of the buys it follows.** The biggest buy in the 2 seconds before was over 0.7 SOL in 81% of its buys. Some buy landed in those 2 seconds before 98.5% of its buys, vs 13% of skipped coins priced in other tokens.
- **It reacts to any big buy, not a fixed list.**
  - Its follow rate is 2.3% for big buys on bonding-curve coins priced in other tokens, vs about 0% for coins priced in SOL and for PumpSwap.
  - The rate does not rise with buy size: 0.15% for 0.5–1 SOL, 0.22% for 1–2 SOL, 0.15% for 2–5 SOL, 0.09% for 5+ SOL.
  - The wallets it follows most are only about 1.5–2.5× that 2.3% base rate:

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| ardinRsN… | truno | 65 | 6.0% |
| 4vw54Bm… | decu | 61 | 4.7% |
| CyaE1Vxv… | cented | 80 | 4.6% |
| Bi4rd5FH… | – | 41 | 4.5% |
| 9qz7cWBq… | 9qz7 | 251 | 1.8% |

  - When one of these four named wallets is the buy just before, it almost always buys: 83–100% of the time.

### When it buys
- **Very young coins.** Among coins priced in other tokens, 53% of its buys are at 3 seconds old or less, vs 8% of skipped coins.
- **Right as trading happens.** A trade in the same second: 95% of its buys vs 9% of skipped coins. Three or more buys in the last 5 seconds: 70% vs 13%. At least 2.8 SOL in the last 5 seconds: 76% vs 14%.
- **After an early pump.** Market cap 46+ SOL: 46% of its buys vs 11% of skipped coins. Curve progress 0.32+: 47% vs 10%. 8+ holders: 46% vs 10%.

### What it avoids
- Coins priced in SOL (5% of its buys vs 85% of skipped coins) and coins priced in USDC.
- Mayhem-mode coins (it never buys them).
- Coins that have gone quiet: no buys in the last 5 seconds (0.2% of its buys vs 69% of skipped coins priced in other tokens).
- Coins on pump.fun's own site with no Twitter link.
- Coins already on PumpSwap.

### Traits that don't matter
Name and ticker length, name metas (meta_*), copies of coins already taking off (vamp_*), repeated tickers (trend_*), description, telegram, website, cashback, hour of day, how many coins the creator launched in the last 24 hours, and the tweet's age (only a weak lean).

### The playbook
On the training part, the four rules together have 85% precision and 91% recall, leaving 9% of buys unexplained. The playbook has been submitted for the held-out scoring.

1. **Same-block copy (bot signal).** The coin is priced in another token, it is not mayhem, and at least one buy landed in the same block just ahead. Precision 97%, recall 72%. This relies on same-block data, which a person could not see in time.
2. **Next-block follow.** The coin is priced in another token, the last buy was 1–5 blocks earlier and at least 0.5 SOL, and there were 3+ buys in the last 5 seconds. Precision 74%, recall 11%.
3. **Hot coin, close to something a person could act on.** The coin is priced in another token, had 3+ buys in the last 5 seconds, has a market cap of 35+ SOL, and traded within the last second. Precision 82%, recall 66%. The "within the last second" part is close to bot timing.
4. **SOL coin from a tweet.** The coin is priced in SOL, made with a third-party launch tool, links to a tweet, and had 1+ SOL bought in the same block just ahead. Precision 66%, recall 2.6%.

### Left unexplained and caveats
- **Skipped coins are older.** The skipped sample skews older and quieter, so the age and "a trade just happened" signals partly reflect the sampling, not only the wallet's choice.
- **The model's near-perfect score reflects timing.** XGBoost reaches an AUC of 0.999, mostly from `lead_big_sol` and `lead_prev_slots_before`. That says the timing of the buy just ahead explains almost everything, which is what you would expect from a bot that triggers on order flow.
- **The tokens it buys in may change.** Which tokens other than SOL count can shift from week to week (pumpCmX…, SPCX…, Xs…). The rules use "any token except SOL or USDC" to stay general.
- **What's left over.** About 9% of buys are unexplained. They are mostly SOL coins it bought behind recurring round-size buys (for example 4.89 or 2.94 SOL), which may be one specific leader bot. I didn't confirm that.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| 1_copy_same_block | non-SOL quote, not mayhem, at least one buy in the same block just ahead (bot signal) | 0.9707 | 0.7251 | 10.4951 | 0.9705 | 0.7185 |
| 2_next_blocks_follow | non-SOL quote, last buy 1-5 blocks earlier and 0.5+ SOL, 3+ buys in last 5 s | 0.7663 | 0.1219 | 8.2851 | 0.7378 | 0.1073 |
| 3_human_hot | non-SOL, 3+ buys in last 5 s, mcap 35+ SOL, a trade within the last second | 0.8121 | 0.7038 | 8.7801 | 0.8244 | 0.6599 |
| 4_sol_quoted_tweet_copy | SOL-priced, third-party tool, tweet link, 1+ SOL bought in same block ahead | 0.5946 | 0.024 | 6.4284 | 0.6567 | 0.0259 |
| **any rule** | | **0.8292** | **0.9235** | 8.9654 | 0.8467 | 0.909 |

Buys no rule explains (held-out): **0.0765**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Feature `non_sol`: priced in a non-SOL, non-USDC token

```python
def feature(row): return row.get('coin_quote') not in ('SOL', None, 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

Feature `tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    if h == 'ipfs.io': return 'pump'
    if h in ('', 'pump.mypinata.cloud', 'storage.googleapis.com'): return 'other_pumpish'
    return 'thirdparty'
```

Feature `big_buy_2s`: 

```python
def feature(row):
    v = row.get('lead_big_sol')
    return v if v is not None else 0
```

Rule `1_copy_same_block`: non-SOL quote, not mayhem, at least one buy in the same block just ahead (bot signal)

```python
def rule(row):
    return row.get('non_sol') and not row.get('coin_mayhem') and (row.get('lead_same_block_buys') or 0) >= 1
```

Rule `2_next_blocks_follow`: non-SOL quote, last buy 1-5 blocks earlier and 0.5+ SOL, 3+ buys in last 5 s

```python
def rule(row):
    s = row.get('lead_prev_slots_before')
    return row.get('non_sol') and s is not None and 1 <= s <= 5 and (row.get('lead_prev_sol') or 0) >= 0.5 and (row.get('tape_buys_5s') or 0) >= 3
```

Rule `3_human_hot`: non-SOL, 3+ buys in last 5 s, mcap 35+ SOL, a trade within the last second

```python
def rule(row):
    return row.get('non_sol') and (row.get('tape_buys_5s') or 0) >= 3 and (row.get('tape_mcap_sol') or 0) >= 35 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99) <= 1
```

Rule `4_sol_quoted_tweet_copy`: SOL-priced, third-party tool, tweet link, 1+ SOL bought in same block ahead

```python
def rule(row):
    return (not row.get('non_sol')) and row.get('tool')=='thirdparty' and row.get('info_twitter_kind')=='tweet' and (row.get('lead_same_block_sol') or 0) >= 1 and not row.get('coin_mayhem')
```

