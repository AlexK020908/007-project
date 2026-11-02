# Playbook: 3pwx

Made by: agent, without offchain columns. 17 turns, $0.70.

## What the agent found

### In one sentence
Wallet 3pwx is a copy bot. About a third of its buys land in the same block, right behind six fixed wallets. The rest go to non-mayhem coins made with third-party launch tools or by creators it already trusts, bought once 25+ wallets have traded and the market cap sits between 30 and 60 SOL.

### The coins it buys
- **Never mayhem mode:** 0% of its buys vs 32% of skipped coins.
- **Third-party launch tool, not pump.fun's own site.** ipfs.io (pump.fun) is only 20% of buys vs 69% of skipped. J7 Tracker is 31% vs 13%, Uxento 17% vs 5%, storage.googleapis.com 14% vs 0.9% (62% of those coins get bought), RapidLaunch 5.5% vs 1.9%.
- **Creators it already knows.** It had bought this creator's coins before in 62% of buys vs 11% of skipped. Two creators get bought almost every time, 299 of their 304 coins (98%):
  - 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa
  - 4nGMqSdi221Umc8dwBDp8BPnwkwUNg7cPvHDYAnpikwC
- **Creators whose earlier coins took off:** 24+ earlier coins reached 5x in 39% of buys vs 15% of skipped.
- **Busy launches:**
  - 7+ buyers in the first 5 s: 72% vs 20%.
  - 10+ SOL in the first 5 s: 71% vs 20%.
  - Creator's own buy of 3+ SOL: 66% vs 21%.
  - At least one sniper: 88% vs 38%.
- **Lots of bot interest:** 8+ wallets with failed transactions waiting on the coin, 66% vs 11%.
- **A known wallet already in:** 17% vs 2%.
- **Cashback turned on:** 23% vs 9%.
- **Price:** never priced in USDC (0% vs 2.7%). Otherwise it buys SOL-priced coins at the same rate as other quote tokens (90% vs 90%).
- **Names:** long names (14+ characters) are slightly favoured, 29% vs 21%. There is no theme or meta. It mildly avoids vamps: 3+ earlier look-alikes that had already taken off in 1.9% of buys vs 8.5% of skipped.

### Who it copies
It copytrades a fixed list of wallets. It does not react to big buys in general: the follow rate for big buys overall is close to 0, and lift is no higher for larger buys (5+ SOL buys have a lift of 0.08).
- **How close behind:**
  - 37% of its buys have another buy in the same block just ahead.
  - 17% land only 1–3 places behind.
  - Behind its main leaders it is 0–0.03 blocks after, with 97–99% in the same block, about 15–22 places back.
- **The six leaders (none have names):**

| Wallet | Times followed | Out of its big buys | Follow rate |
|---|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 301 | 1451 | 21% |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 271 | 1286 | 21% |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 142 | 1275 | 11% |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | 50 | 1349 | 3.7% |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | 35 | 839 | 4.2% |
| 4F6ZbYX2… (also a favourite creator) | 23 | 509 | 4.5% |

- **How much of its buying this is:** one of these six is the last buyer, the biggest buy in the 2 s before, or among the 5 most recent buyers in 33.5% of its buys, and in 0% of skipped coins.
- **Size of the buy it follows:** 37% of its buys follow a buy of 1+ SOL in the 2 s before, vs 2.7% of skipped coins.
- **Caveat:** this signal depends on same-block trades, which only a bot sees in time.

### When it buys
- **Age:** older coins than the skipped ones; 43% of buys are 135–570 s old vs 23% of skipped.
- **Activity so far:**
  - 27+ traders: 83% vs 19%.
  - 20+ SOL in: 82% vs 19%.
  - 8+ holders: 84% vs 18%.
- **Still trading:** last trade 1 s ago or less in 67% of buys vs 26%.
- **Market cap 30–60 SOL** (curve roughly 5–40%). Within tool-launched coins with traction, 30.9–59 SOL is 74% of buys vs 38% of skipped.
- **After a dip:** it often buys after a pullback (a fall of more than 62% from the top: 36% vs 20%).

### What it avoids
- Mayhem coins and USDC-priced coins.
- pump.fun-site launches with no snipers.
- Dead or quiet coins: 3 traders or fewer is 1.7% of buys vs 38% of skipped.
- Coins already above about 60 SOL market cap.
- Heavily vamped names.

### Traits that don't matter
Ticker length, hour of day, create kind (v1/v2), and meta size (similar names in the last hour or 6 h) make little difference. There are no socials columns (Twitter, website, telegram, description) in this data, so I couldn't test them.

### The playbook
Final scores on the training part: the five rules together have 70.8% precision and 71.8% recall, with 28% of buys unexplained.

1. **Copy a leader** (bot only, relies on same-block trades): one of the six leaders above made the last or biggest buy in the 2 s before, or is among the 5 most recent buyers. Precision 100%, recall 33.5%.
2. **Favourite creator:** the coin was launched by 4F6Z… or 4nGM…. Precision 98%, recall 17%.
3. **Tool launch with traction:** made with a third-party tool or storage.googleapis.com, not mayhem, 25+ traders, 8+ waiting wallets, market cap 30–60 SOL. Precision 65%, recall 40%.
4. **Repeat creator:** it has bought this creator's coins 3+ times before, 25+ traders, market cap 30–60 SOL. Precision 68%, recall 30%.
5. **Known wallet in:** a known wallet has bought, 25+ traders, market cap 30–60 SOL. Precision 68%, recall 12%.

### Left unexplained and caveats
- **Unexplained buys:** about 28% of buys fit no rule. They are mostly pump.fun-site coins bought right behind 1 SOL buys from other wallets it rarely follows. It may react loosely to those, but no single wallet stands out.
- **The 100% for the copy rule is probably too high.** Coins the leaders bought but this wallet skipped seldom show up in the skipped sample, so expect lower precision on new data.
- **Lists need refreshing.** The leader and creator lists are fixed addresses, and "creator bought before" is counted within the collected window. Both hold only as long as those wallets stay active.
- **Age bias:** skipped coins skew younger and emptier, so part of the traction signal is simply "older and active".

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| copy_leader | one of 6 leaders bought just before (same block mostly) | 1.0 | 0.2731 | 10.9925 | 1.0 | 0.3349 |
| fav_creator | coin by creator 4F6Z or 4nGM | 0.973 | 0.2149 | 10.6954 | 0.9836 | 0.1729 |
| tool_traction | third-party/google host, 25+ traders, 8+ waiting wallets, mcap 30-60 | 0.6176 | 0.3134 | 6.7895 | 0.6508 | 0.3956 |
| repeat_creator | creator bought 3+ times before, 25+ traders, mcap 30-60 | 0.5865 | 0.2731 | 6.4475 | 0.6815 | 0.3019 |
| known_traction | known wallet in, 25+ traders, mcap 30-60 | 0.6019 | 0.097 | 6.6159 | 0.6765 | 0.1197 |
| **any rule** | | **0.6825** | **0.6642** | 7.5026 | 0.7079 | 0.7178 |

Buys no rule explains (held-out): **0.3358**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.969, picks the bought coin 0.8299 of the time.

## Exact rules

Feature `leader_recent`: one of the 6 top leaders among the 5 most recent buyers in last 30s

```python
L=["ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa"]
def feature(row):
    s=row.get("who_buyers_30s") or ""
    w=s.split("|")[:5]
    return any(x in L for x in w)
```

Feature `leader_prev_or_big`: last buy or biggest buy in 2s before is from one of the 6 leaders

```python
L=["ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP","H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM","Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH","DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK","3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX","4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa"]
def feature(row):
    return (row.get("lead_prev_wallet") in L) or (row.get("lead_big_wallet") in L)
```

Feature `host_group`: 

```python
def feature(row):
    h=row.get("coin_launch_host") or ""
    if h=="ipfs.io": return "pump"
    if h=="storage.googleapis.com": return "google"
    if h in ("metadata.j7tracker.io","meta.uxento.io","m.rapidlaunch.io","pump.mypinata.cloud","ipfs2.extraction.live","md.sdfgsdfsdf.uk","usepaid.app"): return "tool"
    if h=="": return "none"
    return "other"
```

Feature `creator_top`: 

```python
def feature(row):
    return (row.get('coin_creator') or '')[:8]
```

Feature `fav_creator`: 

```python
def feature(row):
    return row.get('coin_creator') in ("4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa","4nGMqSdi221Umc8dwBDp8BPnwkwUNg7cPvHDYAnpikwC")
```

Rule `copy_leader`: one of 6 leaders bought just before (same block mostly)

```python
def rule(row): return bool(row.get('leader_prev_or_big')) or bool(row.get('leader_recent'))
```

Rule `fav_creator`: coin by creator 4F6Z or 4nGM

```python
def rule(row): return bool(row.get('fav_creator'))
```

Rule `tool_traction`: third-party/google host, 25+ traders, 8+ waiting wallets, mcap 30-60

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return row.get('host_group') in ('tool','google') and not row.get('coin_mayhem') and (row.get('tape_traders') or 0)>=25 and (row.get('waiters_failed_wallets') or 0)>=8 and 30<=m<=60
```

Rule `repeat_creator`: creator bought 3+ times before, 25+ traders, mcap 30-60

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return (row.get('creator_coins_bought_before') or 0)>=3 and (row.get('tape_traders') or 0)>=25 and not row.get('coin_mayhem') and 30<=m<=60
```

Rule `known_traction`: known wallet in, 25+ traders, mcap 30-60

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return (row.get('who_known_buyers') or 0)>=1 and (row.get('tape_traders') or 0)>=25 and not row.get('coin_mayhem') and 30<=m<=60
```

