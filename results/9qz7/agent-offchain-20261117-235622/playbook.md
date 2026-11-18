# Playbook: 9qz7

Made by: agent, without offchain columns. 25 turns, $1.08.

## What the agent found

I've submitted the final playbook. On validation it scores F1 0.980 judging each coin alone and 0.997 taking one pick per moment, against 0.963 / 0.997 for the simple baseline checklist.

### In one sentence
Wallet 9qz7 is a same-block copy bot: almost every buy (99.8%) lands in the same block as another wallet's buy or the next one, usually behind a buy of 0.5 SOL or more from a wallet it has followed before, and two-thirds of the time in the coin's very first block.

### The coins it buys
- **It buys right behind a buy of 0.5 SOL or more.** The last buy before its own was 0.5+ SOL in 89% of its buys vs 18% of skipped coins. The biggest buy in the 2 seconds before was 1.6+ SOL in 66% vs 1.6%.
- **Brand-new coins, often in the block the coin was created.** The coin was 0–1 blocks old in 67% of its buys vs 0.1% of skipped coins, and 0–8 seconds old in 75% vs 21%. This is partly how the rows were drawn, since skipped coins tend to be older, but a coin 0 blocks old is never a skipped coin here.
- **A big creator buy at launch.** The creator spent 2+ SOL in its own launch block in 61% vs 21%, and 1+ SOL arrived in the first second in 91% vs 49%. In 53% of its buys the buy it lands behind is the creator's own (vs 23% of skipped coins).
- **Never mayhem mode.** 0.15% of its buys vs 34% of skipped coins.
- **Third-party launch tools.** metadata.j7tracker.io: 39% vs 17%. meta.uxento.io: 14% vs 4%. pump.fun's own site (ipfs.io): 29% vs 64%. Smaller tools such as rapidlaunch and extraction.live are also over-represented.
- **Priced in other tokens more often than chance.** Not SOL in 25% vs 16%; the pump token alone is 6.5% vs 2.9%. Almost never USDC: 0.15% vs 1.9%.
- **Creators it already knows.** It had bought this creator's coins before in 60% vs 15%. The creator's earlier coins had hit 2x 113+ times in 45% vs 19%.
- **Launch snipers were present** (1+ wallets besides the creator in the launch block): 75% vs 34%.
- **A known wallet was already in** (cented, decu, truno, fhbh_copybot): 10% vs 1.3%.
- Market cap at the moment was above 38 SOL in 62% vs 21%, and curve progress above 0.13 in 74% vs 20%. Both mostly reflect the big buy that just landed.

### Who it copies
- **It copytrades.** 99.8% of its buys land within one block of another buy, and 81% are in the same block (2+ buys just ahead in 53%). When it is in the same block, the buy it follows is a median of about 1.4 SOL, and the wallet sits 1 to several hundred places behind (median about 100).
- **It mostly follows a fixed list.** Across all big buys (0.5+ SOL) its follow rate is only 0.32%, rising a little with size (0.16% for 0.5–1 SOL, 0.6% for 5+ SOL). Bonding-curve buys draw followers (0.66–0.89%); PumpSwap buys almost never do (0.01%). A set of wallets gets far higher rates:

| Wallet | Times followed / big buys | Follow rate | Lift vs all big buys |
|---|---|---|---|
| 5keZDfGz… | 34/72 | 47% | ×148 |
| 8WGf6wQq… | 34/75 | 45% | ×142 |
| 62qEWURT… | 40/90 | 44% | ×139 |
| 6ejT3iUN… | 44/101 | 44% | ×136 |
| 9gnJFS3L… | 35/84 | 42% | ×130 |
| 6F1kzJ3U… | 34/92 | 37% | ×116 |
| 2MJQCrvZ… | 47/186 | 25% | — |
| HrDLkiLC… | 42/171 | 25% | — |
| CgaA9a1J… | 37/223 | 17% | — |
| decu (4vw54Bm…) | 48/317 | 15% | — |
| 3h65MmPZ… | 49/348 | 14% | — |
| VJSDW6S7… | 54/417 | 13% | — |
| cented (CyaE1Vx…) | 46/568 | 8% | — |
| fhbh_copybot | 35/1240 | 3% | — |

- The last buyer was a wallet it had followed 3+ times in 58% of its buys vs 1% of skipped coins. Many of these high-rate wallets are probably creators doing their own launch buys rather than traders.
- When the buy ahead comes from cented, decu or truno, it buys 90–100% of the time, but that covers only about 3% of its buys.
- **Every copy signal depends on seeing trades in the same or previous block, which a person can't do in time.** It is bot behaviour.

### When it buys
- **Instantly:** median coin age is 0 blocks and 0 seconds. About 16% of buys come later (28 seconds to about 17 minutes), still within one block of a large buy by someone else.
- It needs fresh activity: 1+ buys in the last 5 seconds in 99.96% of its buys vs 48% of skipped coins.
- Hour of day doesn't matter (each band is within 1 point between buys and skipped coins).

### What it avoids
- Mayhem-mode coins (0.15% vs 34%).
- Quiet coins with no buy in the last block or two.
- Coins whose last buy was dust (under 0.1 SOL: 4% vs 55%).
- USDC-priced coins.
- Coins with a small creator buy at launch (under 0.5 SOL: 15% vs 54%).
- Coins already on PumpSwap.

### Traits that don't matter
Name and ticker length, metas and trends (meta_similar, trend_same_ticker), vamps (its buys are slightly less often vamps: 25% vs 32%), creator launch counts, hour of day and create kind made little or no difference. I did not check socials (Twitter link kind, website, telegram, description) or name themes; I didn't run similar_launches.

### The playbook
| Sign | Points | Share of its buys | Share of skipped coins |
|---|---|---|---|
| Another buy landed in the same or the previous block | 3 | 99.8% | 9.4% |
| The biggest buyer of the last 2 s is a wallet it has followed before, or the last buyer is one it has followed 3+ times | 2 | 78% | 1.4% |
| The coin is 0–1 blocks old (launch block) | 2 | 67% | 0.1% |
| Not mayhem mode | 1 | 99.85% | 66% |
| The last buy was 0.5+ SOL, within 1 block | 1 | 88% | 1.1% |
| 2+ buys in the same block just ahead of it (same-block) | 1 | 53% | 0.6% |

- **Thresholds:**
  - **Each coin alone:** it counts as a buy at a score of 6 or more (out of 10).
  - **One pick per moment:** take the top-scoring coin if it scores 4 or more. Ties go to more SOL bought in the same block just ahead (lead_same_block_sol).
- **Validation:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.968 | 0.991 | 0.980 |
| One pick per moment | 0.998 | 0.996 | 0.997 |

### Left unexplained and caveats
- **The playbook is almost all timing and copy signals; profile signs didn't help.** Launch tool, creator history and big dev buy each lowered validation when added as signs, because the moment signals already carry them.
- **"Followed before" counts come from training time,** so wallets it starts following later won't score.
- **The launch-block sign is partly a sampling artifact:** skipped coins are older by construction. The single-coin score will look worse against a pool of same-age coins.
- **About 3% of buys are behind wallets it has never followed and of modest size.** These are the remaining misses. Its wrong picks tend to be busier, higher-cap coins (median market cap 58 vs 41 SOL).
- **I couldn't tell creators from copied traders among the leaders.** About half its buys follow the coin's creator in the launch block, so it may really be following a set of launch wallets.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| any_buy_now (3 points) | another buy landed in the same or previous block | 0.5236 | 0.9987 | 5.545 | 0.5298 | 0.9981 |
| followed_leader (2 points) | biggest recent buyer or last buyer is a wallet it has followed before | 0.8438 | 0.7769 | 8.9358 | 0.8541 | 0.7797 |
| launch_block (2 points) | coin is 0-1 blocks old | 0.9769 | 0.6263 | 10.3458 | 0.9862 | 0.6701 |
| not_mayhem (1 point) | not mayhem mode | 0.1332 | 1.0 | 1.4102 | 0.136 | 0.9984 |
| big_last_buy (1 point) | the last buy before it was 0.5+ SOL and within 1 block | 0.8653 | 0.8978 | 9.1634 | 0.8931 | 0.8775 |
| same_block_burst (1 point) | 2+ buys in the same block just ahead of it | 0.8906 | 0.5578 | 9.4311 | 0.9013 | 0.5327 |
| **a score of 6 or more** | | **0.9382** | **0.9798** | 9.9358 | 0.9587 | 0.9851 |
| **one pick per moment** | the top score of the moment, if 4 or more, ties to the higher lead_same_block_sol | **0.9853** | **0.9919** | 10.4345 | 0.9929 | 0.9919 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0202**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.996 of the time.

## Exact rules

Feature `lead_is_creator`: 

```python
def feature(row):
    w = row.get('lead_big_wallet') or row.get('lead_prev_wallet')
    return bool(w) and w == row.get('coin_creator')
```

Feature `launch_block`: 

```python
def feature(row):
    a = row.get('coin_age_slots')
    return a is not None and a <= 1
```

Feature `big_recent`: 

```python
def feature(row):
    s = row.get('lead_big_slots_before'); v = row.get('lead_big_sol') or 0
    return s is not None and s <= 1 and v >= 0.5
```

Rule `any_buy_now`: another buy landed in the same or previous block

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Rule `followed_leader`: biggest recent buyer or last buyer is a wallet it has followed before

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0)>=1 or (row.get('lead_prev_wallet_followed') or 0)>=3
```

Rule `launch_block`: coin is 0-1 blocks old

```python
def rule(row):
    a=row.get('coin_age_slots')
    return a is not None and a<=1
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `big_last_buy`: the last buy before it was 0.5+ SOL and within 1 block

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1 and (row.get('lead_prev_sol') or 0)>=0.5
```

Rule `same_block_burst`: 2+ buys in the same block just ahead of it

```python
def rule(row):
    return (row.get('lead_same_block_buys') or 0)>=2
```

