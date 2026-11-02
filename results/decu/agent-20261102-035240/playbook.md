# Playbook: decu

Made by: agent. 14 turns, $0.66.

## What the agent found

### In one sentence
decu is a fast momentum buyer. It buys coins made with third-party launch tools from a tweet, by serial creators, in the seconds after launch once a rush of buying has pushed the coin past about 15–25% of its bonding curve. It buys right behind the crowd (56% of buys land in the same block as the last buy before it, or the next one). It does not copy a fixed list of wallets.

### The coins it buys
- **Already running when it buys** (this is the strongest signal; XGBoost's top two columns, with 50% of the gain, are curve progress): curve at 15% or more for 94% of its buys vs 18% of skipped coins. Market cap above 40 SOL: 88% vs 19%. More than 15 SOL already spent buying: 86% vs 19%.
- **Twitter link to a specific tweet:** 88% of buys vs 42% of skipped. Coins with no Twitter link make up only 3% of buys vs 45% of skipped. A community link is rare but good (1.3% vs 0.4%, 26% of those bought).
- **Third-party launch tool:** 77% of buys vs 33% of skipped. By tool:
  - J7 Tracker: 47% vs 16%.
  - uxento: 13% vs 5%.
  - rapidlaunch: 4.1% vs 1.7%.
  - pump.fun's own site (ipfs.io): 18% vs 64%.
- **Big dev buy at launch:** 2.96 SOL or more for 66% of buys vs 20% of skipped. Under 0.6 SOL for 6% vs 55%.
- **Snipers in the launch block:** 4 or more for 42% of buys vs 10% of skipped; none for 10% vs 62%. Bots waiting with failed transactions: 500 or more failed for 52% vs 13%.
- **Serial creators it has bought from before:** creators with 282+ earlier coins are 44% of buys vs 25% of skipped. Creators with 12+ earlier coins that filled their curve: 34% vs 11%. It had bought 1+ earlier coins from the same creator for 70% of buys vs 14% of skipped.
- **Tweet authors it has bought from before:** 1 or more earlier coins off the same author's tweets for 61% of buys vs 19% of skipped.
- **Website link present:** 65% vs 33%. A known wallet already in the coin: 17% vs 1.6% (truno 4.6%, fhbh_copybot 3.9%, cented 3.4%, 9qz7 3.4%).
- **Priced in another token:** pump-quoted coins are 4.5% of buys vs 1.7% of skipped. USDC-quoted coins are avoided (0.3% vs 2.8%).

### Who it copies
It buys right behind other wallets, but it does not follow a list. Of its buys:
- 25% land in the same block as the last buy before it, on average about 400 places behind;
- 30% land in the next block;
- 20% land 2–3 blocks later.

A big buy of 1+ SOL in the previous 2 seconds comes before 42% of buys vs 3% of skipped coins. The leaders tool counts 10,657 follows spread across 7,449 different wallets, at about 0.03% of all big buys. The rate does not rise with size (lift 1.06 for 0.5–1 SOL buys, 0.28 for 5+ SOL), so this is reacting to activity, not choosing which buyer to follow.

A few unnamed wallets do stand out:

| Wallet | Times followed | Follow rate | Lift |
|---|---|---|---|
| FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk | 82 | 7.1% | 279× |
| 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU | 33 | 6.4% | 254× |
| CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL | 20 | 18% | 719× |

Each time FBPEac or 7NArT was the biggest buyer in the 2 seconds before, decu bought (59 and 49 rows, 100%). Together these three wallets explain only about 3% of its buys. The same-block signals only make sense for a bot.

### When it buys
- **Age:** very early. 52% of buys come within 14 seconds of launch vs 24% of skipped coins.
- **Second wave:** a smaller group of buys (24%) comes on coins older than 50 seconds. In those, it is buying a fresh burst on an older coin: some buying in the last 5 seconds in 93% vs 19%, and curve at 38% or more in 94% vs 14%.
- **Recent buying:** the coin traded within the last second for 93% of buys vs 29% of skipped. At least 2.87 SOL came in during the last 5 seconds for 76% vs 8%. At least 8 buys in the last 5 seconds: 71% vs 7%.
- **Sweet spot:** among coins already past 15% of the curve, those between 42% and 64% are bought 52% of the time. At 15–26% that falls to 17%.

### What it avoids
- **Mayhem-mode coins:** 0% of its buys vs 27% of skipped.
- **Dead or quiet coins:** curve under 2% is 0.6% of buys vs 55% of skipped. No trade for 19+ seconds: 0.02% of buys.
- **Plain pump.fun launches with no links and a tiny dev buy.**
- **Profile-only Twitter links:** 6.5% of buys vs 13% of skipped.
- **Long descriptions over 43 characters:** 5% vs 16%.

### Traits that don't matter
Name and ticker length, name themes, metas (meta_similar_*), same-ticker trends, vamps, telegram links and graduated (PumpSwap) coins show little or no difference. It buys whichever of the quick copies of a tweet's coin draws the volume.

### The playbook
Precision and recall are on the training part; the playbook was submitted with `final=true`.

| Rule | In plain words | Precision | Recall |
|---|---|---|---|
| tweet_tool_early_rush | Third-party tool and a tweet or community link, ≤30 s old, curve ≥25%, ≥3 SOL in the last 5 s | 63% | 37% |
| repeat_creator_active | Creator it has bought 3+ coins from, curve ≥20%, ≥1 SOL in the last 5 s | 71% | 44% |
| big_buy_follow | A 1+ SOL buy in the last 2 s, curve ≥30%, tweet or community link, not mayhem | 70% | 33% |
| bots_waiting_rush | 500+ failed bot transactions on the coin, curve ≥30%, ≥2 SOL in the last 5 s | 70% | 37% |
| known_wallet_in | A known wallet already in, curve ≥30%, ≥0.5 SOL in the last 5 s | 72% | 14% |
| older_runner_tweet | Older than 60 s, curve ≥40%, tweet or community link, ≥1 SOL in the last 5 s | 74% | 13% |

**Whole playbook:** 63% precision, 73% recall, lift 6.9 over the 9% base rate.

### Left unexplained and caveats
- **Missed buys:** 27% of buys match no rule. Most are tweet coins on curves of 15–35% with modest recent buying, which the rules' thresholds leave out.
- **Wallet-history columns:** creator_coins_bought_before and the "followed" counts come from this wallet's own past buys inside the collected window. They will be weaker early in a new period, and the followed counts are fitted on training time.
- **Bot-only timing:** big_buy_follow depends on a buy 0–5 blocks earlier, partly in the same block. A person couldn't see those in time.
- **Age bias:** skipped coins skew older, but within active coins the youngest still win (48% bought under 8 s vs 23% at 22–49 s), so it is a real preference.
- **The model does better than the rules:** XGBoost reaches AUC 0.98 and picks the bought coin among those of its moment 87% of the time.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tweet_tool_early_rush | third-party launch tool + tweet/community link, <=30s old, curve>=25%, >=3 SOL bought in last 5s | 0.6841 | 0.3425 | 7.5157 | 0.634 | 0.3654 |
| repeat_creator_active | creator whose coins it bought 3+ times, curve>=20%, >=1 SOL in last 5s | 0.7302 | 0.4753 | 8.0228 | 0.7125 | 0.4443 |
| big_buy_follow | 1+ SOL buy in last 2s, curve>=30%, tweet/community link, not mayhem | 0.7593 | 0.3273 | 8.3419 | 0.7003 | 0.3322 |
| bots_waiting_rush | 500+ failed bot txs on the coin, curve>=30%, >=2 SOL in last 5s | 0.6754 | 0.2054 | 7.4208 | 0.6993 | 0.3689 |
| known_wallet_in | a known wallet already bought, curve>=30%, >=0.5 SOL in last 5s | 0.7359 | 0.18 | 8.0853 | 0.7171 | 0.1424 |
| older_runner_tweet | >60s old, curve>=40%, tweet/community link, >=1 SOL in last 5s | 0.7325 | 0.1292 | 8.048 | 0.7406 | 0.1263 |
| **any rule** | | **0.6637** | **0.7104** | 7.2923 | 0.6274 | 0.7293 |

Buys no rule explains (held-out): **0.2896**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', 'storage.googleapis.com', '')
```

Feature `hot_now`: 

```python
def feature(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15 and (row.get('tape_sol_in_30s') or 0) >= 5 and (row.get('tape_secs_since_last_trade') or 99) <= 2
```

Feature `pb_hit`: 

```python
def feature(row):
    tw = row.get('info_twitter_kind') in ('tweet','community')
    cp = row.get('tape_curve_progress') or 0
    s5 = row.get('tape_sol_in_5s') or 0
    a = row.get('coin_age_s') or 999
    if tw and row.get('third_party_tool') and a <= 30 and cp >= 0.25 and s5 >= 3: return True
    if (row.get('creator_coins_bought_before') or 0) >= 3 and cp >= 0.2 and s5 >= 1: return True
    if (row.get('lead_big_sol') or 0) >= 1 and cp >= 0.3 and tw and not row.get('coin_mayhem'): return True
    if (row.get('who_known_buyers') or 0) >= 1 and cp >= 0.3 and s5 >= 0.5: return True
    if (row.get('coin_age_s') or 0) > 60 and cp >= 0.4 and tw and s5 >= 1: return True
    return False
```

Feature `has_website`: 

```python
def feature(row):
    return bool(row.get('info_website'))
```

Feature `website_is_twitter`: 

```python
def feature(row):
    w = (row.get('info_website') or '').lower()
    if not w: return 'none'
    if 'x.com' in w or 'twitter.com' in w: return 'x'
    if 'axiom' in w or 'padre' in w or 'gmgn' in w: return 'terminal'
    return 'other'
```

Feature `prev_gap`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return '0 same block'
    if s == 1: return '1 next'
    if s <= 3: return '2-3'
    if s <= 10: return '4-10'
    return '>10'
```

Rule `tweet_tool_early_rush`: third-party launch tool + tweet/community link, <=30s old, curve>=25%, >=3 SOL bought in last 5s

```python
def rule(row):
    return row.get('info_twitter_kind') in ('tweet','community') and row.get('third_party_tool') and (row.get('coin_age_s') or 999) <= 30 and (row.get('tape_curve_progress') or 0) >= 0.25 and (row.get('tape_sol_in_5s') or 0) >= 3
```

Rule `repeat_creator_active`: creator whose coins it bought 3+ times, curve>=20%, >=1 SOL in last 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 3 and (row.get('tape_curve_progress') or 0) >= 0.2 and (row.get('tape_sol_in_5s') or 0) >= 1
```

Rule `big_buy_follow`: 1+ SOL buy in last 2s, curve>=30%, tweet/community link, not mayhem

```python
def rule(row):
    return (row.get('lead_big_sol') or 0) >= 1 and (row.get('tape_curve_progress') or 0) >= 0.3 and row.get('info_twitter_kind') in ('tweet','community') and not row.get('coin_mayhem')
```

Rule `bots_waiting_rush`: 500+ failed bot txs on the coin, curve>=30%, >=2 SOL in last 5s

```python
def rule(row):
    return (row.get('waiters_failed_txs') or 0) >= 500 and (row.get('tape_curve_progress') or 0) >= 0.3 and (row.get('tape_sol_in_5s') or 0) >= 2
```

Rule `known_wallet_in`: a known wallet already bought, curve>=30%, >=0.5 SOL in last 5s

```python
def rule(row):
    return (row.get('who_known_buyers') or 0) >= 1 and (row.get('tape_curve_progress') or 0) >= 0.3 and (row.get('tape_sol_in_5s') or 0) >= 0.5
```

Rule `older_runner_tweet`: >60s old, curve>=40%, tweet/community link, >=1 SOL in last 5s

```python
def rule(row):
    return (row.get('coin_age_s') or 0) > 60 and (row.get('tape_curve_progress') or 0) >= 0.4 and row.get('info_twitter_kind') in ('tweet','community') and (row.get('tape_sol_in_5s') or 0) >= 1
```

