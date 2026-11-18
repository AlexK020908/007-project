# Playbook: 5yrg

Made by: agent. 27 turns, $1.50.

## What the agent found

### In one sentence
Wallet 5yrg doesn't snipe new pairs and doesn't copytrade: it buys coins that have already proven themselves, at least 5–15 minutes old, with dozens to hundreds of holders and a market cap over about 40 SOL. It buys while the coin is busy with buys and sells, and leans toward creators and tweet authors whose coins it bought before.

### The coins it buys
- **Holders:** 25 or more holders in 84% of its buys vs 25% of skipped coins. It has 100 or more in 59% vs 13%. The median is 145 holders for buys vs 4 for skipped coins.
- **Already pumped:** the price 30 seconds earlier implied a market cap of about 40 SOL or more in 87% of buys vs 30% of skipped coins. The price had at least doubled since the first trade in 73% vs 22%. Curve progress was 0.56 or more in 64% vs 21%.
- **Age:** it had been trading for 300 seconds or more in 78% of buys vs 40% of skipped coins, and 900 seconds or more in 50% vs 21%. Only 5% of its buys are under 65 seconds old, against 27% of skipped coins.
- **Not mayhem mode:** 0% of its buys vs 22% of skipped coins, a hard rule. Almost no USDC-priced coins either (0.2% vs 2.8%).
- **Creator history:** the creator had an earlier coin reach 5x in 68% of buys vs 46% of skipped coins. In 29% of buys vs 15% of skipped coins, it had already bought this creator's coins or coins off this tweet author.
- **Launch tool:** third-party tools are over-represented. j7tracker is 25% of buys vs 15% of skipped coins and uxento 9% vs 5%; pump.fun's own site is 49% vs 66%. This did not help on validation.
- **Twitter link:** a link to a specific tweet in 60% of buys vs 39% of skipped coins; no link in 18% vs 40%. This also didn't hold on validation.
- **Names:** it buys the coin that pulled ahead in a race of look-alike names, often with several same-ticker copies launched in the hour before (for example "password reset", "No Risk No Rari", "MaggieCoin"). It avoids exact copies of a coin that already took off: name similarity 0.99 or higher to such a coin in 12% of buys vs 27% of skipped coins.
- **Known wallets already in** (9qz7, cented, truno, decu): 27% of buys vs 6.5% of skipped coins. This is a side effect of buying busy coins and hurt on validation.

### Who it copies
It does not copytrade. Behind any big buy (0.5 SOL or more), it followed 740 of about 35.9 million. That rate is flat by size: lift 0.93 for 0.5–1 SOL, 1.0 for 1–5 SOL, 2.05 only for 5+ SOL.

60% of its buys land within 8 blocks of the previous buy, and 13% have a same-block buy just ahead. On these busy coins every block has buys, so this proves nothing.

The most-followed wallet is 2UtpXJ7Z…7ouT (no known name), with 10 follows out of 105 big buys, a 9.5% rate. The next is 7cE28kTT…SvNdn with 6 of 125. There is no fixed list. A "right behind a wallet it followed before" sign (6.4% of buys vs 0.6% of skipped coins) lowered validation, so it is left out.

### When it buys
It buys while the coin is active, not at launch:
- **Recent buying:** a buy in the last 5 seconds in 70% of buys vs 26% of skipped coins, and a trade within the last second in 62% vs 25%.
- **Selling too:** 2 SOL or more sold in the last 30 seconds in 68% vs 19%. The median is 34 buys in the last 30 seconds for coins it bought vs about 3 for skipped ones.
- **Size:** market cap is usually over 69 SOL (69% of buys vs 21% of skipped coins). The time of day doesn't matter.

### What it avoids
- Mayhem-mode coins.
- Brand-new coins with fewer than 5 holders.
- Coins priced below about 28 SOL of market cap (2% of buys vs 27% of skipped coins).
- Exact-name vamps of a coin that already took off.
- Heavily bundled launches: 50 SOL or more bought in the first second is 3% of buys vs 33% of skipped coins, among established coins.
- Coins where the creator still held 8% or more a minute earlier.

### Traits that don't matter
Telegram links, website, description, name and ticker length, hour of day, sniper count and the creator's own launch buy (both only weakly), and the size of the trade just ahead of its buy. Launch tool and Twitter link kind look different on the training rows but added nothing on validation.

### The playbook
Each sign is worth 1 point; shares are of its buys vs skipped coins.

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 25 or more holders | 1 | 84% | 25% |
| Price 30 s ago implied a market cap of about 40 SOL or more | 1 | 87% | 30% |
| Trading for 300 s or more | 1 | 78% | 40% |
| Trading for 900 s or more | 1 | 50% | 21% |
| A buy in the last 5 s | 1 | 70% | 26% |
| 2 SOL or more sold in the last 30 s | 1 | 68% | 19% |
| Top holder has 3% or more | 1 | 89% | 49% |
| Creator held under 8% a minute earlier | 1 | 96% | 89% |
| Creator had an earlier coin reach 5x | 1 | 68% | 46% |
| Not an exact copy of a coin that took off (similarity under 0.99) | 1 | 88% | 73% |
| It bought this creator's or this tweet author's coins before | 1 | 29% | 15% |

- **Thresholds:** judged alone, a coin counts as a buy at 8 or more of 11 points. For one pick per moment, it takes the top coin if that coin scores 7 or more; ties go to the higher market cap.
- **Validation, each coin alone:** precision 0.43, recall 0.65, F1 0.516.
- **Validation, one pick per moment:** precision 0.67, recall 0.58, F1 0.621.
- **Against the simple learner's checklist:** that checklist scored F1 0.427 alone and 0.581 one pick on validation, so this playbook beats it on both.
- No sign depends on same-block trades.

### Left unexplained and caveats
- **Quiet buys:** about a quarter of its buys are quiet coins (3 or fewer buys in the last 30 seconds, around 40 holders). These are mostly creators or tweet authors it bought from before, and the playbook misses many of them.
- **Close calls:** wrong picks are usually a younger, smaller coin in the same profile. XGBoost would get about 30% of those moments right.
- **Small validation:** the validation weeks hold about 100 buys, so differences of ±0.02 F1 between versions are noise.
- **Not used:** waiting-bot activity (failed transactions) separates buys strongly on the training rows but made validation worse, so it was dropped.
- **Age bias:** skipped coins are older-launch samples, and this wallet favours older coins. "Age" here is partly about how the comparison sample was drawn.
- **Submitted:** the final playbook was submitted and will be scored once on held-out time.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders25 (1 point) | holders >= 25 | 0.2565 | 0.7841 | 2.8216 | 0.2495 | 0.8228 |
| sells30 (1 point) | SOL out last 30s >= 2 | 0.2702 | 0.7045 | 2.9717 | 0.2567 | 0.6745 |
| traded5min (1 point) | trading >= 300s | 0.1529 | 0.6477 | 1.6821 | 0.1634 | 0.7722 |
| traded15min (1 point) | trading >= 900s | 0.1965 | 0.5085 | 2.1614 | 0.1952 | 0.5027 |
| buy5s (1 point) | a buy in last 5 s | 0.2086 | 0.6903 | 2.2944 | 0.2092 | 0.6962 |
| creator5x (1 point) | creator has an earlier coin that hit 5x | 0.1194 | 0.5597 | 1.3133 | 0.1248 | 0.6492 |
| mcap40_30s (1 point) | market cap was already ~40+ SOL 30 s ago (price 30s ago >= 4e-8) | 0.2315 | 0.7898 | 2.5462 | 0.2201 | 0.8608 |
| not_exact_copy (1 point) | vamp sim < 0.99 | 0.1034 | 0.8409 | 1.1373 | 0.1051 | 0.8626 |
| top1 (1 point) | top holder >= 3% | 0.1545 | 0.875 | 1.6999 | 0.1536 | 0.8807 |
| creatorshare (1 point) | creator held < 8% a minute ago | 0.0944 | 0.9517 | 1.0386 | 0.0979 | 0.9638 |
| familiar_source (1 point) | it bought this creator's coins before, or coins off this tweet author | 0.1949 | 0.3693 | 2.1439 | 0.1589 | 0.2893 |
| **a score of 8 or more** | | **0.4573** | **0.608** | 5.0299 | 0.4598 | 0.7034 |
| **one pick per moment** | the top score of the moment, if 7 or more, ties to the higher tape_mcap_sol | **0.6774** | **0.5966** | 7.4516 | 0.6726 | 0.6166 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.392**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Feature `holders_bin`: 

```python
def feature(row):
    h = row.get('holders') or 0
    for t in (1000, 300, 100, 50, 25, 10):
        if h >= t:
            return t
    return 0
```

Feature `mcap_rank_in_moment_proxy`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    return math.log10(m+1)
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host')
    return h is not None and h not in ('ipfs.io', 'pump.mypinata.cloud')
```

Rule `holders25`: holders >= 25

```python
def rule(row):
    return (row.get('holders') or 0) >= 25
```

Rule `sells30`: SOL out last 30s >= 2

```python
def rule(row):
    return (row.get('tape_sol_out_30s') or 0) >= 2
```

Rule `traded5min`: trading >= 300s

```python
def rule(row):
    return (row.get('tape_secs_since_first_trade') or 0) >= 300
```

Rule `traded15min`: trading >= 900s

```python
def rule(row):
    return (row.get('tape_secs_since_first_trade') or 0) >= 900
```

Rule `buy5s`: a buy in last 5 s

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 0.01
```

Rule `creator5x`: creator has an earlier coin that hit 5x

```python
def rule(row):
    return (row.get('creator_prior_hit_5x') or 0) >= 1
```

Rule `mcap40_30s`: market cap was already ~40+ SOL 30 s ago (price 30s ago >= 4e-8)

```python
def rule(row):
    v = row.get('tape_price_30s_ago_sol')
    return v is not None and v >= 4e-08
```

Rule `not_exact_copy`: vamp sim < 0.99

```python
def rule(row):
    v = row.get('vamp_best_similarity')
    return v is not None and v < 0.99
```

Rule `top1`: top holder >= 3%

```python
def rule(row):
    v = row.get('holders_top1_share')
    return v is not None and v >= 0.03
```

Rule `creatorshare`: creator held < 8% a minute ago

```python
def rule(row):
    v = row.get('holders_creator_share_60s_ago')
    return v is not None and v < 0.08
```

Rule `familiar_source`: it bought this creator's coins before, or coins off this tweet author

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1 or (row.get('info_tweet_author_bought_before') or 0) >= 1
```

