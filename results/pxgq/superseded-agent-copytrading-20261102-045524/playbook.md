# Playbook: pxgq

Made by: agent, without copytrading columns. 16 turns, $0.65.

## What the agent found

### In one sentence
Wallet pxgq buys on momentum, and it doesn't copy anyone: it skips mayhem coins and buys bonding-curve coins that already have holders and money (10+ holders, curve 3–95%, market cap about 30–150 SOL) at a moment when buys are still landing and the price is climbing, and it favours creators whose coins it has bought before.

### The coins it buys
- **Never mayhem mode:** 0.1% of its buys vs 27% of skipped coins. This is the strongest single filter.
- **Already has traction:** 66% of buys had 13+ holders vs 20% of skipped. Only 6% of buys had 0–1 holders, vs 37% of skipped.
- **Curve progress:** 60% of buys were past 21.5% of the curve vs 22% of skipped. Only 3% were under 0.2%, vs 27% of skipped.
- **Market cap:** 55% of buys were above 43 SOL vs 22% of skipped. Only 1.5% were under 28 SOL, vs 27% of skipped.
- **Not a coin at or past graduation:** among coins with 10+ holders, 4% of buys were at 95%+ of the curve vs 32% of skipped. Coins already on PumpSwap were 3% of buys vs 8% of skipped.
- **Repeat creators it trusts:** 21% of buys came from a creator whose coins it had already bought 5+ times, vs 3% of skipped. In that group, 39% of the coins were bought; for creators it never bought from, 6%.
- **Hot launch:** 43% of buys had 10+ buys in the first 5 seconds vs 22% of skipped. 70% of buys had any sniper in the launch block vs 42% of skipped. 72% of buys had a creator buy of 0.57+ SOL vs 48% of skipped.
- **Socials:** 53% of buys linked a specific tweet vs 36% of skipped, and 26% linked a profile vs 17%. Only 21% had no Twitter link vs 46% of skipped. 10% of buys came from a tweet author it had bought 6+ times before, vs 3.5%. Once a coin has traction, the Twitter link kind barely matters.
- **Website:** 57% of buys had one vs 37% of skipped. This mostly travels with the Twitter link.
- **Launch tool:** a mild effect. pump.fun's own site (ipfs.io) was 63% of buys vs 68% of skipped. usepaid.app (2.8% vs 1.1%), uxento (6.9% vs 5.2%) and rapidlaunch (1.6% vs 1.1%) lean bought. J7 Tracker is neutral (14.3% vs 13.5%).
- **Priced in:** coins priced in USDC are avoided (0.4% vs 2.5%). The pump token and a few other quote tokens lean slightly toward bought (2.6% vs 1.4%).

### Who it copies
It doesn't copytrade.
- Of about 42 million big buys (0.5+ SOL) by other wallets, it bought right after only 314 times. Each follow means pxgq bought the same coin within a block.
- Those 314 follows are spread over 328 different wallets.
- No wallet was followed more than 5 times. The most followed was ARu4n5mF…, 5 of its 634k big buys, a lift of 1.06, which means no more often than any big buyer.
- The follow rate doesn't rise with size. It actually falls: lift 1.41 for 0.5–1 SOL buys, 0.35 for 2–5 SOL and 0.39 for 5+ SOL.
- The few "high-lift" wallets have only 2–3 follows each, which is coincidence.
- The lead_* columns don't exist in this dataset, so I couldn't measure the buy right before each of its buys directly.

### When it buys
- **The coin is active right now:** 49% of buys came within 1 second of the last trade vs 25% of skipped, and only 5% came after 28+ seconds of quiet vs 26%.
- **Fresh buying:** 63% of buys had at least 1 buy in the last 5 seconds vs 30% of skipped. Inside the traction group, the best range is a moderate 1–7 buys in 5 seconds (bought 41–47% of the time). A frenzy of more than 7 buys does worse (32%).
- **Steady money coming in:** 0.4–13 SOL in the last 30 seconds is best (bought 39–45%).
- **Price rising:** inside the traction group, a price up 12%+ over 30 seconds gets bought 51% of the time vs 19% when flat.
- **Not the very first minute:** coins under about 40 seconds old were 13% of buys vs 26% of skipped. It waits for traction instead of sniping.
- **Size:** best in the 40–155 SOL market-cap band.

### What it avoids
- Mayhem-mode coins.
- Dead or empty coins (0–1 holders, no trades in 30+ seconds).
- Coins at the end of the curve or already graduated.
- USDC-priced coins.
- Serial spam creators: creators with 8+ launches in the past hour made 6% of buys vs 19% of skipped.
- Heavily cloned names: names with 8+ exact copies in 6 hours were 9% of buys vs 19%, and coins with 3+ earlier lookalikes that already took off were 1.7% vs 8%. It buys originals, not vamps.

### Traits that don't matter
Telegram links, description length, cashback, v1/v2 launch type, name length, metas (how many similar names launched at once), creator's earlier 2x/5x hits (only weak), the wallet's own habits (buys per hour, time since last buy, hour of day), and themes (the similar_launches samples showed mixed memes, no theme it chases).

### The playbook
The final playbook has been submitted. Together the four rules have **36% precision and 68% recall** on the training part (lift 4.0). For comparison, about 9% of all rows were buys.

1. **Mid-curve, buying now:** not mayhem, still on the curve at 3–95%, 10+ holders, and 1–10 buys in the last 5 seconds. Precision 43%, recall 45%.
2. **Mid-curve, rising:** not mayhem, on the curve at 3–95%, 10+ holders, and price up 10%+ over the last 30 seconds. Precision 50%, recall 27%.
3. **Creator it trusts:** a creator whose coins it already bought 3+ times, not mayhem, not graduated, market cap 29+ SOL. Precision 38%, recall 28%.
4. **Hot launch, early:** not mayhem, 5+ buyers in the first 5 seconds, curve at 3–50%, a buy in the last 5 seconds, and a creator with fewer than 8 launches in the past hour. Precision 35%, recall 23%.

None of these rules rely on same-block signals.

### Left unexplained and caveats
- **32% of buys aren't covered.** Many are quiet coins with traction (no buys in the last 5 seconds) or early coins with 2–9 holders. No clean pattern separates them from what it skips.
- **Precision tops out around 50%.** The skipped coins that pass the rules look identical to the bought ones. The wallet seems to buy many similar coins and only one is labelled per moment, so a rule can't beat roughly 50%.
- **Model ceiling:** a full XGBoost model reaches AUC 0.93 and picks the bought coin in 68% of moments, mostly from holder count, mayhem, curve progress and market cap. The rules capture most of that signal.
- **Age bias:** skipped coins tend to be younger. The traction traits (holders, market cap) partly reflect age, but they still hold among coins older than about a minute.
- **Unmeasured:** the copytrading verdict rests on the leaders tool alone.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| midcurve_buying_now | Not mayhem, still on the bonding curve at 3-95% progress, 10+ holders, and 1-10 buys in the last 5 seconds | 0.3117 | 0.2779 | 3.4284 | 0.4342 | 0.4466 |
| midcurve_rising | Not mayhem, on curve 3-95%, 10+ holders, price up 10%+ over the last 30 seconds | 0.3333 | 0.152 | 3.6667 | 0.5023 | 0.2666 |
| familiar_creator | Creator whose coins it already bought 3+ times, not mayhem, not graduated, market cap 29+ SOL | 0.2063 | 0.1201 | 2.2698 | 0.3782 | 0.2783 |
| hot_launch_early | Not mayhem, 5+ buyers in the first 5 seconds, curve 3-50%, a buy in the last 5 s, creator launched fewer than 8 coins in the past hour | 0.2914 | 0.2024 | 3.2056 | 0.3466 | 0.2284 |
| **any rule** | | **0.2563** | **0.4341** | 2.8195 | 0.362 | 0.679 |

Buys no rule explains (held-out): **0.5659**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8813, picks the bought coin 0.529 of the time.

## Exact rules

Feature `mid_curve`: 

```python
def feature(row):
    p = row.get('tape_curve_progress') or 0
    return (not row.get('tape_on_amm')) and 0.03 <= p < 0.95
```

Feature `has_twitter`: 

```python
def feature(row):
    return row.get('info_twitter_kind') in ('tweet','profile','community')
```

Feature `quote_usdc`: 

```python
def feature(row):
    return row.get('coin_quote') == 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v'
```

Feature `core`: 

```python
def feature(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (not row.get('tape_on_amm')) and 0.03<=p<0.95 and (row.get('holders') or 0)>=10
```

Rule `midcurve_buying_now`: Not mayhem, still on the bonding curve at 3-95% progress, 10+ holders, and 1-10 buys in the last 5 seconds

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    b=row.get('tape_buys_5s') or 0
    return (not row.get('coin_mayhem')) and (not row.get('tape_on_amm')) and 0.03<=p<0.95 and (row.get('holders') or 0)>=10 and 1<=b<=10
```

Rule `midcurve_rising`: Not mayhem, on curve 3-95%, 10+ holders, price up 10%+ over the last 30 seconds

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (not row.get('tape_on_amm')) and 0.03<=p<0.95 and (row.get('holders') or 0)>=10 and (row.get('tape_change_30s') or 0)>=0.1
```

Rule `familiar_creator`: Creator whose coins it already bought 3+ times, not mayhem, not graduated, market cap 29+ SOL

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (not row.get('tape_on_amm')) and (row.get('creator_coins_bought_before') or 0)>=3 and (row.get('tape_mcap_sol') or 0)>=29
```

Rule `hot_launch_early`: Not mayhem, 5+ buyers in the first 5 seconds, curve 3-50%, a buy in the last 5 s, creator launched fewer than 8 coins in the past hour

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (row.get('launch_buyers_5s') or 0)>=5 and 0.03<=p<0.5 and (row.get('tape_buys_5s') or 0)>=1 and (row.get('creator_launches_1h') or 0)<8
```

