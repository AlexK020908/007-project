# Playbook: 3vun

Made by: agent, without copytrading columns. 31 turns, $1.95.

## What the agent found

### In one sentence
Wallet 3vun doesn't copy anyone. It buys pump.fun coins that already have traction, about 2–5 minutes old and partway up the bonding curve (market cap about 40–180 SOL, 40+ holders, still being bought). It strongly prefers coins from creators whose coins it has bought before, and it never buys mayhem-mode coins or near-identical copies of names that already took off.

### The coins it buys
(1,295 buys against 12,949 skipped coins on the rows explored.)
- **Creator it has bought from before (strongest coin-profile sign):** 40% of buys vs 13% of skipped coins. The pull grows with loyalty:
  - It had bought 4+ of that creator's coins: 20% vs 4%.
  - It had bought at least 2% of everything that creator launched: 22% vs 1.7%. When this holds, 53% of such coins get bought.
- **Mid-curve, not near graduation:** market cap 37–180 SOL in 78% of buys vs 19% of skipped coins. Curve progress is above 0.26 in 79% of buys vs 20% of skipped. Among coins with traction, it avoids the 85–100% end of the curve (8% of buys vs 32% of skipped).
- **Real crowd:**
  - 10+ holders: 87% vs 25%.
  - 40+ holders: 61% vs 12%.
  - 26+ sellers: 80% vs 26%.
  - Top-10 holders own 12%+ of supply: 88% vs 29%.
- **Never mayhem mode:** 0% of buys vs 27% of skipped coins.
- **Socials:**
  - Has a Twitter link: 89% vs 56%. A specific tweet: 64% vs 38%. No Twitter: 11% vs 44%.
  - A tweet author it bought from before: 31% vs 12%.
  - Once the coin already has traction these add almost nothing, and both made validation worse as signs.
- **Launch tool:** uxento 13% vs 5%, j7tracker 20% vs 15%, pump.fun's own site 54% vs 66%. This is a lean only; it didn't help as a sign.
- **The launch:** at least one sniper 76% vs 44%; creator's own buy over 0.6 SOL 77% vs 47%. These mostly show up again in later traction.
- **Not a vamp:** no near-identical name that already took off in 84% of buys vs 71% of skipped coins (vamp_rising_similar > 0: 18% vs 28%).
- **Names:** it chases crypto-culture themes (pump/Pepe/"diamond hands"/"digital gold" copies). It often buys a later copy rather than the first coin, but not an exact clone of a coin that already ran.
- **Quote token:** non-SOL quotes are slightly over-represented (21% vs 11%), except USDC (0.5% vs 2.4%).

### Who it copies
It does not copytrade.
- About 416 of its 1,295 buys (32%) landed within 0–1 slot of someone's 0.5+ SOL buy. Of those, 38% were in the same block, on average about 285 places behind.
- Those 416 follows are spread across 748 different wallets. The most-followed wallet accounts for only 9 follows: omegoMAe…, follow rate 0.01%, lift 6. Other names: sssssDdM… (7) and ARu4n5… (7).
- The follow rate doesn't rise with the size of the buy: lift is 1.2 for 0.5–1 SOL buys and falls to 0.6 for 5+ SOL.
- So there is no fixed list of wallets. It is simply buying into active coins, and nothing in the playbook depends on same-block trades.

### When it buys
- **Age:** 47% of buys are on coins older than about 4.5 minutes vs 23% of skipped coins. Only 7% are under 47 seconds old vs 27%. At least 2 minutes old: 70% vs 44%.
- **Buying right now:**
  - A trade within the last second: 56% vs 24%.
  - Any buy in the last 5 seconds: 71% vs 30%.
  - 1.2+ SOL bought in the last 30 seconds: 82% vs 25%.
  - Price up over the last 30 seconds: 58% vs 17%.
- **Not dumped:** price no more than two-thirds below its peak in 95% of buys vs 78%.
- It has two modes: 1–3 SOL buys, and a high-frequency mode at about 0.01 SOL with around 300 buys a day. The playbook's wrong picks cluster in the high-frequency mode.

### What it avoids
- Mayhem-mode coins (never bought).
- Fresh coins with no trades yet (holders ≤1: 2% vs 36%).
- Coins near or past graduation (market cap above about 180 SOL).
- Exact copies of a name that already ran.
- Serial launchers with long records: 50+ earlier coins that doubled, or 160+ launches in a week.

### Traits that don't matter
Telegram, website, description length, name/ticker length, meta and trend counts, create version (v1/v2), and whether the coin is already on PumpSwap made little or no difference.

### The playbook
Ties go to the coin whose price rose most in the last 30 seconds (tape_change_30s).

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Wallet bought 2%+ of this creator's earlier coins | 3 | 22% | 2% |
| Wallet bought this creator's coins before | 2 | 40% | 13% |
| Wallet bought 4+ of this creator's coins | 1 | 20% | 4% |
| Market cap 37–180 SOL | 2 | 78% | 19% |
| 10+ holders | 1 | 87% | 25% |
| 40+ holders | 1 | 61% | 12% |
| 26+ sellers so far | 1 | 80% | 26% |
| 1.2+ SOL bought in the last 30 s | 1 | 82% | 25% |
| Coin at least 2 minutes old | 1 | 70% | 44% |
| Price no more than two-thirds below its peak | 1 | 95% | 78% |
| No near-identical name that already took off (similarity < 0.92) | 1 | 84% | 71% |
| Creator's earlier coins doubled fewer than 50 times | 1 | 68% | 77% |

**Thresholds:**
- Each coin alone: a score of 9 or more (out of 16) counts as a buy.
- One pick per moment: take the top-scoring coin if it scores 7 or more.

**Validation** (the simple one-threshold checklist reached 0.58 alone and 0.59 one pick):

| | F1 | Precision | Recall |
|---|---|---|---|
| Each coin alone | 0.68 | 0.60 | 0.79 |
| One pick per moment | 0.74 | 0.75 | 0.74 |

On the rows explored it scored 0.59 and 0.64. I submitted this version as final.

### Left unexplained and caveats
- In about 400 of 1,295 moments the playbook picks a skipped coin, and XGBoost gets about 40% of those right. Most of these misses come from the high-frequency 0.01-SOL mode, where it buys less selectively. A per-coin sign can't capture that, because the mode is the same for every coin at a moment.
- Missed buys are quieter coins (about 8 buyers in the last 30 s vs 19 for the buys it catches) from creators it has no history with.
- Skipped coins are younger on average, so the age and holder signs partly measure age.
- The creator-loyalty signs rely on the wallet's own history within the collected window, so they'll be weaker for a brand-new creator or at the start of a new window.
- Several small changes moved validation by only about 0.01, so the exact point weights are not well pinned down.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders10 (1 point) | 10+ holders | 0.271 | 0.8735 | 2.9808 | 0.2643 | 0.8757 |
| holders40 (1 point) | 40+ holders | 0.3376 | 0.5556 | 3.7137 | 0.3469 | 0.5959 |
| creator_known (2 points) | wallet bought this creator's coins before | 0.2203 | 0.3462 | 2.423 | 0.2655 | 0.4415 |
| creator_regular (1 point) | wallet bought 4+ of this creator's coins before | 0.3189 | 0.1876 | 3.508 | 0.3813 | 0.2389 |
| creator_loyal (3 points) | wallet bought 2%+ of this creator's earlier coins | 0.5407 | 0.1738 | 5.948 | 0.6214 | 0.2673 |
| mid_cap (2 points) | market cap 37-180 SOL (mid curve) | 0.3046 | 0.8015 | 3.3505 | 0.2793 | 0.8042 |
| novamp (1 point) | no near-identical rising name | 0.101 | 0.7949 | 1.1111 | 0.1059 | 0.8462 |
| solin30 (1 point) | 1.2+ SOL bought in last 30s | 0.2501 | 0.8305 | 2.7512 | 0.2464 | 0.8178 |
| aged2m (1 point) | coin at least 2 minutes old | 0.1414 | 0.6822 | 1.5553 | 0.1362 | 0.6754 |
| drawdown (1 point) | not down more than 67% from max | 0.1051 | 0.9404 | 1.1561 | 0.1084 | 0.9574 |
| sellers26 (1 point) | 26+ sellers | 0.2487 | 0.792 | 2.7356 | 0.2409 | 0.7826 |
| creator_modest_record (1 point) | creator's earlier coins hit 2x fewer than 50 times | 0.0828 | 0.7142 | 0.9113 | 0.0795 | 0.6686 |
| **a score of 9 or more** | | **0.5104** | **0.6589** | 5.6146 | 0.5342 | 0.7185 |
| **one pick per moment** | the top score of the moment, if 7 or more, ties to the higher tape_change_30s | **0.6285** | **0.6029** | 6.9136 | 0.6701 | 0.6572 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3411**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9514, picks the bought coin 0.72 of the time.

## Exact rules

Feature `lead_keys`: 

```python
def feature(row):
    return ",".join(sorted(k for k in row.keys() if k.startswith('lead')))
```

Feature `creator_buy_ratio`: 

```python
def feature(row):
    b=row.get('creator_coins_bought_before')
    p=row.get('creator_prior_coins')
    if b is None or not p:
        return None
    return b/float(p)
```

Rule `holders10`: 10+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `holders40`: 40+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=40
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_regular`: wallet bought 4+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=4
```

Rule `creator_loyal`: wallet bought 2%+ of this creator's earlier coins

```python
def rule(row):
    b=row.get('creator_coins_bought_before')
    p=row.get('creator_prior_coins')
    return b is not None and b>=1 and p and b/float(p)>=0.02
```

Rule `mid_cap`: market cap 37-180 SOL (mid curve)

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 37<=v<180
```

Rule `novamp`: no near-identical rising name

```python
def rule(row):
    v=row.get('vamp_best_similarity')
    return v is not None and v<0.92
```

Rule `solin30`: 1.2+ SOL bought in last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=1.2
```

Rule `aged2m`: coin at least 2 minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=120
```

Rule `drawdown`: not down more than 67% from max

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v>=-0.67
```

Rule `sellers26`: 26+ sellers

```python
def rule(row):
    v=row.get('tape_sellers')
    return v is not None and v>=26
```

Rule `creator_modest_record`: creator's earlier coins hit 2x fewer than 50 times

```python
def rule(row):
    v=row.get('creator_prior_hit_2x')
    return v is not None and v<50
```

