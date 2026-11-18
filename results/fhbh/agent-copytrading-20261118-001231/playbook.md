# Playbook: fhbh

Made by: agent, without copytrading columns. 25 turns, $1.01.

## What the agent found

### In one sentence
Wallet fhbh is a fast bot. It buys pump.fun coins priced in another token instead of SOL, in the first few seconds after launch, usually ones with a link to a tweet. It buys in the same block or the next one after a burst of buying, which is reacting to any big buy rather than following a fixed list of wallets. It never buys mayhem-mode coins.

### The coins it buys
These numbers come from 3,892 buys and 38,363 skipped coins in the rows I explored.
- **Priced in another token, not SOL:** 95% of its buys vs 15% of skipped coins. Of all coins priced in another token, it bought 39–51% depending on the token (pumpCmXq… 25% of its buys, SPCXxcq… 16%, plus a long tail). Coins priced in USDC (EPjFWdd…) were never bought (0 buys in 546 rows).
- **Twitter link to a specific tweet:** 85% vs 38%. No link: 8% vs 44%. A link to a profile: 7% vs 18%. When the tweet's author is one it has bought from before, that author link shows on 48% of its buys vs 16% of skipped coins.
- **Third-party launch tool:** 72% vs 28%. By tool:
  - metadata.j7tracker.io: 43% vs 16%
  - meta.uxento.io: 9% vs 4%
  - m.rapidlaunch.io: 6% vs 1%
  - md.sdfgsdfsdf.uk: 4% vs 1%
  - pump.fun's own ipfs.io: 26% vs 65%

  Among coins priced in another token the gap shrinks to 73% vs 60%, so this mostly overlaps with the pricing.
- **Repeat creators with a record:** it had already bought this creator's coins on 64% of its buys vs 16% of skipped coins. The creator had 117+ earlier coins that reached 2× on 50% vs 17%. The creator's own buy at launch was 2 SOL or more on 67% vs 21%.
- **Heavy launch:**
  - 7.4+ SOL bought in the first 5 seconds: 60% vs 21%.
  - 2–3 snipers in the launch block: 27% vs 8%.
  - No snipers at all: 27% vs 62%.
- **No description:** 76% vs 52%. This is weak.

### Who it copies
- **How close behind:** it reacts to buys, it doesn't copy named wallets. Of the 0.5+ SOL buys it followed, 71% were in the same block and the rest about one slot later. On average it lands about 190 places behind in that block.
- **What matters is where the buy happens, not who makes it:**
  - Big buys on a curve priced in another token: follow rate 2.6% (lift 14).
  - Big buys on a curve priced in SOL: 0.02%.
  - Big buys on PumpSwap: about 0%.
- **Size barely matters:** 0.16% for 0.5–1 SOL, 0.23% for 1–2 SOL, 0.10% for 5+ SOL.
- **No fixed list:** it followed 7,982 different wallets at least once. The top ones have only modest follow rates:

| Wallet | Name | Big buys | Times followed | Follow rate | Lift |
|---|---|---|---|---|---|
| 9qz7cWBq… | 9qz7 | 10,238 | 197 | 1.9% | 11 |
| CyaE1Vxv… | cented | 1,403 | 68 | 4.9% | 27 (96% same block) |
| ardinRsN… | truno | 849 | 53 | 6.2% | 35 |
| 4vw54Bm… | decu | 933 | 51 | 5.5% | 30 |
| BuekUk3Y… | (unnamed) | 1,677 | 65 | 3.9% | 22 |

Those higher lifts are best explained by these wallets trading the same token-priced launches it trades. The data had no per-row columns for the buy just before it (lead_*), so the playbook's "buying right now" sign uses the trade tape instead.

### When it buys
- **Trade in the same second:** 95% of its buys vs 17% of skipped coins.
- **Fresh buying:** 2+ SOL bought in the last 5 seconds on 82% vs 11%. The median of its buys is 7 SOL vs 0.
- **Very young coins:** 68% are under 10 seconds old. Median age is 3 seconds vs 21 for skipped coins. 26% are bought in the launch second itself.
- **Curve progress and market cap:** median curve progress is 31% vs 2% for skipped coins, and 70% of its buys are above 37 SOL market cap vs 20% of skipped coins. It enters after a heavy launch has already pushed the curve up.

### What it avoids
- Mayhem-mode coins: 0% of its buys vs 30% of skipped coins.
- Coins priced in SOL: 5% of its buys.
- Quiet coins: 0.1% of its buys had no buys in the last 5 seconds, vs 58% of skipped coins.
- Coins already being sold into: the coins it skips but the playbook wrongly picks have a median of 4–5 sells in the last 30 seconds, against 1 for the coins it buys.

### Traits that don't matter
Name and ticker length, name themes, metas (meta_similar), vamps (vamp_rising_similar), same-ticker trends, telegram link, website and cashback/create kind made no meaningful difference. Samples of similar names showed no theme it chases, and it buys both originals and copies.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Priced in another token, not SOL | 3 | 95% | 15% |
| A trade within the last second | 3 | 95% | 17% |
| Launched in this very second (age 0 s) | 2 | 26% | 0% |
| Launched 3 seconds ago or less | 1 | 51% | 7% |
| Twitter link is a specific tweet | 1 | 85% | 38% |
| 2+ SOL bought in the last 5 seconds | 1 | 82% | 11% |

- **Each coin alone:** a coin counts as a buy at a score of 7 or more, out of 11.
- **One pick per moment:** take the top-scoring coin if it scores 1 or more. Ties go to the higher SOL bought in the last 5 seconds.
- **Validation:** each coin alone, precision 0.87, recall 0.89, F1 0.879. One pick per moment, precision 0.967, recall 0.970, F1 0.969. The simple learner's checklist scored 0.745 and 0.878 on validation.
- **Submitted:** this is the final playbook, scored once on held-out time.
- **Same-block dependence:** "a trade within the last second" and the 5-second buying sign rest on trades that often land in the same block, just before its buy. That is copy-bot timing, and a person couldn't act on them in time.

### Left unexplained and caveats
- **The "launch second" sign may be partly an artifact.** No skipped coin is ever 0 seconds old, so this sign may come from how the skipped coins were sampled rather than from the wallet's choices.
- **SOL-priced buys are mostly missed.** The 5% of buys priced in SOL look like the others (third-party tool, tweet link, 3+ SOL in the last 5 seconds, market cap above 34 SOL), but they are too rare to separate from the 21,600 SOL-priced coins it skipped.
- **Remaining wrong picks are older coins.** When the playbook picks the wrong coin, it is usually one 8–9 seconds old with active selling. Adding a "few sells" sign or a "near the high" sign didn't help on validation.
- **Leader data is limited.** Without the per-row lead_* columns I couldn't build a sign for "it followed this exact wallet before".

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| quote_not_sol (3 points) | priced in another token, not SOL | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| trade_this_second (3 points) | last trade less than 1 s ago | 0.36 | 0.9607 | 3.8924 | 0.3625 | 0.9526 |
| young (1 point) | launched 3 s ago or less | 0.433 | 0.5033 | 4.6814 | 0.4232 | 0.5127 |
| launch_second (2 points) | launched in this very second (age 0 s) | 1.0 | 0.2399 | 10.8115 | 1.0 | 0.2611 |
| tweet_link (1 point) | twitter link to a specific tweet | 0.1783 | 0.8847 | 1.9277 | 0.1842 | 0.852 |
| buying_5s (1 point) | 2+ SOL bought in last 5 s | 0.4219 | 0.8454 | 4.561 | 0.4301 | 0.8152 |
| **a score of 7 or more** | | **0.8602** | **0.9109** | 9.2997 | 0.8796 | 0.8905 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.9574** | **0.9574** | 10.3507 | 0.9635 | 0.9648 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0891**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9966, picks the bought coin 0.9716 of the time.

## Exact rules

Feature `quote_not_sol`: 

```python
def feature(row):
    q = row.get('coin_quote')
    return q is not None and q != 'SOL'
```

Feature `third_party_host`: 

```python
def feature(row):
    h = row.get('coin_launch_host')
    return h not in (None, '', 'ipfs.io', 'pump.mypinata.cloud', 'storage.googleapis.com')
```

Feature `neg_age`: 

```python
def feature(row):
    v = row.get('coin_age_s')
    return -v if v is not None else -9999
```

Rule `quote_not_sol`: priced in another token, not SOL

```python
def rule(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Rule `trade_this_second`: last trade less than 1 s ago

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<1
```

Rule `young`: launched 3 s ago or less

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<=3
```

Rule `launch_second`: launched in this very second (age 0 s)

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<1
```

Rule `tweet_link`: twitter link to a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `buying_5s`: 2+ SOL bought in last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=2
```

