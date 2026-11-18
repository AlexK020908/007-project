# Playbook: pxgq

Made by: agent, without offchain columns. 17 turns, $0.63.

## What the agent found

### In one sentence
Wallet pxgq doesn't copy anyone. It buys non‑mayhem pump.fun coins that are already moving: price above the launch level (market cap about 35–400 SOL), 10+ holders, several buyers in the last 30 seconds and a trade in the last couple of seconds. It also keeps coming back to creators whose coins it has bought before.

### The coins it buys
The data has 2,483 buys and 24,813 skipped coins, so the base rate is 9.1%.
- **Never mayhem mode.** Only 0.1% of its buys are mayhem coins, vs 27% of skipped coins. This is a hard filter.
- **Already traded up off the start.** 92% of its buys have a market cap of 29.6 SOL or more, vs 46% of skipped coins (a fresh coin sits at about 28 SOL). Below 28 SOL only 0.5% of coins get bought; between 45 and 200 SOL it's about 25%. Above 400 SOL (mostly graduated coins) it falls back to 4%. Curve progress above 0.215: 60% of buys vs 22% of skipped.
- **Has holders and volume.** 52% of its buys have more than 22 holders, vs 21% of skipped. 42% have more than 56 SOL bought in total, vs 23% of skipped. Holders was the strongest column in the XGBoost model (20% of the gain).
- **Creators it has bought before.** 30% of its buys come from a creator whose coins it had already bought 2 or more times, vs 8% of skipped coins. When it had already bought 5+ coins from that creator, 40% of those coins get bought.
- **Creator's earlier coins reached 5x.** 58% of its buys vs 37% of skipped. Filled curves matter less: 3–10 completed earlier coins is 16% of buys vs 10% of skipped.
- **Busy launch.** Snipers in the launch block: 70% of buys vs 42% of skipped. A dev buy of 0.57 SOL or more: 72% vs 48%. 14+ buys in the first 5 seconds: 33% vs 22%. Bots waiting (11+ wallets with failed transactions): 46% vs 17%.
- **Launch tool, a mild effect.** Among coins that are already moving, pump.fun's own site (ipfs.io) is 64% of buys vs 51% of skipped, and J7 Tracker is 14% vs 22% (it is under‑bought there). usepaid.app (2.8% vs 1.1%) and the uxento tool are slightly favoured.
- **Quote token.** It almost never buys coins priced in USDC: 0.4% of buys vs 2.5% of skipped. Coins priced in the pump token are slightly favoured: 2.6% vs 1.4%.

### Who it copies
It doesn't copytrade.
- The leaders tool found it right behind a 0.5+ SOL buy only 314 times, against 2,483 buys (about 13%, an upper bound).
- No wallet was followed more than 5 times. The top one, ARu4n5…, was followed 5 times out of 634k big buys (lift 1.06). No known wallet shows up.
- Its follow rate falls as buys get bigger: lift 1.41 for 0.5–1 SOL buys, 0.35–0.39 for 2 SOL and up. A wallet that followed a list or reacted to big buys would show the opposite.
- Only 7.8% of its buys have another buy in the same block just ahead of it, vs 3.7% of skipped coins. When it is behind someone it is 0–1 blocks back, often hundreds of places down the block, which looks like crowding rather than copying.
- The lead_*_followed counts look predictive, but they are counted from the same buys being scored, so they leak the answer. I didn't use them.

### When it buys
It buys at moments of live activity, not at launch. Among coins with a market cap of 30–400 SOL:
- **Trade in the last second:** 52% of its buys vs 31% of skipped.
- **Price up more than 5.7% in the last 30 seconds:** 42% of buys vs 15% of skipped.
- **4+ buyers in the last 30 seconds:** 70% of buys vs 41% of skipped.
- **Age:** coins under 30 seconds old are only 7% of its buys vs 21% of skipped. It waits out the sniper burst and mostly buys at 1–30 minutes. Coins older than an hour are bought 37% of the time when they are active.

It also buys some dips (price down more than 3% in 30 seconds: 26% of buys vs 19% of skipped), but only while trading is still going.

### What it avoids
- Mayhem coins.
- Coins still at the launch price (market cap under 30 SOL, 0–1 holders).
- Quiet coins: no trade for 29+ seconds is 5% of buys vs 27% of skipped.
- Coins under 10 seconds old.
- Graduated or PumpSwap coins: 3% of buys vs 10% of skipped.
- Coins priced in USDC.
- Obvious vamps: 2+ rising look‑alikes is 2.8% of buys vs 7% of skipped.

### Traits that don't matter
Name and ticker length, name metas and trends (meta_* and trend_*), the creator's launch count, the creator's share of supply, cashback and create kind, hour of day, and known wallets once activity is accounted for. similar_launches showed no theme in the names it buys (AI, cats, projects, all mixed). The data has no columns for Twitter, website, Telegram or description, so I couldn't test socials.

### The playbook
Every rule also requires that the coin is not in mayhem mode. Scored on the training part:

1. **Busy and settled:** at least 60 seconds old, market cap 35–400 SOL, 5+ distinct buyers in the last 30 seconds, 10+ holders. Precision 45.7%, recall 46.3%.
2. **Rising now:** market cap 30–400 SOL, a trade in the last 2 seconds, price up over the last 30 seconds, 5+ holders. Precision 45.6%, recall 33.1%.
3. **Repeat creator:** it has already bought 3+ coins from this creator, market cap 30+ SOL, a trade in the last 10 seconds. Precision 45.8%, recall 24.0%.
4. **Big buy just landed:** a buy of 0.5+ SOL in the last 2 seconds, market cap 30–400 SOL, at least 30 seconds old. Precision 48.6%, recall 14.4%. This rule can fire on a buy in the same block, which a person couldn't see in time.
5. **Dip while active:** market cap 30–100 SOL, a trade in the last 5 seconds, price down 5% or more over 30 seconds, 5+ holders. Precision 35.4%, recall 13.7%.

**Whole playbook:** precision 40.3%, recall 67.3%, lift 4.4 over the 9.1% base rate.

### Left unexplained and caveats
- **Missed buys:** 33% of its buys fit no rule. Most are coins just above the launch price (28–35 SOL) with little activity, or coins from creators it has bought once or twice. The full model (AUC 0.93) does better than these round‑number rules.
- **Age bias:** skipped coins skew older, but the age effect here goes the other way (it avoids very young coins), so being younger doesn't explain the profile.
- **Repeat‑creator signal:** it depends on the wallet's own history inside the collected window. It may weaken if the serial launchers it favours stop launching.
- **Rule 5 not as described:** I meant to add a "60+ seconds old" condition to the dip rule but didn't. The rule I submitted has no age limit.
- **Overlap:** the rules overlap heavily; rules 1 and 2 share most of their hits.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| busy_settled | Not mayhem, at least 60 s old, market cap 35-400 SOL, 5+ distinct buyers in the last 30 s, 10+ holders | 0.3423 | 0.2569 | 3.7651 | 0.4567 | 0.4631 |
| rising_now | Not mayhem, market cap 30-400 SOL, a trade in the last 2 s, price up over the last 30 s, 5+ holders | 0.3541 | 0.22 | 3.8946 | 0.4559 | 0.3311 |
| repeat_creator | Not mayhem, the wallet already bought 3+ coins from this creator, market cap 30+ SOL, a trade in the last 10 s | 0.2568 | 0.1024 | 2.8253 | 0.4581 | 0.24 |
| big_buy | Not mayhem, a buy of 0.5+ SOL in the last 2 s, market cap 30-400 SOL, at least 30 s old | 0.3858 | 0.0865 | 4.2434 | 0.4857 | 0.1438 |
| dip | Not mayhem, market cap 30-100 SOL, a trade in the last 5 s, price down 5%+ over 30 s, 5+ holders | 0.3062 | 0.1201 | 3.3683 | 0.3537 | 0.1373 |
| **any rule** | | **0.3112** | **0.4568** | 3.4233 | 0.4028 | 0.673 |

Buys no rule explains (held-out): **0.5432**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8761, picks the bought coin 0.5239 of the time.

## Exact rules

Feature `mcap_bucket`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol')
    if m is None: return 'none'
    for t in [28,30,35,45,60,100,200,400]:
        if m < t: return '<'+str(t)
    return '400+'
```

Feature `age_bucket`: 

```python
def feature(row):
    a = row.get('coin_age_s')
    if a is None: return 'none'
    for t in [10,30,60,120,300,600,1800,3600]:
        if a < t: return '<'+str(t)
    return '3600+'
```

Feature `is_ipfs`: 

```python
def feature(row):
    return row.get('coin_launch_host') == 'ipfs.io'
```

Rule `busy_settled`: Not mayhem, at least 60 s old, market cap 35-400 SOL, 5+ distinct buyers in the last 30 s, 10+ holders

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True'): return False
    m=row.get('tape_mcap_sol') or 0
    return 35<=m<400 and (row.get('tape_buyers_30s') or 0)>=5 and (row.get('holders') or 0)>=10 and (row.get('coin_age_s') or 0)>=60
```

Rule `rising_now`: Not mayhem, market cap 30-400 SOL, a trade in the last 2 s, price up over the last 30 s, 5+ holders

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True'): return False
    m=row.get('tape_mcap_sol') or 0
    s=row.get('tape_secs_since_last_trade')
    c=row.get('tape_change_30s')
    return 30<=m<400 and s is not None and s<=2 and c is not None and c>0 and (row.get('holders') or 0)>=5 and (row.get('coin_age_s') or 0)>=30
```

Rule `repeat_creator`: Not mayhem, the wallet already bought 3+ coins from this creator, market cap 30+ SOL, a trade in the last 10 s

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True'): return False
    m=row.get('tape_mcap_sol') or 0
    s=row.get('tape_secs_since_last_trade')
    return (row.get('creator_coins_bought_before') or 0)>=3 and m>=30 and s is not None and s<=10
```

Rule `big_buy`: Not mayhem, a buy of 0.5+ SOL in the last 2 s, market cap 30-400 SOL, at least 30 s old

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True'): return False
    m=row.get('tape_mcap_sol') or 0
    return (row.get('lead_big_sol') or 0)>=0.5 and 30<=m<400 and (row.get('coin_age_s') or 0)>=30
```

Rule `dip`: Not mayhem, market cap 30-100 SOL, a trade in the last 5 s, price down 5%+ over 30 s, 5+ holders

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True'): return False
    m=row.get('tape_mcap_sol') or 0
    s=row.get('tape_secs_since_last_trade')
    c=row.get('tape_change_30s')
    return 30<=m<100 and s is not None and s<=5 and c is not None and c<-0.05 and (row.get('holders') or 0)>=5
```

