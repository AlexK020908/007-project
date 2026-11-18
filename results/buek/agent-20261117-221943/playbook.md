# Playbook: buek

Made by: agent. 39 turns, $1.67.

## What the agent found

### In one sentence
buek is a copy bot. It buys a pump.fun coin in the same block as a sizeable buy (median 2.7 SOL) by one of a few hundred wallets it keeps following, or one block later. What the coin looks like (launch tool, tweet link, strong launch) mostly comes along with those leaders' taste rather than driving the buy.

### The coins it buys
- **Someone else's big buy came just before it**: the last buy before it landed in the same or the previous block in 99.9% of its buys vs 19% of skipped coins. The biggest buy in the 2 s before was 0.5+ SOL in 98% vs 6%.
- **A coin with no recent buying is never bought**: it had 1+ buys in the last 5 s in 100% of buys vs 40% of skipped coins.
- **The coin is already moving**: market cap 42+ SOL in 90% vs 18%, and curve progress 0.17+ in 95% vs 18%.
- **Creator's own buy at launch of about 3+ SOL**: 67% vs 21%. A creator buy under 0.57 SOL shows in only 9% of buys vs 54% of skipped coins.
- **Snipers in the launch block**: 87% of buys had at least one vs 39%. SOL spent in the first 5 s was 9.9+ in 76% vs 20%.
- **Twitter link to a specific tweet**: 84% vs 40%. No Twitter link: 7% vs 44%. Profile links lean skipped (8% vs 15%). The linked tweet tends to be under 35 s old when the coin is made.
- **Third-party launch tool**: metadata.j7tracker.io in 48% vs 17%, and meta.uxento.io in 8% vs 5%. pump.fun's own site (ipfs.io) is 22% vs 63%.
- **Priced in another token**: 43% vs 15%. The pumpCm… token alone is 9% vs 3%.
- **A creator it bought from before**: 63% vs 17%. Creators with 393+ earlier coins are 47% vs 24%, and creators with 38+ earlier coins that reached 5x are 46% vs 14%.
- **Name races**: it often buys during a burst of identical names launched seconds apart (for example five copies of "The Fart Left", and "Save The Polar Bears" four times in 8 minutes). Same ticker seen 1–13 times in 6 h: 59% vs 43%. Vamp scores barely differ (0 in 65% vs 68%).

### Who it copies
Yes, it copytrades.
- **How close**: 86% of buys land in the same block right behind another buy (13% one block later). In the same block it sits a median of about 55 places behind (overall 1–1,770). The biggest buy in the 2 s before had a median size of 2.69 SOL vs 0.10 for skipped coins.
- **Size helps only a little**: the follow rate rises with the leader's buy size (lift 0.48 for 0.5–1 SOL, 1.4 for 1–5 SOL, 2.9 for 5+ SOL). That rise is far too small to explain the pattern.
- **Where**: it follows big buys on bonding curves priced in another token at about 10x the base rate, and almost never follows buys on PumpSwap.
- **It follows a list, not every big buy**. 2,671 wallets were followed at least once, but a core group has lifts of 90–460x:
  - CyaE1Vxv… ("cented"): 231 of 7,405 big buys followed (3.1%)
  - 5hAgYC8T…: 212 of 2,465 (8.6%)
  - 4vw54BmA… ("decu"): 178 of 4,348 (4.1%)
  - ardinRsN… ("truno"): 178 of 4,398 (4.0%)
  - Bi4rd5FH…: 136 (6.1%)
  - JEBy7VuM…: 115 (7.7%)
  - 4yo9CUuT…: 115 (7.5%)
  - GrCixK6b…: 107 (12.8%)
  - 8MaVa9kd…, PUMPRLSw…, HodLXSGK… and TWiNYzgn…: about 92–96 each (7.5–7.9%)
- **How much of its buying the list explains**: 94% of buys come right behind a wallet it had followed before (vs 0.29% of skipped coins), and 85% behind one followed 5+ times (vs 0.07%). Just 19 named top wallets account for 33% of buys, and only 0.01% of skipped coins show one of them.
- **This rests on same-block trades.** Bots can act on them; a person could not see them in time.

### When it buys
- Coin age is not the trigger. 52% of buys come within 13 s of launch (vs 23% of skipped coins), but 25% come after 53 s.
- The trigger is the leader's buy, in the same block or the next one.
- At that moment the coin is busy: 7+ buys in the last 5 s in 62% vs 9%, price up over the last 30 s in 24% vs 10%, and 7+ holders in 78% vs 19%.
- Hour of day makes no difference.

### What it avoids
- **Mayhem-mode coins**: 0.2% of buys vs 28% of skipped coins. Mayhem coins with a followed bot (BwWK…) buying in the same block were still skipped.
- **Quiet coins**: market cap under 30 SOL, no recent buys, or no Twitter link.
- **Coins already on PumpSwap**: only 9% of buys.
- **Coins priced in USDC**: 0.5% vs 2%.

### Traits that don't matter
Name and ticker length, telegram, website, cashback option, vamp score, hour of day and weekday make no difference. Description barely matters: 63% of buys have none vs 51%.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| The last buy before it landed in the same or the previous block | 2 | 99.4% | 9.0% |
| A wallet that bought within the last block is one it has bought right behind at least once (not a mayhem coin) | 2 | 94.0% | 0.29% |
| That wallet is one it has followed 5+ times | 2 | 84.6% | 0.07% |
| Another wallet bought 0.04+ SOL in the same block just ahead (not a mayhem coin) | 1 | 85.1% | 1.7% |
| It bought this creator's coins before | 1 | 62.9% | 16.7% |

- **Thresholds**: a coin judged alone counts as a buy at a score of 5 or more. For one pick per moment, the playbook takes the top-scoring coin if it scores 1 or more, with ties going to the bigger recent buy (`lead_big_sol`).
- **Validation**:
  - each coin alone: precision 0.983, recall 0.942, F1 0.962
  - one pick per moment: F1 0.996
  - combined: 1.958, against 1.935 for the simple learner's checklist
- I submitted this checklist as final.

### Left unexplained and caveats
- **Buys behind unfamiliar wallets**: about 6% of buys come behind a wallet it had never followed before. Roughly a third of coins with a big same-block buy by such a wallet get bought. I couldn't separate those from the rest without letting in more wrong picks; adding launch-tool or tweet signs made validation worse.
- **The follow counts flatter the score**: the "followed before" counts are built from training time. On the training and validation rows a buy's own follow can count toward its 1, so the held-out score may come in lower, mostly on wallets followed only once or twice.
- **Every strong sign needs same-block or next-block trades**: a person could not act on them in time.
- **Leader roster**: several leaders have identical counts of about 1,210 big buys (PUMPRLS…, HodL…, TWiN…, 8MaVa…). They are probably one launch or bundler operation using several wallets. If the bot changes its list of leaders, the follow signs will stop working.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| same_block_buy (1 point) | another wallet bought in the same block just ahead (0.04+ SOL), not mayhem | 0.858 | 0.8831 | 9.4092 | 0.8428 | 0.8541 |
| prev_buy_within_1_block (2 points) | the last buy before it was in the same or previous block | 0.543 | 0.9956 | 5.9547 | 0.5287 | 0.9942 |
| followed_before (2 points) | a wallet that bought within the last block is one it has bought right behind at least once | 0.9745 | 0.9138 | 10.687 | 0.9717 | 0.9407 |
| follows_leader_5 (2 points) | a wallet that bought within the last block is one it has followed 5+ times | 0.9975 | 0.8164 | 10.9396 | 0.9927 | 0.846 |
| creator_returning (1 point) | it bought this creator's coins before | 0.2965 | 0.6335 | 3.2521 | 0.2841 | 0.6344 |
| **a score of 5 or more** | | **0.9815** | **0.9094** | 10.7633 | 0.9799 | 0.935 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher lead_big_sol | **0.9896** | **0.9916** | 10.8524 | 0.9907 | 0.9916 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0906**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Feature `followed_max`: 

```python
def feature(row):
    a=row.get('lead_prev_wallet_followed') or 0
    b=row.get('lead_big_wallet_followed') or 0
    return max(a,b)
```

Feature `big_buy_close`: 

```python
def feature(row):
    v=row.get('lead_big_sol'); s=row.get('lead_big_slots_before')
    if v is None or s is None: return 0
    if v>=0.5 and s<=1: return 2 if s==0 else 1
    return 0
```

Feature `profile_tool_tweet`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return (h!='ipfs.io' and h!='') or row.get('info_twitter_kind')=='tweet'
```

Feature `followed_close`: 

```python
def feature(row):
    r=0
    s=row.get('lead_prev_slots_before')
    if s is not None and s<=1: r=max(r,row.get('lead_prev_wallet_followed') or 0)
    s=row.get('lead_big_slots_before')
    if s is not None and s<=1: r=max(r,row.get('lead_big_wallet_followed') or 0)
    return r
```

Feature `top_leader_close`: 

```python
L={'CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o','5hAgYC8TJCcEZV7LTXAzkTrm7YL29YXyQQJPCNrG84zM','4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9','ardinRsN1mNYVeoJWTBsWeYeXvuR9UUDGMsCDKpb6AT','Bi4rd5FH5bYEN8scZ7wevxNZyNmKHdaBcvewdPFxYdLt','JEBy7VuMsCqZDdprhmUNjB1MHTmt5dUFDeMXytbhTLdR','4yo9CUuTBbds9NFhZd4MzPiZZkUvveXdTnAH8qMsE8ku','3BLjRcxWGtR7WRshJ3hL25U3RjWr5Ud98wMcczQqk4Ei','GrCixK6bKooXwyFpP2V4p9QLrVsr9PAq2KYhASTZyVdt','BCagckXeMChUKrHEd6fKFA1uiWDtcmCXMsqaheLiUPJd','FLyBjfWGsxH4zDDfoUJHwA9774TmPVpR8kB5B46PtbaZ','8MaVa9kdt3NW4Q5HyNAm1X5LbR8PQRVDc1W8NMVK88D5','PUMPRLSwFoD9Sf1S4mMHKGTQtddLHif3oSqB5F1scdS','HodLXSGKApwv2ZYi1BTwo5DAwwxWV4zhMGa4Wz17URvd','3VwmH9qYgqSSunvX1qQ3YNVMGsm4wnB6UYveH15hXK1Q','H31vEBxSJk1nQdUN11qZgZyhScyShhscKhvhZZU3dQoU','TWiNYzgnpqKYePVgLxZ3W6epLg7FbC4KmGZZ1S93oms','VJSDW6S74YXR4rRR9P4xwhMvLZJQMhrUb8XMFirUsy1','BQVz7fQ1WsQmSTMY3umdPEPPTm1sdcBcX9sP7o6kPRmB'}
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is not None and s<=1 and row.get('lead_prev_wallet') in L: return True
    s=row.get('lead_big_slots_before')
    if s is not None and s<=1 and row.get('lead_big_wallet') in L: return True
    w=row.get('who_buyers_30s') or ''
    return False
```

Rule `same_block_buy`: another wallet bought in the same block just ahead (0.04+ SOL), not mayhem

```python
def rule(row):
    v=row.get('lead_same_block_sol')
    return v is not None and v>=0.04 and not row.get('coin_mayhem')
```

Rule `prev_buy_within_1_block`: the last buy before it was in the same or previous block

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Rule `followed_before`: a wallet that bought within the last block is one it has bought right behind at least once

```python
def rule(row):
    return (row.get('followed_close') or 0)>=1 and not row.get('coin_mayhem')
```

Rule `follows_leader_5`: a wallet that bought within the last block is one it has followed 5+ times

```python
def rule(row):
    return (row.get('followed_close') or 0)>=5
```

Rule `creator_returning`: it bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1
```

