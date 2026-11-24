# Playbook: 9qz7

Made by: no-starter. 17 turns, $0.77.

## What the agent found

### In one sentence
Wallet 9qz7 is a copy and sniper bot. It buys a pump.fun coin within 0–2 blocks of a big buy (0.5 SOL or more), usually in the same block. Most of the time that big buy is either the creator's own launch buy or a buy by a wallet it has followed before, so 51% of its buys happen in the coin's launch block.

### The coins it buys
These numbers come from 27,800 rows: 2,622 buys and 25,178 skipped coins.
- **A buy of 0.5 SOL or more just landed (within 2 blocks):** 91% of its buys vs 2% of skipped coins. The biggest buy in the 2 seconds before was 1 SOL or more in 82% of buys vs 3% of skipped coins. For bought coins the median biggest recent buy is 2.6 SOL; for skipped coins it is 0.1 SOL.
- **Very young:** 69% of buys came when the coin was at most 10 blocks old, vs 5% of skipped coins. 51% were in the launch block itself. Skipped coins are never 0 blocks old because of how they were sampled, so the launch-block share partly reflects the sampling.
- **Not mayhem mode:** 99.85% of buys vs 66% of skipped coins. It almost never buys mayhem coins.
- **The big buy before it was the creator's own launch buy:** 53% of buys vs 23% of skipped coins. Dev buys are large: 61% of bought coins had a dev buy of 2 SOL or more, vs 21% of skipped coins.
- **Creators it has bought from before:** 60% of buys vs 15% of skipped coins. Creators with a history of hits also show up more: earlier coins that reached 5x for 38% of buys vs 16% of skipped coins (counting creators with 41 or more such coins). This adds nothing once the lead-buy signs are in the checklist.
- **Launch tool:** third-party tools are over-represented. metadata.j7tracker.io is 39% of buys vs 17% of skipped coins, and meta.uxento.io 14% vs 4%. pump.fun's own ipfs.io is 29% vs 64%.
- **Twitter link to a specific tweet:** 77% of buys vs 40% of skipped coins. No Twitter link: 9% vs 46%.
- **Snipers at launch:** at least one sniper in 75% of buys vs 34% of skipped coins.
- **Priced in another token:** 25% of buys vs 16% of skipped coins (for example pumpCm… 6.5% vs 2.9%). It avoids the USDC-priced ones (0.15% vs 1.9%).

Launch tool, tweet link and known creators come along with the copy pattern: adding any of them to the checklist lowered validation.

### Who it copies
It copytrades, and the timing is that of a bot.
- **How close behind:** 99.9% of its buys come within 2 blocks of another wallet's buy. 81% are in the same block, between 1 and about 1,500 places behind. The spread is fairly even: 25% are 1–38 places behind, 23% are 38–97, 20% are 97–220 and 13% are further back.
- **What size:** the buy just before it was 0.49 SOL or more for 89% of its buys.
- **It favours a list, but a long one:**
  - Across all 2.47M big buys (0.5 SOL or more) on pump.fun, the follow rate is 0.32%. It rises a little with size, from 0.16% for 0.5–1 SOL to 0.61% for 5 SOL or more. It is near zero for coins already trading on PumpSwap (0.01%).
  - A set of wallets is followed 25–150× more often than that:
    - 5keZDfGz… 34 of 72 big buys followed (47%)
    - 8WGf6wQq… 34 of 75 (45%)
    - 62qEWURT… 40 of 90 (44%)
    - 6ejT3iUN… 44 of 101 (44%)
    - 9gnJFS3L… 35 of 84 (42%)
    - 6F1kzJ3U… 34 of 92 (37%)
    - 2MJQCrvZ… 47 of 186 (25%)
    - HrDLkiLC… 42 of 171 (25%)
    - CgaA9a1J… 37 of 223 (17%)
    - decu (4vw54Bm…) 48 of 317 (15%)
    - 3h65MmPZ… 49 of 348 (14%)
    - VJSDW6S7… 54 of 417 (13%)
    - cented (CyaE1Vx…) 46 of 568 (8%)
  - In all it followed 2,375 different wallets at least once. Many of the top "leaders" are coin creators, and the bot rides their own launch buys.
  - For 78% of its buys, the wallet it bought behind is one it had followed before in training time. That is true of only 1.4% of the big buys behind skipped coins.

### When it buys
- **Coin age:** median 0 blocks; 75% of buys come within 8 seconds of launch.
- **Recent buying:** it needs fresh buying. 99.96% of buys had at least one buy in the last 5 seconds, vs 48% of skipped coins.
- **Market cap and curve:** at the moment it buys, market cap is above about 38 SOL for 62% of buys vs 21% of skipped coins, and the curve is past 13% for 74% vs 20%. This follows from buying right behind big buys rather than from choosing a price level.

### What it avoids
- Mayhem-mode coins: 0.15% of buys.
- Coins that are already quiet, with nothing bought in the last 2 blocks.
- Coins where the recent buys were small (under 0.5 SOL).
- Coins already trading on PumpSwap.
- USDC-priced coins.

### Traits that don't matter
These made little or no difference:
- name and ticker length, style and themes
- metas and same-ticker trends (slightly fewer copies for buys)
- vamps (`vamp_rising_similar` is 0 for 71% of buys vs 63% of skipped coins)
- telegram, website and description
- known wallets (KOLs) already in (90% of buys had none)
- failed transactions from waiting bots
- hour of day
- how many coins the creator launched in the last 24h

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Someone bought within the last 2 blocks | 2 | 99.9% | 14% |
| A buy landed in the same block just ahead (same-block, bot-only) | 2 | 81% | 3.6% |
| A buy of 0.5 SOL or more within the last 2 blocks | 2 | 91% | 2.0% |
| 2 SOL or more bought in the same block just ahead (same-block) | 1 | 62% | 0.15% |
| The biggest buyer is a wallet it followed at least once before, or the last buyer one it followed 3+ times | 3 | 78% | 1.4% |
| Coin at most 10 blocks old | 1 | 69% | 4.8% |
| Bought in the launch block | 1 | 51% | 0% |
| The big buy just before was the creator's own | 1 | 53% | 23% |
| Not mayhem mode | 1 | 99.9% | 66% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 8 or more (out of 14). In one pick per moment, it takes the top-scoring coin if that score is 3 or more; ties go to the larger `lead_big_sol`.
- **Validation:** judged alone, precision 0.957, recall 0.957, F1 0.957. One pick per moment: F1 0.994. On the rows I explored the F1s were 0.952 and 0.984.
- **Status:** this is the submitted playbook. Its held-out score isn't shown to me.

### Left unexplained and caveats
- **A person couldn't follow this playbook as written.** It depends on same-block information that only a bot sees in time: three signs read the block it buys in or the buy just before it.
- **The followed-wallet counts may not carry forward.** They were counted over training time only, so new leaders that appear later won't count. That would weaken the 3-point sign over time.
- **The launch-block sign partly reflects sampling.** Skipped coins are never 0 blocks old, so part of what that sign rewards is the way skipped coins were sampled.
- **Misses:** about 9% of buys had no buy of 0.5 SOL or more just before. These are mostly launch-block snipes behind a small dev buy (0.001–0.4 SOL), and I found no profile trait that picks them out.
- **Lookalike coins:** most remaining wrong picks were coins with a 0.5–1 SOL buy one block earlier from a wallet it never followed.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| buy_last_2_blocks (2 points) | someone bought the coin within the last 2 blocks | 0.4243 | 0.9987 | 4.4937 | 0.4261 | 0.999 |
| same_block_buy (2 points) | a buy landed in the same block just ahead of it | 0.6957 | 0.8051 | 7.3675 | 0.7072 | 0.8134 |
| big_buy_half_sol (2 points) | a buy of 0.5+ SOL within the last 2 blocks | 0.8054 | 0.9288 | 8.5288 | 0.8281 | 0.9119 |
| same_block_2sol (1 point) | 2+ SOL bought in the same block just ahead of it | 0.9554 | 0.6331 | 10.1175 | 0.9769 | 0.6163 |
| followed_wallet (3 points) | the biggest or last buyer is a wallet it followed before | 0.8438 | 0.7769 | 8.9358 | 0.8541 | 0.7797 |
| very_young (1 point) | coin is at most 10 blocks old | 0.5941 | 0.6452 | 6.2911 | 0.6048 | 0.6837 |
| launch_block (1 point) | bought in the coin's launch block | 1.0 | 0.4812 | 10.5901 | 1.0 | 0.5078 |
| dev_is_leader (1 point) | the big buy just before is the creator's own launch buy | 0.1854 | 0.4892 | 1.9637 | 0.1931 | 0.5279 |
| not_mayhem (1 point) | not mayhem mode | 0.1332 | 1.0 | 1.4102 | 0.136 | 0.9984 |
| **a score of 8 or more** | | **0.9428** | **0.9301** | 9.9841 | 0.9614 | 0.9436 |
| **one pick per moment** | the top score of the moment, if 3 or more, ties to the higher lead_big_sol | **0.9798** | **0.9798** | 10.3765 | 0.9861 | 0.9854 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0699**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Feature `lead_is_creator`: 

```python
def feature(row):
    w = row.get('lead_big_wallet') or row.get('lead_prev_wallet')
    return bool(w) and w == row.get('coin_creator')
```

Feature `recent_buy_2slots`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    return s is not None and s <= 2
```

Feature `big_lead_1sol`: 

```python
def feature(row):
    s = row.get('lead_big_sol')
    return s is not None and s >= 1
```

Rule `buy_last_2_blocks`: someone bought the coin within the last 2 blocks

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=2
```

Rule `same_block_buy`: a buy landed in the same block just ahead of it

```python
def rule(row):
    return (row.get('lead_same_block_buys') or 0)>=1
```

Rule `big_buy_half_sol`: a buy of 0.5+ SOL within the last 2 blocks

```python
def rule(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return s is not None and s>=0.5 and b is not None and b<=2
```

Rule `same_block_2sol`: 2+ SOL bought in the same block just ahead of it

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=2
```

Rule `followed_wallet`: the biggest or last buyer is a wallet it followed before

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0)>=1 or (row.get('lead_prev_wallet_followed') or 0)>=3
```

Rule `very_young`: coin is at most 10 blocks old

```python
def rule(row):
    a=row.get('coin_age_slots')
    return a is not None and a<=10
```

Rule `launch_block`: bought in the coin's launch block

```python
def rule(row):
    return row.get('coin_age_slots')==0
```

Rule `dev_is_leader`: the big buy just before is the creator's own launch buy

```python
def rule(row):
    return bool(row.get('lead_is_creator'))
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

