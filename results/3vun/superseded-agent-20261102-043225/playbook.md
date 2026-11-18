# Playbook: 3vun

Made by: agent. 19 turns, $0.73.

## What the agent found

### In one sentence
Wallet 3vun doesn't snipe launches and doesn't copytrade. It buys new pump.fun coins that are already working: non-mayhem coins at least a minute old, with a Twitter link (usually a tweet), 30+ holders and steady buying, taken in the middle of the bonding curve (30–90% filled, about 50–200 SOL market cap). It strongly favours creators and tweet authors it has made money with before.

### The coins it buys
- **Middle of the curve.** 79% of its buys are at 25%+ curve progress vs 20% of skipped coins. Only 1% are below 0.2% progress, vs 27% of skipped. The sweet spot is 40–80%, where about half of all available coins get bought. It drops off near graduation: 90–100% is 6% of buys vs 40% of skipped coins in the 25%+ group.
- **Market cap above 46 SOL:** 76% of buys vs 20% of skipped.
- **A real crowd already in.** 15+ holders: 81% vs 19%. 9+ buyers in the last 30 s: 62% vs 15%. Price up 47%+ since the first trade: 76% vs 20%. Top-10 holders owning 20%+ (a normal spread, not a dead coin): 72% vs 20%.
- **Never mayhem mode:** 0% of buys vs 27% of skipped. This is a hard filter.
- **Has a Twitter link.** 87% of buys have one vs 54% of skipped. A specific tweet: 65% vs 37%. No Twitter: 13% vs 46%.
- **Creator it already knows.** It had bought this creator's coins before in 44% of buys vs 12% of skipped; 4+ times in 21% vs 3%.
- **Tweet author it already knows.** It had bought 1+ coins off that author's tweets in 34% of buys vs 11% of skipped; 5+ in 15% vs 3%.
- **Launch tool:**
  - Uxento: 14% of buys vs 5% of skipped. About 50% of Uxento coins past 25% progress get bought.
  - usepaid.app: 3% vs 1%.
  - J7 Tracker: 18% vs 15%, only slightly more than its share.
  - pump.fun's own site (ipfs.io): 55% vs 67%.
- **Busy launch.** Launch snipers present: 75% vs 43%. Dev buy of 0.64+ SOL: 79% vs 47%. 11+ buys in the first 5 s: 50% vs 20%. Inside the mid-curve group, though, it avoids very large dev buys (6.85+ SOL: 12% vs 31%).
- **Creator's earlier coins that filled their curve (3–11 of them):** 22% vs 10%. A modest effect.
- **Priced in another token.** Coins priced in tokens other than SOL are slightly favoured (21% vs 12%), except USDC (0.4% vs 2.4%).
- **A known wallet already in:** 20% vs 5%. Inside the mid-curve group this mostly disappears.

### Who it copies
It doesn't copytrade.
- **The leaders tool:** of 42.2 million big buys (0.5+ SOL) by other wallets, it bought right behind only 478, against 1,762 buys of its own.
- **Bigger buys don't pull it in more.** The follow rate falls as size rises: lift 1.24 for 0.5–1 SOL buys, 0.89 for 1–2 SOL, 0.61 for 2–5 SOL and 0.57 for 5+ SOL. A copy bot's would rise.
- **No wallet stands out.** The most-followed wallet, omegoMAe1AMY5MFKQQr3JwXVy8F4eCvmBAfcpo8XAfq, was followed 11 times out of 142,076 big buys. The very high "lift" figures belong to wallets followed only 2–4 times, which is noise.
- **How close it lands to other buys:**
  - 9.7% of its buys land in the same block as the buy just before them, and 11% in the next block.
  - In 55% of its buys there was no buy at all in the 2 seconds before.
  - In 93% of its buys it had never bought right after that same previous buyer before.
- That closeness is what you'd expect from buying busy coins, not from copying anyone.

### When it buys
- **The trigger is a coin that is still moving.**
  - 57% of buys come within 1 s of the last trade on the coin, vs 25% of skipped coins.
  - 71% come after at least one buy in the last 5 s, vs 30%.
  - 66% come after 3.5+ SOL flowed in over the last 30 s, vs 16%.
- **Price going up.** Inside the mid-curve group, a 30-second rise of 20%+ shows up in 31% of buys vs 16% of skipped coins.
- **Age.** It almost never buys in the first 30 s: 2% of mid-curve buys vs 16% of skipped. 47% of all buys are on coins older than 264 s (vs 23%); time of day plays no part.

### What it avoids
- Mayhem-mode coins (never bought).
- Dead or quiet coins: 0–1 holders, no buyers in the last 30 s, more than 27 s since the last trade.
- Coins under 30 s old, even ones already pumped by snipers.
- Coins about to graduate or already on PumpSwap.
- Copies of a name that already took off: 80% of buys have no such earlier coin, vs 69% of skipped.
- Coins with no Twitter link.
- Coins priced in USDC.

### Traits that don't matter
Telegram, website, description length, name and ticker length or theme (themes vary widely and no meta stands out), meta and trend counts, cashback, create kind, how many coins the creator launched before, and hour of day.

### The playbook
Overall, a coin matching any rule was bought 49.6% of the time, and the rules catch 72.6% of buys. That is 5.5× the base rate of 9.1%. The four rules, all requiring a non-mayhem coin:
1. **Mid-curve runner:** curve 30–90% filled, at least 60 s old, 30+ holders. Precision 53%, recall 56%.
2. **Repeat creator:** a creator whose coins it already bought 3+ times, with the curve at 15%+. Precision 55%, recall 23%.
3. **Repeat tweet author:** a tweet link from an author whose coins it bought 3+ times, with the curve at 15%+. Precision 52%, recall 19%.
4. **Uxento or usepaid runner:** launched with meta.uxento.io or usepaid.app, with the curve at 20–90%. Precision 51%, recall 14%.

None of the rules uses same-block signals, so a person could follow them in time.

### Left unexplained and caveats
- **27% of buys aren't covered.** Most are on coins under 30% progress: 24% of those uncovered buys are below 10%, and 33% are at 10–30%. Some are at 80–90%. These are hard to tell apart from the many quiet new coins.
- **The skipped coins skew young and dead,** which makes "already running" look stronger than it would against a sample of only active coins. Inside the 30–90% group, the precision of being active alone is about 44%, and the extra filters add only a little.
- **The repeat rules depend on history.** They get stronger as the wallet builds up creators and authors it has bought from, so in a new period they may start slower.
- **The model's ceiling is higher.** A machine-learning model (XGBoost) reaches 0.96 AUC on the training part, mostly from holders and curve progress. The simple rules capture most of that but not all of it.
- **Possible change over time.** Its usual buy size swings from about 0.01 to 3 SOL across the period, which may mean its settings changed.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| mid_curve_runner | not mayhem, curve 30-90%, at least 60s old, 30+ holders | 0.5215 | 0.5389 | 5.7361 | 0.5321 | 0.5596 |
| repeat_creator | creator whose coins it already bought 3+ times, curve 15%+ | 0.515 | 0.2 | 5.6648 | 0.5463 | 0.2344 |
| repeat_tweet_author | tweet link by an author it bought 3+ coins from, curve 15%+ | 0.4717 | 0.1513 | 5.1882 | 0.515 | 0.185 |
| uxento_paid_runner | launched via Uxento or usepaid, curve 20-90% | 0.4579 | 0.0909 | 5.0366 | 0.5061 | 0.1419 |
| **any rule** | | **0.4822** | **0.6698** | 5.3042 | 0.4961 | 0.7259 |

Buys no rule explains (held-out): **0.3302**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9519, picks the bought coin 0.7196 of the time.

## Exact rules

Feature `prog_bin`: 

```python
def feature(row):
    p = row.get('tape_curve_progress')
    if p is None: return None
    for t in [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.01]:
        if p < t: return "<%.1f" % t
    return ">=1"
```

Feature `age_bin`: 

```python
def feature(row):
    a = row.get('coin_age_s')
    if a is None: return None
    for t in [30,60,120,300,600,1800,3600,1e9]:
        if a < t: return "<%d" % t if t<1e9 else ">=3600"
```

Feature `twitter_any`: 

```python
def feature(row):
    return row.get('info_twitter_kind') in ('tweet','profile','community')
```

Feature `holders_growth`: 

```python
def feature(row):
    h=row.get('holders'); h0=row.get('holders_60s_ago')
    if h is None or h0 is None: return None
    return h-h0
```

Feature `net_flow_30s`: 

```python
def feature(row):
    return (row.get('tape_sol_in_30s') or 0)-(row.get('tape_sol_out_30s') or 0)
```

Feature `lead_gap`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s==0: return 'same_block'
    if s<=1: return 'next_block'
    if s<=5: return '2-5'
    return '>5'
```

Feature `followed_prev`: 

```python
def feature(row):
    return row.get('lead_prev_wallet_followed') or 0
```

Rule `mid_curve_runner`: not mayhem, curve 30-90%, at least 60s old, 30+ holders

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and 0.3<=p<0.9 and (row.get('coin_age_s') or 0)>=60 and (row.get('holders') or 0)>=30
```

Rule `repeat_creator`: creator whose coins it already bought 3+ times, curve 15%+

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (row.get('creator_coins_bought_before') or 0)>=3 and p>=0.15
```

Rule `repeat_tweet_author`: tweet link by an author it bought 3+ coins from, curve 15%+

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (row.get('info_tweet_author_bought_before') or 0)>=3 and p>=0.15
```

Rule `uxento_paid_runner`: launched via Uxento or usepaid, curve 20-90%

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and row.get('coin_launch_host') in ('meta.uxento.io','usepaid.app') and 0.2<=p<0.9
```

