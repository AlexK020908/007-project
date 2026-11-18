# Playbook: 3vun

Made by: agent. 18 turns, $0.73.

## What the agent found

### In one sentence
Wallet 3vun doesn't copy anyone. It buys pump.fun coins that are already running, with the bonding curve roughly 25–95% full, 15+ holders and fresh buyers in the last 30 seconds, and it never buys mayhem coins. Within those, it prefers coins with a Twitter link, creators it has bought from before, and tweet authors it has traded before.

### The coins it buys
- **Never a mayhem coin:** 0% of its buys vs 27% of skipped coins.
- **Curve already well along:** 79% of its buys have curve progress ≥0.256, vs 20% of skipped coins. It avoids curves under 3.5% full (3% of buys vs 55% of skipped). Among active coins, the most-bought band is 35–94% full. Coins at or above about 95% (graduated) are only 4.7% of its buys vs 34% of skipped coins.
- **Market cap above 46 SOL:** 76% of its buys vs 20% of skipped coins. The most-bought range is 50–180 SOL.
- **Many holders:** 81% of its buys have 15+ holders vs 19% of skipped coins. 1 or fewer holders: 1.5% vs 36%.
- **Price already up:** 76% of its buys are up 47% or more from the first price, vs 20% of skipped coins.
- **A creator it bought from before:** 44% of its buys vs 12% of skipped coins. Among coins with 4+ earlier buys from that creator, it bought 40%.
- **Twitter link:** a tweet on 65% of its buys vs 37% of skipped coins; no Twitter link on 13% vs 46%. Website: 59% of its buys have one vs 37% of skipped coins.
- **Strong launch:** a creator buy of 0.64 SOL or more at launch (79% of its buys vs 47% of skipped), snipers in the launch block (75% vs 43%), 9+ buyers in the first 5 seconds (53% vs 22%).
- **Creator track record:** creators with 3–11 earlier coins that filled their curve: 22% of its buys vs 10% of skipped coins.
- **Tweet author it has traded:** among active coins, 13% of its buys link a tweet author it had bought 5+ times, vs 4% of skipped coins.
- **Launch tool:** meta.uxento.io 14% of its buys vs 5% of skipped; usepaid.app 3% vs 1%; pump.fun's own site (ipfs.io) 55% vs 67%. j7tracker is about neutral (18% vs 15%).
- **Priced in another token:** small effect. SOL-priced coins are 79% of its buys vs 89% of skipped. It avoids USDC-priced coins (0.4% vs 2.4%) and slightly favours pump-token pairs (3.3% vs 1.6%).
- **A known wallet already in:** 20% of its buys vs 5% of skipped coins. This mostly just reflects how active the coin is; among active coins it doesn't matter.

### Who it copies
It doesn't copytrade.
- Only 478 of its 1,762 buys (27%) came within a block after someone else's buy of 0.5+ SOL.
- Those leaders are spread over 763 different wallets. The most-followed wallet (omegoMAe…XAfq) was followed only 11 times out of 142k big buys.
- Lift is highest for the smallest buys (1.24 for 0.5–1 SOL) and drops to 0.57 for 5+ SOL. That is the opposite of a bot reacting to big buys.
- 9.7% of its buys had a buy ahead of it in the same block, vs 3.7% of skipped coins. Among active coins the gap to the previous buy looks the same for bought and skipped coins (same block 11% vs 13%). So these same-block buys come from the coins being busy, not from copying.
- No rule in the playbook uses same-block information.

### When it buys
- **Coin age:** usually after the first minutes. 47% of its buys are on coins older than 264 seconds, vs 23% of skipped coins; only 8% are on coins under 45 seconds old, vs 27%.
- **Trading right now:** the last trade was within 1 second for 57% of its buys, vs 25% of skipped coins.
- **Buyers in the last 30 seconds:** 9+ for 62% of its buys, vs 15% of skipped coins.
- **SOL in the last 30 seconds:** 3.5+ SOL for 66% of its buys, vs 16% of skipped coins.
- **Price rising:** up over the last 30 seconds for 58% of its buys, vs 16% of skipped coins.

### What it avoids
- Mayhem coins (none bought).
- Dead or new curves: under 1 holder, or no trades in the last 30 seconds.
- Graduated, very large coins: market cap above about 3,000 SOL.
- Coins with no Twitter link.
- Copies of coins that already took off: 3+ such similar names on 2.4% of its buys vs 8.3% of skipped coins.
- Creators who launched 34+ coins in the last day: 13% of its buys vs 23% of skipped coins.

### Traits that don't matter
- Name and ticker length or theme (AI, animal, Trump: all near the base rate; pump/Solana names are slightly higher at 16%)
- Meta waves
- Telegram links
- Description length
- Creator's total coin count
- Time of day
- Its own recent buying pace
- Who is in once a coin is active

### The playbook
Each rule also requires that the coin is not a mayhem coin. All figures are on the training part.

1. **Mid-curve runner, price rising:** curve 30–95% full, 3+ buyers in the last 30 seconds, price higher than 30 seconds ago. Precision 55%, recall 45%.
2. **Creator it already bought:** it bought at least one earlier coin from this creator, curve 6%+ full, at least one buyer in the last 30 seconds. Precision 44%, recall 41%.
3. **Proven creator:** the creator had 3–10 earlier coins fill their curve, curve 15%+ full, 2+ buyers in the last 30 seconds. Precision 54%, recall 22%.
4. **Tweet author it trades:** the coin links a tweet by an author whose coins it bought 2+ times before, curve 10%+ full, 2+ buyers in the last 30 seconds. Precision 52%, recall 23%.
5. **Active coin with socials before graduation:** a tweet, profile or community link, curve 10–95% full, 10+ holders, 2+ buyers in the last 30 seconds. Precision 44%, recall 70%.

**Whole playbook:** precision 40%, recall 83%, lift 4.4. It has been submitted and scored once on the held-out period; I don't have that score.

### Left unexplained and caveats
- **Buys no rule covers:** 17% of its buys, mostly on young coins with curves under 10% full and only a few holders.
- **Precision ceiling:** each moment has about 11 candidate coins, and several are often equally active. Precision around 50% may be close to the limit; a cross-validated model reached average precision 0.71.
- **Drift:** in October the mid-curve pattern covered 58% of its buys, down from 79% in early September. Later on it was buying earlier, quieter coins, which is why rule 5 starts at 10% curve.
- **Data that builds up over time:** the "creator it already bought" and "tweet author it traded" counts are only counted within the collected window, so they grow over time.
- **Age bias:** skipped coins tend to be older than bought ones. The traits used here are about how active a coin is rather than how young, but some of the activity signal may still partly reflect age.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1 mid-curve runner, price rising | Not mayhem; bonding curve 30-95% full; 3+ distinct buyers in last 30s; price higher than 30s ago | 0.5463 | 0.4502 | 6.0097 | 0.5476 | 0.4535 |
| R2 creator it already bought | Not mayhem; wallet bought 1+ earlier coin from this creator; curve 6%+; at least one buyer in last 30s | 0.3851 | 0.328 | 4.2365 | 0.437 | 0.4052 |
| R3 proven creator | Not mayhem; creator had 3-10 earlier coins fill their curve; curve 15%+; 2+ buyers in last 30s | 0.5344 | 0.1469 | 5.8783 | 0.5355 | 0.2225 |
| R4 tweet author it trades | Not mayhem; coin links a tweet by an author whose coins the wallet bought 2+ times; curve 10%+; 2+ buyers in last 30s | 0.4475 | 0.1796 | 4.9221 | 0.5223 | 0.2259 |
| R5 active pre-graduation coin with socials | Not mayhem; Twitter link (tweet/profile/community); curve 10-95%; 10+ holders; 2+ buyers in last 30s | 0.4399 | 0.7236 | 4.8386 | 0.4394 | 0.6969 |
| **any rule** | | **0.3904** | **0.816** | 4.2944 | 0.3991 | 0.828 |

Buys no rule explains (held-out): **0.184**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `name_theme`: 

```python
def feature(row):
    n=((row.get('coin_name') or '')+' '+(row.get('coin_ticker') or '')).lower()
    themes={'ai':['ai','gpt','grok','claude','agent','bot'],'animal':['cat','dog','frog','pepe','penguin','monkey','ape','inu','doge'],'pump':['pump','sol','solana','bonk'],'trump':['trump','elon','musk','maga'],'meme':['meme','coin','moon','chad','based']}
    for k,ws in themes.items():
        for w in ws:
            if re.search(r'\b'+w, n): return k
    return 'other'
```

Feature `core_zone`: 

```python
def feature(row):
    if row.get('coin_mayhem'): return False
    cp=row.get('tape_curve_progress') or 0
    return 0.25<=cp<0.95 and (row.get('tape_buyers_30s') or 0)>=3
```

Feature `lead_gap`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s==0: return 'same block'
    if s<=1: return 'next block'
    if s<=5: return '2-5'
    return '6+'
```

Rule `R1 mid-curve runner, price rising`: Not mayhem; bonding curve 30-95% full; 3+ distinct buyers in last 30s; price higher than 30s ago

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    cp=row.get('tape_curve_progress') or 0
    c=row.get('tape_change_30s')
    return 0.3<=cp<0.95 and (row.get('tape_buyers_30s') or 0)>=3 and c is not None and c>0
```

Rule `R2 creator it already bought`: Not mayhem; wallet bought 1+ earlier coin from this creator; curve 6%+; at least one buyer in last 30s

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('tape_curve_progress') or 0)>=0.06 and (row.get('tape_buyers_30s') or 0)>=1
```

Rule `R3 proven creator`: Not mayhem; creator had 3-10 earlier coins fill their curve; curve 15%+; 2+ buyers in last 30s

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    cp=row.get('tape_curve_progress') or 0
    return 3<=(row.get('creator_prior_completed') or 0)<=10 and cp>=0.15 and (row.get('tape_buyers_30s') or 0)>=2
```

Rule `R4 tweet author it trades`: Not mayhem; coin links a tweet by an author whose coins the wallet bought 2+ times; curve 10%+; 2+ buyers in last 30s

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    cp=row.get('tape_curve_progress') or 0
    return (row.get('info_tweet_author_bought_before') or 0)>=2 and cp>=0.1 and (row.get('tape_buyers_30s') or 0)>=2
```

Rule `R5 active pre-graduation coin with socials`: Not mayhem; Twitter link (tweet/profile/community); curve 10-95%; 10+ holders; 2+ buyers in last 30s

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    cp=row.get('tape_curve_progress') or 0
    return 0.1<=cp<0.95 and (row.get('holders') or 0)>=10 and (row.get('tape_buyers_30s') or 0)>=2 and row.get('info_twitter_kind') in ('tweet','profile','community')
```

