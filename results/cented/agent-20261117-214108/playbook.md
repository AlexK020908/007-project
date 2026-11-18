# Playbook: cented

Made by: agent. 28 turns, $1.35.

## What the agent found

### In one sentence
Cented is a sniper bot that buys pump.fun coins in their first few seconds when the coin links to a specific tweet, has a non-mayhem launch with a dev buy of 1 SOL or more, and is already drawing heavy buying (3+ SOL in the last 5 seconds, curve past 15%). It does not copy any fixed list of wallets.

### The coins it buys
- **Heavy buying right now.** 3+ SOL bought in the last 5 seconds: 81% of its buys vs 10% of skipped coins. 10+ SOL: 51% vs 4%.
- **Very young coins.** Under 10 seconds old: 74% vs 21%. Under 5 seconds: 52% vs 9% (median age at purchase 4 s, vs 22 s for skipped coins).
- **Curve already moving.** Curve at 15% or more: 82% vs 19%. Market cap above 39 SOL: 76% vs 20%.
- **Never mayhem mode.** 0% of its buys vs 26% of skipped coins.
- **Links to a specific tweet.** 86% vs 45%. No Twitter link: 5% vs 41%. Profile link: 7% vs 13%. Community links are rare either way (0.4% vs 0.5%).
- **Creator buys big at launch.** Dev buy of 3 SOL or more: 61% vs 21%. Under 0.7 SOL: 7% vs 54%.
- **Snipers in the launch block.** 1 or more: 89% vs 40%. Buys in the first second: 5 or more in 56% vs 18%.
- **Third-party launch tool.** j7tracker: 54% vs 18%. pump.fun's own site (ipfs.io): 16% vs 61%.
- **Serial creators it keeps returning to.**
  - Creator had 10+ earlier coins reach 5x: 64% vs 25%.
  - It had bought this creator's coins before: 69% vs 20%.
  - One j7tracker creator, 8YcbyX92…xd7SJ, accounts for 15% of its buys vs 0.2% of skipped coins; it bought 90% of that creator's coins it was shown.
  - Coins linking to tweets by Trencherbill77: 5% vs 0.1%, of which it bought 80%.
- **Priced in another token** (a small effect): 18% vs 10%. Pump-token and SPCX pairs are bought about 20–24% of the time.
- **Bots waiting on it.** 1 or more failed transactions: 88% vs 45%.

### Who it copies
It doesn't copy a list; it reacts to any big buy.
- **Follow rates are flat.** It followed only 0.06% of all 30.5M big buys (0.5 SOL or more), and the rate barely changes with size: 0.05% for 0.5–1 SOL up to 0.07% for 1–2 SOL. The 17,355 follows are spread over 9,008 wallets.
- **A few wallets have high lift, but the counts are small:**

| Wallet | Times followed | Out of big buys | Follow rate | Lift |
|---|---|---|---|---|
| 8cmGffUSgwt4…E1aU | 49 | 467 | 10.5% | 185 |
| 4cTuSjRoxbqd…bZhr | 78 | 3,953 | 2.0% | 35 |
| GpWzQoGQRY5L…u18g | 77 | 4,927 | 1.6% | 27 |
| 8VY2NwpCAgee…oDrK | 47 | 1,897 | 2.5% | 44 |

  None of these is a known wallet. Together they explain only a few percent of its buys.
- **Its history with the previous buyer doesn't help.** "Has followed this wallet before" shows up in 33% of its buys vs 31% of skipped coins.
- **Same-block buys look like a busy launch, not copying.** 19% of its buys have another buy ahead of them in the same block (vs 4% of skipped coins), but on average about 377 places behind. That fits a crowded launch block.
- **It does land just after a big buy.** A buy of 1.2+ SOL in the 2 seconds before: 41% vs 4%. That is momentum, not leader-following.

### When it buys
- **Launch snipe (about three-quarters of buys).** In the first 1–9 seconds of a tweet-linked launch, while 5–25 SOL is coming in over 5 seconds and the curve is at 20–55%. Among coins already this hot, under 4 seconds old gets bought 59% of the time; 10–30 seconds old only 13–29%.
- **Late runner (about 5% of buys).** A coin over 60 seconds old, curve at 50% or more, with 3+ SOL in the last 5 seconds. It buys 70% of such coins.
- **Quiet coins are out.** Last trade more than 3 seconds ago: 5% of its buys vs 55% of skipped coins.

### What it avoids
- Mayhem-mode coins: never bought.
- Coins with no Twitter link.
- Plain pump.fun-site launches with a small dev buy (under 0.7 SOL) and no snipers.
- Coins 10–60 seconds old that have gone quiet.
- USDC-priced coins: 0.75% vs 2.75%.

### Traits that don't matter
Name and ticker length, metas, same-ticker trends, vamps (similar_launches shows it buys copies and originals alike, e.g. "MemeFactory", "Heroic Elephants"), telegram, website, description, hour and weekday, and its own buying rhythm.

### The playbook
| Sign | Points | Share of its buys | Share of skipped |
|---|---|---|---|
| 3+ SOL bought in the last 5 s | 2 | 81% | 10% |
| 10+ SOL bought in the last 5 s | +1 | 51% | 4% |
| Curve at 15% or more | 1 | 82% | 19% |
| Under 10 s old | 1 | 74% | 21% |
| Under 5 s old | +1 | 52% | 9% |
| Twitter link is a specific tweet | 1 | 86% | 45% |
| Not mayhem mode | 1 | 100% | 74% |
| Creator bought 1+ SOL at launch | 1 | 88% | 37% |
| Creator had 10+ earlier coins reach 5x | 1 | 64% | 25% |
| Late runner: 60+ s old, curve 50%+, 3+ SOL in the last 5 s | 2 | 5% | 0.2% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more (out of 12). One pick per moment takes the top-scoring coin at a score of 1 or more; ties go to more buys in the last 5 seconds (`tape_buys_5s`).
- **Validation, each coin alone:** precision 0.58, recall 0.71, F1 0.636. The simple learner's checklist scored 0.631.
- **Validation, one pick per moment:** precision 0.73, recall 0.74, F1 0.739. The simple learner's checklist scored 0.725.
- **Submitted:** this is the final playbook, the best of 14 tested on validation. Its held-out score isn't shown to me, so I can't report it.
- **No same-block signs:** none of the signs depends on trades in the same block.

### Left unexplained and caveats
- **The biggest gap is choosing among several hot coins.** When two or three hot tweet-coins launch at the same moment, the playbook picks a skipped one about 29% of the time. Its wrong picks are slightly older (median 5–6 s vs 4 s) and from creators it has bought less often. Signs for creators it buys repeatedly, known wallets, and a tighter age cutoff all helped on the rows I explored but not on validation.
- **XGBoost does better** (picks the bought coin 76–78% of the time vs the playbook's 71%), so finer timing and size effects are left out.
- **"Young" partly reflects how the data was built:** skipped coins tend to be older.
- **The favourite creator and tweet authors may not last.** 8Ycby… and Trencherbill77 are strong now, but that may not hold next week, so I left them out of the playbook.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_5s (2 points) | 3+ SOL bought in last 5 s | 0.472 | 0.7978 | 5.1774 | 0.448 | 0.8023 |
| very_hot_5s (1 point) | 10+ SOL bought in last 5 s | 0.5713 | 0.4621 | 6.267 | 0.5558 | 0.5119 |
| curve_15 (1 point) | curve >= 15% | 0.3296 | 0.8357 | 3.6157 | 0.3107 | 0.8222 |
| age10 (1 point) | under 10 s old | 0.2681 | 0.7417 | 2.9406 | 0.2663 | 0.7378 |
| age5 (1 point) | under 5 s old | 0.3682 | 0.515 | 4.0386 | 0.3628 | 0.5085 |
| tweet (1 point) | tweet link | 0.1782 | 0.7615 | 1.9544 | 0.1662 | 0.8458 |
| not_mayhem (1 point) | not mayhem | 0.1195 | 1.0 | 1.3111 | 0.1198 | 0.9998 |
| dev_buy (1 point) | dev bought 1+ SOL | 0.2083 | 0.8009 | 2.2855 | 0.1928 | 0.8761 |
| creator_hits (1 point) | creator had 10+ earlier coins reach 5x | 0.1932 | 0.5671 | 2.1196 | 0.2047 | 0.6336 |
| old_runner (2 points) | 60s+ old, 3+ SOL in last 5s, curve 50%+ | 0.8197 | 0.079 | 8.9918 | 0.7135 | 0.049 |
| **a score of 7 or more** | | **0.5828** | **0.7085** | 6.3938 | 0.5344 | 0.7372 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_buys_5s | **0.7149** | **0.7291** | 7.843 | 0.7028 | 0.7147 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2915**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Feature `age_bucket`: 

```python
def feature(row):
    a=row.get('coin_age_s')
    if a is None: return None
    for t in (2,4,6,8,10,15,20,30,60):
        if a<t: return 'lt%d'%t
    return 'ge60'
```

Feature `sol5_bucket`: 

```python
def feature(row):
    a=row.get('tape_sol_in_5s')
    if a is None: return None
    for t in (0.01,1,3,5,10,20,50):
        if a<t: return 'lt%g'%t
    return 'ge50'
```

Feature `curve_bucket`: 

```python
def feature(row):
    a=row.get('tape_curve_progress')
    if a is None: return None
    for t in (0.05,0.1,0.15,0.25,0.4,0.6,0.8):
        if a<t: return 'lt%g'%t
    return 'ge0.8'
```

Feature `host_group`: 

```python
def feature(row):
    h=row.get('coin_launch_host')
    if h=='ipfs.io': return 'pumpfun'
    if h=='metadata.j7tracker.io': return 'j7'
    if h in (None,''): return 'empty'
    if h in ('storage.googleapis.com',): return 'google'
    return 'other3p'
```

Feature `neg_age`: 

```python
def feature(row):
    a=row.get('coin_age_s')
    return None if a is None else -a
```

Feature `profile_n`: 

```python
def feature(row):
    n=0
    if row.get('info_twitter_kind')=='tweet': n+=1
    if row.get('coin_launch_host') not in ('ipfs.io',None,'','storage.googleapis.com'): n+=1
    if (row.get('launch_dev_buy_sol') or 0)>=1: n+=1
    if (row.get('creator_coins_bought_before') or 0)>=1: n+=1
    if (row.get('launch_snipers') or 0)>=1: n+=1
    return n
```

Feature `hot_young`: 

```python
def feature(row):
    a=row.get('coin_age_s'); s=row.get('tape_sol_in_5s') or 0
    return a is not None and a<10 and s>=3
```

Feature `fav_creator`: 

```python
def feature(row):
    return row.get('coin_creator')=='8YcbyX92UHTU23HZv3ccP9o13qibErQkKaUjoxqxd7SJ'
```

Feature `ccb_bucket`: 

```python
def feature(row):
    v=row.get('creator_coins_bought_before')
    if v is None: return 'none'
    for t in (1,3,10,30,100,300):
        if v<t: return 'lt%d'%t
    return 'ge300'
```

Rule `hot_5s`: 3+ SOL bought in last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=3
```

Rule `very_hot_5s`: 10+ SOL bought in last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=10
```

Rule `curve_15`: curve >= 15%

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.15
```

Rule `age10`: under 10 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<10
```

Rule `age5`: under 5 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<5
```

Rule `tweet`: tweet link

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `not_mayhem`: not mayhem

```python
def rule(row):
    return str(row.get('coin_mayhem'))!='True'
```

Rule `dev_buy`: dev bought 1+ SOL

```python
def rule(row):
    v=row.get('launch_dev_buy_sol')
    return v is not None and v>=1
```

Rule `creator_hits`: creator had 10+ earlier coins reach 5x

```python
def rule(row):
    v=row.get('creator_prior_hit_5x')
    return v is not None and v>=10
```

Rule `old_runner`: 60s+ old, 3+ SOL in last 5s, curve 50%+

```python
def rule(row):
    a=row.get('coin_age_s') or 0
    return a>=60 and (row.get('tape_sol_in_5s') or 0)>=3 and (row.get('tape_curve_progress') or 0)>=0.5
```

