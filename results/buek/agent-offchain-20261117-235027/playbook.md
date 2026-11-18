# Playbook: buek

Made by: agent, without offchain columns. 26 turns, $1.25.

## What the agent found

### In one sentence
buek is a copy-trading bot: in 88–90% of its first buys it lands in the same block (or the next one) right behind a big buy from a wallet it has followed before, and the coins are ones that are already moving (curve 10%+ along), never mayhem-mode, and usually made with third-party launch tools.

### The coins it buys
These are profile traits. Most of them come with copy-trading rather than causing it: the leaders it follows buy these coins.
- **Never mayhem mode:** 0.2% of its buys vs 28% of skipped coins.
- **Curve already moving:** curve 10%+ along in 99% of buys vs 25% of skipped. Market cap 42+ SOL in 90% vs 18%. Top-10 holders own 15%+ in 94% vs 18%.
- **Creator dev buy of about 3+ SOL:** 67% of buys vs 21% of skipped. A dev buy under 0.57 SOL appears in only 9% of buys vs 54% of skipped.
- **Sniped at launch:** at least one sniper in 87% of buys vs 39% of skipped.
- **Third-party launch tool:** 72% of buys vs 31% of skipped. metadata.j7tracker.io alone is 48% vs 17%; pump.fun's own site (ipfs.io) is 22% vs 63%. Once copy signals are in the checklist, this added nothing and lowered validation.
- **Priced in a token other than SOL:** 43% of buys vs 15% of skipped (pump token 9% vs 3%, SPCX 4% vs 1%). Big buys on non-SOL curves are followed about 10× more often than average.
- **Creators it has bought before:** 63% of buys vs 17% of skipped. 39% of buys come from creators with 15+ coins that already filled their curve, vs 12% of skipped. This is real but added nothing to the checklist.
- **Bots waiting on the coin (failed transactions):** present for 76% of buys vs 41% of skipped.
- **Names:** no theme. Metas and vamps barely matter: some similar name launched in the last hour for 74% of buys vs 61% of skipped. The examples show it buys whichever copy its leader buys ("The Fart Left" ×5 copies, "Balls Tingling Coin"), not specifically the original.

### Who it copies
It copies, and almost every buy depends on it.
- **How close behind:**
  - 99.9% of its buys come within 4 blocks of the previous trade.
  - In 86% of buys there are other buys in the same block just ahead of it, vs 4% for skipped coins. Same-block share is about 76%, the rest 1 block behind.
  - Within the block it typically sits 27–230 places behind the trade it follows.
- **Size of the buy it follows:** the buy just before is 0.48+ SOL in 84% of its buys (vs 19% of skipped). The biggest buy in the 2 s before is 2+ SOL in 62% (vs 1.5%).
- **It follows a fixed list, not any big buy:**
  - Big buys in general are followed at a rate of 0.03%. The rate rises only mildly with size (lift 0.5 at 0.5–1 SOL, 2.9 at 5+ SOL).
  - Named wallets are followed 100–460× more often:

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| CyaE1Vxv…a54o | cented | 231 | 3.1% |
| 5hAgYC8T…84zM | — | 212 | 8.6% |
| 4vw54BmA…9Ud9 | decu | 178 | 4.1% |
| ardinRsN…6AT | truno | 178 | 4.1% |
| Bi4rd5FH…dLt | — | 136 | 6.1% |
| JEBy7VuM…hLR | — | 115 | 7.7% |
| 4yo9CUuT…8ku | — | 115 | 7.5% |
| GrCixK6b…Vdt | — | 107 | 12.8% (highest) |

  - Others on the list include 3BLjRcxW…, FLyBjfWG…, 8MaVa9kd… and PUMPRLSw….
- **How much it rests on followed wallets:**
  - The buy just before came from a wallet it had followed 3+ times in 77% of buys vs 0.6% of skipped.
  - The biggest recent buyer was a wallet it had followed 16+ times in 51% of buys vs 0.08%.
  - When the buy just before is from cented, truno or decu, it buys 99–100% of the time.
- **Bot-only:** these signals use same-block order, which a person could not see in time.

### When it buys
- **Moment:** within a block of a big buy (last trade 0–1 blocks before: 99% of buys vs 9% of skipped), with heavy buying in the last 5 s (7+ buys in 62% vs 9%).
- **Coin age:** often very young. 52% of buys are at 13 s or younger (vs 23% of skipped), but 25% come after 53 s+. Age is a side effect of when its leaders buy, not a rule of its own.

### What it avoids
- Mayhem-mode coins.
- Untouched curves: under 3% along, almost never bought.
- Coins with no snipers and a tiny dev buy.
- Coins with no trade in the last few blocks: it never buys a quiet coin.
- Graduated PumpSwap coins mostly (it follows big buys there at about 0.1× the average rate). Still, 9% of buys are already on PumpSwap, vs 2% of skipped.

### Traits that don't matter
These made no difference: name and ticker length; cashback and create version; hour and weekday; vamp and meta counts; how many coins the creator launched in the last 24 h.

I had no Twitter, website, telegram or description columns, so socials are untested.

### The playbook
Validation scores, on training weeks the tools didn't show:
- **Each coin alone:** a coin counts as a buy at a score of 5 or more. Precision 0.979, recall 0.949, F1 **0.964**.
- **One pick per moment:** the top-scoring coin is taken if it scores 3 or more, with ties going to more SOL in the same block (`lead_same_block_sol`). Precision 0.995, recall 0.993, F1 **0.994**.
- **Against the simple baseline checklist:** 0.949 / 0.987.

| Sign | Points | Buys showing it | Skipped coins showing it |
|---|---|---|---|
| The buy just before came from a wallet it has bought right behind before (1+ times) | 2 | 89% | 3.7% |
| The biggest buy in the 2 s before came from a wallet it followed 3+ times | 1 | 77% | 0.1% |
| A 1+ SOL buy in the same or previous block (partly a same-block signal) | 1 | 81% | 0.7% |
| One of its ~19 regular leaders (list above) bought in the last 30 s | 1 | 52% | 0.5% |
| Last trade 0–1 blocks before | 1 | 99% | 9% |
| Bonding curve 10%+ along | 1 | 99% | 25% |
| Not mayhem mode | 1 | 99.8% | 72% |

### Left unexplained and caveats
- **Buys with no followed wallet behind them:** about 10% of buys. These are reactions to an unknown wallet's 1+ SOL buy on a curve that is already moving, and they look the same as the skipped coins the playbook wrongly scores 5+.
- **Counts measured on training data:** the follow counts (`lead_*_followed`) and the leader list both come from training time. If buek changes who it follows, the top signs weaken.
- **Bot-only signals:** the checklist depends heavily on same-block and next-block signals, so it describes a bot and can't be copied by a person by hand.
- **Skipped coins are a sample:** they are coins that were available, not proof the wallet looked at them.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| followed_prev (2 points) | The buy just before came from a wallet it has bought right behind before | 0.7224 | 0.8538 | 7.9226 | 0.7164 | 0.8848 |
| followed_big (1 point) | The biggest buy in the 2s before came from a wallet it followed 3+ times | 0.993 | 0.7649 | 10.8899 | 0.9854 | 0.7627 |
| last_trade_fresh (1 point) | Last trade 0-1 blocks before | 0.543 | 0.9956 | 5.9547 | 0.5287 | 0.9942 |
| not_mayhem (1 point) | Not mayhem mode | 0.122 | 0.998 | 1.338 | 0.1234 | 0.9976 |
| curve_moving (1 point) | Bonding curve 10%+ along (market cap ~35+ SOL) | 0.2995 | 0.9869 | 3.2842 | 0.2901 | 0.9863 |
| leader_list_in (1 point) | One of its ~19 regular leaders bought in the last 30s | 0.9591 | 0.5685 | 10.518 | 0.9202 | 0.517 |
| big_buy_now (1 point) | A 1+ SOL buy in the same or previous block | 0.927 | 0.8084 | 10.1661 | 0.9236 | 0.8037 |
| **a score of 5 or more** | | **0.9764** | **0.9316** | 10.7073 | 0.9715 | 0.9477 |
| **one pick per moment** | the top score of the moment, if 3 or more, ties to the higher lead_same_block_sol | **0.9916** | **0.9936** | 10.8745 | 0.9914 | 0.9926 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0684**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.997 of the time.

## Exact rules

Feature `leader_in_30s`: How many of the top-19 followed wallets bought in the 30s before

```python
L = set("""CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o 5hAgYC8TJCcEZV7LTXAzkTrm7YL29YXyQQJPCNrG84zM 4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9 ardinRsN1mNYVeoJWTBsWeYeXvuR9UUDGMsCDKpb6AT Bi4rd5FH5bYEN8scZ7wevxNZyNmKHdaBcvewdPFxYdLt JEBy7VuMsCqZDdprhmUNjB1MHTmt5dUFDeMXytbhTLdR 4yo9CUuTBbds9NFhZd4MzPiZZkUvveXdTnAH8qMsE8ku 3BLjRcxWGtR7WRshJ3hL25U3RjWr5Ud98wMcczQqk4Ei GrCixK6bKooXwyFpP2V4p9QLrVsr9PAq2KYhASTZyVdt BCagckXeMChUKrHEd6fKFA1uiWDtcmCXMsqaheLiUPJd FLyBjfWGsxH4zDDfoUJHwA9774TmPVpR8kB5B46PtbaZ 8MaVa9kdt3NW4Q5HyNAm1X5LbR8PQRVDc1W8NMVK88D5 PUMPRLSwFoD9Sf1S4mMHKGTQtddLHif3oSqB5F1scdS HodLXSGKApwv2ZYi1BTwo5DAwwxWV4zhMGa4Wz17URvd 3VwmH9qYgqSSunvX1qQ3YNVMGsm4wnB6UYveH15hXK1Q H31vEBxSJk1nQdUN11qZgZyhScyShhscKhvhZZU3dQoU TWiNYzgnpqKYePVgLxZ3W6epLg7FbC4KmGZZ1S93oms VJSDW6S74YXR4rRR9P4xwhMvLZJQMhrUb8XMFirUsy1 BQVz7fQ1WsQmSTMY3umdPEPPTm1sdcBcX9sP7o6kPRmB""".split())
def feature(row):
    s = row.get('who_buyers_30s') or ''
    ws = [w.strip() for w in re.split(r'[\\|,; ]+', s) if w.strip()]
    return sum(1 for w in ws if w in L)
```

Feature `third_party_tool`: Launched through a third-party launch tool

```python
def feature(row):
    h = row.get('coin_launch_host')
    return h is not None and h not in ('ipfs.io', 'pump.mypinata.cloud', 'storage.googleapis.com')
```

Rule `followed_prev`: The buy just before came from a wallet it has bought right behind before

```python
def rule(row):
    return (row.get('lead_prev_wallet_followed') or 0) >= 1
```

Rule `followed_big`: The biggest buy in the 2s before came from a wallet it followed 3+ times

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0) >= 3
```

Rule `last_trade_fresh`: Last trade 0-1 blocks before

```python
def rule(row):
    v = row.get('lead_prev_slots_before')
    return v is not None and v < 2
```

Rule `not_mayhem`: Not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `curve_moving`: Bonding curve 10%+ along (market cap ~35+ SOL)

```python
def rule(row):
    v = row.get('tape_curve_progress')
    return v is not None and v >= 0.1
```

Rule `leader_list_in`: One of its ~19 regular leaders bought in the last 30s

```python
def rule(row):
    return (row.get('leader_in_30s') or 0) >= 1
```

Rule `big_buy_now`: A 1+ SOL buy in the same or previous block

```python
def rule(row):
    s = row.get('lead_big_sol')
    k = row.get('lead_big_slots_before')
    return s is not None and s >= 1 and k is not None and k <= 1
```

