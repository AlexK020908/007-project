# Playbook: 3pwx

Made by: agent, without copytrading columns. 15 turns, $0.62.

## What the agent found

### In one sentence
Wallet 3pwx is a bot that buys tweet-based pump.fun coins, never mayhem coins and mostly made with third-party launch tools, once they have already drawn heavy, sniped buying (20+ SOL in, 10+ holders), usually landing in the same block just behind a big buy from a short list of leader wallets.

### The coins it buys
- **Linked to a specific tweet:** 92% of its buys vs 37% of skipped coins. Coins with no Twitter link make up 2.7% of buys vs 49% of skipped.
- **Never mayhem mode:** 0% of buys vs 32% of skipped.
- **Already busy at the moment:** 82% of buys had 20+ SOL spent buying vs 19% of skipped, and 84% had 8+ holders vs 18%. These are partly "at the moment" traits (see When it buys).
- **Sniped at launch:** 88% of buys had at least one sniper in the launch block vs 38% of skipped. 63% had 5+ buys in the first second vs 19%, and 71% had 10+ SOL in the first 5 seconds vs 20%.
- **Creator bought big at launch:** 66% of buys had a creator buy of 3+ SOL vs 21% of skipped. Only 1.5% had a creator buy under 0.1 SOL vs 27%.
- **Launch tool:** 80% of buys came from third-party tools vs 31% of skipped; only 20% were from pump.fun's own site (ipfs.io) vs 69%.
  - J7 Tracker: 31% vs 13%.
  - Uxento: 17% vs 5%.
  - storage.googleapis.com: 14% vs 0.9%, and 62% of those coins were bought.
  - RapidLaunch: 5.5% vs 1.9%.
- **Creators and tweet authors it already knows:**
  - 62% of buys came from a creator whose coins it had bought before, vs 11% of skipped.
  - Two creators alone account for 17% of buys, and it bought 98% of their coins: 4F6ZbYX2…nPSa (10% of buys) and 4nGMqSdi…ikwC (7%).
  - Tweets by @Ikarbro (6.9% of buys, 93% bought) and @Dogdevv (3.9%, 99% bought).
  - 56% of buys came from a tweet author it had bought from before, vs 33%.
- **Fresh tweet:** 62% of buys used a tweet under about 35 seconds old when the coin launched, vs 17% of skipped. Tweets over 3 minutes old are rarer among buys (7% vs 11%).
- **Creators with a record:** 47% of buys came from creators with 3+ earlier coins that filled their curve, vs 23% of skipped. 81% had creators with at least one earlier 5x, vs 50%.
- **Description and cashback:**
  - 62% of buys have an empty description vs 50% of skipped; 25% have a 27–48 character one (typically a tool signature such as "Deployed using j7tracker.io") vs 15%.
  - 23% of buys have cashback on vs 9% of skipped.

### Who it copies
- **It copies.** 1,149 of its 1,729 buys (66%) landed right behind a buy of 0.5+ SOL. 84% of those were in the same block, on average about 47 places behind, about 0.16 slots after. That pattern only works for a bot.
- **Size:** it follows 1–2 SOL buys most (lift 1.5); buys of 5+ SOL hardly at all (lift 0.08). Following is almost entirely on the bonding curve; on PumpSwap it is near zero (lift 0.03).
- **A fixed list of leaders**, far above the rate for big buys in general:
  - ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP: followed 301 of 1,451 big buys (21%), 98% in the same block, about 22 places behind.
  - H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM: followed 271 of 1,286 (21%), 97% same block, about 15 places behind.
  - Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH: followed 142 of 1,275 (11%), 99% same block.
  - Second tier, about 4% follow rate each: DbPzFfzm…8SK (50 times), 3FPjPxj8…TpX (35), and 4F6ZbYX2…PSa (23), which is also its favourite creator.
- None of these wallets has a known name. The top three alone account for about 41% of all buys.
- I couldn't put these leader wallets into the rules: there were no lead_* columns in this dataset. The playbook uses "last trade within 3–5 s" as a stand-in.

### When it buys
- **Right behind live trading:** the last trade before its buy was within 1 second for 67% of buys vs 26% of skipped coins. Within 16 seconds it was 97% vs 68%.
- **On older, busier coins:**
  - It tends to buy coins aged 2–9 minutes (43% of buys vs 23% of skipped), not in the first 30 seconds (19% vs 26%).
  - Curve progress 0.14 or more: 64% vs 21%.
  - Market cap 29+ SOL: 94% vs 46%.
- **Often after a pullback:** 41% of buys were more than 54% below the coin's peak, vs 19% of skipped (within the tweet profile).
- **Not on dead coins:** of coins with a tweet link and 5+ SOL in, only 4% of buys had a flat price over the last 30 seconds, vs 26% of skipped.

### What it avoids
- Mayhem coins: never bought.
- Coins already on PumpSwap: 0% of buys vs 4% of skipped.
- Coins priced in USDC: 0% vs 2.7%.
- Coins with no Twitter link.
- Unsniped launches with a tiny creator buy.
- Coins with 0–1 holders: 2.9% of buys vs 41% of skipped.
- Heavily copied names: 3+ copies of a name that already took off is 1.9% of buys vs 8.5% of skipped.
- Repeated serial launchers it never buys, for example K6Eh9fwK… (117 coins, 0 bought).

### Traits that don't matter
Ticker length, name length (slight lean longer), time of day, telegram links (almost never present), non-SOL quote tokens apart from USDC, meta size and name similarity, and themes. Its names have no common theme: they come from tweets, and it often buys a name only minutes after an identical one appeared.

### The playbook
Overall on the training part: precision 52%, recall 74%, lift 5.7.

1. **Favourite creators:** the coin was launched by 4F6Z… or 4nGM…. Precision 98%, recall 17%.
2. **Google-hosted launch:** made through the storage.googleapis.com launch tool, with 5+ SOL already in. Precision 88%, recall 13%.
3. **Creator it keeps buying:** it has bought 5+ of this creator's coins before, the coin has 10+ holders, and the last trade was within 3 s. Precision 72%, recall 26%.
4. **Fresh tweet, live:** the tweet was 2 minutes old or less at launch, not mayhem, 8+ holders, 10+ SOL in, and a trade within the last 5 s. Precision 51%, recall 64%.
5. **Tweet author it trusts:** it has bought 2+ coins from this tweet author before, not mayhem, 10+ holders, and a trade within the last 3 s. Precision 62%, recall 32%.
6. **Launch tool, tweet and heat:** a third-party launch tool, a tweet link, not mayhem, 30+ SOL in, 10+ holders, and a trade within the last 3 s. Precision 57%, recall 42%.

The "last trade within 3–5 s" condition in rules 3–6 stands in for same-block copying. In reality it buys in the leader's block, which a person can't see in time.

### Left unexplained and caveats
- **26% of buys go unexplained.** They look like the same profile: mostly tweet links and J7 Tracker, with money flowing in. Without leader columns the rules can't tell which of those coins a leader just bought, and that is the real trigger.
- **The named creators may not last.** Rules 1 and 2 depend on a few specific creators and one launch host. They are very precise now but could disappear in held-out time.
- **Some traits partly reflect timing.** Holders, SOL in, market cap and curve progress describe the coin at the moment. Bought coins are older and busier than the skipped sample, so part of that gap is about when it buys, not what kind of coin it picks.
- **The final playbook was submitted.** It is scored once on held-out time, so its result there may differ from the training numbers above.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| fav_creator | creator 4F6Z.. or 4nGM.. | 0.973 | 0.2149 | 10.6954 | 0.9836 | 0.1729 |
| google_host | storage.googleapis.com launch, 5+ SOL in | 0.9221 | 0.2119 | 10.136 | 0.8775 | 0.1284 |
| loyal_creator_active | creator bought 5+ before, 10+ holders, last trade within 3s | 0.6667 | 0.2836 | 7.3284 | 0.7154 | 0.2632 |
| fresh_tweet_active | tweet <=2min old at launch, not mayhem, 8+ holders, 10+ SOL, last trade within 5s | 0.4891 | 0.503 | 5.3766 | 0.5116 | 0.6356 |
| repeat_author_active | tweet author bought from 2+ times, 10+ holders, last trade within 3s | 0.5584 | 0.3209 | 6.1387 | 0.6244 | 0.3193 |
| tool_tweet_hot | third-party tool + tweet, 30+ SOL in, 10+ holders, last trade within 3s | 0.5188 | 0.309 | 5.7029 | 0.5746 | 0.4234 |
| **any rule** | | **0.5234** | **0.6672** | 5.7537 | 0.5231 | 0.7409 |

Buys no rule explains (held-out): **0.3328**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9664, picks the bought coin 0.8239 of the time.

## Exact rules

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '')
```

Feature `fav_creator`: 

```python
def feature(row):
    return row.get('coin_creator') in ('4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa','4nGMqSdi221Umc8dwBDp8BPnwkwUNg7cPvHDYAnpikwC') or row.get('info_tweet_author') in ('Ikarbro','Dogdevv')
```

Rule `fav_creator`: creator 4F6Z.. or 4nGM..

```python
def rule(row):
    return (row.get('coin_creator') or '')[:4] in ('4F6Z','4nGM')
```

Rule `google_host`: storage.googleapis.com launch, 5+ SOL in

```python
def rule(row):
    return row.get('coin_launch_host')=='storage.googleapis.com' and (row.get('tape_sol_in') or 0)>=5
```

Rule `loyal_creator_active`: creator bought 5+ before, 10+ holders, last trade within 3s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (row.get('creator_coins_bought_before') or 0)>=5 and (row.get('holders') or 0)>=10 and s is not None and s<=3
```

Rule `fresh_tweet_active`: tweet <=2min old at launch, not mayhem, 8+ holders, 10+ SOL, last trade within 5s

```python
def rule(row):
    t=row.get('info_tweet_age_s'); s=row.get('tape_secs_since_last_trade')
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and t is not None and t<=120 and (row.get('holders') or 0)>=8 and (row.get('tape_sol_in') or 0)>=10 and s is not None and s<=5
```

Rule `repeat_author_active`: tweet author bought from 2+ times, 10+ holders, last trade within 3s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (row.get('info_tweet_author_bought_before') or 0)>=2 and not row.get('coin_mayhem') and (row.get('holders') or 0)>=10 and s is not None and s<=3
```

Rule `tool_tweet_hot`: third-party tool + tweet, 30+ SOL in, 10+ holders, last trade within 3s

```python
def rule(row):
    h=row.get('coin_launch_host') or ''; s=row.get('tape_secs_since_last_trade')
    return h not in ('ipfs.io','') and row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and (row.get('tape_sol_in') or 0)>=30 and (row.get('holders') or 0)>=10 and s is not None and s<=3
```

