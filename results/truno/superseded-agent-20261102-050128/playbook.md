# Playbook: truno

Made by: agent. 12 turns, $0.55.

## What the agent found

### In one sentence
truno buys coins built around a tweet, launched with third-party tools, usually by serial "news" creators. It buys within seconds of launch, once a big dev buy and a crowd of buyers have already pushed the curve to about 15–80%. It does not copy any particular wallet.

### The coins it buys
- **Already far along the curve:** progress of 0.14 or more in 97% of its buys vs 18% of skipped coins. Market cap is over 41 SOL in 93% vs 18%. Within tweet coins, the 0.4–0.8 range is its sweet spot: 65–75% of those coins get bought. Above 0.8 it falls back to 47%.
- **A specific tweet as the Twitter link:** 94% of its buys vs 38% of skipped coins. Coins with no Twitter link are 1.5% vs 48%, and profile links 3.5% vs 13%. The tweet is very fresh: in 42% of buys the coin launched within 8 s of the tweet, vs 8% of skipped coins.
- **A big launch:** the dev bought 2.9 SOL or more in 76% vs 20%. More than 9.4 SOL came in during the first 5 seconds in 86% vs 19%. There were 2 or more snipers in 78% vs 21%. More than 500 failed bot transactions in 55% vs 12%.
- **Third-party launch tools:** J7 Tracker in 45% vs 15%, Uxento 17% vs 6%, RapidLaunch 5% vs 1.5%, fast-ipfs 3.6% vs 0.3%. pump.fun's own site (ipfs.io) is only 16% vs 66%.
- **Serial creators it already trades:** it had bought 1 or more of the creator's earlier coins in 74% vs 13%. The creator had 5 or more earlier coins hit 5x in 75% vs 30%, and at least one earlier coin fill its curve in 80% vs 38%. It had also bought 1 or more coins from the same tweet's author in 67% vs 18%.
- **A known wallet already in:** 20% vs 1.3%. That is decu 7.8% vs 0.14%, cented 4.8% vs 0.25%, fhbh_copybot 3.3% vs 0.4%, and 9qz7 2.4% vs 0.4%. When one is in, 60–85% of those coins get bought.
- **Never mayhem mode:** 0% of its buys vs 30% of skipped coins.

### Who it copies
It does not copytrade a list of wallets. It bought right after only 4,999 of 42 million buys of 0.5 SOL or more.
- **No standout leaders.** The top "leader", 64hP97…4AEz, was followed 71 times out of 127,784 big buys (lift 4.7). Next come sssss…xe7d (62 times) and omego…8Xfq (54 times). No single wallet is a meaningful share of its buys.
- **Size doesn't drive it.** The follow rate does not rise with buy size: lift is 1.1 for 0.5–2 SOL buys and 0.24 for buys over 5 SOL. Big buys on SOL-priced bonding curves get 2.3x the average rate; PumpSwap buys get 0.3x.
- **Known wallets are not leaders.** They are almost never the buy just ahead of it (under 0.2% of buys).
- **It lands right behind others because the coin is busy.** 79% of its buys come within 4 blocks of the previous buy, vs 20% of skipped coins.
- **Same-block buys:** 24% of its buys share a block with other buys ahead of it, vs 3% of skipped coins. They sit 1–2,000 places back, which is bot-speed execution. A person couldn't see these in time.
- **Re-followed wallets:** in 17.5% of its buys, the biggest buy in the previous 2 seconds came from a wallet it had followed before, vs 0.9% of skipped coins. This column is counted over the same training period, so it is partly circular.

### When it buys
- **Very young coins:** 47% of its buys happen before the coin is 15 s old, vs 23% of skipped coins.
- **At the peak of the opening rush:** 7 or more buys in the last 5 s in 72% of buys vs 8%. More than 5 SOL in the last 30 s in 96% vs 19%.
- **While trading is live:** among tweet coins with curve progress of 0.15 or more, the last trade was 2 s ago or less in 98% of its buys vs 76% of skipped coins. There were 33 or more buyers in the last 30 s in 66% vs 33%.
- **Usually on a modest pullback:** price 10–40% below the high in 55% vs 21%.
- **Time of day doesn't matter, and neither does how busy it has been.** Hour of day, buys in the last hour and time since its last buy are flat between bought and skipped coins.

### What it avoids
- Coins with no social links or only a profile link.
- Plain pump.fun-site launches with a small dev buy (under 0.5 SOL): only 2–5% of its buys vs 55% of skipped coins.
- Mayhem coins.
- Coins below 0.14 curve progress.
- Quiet coins with no trade for more than 2 s.
- Coins already on PumpSwap: 0.4% of buys vs 3.9% of skipped coins.
- USDC-priced coins: 0.3% of buys vs 3.3% of skipped coins.
- Vamps of coins that already took off, with 3 or more similar risers: 3% vs 7%.
- Crowded name metas, with 10 or more similar names in 6 h: 13% vs 21%.

### Traits that don't matter
Name and ticker length, name themes (news and tweet-of-the-moment names with no theme of its own), telegram, website, description, most non-SOL quote tokens, hour and weekday, and its own recent activity.

### The playbook
These numbers are from the training part. I submitted this as the final playbook; the held-out score isn't shown here.

| Rule | Plain words | Precision | Recall |
|---|---|---|---|
| R1 core | A specific tweet, not mayhem, curve 15–80%, last trade 2 s ago or less, 15 or more buyers in the last 30 s | 65% | 77% |
| R2 third-party tool | A specific tweet, launched outside pump.fun's own site, curve 30–80%, last trade 2 s ago or less | 68% | 62% |
| R3 repeat creator | A specific tweet, a creator whose coins it has bought 3 or more times, curve 15% or more, last trade 2 s ago or less | 73% | 54% |
| R4 known wallet in | decu, cented, 9qz7 or fhbh_copybot already holds it, curve 15% or more | 73% | 20% |
| **Whole playbook** | Any rule says yes | 62% | 88% (lift 6.7) |

None of the rules relies on same-block signals.

### Left unexplained and caveats
- **Unexplained buys:** 12% of buys fit no rule. These are mostly profile or community links, coins under 15% of the curve that are just starting, and coins already past 80%.
- **The 0.15–0.8 window isn't a clean cutoff.** It largely stands in for "big dev buy plus a sniper rush", and skipped coins tend to be older and quieter.
- **The creator and tweet-author counts depend on its own history** inside the collected window. They will weaken for new creators.
- **The model does better than the rules:** cross-validated XGBoost reaches AUC 0.985 against the rules' 62% precision. The gap is mostly fine-grained curve and flow detail.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_core | tweet link, not mayhem, curve 0.15-0.8, traded in last 2s, 15+ buyers in 30s | 0.6437 | 0.7246 | 7.0711 | 0.6507 | 0.7684 |
| R2_3p_tool_hot | tweet, third-party tool, curve 0.3-0.8, traded within 2s | 0.6859 | 0.6189 | 7.5349 | 0.6828 | 0.6192 |
| R3_repeat_creator | tweet, creator it bought 3+ times, curve>=0.15, traded within 2s | 0.7374 | 0.6429 | 8.1005 | 0.7254 | 0.5432 |
| R4_known_in | known wallet already in, curve>=0.15 | 0.6834 | 0.273 | 7.5072 | 0.7343 | 0.2028 |
| **any rule** | | **0.6054** | **0.8623** | 6.6506 | 0.6172 | 0.877 |

Buys no rule explains (held-out): **0.1377**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8727 of the time.

## Exact rules

Feature `curve_bin`: 

```python
def feature(row):
    p = row.get('tape_curve_progress') or 0
    for t in [0.05,0.1,0.15,0.2,0.3,0.4,0.6,0.8]:
        if p < t: return '<'+str(t)
    return '>=0.8'
```

Feature `age_bin`: 

```python
def feature(row):
    a = row.get('coin_age_s') or 0
    for t in [3,5,10,20,30,60,120,300]:
        if a < t: return '<'+str(t)
    return '>=300'
```

Feature `host_group`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    if h == 'ipfs.io': return 'pumpfun'
    if 'j7tracker' in h: return 'j7'
    if 'uxento' in h: return 'uxento'
    if h == '': return 'empty'
    return 'other3p'
```

Rule `R1_core`: tweet link, not mayhem, curve 0.15-0.8, traded in last 2s, 15+ buyers in 30s

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and 0.15<=p<0.8 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=2 and (row.get('tape_buyers_30s') or 0)>=15
```

Rule `R2_3p_tool_hot`: tweet, third-party tool, curve 0.3-0.8, traded within 2s

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return row.get('info_twitter_kind')=='tweet' and row.get('coin_launch_host')!='ipfs.io' and 0.3<=p<0.8 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=2
```

Rule `R3_repeat_creator`: tweet, creator it bought 3+ times, curve>=0.15, traded within 2s

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return row.get('info_twitter_kind')=='tweet' and (row.get('creator_coins_bought_before') or 0)>=3 and p>=0.15 and (row.get('tape_secs_since_last_trade') if row.get('tape_secs_since_last_trade') is not None else 99)<=2
```

Rule `R4_known_in`: known wallet already in, curve>=0.15

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (row.get('who_known_buyers') or 0)>=1 and p>=0.15
```

