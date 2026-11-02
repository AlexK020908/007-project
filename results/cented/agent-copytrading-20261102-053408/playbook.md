# Playbook: cented

Made by: agent, without copytrading columns. 11 turns, $0.51.

## What the agent found

### In one sentence
cented is a fast bot (about 100–200 buys an hour, around 0.245 SOL each) that buys tweet-linked coins made with third-party launch tools such as J7 Tracker, from repeat creators who buy big themselves, within the first ~10 seconds while 3+ SOL is pouring in. It does not follow a fixed list of wallets.

### The coins it buys
- **Links a specific tweet:** 85% of its buys vs 43% of skipped coins. Coins with no Twitter link make up only 6% of buys vs 42% of skipped.
- **Not mayhem mode:** 99.98% of buys vs 74% of skipped. It almost never buys a mayhem coin.
- **Third-party launch tool:** J7 Tracker (metadata.j7tracker.io) is 53% of buys vs 18% of skipped. pump.fun's own site (ipfs.io) is only 16% of buys vs 61% of skipped. Smaller tools are also slightly over-represented: uxento 7% vs 5%, rapidlaunch 3.5% vs 1.7%, sdfgsdfsdf 2.9% vs 1.0%.
- **Big creator buy at launch:** the creator bought 2.96+ SOL in 60% of buys vs 21% of skipped. A creator buy under 0.67 SOL shows up in only 7% of buys vs 54% of skipped. Among hot tweet coins, an exact 3 SOL creator buy (J7's usual amount) gets bought 72% of the time.
- **Snipers at launch:** at least one sniper in 88% of buys vs 39% of skipped; 4+ snipers in 33% vs 10%.
- **Prolific creator with a track record:**
  - 333+ earlier coins: 54% of buys vs 24% of skipped.
  - 13+ earlier coins that filled their curve: 38% vs 11%.
  - Creator whose coins this wallet has bought before: 69% vs 19%.
- **Strong first second:** 7.9+ SOL bought in the first second in 66% of buys vs 21% of skipped; 5+ buys in the first second in 54% vs 18%.
- **Priced in a token other than SOL:** pump, SPCX and stock-style tokens are over-represented, 21% of buys vs 11% of skipped. USDC-priced coins are avoided (0.7% vs 2.6%).
- **Smaller signals:**
  - Cashback turned on: 31% of buys vs 17% of skipped.
  - Short or empty description: 64% of buys have none vs 53% of skipped.
  - No telegram: 99.7% vs 98%.
  - A website link: 61% vs 34%, mostly axiom or padre referral links.

### Who it copies
It doesn't copy a fixed list. It reacts to whoever is buying.
- Of 42M big buys (0.5+ SOL) on the coins, it followed about 0.05%. The follow rate barely changes with size: lift 0.89 for 0.5–1 SOL, 1.15 for 1–2, 1.07 for 2–5 and 0.82 for 5+.
- When it does land behind a big buy, it averages 0.54 slots later. 45% of those land in the same block, but on average about 370 places back in that block, so it isn't racing a particular leader's transaction.
- Some wallets show high lift but on small counts, too few to explain its buying:

| Wallet | Times followed | Follow rate | Lift |
|---|---|---|---|
| 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU | 56 | 10% | 205× |
| 4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr | 81 | 1.6% | 31× |
| GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g | 77 | 1.6% | 32× |
| 8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK | 48 | 1.8% | 37× |
| Fhbh1DTU… ("fhbh_copybot") | 45 | 0.3% | 6× |

- **Lead columns missing:** the lead_* columns weren't available, so I can't give the exact share of its buys that sit right behind one wallet's buy. The nearest stand-in: the last trade on the coin was 0 seconds earlier for 55% of buys vs 17% of skipped coins.

### When it buys
- **Very early:** 74% of buys come when the coin is 9 seconds old or less (vs 21% of skipped). Buys are most likely at 1–3 seconds.
- **During a burst of buying:** 3.4+ SOL bought in the last 5 seconds for 78% of buys vs 9% of skipped; 7+ buys in the last 5 seconds for 57% vs 9%.
- **Curve and market cap already up:** curve progress 14%+ for 83% of buys vs 19% of skipped; market cap 40+ SOL for 75% vs 20%; price up 26%+ from the first trade for 75% vs 20%.
- **Coin still trading:** a trade within the last 3 seconds for 95% of buys. Coins quiet for 13+ seconds are almost never bought (0.4%).
- **Activity is the strongest single signal:** the model credits 26% of its weight to SOL bought in the last 5 seconds.

### What it avoids
- Mayhem-mode coins.
- Coins launched on pump.fun's own site with no social links.
- Coins with a tiny creator buy (under 0.1 SOL).
- Coins with no snipers.
- Coins where nothing has been bought in the last 5 seconds (6% of buys vs 58% of skipped).
- Coins older than about 20 seconds with a flat tape.
- USDC-priced coins.
- Coins whose links point only to a Twitter profile or community (9% of buys vs 14% of skipped).

### Traits that don't matter
Name and ticker length or style, metas and same-ticker trends (32% of buys have no similar name in the last hour vs 41% of skipped), vamps (24% of buys copy a coin that took off vs 20% of skipped), name themes (news and tweet topics, no single theme), how old the tweet is, hour of day, v1/v2 launch type.

### The playbook
Taken together, the five rules have precision 0.49 and recall 0.77 on the training part, with lift 5.3. 23% of buys are not covered by any rule.

1. **Tweet coin, fresh and hot:** links a specific tweet, at most 10 seconds old, 3+ SOL bought in the last 5 seconds. Precision 0.56, recall 0.55.
2. **Creator it has bought before, fresh and hot:** it has bought this creator's coins before, the coin is at most 10 seconds old, and 3+ SOL came in over the last 5 seconds. Precision 0.61, recall 0.46.
3. **Third-party tool with a big creator buy, still moving:** not launched on ipfs.io, creator bought 2.5+ SOL, not mayhem, curve 15%+, a trade in the last second. Precision 0.52, recall 0.53.
4. **Priced in another token, still moving:** priced in a token other than SOL or USDC, curve 10%+, a trade in the last second. Precision 0.53, recall 0.15.
5. **Tweet coin with a surge at any age:** links a specific tweet and 10+ SOL was bought in the last 5 seconds. Precision 0.59, recall 0.43.

### Left unexplained and caveats
- **Precision tops out near 55–60%.** Several hot coins often qualify at the same moment and the wallet takes only one of them. J7 launches and creators it has bought 24+ times win those ties more often (64% and 80% bought).
- **Bot-speed signals:** "SOL in the last 5 seconds" and "a trade in the last second" include trades in the same block as the buy. A person couldn't see those in time, so rules 1–5 describe a bot's timing.
- **Age confound:** skipped coins tend to be older, so part of the "at most 10 seconds old" effect is just sampling.
- **Buys the rules miss:** the 23% left over are mostly tweet or profile coins bought with only 0.7–3 SOL of recent buying, plus a few already-graduated (PumpSwap) coins.
- **Copying couldn't be measured directly:** without the lead_* columns, the copying analysis rests only on the leaders tool.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tweet_fresh_hot | Coin links a specific tweet, is at most 10 s old, and 3+ SOL has been bought in the last 5 s | 0.6016 | 0.4771 | 6.5995 | 0.5617 | 0.5488 |
| known_creator_hot | Creator whose coins the wallet has bought before, coin at most 10 s old, 3+ SOL in last 5 s | 0.6489 | 0.4044 | 7.1187 | 0.6135 | 0.4637 |
| thirdparty_devbuy_active | Launched with a third-party tool (not ipfs.io), dev bought 2.5+ SOL, not mayhem, curve 15%+ and a trade in the last second | 0.5499 | 0.466 | 6.032 | 0.5234 | 0.5252 |
| token_quote_active | Priced in a non-SOL, non-USDC token, curve 10%+, trade in the last second | 0.5614 | 0.1769 | 6.1586 | 0.5325 | 0.1455 |
| tweet_any_age_surge | Tweet-linked coin with a 10+ SOL burst of buying in the last 5 s, any age | 0.6003 | 0.3381 | 6.5851 | 0.5878 | 0.4311 |
| **any rule** | | **0.5165** | **0.6927** | 5.6659 | 0.4882 | 0.7722 |

Buys no rule explains (held-out): **0.3073**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9699, picks the bought coin 0.812 of the time.

## Exact rules

Feature `pb_any`: 

```python
def feature(row):
    s5 = row.get('tape_sol_in_5s') or 0
    age = row.get('coin_age_s') if row.get('coin_age_s') is not None else 999
    a = row.get('info_twitter_kind')=='tweet' and age<=10 and s5>=3
    b = row.get('coin_launch_host')=='metadata.j7tracker.io' and s5>=3
    c = (row.get('creator_coins_bought_before') or 0)>=1 and s5>=3 and age<=10
    d = (row.get('launch_dev_buy_sol') or 0)>=2.5 and (row.get('launch_snipers') or 0)>=2 and s5>=3
    return bool(a or b or c or d)
```

Rule `tweet_fresh_hot`: Coin links a specific tweet, is at most 10 s old, and 3+ SOL has been bought in the last 5 s

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('coin_age_s') or 999)<=10 and (row.get('tape_sol_in_5s') or 0)>=3
```

Rule `known_creator_hot`: Creator whose coins the wallet has bought before, coin at most 10 s old, 3+ SOL in last 5 s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('tape_sol_in_5s') or 0)>=3 and (row.get('coin_age_s') or 999)<=10
```

Rule `thirdparty_devbuy_active`: Launched with a third-party tool (not ipfs.io), dev bought 2.5+ SOL, not mayhem, curve 15%+ and a trade in the last second

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h!='ipfs.io' and (row.get('launch_dev_buy_sol') or 0)>=2.5 and (row.get('tape_curve_progress') or 0)>=0.15 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=1 and not row.get('coin_mayhem')
```

Rule `token_quote_active`: Priced in a non-SOL, non-USDC token, curve 10%+, trade in the last second

```python
def rule(row):
    q=row.get('coin_quote') or 'SOL'
    return q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v') and (row.get('tape_curve_progress') or 0)>=0.10 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=1
```

Rule `tweet_any_age_surge`: Tweet-linked coin with a 10+ SOL burst of buying in the last 5 s, any age

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('tape_sol_in_5s') or 0)>=10
```

