# Playbook: 5yrg

Made by: agent, without copytrading columns. 16 turns, $0.60.

## What the agent found

### In one sentence
Wallet 5yrg is a momentum buyer, not a sniper or a copytrader: it skips brand-new launches and buys coins that are already proven, meaning a real crowd of holders, a market cap at least double the launch level, a dip from the top, and steady buying in the last few seconds. It leans a bit toward creators who have filled a curve before and toward third-party launch tools.

### The coins it buys
All figures are from the training part: 553 buys against 5,530 skipped coins.
- **Lots of holders already in:** 76% of its buys had 43 or more holders, vs 20% of skipped coins. Only 3% had 0–1 holders, vs 30% of skipped.
- **Market cap well above launch level:** 67% had a market cap of 70 SOL or more, vs 21%. Only 7% sat near the launch level of under 31.5 SOL, vs 54%. Curve progress was 0.55 or more for 63%, vs 21%.
- **Lots of money already traded:** 62% had more than 152 SOL of buys, vs 21%. 55% had seen a single buy of 6.6 SOL or more, vs 22%. Price was up at least 2.2× from the first trade for 67%, vs 21%.
- **Never mayhem mode:** 0% of buys, vs 22% of skipped. That alone rules out a fifth of what was on offer.
- **Ownership spread out, and off its high:** among coins with traction, only 3% of buys had the top 10 holding more than 64% of supply, vs 35% of skipped. Only 6% were sitting at their all-time high, vs 33%. It buys a coin 2–50% below its peak.
- **Already graduated to PumpSwap:** 35% of buys, vs 15% of skipped.
- **Creator has filled a curve before:** 54% of buys, vs 38% of skipped. Among coins with traction the gap is larger: 56% vs 28%. Repeat creators also show up: 25% of buys were from a creator whose coin it had bought before, vs 11%.
- **Launch tool:** 49% of buys came from pump.fun's own site (ipfs.io), vs 66% of skipped. J7 Tracker was 24% vs 14%, Uxento 8% vs 5%, RapidLaunch 3% vs 1%. This mostly disappears once traction is controlled for: among the 809 coins with traction, third-party tools were 51% of buys and 51% of skipped.
- **Twitter link:** a link to a specific tweet was 56% of buys vs 38% of skipped, and no link was 22% vs 41%. Community links are rare but strong (2.3% vs 0.6%). Like the launch tool, this flattens among coins with traction.
- **Hot launch:** 42% of buys had more than 12 buyers in the first 5 seconds, vs 22%. 26% had 4 or more snipers, vs 15%. These are early signs of a coin that later took off, not a reason to buy at launch.
- **Priced in another token:** pumpCmX… was 5% of buys vs 2%, while USDC-priced coins were 0.2% vs 2.6%. It is SOL-priced 82% of the time, vs 88%.
- **Names:** it follows themes that are already running, often copies of a name that had taken off (several "Condom" and "The NutCracker" versions, catwifhats-style names). But the vamp_rising_similar column shows it avoids heavy copying: 2% of buys had 3 or more rising look-alikes, vs 9%. Metas help a little: 22% of buys had 6 or more similar names in the last hour, vs 16%.

### Who it copies
It doesn't copy a list of wallets. Its follow rate after big buys (0.5 SOL or more) is effectively zero across 42 million big buys. It rises only with size: lift is about 1.0 for buys under 5 SOL and 2.5 for 5+ SOL buys, and 1.42 for buys on PumpSwap vs 0.26 on the curve.

When it does land right after a big buy, that happens 0.6 slots later on average, and 41% of the time in the same block, about 300 places behind. That looks like volume, not a bot following someone.

A few wallets have very high lift but tiny counts:
- 2UtpXJ7Z… was followed 10 times out of 171 big buys (5.9%)
- 7cE28kTT… 6 of 125 (4.8%)
- EuWqGoYk… 3 of 28
- CseedJMV… 3 of 47
- None of them has a known name.

The busiest leader, ARu4n5mF…, was followed 24 times but has 634k big buys, so its lift is only 1.7. The lead_* columns weren't in this dataset, so I couldn't measure what share of buys sit directly behind a specific buy. Overall, it reacts to buying pressure, especially big buys, and doesn't track particular wallets.

### When it buys
- **Coin age:** 54% of buys were on coins older than 13 minutes, vs 22% of skipped. Only 6% were under a minute old, vs 27%.
- **Activity right now:**
  - 61% of buys came within a second of the last trade, vs 25%.
  - 43% had more than 1.3 SOL come in over the last 5 seconds, vs 8%.
  - 63% had 10 or more buyers in the last 30 seconds, vs 15%.
- **Price swings:** the 30-second price change is large either way, up for 48% and down for 32%. It buys swings, not quiet tape.
- **Among coins that already fit the profile:**
  - Market cap of 300–2,000 SOL lifts the buy rate to 55%.
  - Over 3 SOL in the last 5 seconds lifts it to 51%.
  - Coins under 6 minutes old drop it to 26%.

### What it avoids
- Mayhem-mode coins.
- Brand-new coins still near the launch level of about 28–31 SOL, with 5 or fewer holders.
- Coins where the top 10 holders own more than 60%.
- Coins sitting at their high.
- Quiet coins with no buyers in the last 30 seconds (12% of buys vs 43% of skipped).
- Huge coins (over 2,000 SOL) unless big money is flowing in.
- USDC-priced coins.

### Traits that don't matter
Telegram, website, description length, name and ticker length, creator's share of supply, v1/v2 launch type, launch counts per creator, and time of day all made little or no difference.

### The playbook
These are the training-part numbers; the held-out score comes back from the submission and isn't shown here. Together the three rules catch 73% of buys at 39% precision, which is 4.2 times the base rate.
1. **Active runner:** not mayhem, 15+ holders, market cap of 35 SOL or more, top 10 hold under 60%, at least 2% below its high, and 5+ buyers in the last 30 seconds. **Precision 43%, recall 63%.**
2. **Proven creator's runner:** not mayhem, 40+ holders, market cap of 60 SOL or more, top 10 hold under 60%, and the creator has an earlier coin that filled its curve. **Precision 48%, recall 39%.**
3. **Repeat creator:** a creator whose coin it bought before, plus 15+ holders, not mayhem, and top 10 under 60%. **Precision 34%, recall 21%.**

None of the rules depends on same-block trades.

### Left unexplained and caveats
- **Missed buys:** 27% of buys fit no rule. These include a few tiny, under-a-minute coins it grabbed, and a few large graduated coins with heavy flow. Graduated coins over 2,000 SOL with 5+ SOL in the last 5 seconds were bought 65% of the time, but that's only 34 buys, so I left it out.
- **Ceiling:** XGBoost reaches AUC 0.93 and picks the bought coin 66% of the time, so the rules leave some signal unused. Inside the profile, which coin it picks at a given moment is close to a coin flip, at roughly 40–50%.
- **Coin age:** skipped coins skew young. Here the effect runs the other way from the usual worry, since the wallet prefers older coins, but "has traction" and "has survived" are tied together.
- **Copying couldn't be fully checked:** without the lead_* columns, the share of buys sitting right behind a specific leader isn't measured. The leaders tool gives only the aggregate picture.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| active_runner | not mayhem, 15+ holders, mcap>=35 SOL, top10<60%, off its high, 5+ buyers in last 30s | 0.4219 | 0.5909 | 4.641 | 0.431 | 0.6329 |
| proven_creator_runner | not mayhem, 40+ holders, mcap>=60, top10<60%, creator had a coin fill its curve | 0.5066 | 0.3295 | 5.5721 | 0.481 | 0.3888 |
| repeat_creator | creator whose coin it bought before, 15+ holders | 0.4189 | 0.2642 | 4.6081 | 0.3353 | 0.2098 |
| **any rule** | | **0.3736** | **0.6761** | 4.1099 | 0.3859 | 0.7342 |

Buys no rule explains (held-out): **0.3239**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9075, picks the bought coin 0.6307 of the time.

## Exact rules

Feature `traction`: 

```python
def feature(row):
    h=row.get('holders') or 0
    m=row.get('tape_mcap_sol') or 0
    return h>=40 and m>=60 and not row.get('coin_mayhem')
```

Feature `third_party_tool`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','')
```

Feature `core`: 

```python
def feature(row):
    h=row.get('holders') or 0
    m=row.get('tape_mcap_sol') or 0
    t=row.get('holders_top10_share')
    d=row.get('tape_drawdown_from_max')
    if row.get('coin_mayhem'): return False
    return h>=40 and 60<=m<=2000 and t is not None and t<0.6 and d is not None and d<-0.02
```

Feature `base`: 

```python
def feature(row):
    if row.get('coin_mayhem'): return False
    m=row.get('tape_mcap_sol') or 0
    return (row.get('holders') or 0)>=15 and 35<=m<=2000 and (row.get('holders_top10_share') or 1)<0.6 and (row.get('tape_drawdown_from_max') or 0)<-0.02
```

Rule `active_runner`: not mayhem, 15+ holders, mcap>=35 SOL, top10<60%, off its high, 5+ buyers in last 30s

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    return (row.get('holders') or 0)>=15 and (row.get('tape_mcap_sol') or 0)>=35 and (row.get('holders_top10_share') or 1)<0.6 and (row.get('tape_drawdown_from_max') or 0)<-0.02 and (row.get('tape_buyers_30s') or 0)>=5
```

Rule `proven_creator_runner`: not mayhem, 40+ holders, mcap>=60, top10<60%, creator had a coin fill its curve

```python
def rule(row):
    if row.get('coin_mayhem'): return False
    return (row.get('holders') or 0)>=40 and (row.get('tape_mcap_sol') or 0)>=60 and (row.get('holders_top10_share') or 1)<0.6 and (row.get('creator_prior_completed') or 0)>=1
```

Rule `repeat_creator`: creator whose coin it bought before, 15+ holders

```python
def rule(row): return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('holders') or 0)>=15 and not row.get('coin_mayhem') and (row.get('holders_top10_share') or 1)<0.6
```

