# Playbook: 3pwx

Made by: agent, without offchain columns. 33 turns, $1.49.

## What the agent found

### In one sentence
Wallet 3pwx is a copy bot. It buys busy pump.fun coins launched through third-party tools by serial creators it already knows, often in the same block as a fixed set of about 8 wallets. When it isn't copying, it buys coins that are trading right now after falling 45% or more from their high.

### The coins it buys
- **Never mayhem mode:** 0% of its buys vs 32% of skipped coins.
- **Busy coins:** 50+ distinct buyers in 69% of buys vs 12% of skipped. Median holders are 24 vs 2, median trades 105 vs 6.
- **Third-party launch tools, not pump.fun's own site:** ipfs.io (pump.fun) is only 21% of buys vs 68% of skipped.
  - metadata.j7tracker.io: 30% vs 14%
  - meta.uxento.io: 17% vs 5%
  - storage.googleapis.com: 15% vs 0.9%. It bought 63% of the coins it saw from this host.
  - m.rapidlaunch.io: 5% vs 2%
- **Creators it has bought from before:** 59% of buys vs 11% of skipped.
- **Creators whose earlier coins reached 5x:** 80% vs 50%. Prolific creators (25–245 earlier coins) are 39% of buys vs 25% of skipped.
- **A strong launch:**
  - Creator's own buy at launch of 1 SOL or more: 88% vs 35%. Of 3 SOL or more: 63% vs 21%.
  - 5+ SOL bought in the first 5 seconds: 89% vs 31%.
  - At least one sniper in the launch block: 87% vs 38%.
- **Bots crowding the coin:** 10+ wallets with failed transactions on it in 63% of buys vs 10%.
- **Known wallets already in:** 17% vs 2%.
- **Further along the curve:** progress of 0.14 or more in 66% of buys vs 21%. Market cap above 38.6 SOL in 56% vs 22%.
- **Cashback launches:** 30% vs 16%.
- **Names and themes:** no theme it chases. Names are generic ("The Office", "Elon Muk", "Human Language Model"). Having 1–4 similar names in the last hour is slightly more common (48% vs 30%). It buys copies of a name as readily as originals, and vamps of coins already taking off don't matter (18% vs 14% with 1–2 rising look-alikes).

### Who it copies
It does copy, and from a fixed list of wallets rather than from any big buy.
- **No reaction to big buys in general:** the follow rate for big buys overall is about 0, and it doesn't rise with size. Buys of 5+ SOL were followed only once.
- **The list:** eight wallets account for most of the follows.

| Wallet | Big buys | Times followed | Follow rate |
|---|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 932 | 163 | 17.5% |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 1,024 | 128 | 12.5% |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 755 | 88 | 11.7% |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | 664 | 31 | 4.7% |
| 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa | 460 | 23 | 5.0% |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | 1,100 | 41 | 3.7% |
| 4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt | 698 | 12 | 1.7% |
| 5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n | 467 | 7 | 1.5% |

- **None of these wallets has a known name.**
- **How often:** one of the eight bought in the 30 seconds before in 39% of its buys vs 0% of skipped coins.
- **How close behind:**
  - In 20% of its buys, a buy of 0.5 SOL or more landed in the same block, at most 20 places ahead. That happens on 0.02% of skipped coins.
  - The leader's buy is usually 0.5–5 SOL.
  - For the top wallets, 95–98% of follows are in the same block, about 14–22 places behind.
- **Bot-only:** these same-block signs only work for a bot that sees the leader's transaction before it lands. A person couldn't act on them in time.

### When it buys
- **Coin age:** often older than the alternatives. 43% of buys are 136–570 seconds old vs 23% of skipped.
- **Trading right now:** last trade within 2 seconds in 73% of buys vs 32%. At least one buy in the last 5 seconds in 70% vs 32%.
- **After a dip:** 45% or more below its high in 49% vs 29%. When it isn't copying, it often buys while the price is falling over the last 30 seconds.
- **Time of day:** hour of day makes no difference.

### What it avoids
- Mayhem coins (never bought).
- Coins priced in USDC (EPjF…; 0 buys).
- Fresh coins launched on pump.fun's own site (ipfs.io) with no dev buy and no snipers:
  - market cap 28 SOL or less: 0.15% of buys vs 27% of skipped
  - fewer than 6 trades: 2% vs 28%
- Dead coins: no failed bot transactions in only 4% of buys vs 55% of skipped.

### Traits that don't matter
Name and ticker length, name themes, vamps, trends of the exact same name, coins priced in other tokens (apart from USDC), create version (v1/v2), hour and weekday, and the wallet's own recent pace. I couldn't check socials (Twitter link kind, website, telegram, description) because those fields aren't in the data.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| One of the 8 listed wallets bought in the last 30 seconds | 3 | 39% | 0% |
| A buy of 0.5 SOL or more in the same block, at most 20 places ahead (same-block, bot-only) | 3 | 20% | 0.02% |
| 45% or more below its high | 2 | 49% | 29% |
| 50+ distinct buyers | 1 | 70% | 12% |
| It has bought this creator's coins before | 1 | 59% | 11% |
| 10+ wallets with failed transactions on the coin | 1 | 63% | 10% |
| Creator had an earlier coin reach 5x | 1 | 80% | 50% |
| 5+ SOL bought in the first 5 seconds | 1 | 89% | 31% |
| Last trade within 2 seconds | 1 | 73% | 32% |
| Launch metadata on storage.googleapis.com | 1 | 15% | 0.9% |
| The last or biggest recent buyer is a wallet it has followed before | 1 | 33% | 1% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more. For one pick per moment, the top-scoring coin is taken if it scores 5 or more; ties go to more SOL bought in the last 5 seconds.
- **Each coin alone (validation):** precision 0.82, recall 0.77, F1 0.79.
- **One pick per moment (validation):** precision 0.91, recall 0.88, F1 0.90.
- **Against the simple checklist:** it scored 0.66 and 0.79 on the same measures.
- **On the rows explored:** F1 is 0.67 alone and 0.75 one pick per moment.
- **Submitted:** this is the version that scored best on validation, and it is now the final submission.

### Left unexplained and caveats
- **Gap to XGBoost:** XGBoost picks the bought coin in 1,154 of 1,328 moments vs 981 for the playbook. In about 62–65% of the moments where the playbook gets it wrong, XGBoost gets it right.
- **What the misses look like:** they are buys with no recent leader, where the last buy was about 20 blocks earlier. These seem to be independent buys of strong-profile coins that the checklist can't tell apart from similar coins.
- **The leader list is fixed in time:** it comes from training time, and the copying signs depend on those wallets staying active. If the bot changes its list, the 3-point sign will decay.
- **"Followed before" counts training time only:** that column counts follows made during training time, so on later data it can only include wallets that were already being followed then.
- **"Older" may not be real:** buys being older is partly because busy coins need time to collect buyers.
- **The dip sign may not be real:** buying after a 45% drop may reflect where the price stands when the leader buys, rather than a choice the wallet makes.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| listed_leader_30s (3 points) | one of the 8 followed wallets bought in last 30s | 1.0 | 0.3881 | 10.9925 | 1.0 | 0.4349 |
| big_buy_right_ahead (3 points) | 0.5+ SOL buy in the same block, within 20 places ahead | 0.9815 | 0.2373 | 10.789 | 0.9843 | 0.2539 |
| buyers_50 (1 point) | 50+ distinct buyers | 0.3593 | 0.6119 | 3.95 | 0.3631 | 0.7097 |
| creator_repeat (1 point) | bought this creator before | 0.3209 | 0.5134 | 3.5275 | 0.3546 | 0.6177 |
| waiters (1 point) | 10+ wallets with failed txs | 0.3838 | 0.5866 | 4.2188 | 0.3985 | 0.6281 |
| creator_hit5x (1 point) | creator had an earlier coin reach 5x | 0.1201 | 0.6149 | 1.3204 | 0.1408 | 0.8149 |
| launch_sol5 (1 point) | 5+ SOL bought in first 5s | 0.2305 | 0.8284 | 2.5336 | 0.2278 | 0.8953 |
| active_now (1 point) | last trade within 2 s | 0.1993 | 0.7597 | 2.1908 | 0.1906 | 0.7484 |
| dipped (2 points) | 45%+ below its high | 0.126 | 0.3687 | 1.3846 | 0.1498 | 0.513 |
| gcs_host (1 point) | metadata on storage.googleapis.com | 0.7843 | 0.2388 | 8.6216 | 0.6189 | 0.14 |
| followed_before (1 point) | last/biggest recent buyer is a wallet it has followed before | 0.7826 | 0.3224 | 8.6029 | 0.7974 | 0.3869 |
| **a score of 7 or more** | | **0.7723** | **0.5164** | 8.4898 | 0.7764 | 0.6385 |
| **one pick per moment** | the top score of the moment, if 5 or more, ties to the higher tape_sol_in_5s | **0.7217** | **0.6657** | 7.9331 | 0.8013 | 0.7721 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4836**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.969, picks the bought coin 0.8299 of the time.

## Exact rules

Feature `lead_listed`: 

```python
L={"ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa","4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt","5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n"}
def feature(row):
    return (row.get("lead_prev_wallet") in L) or (row.get("lead_big_wallet") in L)
```

Feature `listed_in_30s`: 

```python
L={"ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa","4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt","5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n"}
def feature(row):
    s=row.get("who_buyers_30s") or ""
    import_re=re
    ws=set(re.split(r"[\\\s,;|]+", s))
    return len(ws & L)>0
```

Feature `third_party_host`: 

```python
def feature(row):
    h=row.get("coin_launch_host") or ""
    return h not in ("ipfs.io","","gateway.pinata.cloud")
```

Feature `followed_max`: 

```python
def feature(row):
    return max(row.get("lead_prev_wallet_followed") or 0, row.get("lead_big_wallet_followed") or 0)
```

Feature `big_buy_just_before`: 

```python
def feature(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return s is not None and b is not None and s>=0.5 and b<=2
```

Feature `prev_buy_close`: 

```python
def feature(row):
    b=row.get('lead_prev_slots_before')
    return b is not None and b<=2
```

Feature `recency`: 

```python
def feature(row):
    b=row.get('lead_prev_slots_before')
    if b is None: return -10000
    return -b
```

Feature `copy_same_block`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before'); p=row.get('lead_prev_places_before'); v=row.get('lead_prev_sol')
    if s is None or p is None or v is None: return False
    return s<=1 and p<=20 and v>=0.4
```

Feature `big_buy_right_ahead`: 

```python
def feature(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before'); p=row.get('lead_big_places_before')
    if s is None or b is None: return False
    return s>=0.5 and b==0 and p is not None and p<=20
```

Rule `listed_leader_30s`: one of the 8 followed wallets bought in last 30s

```python
def rule(row):
    return bool(row.get('listed_in_30s'))
```

Rule `big_buy_right_ahead`: 0.5+ SOL buy in the same block, within 20 places ahead

```python
def rule(row):
    return bool(row.get('big_buy_right_ahead'))
```

Rule `buyers_50`: 50+ distinct buyers

```python
def rule(row):
    v=row.get('tape_buyers')
    return v is not None and v>=50
```

Rule `creator_repeat`: bought this creator before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `waiters`: 10+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `creator_hit5x`: creator had an earlier coin reach 5x

```python
def rule(row):
    v=row.get('creator_prior_hit_5x')
    return v is not None and v>=1
```

Rule `launch_sol5`: 5+ SOL bought in first 5s

```python
def rule(row):
    v=row.get('launch_sol_in_5s')
    return v is not None and v>=5
```

Rule `active_now`: last trade within 2 s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=2
```

Rule `dipped`: 45%+ below its high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v<=-0.45
```

Rule `gcs_host`: metadata on storage.googleapis.com

```python
def rule(row):
    return row.get('coin_launch_host')=='storage.googleapis.com'
```

Rule `followed_before`: last/biggest recent buyer is a wallet it has followed before

```python
def rule(row):
    return (row.get('followed_max') or 0)>=1
```

