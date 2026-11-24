# Playbook: 3vun

Made by: no-starter. 42 turns, $2.02.

## What the agent found

### In one sentence
Wallet 3vun doesn't copytrade: it buys pump.fun coins that are already working, meaning halfway up the bonding curve, with 50+ holders, ownership spread out and price still rising. It favours creators and tweet authors it has bought from before, and it never buys mayhem coins.

### The coins it buys
All figures are from the 14,244 rows I explored (1,295 buys).
- **Curve progress 0.25–0.9 and not yet graduated:** 75% of its buys vs 13% of skipped coins. The share bought peaks at 50% for progress 0.5–0.7. Coins already graduated to PumpSwap are mostly skipped (5.5% bought).
- **Holders:** 50 or more in 53% of buys vs 10% of skipped coins. Under 2 holders in 2% of buys vs 36% of skipped. The median buy has 55 holders; the median skipped coin has 2.
- **Ownership spread out (top 10 hold under 30%):** 76% vs 16%.
- **Market cap above 45 SOL:** 77% vs 20%.
- **Never mayhem mode:** 0% of buys vs 27% of skipped coins.
- **Repeat creator or tweet author:** the wallet had already bought this creator's coins, or coins off this tweet author's tweets, in 46% of buys vs 19% of skipped. It had bought 5 or more of the creator's coins in 18% vs 4%.
- **Twitter link:** 89% vs 56%. A specific tweet: 64% vs 38%.
- **Launch:** creator bought 0.6 SOL or more at launch in 77% vs 47%; at least one sniper in the launch block in 76% vs 44%. Both are weak once traction is known and didn't help validation.
- **Launch tool:** meta.uxento.io 13% vs 5%; j7tracker 20% vs 15%; pump.fun's own site (ipfs.io) 54% vs 66%. Weak.
- **Priced in another token (not SOL or USDC):** 20% vs 9%, stronger when its usual buy is tiny. Priced in USDC: 0.5% vs 2.4%, so avoided.
- **Bots waiting (10 or more wallets with failed transactions on it):** 64% vs 18%.

### Who it copies
Nobody. Across about 30.5 million big buys (0.5 SOL or more) by other wallets, it bought right behind only 416, about 0.001%, and those follows are spread over 748 different wallets. The most-followed wallets were followed only 3–9 times each:
- omegoMAe1AMY…XAfq: 9 times, lift 6.4
- sssssDdMNAW…xe7d: 7 times, lift 4.1
- ARu4n5mF…5SZn: 7 times, lift 1.2

None of these is a known wallet. Follow rates don't rise with buy size: lift is 1.22 for 0.5–1 SOL buys and 0.58 for 5+ SOL buys. A same-block buy just ahead shows up in 10% of its buys vs 3% of skipped coins, which simply reflects busy coins. No rule depends on same-block signals.

### When it buys
- **While the coin is still trading:** last trade within 1 s in 56% of buys vs 24% of skipped coins.
- **After real inflow:** 3.5+ SOL bought in the last 30 s in 65% vs 16%.
- **On a rising price:** up 5%+ over the last 30 s in 48% vs 10%.
- **Once the coin has lasted a while:** older than 5 minutes in 45% vs 21%, which goes against the usual bias where skipped coins are the older ones. When two coins both qualify, my wrong picks were the younger ones (median age 140 s vs 250 s).

### What it avoids
- Mayhem coins (never bought).
- Coins that have barely started: curve under 2%, 1 holder or fewer, no trades in the last 30 s.
- Coins with no Twitter link.
- Graduated coins and coins priced in USDC.
- Coins where the top 10 hold over 30%.
- Copies of a coin that already took off: 18% of buys vs 30% of skipped coins among coins with traction.

### Traits that don't matter
Name and ticker length, description, website, telegram, metas and same-name trends, the creator's launch count and past hits, and known wallets once traction is accounted for.

### The playbook
Each line gives the points, then the share of its buys vs skipped coins showing the sign.
1. Curve 0.25–0.9 and still on the curve: **3** points (75% / 13%)
2. Curve in the sweet spot, 0.45–0.85: **1** (51% / 6%)
3. 50 or more holders: **1** (53% / 10%)
4. Not mayhem: **2** (100% / 73%)
5. Price up 5%+ in the last 30 s: **1** (48% / 10%)
6. Top 10 hold under 30%: **1** (76% / 16%)
7. 10 or more wallets with failed transactions on it: **1** (64% / 18%)
8. Wallet already bought this creator's or tweet author's coins: **2** (46% / 19%)
9. Wallet already bought 5 or more of this creator's coins: **2** (18% / 4%)
10. Older than 2 minutes, last trade under 10 s ago: **1** (62% / 20%)
11. Older than 5 minutes: **1** (45% / 21%)
12. Creator launched fewer than 100 coins before: **1** (64% / 65%)

Thresholds: a coin judged alone counts as a buy at **10 or more** points. One pick per moment takes the top scorer at **1 or more** points, with ties going to the bigger 30-second price change.

Validation scores (final submission):
| Mode | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.59 | 0.70 | **0.64** |
| One pick per moment | 0.71 | 0.71 | **0.71** |

### Left unexplained and caveats
- **Two buying modes.** In about 30% of moments its usual buy is about 0.01 SOL and it makes around 300 buys a day. In that mode it buys smaller-curve coins, so most of the remaining wrong picks come from there.
- **XGBoost still does better.** It finds the bought coin in 40% of the moments where the playbook picks a skipped one.
- **Sign 12 is fragile.** It shows the same share among buys and skipped coins (64% vs 65%), yet it raised validation. It probably only matters as a tiebreak among coins with traction, and may not hold.
- **Twitter link is in the profile but not the playbook.** It's a real trait, but it made validation slightly worse as a sign, so I left it out.
- **Age.** Skipped coins are a sample of what was trading, so the age-based signs partly measure the sampling as well as the wallet.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| traction (3 points) | curve progress 0.25-0.9, still on curve | 0.3929 | 0.7389 | 4.3217 | 0.3793 | 0.7514 |
| sweet_spot (1 point) | curve progress 0.45-0.85 | 0.4625 | 0.4756 | 5.0877 | 0.463 | 0.504 |
| many_holders (1 point) | holders >= 50 | 0.3291 | 0.4749 | 3.6205 | 0.3443 | 0.5159 |
| not_mayhem (2 points) | not mayhem | 0.1195 | 1.0 | 1.3148 | 0.1212 | 1.0 |
| rising (1 point) | price up 5%+ over last 30s | 0.325 | 0.4902 | 3.5747 | 0.3199 | 0.4784 |
| spread (1 point) | top10 hold < 30% | 0.3154 | 0.664 | 3.4691 | 0.3326 | 0.7667 |
| bots_waiting (1 point) | >= 10 wallets with failed txs on it | 0.2961 | 0.6473 | 3.2568 | 0.2764 | 0.6249 |
| known_creator (2 points) | wallet bought this creator's or tweet author's coins before | 0.1773 | 0.4015 | 1.9499 | 0.2191 | 0.5017 |
| favorite_creator (2 points) | wallet bought 5+ of this creator's coins before | 0.3442 | 0.1615 | 3.786 | 0.4022 | 0.2123 |
| survived (1 point) | coin older than 2 minutes and still trading (last trade < 10s ago) | 0.2463 | 0.6145 | 2.7091 | 0.2355 | 0.6033 |
| old (1 point) | coin older than 5 minutes | 0.1752 | 0.3993 | 1.9269 | 0.1738 | 0.4336 |
| small_creator (1 point) | creator launched fewer than 100 coins before | 0.0938 | 0.6916 | 1.0318 | 0.087 | 0.6186 |
| **a score of 10 or more** | | **0.5326** | **0.624** | 5.8585 | 0.5415 | 0.6663 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_change_30s | **0.6176** | **0.6189** | 6.7932 | 0.6527 | 0.6549 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.376**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `holders_growth`: 

```python
def feature(row):
    h=row.get('holders') or 0
    p=row.get('holders_60s_ago') or 0
    return h-p
```

Feature `third_party_host`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','')
```

Feature `mcap_band`: 

```python
def feature(row):
    m=row.get('tape_mcap_sol') or 0
    for t in (30,40,50,60,80,100,130,170,250,400):
        if m<t: return t
    return 9999
```

Feature `curve_band`: 

```python
def feature(row):
    m=row.get('tape_curve_progress') or 0
    return round(int(m*10)/10,1)
```

Feature `curve_bin_txt`: 

```python
def feature(row):
    m=row.get('tape_curve_progress') or 0
    if row.get('tape_on_amm'): return 'amm'
    return 'c%02d' % int(m*10)
```

Feature `alt_quote`: 

```python
def feature(row):
    q=row.get('coin_quote') or 'SOL'
    return q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

Rule `traction`: curve progress 0.25-0.9, still on curve

```python
def rule(row):
    v=row.get('tape_curve_progress') or 0
    return 0.25<=v<0.9 and not row.get('tape_on_amm')
```

Rule `sweet_spot`: curve progress 0.45-0.85

```python
def rule(row):
    v=row.get('tape_curve_progress') or 0
    return 0.45<=v<0.85 and not row.get('tape_on_amm')
```

Rule `many_holders`: holders >= 50

```python
def rule(row):
    return (row.get('holders') or 0) >= 50
```

Rule `not_mayhem`: not mayhem

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `rising`: price up 5%+ over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.05
```

Rule `spread`: top10 hold < 30%

```python
def rule(row):
    v=row.get('holders_top10_share')
    return v is not None and v<0.3 and (row.get('holders') or 0)>=10
```

Rule `bots_waiting`: >= 10 wallets with failed txs on it

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 10
```

Rule `known_creator`: wallet bought this creator's or tweet author's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1 or (row.get('info_tweet_author_bought_before') or 0) >= 1
```

Rule `favorite_creator`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 5
```

Rule `survived`: coin older than 2 minutes and still trading (last trade < 10s ago)

```python
def rule(row):
    a=row.get('coin_age_s') or 0
    l=row.get('tape_secs_since_last_trade')
    return a>=120 and l is not None and l<10
```

Rule `old`: coin older than 5 minutes

```python
def rule(row):
    return (row.get('coin_age_s') or 0) >= 300
```

Rule `small_creator`: creator launched fewer than 100 coins before

```python
def rule(row):
    return (row.get('creator_prior_coins') or 0) < 100
```

