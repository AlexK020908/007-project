# Playbook: 3pwx

Made by: no-starter. 23 turns, $0.89.

## What the agent found

I've submitted the final playbook. It is the version that scored best on validation, and its held-out score hasn't come back yet.

### In one sentence
Wallet 3pwx is a copy bot: about 39% of its buys land in the same block as a buy by one of about 8 fixed wallets. The rest are coins tied to a specific tweet, launched through third-party tools, often by creators or tweet authors it has bought before, and usually bought once the coin has 10+ holders and has fallen 40%+ from its high.

### The coins it buys
- **A Twitter link to a specific tweet:** 91% of its buys vs 38% of skipped coins. The tweet is usually under 3 minutes old when the coin launches: 85% vs 27%. The median tweet age is 18 s for buys vs 45 s for skipped coins.
- **A third-party launch tool, not pump.fun's own site (ipfs.io):** 77% vs 28%. By tool:
  - metadata.j7tracker.io: 30% vs 14%
  - meta.uxento.io: 17% vs 5%
  - m.rapidlaunch.io: 5% vs 2%
  - storage.googleapis.com is the sharpest: 15% vs 0.9%, and 63% of coins from it get bought.
  - ipfs.io: only 21% of buys vs 68% of skipped coins.
- **The creator or the tweet's author is one it already bought from:** 66% vs 17%. Six or more earlier coins from the same creator: 31% vs 2.5%.
- **The coin is already well traded:**
  - 10+ holders: 82% vs 17% (median 24 vs 2)
  - more than 7.6 SOL bought in the first second: 65% vs 21%
  - more than 2.96 SOL bought by the creator in its own launch block: 63% vs 21%
  - 4 or more launch snipers: 35% vs 11%
  - more than 360 failed transactions from bots waiting on it: 58% vs 12%
- **Known wallets already in:** 17% vs 2%.

### Who it copies
It copytrades a fixed list of wallets; it does not react to big buys in general.
- **Follow rates:** 12–17% for its top leaders, against about 0.002% for big buys in general. The rate barely changes with size: 0.5–1 SOL buys have a lift of 0.78, 1–2 SOL 1.47, 2–5 SOL 0.94, 5+ SOL 0.04.
- **How close:** 96–100% of these copies land in the same block as the leader's buy, usually 14–22 places behind it.
- **Share of buys:** 39% of buys have a listed wallet buying in the 30 s before. No skipped coin does.
- **Last buy before its own:** 58% of buys come within 7 blocks of it, vs 23% of skipped coins. 31% have another buy in the same block just ahead, vs 3%.
- **Size:** the biggest buy in the 2 s before is 0.88+ SOL for 33% of buys vs 3% of skipped coins.

| Leader wallet | Big buys | Times followed | Follow rate |
|---|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 932 | 163 | 17.5% |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 1,024 | 128 | 12.5% |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 755 | 88 | 11.7% |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | 1,100 | 41 | 3.7% |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | 664 | 31 | 4.7% |
| 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa | 460 | 23 | 5.0% |
| 4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt | 698 | 12 | 1.7% |
| 5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n | 467 | 7 | 1.5% |

None of these wallets is on the known list. Because the copies sit in the same block, this is a bot that sees the leader's transaction before it lands; a person couldn't do it.

### When it buys
- **Curve and market cap:** curve progress above 0.136 for 66% of buys vs 21% of skipped coins. Market cap above 38.6 SOL for 56% vs 22%.
- **Recent buying:** at least one buy in the last 5 s for 70% vs 32%.
- **Age:** it doesn't chase the newest coins. 43% of buys are 136–570 s old vs 23% of skipped coins.
- **Buying the dip:** among coins that fit the profile but had no leader buying, it takes ones that have fallen.
  - 40%+ below the high: 54% overall vs 33%
  - 59%+ below the high, within that profile: 44% vs 16%
  - down over 14% in the last 30 s, within that profile: 33% vs 14%

### What it avoids
- **Mayhem-mode coins:** 0% of buys vs 32% of skipped coins.
- **Coins priced in USDC:** 0% vs 3%.
- **No Twitter link:** 3% vs 48%.
- **No launch-block snipers:** 13% vs 62%.
- **Little bought in the first second (under 1 SOL):** 2% vs 55%.
- **Empty coins with 0–1 holders:** 3% vs 40%.

### Traits that don't matter
Name and ticker length, metas, same-ticker trends, vamps, description, telegram, the creator's 24 h launch count, and its own recent pace (time since its last buy is spread the same as for skipped coins). I didn't run the name-similarity tool to look at specific themes.

### The playbook
| Sign | Points | Buys showing it | Skipped coins showing it |
|---|---|---|---|
| A listed leader wallet bought in the last 30 s (same-block, bot-only) | 3 | 39% | 0% |
| Twitter link is a tweet under 3 minutes old at launch | 1 | 85% | 27% |
| Launched through a third-party tool (not ipfs.io or pinata) | 1 | 77% | 28% |
| Launched through storage.googleapis.com | 1 | 15% | 0.9% |
| 10+ holders | 1 | 82% | 17% |
| It bought this creator's or this tweet author's coins before | 1 | 66% | 17% |
| Price 40%+ below its high | 1 | 54% | 33% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 5 or more. For one pick per moment, the top-scoring coin is taken at a score of 1 or more; ties go to the coin with more holders.
- **Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.90 | 0.75 | 0.82 |
| One pick per moment | 0.89 | 0.89 | 0.89 |

### Left unexplained and caveats
- **The leader sign:** it carries most of the score; without it, validation F1 drops to 0.59 (each coin alone) and 0.72 (one pick). It depends on same-block trades and on the leader list staying the same. If 3pwx switches leaders, the held-out score will fall.
- **Wrong picks:** in 281 moments the playbook picked a skipped coin. XGBoost got about 59% of those right, mostly using how close and how big the last buy was. I couldn't turn that into a sign that held up on validation; generic signs for "recent big buy" and "coin age 2+ minutes" made it worse.
- **Signs that add little:** fresh tweet and third-party tool add almost nothing once the other signs are in, because they overlap with the creator/author history. I kept them because they describe the profile.
- **Dip and age:** skipped coins are a sample and tend to be older, so the dip sign may partly reflect age.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| leader (3 points) | a listed leader wallet bought in last 30s | 1.0 | 0.3881 | 10.9925 | 1.0 | 0.4349 |
| fresh_tweet (1 point) | Twitter link is a tweet under 3 min old at launch | 0.2319 | 0.6687 | 2.549 | 0.2467 | 0.8537 |
| tool (1 point) | third-party launch tool | 0.228 | 0.7045 | 2.5065 | 0.2209 | 0.7762 |
| google_tool (1 point) | metadata hosted on storage.googleapis.com | 0.7843 | 0.2388 | 8.6216 | 0.6189 | 0.14 |
| holders (1 point) | 10+ holders | 0.3342 | 0.7985 | 3.6733 | 0.3249 | 0.8201 |
| known_source (1 point) | it bought this creator's or this tweet author's coins before | 0.2402 | 0.5836 | 2.6401 | 0.28 | 0.6871 |
| dip (1 point) | price 40%+ below its high | 0.1293 | 0.4224 | 1.4211 | 0.1497 | 0.5674 |
| **a score of 5 or more** | | **0.8727** | **0.491** | 9.593 | 0.8652 | 0.609 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher holders | **0.7216** | **0.7313** | 7.9328 | 0.8078 | 0.812 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.509**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Feature `follows_list`: a listed leader wallet bought in last 30s / just before

```python
L={"ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa","4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt","5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n"}
def feature(row):
    w=row.get("who_buyers_30s") or ""
    ws=set(re.split(r"[\\,\s|;]+",w))
    return (row.get("lead_prev_wallet") in L) or (row.get("lead_big_wallet") in L) or bool(ws & L)
```

Feature `third_party_tool`: 

```python
def feature(row):
    h=row.get("coin_launch_host") or ""
    return h not in ("ipfs.io","","gateway.pinata.cloud")
```

Feature `fresh_tweet`: 

```python
def feature(row):
    a=row.get("info_tweet_age_s")
    return row.get("info_twitter_kind")=="tweet" and a is not None and a<180
```

Feature `recent_big_buy`: 

```python
def feature(row):
    s=row.get('lead_big_sol'); d=row.get('lead_big_slots_before')
    return s is not None and d is not None and s>=1 and d<=2
```

Rule `leader`: a listed leader wallet bought in last 30s

```python
def rule(row): return bool(row.get('follows_list'))
```

Rule `fresh_tweet`: Twitter link is a tweet under 3 min old at launch

```python
def rule(row): return bool(row.get('fresh_tweet'))
```

Rule `tool`: third-party launch tool

```python
def rule(row): return bool(row.get('third_party_tool'))
```

Rule `google_tool`: metadata hosted on storage.googleapis.com

```python
def rule(row): return row.get('coin_launch_host')=='storage.googleapis.com'
```

Rule `holders`: 10+ holders

```python
def rule(row): return (row.get('holders') or 0)>=10
```

Rule `known_source`: it bought this creator's or this tweet author's coins before

```python
def rule(row): return (row.get('creator_coins_bought_before') or 0)>=1 or (row.get('info_tweet_author_bought_before') or 0)>=1
```

Rule `dip`: price 40%+ below its high

```python
def rule(row): return (row.get('tape_drawdown_from_max') or 0)<=-0.4
```

