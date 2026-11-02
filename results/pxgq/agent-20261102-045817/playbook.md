# Playbook: pxgq

Made by: agent. 17 turns, $0.68.

## What the agent found

### In one sentence
pxgq doesn't copy anyone. It buys pump.fun coins that are already catching on: never mayhem mode, still on the curve at 30–200 SOL market cap, with 10 or more holders, fresh buyers in the last 30 seconds and no whale or creator holding a big share. It leans towards coins launched from pump.fun's own site, coins at least 2 minutes old, and creators whose coins it has bought before.

### The coins it buys
- **Never mayhem mode:** 99.9% of its buys vs 73% of skipped coins (only 3 of 2,483 buys were mayhem coins).
- **Already has holders:** 66% of buys had 13 or more holders vs 20% of skipped. Only 6% had 0–1 holders, vs 37% of skipped.
- **Still on the curve, between 30 and 200 SOL market cap:** 55% of buys were above 42.7 SOL vs 22% of skipped, and 1.5% were below 28 SOL vs 27%. Among coins with traction, it rarely buys one above 224 SOL (5% vs 34%), one with the curve 96%+ full (5% vs 34%), or one already on PumpSwap (5% vs 33%).
- **Fresh buying:** 51% of buys had 8 or more buyers in the last 30 seconds vs 16% of skipped. Only 12% had none, vs 41%.
- **Creators it has bought from before:** 43% of buys came from a creator it had bought at least once before vs 13% of skipped. When it had bought from that creator 5 or more times, 39% of such rows were buys.
- **Holders spread out:** among coins with traction, 6% of buys had top-10 holders above 33% vs 33% of skipped. Only 6% of buys had the creator still holding over 5%, vs 29%.
- **Twitter link:** 53% of buys linked a specific tweet and 26% a profile, vs 36% and 17% of skipped; 21% had no link vs 46%. This mostly follows from traction: among coins with traction, links barely matter (57% tweet vs 49%).
- **Snipers and dev buy:** 70% of buys had at least one sniper in the launch block vs 42% of skipped. 72% had a dev buy of 0.57 SOL or more vs 48%, but among coins with traction a dev buy above 5 SOL is avoided (13% vs 29%).
- **Creator with an earlier 5x coin:** 58% of buys vs 37% of skipped.
- **Launch tool:** overall, ipfs.io (pump.fun's own site) is 63% of buys vs 68% of skipped. But among coins with traction it is clearly preferred: 60% of buys vs 39% of skipped. J7 Tracker (16% vs 27%) and Uxento (9% vs 13%) are under-picked there.
- **Known wallets already in:** at least one known wallet had bought in 11% of buys vs 4% of skipped (9qz7, fhbh_copybot, cented, truno, decu). The signal is weak.

### Who it copies
It doesn't copytrade.
- **Right behind other buys:** 7.8% of its buys landed in the same block as an earlier buy and 9.4% in the next block, vs 3.7% and 4.9% for skipped coins. That gap is just activity: among coins with traction, the same-block share is identical (10.1% of buys vs 10.8% of skipped).
- **Big buys:** only 314 of its buys came right after a 0.5+ SOL buy. The follow rate falls with size (lift 1.41 at 0.5–1 SOL, 0.39 at 5+ SOL), the opposite of reacting to big buys.
- **No fixed list:** the 328 wallets it ever followed were followed at most 5 times each. The highest was ARu4n5mF…5SZn at 5 of 634,310 big buys, lift 1.06, which is no better than chance.
- **No known leaders:** no known wallet appears as the leader in any meaningful number of buys.
- **Repeat leaders:** buys behind a wallet it had followed twice or more are 5.7% of buys vs 0.5% of skipped. That is too small to call a list.

### When it buys
- **Age:** it waits for the coin to prove itself rather than sniping. 42% of buys came at 221 seconds or older vs 23% of skipped, and 13% under 39 seconds vs 26%. Among coins with traction, buying at 5+ minutes is the most common case (35% of buys vs 18%).
- **Active tape:** in 49% of buys the last trade was within 1 second vs 25% of skipped.
- **Price rising:** in 48% of buys the price was up over the last 30 seconds vs 16% of skipped.
- **Curve:** usually 2–96% full (it doesn't wait for graduation).
- **Holders a minute earlier:** a coin that had 1–25 holders a minute before is more likely bought (33% vs 19%) than one with none (16% vs 37%).
- **Its own habits:** recent buy count, hour of day and time since its last buy make no difference.

### What it avoids
- Mayhem-mode coins (3 of 6,722 bought).
- Coins with 0–1 holders or under about 29 SOL market cap (untouched launches).
- Coins already graduated or near graduation, or above about 200 SOL market cap.
- Concentrated holdings: top-10 above 35%, or the creator still holding over 5%.
- Coins priced in USDC (0.4% of buys vs 2.5% of skipped).
- Copies of coins that already took off: 2 or more such earlier coins in 2.8% of buys vs 7.0% of skipped.

### Traits that don't matter
Telegram, website and description had little or no effect. Name and ticker length, name themes and metas (meta_similar, same-ticker counts) made no real difference; the similar-launch samples showed no recurring theme. Creator launch counts, cashback, create kind, known leaders and its own trading habits didn't matter either.

### The playbook
"Core" here means: not mayhem, 10+ holders, market cap 30–200 SOL, 3+ buyers in the last 30 seconds, top-10 holders under 35% and creator holding under 5%. On its own, core has 40% precision and 54% recall.

1. **Core, launched from pump.fun's own site (ipfs.io):** precision 51%, recall 33%.
2. **Core, coin at least 2 minutes old:** precision 52%, recall 36%.
3. **Core, price up more than 5% over the last 30 seconds:** precision 51%, recall 29%.
4. **Repeat creator:** not mayhem, a creator whose coins it has bought 3+ times before, 3+ holders, market cap 30–200 SOL. Precision 45%, recall 26%.

The whole playbook has 43% precision and 63% recall (lift 4.8, F1 0.51). It was submitted as final, and its held-out score isn't shown here. None of the rules depend on same-block signals.

### Left unexplained and caveats
- **Missed buys:** 37% of buys match no rule. These are mostly small coins with 2–9 holders just past the starting market cap, and a few older or graduated coins. Rules aimed at them only reached 17–29% precision, so I left them out.
- **Precision ceiling:** at each moment several coins pass these rules, and the wallet picks one. That caps precision near 50%; XGBoost reaches AUC 0.93 and average precision 0.65, so it tells apart similar coins in ways these rules don't capture.
- **Age bias:** "older" works here partly because skipped coins include many that were never touched. The age rule only holds among coins that already have traction.
- **Repeat-creator rule:** it relies on the wallet's own history, so it is weaker for new creators.
- **Changing buy size:** its usual buy size rose from about 0.1 to about 1.6 SOL during the training period, so its behaviour may still be shifting.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| core pumpfun site | Not mayhem, 10+ holders, mcap 30-200 SOL, 3+ buyers in last 30s, top10 <35%, creator <5%, launched from pump.fun's own site (ipfs.io) | 0.3973 | 0.2435 | 4.3699 | 0.5107 | 0.3274 |
| core aged 2min+ | Core traction profile, coin at least 2 minutes old | 0.4163 | 0.1839 | 4.5798 | 0.522 | 0.3584 |
| core rising | Core traction profile, price up more than 5% over the last 30 s | 0.3495 | 0.1696 | 3.8443 | 0.5059 | 0.2928 |
| repeat creator | Not mayhem, creator whose coins it has bought 3+ times before, 3+ holders, mcap 30-200 SOL | 0.2462 | 0.1075 | 2.7077 | 0.4453 | 0.2557 |
| **any rule** | | **0.3049** | **0.3778** | 3.3537 | 0.4348 | 0.6275 |

Buys no rule explains (held-out): **0.6222**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Feature `core`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    h = row.get('holders') or 0
    b = row.get('tape_buyers_30s') or 0
    t = row.get('holders_top10_share') or 0
    c = row.get('holders_creator_share') or 0
    return (not row.get('coin_mayhem')) and h >= 10 and 30 <= m <= 200 and b >= 3 and t < 0.35 and c < 0.05
```

Feature `right_behind`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return None
    if s == 0: return 'same block'
    if s <= 1: return 'next block'
    if s <= 5: return '2-5 blocks'
    return '6+ blocks'
```

Feature `followed_leader`: 

```python
def feature(row):
    return max(row.get('lead_prev_wallet_followed') or 0, row.get('lead_big_wallet_followed') or 0) >= 2
```

Rule `core pumpfun site`: Not mayhem, 10+ holders, mcap 30-200 SOL, 3+ buyers in last 30s, top10 <35%, creator <5%, launched from pump.fun's own site (ipfs.io)

```python
def rule(row):
    return bool(row.get('core')) and row.get('coin_launch_host')=='ipfs.io'
```

Rule `core aged 2min+`: Core traction profile, coin at least 2 minutes old

```python
def rule(row):
    return bool(row.get('core')) and (row.get('coin_age_s') or 0)>=120
```

Rule `core rising`: Core traction profile, price up more than 5% over the last 30 s

```python
def rule(row):
    return bool(row.get('core')) and (row.get('tape_change_30s') or 0)>0.05
```

Rule `repeat creator`: Not mayhem, creator whose coins it has bought 3+ times before, 3+ holders, mcap 30-200 SOL

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return (not row.get('coin_mayhem')) and (row.get('creator_coins_bought_before') or 0)>=3 and (row.get('holders') or 0)>=3 and 30<=m<=200
```

