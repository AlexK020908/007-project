# Playbook: buek

Made by: agent, without offchain columns. 14 turns, $0.60.

## What the agent found

### In one sentence
Wallet buek is a copy bot: it buys a pump.fun coin in the same block or the next one after a 0.5+ SOL buy, usually by one of a long list of wallets it follows again and again. The coins this pulls it into are mostly non-mayhem, made with third-party launch tools, often priced in a token rather than SOL, and launched with big dev and sniper buys.

### The coins it buys
- **Never mayhem mode:** 0.2% of its buys vs 28% of skipped coins.
- **Lots of money in the last 5 seconds:** 89% of buys had 3.5+ SOL come in over the last 5 s, vs 7% of skipped. 62% had 7+ buys in the last 5 s, vs 9%. This is mostly the leader's buy itself.
- **Far along the curve:** 95% of buys were past 16.6% curve progress, vs 18% of skipped. 90% had a market cap above 42.6 SOL, vs 18%. Again, partly because big buys just landed.
- **Third-party launch tools:** J7 Tracker made 49% of buys vs 17% of skipped, and uxento 8% vs 5%. Rapidlaunch, sdfgsdfsdf and extraction.live each have about a 23–28% buy rate. pump.fun's own site (ipfs.io) made only 21% of buys vs 63% of skipped.
- **Big dev buy at launch:** 68% of buys had a creator buy of 2.9+ SOL, vs 21% of skipped. A dev buy under 0.57 SOL appears in 9% of buys vs 54% of skipped.
- **Sniped launches:** 87% of buys had 1+ launch snipers, vs 38% of skipped. 64% had 2+, vs 22%. 77% had 9.8+ SOL in the first 5 s, vs 20%.
- **Priced in a token rather than SOL:** 45% of buys vs 15% of skipped. USDC is the exception: 0.4% vs 1.9%, so it avoids it.
- **Prolific creators that have hit before:** 49% of buys came from creators with 381+ earlier coins, vs 24%. 39% came from creators with 15+ earlier coins that filled their curve, vs 11%. 63% came from creators whose coins it had bought before, vs 16%.
- **A known wallet already in:** 39% of buys vs 3% of skipped. The names are cented, truno, decu, 9qz7 and fhbh_copybot.
- **Bots waiting on the coin:** 77% of buys had failed transactions waiting, vs 40% of skipped.
- **Names are a weak factor.** It buys mild metas and exact copies more often. A ticker with 1–3 exact repeats in the last 6 h: 32% of buys vs 23%. A rising vamp: 30% vs 28%. similar_launches shows a mix of originals and copies (NFA, circlejerk and brokecat bought minutes after identical names). No theme stands out.

### Who it copies
It copies trades.
- **Timing:** 99.9% of its buys come within 4 blocks of the previous buy. 86.5% land in the same block behind other buys, a median of about 60 places back (range 1 to over 1,000). Typically that is 1–3 buys totalling 1.6+ SOL.
- **Size of the buy it follows:** the biggest buy in the 2 s before was in the same block for 71% of its buys and one block earlier for 16%. That buy was 2+ SOL for 63% and 0.5–2 SOL for 35%.
- **A list of wallets, not any big buy.** The base follow rate across all 0.5+ SOL buys is 0.03%. It rises with buy size (lift 0.5 for 0.5–1 SOL, 2.3 for 5+ SOL) and is 10 times the base on token-priced curves. Specific wallets have lifts of 100–370:

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| CyaE1Vxv… | cented | 352 | 4.0% |
| 5hAgYC8T… | – | 242 | 8.3% |
| ardinRsN… | truno | 236 | 4.7% |
| 4vw54BmA… | decu | 206 | 4.1% |
| Bi4rd5FH… | – | 160 | 6.2% |
| FLyBjfWG… | – | 140 | 5.3% |
| 4yo9CUuT… | – | 136 | 7.4% |
| JEBy7VuM… | – | 131 | 7.8% |
| GrCixK6b… | – | 130 | 11.4% |

- **How wide the list is:** these top 11 account for about 27% of buys, and 2,701 wallets were followed at least once. For 65% of its buys the leading wallet had been followed 18+ times, vs 0.2% of skipped coins.

### When it buys
- **Right behind the leader.** For 97% of its buys the coin's last trade was under 1 s earlier, vs 16% of skipped coins.
- **Usually young coins:** 53% of buys were 13 s old or less, vs 23% of skipped. But 25% were over 52 s old, so age is mostly a side effect of when the leaders buy.
- **Bigger leader buys make it more likely.** When a 0.5+ SOL buy landed within a block, it bought 69% of the time for 0.5–1.4 SOL and 98% for 3+ SOL.

### What it avoids
- Mayhem coins: 0.1% of buys even when a big buy had just landed.
- Coins with no trade in the last 4+ s: 0.02% of buys vs 55% of skipped.
- Pre-curve coins under 28 SOL market cap: 0.1% of buys vs 28% of skipped.
- pump.fun-site and low-tier hosts such as googleapis and usepaid.
- USDC-priced coins.

### Traits that don't matter
Name and ticker length, hour and weekday, time since its last buy, creator launches in the last 24 h, creator share held, v1/v2 create kind, and vamp status. Twitter, website, telegram and description columns are not in this dataset, so socials could not be checked.

### The playbook
The whole playbook (a buy if any rule fires) scored 93.5% precision and 94.7% recall on training, and has been submitted. All five rules depend on same-block or next-block trades, which only a bot can see in time.

1. **Follow-list, biggest buy:** the biggest buy in the last 2 s is 0.5+ SOL, landed in the same or previous block, and comes from a wallet it has followed 5+ times before. Precision 99.5%, recall 68%.
2. **Follow-list, last buy:** the buy just before is 0.5+ SOL, within 2 blocks, from a wallet it has followed 5+ times. Precision 99.4%, recall 67%.
3. **Any big buy:** any wallet buys 2+ SOL in the same or previous block, and the coin is not mayhem. Precision 96%, recall 50%.
4. **Same-block cluster:** 1.5+ SOL of buys sit ahead of it in the same block, and the coin is not mayhem. Precision 96%, recall 78%.
5. **Big buy plus profile:** a 1+ SOL buy in the same or previous block, on a non-mayhem coin made with a third-party tool or priced in a token. Precision 95%, recall 63%.

### Left unexplained and caveats
- **About 5% of buys go unexplained,** mostly buys behind smaller or older leader buys, or behind wallets it hadn't followed before.
- **The follow counts may flatter rules 1–2.** They were computed over the whole training period, so held-out time may score lower. That matters most if new leader wallets appear. Rules 3–5 don't use the counts and act as a backstop.
- **Many profile traits are side effects of copying.** Market cap, curve progress, SOL in the last 5 s and young age all rise when a leader has just bought big, so they describe whose trades it follows more than its own taste.
- **Without block-level data, the best visible proxy is weaker.** A known wallet bought in the last 30 s, 3+ SOL came in over the last 5 s, and the coin is not mayhem: 87% precision but 30% recall.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| copy_list_big | biggest buy in last 2s is >=0.5 SOL, landed same or previous block, by a wallet it already followed 5+ times | 0.9995 | 0.6679 | 10.9611 | 0.9948 | 0.6828 |
| copy_list_prev | the buy just before is >=0.5 SOL, within 2 blocks, by a wallet followed 5+ times | 0.9967 | 0.7201 | 10.9309 | 0.9943 | 0.6679 |
| any_big_2sol | any wallet buys >=2 SOL in same/previous block on a non-mayhem coin | 0.9637 | 0.4385 | 10.5689 | 0.9618 | 0.5014 |
| same_block_cluster | 1.5+ SOL of buys in the same block ahead of it, non-mayhem coin | 0.9674 | 0.8087 | 10.6088 | 0.9598 | 0.7843 |
| big1_profile | >=1 SOL buy in same/previous block on a non-mayhem coin made with a third-party tool or priced in a token | 0.9549 | 0.6278 | 10.4723 | 0.9472 | 0.6279 |
| **any rule** | | **0.9471** | **0.9528** | 10.3866 | 0.9347 | 0.9472 |

Buys no rule explains (held-out): **0.0472**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.997 of the time.

## Exact rules

Feature `big_lead_close`: 

```python
def feature(row):
    s=row.get('lead_big_sol'); d=row.get('lead_big_slots_before')
    return s is not None and d is not None and s>=0.5 and d<=1
```

Feature `followed_leader`: 

```python
def feature(row):
    a=row.get('lead_prev_wallet_followed') or 0; b=row.get('lead_big_wallet_followed') or 0
    return max(a,b)
```

Feature `host_group`: 

```python
def feature(row):
    h=row.get('coin_launch_host')
    if h is None: return 'none'
    if h=='ipfs.io': return 'pumpfun'
    if h in ('pump.mypinata.cloud','storage.googleapis.com','usepaid.app','gateway.pinata.cloud'): return 'other_low'
    return 'thirdparty'
```

Feature `quote_kind`: 

```python
def feature(row):
    q=row.get('coin_quote')
    if q is None or q=='SOL': return 'SOL'
    if q.startswith('EPjF'): return 'USDC'
    return 'token'
```

Feature `top_leader`: 

```python
TOP=set("CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o 5hAgYC8TJCcEZV7LTXAzkTrm7YL29YXyQQJPCNrG84zM ardinRsN1mNYVeoJWTBsWeYeXvuR9UUDGMsCDKpb6AT 4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9 Bi4rd5FH5bYEN8scZ7wevxNZyNmKHdaBcvewdPFxYdLt BCagckXeMChUKrHEd6fKFA1uiWDtcmCXMsqaheLiUPJd FLyBjfWGsxH4zDDfoUJHwA9774TmPVpR8kB5B46PtbaZ 4yo9CUuTBbds9NFhZd4MzPiZZkUvveXdTnAH8qMsE8ku JEBy7VuMsCqZDdprhmUNjB1MHTmt5dUFDeMXytbhTLdR GrCixK6bKooXwyFpP2V4p9QLrVsr9PAq2KYhASTZyVdt 3BLjRcxWGtR7WRshJ3hL25U3RjWr5Ud98wMcczQqk4Ei".split())
def feature(row):
    return row.get('lead_big_wallet') in TOP or row.get('lead_prev_wallet') in TOP
```

Rule `copy_list_big`: biggest buy in last 2s is >=0.5 SOL, landed same or previous block, by a wallet it already followed 5+ times

```python
def rule(row):
    s=row.get('lead_big_sol'); d=row.get('lead_big_slots_before'); f=row.get('lead_big_wallet_followed') or 0
    return s is not None and d is not None and s>=0.5 and d<=1 and f>=5
```

Rule `copy_list_prev`: the buy just before is >=0.5 SOL, within 2 blocks, by a wallet followed 5+ times

```python
def rule(row):
    s=row.get('lead_prev_sol') or 0; d=row.get('lead_prev_slots_before'); f=row.get('lead_prev_wallet_followed') or 0
    return d is not None and d<=2 and s>=0.5 and f>=5
```

Rule `any_big_2sol`: any wallet buys >=2 SOL in same/previous block on a non-mayhem coin

```python
def rule(row):
    s=row.get('lead_big_sol'); d=row.get('lead_big_slots_before')
    return s is not None and d is not None and s>=2 and d<=1 and not row.get('coin_mayhem')
```

Rule `same_block_cluster`: 1.5+ SOL of buys in the same block ahead of it, non-mayhem coin

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=1.5 and not row.get('coin_mayhem')
```

Rule `big1_profile`: >=1 SOL buy in same/previous block on a non-mayhem coin made with a third-party tool or priced in a token

```python
def rule(row):
    s=row.get('lead_big_sol'); d=row.get('lead_big_slots_before')
    return s is not None and d is not None and s>=1 and d<=1 and not row.get('coin_mayhem') and (row.get('host_group')=='thirdparty' or row.get('quote_kind')=='token')
```

