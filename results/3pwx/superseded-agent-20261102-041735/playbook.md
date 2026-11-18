# Playbook: 3pwx

Made by: agent. 13 turns, $0.58.

## What the agent found

### In one sentence
Wallet 3pwx is a bot. It buys pump.fun coins that link to a specific tweet, are launched with third-party tools and have a big dev buy and a crowded launch, usually after the price has fallen well off its high. About 41% of its buys come right behind one of six wallets it copies, almost always in the same block.

### The coins it buys
- **Links to a specific tweet:** 92% of its buys vs 37% of skipped coins. Only 2.7% of buys have no Twitter link, vs 49% of skipped coins. A link to a profile appears in 5% of buys vs 14% of skipped; communities are rare either way.
- **Bots waiting on the coin (failed transactions) from 8+ wallets:** 66% of buys vs 11% of skipped. Only 4% of buys have none, vs 56% of skipped.
- **Busy at the moment:** 8+ holders in 84% of buys vs 18% of skipped; 20+ SOL already spent buying in 82% vs 19%.
- **Dev buy of 3 SOL or more in the launch block:** 66% of buys vs 21% of skipped. Dev buys under 0.5 SOL are 5% of buys vs 55% of skipped.
- **Launched with a third-party tool:** 78% of buys vs 28% of skipped. Only 20% of buys come from pump.fun's own site (ipfs.io) vs 69% of skipped. By tool:
  - J7 Tracker: 31% vs 13%
  - Uxento: 17% vs 5%
  - storage.googleapis.com: 14% vs 0.9%, and 62% of all coins from this host were bought
  - RapidLaunch: 5% vs 2%
- **Sniped at launch:** 88% of buys had 1+ snipers vs 38% of skipped. 4+ snipers: 36% vs 11%. 5+ buys in the first second: 63% vs 19%.
- **Creators and tweet authors it already knows:** it had bought this creator's coins before in 62% of buys vs 11% of skipped (6+ times: 31% vs 3%). It had bought from the same tweet author before in 56% vs 13%.
- **Creator track record:** the creator had an earlier coin fill its curve in 67% of buys vs 40% of skipped. Creators with 25+ earlier coins: 73% vs 51%.
- **Fresh tweet:** the tweet was under 35 seconds old at launch in 62% of buys vs 17% of skipped.
- **Cashback option on:** 23% of buys vs 9% of skipped.

### Who it copies
Yes, it copies, and it follows a fixed list rather than any big buy.
- **How much:** 1,149 of its 1,729 buys landed right behind a 0.5+ SOL buy. 84% of those were in the same block, on average 47 places behind; the average gap is 0.16 blocks.
- **Size doesn't drive it:** the follow rate against all big buys is about zero at every size, and buys of 5+ SOL are almost never followed (lift 0.08).
- **Who:** a handful of wallets have lifts in the thousands:
  - ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP: 301 of 1,451 big buys followed (21%), 98% same block, about 22 places behind
  - H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM: 271 of 1,286 (21%), 97% same block, about 15 places behind
  - Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH: 142 of 1,275 (11%)
  - DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK: 50 (3.7%)
  - 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX: 35 (4.2%)
  - 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa: 23 (4.5%), the only one it often follows a block or more later
- **None of these is a named wallet.**
- **How tight the link is:** one of the six bought in the 30 seconds before 41% of its buys and before none of the skipped coins. That looks like a tightly linked group, possibly wallets run by the same operator.
- **Known wallets in general:** a known wallet had bought before 17% of its buys vs 2% of skipped (9qz7, truno, decu, cented, fhbh_copybot). But known wallets were almost never the last or biggest buy just before it, so it doesn't copy them directly.

### When it buys
- **Age:** older within the new-pair window. 43% of buys come at 135–570 seconds old vs 23% of skipped coins.
- **Sweet spot:** among coins that already fit the profile:
  - **Market cap:** 34–47 SOL in 33% of profile buys vs 19% of profile skips. Above 70 SOL it is 9% vs 38%.
  - **Curve progress:** under 31% in 66% of those buys vs 37% of those skips.
- **On a dip, not a breakout:** in the same group, the price is 64%+ below its high in 37% of buys vs 16% of skips. It is within 18% of the high in only 10% vs 36%. The price fell over the last 30 seconds in 57% of buys vs 35% of skips.
- **While the tape is active:** a trade in the last second in 67% of all buys vs 26% of all skipped coins.

### What it avoids
- **Mayhem-mode coins:** 0% of buys vs 32% of skipped.
- **Coins already on PumpSwap:** 0% vs 4%.
- **USDC-priced coins:** 0% vs 2.7%. Other quote tokens are fine.
- **Empty or near-empty coins:** under 3.6 SOL spent buying in only 2% of buys vs 55% of skipped.
- **Coins with no Twitter link or with tiny dev buys.**
- **Heavily copied tickers:** 11+ coins with the same ticker in the last 6 hours in 13% of buys vs 21% of skipped.
- **Vamps of coins that already took off:** 3+ such originals in 2% of buys vs 8% of skipped.

### Traits that don't matter
These made little or no difference:
- **Ticker length:** 40% vs 40% for tickers up to 4 characters.
- **Name length:** only slightly longer than skipped.
- **Telegram and website:** almost no coin has a Telegram link. A website shows up in 69% of buys vs 33% of skipped, but that mostly tracks the tweet link itself.
- **Hour of day:** 27% vs 27%.
- **Name themes:** the name-similarity samples showed no fixed theme. The coins are tweet narratives, often with 1–3 same-name launches in the minutes before.

### The playbook
On the training part, all four rules together catch 75.2% of buys at 74.4% precision (lift 8.2).
1. **Copy the list (bot only, depends on same-block trades):** one of the six wallets above bought this coin in the last 30 seconds. Precision 100%, recall 41.4%.
2. **Tweet coin from a launch tool with a crowd:** links to a tweet, made with a third-party tool, dev bought 2+ SOL, 8+ wallets have failed transactions on it, 10+ holders, curve under 50%, not mayhem. Precision 69.9%, recall 39.4%.
3. **Known creator on a dip:** links to a tweet, it has bought this creator's coins before, 10+ holders, price 40%+ below its high. Precision 74.2%, recall 28.5%.
4. **Crowded tweet coin on a dip:** links to a tweet, 8+ wallets waiting, 10+ holders, price 40%+ below its high, curve under 50%, not mayhem. Precision 72.3%, recall 39.4%.

### Left unexplained and caveats
- **Missed buys:** about 25% of buys fit no rule. They are mostly tweet coins with fewer bots waiting or a smaller drawdown, or coins whose creator it had bought from before but without a dip.
- **Copy rule:** its 100% precision on training is suspicious. The six wallets never show up on skipped coins, which points to the same operator or a strongly linked group. If those wallets go quiet or change, the rule disappears. It also relies on same-block trades that a person couldn't see in time.
- **Age bias:** skipped coins tend to be older or quieter, so some of the activity signals (holders, SOL in, bots waiting) partly just mean "alive right now".
- **Model ceiling:** a model trained on all columns reaches AUC 0.98, and it leans on the same tape and holder counts. These rules capture most of that signal with round thresholds.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| copy_list | Bot rule: one of the 6 wallets it follows (ArxbN4, H63Db, Bprq81, DbPzF, 3FPjP, 4F6Zb) bought in the last 30s, usually in the same block | 1.0 | 0.3657 | 10.9925 | 1.0 | 0.4135 |
| tweet_tool_crowd | tweet link, third-party tool, dev buy>=2, 8+ waiting bots, 10+ holders, curve<50% | 0.6879 | 0.306 | 7.562 | 0.6988 | 0.3944 |
| repeat_creator_dip | tweet, creator's coins bought before, 10+ holders, price 40%+ below peak | 0.6724 | 0.1746 | 7.3915 | 0.7421 | 0.2846 |
| crowded_tweet_dip | tweet, 8+ waiting bots, 10+ holders, 40%+ below peak, curve<50% | 0.6961 | 0.294 | 7.652 | 0.7232 | 0.3944 |
| **any rule** | | **0.7324** | **0.6373** | 8.0511 | 0.7441 | 0.7519 |

Buys no rule explains (held-out): **0.3627**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Feature `top_leader_recent`: one of the 6 top followed wallets bought in last 30s

```python
L=("ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa")
def feature(row):
    s=(row.get("who_buyers_30s") or "")+" "+(row.get("lead_prev_wallet") or "")+" "+(row.get("lead_big_wallet") or "")
    return any(w in s for w in L)
```

Feature `top_leader_prev`: last buy or biggest buy in 2s was by a top-followed wallet

```python
L=("ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa")
def feature(row):
    return (row.get("lead_prev_wallet") in L) or (row.get("lead_big_wallet") in L)
```

Feature `third_party_tool`: 

```python
def feature(row):
    h=row.get("coin_launch_host") or ""
    return h not in ("ipfs.io","")
```

Feature `in_playbook`: 

```python
def feature(row):
    if row.get('top_leader_recent'): return True
    if row.get('coin_mayhem'): return False
    tw=row.get('info_twitter_kind')=='tweet'
    h=(row.get('holders') or 0)>=10
    dd=(row.get('tape_drawdown_from_max') or 0)<=-0.4
    cp=(row.get('tape_curve_progress') or 0)<0.5
    w=(row.get('waiters_failed_wallets') or 0)>=8
    if tw and row.get('third_party_tool') and (row.get('launch_dev_buy_sol') or 0)>=2 and w and h and cp: return True
    if tw and (row.get('creator_coins_bought_before') or 0)>=1 and h and dd: return True
    if tw and w and h and dd and cp: return True
    return False
```

Rule `copy_list`: Bot rule: one of the 6 wallets it follows (ArxbN4, H63Db, Bprq81, DbPzF, 3FPjP, 4F6Zb) bought in the last 30s, usually in the same block

```python
def rule(row): return bool(row.get('top_leader_recent'))
```

Rule `tweet_tool_crowd`: tweet link, third-party tool, dev buy>=2, 8+ waiting bots, 10+ holders, curve<50%

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and row.get('third_party_tool') and (row.get('launch_dev_buy_sol') or 0)>=2 and (row.get('waiters_failed_wallets') or 0)>=8 and (row.get('holders') or 0)>=10 and (row.get('tape_curve_progress') or 0)<0.5 and not row.get('coin_mayhem')
```

Rule `repeat_creator_dip`: tweet, creator's coins bought before, 10+ holders, price 40%+ below peak

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('holders') or 0)>=10 and (row.get('tape_drawdown_from_max') or 0)<=-0.4 and not row.get('coin_mayhem')
```

Rule `crowded_tweet_dip`: tweet, 8+ waiting bots, 10+ holders, 40%+ below peak, curve<50%

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('waiters_failed_wallets') or 0)>=8 and (row.get('holders') or 0)>=10 and (row.get('tape_drawdown_from_max') or 0)<=-0.4 and (row.get('tape_curve_progress') or 0)<0.5 and not row.get('coin_mayhem')
```

