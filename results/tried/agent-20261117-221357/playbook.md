# Playbook: tried

Made by: agent. 21 turns, $0.99.

## What the agent found

### In one sentence
This wallet doesn't buy fresh launches. It buys the coin that is already running hot: more than 5 SOL of buying in the last 30 seconds, market cap above 50 SOL, price up 2× or more. It prefers coins made with third-party launch tools that carry a tweet link, or coins from creators whose earlier coins filled their curve. It does not follow a fixed list of wallets; it reacts to the flow of buying.

### The coins it buys
These numbers come from 890 rows: 81 buys and 809 skipped coins.
- **Lots of buying in the last 30 seconds:** more than 5.6 SOL bought in the last 30 s in 89% of its buys vs 15% of skipped coins. The last trade was within 1 second in 89% vs 24%. 8 or more buys in the last 5 s in 73% vs 5%.
- **Already well along:** market cap above 53 SOL in 91% vs 18% (median 199 vs 29 SOL), curve at least 40% filled in 91% vs 18%, and already graduated to PumpSwap in 43% vs 10%. 20 or more holders in 91% vs 18%.
- **Bots crowding the coin:** more than 1,000 failed transactions in 65% vs 17%, and no failed transactions at all in 1% vs 40%.
- **Launch tool:** ipfs.io (pump.fun's own site) in only 12% of buys vs 61% of skipped coins. metadata.j7tracker.io in 47% vs 18%. Smaller tools are also overrepresented: rapidlaunch 7% vs 2%, md.sdfgsdfsdf.uk 7% vs 1%, extraction.live 6% vs 2%.
- **Twitter link to a specific tweet:** 83% vs 49%. No Twitter link at all: 7% vs 38%.
- **Prolific, proven creator:** more than 273 earlier coins in 62% vs 22%. 32 or more earlier coins that reached 5× in 58% vs 13%. Among coins that are already hot, a creator with no earlier coin that filled its curve shows up in only 10% of buys vs 63% of skipped coins.
- **Creator bought at least 1 SOL of its own coin at launch:** 93% vs 45%. Launch snipers present: 86% vs 49%.
- **A known wallet already in:** 38% vs 3%. The names are cented, truno, decu and fhbh_copybot.
- **It returns to creators:** it had already bought another coin from the same creator in 33% vs 6%.
- **Name races:** 10 or more coins with the same ticker in the last 6 hours in 44% vs 19%. The similar_launches examples (TRENCHLANA with 16 copies launched within a minute, SLOWLANA with 14, grug with 20) show it buys whichever copy is winning the race, not necessarily the original.

### Who it copies
It is not copying a fixed list of wallets. Over the training part it followed only 292 of 50 million big buys (0.5 SOL or more). No wallet was followed more than 5 times, and the most-followed wallets (F53Y9sbc…, 9NYThJ8A…, GLLth2eP…, FJ7R3WJY…) were followed 5 times each out of about 1,230 big buys. lead_prev_wallet_followed is 0 for every buy. A few wallets with almost no big buys were followed every time in the same block (28kX8MiA… 4 of 7, 9YkzUhuq… 3 of 5, Ac6bG3gb… 2 of 2). They might be wallets tied to this one, but those counts are too small to build on.

What it does do is buy right behind activity, like a bot:
- 86% of its buys come within 5 blocks of another buy, and 69% within 1 block.
- 42% have another buy in the same block just ahead of it, against 4% of skipped coins, usually about 50 to 500+ places behind. That is evidence it is a bot, and a person could not see those trades in time.
- A buy of 1 SOL or more landed in the 2 seconds before 49% of its buys vs 2% of skipped coins.
- Its follow rate by leader size goes 0.66× (0.5–1 SOL), 1.05× (1–2), 1.86× (2–5) and 1.13× (5+). That is a reaction to big buys in general, not to particular wallets.

### When it buys
- **Coin age** is spread out. The median is 217 s for buys vs 71 s for skipped coins, and 46% of buys are coins older than 5 minutes. It buys during the pump, not at launch.
- **What triggers it** is buying in the last few seconds: the median buy saw 12 SOL bought in the last 5 s and 49 SOL in the last 30 s, while the median skipped coin saw none. The price is usually up 2× or more since the first trade (86% vs 16%) and rising over the last 30 s (52% vs 15%).
- **Curve:** usually near the end (median 91% filled) or already graduated.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 21% of skipped coins.
- Coins priced in a token other than SOL (USDC and others): 0% vs 4%.
- Quiet coins with no trade in the last 8 seconds or more: 1% vs 53%.
- Coins whose creator bought less than 1 SOL at launch: 7% vs 55%.
- Brand-new creators with no earlier coins: 7% vs 26%.

### Traits that don't matter
Telegram links, websites, description length, name and ticker length, vamp signals (vamp_rising_similar), how long since its own last buy, and lead_*_followed: none made a clear difference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| 5+ SOL bought in the last 30 s | 2 | 89% | 16% |
| Market cap 50+ SOL | 2 | 91% | 20% |
| A trade in the last 5 s | 1 | 99% | 39% |
| 10+ SOL bought in the last 5 s | 1 | 54% | 2% |
| Price up 2× or more since the first trade | 1 | 86% | 16% |
| 10+ wallets with failed transactions waiting on the coin | 1 | 91% | 22% |
| Tweet link and a third-party launch tool, or a creator with 3+ earlier coins that filled their curve | 1 | 90% | 43% |
| A known wallet already bought | 1 | 38% | 3% |

- **Thresholds:** a coin judged alone counts as a buy at 8 points or more, out of 10. For one pick per moment, take the top-scoring coin at 1 point or more; ties go to the coin with more SOL bought in the last 30 s.
- **Validation:** each coin alone, precision 0.95, recall 1.00, F1 0.976. One pick per moment, F1 1.00. The starting checklist built automatically scored 0.844 and 0.95.
- **Fit (the rows I explored):** F1 0.78 each coin alone and 0.85 one pick per moment.
- **Submitted:** this playbook went in with final=true. Its held-out score isn't shown to me.

### Left unexplained and caveats
- **Validation is small.** It covers only about 20 buys, so every change I tested moved the score by one or two coins. Fit is weaker: the playbook picks the wrong coin in 12 of 81 moments, and XGBoost picks the right one in half of those.
- **Signs I left out.** "Already bought this creator" and "name race" improved fit but cost one coin on validation, so I dropped them. They may still be real.
- **No signs depend on the same block.** "Right behind a big buy" (same block, or a 1 SOL+ buy in the 2 s before) is strong evidence that it is a bot, but adding it as a sign hurt validation.
- **Age bias.** Skipped coins tend to be younger here, the opposite of the usual warning. Still, "hot right now" is partly a timing effect: the bought coin is whichever one is pumping at that moment.
- **Unexplained buys.** A few buys are quiet coins hours or a day old (for example eepy, Mermaid and Double Disinflation). These might be signals from outside, such as tweets, and the playbook can't explain them.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| flow_30s (2 points) | 5+ SOL bought in the last 30 s | 0.4667 | 0.8537 | 5.1333 | 0.377 | 0.9109 |
| recent_trade (1 point) | a trade in the last 5 s | 0.1831 | 0.9512 | 2.0141 | 0.1992 | 0.9901 |
| very_busy (1 point) | 10+ SOL bought in the last 5 s | 0.6842 | 0.3171 | 7.5263 | 0.7821 | 0.604 |
| big_mcap (2 points) | market cap 50+ SOL (curve ~40%+ or graduated) | 0.2932 | 0.9512 | 3.2256 | 0.3287 | 0.9307 |
| pumped (1 point) | price up 2x+ since first trade | 0.3365 | 0.8537 | 3.7019 | 0.3689 | 0.8911 |
| bots_waiting (1 point) | 10+ wallets with failed txs waiting | 0.3418 | 0.6585 | 3.7595 | 0.3026 | 0.9109 |
| pro_launch (1 point) | tweet link via third-party launch tool, OR creator with 3+ earlier coins that filled their curve | 0.18 | 0.6585 | 1.98 | 0.1721 | 0.8911 |
| known_in (1 point) | a known wallet bought before | 0.3333 | 0.2195 | 3.6667 | 0.5493 | 0.3861 |
| **a score of 8 or more** | | **0.84** | **0.5122** | 9.24 | 0.8218 | 0.8218 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_30s | **0.8049** | **0.8049** | 8.8537 | 0.8812 | 0.8812 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4878**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `behind_big_buy`: a buy of 0.5+ SOL by another wallet landed within 2 blocks before

```python
def feature(row):
    v=row.get('lead_big_sol'); s=row.get('lead_big_slots_before')
    return v is not None and v>=0.5 and s is not None and s<=2
```

Feature `prev_within_1_block`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Rule `flow_30s`: 5+ SOL bought in the last 30 s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=5
```

Rule `recent_trade`: a trade in the last 5 s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return s is not None and s<=5
```

Rule `very_busy`: 10+ SOL bought in the last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=10
```

Rule `big_mcap`: market cap 50+ SOL (curve ~40%+ or graduated)

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=50
```

Rule `pumped`: price up 2x+ since first trade

```python
def rule(row):
    v=row.get('tape_change_since_first')
    return v is not None and v>=1
```

Rule `bots_waiting`: 10+ wallets with failed txs waiting

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `pro_launch`: tweet link via third-party launch tool, OR creator with 3+ earlier coins that filled their curve

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    a = h not in ('ipfs.io','') and row.get('info_twitter_kind')=='tweet'
    v=row.get('creator_prior_completed')
    return a or (v is not None and v>=3)
```

Rule `known_in`: a known wallet bought before

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

