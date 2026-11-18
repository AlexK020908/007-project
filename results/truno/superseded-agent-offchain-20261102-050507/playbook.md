# Playbook: truno

Made by: agent, without offchain columns. 12 turns, $0.55.

## What the agent found

### In one sentence
truno is a momentum buyer, not a copytrader: it buys coins that are still on the bonding curve, never in mayhem mode, mostly made with third-party launch tools (J7 Tracker, Uxento, RapidLaunch). It buys once at least a fifth of the curve has filled, 10+ SOL has come in over the last 30 seconds, and a crowd of bots is already competing to get in.

### The coins it buys
- **Curve progress and market cap (this is mainly the trigger):** 97% of its buys are on coins with curve progress of 0.14 or more, vs 18% of skipped coins. 93% have a market cap above 41 SOL, vs 18%. Almost none are near zero: 0.07% of buys vs 28% of skipped coins are below 0.002. Among coins past 10% of the curve, the 35–100% range takes 77% of buys vs 38% of skipped coins.
- **Launch tool:** third-party tools make up 80% of its buys vs 30% of skipped coins. J7 Tracker is 45% vs 15%, Uxento 17% vs 6%, RapidLaunch 5% vs 1.5%, and fast-ipfs.com 3.6% vs 0.3% (58% of those coins were bought). pump.fun's own site (ipfs.io) is only 16% of buys vs 66% of skipped coins.
- **Mayhem mode:** it never buys these. 0% of buys vs 30% of skipped coins.
- **Repeat creators:** 74% of its buys (among coins past 10% of the curve) come from a creator whose coins it had already bought, vs 24% of skipped coins. With 15+ earlier buys from that creator, 71% of such coins get bought. Creators with a track record also stand out: 49% of buys come from creators with 25+ earlier coins that reached 5×, vs 14%. 39% come from creators with 10+ earlier coins that filled their curve, vs 12%.
- **A strong launch:** 82% of its buys had 7+ buyers in the first 5 seconds, vs 17% of skipped coins. 86% had 9.4+ SOL in the first 5 seconds, vs 19%. 76% had a creator buy of 2.9+ SOL, vs 20%. 78% had 2+ snipers, vs 21%.
- **Bots already waiting (failed transactions):** 68% of its buys had 8+ wallets with failed transactions on the coin, vs 9% of skipped coins. Only 2% had none, vs 58%.
- **Known wallets already in:** 20% of its buys vs 1.3% of skipped coins. By name: decu 7.8% vs 0.14% (85% of those coins bought), cented 4.8% vs 0.25%, fhbh_copybot 3.3% vs 0.4%, 9qz7 2.4% vs 0.4%.
- **Cashback flag:** on in 30% of buys vs 14% of skipped coins. This is a minor trait.
- **What it's priced in:** SOL is 87% of buys vs 91% of skipped coins. It avoids coins priced in USDC (0.3% vs 3.3%) and leans slightly towards some other quote tokens, such as pumpCm… at 3% vs 1.2%.

### Who it copies
It doesn't copy a fixed list of wallets; it reacts to activity.
- Of all 0.5+ SOL buys by other wallets, it followed about 0.01%.
- The rate doesn't rise with size. Lift is 1.1–1.14 for 0.5–2 SOL buys, 0.58 for 2–5 SOL and 0.24 for 5+ SOL. Location matters more: lift is 2.3 on bonding-curve coins priced in SOL vs 0.3 on PumpSwap.
- Its most-followed wallets are tiny shares of their own big buys:
  - 64hP97Bwr5PubotcTeGgfhkFrGiLVVxT2kVo9M9b4AEz: followed 71 times, 0.06% follow rate, lift 4.7
  - sssssDdMNAWKingjpEojkTNdVuZrBe7FsJLaGtexe7d: 62 times, 0.04%
  - omegoMAe1AMY5MFKQQr3JwXVy8F4eCvmBAfcpo8XAfq: 54 times, 0.04%
  - 3Gd1fgCGz4nHWmv3SJV1nxECidin5CTb9pK1GfY1Xbid: the highest rate, still only 11 follows at 0.66%
  - Fhbh1DTUDKt6qu9zVg8Q5VgnZa1WWWbxBxG6pCoJoggA (fhbh_copybot): 15 times, 0.11%
- Timing looks like a bot riding a busy coin:
  - 24% of its buys have another buy ahead of it in the same block, vs 3% for skipped coins. Among coins with comparable momentum (the busy-coin pool), it is 27% vs 16%.
  - It buys about 0.6 blocks behind a big buy on average. 38% of the time that buy is in the same block, around 390 places ahead.
  - 79% of buys land within 4 blocks of the previous buy, vs 20% for skipped coins.
- Same-block signals can only be seen by a bot. They reflect how busy the coin is, not a leader being followed.

### When it buys
- **Age:** usually very young. 47% of buys are 15 seconds old or less, vs 23% of skipped coins. There is a dip at 32–54 seconds (8% vs 26%), and a second group of older coins over 54 seconds (24% vs 25%).
- **Buying in the last few seconds:** 72% of buys come with 7+ buys in the last 5 seconds, vs 8%. 96% come with 5.2+ SOL in over the last 30 seconds, vs 19%. 70% are made while trades are still landing every second (no gap since the last trade), vs 48% in the busy-coin pool.
- **Price:** it doesn't chase new highs. 29% of buys come after a pullback of 25% or more from the top price, vs 20% in the busy-coin pool. Only 16% are made right at the high, vs 35%.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins already graduated to PumpSwap: 0.4% of buys vs 11% of skipped coins past 10% of the curve.
- Quiet coins with no trades in the last 5 seconds: 3% of buys vs 63%.
- Coins with no snipers: 7% of buys vs 64%.
- Brand-new creators (2 or fewer earlier coins): 10% of buys vs 28%.
- pump.fun-site launches and Google-storage launches.
- Coins priced in USDC.

### Traits that don't matter
- Name length and ticker length.
- Name themes, metas (meta_similar, trend_same_ticker) and vamps: shares are within a few points, and it buys both originals and copies.
- Hour and weekday, and its own usual buy size.
- Socials (Twitter link kind, website, telegram, description) aren't in the dataset, so I couldn't test them.

### The playbook
Final score on the training part: 58% precision, 90% recall (lift 6.3). Every rule below also requires a non-mayhem coin, and all but the last require that it hasn't graduated.
1. **Third-party tool, running hot:** launched with a third-party tool, curve at 20% or more, and 10+ SOL in over the last 30 seconds. Precision 63%, recall 68%.
2. **Repeat creator:** a creator whose coins it has bought before, with the curve at 20% or more. Precision 67%, recall 69%.
3. **Known wallet in:** a known wallet (decu, cented, fhbh_copybot, 9qz7) has already bought, and the curve is at 20% or more. Precision 76%, recall 20%.
4. **Crowded:** 10+ wallets with failed transactions on the coin, curve at 20% or more, and 10+ SOL over the last 30 seconds. Precision 71%, recall 58%. This depends on seeing bots waiting on the coin.
5. **Fast fill:** under 20 seconds old, curve at 30% or more, and 10+ buys in the last 5 seconds. Precision 70%, recall 39%.

### Left unexplained and caveats
- **Buys left out:** 10% of buys match no rule. These are mostly coins at 7–20% of the curve with 3–10 SOL coming in, plus some older coins.
- **Busy coins skipped:** about 42% of the coins the rules flag weren't bought, and the available columns don't separate these from the ones it bought. The XGBoost model reaches AUC 0.98 by combining the same momentum features more finely. Some of these "skipped" coins may simply have been bought by the wallet at a different moment.
- **Built from its own history:** "repeat creator" uses the wallet's own past buys, so it is partly a self-reinforcing habit and won't help with creators it hasn't met yet.
- **Bot-only signals:** the failed-transaction counts and same-block buys can only be seen by a bot.
- **Age caveat:** skipped coins tend to be older, but the momentum signals still separate bought from skipped coins within the busy-coin pool, so this isn't just "younger".

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tool_hot | third-party launch tool, curve>=20%, 10+ SOL in last 30s, on curve, not mayhem | 0.6294 | 0.6677 | 6.9147 | 0.6276 | 0.6809 |
| repeat_creator | creator whose coins it bought before, curve>=20%, on curve | 0.6867 | 0.7406 | 7.5439 | 0.6689 | 0.6908 |
| known_in | a known wallet already bought, curve>=20% | 0.7164 | 0.269 | 7.8703 | 0.763 | 0.1995 |
| crowded | 10+ wallets with failed txs waiting, curve>=20%, 10+ SOL in 30s | 0.6652 | 0.4916 | 7.3079 | 0.7129 | 0.5772 |
| fast_fill | under 20s old, curve>=30%, 10+ buys in last 5s | 0.6825 | 0.3803 | 7.4973 | 0.699 | 0.3852 |
| **any rule** | | **0.5682** | **0.9135** | 6.2423 | 0.5827 | 0.9033 |

Buys no rule explains (held-out): **0.0865**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9844, picks the bought coin 0.8751 of the time.

## Exact rules

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'storage.googleapis.com')
```

Rule `tool_hot`: third-party launch tool, curve>=20%, 10+ SOL in last 30s, on curve, not mayhem

```python
def rule(row):
    return row.get('third_party_host') and not row.get('coin_mayhem') and not row.get('tape_on_amm') and (row.get('tape_curve_progress') or 0)>=0.2 and (row.get('tape_sol_in_30s') or 0)>=10
```

Rule `repeat_creator`: creator whose coins it bought before, curve>=20%, on curve

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and not row.get('coin_mayhem') and not row.get('tape_on_amm') and (row.get('tape_curve_progress') or 0)>=0.2
```

Rule `known_in`: a known wallet already bought, curve>=20%

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and not row.get('tape_on_amm') and (row.get('tape_curve_progress') or 0)>=0.2
```

Rule `crowded`: 10+ wallets with failed txs waiting, curve>=20%, 10+ SOL in 30s

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0)>=10 and not row.get('coin_mayhem') and not row.get('tape_on_amm') and (row.get('tape_curve_progress') or 0)>=0.2 and (row.get('tape_sol_in_30s') or 0)>=10
```

Rule `fast_fill`: under 20s old, curve>=30%, 10+ buys in last 5s

```python
def rule(row):
    return (row.get('coin_age_s') or 999)<=20 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.3 and (row.get('tape_buys_5s') or 0)>=10
```

