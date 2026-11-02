# Playbook: cented

Made by: agent. 14 turns, $0.65.

## What the agent found

I submitted the final playbook. On the training part, its six rules together have **51% precision and 73% recall** (lift 5.5×), and 27% of buys fit no rule. The held-out score comes back separately, so I haven't seen it.

### In one sentence
Cented is a fast bot that buys pump.fun coins launched from a tweet, 1–9 seconds after launch, usually by a serial launcher it has bought from before, once 3+ SOL has already gone in. It doesn't follow a fixed list of wallets; it reacts to heavy early buying on the coin.

### The coins it buys
- **Heavy buying in the last 5 seconds:** 3.4+ SOL in 78% of its buys vs 9% of skipped coins. No buy at all in the last 5 seconds: 6% vs 58%. This is the strongest single column.
- **Very young:** under 9 seconds old in 74% of buys vs 21% of skipped. Of coins under 4 seconds old, 39% were bought.
- **Already pumped at the moment:** market cap above 40 SOL in 75% vs 20%, and curve progress above 14% in 83% vs 19%. Since it buys within seconds, this is the launch block itself buying hard, not a slow climb.
- **Twitter link to a specific tweet:** 85% of buys vs 43% of skipped. No Twitter link at all: 6% vs 42%. Profile links are under-bought (9% vs 14%).
- **Third-party launch tool:** J7 Tracker in 53% vs 18%; pump.fun's own site (ipfs.io) in only 16% vs 61%. Smaller tools are also over-bought: uxento 7% vs 5%, rapidlaunch 3.5% vs 1.7%, sdfgsdfsdf 2.9% vs 1.0%.
- **Never mayhem mode:** 0.02% of buys vs 26% of skipped.
- **Creator it already knows:**
  - It had bought 1+ of the creator's earlier coins in 69% of buys vs 19% of skipped.
  - The creator had launched 333+ earlier coins in 54% vs 24%.
  - 13+ of the creator's earlier coins had filled their curve in 38% vs 11%; none had in 26% vs 61%.
- **Big buy by the creator at launch:** 3+ SOL in 60% vs 21%; under 0.67 SOL in only 7% vs 54%.
- **Contested launch:**
  - 1+ sniper in the launch block in 88% vs 39%.
  - Failed transactions from waiting bots in 87% vs 43%.
  - 7+ buys in the first 5 seconds in 62% vs 21%.
- **Website and description:** a website link in 61% vs 34%. No description in 64% vs 53%; long descriptions (42+ characters) in only 6% vs 16%.
- **Price token and cashback:** priced in a token other than SOL in 21% vs 11% (mostly PUMP and similar tokens; USDC is avoided, 0.7% vs 2.6%). Cashback on in 31% vs 17%.
- **Known wallets already in:** 8.8% vs 1.6%. The names are fhbh_copybot, 9qz7, decu and truno.

### Who it copies
It does not copy a fixed list of wallets.
- **It buys right behind activity on the coin:**
  - 19.5% of its buys land in the same block as another buy, 21% one block later and 12% two blocks later, so about half within 2 blocks.
  - In same-block cases it sits on average about 370 places behind.
  - The biggest buy in the 2 seconds before was 1.2+ SOL in 41% of buys vs 4% of skipped. That buy usually landed 3–5 blocks earlier, not in the same block.
- **No preferred leaders:**
  - Across 42 million big buys (0.5+ SOL) by other wallets, it followed 0.05%.
  - The rate is flat by size: lift 0.89 for 0.5–1 SOL, 1.15 for 1–2 SOL, 1.07 for 2–5 SOL and 0.82 for 5+ SOL.
  - It is higher on the bonding curve (lift 1.7–2.2) than on PumpSwap (lift 0.55).
  - Past following of the wallet just ahead makes no difference: 32% of buys vs 30% of skipped.
- **A few wallets stand out, but they're small:**
  - 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU: followed 56 of 552 big buys, 10%, lift 205.
  - 8VY2Nwp…: 48 times, 1.8%. GpWzQo…: 77 times, 1.6%. 4cTuSj…: 81 times, 1.6%. niggerd597…: 57 times, 1.4%.
  - None of these has a known name. Together they cover a few percent of its 5,286 buys.

### When it buys
- Usually within 10 seconds of launch.
- Inside the launch flow: 3+ SOL in the last 5 seconds, a 1+ SOL buy in the last 2 seconds, market cap of 40+ SOL.
- About 11% of buys are on coins older than 30 seconds. Those are mostly coins already on PumpSwap (28% vs 2% of skipped in that group) or coins a known wallet has bought (31% vs 2%), and still with buying in the last 5 seconds.

### What it avoids
- Mayhem-mode coins.
- Plain pump.fun launches with no Twitter link and no buying since launch.
- Small creator buys and long descriptions.
- Coins priced in USDC.
- Quiet coins older than 20 seconds: only 1% of coins aged 21–32 seconds were bought.

### Traits that don't matter
Name and ticker length, name themes (it buys whatever the current tweet is: Huhcat, Sonny, CoolCat, often after many same-name copies), metas, vamps, same-ticker trends, telegram, tweet age, its own pace of buying, and launch type.

### The playbook
1. **Tweet launch with a third-party tool:** tweet link, third-party tool, under 10 seconds old, 3+ SOL in the last 5 seconds. Precision 59%, recall 46.5%.
2. **Proven launcher:** creator with 5+ earlier coins that filled their curve, under 10 seconds old, 3+ SOL in the last 5 seconds, not mayhem. Precision 65%, recall 38%.
3. **Repeat creator:** a creator it has bought from before, under 30 seconds old, 3+ SOL in the last 5 seconds, not mayhem. Precision 55%, recall 51%.
4. **Big buy on a tweet coin:** tweet link and a 1+ SOL buy in the last 2 seconds, not mayhem. Precision 56%, recall 37%.
5. **Known wallet in:** a known wallet already bought, and 1+ SOL in the last 5 seconds. Precision 51%, recall 8%.
6. **Graduated and active:** on PumpSwap with 1+ SOL in the last 5 seconds. Precision 42%, recall 5%.

### Left unexplained and caveats
- **Unexplained buys:** 27% fit no rule. They are spread out, often pump.fun launches with a profile link and moderate early buying.
- **Precision ceiling:** precision tops out around 50–65%. Each moment has one buy among up to 10 coins, and many skipped coins look the same at that moment. A model using all columns reaches AUC 0.96, but the rules capture most of the readable signal.
- **Age bias:** skipped coins tend to be older, so part of the "young" signal comes from how the comparison coins were sampled. Still, within coins under 10 seconds old, launch tool and creator history still separate bought from skipped (J7 Tracker: 65% bought vs 34% for ipfs.io).
- **What a person couldn't see in time:** rule 4 uses a 2-second window that can include same-block buys. Same-block buys and the order within a block are only visible to a bot. Most of the big buys it reacts to landed 1–5 blocks earlier, so a very fast person could in principle see them.
- **Data gap:** the creator columns depend on the collection window, so a creator it bought from before that window counts as new.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tweet_tool_snipe | tweet link, third-party launch tool, under 10s old, 3+ SOL in last 5s | 0.6271 | 0.3918 | 6.8788 | 0.5873 | 0.465 |
| proven_launcher | creator with 5+ earlier coins that filled their curve, under 10s old, 3+ SOL in last 5s | 0.6858 | 0.3397 | 7.5233 | 0.6468 | 0.3804 |
| repeat_creator | creator it already bought from, under 30s old, 3+ SOL in last 5s | 0.5913 | 0.44 | 6.4865 | 0.5541 | 0.5104 |
| tweet_whale_entry | tweet link and a 1+ SOL buy in the last 2s | 0.5819 | 0.2891 | 6.3832 | 0.5623 | 0.3715 |
| known_wallet_in | known wallet bought and 1+ SOL in last 5s | 0.5324 | 0.0908 | 5.8405 | 0.5055 | 0.0778 |
| graduated_active | on PumpSwap with 1+ SOL in last 5s | 0.4773 | 0.0498 | 5.2357 | 0.4215 | 0.0467 |
| **any rule** | | **0.5375** | **0.6461** | 5.8958 | 0.508 | 0.7304 |

Buys no rule explains (held-out): **0.3539**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'storage.googleapis.com')
```

Feature `age_bucket`: 

```python
def feature(row):
    a = row.get('coin_age_s')
    if a is None: return None
    for t in (2,4,6,9,15,30,60,300):
        if a < t: return '<%d' % t
    return '300+'
```

Feature `pb_v1`: 

```python
def feature(row):
    t = row.get('info_twitter_kind')=='tweet'
    age = row.get('coin_age_s') or 999
    s5 = row.get('tape_sol_in_5s') or 0
    if t and row.get('third_party_host') and age<10 and s5>=3: return True
    if (row.get('creator_coins_bought_before') or 0)>=1 and age<30 and s5>=3 and not row.get('coin_mayhem'): return True
    if t and (row.get('lead_big_sol') or 0)>=1 and not row.get('coin_mayhem'): return True
    if (row.get('who_known_buyers') or 0)>=1 and s5>=1: return True
    if row.get('tape_on_amm') and s5>=1: return True
    return False
```

Feature `prev_slots_cat`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return None
    if s <= 0: return '0'
    if s <= 1: return '1'
    if s <= 2: return '2'
    if s <= 5: return '3-5'
    if s <= 20: return '6-20'
    return '21+'
```

Rule `tweet_tool_snipe`: tweet link, third-party launch tool, under 10s old, 3+ SOL in last 5s

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and row.get('third_party_host') and (row.get('coin_age_s') or 999)<10 and (row.get('tape_sol_in_5s') or 0)>=3
```

Rule `proven_launcher`: creator with 5+ earlier coins that filled their curve, under 10s old, 3+ SOL in last 5s

```python
def rule(row):
    return (row.get('creator_prior_completed') or 0)>=5 and (row.get('coin_age_s') or 999)<10 and (row.get('tape_sol_in_5s') or 0)>=3 and not row.get('coin_mayhem')
```

Rule `repeat_creator`: creator it already bought from, under 30s old, 3+ SOL in last 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('coin_age_s') or 999)<30 and (row.get('tape_sol_in_5s') or 0)>=3 and not row.get('coin_mayhem')
```

Rule `tweet_whale_entry`: tweet link and a 1+ SOL buy in the last 2s

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and (row.get('lead_big_sol') or 0)>=1 and not row.get('coin_mayhem')
```

Rule `known_wallet_in`: known wallet bought and 1+ SOL in last 5s

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and (row.get('tape_sol_in_5s') or 0)>=1
```

Rule `graduated_active`: on PumpSwap with 1+ SOL in last 5s

```python
def rule(row):
    return row.get('tape_on_amm') and (row.get('tape_sol_in_5s') or 0)>=1
```

