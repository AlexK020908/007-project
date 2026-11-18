# Playbook: 9qz7

Made by: agent, without copytrading columns. 26 turns, $1.29.

## What the agent found

### In one sentence
Wallet 9qz7 is a launch sniper bot: about two-thirds of its first buys land in the very second a coin launches. It goes for non-mayhem launches with a big creator buy, from a third-party launch tool, linking a fresh tweet, and often from creators it has bought before. The rest of its buys are momentum entries into coins where 2+ SOL just came in and the price is at its high.

### The coins it buys
- **Not mayhem mode**: 99.9% of its buys vs 66% of skipped coins. Of 8,495 mayhem coins it bought 4.
- **Launch-second timing**: 64% of its buys happen at coin age 0 (under 1 s), vs 0% of skipped coins; 75% happen before 8 s, vs 21%. It mostly skips coins aged 8–28 s: 9% of buys vs 54% of skipped.
- **Big creator buy at launch**: creator spent 2+ SOL in 61% of buys vs 21% of skipped. Over 5 SOL bought in the first second: 59% vs 21%.
- **Snipers in the launch block** (1–4 of them): 61% of buys vs 26% of skipped.
- **Twitter link is a specific tweet**: 77% vs 40%. No Twitter link at all: 9% vs 46%. The tweet is usually very fresh: posted under 7.5 s before the coin (or after it) in 29% of buys vs 9%. A tweet author whose coins it bought before: 41% vs 16%.
- **Third-party launch tool**: j7tracker 39% vs 17%, uxento 14% vs 4%, rapidlaunch and extraction.live about 2% each vs under 1%. pump.fun's own site (ipfs.io): only 29% vs 64%.
- **Creators it has bought from before**: 60% vs 15%; 8+ earlier coins from the same creator: 24% vs 4%. These creators launch a lot (10–54 launches in 24 h: 32% vs 23%) and many of their coins took off (113+ hit 2x: 45% vs 19%).
- **Priced in a token other than SOL** (pump token, SPCX, tokenised stocks): 25% vs 14% (with USDC excluded). USDC-priced coins: 0.15% vs 1.9%.
- **Names**: tweet- and news-driven names ("Tesla Cat", "The Yellow Vest", "The Wealth Spider", "Call Inu"). They are usually not the first of their kind; similar names had launched minutes to hours before.

### Who it copies
It does not follow a list of wallets. Of 2.47M big buys (0.5+ SOL) by others, it bought right after 0.32%. That rate rises with size: 0.16% at 0.5–1 SOL, 0.47% at 1–2 SOL, 0.48% at 2–5 SOL, 0.61% at 5+ SOL.

The buys it lands behind are mostly in the same block (76%), on average about 150 places back. That is a launch-block sniper sharing a block with other snipers, not a bot copying a leader.

Some wallets show high lift, e.g. 6ejT3iUN… (44 of 101 big buys, 44%), 62qEWURT… (40/90), 5keZDfGz… (34/72), decu 4vw54Bm… (48/317, 15%), cented CyaE1Vx… (46/568, 8%). These are most likely co-snipers or the creators' own launch buys hitting the same coins. They add nothing beyond "it's a launch block".

The lead_* columns weren't in this dataset, so I couldn't measure prior follows of a specific leader.

### When it buys
- **A trade in the current second**: 96% of buys vs 19% of skipped. It never buys a coin quiet for 3+ s (0% vs 51%).
- **Price at its all-time high**: 77% vs 35%.
- **2+ SOL bought in the last 5 s**: 80% vs 11%.
- **Curve 13%+ filled**: 74% vs 20%. Market cap 38+ SOL: 62% vs 21%.
- **Older buys** (the third not bought at launch): it enters coins whose curve is 20%+ filled (88% of those buys), usually 30 s+ old, while money is still pouring in.

### What it avoids
- Mayhem coins.
- Coins with no buying in the last 5 s (52% of skipped, 0.04% of buys).
- Coins at curve under 3% (55% of skipped, 7% of buys).
- Tiny creator buys under 0.5 SOL (54% of skipped, 15% of buys).
- Coins with no Twitter link, and USDC-priced coins.
- Busy, already-sold-into coins in their first 30 s. Its wrong picks have about 23 buys in 30 s vs 4 for its right picks.

### Traits that don't matter
Name and ticker length, telegram (99% empty either way), website, description (it slightly prefers none: 65% vs 54%), metas (meta_similar_1h is about the same), exact-ticker trends and Twitter profile links make little or no difference. Vamps of coins that already took off are slightly avoided (29% vs 37%).

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| A trade in the last second | 3 | 96% | 19% |
| Coin under 1 s old (launch block) | 3 | 64% | 0% |
| Not mayhem mode | 2 | 99.9% | 66% |
| Price at its all-time high | 1 | 77% | 35% |
| Wallet bought this creator's coins before | 1 | 60% | 15% |
| 2+ SOL bought in the last 5 s | 1 | 80% | 11% |
| Priced in a token other than SOL or USDC | 1 | 25% | 14% |

- **Thresholds:** a coin judged alone counts as a buy at 8+ points (out of 12). For one pick per moment, take the top-scoring coin if it has 5+ points; ties go to the most recently created coin.
- **Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.936 | 0.754 | 0.835 |
| One pick per moment | 0.937 | 0.957 | 0.947 |

This beats the simple learner's baseline (0.822 / 0.916). The playbook is submitted; its held-out score wasn't shown to me.

### Left unexplained and caveats
- **Timing signs dominate.** "Launch second" and "trade in the last second" do most of the work. Part of that is how the data was built: skipped coins are older by design.
- **Same-second signs.** "Launch second" and "trade in the last second" need fills from the same block, which only a bot sees in time. A person couldn't act on them.
- **Profile signs that didn't survive validation.** Tweet links, launch tool and creator buy size separate buys strongly on their own. As playbook signs they added nothing once timing was in, so they're described above but not scored.
- **Remaining misses.** About 4% of moments are buys of coins aged roughly 5–15 s that the checklist misses. XGBoost catches most of them, so some timing pattern is still unexplained.
- **No leader columns.** Copytrading was judged only from the leaders tool.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| active_now (3 points) | a trade in the last second | 0.3442 | 0.9543 | 3.6447 | 0.3413 | 0.9579 |
| launch_second (3 points) | coin under 1 s old (launch block) | 1.0 | 0.5887 | 10.5901 | 1.0 | 0.6348 |
| at_high (1 point) | price at its all-time high | 0.1806 | 0.7137 | 1.912 | 0.1861 | 0.7609 |
| not_mayhem (2 points) | not mayhem mode | 0.1332 | 1.0 | 1.4102 | 0.136 | 0.9984 |
| known_creator (1 point) | wallet bought this creator's coins before | 0.2692 | 0.5833 | 2.8512 | 0.2982 | 0.6014 |
| money_5s (1 point) | 2+ SOL bought in the last 5 s | 0.4185 | 0.8145 | 4.432 | 0.4302 | 0.8043 |
| token_quote (1 point) | priced in a token other than SOL or USDC | 0.1573 | 0.2513 | 1.6656 | 0.1554 | 0.2489 |
| **a score of 8 or more** | | **0.8773** | **0.711** | 9.2904 | 0.9062 | 0.7547 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher coin_created_at | **0.9043** | **0.953** | 9.577 | 0.93 | 0.9559 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.289**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9963, picks the bought coin 0.9664 of the time.

## Exact rules

Feature `freshness`: minus coin age in slots (younger = higher)

```python
def feature(row):
    v=row.get('coin_age_slots')
    if v is None: return -100000
    return -v
```

Feature `net_buy_ratio_30s`: 

```python
def feature(row):
    i=row.get('tape_sol_in_30s') or 0
    o=row.get('tape_sol_out_30s') or 0
    return i/(o+0.1)
```

Rule `active_now`: a trade in the last second

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<1
```

Rule `launch_second`: coin under 1 s old (launch block)

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<1
```

Rule `at_high`: price at its all-time high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v>=0
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `money_5s`: 2+ SOL bought in the last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=2
```

Rule `token_quote`: priced in a token other than SOL or USDC

```python
def rule(row):
    q=row.get('coin_quote')
    return q is not None and q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

