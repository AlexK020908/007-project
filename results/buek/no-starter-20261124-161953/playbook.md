# Playbook: buek

Made by: no-starter. 16 turns, $0.75.

## What the agent found

### In one sentence
Wallet buek is a copy bot. It buys a new pump.fun pair in the same block as, or the block after, a 0.5+ SOL buy by a wallet it has followed before. Those leaders are mostly tweet-linked coins made with third-party launch tools (mainly j7tracker), so the "profile" largely comes from what they buy.

### The coins it buys
- **Right behind a big buy:** 97.5% of its buys had a 0.5+ SOL buy in the 2 s before, vs 5.3% of skipped coins. In 59% of buys that buy was 2+ SOL (1.3% of skipped). The median biggest buy was 2.69 SOL, vs 0.10 SOL for skipped coins.
- **Already moving:** 92% of buys had a market cap of 40+ SOL (20% of skipped). 95% were past 17% of the bonding curve (18% of skipped). 78% had 7+ holders (19% of skipped).
- **A known wallet already in:** 38% of buys vs 3% of skipped.
- **Twitter link to a specific tweet:** 84% of buys vs 40% of skipped. No Twitter link: 7% vs 44%. Profile link: 8% vs 15%.
- **Launch tool:** metadata.j7tracker.io made 48% of its buys vs 17% of skipped. ipfs.io (pump.fun's own site) made 22% vs 63%. Smaller tools are also favoured: rapidlaunch 3.3% vs 1.3%, md.sdfgsdfsdf.uk 2.2% vs 0.6%, extraction.live 1.9% vs 0.5%, uxento 7.7% vs 4.8%.
- **Not mayhem mode:** 0.2% of buys were mayhem coins vs 28% of skipped. This is a near-absolute exclusion.
- **Priced in another token:** 43% of buys vs 15% of skipped (pumpCm… quote 9% vs 2.8%). Coins priced in USDC are avoided (0.5% vs 2%).
- **Launch:** creator bought 2.94+ SOL in its own launch block in 67% of buys vs 21% of skipped. One or more snipers in the launch block: 87% vs 39%.
- **Creator:** 47% of buys came from creators with 393+ earlier coins (24% of skipped). Creators with 38+ earlier coins that reached 5x: 46% vs 14%. These look like launch-tool or bundler deployers rather than signs of quality.
- **Waiting bots:** at least one failed transaction already sent on the coin in 76% of buys vs 41% of skipped.

### Who it copies
It copytrades almost all the time. 99.9% of its buys land within 4 blocks of the previous buy. 86% have at least one buy in the same block just ahead of it, and 80% have 1+ SOL bought just ahead in that block, vs 0.5% of skipped coins. Because the leader's buy is in the same block, this is bot behaviour: a person could not see it in time. When it shares the block, it is typically dozens to hundreds of places behind (mean about 100–160 per leader).

It follows a large fixed set of wallets rather than any big buy:
- Big buys in general are followed at a rate of 0.03%.
- Its top leaders have 90–460× lift. The rate rises only mildly with size (×0.5 for 0.5–1 SOL buys, ×2.9 for 5+ SOL).
- 90% of its buys came after a wallet it had followed 3+ times before, vs 0.9% of skipped coins.

| Leader | Name | Times followed | Follow rate |
|---|---|---|---|
| CyaE1Vxv… | cented | 231 | 3.1% |
| 5hAgYC8T… | | 212 | 8.6% |
| 4vw54BmA… | decu | 178 | 4.1% |
| ardinRsN… | truno | 178 | 4.0% |
| Bi4rd5FH… | | 136 | 6.1% |
| JEBy7VuM… | | 115 | 7.7% |
| 4yo9CUuT… | | 115 | 7.5% |
| GrCixK6b… | | 107 | 12.8% |
| 3BLjRcxW… | | 113 | 5.0% |

When cented, truno or decu is the last buyer before a coin, it buys that coin 99–100% of the time. It has followed 2,671 wallets at least once, so the list is long.

### When it buys
- **Coin age:** very young. 52% of buys were coins 13 s old or less (23% of skipped), and it often buys at age 0, in the launch block.
- **The trigger:** a leader's big buy landing 0–1 blocks earlier. 85% of buys had that biggest buy 0–1 blocks before, vs 1.2% of skipped.
- **Recent buying:** 62% of buys had 7+ buys in the last 5 s (9% of skipped). None of its buys came after a quiet 5 s.
- **Time of day:** it trades evenly across the clock.

### What it avoids
- Mayhem-mode coins.
- Coins with no buy in the last 5 s.
- Coins with a market cap under 30 SOL: 0.4% of buys sat under 29.8 SOL, vs 55% of skipped coins.
- Coins with no snipers: 13% of buys vs 61% of skipped.
- Coins without a Twitter link.
- Coins priced in USDC.

### Traits that don't matter
Name and ticker length, telegram, a website by itself, vamps, metas and same-ticker trends (all within a few points), and hour of day. In the sampled names it bought both originals and copies of themes already running, with no clear preference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Last or biggest recent buyer is a wallet it followed 3+ times | 3 | 90% | 0.9% |
| 1+ SOL bought in the same block just ahead of it (bot-only) | 2 | 80% | 0.5% |
| A 0.5+ SOL buy in the last 2 s | 1 | 97.5% | 5.3% |
| A 2+ SOL buy in the last 2 s | 1 | 59% | 1.3% |
| That biggest buy (0.5+ SOL) landed 0–1 blocks before | 1 | 85% | 1.2% |
| Last buy 0–1 blocks before | 1 | 99% | 9% |
| Market cap 40+ SOL | 1 | 92% | 20% |
| Tweet link, plus a third-party launch tool or non-SOL quote, not mayhem | 1 | 71% | 27% |
| A known wallet already bought | 1 | 38% | 3% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 7 or more (out of 12). For one pick per moment, the top-scoring coin is taken at any score of 1 or more, with ties going to the larger recent big buy.
- **Validation, each coin alone:** precision 0.973, recall 0.951, F1 0.962.
- **Validation, one pick per moment:** F1 0.991.
- **Fit:** 0.955 alone and 0.992 one pick.
- I submitted this checklist (the best on validation of the 9 tested) as final.

### Left unexplained and caveats
- **Bot-only signals:** the same-block sign is invisible to a person, and so are most "0–1 blocks before" hits. Without the same-block sign, validation drops to 0.949 alone and 0.988 one pick.
- **Follow counts may flatter the scores:** the "followed 3+ times" counts were built over all of training time, including the validation weeks, so those scores are probably optimistic. On held-out time, new leaders won't have counts yet.
- **Remaining errors:** about 28 moments where the playbook picks a skipped coin. These are coins where a followed wallet bought 2+ blocks earlier with no big same-block buy. Why the bot passes on these and takes another coin is unexplained.
- **The profile is mostly inherited:** the launch tool, tweet link and creator traits are largely what its leaders buy, not the wallet's own taste. Skipped coins are also older on average, which inflates the market-cap and holder differences.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| big_buy_2s (1 point) | a buy of 0.5+ SOL in the 2 s before | 0.6839 | 0.9788 | 7.5004 | 0.6535 | 0.9755 |
| huge_buy_2s (1 point) | a buy of 2+ SOL in the 2 s before | 0.8197 | 0.5099 | 8.9895 | 0.8215 | 0.5931 |
| followed_wallet (3 points) | the last or biggest recent buyer is a wallet it has followed 3+ times | 0.9305 | 0.8838 | 10.2044 | 0.9067 | 0.9 |
| same_block (2 points) | 1+ SOL bought in the same block just ahead of it (bot-only signal) | 0.9544 | 0.8383 | 10.4663 | 0.9433 | 0.8057 |
| fresh_buy (1 point) | last buy 0-1 blocks before | 0.543 | 0.9956 | 5.9547 | 0.5287 | 0.9942 |
| big_within_1_block (1 point) | the biggest buy of the last 2 s landed 0-1 blocks before | 0.8871 | 0.8653 | 9.7284 | 0.8766 | 0.8505 |
| mcap40 (1 point) | market cap 40+ SOL | 0.3252 | 0.8895 | 3.566 | 0.3094 | 0.9302 |
| profile (1 point) | tweet link + third-party tool or non-SOL quote, not mayhem | 0.2508 | 0.6837 | 2.7501 | 0.2175 | 0.7164 |
| known_in (1 point) | a known wallet already bought | 0.5613 | 0.3348 | 6.1552 | 0.587 | 0.3894 |
| **a score of 7 or more** | | **0.9713** | **0.935** | 10.652 | 0.9648 | 0.9482 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher lead_big_sol | **0.9943** | **0.9943** | 10.9039 | 0.9914 | 0.9916 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.065**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Feature `profile_tweet_tool`: tweet link + third-party launch tool or non-SOL quote, not mayhem

```python
def feature(row):
    host=row.get('coin_launch_host') or ''
    tool = host not in ('ipfs.io','pump.mypinata.cloud','storage.googleapis.com','')
    q = row.get('coin_quote')
    nonsol = q is not None and q!='SOL'
    return row.get('info_twitter_kind')=='tweet' and (tool or nonsol) and str(row.get('coin_mayhem'))!='True'
```

Feature `big_same_block_sol`: 

```python
def feature(row):
    return (row.get('lead_same_block_sol') or 0)>=1
```

Rule `big_buy_2s`: a buy of 0.5+ SOL in the 2 s before

```python
def rule(row):
    v=row.get('lead_big_sol')
    return v is not None and v>=0.5
```

Rule `huge_buy_2s`: a buy of 2+ SOL in the 2 s before

```python
def rule(row):
    v=row.get('lead_big_sol')
    return v is not None and v>=2
```

Rule `followed_wallet`: the last or biggest recent buyer is a wallet it has followed 3+ times

```python
def rule(row):
    a=row.get('lead_big_wallet_followed') or 0
    b=row.get('lead_prev_wallet_followed') or 0
    return max(a,b)>=3
```

Rule `same_block`: 1+ SOL bought in the same block just ahead of it (bot-only signal)

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=1
```

Rule `fresh_buy`: last buy 0-1 blocks before

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=1
```

Rule `big_within_1_block`: the biggest buy of the last 2 s landed 0-1 blocks before

```python
def rule(row):
    v=row.get('lead_big_slots_before')
    s=row.get('lead_big_sol') or 0
    return v is not None and v<=1 and s>=0.5
```

Rule `mcap40`: market cap 40+ SOL

```python
def rule(row):
    return (row.get('tape_mcap_sol') or 0)>=40
```

Rule `profile`: tweet link + third-party tool or non-SOL quote, not mayhem

```python
def rule(row):
    return bool(row.get('profile_tweet_tool'))
```

Rule `known_in`: a known wallet already bought

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1
```

