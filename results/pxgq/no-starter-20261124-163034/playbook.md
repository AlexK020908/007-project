# Playbook: pxgq

Made by: no-starter. 37 turns, $1.71.

## What the agent found

### In one sentence
Wallet pxgq doesn't snipe launches or copy a fixed list of wallets. It buys non-mayhem pump.fun coins that have already lifted off the starting price (33–150 SOL market cap, 10+ holders, a couple of minutes old). It buys them while they are actively trading and rising, and it strongly prefers coins from creators whose earlier coins it already bought.

### The coins it buys
- **Never mayhem mode:** 99.8% of its buys vs 72.7% of skipped coins are non-mayhem. It almost never buys a mayhem coin (0.06% of mayhem rows were bought).
- **Market cap off the floor but well short of graduating:** 72% of buys vs 25% of skipped are at 33–150 SOL. Only 1.8% of buys are below 28 SOL (the untouched starting level), against 27% of skipped. Above about 165 SOL, or already moved to PumpSwap, it mostly passes: 4% of buys vs 18% of skipped among coins above 30 SOL are on PumpSwap. Curve progress for buys has a median of 0.30, vs 0.02 for skipped.
- **Creators it has bought from before:** 39% of buys vs 13% of skipped come from a creator whose coins it bought earlier. The sharper version is creators where it bought 1% or more of their earlier coins: 25% of buys vs 3% of skipped. Prolific creators whose coins it rarely buys are a common wrong pick.
- **Already has a crowd:** 70% of buys vs 21% of skipped have 12+ holders (median 26 vs 2). 59% vs 20% already had 10+ holders a minute earlier.
- **Twitter link present:** 82% of buys vs 55% of skipped have one (tweet 54% vs 37%, profile 27% vs 18%). This doesn't help once market cap and holders are counted, so it isn't in the playbook.
- **Launch:** buys more often had a creator buy of 0.5 SOL or more at launch (73% vs 48%) and at least one sniper (72% vs 43%). But among coins already in the market-cap band, it prefers calmer launches: 70% of buys vs 82% of skipped had under 15 SOL bought in the first 5 seconds. The very hyped launches were skipped.
- **Ownership spread:** creator holds under 4% now (91% of buys vs 89% of skipped, a weak sign). Within the 40–150 SOL band, the top 10 holders own a middling 18–33% for most buys.
- **Bots waiting on the coin:** 100 or more failed transactions on 58% of buys vs 27% of skipped. Once the other signs were in place this added nothing, so it was dropped.

### Who it copies
It does not copytrade a list.
- **Big buys in general:** only 265 of its buys came within one block of any 0.5+ SOL buy, out of about 30 million such buys. 31% of those were in the same block, on average about 340 places behind.
- **By size:** the follow rate falls as buys get bigger. Lift is 1.4 for 0.5–1 SOL buys and 0.23 for 5+ SOL buys, so a big buy is not what sets it off.
- **Top wallets:** none stands out. ARu4n5mF… and sssssDdM… were followed 4 times each (follow rate about 0%). 7bahE7f9…, DEV3C8K7…, JDzTfiAp…, 3bwkvwoY… and 57XcaxB6… were followed 3 times each. None has a known name.
- **The previous buyer:** in 12.5% of buys vs 1.8% of skipped, the last buy before it was by a wallet it had followed before (`lead_prev_wallet_followed` ≥ 1). This is a weak "buys behind familiar wallets" habit, not a copy list.
- **Same-block buying:** 8.3% of buys vs 3.6% of skipped had a same-block buy just ahead. 52% of buys vs 23% of skipped came within 9 blocks of the last trade. That reflects how busy the coin is, not copying.

### When it buys
- **Age:** usually after the first minute or two. 42% of buys vs 23% of skipped are older than 216 s. Among coins in the band, only 8% of buys are under 50 s old vs 34% of skipped.
- **Active right now:** the last trade was 2 s ago or less for 62% of buys vs 30% of skipped. 65% of buys vs 30% of skipped had at least one buy in the last 5 s.
- **Rising:** price up more than 5% over 30 s for 40% of buys vs 9% of skipped. 55% of buys vs 17% of skipped had more than 3.3 SOL bought in the last 30 s.
- **Not chasing tops:** within the band, the drawdown from the high is typically 3–50%.

### What it avoids
- Mayhem coins.
- Untouched coins sitting at the starting market cap (about 28 SOL).
- Coins already graduated, or above about 165 SOL.
- Brand-new coins under a minute old.
- Very hyped launches (more than 15 SOL in the first 5 s).
- Coins where the creator still holds more than 4%.
- Vamps of coins that already took off: 19% of buys vs 30% of skipped have a similar earlier coin that took off.
- Coins priced in USDC: 0.4% of buys vs 2.5% of skipped.

### Traits that don't matter
Launch tool (ipfs.io 63% of buys vs 67% of skipped), telegram, description, name and ticker length, name themes and metas (`meta_similar_*` and `trend_*` roughly equal), known-wallet buyers once traction is counted, and its own recent buying pace.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Not mayhem | 2 | 99.8% | 72.8% |
| Market cap 33–150 SOL | 2 | 72% | 25% |
| Wallet bought 1%+ of this creator's earlier coins | 3 | 25% | 3% |
| Last buyer is a wallet it followed before | 2 | 12.5% | 1.8% |
| Wallet bought this creator's coins before | 1 | 39% | 13% |
| 10+ holders a minute ago | 1 | 59% | 20% |
| Traded in the last 2 s | 1 | 62% | 30% |
| Price up more than 5% in 30 s | 1 | 40% | 9% |
| Coin 2+ minutes old | 1 | 59% | 37% |
| Under 15 SOL bought in the first 5 s | 1 | 70% | 82% |
| Creator holds under 4% | 1 | 91% | 89% |

- **Thresholds:** judged alone, a coin counts as a buy at a score of 9 or more (out of 16). For one pick per moment, the top-scoring coin is taken if it scores 7 or more, with ties going to the bigger 30-second price change.
- **Validation:** each coin alone, precision 0.50, recall 0.65, F1 0.568. One pick per moment, precision 0.61, recall 0.60, F1 0.607.
- **On the rows I explored:** F1 0.50 and 0.55. For comparison, XGBoost on all columns had AUC 0.93 and picked the bought coin 67% of the time.
- **Submitted:** this is the final playbook, the best validation score across 25 checklists.

### Left unexplained and caveats
- In about 41% of the moments where the playbook picks the wrong coin, XGBoost picks the right one. The gap is mostly in buying intensity during the last few seconds.
- The buys it misses are mostly quieter coins at 30–40 SOL from unfamiliar creators, with no trades in the last few seconds.
- **"After followed" may be partly circular.** It is counted over training time, and validation weeks are also training time, so its value there could be inflated. Raising the threshold to 2 or more cost about 0.03 of validation F1 (summed). On held-out time it may be weaker.
- The creator-history signs only work if you keep a record of past buys. They describe its habits rather than anything about the coin itself.
- **Same-block signals:** none of the signs needs same-block data. "Traded in the last 2 s" and the last-buyer sign use the trade just before the moment, which a bot sees in time but a person often would not.
- Skipped coins skew younger, so the age sign partly just reflects "not brand new".

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (2 points) | not a mayhem-mode coin | 0.1213 | 0.9941 | 1.3339 | 0.1205 | 0.9988 |
| off_the_floor (2 points) | market cap 33-150 SOL | 0.174 | 0.513 | 1.9143 | 0.2191 | 0.735 |
| established (1 point) | already had 10+ holders a minute ago | 0.2039 | 0.3652 | 2.2433 | 0.2258 | 0.5872 |
| active_now (1 point) | traded in last 2s | 0.1351 | 0.4727 | 1.4858 | 0.1661 | 0.6013 |
| rising_30s (1 point) | price up 5%+ over last 30s | 0.2122 | 0.2636 | 2.3338 | 0.2895 | 0.3858 |
| known_creator (1 point) | wallet bought this creator's coins before | 0.1291 | 0.2099 | 1.4205 | 0.2458 | 0.4301 |
| favoured_creator (3 points) | wallet bought 1%+ of this creator's earlier coins | 0.2942 | 0.1327 | 3.2365 | 0.4685 | 0.2908 |
| after_followed (2 points) | last buy before it was by a wallet it has followed before | 0.2934 | 0.0596 | 3.2273 | 0.413 | 0.1281 |
| two_minutes_old (1 point) | coin at least 2 minutes old | 0.1269 | 0.377 | 1.3964 | 0.1346 | 0.588 |
| calm_launch (1 point) | under 15 SOL bought in the first 5 seconds | 0.087 | 0.8195 | 0.9567 | 0.0799 | 0.708 |
| dev_light (1 point) | creator holds under 4% now | 0.0918 | 0.9152 | 1.01 | 0.0942 | 0.9158 |
| **a score of 9 or more** | | **0.3594** | **0.2628** | 3.9529 | 0.4947 | 0.5501 |
| **one pick per moment** | the top score of the moment, if 7 or more, ties to the higher tape_change_30s | **0.3553** | **0.3174** | 3.9079 | 0.5756 | 0.5566 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.7372**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Feature `creator_buy_share`: share of the creator's earlier coins that this wallet bought

```python
def feature(row):
    b=row.get('creator_coins_bought_before') or 0
    p=row.get('creator_prior_coins') or 0
    if p<=0: return 0.0
    return min(1.0, b/p)
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return str(row.get('coin_mayhem'))!='True'
```

Rule `off_the_floor`: market cap 33-150 SOL

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return 33<=m<=150
```

Rule `established`: already had 10+ holders a minute ago

```python
def rule(row):
    return (row.get('holders_60s_ago') or 0)>=10
```

Rule `active_now`: traded in last 2s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=2
```

Rule `rising_30s`: price up 5%+ over last 30s

```python
def rule(row):
    return (row.get('tape_change_30s') or 0)>0.05
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1
```

Rule `favoured_creator`: wallet bought 1%+ of this creator's earlier coins

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and (row.get('creator_buy_share') or 0)>=0.01
```

Rule `after_followed`: last buy before it was by a wallet it has followed before

```python
def rule(row):
    return (row.get('lead_prev_wallet_followed') or 0)>=1
```

Rule `two_minutes_old`: coin at least 2 minutes old

```python
def rule(row):
    return (row.get('coin_age_s') or 0)>=120
```

Rule `calm_launch`: under 15 SOL bought in the first 5 seconds

```python
def rule(row):
    v=row.get('launch_sol_in_5s')
    return v is not None and v<15
```

Rule `dev_light`: creator holds under 4% now

```python
def rule(row):
    v=row.get('holders_creator_share')
    return v is not None and v<0.04
```

