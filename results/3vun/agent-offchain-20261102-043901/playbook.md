# Playbook: 3vun

Made by: agent, without offchain columns. 14 turns, $0.67.

## What the agent found

### In one sentence
Wallet 3vun doesn't snipe new launches and doesn't copy anyone: it buys coins that already have traction (non-mayhem, 30–90% along the bonding curve, a minute or more old, with a steady stream of new buyers), and it keeps coming back to creators it has bought from before.

### The coins it buys
- **Already well along the curve:** 79% of its buys are more than 25.6% along the curve, vs 20% of skipped coins. Only 4% are under 5% along, vs 55% of non-mayhem skips. The share bought peaks at about 54% for coins 50–70% along, then drops near graduation: 32% at 80–90% and 18% at 90–100%. It rarely buys coins that have already graduated to PumpSwap (3.6% of buys vs 8.9% of non-mayhem skips).
- **Never mayhem mode:** 0% of its buys vs 27% of skipped coins.
- **A real crowd:** 69% of buys have 28 or more holders, vs 19% of non-mayhem skips. The price is up 67% or more from the first trade in 68% of buys vs 19% of skips. The top 10 hold more than 21.6% of supply in 62% of buys vs 20% of skips.
- **Creators it has bought from before:** 44% of buys are from a creator whose coins it had already bought, vs 16% of non-mayhem skips. For creators with 5 or more such buys it is 21% vs 4%. Creators with earlier coins that filled their curve also help: 54% vs 31% have at least one.
- **Bots were waiting on it:** 54% of buys had 12 or more wallets with failed transactions, vs 16% of non-mayhem skips. Coins with launch snipers are favoured too: 75% of buys had at least one, vs 43% of skips.
- **Big launches:** a dev buy of 2.9 SOL or more in 43% of buys vs 23% of skipped coins. Coins with 16+ SOL in the first 5 seconds make up 38% of buys vs 23% of non-mayhem skips.
- **Launch tool, a mild effect:** meta.uxento.io is 13.7% of buys vs 5.0% of skips, and usepaid.app 3.0% vs 1.0%. pump.fun's own site (ipfs.io) is 55% vs 67%. J7 Tracker is 18% vs 15%, close to neutral.
- **What it's priced in, a mild effect:** priced in SOL 79% vs 89%. It slightly favours some other quote tokens (pumpCm… 3.3% vs 1.6%) and avoids USDC (0.4% vs 2.4%).

### Who it copies
It does not copytrade.
- **Buys right behind a big buy:** only 478 of its buys came in the same or next block after a 0.5+ SOL buy, against about 42 million such buys.
- **No reaction to buy size:** its follow rate falls as the buy gets bigger. The lift is 1.24 for 0.5–1 SOL buys and 0.57 for 5+ SOL buys, so it isn't reacting to whales.
- **No fixed list of leaders:**
  - The most-followed wallet, omegoMAe1…, was followed only 11 times out of 142k big buys (lift 6.8).
  - sssssDdM… was followed 7 times out of 156k.
  - A few wallets show huge lift, but only on 2–4 follows each (for example CNUWvu… 3 of 12, G6gyaJ… 4 of 846). That is noise.
- **How close behind other buys it lands:**
  - 9.7% of its buys are in the same block as another buy and about 11% in the next block. The rest (about 80%) come 2 or more blocks after the last buy.
  - On coins 30%+ along the curve, the same-block share is 12% of buys vs 15% of skips, so it isn't enriched.
- **Known wallets:** a known wallet bought before it in 20% of buys vs 7% of skips. This follows from the coins being busier, not from copying.

### When it buys
- **Age:** after the first minute. 47% of buys are on coins older than 264 s, vs 23% of skips. Only 8% are in the first 45 s, vs 27% of skips. This runs against the usual pattern, where skipped coins tend to be the older ones.
- **Live trading:** the coin had traded within the last 2 s in 68% of buys vs 26% of non-mayhem skips. It had 14+ buyers in the last 30 s in 51% vs 15%, and was up over the last 30 s in 57% vs 15%.
- **Market cap:** above 46 SOL in 76% of buys vs 20% of all skips.
- **Not the frenzy peak:** among mid-curve coins, the share bought falls when there was more than 19 SOL of inflow in the last 30 s (33% bought, vs 58% at 5–10 SOL). It also leans towards coins that have pulled back 17% or more from their high.

### What it avoids
- Mayhem coins (none bought).
- Coins under 5% along the curve with 0–1 holders.
- Coins with no trades in the last 30 s.
- Graduated coins, and coins over 90% along the curve.
- Coins in their first minute.
- USDC-priced coins.

### Traits that don't matter
- Name and ticker length: 9–14-character names are 28% of buys vs 28% of skips.
- Metas: no meta_similar band separates buys from skips by more than about 8 points. Vamps lean slightly the other way, if anything (2+ vamp targets: 4% vs 7%). The names it buys are mixed one-off memes with no theme.
- Creator launch counts: no band separates buys from skips by more than about 4 points.
- Creator share held, cashback flag, v1/v2 launch.
- Hour of day and its own recent habits: these are the same for every coin at a moment, so they can't separate anything.
- Socials: there are no Twitter, website or telegram columns in the data, so I couldn't test them.

### The playbook
All four rules skip mayhem and graduated coins. Together, on the training part: **52.7% precision, 69.8% recall** (lift 5.8). They leave 30% of buys unexplained.

1. **Mid-curve, still live:** curve 30–90%, at least 5 different buyers in the last 30 s, coin at least 60 s old. **56% precision, 55% recall.**
2. **A creator it trusts:** a creator whose coins it has bought 3 or more times before, curve at least 10%, at least one buyer in the last 30 s, coin at least 30 s old. **60% precision, 23% recall.**
3. **Third-party launch tool with traction:** launched through meta.uxento.io or usepaid.app, curve at least 15%, at least 3 buyers in the last 30 s. **52% precision, 14% recall.**
4. **Early crowd:** curve 15–30%, at least 20 holders, at least 5 buyers in the last 30 s, coin at least 60 s old. **43% precision, 3% recall.**

No rule depends on same-block signals.

### Left unexplained and caveats
- **Unexplained buys:** about 30% of buys fall outside the rules. Most are low-curve coins (under 15%) that are busy but not unusual.
- **Gap to the model:** XGBoost reaches AUC 0.956 and picks the bought coin 74% of the time. The main signals there are holders and curve progress, so the simple rules capture most of the signal but not all.
- **Two buy-size regimes:** its usual buy size switches between about 0.01 SOL and 2–4 SOL. Both regimes favour the same mid-curve coins, but the small-size regime buys more of the low-curve coins. If one regime dominates the held-out period, results could shift.
- **Rule 2 needs memory:** it depends on its own buy history with each creator, which only exists inside the collected window.
- **Socials untested:** there are no social-link columns, so that family couldn't be checked.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_midcurve_live | Not mayhem, not graduated, curve 30-90%, 5+ distinct buyers in last 30s, coin at least 60s old | 0.5586 | 0.5549 | 6.1442 | 0.5627 | 0.5477 |
| R2_repeat_creator | Creator whose coins it bought 3+ times before, curve 10%+, a buyer in last 30s, age 30s+ | 0.5751 | 0.1949 | 6.3262 | 0.5997 | 0.2253 |
| R3_tool_launch | Launched via uxento or usepaid, curve 15%+, 3+ buyers in last 30s | 0.4863 | 0.0902 | 5.349 | 0.5204 | 0.1373 |
| R4_lowcurve_crowd | Curve 15-30%, 20+ holders, 5+ buyers in last 30s, age 60s+ | 0.42 | 0.0458 | 4.62 | 0.4255 | 0.0341 |
| **any rule** | | **0.5247** | **0.688** | 5.7715 | 0.5272 | 0.6975 |

Buys no rule explains (held-out): **0.312**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9516, picks the bought coin 0.7309 of the time.

## Exact rules

Feature `curve_bin`: 

```python
def feature(row):
    p = row.get('tape_curve_progress')
    if row.get('tape_on_amm') in (True,'True'): return 'amm'
    if p is None: return None
    for t in [0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.01]:
        if p < t: return '<%.2f' % t
    return '1'
```

Feature `prev_gap`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return None
    if s == 0: return '0 same block'
    if s <= 1: return '1 next block'
    if s <= 5: return '2-5'
    if s <= 25: return '6-25'
    return '26+'
```

Rule `R1_midcurve_live`: Not mayhem, not graduated, curve 30-90%, 5+ distinct buyers in last 30s, coin at least 60s old

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True') or row.get('tape_on_amm') in (True,'True'): return False
    p = row.get('tape_curve_progress') or 0
    return 0.3 <= p < 0.9 and (row.get('tape_buyers_30s') or 0) >= 5 and (row.get('coin_age_s') or 0) >= 60
```

Rule `R2_repeat_creator`: Creator whose coins it bought 3+ times before, curve 10%+, a buyer in last 30s, age 30s+

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True') or row.get('tape_on_amm') in (True,'True'): return False
    p = row.get('tape_curve_progress') or 0
    return (row.get('creator_coins_bought_before') or 0) >= 3 and p >= 0.1 and (row.get('tape_buyers_30s') or 0) >= 1 and (row.get('coin_age_s') or 0) >= 30
```

Rule `R3_tool_launch`: Launched via uxento or usepaid, curve 15%+, 3+ buyers in last 30s

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True') or row.get('tape_on_amm') in (True,'True'): return False
    p = row.get('tape_curve_progress') or 0
    return row.get('coin_launch_host') in ('meta.uxento.io','usepaid.app') and p >= 0.15 and (row.get('tape_buyers_30s') or 0) >= 3
```

Rule `R4_lowcurve_crowd`: Curve 15-30%, 20+ holders, 5+ buyers in last 30s, age 60s+

```python
def rule(row):
    if row.get('coin_mayhem') in (True,'True') or row.get('tape_on_amm') in (True,'True'): return False
    p = row.get('tape_curve_progress') or 0
    return 0.15 <= p < 0.3 and (row.get('holders') or 0) >= 20 and (row.get('tape_buyers_30s') or 0) >= 5 and (row.get('coin_age_s') or 0) >= 60
```

