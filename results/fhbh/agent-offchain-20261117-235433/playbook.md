# Playbook: fhbh

Made by: agent, without offchain columns. 16 turns, $0.68.

## What the agent found

### In one sentence
fhbh is a copy bot that buys pump.fun coins priced in a token other than SOL, landing in the same block as (or one block after) a buy of about 1–1.5 SOL. It reacts to big buys in that market in general rather than following a short list of wallets.

### The coins it buys
- **Priced in a token other than SOL** (the strongest trait): 95% of its buys vs 15% of skipped coins. The quote tokens include pumpCmXq… (25% of buys vs 3.4% of skipped), SPCXxc… (16% vs 2.3%) and several Xs…/other tokens. Coins priced in SOL make up only 4.9% of its buys vs 85% of skipped coins, and only 0.6% of SOL-priced coins get bought.
- **Never mayhem mode:** 0% of buys vs 30% of skipped coins.
- **Third-party launch tools:** 72% of buys vs 28% of skipped. That breaks down as j7tracker 43% vs 16%, uxento 9% vs 3.6%, rapidlaunch 6.4% vs 0.9%, sdfgsdfsdf 3.6% vs 0.8%; pump.fun's own ipfs.io is 26% vs 65%. Among coins not priced in SOL this mostly fades (j7tracker 43% vs 41%), so the launch tool mostly comes along with the quote token.
- **Launch that drew snipers and a big creator buy:** 2+ snipers in 73% of buys vs 38% of skipped; creator buy of 2+ SOL in 67% vs 21%. Among non-SOL coins, top 10 holders own over 23% in 49% of buys vs 10% of skipped.
- **Creator with a track record:** among non-SOL coins, creators whose earlier coins reached 5× more than 85 times are 31% of buys vs 17% of skipped. 64% of buys come from creators it had bought from before (all coins).
- **Further up the curve:** progress of 0.13 or more in 84% of buys vs 19% of skipped; market cap over 37 SOL in 70% vs 20%. Both come mostly from the big buy it rides in on.

### Who it copies
- **It copies.** 98% of its buys land within 4 blocks of the buy before it, against 19% of skipped coins.
  - In 76% of buys another wallet bought in the same block just ahead of it, against 3.6% of skipped coins.
  - The median buy just ahead is 0.98 SOL. The biggest buy in the 2 seconds before has a median of 1.48 SOL.
  - It sits on average about 190 places behind within that block.
  - Because same-block trades can't be seen in time by a person, this is bot behaviour.
- **It reacts to any big buy, not a fixed list.**
  - Its follow rate is almost flat by size: 0.16% for 0.5–1 SOL buys, 0.23% for 1–2 SOL, 0.16% for 2–5 SOL, 0.10% for 5+ SOL.
  - What changes the rate is where the buy happens: 2.6% on bonding curves priced in another token (14× the average) vs 0.02% on SOL-priced curves.
  - It followed 7,982 different wallets at least once. The top ones are followed only 2–6% of the time:

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| 9qz7cWBq… | 9qz7 | 197 | 1.9% |
| CyaE1Vxv… | cented | 68 | 4.9% |
| BuekUk3Y… | (unnamed) | 65 | 3.9% |
| ardinRsN… | truno | 53 | 6.2% |
| 4vw54Bm… | decu | 51 | 5.5% |

  - The last buy before it is by a known wallet in only 5% of its buys.
  - When the biggest recent buyer is one it has followed before, that holds for 52% of buys vs 1.2% of skipped coins.

### When it buys
- **Right after a buy:** within 1 block in 95% of buys vs 8.8% of skipped; the last trade was 0 seconds earlier in 95% vs 17%.
- **Very young coins:** 68% of buys are 9 seconds old or less, vs 22% of skipped.
- **Busy tape:** 6+ buys in the last 5 seconds in 48% of buys vs 10% of skipped.
- **Rule for SOL-priced coins:** the few it buys almost always come behind a buy of 0.5+ SOL (98%) in the same block (95%).

### What it avoids
- Coins priced in SOL, unless a 0.5+ SOL buy just landed in the same block.
- Mayhem coins and v1 creates: none bought.
- Quiet coins with no buy in the last 5 seconds: 0.1% of buys vs 58% of skipped.
- Its wrong picks tend to be busy older coins with heavy selling (median 13.5 sells in 30 s vs 1).
- USDC-priced coins (EPjF…): none bought (0% vs 1.4% of skipped).

### Traits that don't matter
No difference among non-SOL coins:
- name or ticker length (e.g. ticker ≤4 characters 42.5% vs 41.8%)
- name metas (meta_similar_1h)
- vamps (none in 70% of buys vs 68% of skipped)
- same-ticker trends
- cashback

The names show no theme. It even buys copies of a name that had already taken off (the RARI copies).

Twitter, website, telegram and description columns weren't available in this data, so socials couldn't be tested.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Coin is priced in a token other than SOL | 3 | 95% | 15% |
| The last buy before it was in the same or the previous block | 2 | 95% | 8.8% |
| 0.5+ SOL was bought in the same block just ahead of it (same-block, bot-only signal) | 2 | 68% | 0.75% |
| The biggest buyer in the last 2 seconds is a wallet it has followed before | 1 | 52% | 1.2% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 5 or more (out of 8). For one pick per moment, the playbook takes the top-scoring coin if it scores at least 1; ties go to more SOL bought in the last 30 seconds.
- **Validation, each coin alone:** precision 0.905, recall 0.962, F1 0.933.
- **Validation, one pick per moment:** precision 0.984, recall 0.984, F1 0.984.
- **Against the simple learner's checklist:** that bar was 0.891 and 0.956 on validation.
- **Submitted:** this checklist was submitted as final.
- **Tested and dropped** because they didn't help validation:
  - a buy in the last 2 seconds
  - 3+ buys in the last 5 seconds
  - a 0.5+ SOL buy within 1 block
  - no sells in 30 seconds
  - age 10 seconds or less
  - 2+ launch snipers
  - top 10 holders owning 20%+
  - counting the last buyer as well as the biggest one in the followed-wallet sign
  - giving that sign 2 points

### Left unexplained and caveats
- **Bot-only signals:** both 2-point signs are same-block or next-block, so a person couldn't trade on them in time.
- **Followed-wallet counts:** "followed before" is counted over training time, so it may hold up less well on new time.
- **Coins it passes over:** the checklist can't say why it skips some non-SOL coins that also have a fresh buy (about 7% of those).
- **Where XGBoost does better:** in about 75% of the 90 moments where the playbook picked wrong, XGBoost found the right coin. It leans on the exact buy size and on selling.
- **Small SOL-priced share:** SOL-priced buys are only 191 rows, so the rule for them is thin.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| non_sol_quote (3 points) | Coin priced in a token other than SOL | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| prev_buy_within_1_block (2 points) | Last buy before it was in the same or previous block | 0.5336 | 0.9552 | 5.7688 | 0.522 | 0.9534 |
| same_block_buys_0p5 (2 points) | 0.5+ SOL bought in the same block just ahead of it (copy-bot signal) | 0.9085 | 0.7 | 9.8223 | 0.9066 | 0.6906 |
| followed_wallet (1 point) | Biggest recent buyer is a wallet it has followed before | 0.8468 | 0.5678 | 9.1549 | 0.8129 | 0.5237 |
| **a score of 5 or more** | | **0.9247** | **0.9459** | 9.9971 | 0.9192 | 0.9397 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.9803** | **0.9803** | 10.5988 | 0.9786 | 0.9786 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0541**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9913 of the time.

## Exact rules

Feature `non_sol_quote`: 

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

Feature `big_buy_just_before`: 

```python
def feature(row):
    s = row.get('lead_big_sol') or 0
    sl = row.get('lead_big_slots_before')
    return s >= 0.5 and sl is not None and sl <= 1
```

Rule `non_sol_quote`: Coin priced in a token other than SOL

```python
def rule(row):
    q = row.get('coin_quote')
    return q is not None and q != 'SOL'
```

Rule `prev_buy_within_1_block`: Last buy before it was in the same or previous block

```python
def rule(row):
    v = row.get('lead_prev_slots_before')
    return v is not None and v <= 1
```

Rule `same_block_buys_0p5`: 0.5+ SOL bought in the same block just ahead of it (copy-bot signal)

```python
def rule(row):
    v = row.get('lead_same_block_sol')
    return v is not None and v >= 0.5
```

Rule `followed_wallet`: Biggest recent buyer is a wallet it has followed before

```python
def rule(row):
    v = row.get('lead_big_wallet_followed')
    return v is not None and v >= 1
```

