# Playbook: fhbh

Made by: agent. 13 turns, $0.62.

## What the agent found

### In one sentence
fhbh is a copy bot. It buys pump.fun coins priced in another token rather than SOL (pump, SPCX, xStocks and similar), in the same block as another wallet's buy of about 0.5 SOL or more, or one block after it. It reacts to any big buy on those pairs, not to a fixed list. On the rare SOL-priced coins it sits just a few places behind a large buy, often one by decu, truno or cented.

### The coins it buys
- **Priced in another token, not SOL:** 95% of its buys vs 15% of skipped coins. Only 5% of buys are SOL-priced (vs 85% of skipped). The main quote tokens are pumpCmXq… (24% vs 3.7%) and SPCX… (15% vs 2.0%), plus several xStock tokens (Xsc9…, XsDo…, XsCP…). It never buys coins priced in USDC (0.02% of buys vs 1.4% of skipped).
- **Never mayhem mode:** 0% of buys vs 29% of skipped.
- **Launched from a tweet link:** 85% vs 38%. No Twitter link at all: 8% vs 44%. Within token-priced coins the gap shrinks (85% vs 66%), so most of this comes from the quote token.
- **Third-party launch tool:** J7 Tracker 43% vs 16%, Uxento 9% vs 4%, RapidLaunch 6% vs 1%, extraction.live 3% vs 0.5%. pump.fun's own site (ipfs.io): 26% vs 65%. Within token-priced coins the gap is small (J7 43% vs 38%).
- **Big creator buy at launch:** a dev buy of 2+ SOL is 66% of buys vs 21% of skipped.
- **Launch snipers:** 74% of buys had launch-block snipers vs 38% of skipped.
- **Creator with earlier coins that filled their curve:** 72% vs 40%. Within token-priced coins it's 72% vs 51%.
- **Hot tape:** 2.5+ SOL in the last 5 s is 78% vs 10%. Curve progress above 13% is 83% vs 19%.

### Who it copies
- **Share and distance:** 98% of buys come within 4 blocks of the previous buy, and 77% land in the same block, behind 1+ buys worth on average several SOL. Places behind in that block are spread out: about 25% are 1–27 places back and 12% are 243+ back.
- **Size of the buy it follows:** the biggest buy in the 2 s before was 1.33+ SOL for 55% of buys vs 2% of skipped, and 0.38–1.33 SOL for 38% vs 4%.
- **Where it copies:** it follows 2.3% of all big buys on token-priced bonding curves, 13.6× its rate for big buys in general. On SOL curves the rate is 0.02%, and on PumpSwap it is near zero.
- **Size doesn't drive it:** the follow rate is flat or falling with size (0.15% at 0.5–1 SOL, 0.22% at 1–2, 0.09% at 5+).
- **No fixed list on token pairs:** the most-followed wallet is 9qz7 (9qz7cWBq…), followed 251 times out of 13,902 big buys (1.8%), which is below the 2.3% base for token pairs. The named wallets are only about 2–2.6× that base:

| Wallet | Times followed | Follow rate |
|---|---|---|
| truno (ardinRsN…) | 65 | 6.0% |
| decu (4vw54BmA…) | 61 | 4.7% |
| cented (CyaE1Vxv…) | 80 | 4.6% |

- **On SOL-priced coins those three do matter:** when decu, truno or cented made the biggest buy of the last 2 s, it bought 45 of 47 times.
- **All of this depends on same-block or next-block signals**, which only a bot can see in time.

### When it buys
- **Right after a trade:** 95% of buys come with 0 s since the last trade, vs 17% of skipped coins.
- **Very young coins:** 68% of buys are at age ≤9 s vs 22% of skipped. Among token-priced coins, 53% are at age ≤3 s vs 8%, and 28% are in the launch block itself, often right behind the creator's own large buy.
- **Market cap:** above 37.5 SOL for 70% of buys vs 20% of skipped.
- **Older coins:** a 17% tail of buys at 32–390 s, again right behind a big buy.

### What it avoids
- SOL-priced coins with no big buy in the last block (practically 0% of buys).
- Mayhem coins and USDC-priced coins.
- Quiet coins: none of its buys were 14+ s after the last trade.
- Coins near 0% curve progress: 0.8% of buys vs 27% of skipped.

### Traits that don't matter
Name and ticker length, name themes, metas, vamps and same-ticker trends are all flat within token-priced coins (no meta 33% of buys vs 28% of skipped; no vamp 70% vs 69%). It buys originals and copies alike, for example several "Texas Institute Of Technology" copies. Telegram, website, description, failed-transaction waiters and the creator's number of prior coins add little.

### The playbook
Rules 1 and 2 overlap, so the per-rule recalls add up to more than the combined figure.

| Rule | Plain words | Precision | Recall |
|---|---|---|---|
| 1 | Coin priced in another token (not SOL or USDC); the previous buy was in the same or previous block, and the biggest buy in the last 2 s was 0.2+ SOL | 95.6% | 87.1% |
| 2 | Coin priced in another token (not SOL or USDC), 2 s old or less, with a buy in the same or previous block | 95.4% | 18.0% |
| 3 | SOL-priced coin; buy in the same block, no more than 10 places behind the previous buy, and the biggest buy in the last 2 s was 1+ SOL (same-block only) | 94.6% | 3.1% |
| 4 | SOL-priced coin where the biggest buy in the last 2 s came from decu, truno or cented | 95.7% | 0.9% |

Combined, on the training part: precision 95.4%, recall 90.5%. I submitted this as the final playbook.

### Left unexplained and caveats
- **Uncovered buys:** about 9.5% of buys fall outside the rules. Most are token-priced coins where the buy just before it was tiny (under 0.05 SOL), or where it reacted 2–17 blocks late.
- **Same-block dependence:** every rule needs to know about a buy in the same or previous block. That is how a copy bot trades, but a person couldn't act on it in time.
- **Person-usable version, untested in the final:** token-priced coin, tweet link, age ≤10 s and 2.5+ SOL in the last 5 s gets only 73% precision and 35% recall.
- **Age bias:** skipped coins tend to be older, so part of the youth effect is how the sample was drawn.
- **Quote tokens may change:** the playbook rests on the token-priced pair type. If the set of quote tokens changes (new xStocks, new launchpads), rule 1 should still hold, but the token list behind it will shift.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| 1 token-pair behind a 0.2+ SOL buy | Coin priced in another token (not SOL, not USDC); the previous buy landed in the same or the previous block, and the biggest buy in the last 2s was 0.2+ SOL | 0.9565 | 0.8896 | 10.3414 | 0.9564 | 0.8708 |
| 2 token-pair in its launch seconds | Coin priced in another token (not SOL/USDC), 2s old or less, with a buy in the same or previous block | 0.9525 | 0.1863 | 10.2981 | 0.9541 | 0.1797 |
| 3 SOL pair right behind a 1+ SOL buy | SOL-priced coin; buys in the same block no more than 10 places behind the previous buy, and the biggest buy in the last 2s was 1+ SOL | 0.9833 | 0.0322 | 10.6313 | 0.9458 | 0.0309 |
| 4 SOL pair behind decu/truno/cented | SOL-priced coin where the biggest buy in the last 2s came from decu, truno or cented | 1.0 | 0.012 | 10.8115 | 0.9574 | 0.0088 |
| **any rule** | | **0.9575** | **0.9235** | 10.3521 | 0.9544 | 0.9045 |

Buys no rule explains (held-out): **0.0765**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Feature `nonsol_quote`: 

```python
def feature(row):
    q = row.get('coin_quote')
    return q is not None and q != 'SOL'
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('', 'ipfs.io', 'pump.mypinata.cloud', 'storage.googleapis.com', 'gateway.pinata.cloud')
```

Feature `big_buy_last2s`: 

```python
def feature(row):
    b = row.get('lead_big_sol')
    s = row.get('lead_prev_slots_before')
    return b is not None and b >= 0.5 and s is not None and s <= 2
```

Rule `1 token-pair behind a 0.2+ SOL buy`: Coin priced in another token (not SOL, not USDC); the previous buy landed in the same or the previous block, and the biggest buy in the last 2s was 0.2+ SOL

```python
def rule(row):
    q=row.get('coin_quote') or 'SOL'
    s=row.get('lead_prev_slots_before')
    return q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v') and s is not None and s<=1 and (row.get('lead_big_sol') or 0)>=0.2
```

Rule `2 token-pair in its launch seconds`: Coin priced in another token (not SOL/USDC), 2s old or less, with a buy in the same or previous block

```python
def rule(row):
    q=row.get('coin_quote') or 'SOL'
    s=row.get('lead_prev_slots_before')
    return q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v') and (row.get('coin_age_s') or 99)<=2 and s is not None and s<=1
```

Rule `3 SOL pair right behind a 1+ SOL buy`: SOL-priced coin; buys in the same block no more than 10 places behind the previous buy, and the biggest buy in the last 2s was 1+ SOL

```python
def rule(row):
    p=row.get('lead_prev_places_before')
    return row.get('coin_quote')=='SOL' and row.get('lead_prev_slots_before')==0 and p is not None and p<=10 and (row.get('lead_big_sol') or 0)>=1
```

Rule `4 SOL pair behind decu/truno/cented`: SOL-priced coin where the biggest buy in the last 2s came from decu, truno or cented

```python
def rule(row):
    return row.get('coin_quote')=='SOL' and (row.get('lead_big_known') or '') in ('decu','truno','cented')
```

