# Playbook: 5yrg

Made by: agent, without offchain columns. 14 turns, $0.57.

## What the agent found

### In one sentence
Wallet 5yrg doesn't snipe launches and doesn't copy anyone. It buys pump.fun coins that already have a crowd: 40+ holders, the supply fairly spread out, often past half the bonding curve or already graduated. It buys while money is still flowing in, and it never touches mayhem-mode coins.

### The coins it buys
- **A large holder base is the strongest single signal.** 76% of its buys had 43+ holders, vs 20% of skipped coins. Only 2.5% of its buys had 0–1 holders, vs 30% of skipped. Holders is the top column in XGBoost (14% of gain; the cross-validated model scores AUC 0.92).
- **Far along the curve, with a big market cap.** 63% of buys were at curve progress ≥0.55, vs 21% of skipped. 67% were at a market cap above 70 SOL, vs 21%. 35% had already graduated to PumpSwap, vs 15%.
- **Already pumped.** 67% of buys were at more than 2.2× the coin's first price, vs 21% of skipped. 62% had more than 152 SOL of buying so far, vs 21%.
- **Never mayhem mode.** 0% of buys vs 22% of skipped coins.
- **Supply not concentrated.** Among coins with 40+ holders, only 6% of buys had the top 10 holding more than half the supply, vs 32% of skipped.
- **Third-party launch tools somewhat over-represented.** J7 Tracker: 24% of buys vs 14% of skipped. Uxento: 8% vs 5%. RapidLaunch: 2.7% vs 1.4%. pump.fun's own site (ipfs.io): 49% vs 66%.
- **Strong launches.** 26% of buys had 4+ launch snipers, vs 15% of skipped. 42% had 12+ buyers in the first 5 seconds, vs 22%. The creator's own launch buy was 1–3 SOL in 38% of buys, vs 23%.
- **Creators with a track record.** 65% of buys came from creators with at least one earlier coin that hit 5×, vs 46% of skipped. 54% had an earlier coin that filled its curve, vs 38%. It also returns to creators whose coins it already bought: among coins with under 40 holders, 32% of buys vs 14% of skipped.
- **A known wallet already in.** 24% of buys vs 6% of skipped.
- **Priced in another token:** small effect. 5% of buys were priced in the pumpCm… token, vs 2%. Coins priced in USDC were almost never bought (0.2% vs 2.6%).

### Who it copies
It doesn't copytrade a list of wallets.
- **Follow rates are tiny for everyone.** The leaders tool found 923 follows spread over 976 different wallets, and the follow rate is about 0 for big buys in general.
- **Lift barely rises with size:** 0.9 for 0.5–1 SOL buys, 1.04 for 2–5 SOL, 2.5 for 5+ SOL.
- **The top wallets are only a handful of follows each.** For example, 2UtpXJ7Z… was followed 10 times out of 171 big buys (5.9%), 7cE28kTT… 6 times out of 125, and EuWqGoYk… 3 times out of 28. None are known wallets. That is too few to call a list.
- **Many of its buys do land right behind someone:** 14% in the same block (13.6% of buys had a same-block buy just ahead, vs 3.8% of skipped), about 16% in the next block, and about 23% within 2–5 blocks. Same-block follows sit about 300 places behind the earlier buy.
- **This mostly reflects how busy the coins are.** The coins it buys trade almost every second: 61% had a trade in the last second, vs 25% of skipped coins.
- **It does react to big buys.** A 0.5+ SOL buy in the 2 seconds before shows up in 52% of its buys, vs 19% of skipped coins. When that buy was over 0.7 SOL, it bought 37% of the time.
- **Repeat leaders are rare.** lead_prev_wallet_followed is above 0 in only 4% of its buys.

### When it buys
- **When money is flowing in right now.** 62% of buys had more than 3.8 SOL bought in the last 30 seconds, vs 16% of skipped. 54% had 3+ buys in the last 5 seconds, vs 18%. 48% had the price up over the last 30 seconds, vs 19%.
- **Off the high, but not after a collapse.** Among coins with 40+ holders, 75% of buys were 5–67% below the coin's high. It seldom buys right at the top (11% vs 30%) or after an 85%+ crash (14% vs 29%).
- **Age matters less than it looks.** 54% of buys were on coins older than 13 minutes, vs 22% of skipped. Once a coin has 40+ holders, age makes almost no difference, so the real driver is traction, not youth.
- **Time of day:** none. Hour and gaps between its own buys are identical for bought and skipped coins.

### What it avoids
- Mayhem coins (never bought).
- Empty or brand-new coins: coins under 1 minute old are 6% of its buys vs 27% of skipped.
- Coins where the top 10 holders hold more than half the supply.
- Copies of coins that already took off: 3+ such earlier coins in 2.3% of buys vs 9.2% of skipped.
- Coins quiet for 8+ seconds.
- Coins priced in USDC.

### Traits that don't matter
- Name and ticker length make no difference.
- No name theme stands out: it buys originals and repeats of a name alike.
- Metas (many similar names at once) matter only weakly: 6+ similar names in the last hour in 22% of buys vs 16% of skipped.
- Launch kind (v1/v2) and creator launches in the last 24 hours make no difference.
- Twitter, website, telegram and description aren't in this dataset, so I couldn't test them.

### The playbook
Taken together, the four rules have 38% precision and 66% recall (lift 4.2).
1. **Crowded coin with fresh inflow:** 40+ holders, top 10 hold under 50%, not mayhem, and 4+ SOL bought in the last 30 seconds. Precision 47%, recall 51%.
2. **Big holder base still trading:** 100+ holders, top 10 under 50%, a trade in the last 5 seconds, no more than 75% below its high, not mayhem. Precision 49%, recall 44%.
3. **Right behind a big buy:** someone bought 0.5+ SOL in the 2 seconds before, the coin has 20+ holders, not mayhem. Precision 43%, recall 25%. Part of this signal comes from same-block buys, which only a bot could see in time.
4. **A creator it already bought:** it bought this creator's coin before, the coin has 20+ holders, top 10 under 50%, not mayhem. Precision 35%, recall 19%.

### Left unexplained and caveats
- **34% of buys fit no rule.** These are mostly coins with fewer than 40 holders, where buys are spread thin: only about 5% of such coins get bought.
- **The age gap is a sampling effect.** Skipped coins are a sample that skews younger and emptier, so traction traits look stronger than they would against coins it actually considered.
- **Possible bot behaviour.** Some buys land in the same block as an earlier buy, so it may run a bot that reacts to flow. Even so, the leaders tool shows no fixed list of wallets.
- **Scoring:** I've submitted the playbook as final. All numbers above are from the training part; its score on the held-out time isn't shown here.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Crowded coin with fresh inflow | 40+ holders, top-10 hold under 50%, not mayhem, 4+ SOL bought in last 30s | 0.4795 | 0.4659 | 5.2749 | 0.4702 | 0.5136 |
| Big holder base still trading | 100+ holders, top-10 under 50%, traded in last 5s, not down more than 75% from high, not mayhem | 0.5255 | 0.4091 | 5.781 | 0.488 | 0.443 |
| Right behind a big buy | a buy of 0.5+ SOL in the 2s before, 20+ holders, not mayhem | 0.473 | 0.1989 | 5.2027 | 0.4277 | 0.2514 |
| Creator it already bought | creator's earlier coin bought before, 20+ holders, top-10 under 50%, not mayhem | 0.4263 | 0.2301 | 4.6895 | 0.3543 | 0.1935 |
| **any rule** | | **0.3974** | **0.6108** | 4.3715 | 0.3826 | 0.66 |

Buys no rule explains (held-out): **0.3892**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9102, picks the bought coin 0.6335 of the time.

## Exact rules

Feature `right_behind`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return 'same'
    if s <= 1: return 'next'
    if s <= 5: return '2-5'
    return '6+'
```

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'pump.mypinata.cloud')
```

Rule `Crowded coin with fresh inflow`: 40+ holders, top-10 hold under 50%, not mayhem, 4+ SOL bought in last 30s

```python
def rule(row):
    h=row.get('holders') or 0
    t=row.get('holders_top10_share')
    return h>=40 and not row.get('coin_mayhem') and t is not None and t<0.5 and (row.get('tape_sol_in_30s') or 0)>=4
```

Rule `Big holder base still trading`: 100+ holders, top-10 under 50%, traded in last 5s, not down more than 75% from high, not mayhem

```python
def rule(row):
    h=row.get('holders') or 0
    t=row.get('holders_top10_share')
    s=row.get('tape_secs_since_last_trade')
    d=row.get('tape_drawdown_from_max')
    return h>=100 and not row.get('coin_mayhem') and t is not None and t<0.5 and s is not None and s<=5 and d is not None and d>-0.75
```

Rule `Right behind a big buy`: a buy of 0.5+ SOL in the 2s before, 20+ holders, not mayhem

```python
def rule(row):
    return (row.get('lead_big_sol') or 0)>=0.5 and (row.get('holders') or 0)>=20 and not row.get('coin_mayhem')
```

Rule `Creator it already bought`: creator's earlier coin bought before, 20+ holders, top-10 under 50%, not mayhem

```python
def rule(row):
    h=row.get('holders') or 0
    t=row.get('holders_top10_share')
    return (row.get('creator_coins_bought_before') or 0)>=1 and h>=20 and not row.get('coin_mayhem') and t is not None and t<0.5
```

