# Playbook: 3pwx

Made by: agent. 13 turns, $0.63.

## What the agent found

### In one sentence
Wallet 3pwx is a bot that buys new pump.fun coins launched off a tweet, where the creator put real money in and the coin is already crowded but still cheap (market cap under about 65 SOL). In about 30% of its buys it lands in the same block right behind one of six wallets it copies.

### The coins it buys
- **Linked to a specific tweet**: 92% of its buys vs 37% of skipped coins. Coins with no Twitter link are 3% of buys vs 49% of skipped. Profile links (5% vs 14%) and community links (0.2% vs 0.3%) don't help. The tweet is fresh: 62% of buys were launched within 34 s of the tweet, vs 17% of skipped coins.
- **Never mayhem mode**: 0% of buys vs 32% of skipped coins.
- **Big creator buy at launch**: 66% of buys had a creator buy of 3+ SOL vs 21% of skipped. Only 5% of buys had a creator buy under 0.5 SOL, vs 55% of skipped.
- **A busy launch**:
  - Launch-block snipers: 88% of buys had at least one vs 38% of skipped.
  - First second: 63% of buys had 5+ buys vs 19% of skipped.
  - First 5 seconds: 71% of buys had 10+ SOL come in vs 20% of skipped.
  - Waiting bots: 66% of buys had 8+ wallets with failed transactions on the coin vs 11% of skipped.
- **Third-party launch tools, not pump.fun's own site**: ipfs.io (pump.fun) is 20% of buys vs 69% of skipped. J7 Tracker is 31% vs 13%, Uxento 17% vs 5%, and RapidLaunch 5% vs 2%.
  - storage.googleapis.com is 14% of buys vs 0.9% of skipped, and those coins are bought 62% of the time. With a tweet link and 5+ SOL in, it's 92%.
- **Creators it already knows**: 31% of buys come from a creator whose coins it had bought 6+ times before, vs 3% of skipped. 24% come from a tweet author it had bought 6+ times before, vs 4%. Creators with 3+ earlier coins that filled their curve: 47% of buys vs 23% of skipped.
- **Known wallets already in**: 17% of buys vs 2% of skipped. These are 9qz7, truno, decu, fhbh_copybot and cented.
- **Names**: they follow the news of the moment (MLK "Martin Looter King", "Solana Intelligence", Tanuki raccoon). It often buys one of several copies with the same name launched minutes apart. Same ticker 1–3 times in 6 h: 39% of buys vs 23% of skipped.
  - It avoids clear vamps of a coin that already took off: 3+ such earlier coins in 2% of buys vs 8% of skipped.
  - Name and ticker length barely matter: names over 14 characters are 29% of buys vs 21% of skipped; ticker lengths are identical.

### Who it copies
It copytrades a fixed list of wallets.
- **How often:** 37% of its buys land in the same block right behind another buy, vs 3% of skipped coins. In half of the copies from its list it is 1–3 places behind the leader.
- **Leader size:** the leader's buy is usually 0.5–3.5 SOL. A same-block buy of 0.5+ SOL just ahead means it buys 89% of the time.
- **Six wallets cover 529 buys (31%)**, each bought within a block before it. When one of them buys a coin first, it buys too every time (100% precision on the training part).
- **None of the six has a known name.**

| Wallet | Big buys | Times followed | Follow rate | Delay | First buys in this data |
|---|---|---|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 1,451 | 301 | 21% | 98% same block, about 22 places behind | 192 |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 1,286 | 271 | 21% | 97% same block | 165 |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 1,275 | 142 | 11% | 99% same block | 105 |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | — | 50 | 4% | — | 28 |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | — | 35 | 4% | — | 23 |
| 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa | — | 23 | 5% | — | 16 |

It does not react to just any big buy:
- Its follow rate for big buys in general is near zero.
- It falls as buys get bigger: about 0.1× the average for buys of 5+ SOL.
- It almost never follows buys on PumpSwap (0.03×).

### When it buys
- **Age:** later than the typical candidate. 43% of buys are on coins 135–570 s old, vs 23% of skipped.
- **Activity so far:** 82% of buys had 20+ SOL in, vs 19% of skipped. 84% had 8+ holders, vs 18%.
- **Price:** still cheap and often after a dip.
  - Market cap is 29–65 SOL.
  - Among coins that fit the profile, 34% of buys are 63%+ below their high, vs 15% of skipped.
  - Coins above 64 SOL market cap are only 10% of in-profile buys, vs 42% of in-profile skipped.
- **Last seconds:** 1–2 buys in the last 5 s rather than a frenzy. The last trade is usually in the same second (52% of in-profile buys vs 35% of skipped).
- **Hour of day:** makes no difference.

### What it avoids
- Mayhem-mode coins (it never buys them).
- Coins with no Twitter link.
- Coins priced in USDC (0 buys out of 471 rows).
- Dead launches: creator buy under 0.5 SOL, under 0.6 SOL in, or 0–1 holders.
- Coins already past about 65 SOL market cap, or graduated to PumpSwap.
- Copies of coins that already took off.

### Traits that don't matter
Telegram, website, and description length (beyond a slight tilt toward 27–48 characters); ticker length; hour of day; the creator's raw launch count; and being priced in a non-SOL token other than USDC.

### The playbook
Combined on the training part: 61% precision and 80% recall (lift 6.7). That final playbook has been submitted.

| # | Rule | Precision | Recall |
|---|---|---|---|
| 1 | **Copy the list:** one of ArxbN, H63Db, Bprq8, DbPzF, 3FPjP or 4F6Zb bought this coin within the last block. *Uses same-block data, so only a bot can act on it.* | 100% | 31% |
| 2 | **Same-block whale:** a tweet-linked coin where 0.5+ SOL was bought in the same block just ahead. *Uses same-block data.* | 89% | 31% |
| 3 | **Google-hosted tweet coin:** launched through storage.googleapis.com, linked to a tweet, 5+ SOL in. | 92% | 12% |
| 4 | **Hot tweet launch:** tweet link, not mayhem, creator buy of 1+ SOL, 20+ SOL in, 8+ holders, market cap under 65 SOL. | 63% | 61% |
| 5 | **Tweet, third-party tool, bots waiting:** tweet link, a launch tool other than pump.fun's site, 10+ SOL in, 5+ holders, market cap under 65 SOL, and 6+ wallets with failed transactions. | 62% | 50% |

### Left unexplained and caveats
- **Unexplained buys:** 20% of buys aren't covered. They are mostly tweet-linked coins on the edge of the thresholds (10–20 SOL in, slightly higher market cap).
- **Possible look-ahead in rule 1:** the list of six wallets was chosen using the whole training period, so its 100% precision is partly look-ahead. The list may change in the held-out weeks.
- **Rules 1 and 2 aren't usable by a person:** they rely on seeing trades in the same block, which only a bot can do. A person can only use rules 3–5.
- **Age bias:** skipped coins skew younger. Most of the age effect comes along with "already 20+ SOL in" rather than being a separate preference.
- **Statistical model:** a gradient-boosted model reaches AUC 0.98. The leftover signal is mainly in exact holder, trader and SOL-in counts, which these round thresholds only approximate.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| copy_leaders | one of 6 followed wallets (ArxbN, H63Db, Bprq8, DbPzF, 3FPjP, 4F6Zb) bought within 1 block before (same-block, bot signal) | 1.0 | 0.2597 | 10.9925 | 1.0 | 0.306 |
| same_block_big | 0.5+ SOL bought in same block just ahead on a tweet coin (same-block, bot signal) | 0.8539 | 0.2269 | 9.3869 | 0.8923 | 0.3065 |
| google_host_tweet | storage.googleapis.com launch + tweet link + 5 SOL in | 0.9313 | 0.1821 | 10.2373 | 0.9244 | 0.1203 |
| tweet_hot_launch | tweet, not mayhem, dev buy>=1 SOL, 20+ SOL in, 8+ holders, mcap<65 SOL | 0.566 | 0.4418 | 6.2214 | 0.631 | 0.6142 |
| tweet_tool_waiters | tweet, third-party tool, 10+ SOL in, 5+ holders, mcap<65, 6+ failed-tx wallets | 0.5669 | 0.4239 | 6.2313 | 0.6158 | 0.4951 |
| **any rule** | | **0.5885** | **0.7194** | 6.4694 | 0.612 | 0.801 |

Buys no rule explains (held-out): **0.2806**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Feature `leader_ahead`: one of the 6 top followed wallets bought within 1 block before

```python
L={'ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP','H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM','Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH','DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK','3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX','4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa'}
def feature(row):
    a = row.get('lead_prev_wallet') in L and (row.get('lead_prev_slots_before') if row.get('lead_prev_slots_before') is not None else 99)<=1
    b = row.get('lead_big_wallet') in L and (row.get('lead_big_slots_before') if row.get('lead_big_slots_before') is not None else 99)<=1
    return bool(a or b)
```

Feature `prev_same_block`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s==0: return 'same block'
    if s<=2: return '1-2 blocks'
    return '3+ blocks'
```

Feature `leader_id`: 

```python
L={'ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP':'ArxbN','H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM':'H63Db','Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH':'Bprq8','DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK':'DbPzF','3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX':'3FPjP','4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa':'4F6Zb'}
def feature(row):
    if not row.get('leader_ahead'): return 'none'
    w=row.get('lead_prev_wallet')
    if w in L: return L[w]
    return L.get(row.get('lead_big_wallet'),'other')
```

Rule `copy_leaders`: one of 6 followed wallets (ArxbN, H63Db, Bprq8, DbPzF, 3FPjP, 4F6Zb) bought within 1 block before (same-block, bot signal)

```python
def rule(row):
    return bool(row.get('leader_ahead'))
```

Rule `same_block_big`: 0.5+ SOL bought in same block just ahead on a tweet coin (same-block, bot signal)

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=0.5 and row.get('info_twitter_kind')=='tweet'
```

Rule `google_host_tweet`: storage.googleapis.com launch + tweet link + 5 SOL in

```python
def rule(row):
    return row.get('coin_launch_host')=='storage.googleapis.com' and row.get('info_twitter_kind')=='tweet' and (row.get('tape_sol_in') or 0)>=5
```

Rule `tweet_hot_launch`: tweet, not mayhem, dev buy>=1 SOL, 20+ SOL in, 8+ holders, mcap<65 SOL

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and (row.get('launch_dev_buy_sol') or 0)>=1 and (row.get('tape_sol_in') or 0)>=20 and (row.get('holders') or 0)>=8 and (row.get('tape_mcap_sol') or 0)<65
```

Rule `tweet_tool_waiters`: tweet, third-party tool, 10+ SOL in, 5+ holders, mcap<65, 6+ failed-tx wallets

```python
def rule(row):
    h=row.get('coin_launch_host')
    return row.get('info_twitter_kind')=='tweet' and h not in (None,'ipfs.io') and (row.get('tape_sol_in') or 0)>=10 and (row.get('holders') or 0)>=5 and (row.get('tape_mcap_sol') or 0)<65 and (row.get('waiters_failed_wallets') or 0)>=6
```

