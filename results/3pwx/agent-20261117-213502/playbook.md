# Playbook: 3pwx

Made by: agent. 26 turns, $1.20.

## What the agent found

### In one sentence
Wallet 3pwx is a bot. About 39% of its buys land right behind one of 8 wallets it follows, usually in the same block. Its other buys are coins launched off a fresh tweet, often through a third-party launch tool, that have already drawn a lot of money and bots and have fallen back to a 30–60 SOL market cap.

### The coins it buys
- **Linked to a specific tweet posted minutes before launch.** 91% of its buys link a specific tweet vs 38% of skipped coins; with the tweet under 5 minutes old it's 87% vs 28%. Only 3% of buys have no Twitter link, vs 48% of skipped coins.
- **Never mayhem mode.** 0% of its buys vs 32% of skipped coins.
- **Heavy activity before it buys.** 20+ SOL bought so far: 82% vs 20%. 8+ holders: 87% vs 20%. 8+ bot wallets with failed transactions waiting on it: 70% vs 13%.
- **Big launch.** 7.6+ SOL spent in the first second: 65% vs 21%. Creator's own buy at launch is 3+ SOL in 63% of buys vs 21%. Snipers in the launch block: 87% vs 38%.
- **Third-party launch tools.** 77% of buys vs 28% of skipped coins (pump.fun's own site, ipfs.io: 21% vs 68%).
  - j7tracker: 30% vs 14%.
  - uxento: 17% vs 5%.
  - storage.googleapis.com: 15% vs 0.9%, and 63% of coins from this tool get bought.
- **Creators and tweet authors it has bought from before.** It had bought this creator's coins before in 59% of buys vs 11%. It had bought 3+ coins off the same tweet author in 37% vs 6%. Creators whose earlier coins hit 5x 23+ times: 38% vs 15%.
- **Priced in other tokens.** Slightly favoured (it also buys coins priced in pump, SPCX and other tokens), but never coins priced in USDC (0 of 406 rows).

### Who it copies
- **It copytrades a fixed list, not any big buy.**
  - Of the 0.5+ SOL buys by other wallets, it followed 730, which is about 55% of its 1,328 buys. 81% of those follows were in the same block.
  - Size barely matters: the lift is 1.5 for 1–2 SOL buys and 0.04 for 5+ SOL buys, so it isn't reacting to big buys in general.
  - 31% of its buys sit right behind same-block buys, vs 3% of skipped coins.
- **The 8 wallets it follows** (none of them are on the known list):

| Wallet | Times followed | Follow rate | Same block | Places behind |
|---|---|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 163 of 932 | 17.5% | 98% | ~22 |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 128 of 1,024 | 12.5% | 98% | ~14 |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 88 of 755 | 11.7% | — | ~22 |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | 41 of 1,100 | 3.7% | — | — |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | 31 of 664 | 4.7% | — | — |
| 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa | 23 of 460 | 5.0% | — | — |
| 4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt | 12 of 698 | 1.7% | — | — |
| 5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n | 7 of 467 | 1.5% | — | — |

- One of these 8 bought the coin in the previous 30 s in **39% of its buys vs 0% of skipped coins**.
- This signal depends on same-block trades, which only a bot can see in time.

### When it buys
- **Coin age:** usually 2–10 minutes old. 43% of its buys are 136–570 s old vs 23% of skipped coins.
- **Market cap:** 30–60 SOL in 76% of buys vs 27%. Below 28 SOL almost never (0.2% vs 27%).
- **Curve progress:** above 0.14 in 66% of buys vs 21%.
- **Price:** often after a dump. Price is down 50%+ from its high in 47% of the non-copy buys vs 25%, and down in the last 30 s in 36% vs 16% overall.
- **Recent trading:** the coin traded in the last 8 s in 91% of buys vs 48%. When copying, there is a 1+ SOL buy just ahead of it.

### What it avoids
- Mayhem-mode coins and coins priced in USDC: it never bought either.
- Coins with no Twitter link, or only a profile link (6% of buys vs 13%).
- Coins from pump.fun's own site with no activity.
- Coins with fewer than 2 holders or under 1 SOL bought.
- Creators that launch 8+ coins an hour (6% vs 21%).
- Vamps of names that already took off (3+ such matches: 2% vs 8%).

### Traits that don't matter
Ticker and name length, Telegram links, websites, description length, hour of day, its own buying rhythm, and dev buy size within the profile. Metas and copies are weak: it slightly favours names with 1–2 similar recent launches (37% vs 23%). The names themselves are generic and come from the tweets (Jim‑Bob, sad hamster, Aura Horse), with no theme it chases.

### The playbook
| Sign | Points | Share of buys | Share of skipped coins |
|---|---|---|---|
| One of the 8 followed wallets bought it in the last 30 s (same-block, bot-only) | 3 | 39% | 0% |
| Launched with the storage.googleapis.com tool | 2 | 15% | 0.9% |
| Market cap 30–60 SOL | 2 | 76% | 27% |
| Twitter link is a tweet under 5 min old at launch | 1 | 87% | 28% |
| 20+ SOL bought so far | 1 | 82% | 20% |
| 8+ holders | 1 | 87% | 20% |
| Traded in the last 8 s | 1 | 91% | 48% |
| 8+ bot wallets with failed transactions waiting | 1 | 70% | 13% |
| It bought 3+ coins off this tweet author before | 1 | 37% | 6% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7+. For one pick per moment, it takes the top-scoring coin if that score is 5+; ties go to more waiting bot wallets.
- **Validation:** each coin alone, F1 0.80 (precision 0.81, recall 0.78). One pick per moment, F1 0.88 (precision 0.90, recall 0.87). The simple single-column checklist scored 0.71 and 0.80.
- **Most important signs:** without the followed-wallet sign the scores drop to 0.69 and 0.77; without the market-cap band they drop to 0.72 and 0.85.

### Left unexplained and caveats
- **The follow list may be the same operator.** The 8 wallets appear in 0% of the skipped coins, which is so clean they may be sibling wallets of the same operator rather than independent leaders.
- **The follow list could go stale.** It was built on training time, and none of the 8 wallets are named.
- **Same-block dependence.** The copy sign only works for a bot.
- **Missed buys.** In about 20% of moments the checklist still picks a skipped coin. The missed buys are quieter: the last buy was about 24 blocks back, with nothing bought in the last 5 s. XGBoost picks the right coin in about half of those cases, so some timing logic is still unexplained.
- **Age bias.** Skipped coins tend to be older, so the age and recent-activity signs are partly an age effect.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| followed_wallet (3 points) | one of the 8 followed wallets bought in the last 30s | 1.0 | 0.3881 | 10.9925 | 1.0 | 0.4349 |
| fresh_tweet (1 point) | Twitter link is a tweet posted < 5 min before launch | 0.2297 | 0.7149 | 2.5254 | 0.2408 | 0.8797 |
| google_tool (2 points) | launched via the storage.googleapis.com tool | 0.7843 | 0.2388 | 8.6216 | 0.6189 | 0.14 |
| heavy_volume (1 point) | 20+ SOL bought so far | 0.2995 | 0.7433 | 3.2918 | 0.2978 | 0.8253 |
| crowded (1 point) | 8+ holders | 0.3144 | 0.8522 | 3.4564 | 0.3019 | 0.8606 |
| mcap_band (2 points) | market cap 30-60 SOL | 0.2192 | 0.8045 | 2.4095 | 0.2153 | 0.7744 |
| recent_trade (1 point) | traded in the last 8 s | 0.1603 | 0.9254 | 1.762 | 0.1594 | 0.915 |
| bot_waiters (1 point) | 8+ wallets with failed txs on it | 0.3535 | 0.6552 | 3.8854 | 0.3622 | 0.6975 |
| repeat_tweet_author (1 point) | wallet bought 3+ coins off this tweet author before | 0.2798 | 0.3716 | 3.0754 | 0.3514 | 0.3788 |
| **a score of 7 or more** | | **0.7396** | **0.691** | 8.1303 | 0.7845 | 0.7224 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher waiters_failed_wallets | **0.7991** | **0.7716** | 8.7838 | 0.8512 | 0.8236 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.309**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Feature `follow_list_recent`: 2 = last buy or biggest 2s buy by a followed wallet; 1 = followed wallet among 30s buyers

```python
L = ["ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa","4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt","5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n"]
def feature(row):
    w = row.get('who_buyers_30s') or ''
    p = row.get('lead_prev_wallet') or ''
    b = row.get('lead_big_wallet') or ''
    if p in L or b in L:
        return 2
    for x in L:
        if x in w:
            return 1
    return 0
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('', 'ipfs.io', 'gateway.pinata.cloud')
```

Feature `fresh_tweet`: 

```python
def feature(row):
    a = row.get('info_tweet_age_s')
    return row.get('info_twitter_kind') == 'tweet' and a is not None and a < 300
```

Feature `follows_any`: 

```python
def feature(row):
    a = row.get('lead_prev_wallet_followed') or 0
    b = row.get('lead_big_wallet_followed') or 0
    return (row.get('follow_list_recent') or 0) >= 1 or a >= 3 or b >= 3
```

Feature `buy_just_before`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return 'same_block'
    if s <= 2: return '1-2'
    if s <= 10: return '3-10'
    return '>10'
```

Rule `followed_wallet`: one of the 8 followed wallets bought in the last 30s

```python
def rule(row):
    return (row.get('follow_list_recent') or 0) >= 1
```

Rule `fresh_tweet`: Twitter link is a tweet posted < 5 min before launch

```python
def rule(row):
    return bool(row.get('fresh_tweet'))
```

Rule `google_tool`: launched via the storage.googleapis.com tool

```python
def rule(row):
    return row.get('coin_launch_host') == 'storage.googleapis.com'
```

Rule `heavy_volume`: 20+ SOL bought so far

```python
def rule(row):
    v=row.get('tape_sol_in'); return v is not None and v>=20
```

Rule `crowded`: 8+ holders

```python
def rule(row):
    v=row.get('holders'); return v is not None and v>=8
```

Rule `mcap_band`: market cap 30-60 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol'); return v is not None and 30<=v<=60
```

Rule `recent_trade`: traded in the last 8 s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade'); return v is not None and v<=8
```

Rule `bot_waiters`: 8+ wallets with failed txs on it

```python
def rule(row):
    v=row.get('waiters_failed_wallets'); return v is not None and v>=8
```

Rule `repeat_tweet_author`: wallet bought 3+ coins off this tweet author before

```python
def rule(row):
    v=row.get('info_tweet_author_bought_before'); return v is not None and v>=3
```

