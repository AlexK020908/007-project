# Playbook: cented

Made by: agent, without offchain columns. 17 turns, $0.69.

## What the agent found

### In one sentence
cented is a fast bot that buys pump.fun coins in their first seconds, mostly ones launched through third-party tools like J7 Tracker by serial creators who put in a big buy of their own. It buys the moment heavy money pours in, usually 0–5 blocks behind a large buy, but it doesn't follow any fixed list of wallets.

### The coins it buys
- **Never mayhem mode:** 99.98% of its buys are not mayhem, vs 74% of skipped coins (26% of skipped coins were mayhem). Mayhem coins are a hard no.
- **Launched with a third-party tool, not pump.fun's own site:** only 16% of its buys came from ipfs.io vs 61% of skipped coins.
  - J7 Tracker: 53% vs 18% (23% of J7 coins on offer were bought).
  - uxento: 7% vs 5%. rapidlaunch: 3.5% vs 1.7%. md.sdfgsdfsdf.uk: 2.9% vs 1.0%.
- **Serial creators it has bought from before:** 69% of buys come from a creator whose coins it bought at least once, vs 19% of skipped coins. That's 33% vs 5% for creators it bought 13 or more times.
  - Creator with 333+ earlier coins: 54% vs 24%.
  - Creator with 13+ earlier coins that filled their curve: 38% vs 11%.
  - Creator with 31+ earlier coins that reached 5×: 48% vs 14%.
- **Creator buys big at launch:** creator bought 3+ SOL in the launch block in 60% of buys vs 21% of skipped coins. Under 0.67 SOL: 7% vs 54%. The creator still holds more than 2.4% of supply in 56% vs 19%.
- **A launch full of snipers and early buyers:** 2+ snipers in 67% vs 23%. 5+ buys in the first second in 54% vs 18%. 7.9+ SOL in the first second in 66% vs 21%.
- **Bots waiting on the coin:** 6+ wallets with failed transactions in 40% vs 12%. None at all in 13% vs 57%.
- **Priced in another token:** slightly favoured, 21% vs 11%. pumpCm… is the most common at 4.3% vs 1.7%. Coins priced in USDC are avoided (0.7% vs 2.6%).
- **Cashback option on:** 31% vs 17%.
- **Known wallets already in:** 9% vs 1.5%. This is mostly fhbh_copybot, 9qz7, decu and truno.

### Who it copies
- **It trades right behind other buys, but it reacts to activity, not to people.**
  - The last buy before its own landed in the same block in 19% of its buys vs 4% of skipped coins, and 1–2 blocks earlier in another 33% (vs 11%). So 52% of its buys are within 2 blocks of another buy.
  - In 72% of its buys there was a buy in the 2 seconds before, vs 24% of skipped coins. The biggest of those was 1.2+ SOL in 41% vs 4%.
  - That biggest buy usually landed 1–5 blocks earlier. Only 5% of buys are in the same block as it.
  - Behind a same-block buy it sits on average about 370 places back, which is not a tight copy.
- **Overall follow rate:**
  - Across all 0.5+ SOL buys it is flat by size: lift 0.89 for 0.5–1 SOL, 1.15 for 1–2, 1.07 for 2–5 and 0.82 for 5+.
  - It is higher on bonding-curve buys (lift 1.7–2.2) than on PumpSwap buys (0.55).
- **A few wallets stand out, but they explain only a few percent of its buys:**
  - 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU: followed 56 of 552 big buys (10%, lift 205).
  - 8VY2Nwp…: 48 of 2,654 (lift 37).
  - GpWzQoG…: 77 of 4,927 (lift 32).
  - 4cTuSjR…: 81 of 5,221 (lift 31).
  - niggerd597…: 57 of 3,995 (lift 29).
  - fhbh_copybot (Fhbh1DT…, the only named one): 45 of 14,163 (lift 6).
- **How often it followed the same wallet before tells little:** for the last buyer it is 32% of buys vs 30% of skipped coins. For the biggest buyer it is 19% vs 9%.

### When it buys
- **Very young coins:** 74% of its buys are coins under 9 seconds old, vs 21% of skipped coins.
- **Right after a burst of buying:** 3.4+ SOL bought in the last 5 seconds in 78% of buys vs 9%. No buys at all in the last 5 seconds in 6% vs 58%. This is the strongest column in the model (23% of its gain).
- **Market cap 40+ SOL:** 75% vs 20%.
- **Curve already over 14% full:** 83% vs 19%.
- **5+ holders:** 69% vs 19%.
- **Already on PumpSwap:** a small group, 5% vs 1.5%.

### What it avoids
- Mayhem coins (essentially never bought).
- Coins from pump.fun's own site with no money coming in.
- Quiet coins: no buy in the last 5 seconds, or last buy 67+ blocks before (0.5% of buys).
- Coins still at the starting market cap of 28 SOL or less (0.6% of buys vs 27%).
- Coins where the creator bought under 0.1 SOL at launch (3% vs 27%).
- Coins older than about 20 seconds, unless they are still being bought hard.

### Traits that don't matter
- Name and ticker length, name themes (AI, politics, animals and crypto words are all within a few points), metas, same-ticker trends and vamps: for example, 24% of buys vs 20% of skipped coins are likely vamps.
- Hour of day, and the wallet's own recent pace and buy size.
- Launch type (v1 or v2).
- Socials (Twitter link kind, website, telegram, description) could not be checked: those columns aren't in this data.

### The playbook
Measured on the training part. The six rules together say yes to 6,756 coins: 54% precision, 69% recall, lift 5.9. Submitted as final.

| # | Rule | Precision | Recall |
|---|---|---|---|
| 1 | **J7 and hot:** launched via J7 Tracker, at most 10 s old, 3+ SOL bought in the last 5 s | 64% | 36% |
| 2 | **Repeat creator, hot:** a creator whose coins it already bought 5+ times, 3+ SOL in the last 5 s | 61% | 41% |
| 3 | **Tool and dev buy, hot:** any third-party tool, not mayhem, creator bought 1+ SOL at launch, at most 10 s old, 5+ SOL in the last 5 s | 61% | 50% |
| 4 | **Behind a big buy:** a 2+ SOL buy landed in the last 2 s, not mayhem, coin at most 30 s old | 58% | 23% |
| 5 | **Any very hot launch:** not mayhem, at most 5 s old, 15+ SOL in the last 5 s | 65% | 20% |
| 6 | **Tool coin, warm, with bots waiting:** third-party tool, at most 15 s old, 2+ SOL in the last 5 s, market cap 35+ SOL, 6+ wallets with failed transactions | 62% | 24% |

Rule 4's 2-second window can include buys in the same block, but only about 5% of those big buys land in the same block. The rules mostly hold without same-block signals, which a person couldn't see in time.

### Left unexplained and caveats
- **Missed buys:** 31% of buys match no rule. They are mostly young tool coins with only 0.3–2 SOL in the last 5 seconds, or older coins still being bought. Nothing simple separates them.
- **Precision tops out around 60–65%:** at each moment there are often several hot young coins, and the wallet takes only one. Its tie-break isn't captured; the model picks the bought coin 77% of the time.
- **Age bias:** skipped coins tend to be older, so part of the youth signal is how the sample was built. But even among coins with 3+ SOL in the last 5 seconds, under 2 s old is 34% of buys vs 19% of skipped coins.
- **Rule 2 depends on the wallet's own history:** "creator it bought before" uses only the window that was collected.
- **Seems stable over time:** rule 3 has 60% precision and catches 49% of buys in Aug–Sep, vs 63% and 53% in October.
- **Model check:** cross-validated over time, the model reached AUC 0.96, and the playbook gets much of that signal with simple thresholds.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| j7_hot | Launched via J7 Tracker, at most 10s old, 3+ SOL bought in the last 5s | 0.671 | 0.3254 | 7.361 | 0.6389 | 0.3645 |
| repeat_creator_hot | Creator whose coins it already bought 5+ times, 3+ SOL bought in the last 5s | 0.6435 | 0.4163 | 7.0588 | 0.6128 | 0.405 |
| tool_devbuy_hot | Any third-party launch tool (not pump.fun site), not mayhem, creator bought 1+ SOL at launch, at most 10s old, 5+ SOL in last 5s | 0.652 | 0.4336 | 7.1526 | 0.6088 | 0.4981 |
| big_buy_follow | A 2+ SOL buy landed in the last 2s, not mayhem, at most 30s old | 0.6135 | 0.1943 | 6.7297 | 0.5775 | 0.2283 |
| any_very_hot | Any non-mayhem coin at most 5s old with 15+ SOL in the last 5s | 0.6139 | 0.1809 | 6.7349 | 0.6463 | 0.2019 |
| tool_warm_fresh | Third-party tool, at most 15s old, 2+ SOL in 5s, mcap 35+ SOL, 6+ bot wallets with failed txs waiting | 0.6351 | 0.1746 | 6.9666 | 0.6218 | 0.242 |
| **any rule** | | **0.5758** | **0.6509** | 6.3167 | 0.5394 | 0.6894 |

Buys no rule explains (held-out): **0.3491**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9687, picks the bought coin 0.8144 of the time.

## Exact rules

Feature `host_group`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    if h == 'ipfs.io': return 'pumpfun'
    if 'j7tracker' in h: return 'j7'
    if 'uxento' in h: return 'uxento'
    if h == '': return 'empty'
    return 'other_tool'
```

Feature `same_block_lead`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return 'same_block'
    if s <= 2: return '1-2 blocks'
    if s <= 10: return '3-10'
    return '10+'
```

Feature `name_theme`: 

```python
def feature(row):
    n=((row.get('coin_name') or '')+' '+(row.get('coin_ticker') or '')).lower()
    themes=[('ai',r'\b(ai|agi|gpt|grok|claude|bot)\b'),('politics',r'trump|elon|musk|biden|maga|kanye'),('animal',r'cat|dog|inu|frog|pepe|monkey|ape|bear|bull|wif'),('crypto',r'coin|pump|sol|bonk|token|fun|chain|meme'),('china',r'[\u4e00-\u9fff]')]
    for t,p in themes:
        if re.search(p,n): return t
    return 'other'
```

Feature `upper_ticker`: 

```python
def feature(row):
    t=row.get('coin_ticker') or ''
    if not t: return 'empty'
    if t.isupper(): return 'UPPER'
    if t.islower(): return 'lower'
    return 'mixed'
```

Rule `j7_hot`: Launched via J7 Tracker, at most 10s old, 3+ SOL bought in the last 5s

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return 'j7tracker' in h and (row.get('coin_age_s') or 999)<=10 and (row.get('tape_sol_in_5s') or 0)>=3
```

Rule `repeat_creator_hot`: Creator whose coins it already bought 5+ times, 3+ SOL bought in the last 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=5 and (row.get('tape_sol_in_5s') or 0)>=3
```

Rule `tool_devbuy_hot`: Any third-party launch tool (not pump.fun site), not mayhem, creator bought 1+ SOL at launch, at most 10s old, 5+ SOL in last 5s

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h!='ipfs.io' and not row.get('coin_mayhem') and (row.get('launch_dev_buy_sol') or 0)>=1 and (row.get('coin_age_s') or 999)<=10 and (row.get('tape_sol_in_5s') or 0)>=5
```

Rule `big_buy_follow`: A 2+ SOL buy landed in the last 2s, not mayhem, at most 30s old

```python
def rule(row):
    return (row.get('lead_big_sol') or 0)>=2 and not row.get('coin_mayhem') and (row.get('coin_age_s') or 999)<=30
```

Rule `any_very_hot`: Any non-mayhem coin at most 5s old with 15+ SOL in the last 5s

```python
def rule(row):
    return not row.get('coin_mayhem') and (row.get('coin_age_s') or 999)<=5 and (row.get('tape_sol_in_5s') or 0)>=15
```

Rule `tool_warm_fresh`: Third-party tool, at most 15s old, 2+ SOL in 5s, mcap 35+ SOL, 6+ bot wallets with failed txs waiting

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h!='ipfs.io' and not row.get('coin_mayhem') and (row.get('coin_age_s') or 999)<=15 and (row.get('tape_sol_in_5s') or 0)>=2 and (row.get('tape_mcap_sol') or 0)>=35 and (row.get('waiters_failed_wallets') or 0)>=6
```

