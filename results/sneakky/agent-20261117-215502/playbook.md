# Playbook: sneakky

Made by: agent. 19 turns, $0.92.

## What the agent found

### In one sentence
sneakky is a large-size momentum buyer, not a new-pair sniper: it buys coins that have already proven themselves (market cap over 100 SOL, hundreds of holders, usually graduated to PumpSwap) at a moment when they are trading actively and rising. It skips heavily bundled launches, and for about 5% of its buys it copies two particular wallets in the same block.

### The coins it buys
All figures come from the rows I explored: 161 buys and 1,610 skipped coins.
- **Market cap of 100 SOL or more:** 89% of its buys vs 20% of skipped coins. Median 419 SOL vs 30 SOL. None of its buys were under 28 SOL.
- **Many holders:** 92% of buys had 50+ holders vs 22% of skipped coins. The median is 397 holders vs 4.
- **Late on the curve or graduated:** 82% of buys had curve progress of 0.78 or more vs 19% of skipped coins. 68% had already moved to PumpSwap vs 17%.
- **Bots crowding it (failed transactions):** 88% of buys had 10+ wallets with failed transactions on the coin vs 26%. Only 2% had none at all vs 36%.
- **A known wallet already in:** 46% of buys vs 7%. The names that recur are cented, decu, 9qz7, truno and fhbh_copybot.
- **Launch tool:** 35% of buys came from metadata.j7tracker.io vs 19% of skipped coins, and 9% from meta.uxento.io vs 5%. Only 38% came from pump.fun's own site (ipfs.io) vs 61%. This adds nothing once the trading signs are in.
- **Socials:** 57% of buys link a specific tweet vs 46%, and 27% a Twitter profile vs 16%. Only 16% have no Twitter link vs 37%. 62% have a website vs 43%. Telegram and description make no difference.
- **Snipers at launch:** 65% of buys had 2 or more launch snipers vs 37%. This mostly reflects that popular coins attract snipers.
- **Mayhem mode:** 0% of buys vs 19% of skipped coins. It never bought one.
- **Quote token:** 5% of buys are priced in the pump token vs 1%. SOL-priced coins are 89% of both, so this is minor.
- **Among coins that are already hot (100+ SOL market cap):**
  - Its creator had an earlier coin reach 5×: 59% of buys vs 31%.
  - It had bought from that creator before: 13% vs 3%.
  - It buys originals rather than copies: 77% of buys had no rising look-alike vs 50%.
  - Names and themes don't matter. Name and ticker length are flat. The names it buys are often a current meta at its peak: "New Money" had 19 copies, "Robot Olympics" had 3 copies and had taken off.

### Who it copies
Copying is a small part of its buying.
- **It follows two wallets in the same block:**
  - `2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M`: 53 big buys, followed 8 times (15%). Every follow was in the same block, about 10 places behind.
  - `777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983`: 20 big buys, followed 4 times (20%). Every follow was in the same block, about 7 places behind.
  - Neither wallet has a known name. Copy behaviour means landing in the same block as the leader. That is how a bot trades; a person couldn't see these buys in time.
  - Together this covers 9 buys (5.6%) and 0 skipped coins.
- **Otherwise it reacts loosely to big buys, mostly on PumpSwap:**
  - It followed only 203 of 30.5M big buys. Its follow rate rises with buy size: lift 0.76 for 0.5–1 SOL, 1.57 for 2–5 SOL and 2.68 for buys of 5 SOL or more.
  - 52% of its buys had a buy of 0.5 SOL or more in the 2 seconds before vs 5% of skipped coins.
  - 75% of buys came within 7 blocks of the previous buy vs 20%.

### When it buys
- **Coin age is not the trigger.** 55% of its buys were over 22 minutes old vs 22% of skipped coins.
- **The trigger is live demand:**
  - 5+ SOL bought in the last 30 seconds: 80% of buys vs 14%. Median 34 SOL vs 0.02 SOL.
  - Price up 5% or more in the last 30 seconds: 55% vs 9%.
  - Last trade within 1 second: 80% vs 24%.
  - 7+ buys in the last 5 seconds: 51% vs 7%.
- Its own buys are big: the median of its last 20 buys is about 5–12 SOL.

### What it avoids
- Mayhem coins: 0 buys.
- Dead or brand-new coins with no buying in the last 30 seconds: 3% of buys vs 44% of skipped coins.
- Heavily bundled launches, among coins that are already hot:
  - 168 SOL or more bought in the first second: 0.7% of buys vs 39%.
  - Creator's own buy of 25 SOL or more: 4% vs 37%.
  - Top-10 holders owning 88% or more: 0% vs 39%.
- Very large caps: over 4,230 SOL is 8% of buys vs 35% among hot coins.
- Vamps of a coin that already took off: 4+ rising look-alikes is 3% of buys vs 16%.

### Traits that don't matter
Name and ticker length, description, telegram, metas and same-ticker trends (a weak lean only), creator launch count overall, and SOL vs USDC pricing made no real difference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Market cap 100 SOL or more | 3 | 89% | 20% |
| Right behind a buy by 2Nxsr… or 777ADin…, or a wallet it followed 3+ times (same-block signal, so bot-only) | 3 | 5.6% | 0% |
| 50+ holders | 2 | 92% | 22% |
| 10+ wallets with failed transactions on the coin | 2 | 88% | 26% |
| Not bundled: under 100 SOL in the first second, creator buy under 25 SOL, top-10 under 85% | 2 | 94% | 88% |
| 5+ SOL bought in the last 30 seconds | 1 | 80% | 14% |
| Price up 5% or more over the last 30 seconds | 1 | 55% | 9% |
| A known wallet already bought | 1 | 46% | 7% |
| A buy of 0.5+ SOL in the 2 seconds before (partly a same-block signal) | 1 | 52% | 5% |

**Thresholds:**
- Each coin alone counts as a buy at a score of 10 or more out of 16.
- One pick per moment takes the top-scoring coin if it scores 1 or more. Ties go to the higher market cap.

**Validation:**
- Each coin alone: precision 0.76, recall 0.83, F1 0.795.
- One pick per moment: precision, recall and F1 all 0.943. With a floor of 1 it always picks a coin.
- Together that is 1.74, against 1.63 for the simple suggested checklist (0.771 + 0.857). This checklist has been submitted as the final one.

### Left unexplained and caveats
- **Validation is small**, only about 35 moments, so one moment moves the F1 by about 0.03. On validation the "not bundled" and "follows wallet" signs made no difference; I kept them because they are clear on the explored rows (4% vs 37% of hot coins with a 25+ SOL creator buy, 9 of 161 buys behind the two wallets).
- **Several tested additions didn't help on validation:** third-party launch tool, tweet link, busy last 5 seconds, a market-cap cap of 5,000, "not a vamp" and "proven creator".
- **About 20% of its picks are wrong:** in 32 of 161 explored moments it picks a different hot coin than the one bought. Those wrong picks show weaker 30-second buying (16 SOL vs 42 SOL) and a smaller price rise. XGBoost gets about half of these right, so some of the choice between hot coins stays unexplained.
- **About 11% of its buys don't fit the profile.** They are coins under 100 SOL market cap, often bought within seconds of launch behind a single large buy.
- **Skipped coins are only a sample** and tend to be younger, so "old and big" partly reflects how the sample was drawn. But the trading signs separate buys from skips within the hot group too.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| mcap_100 (3 points) | market cap at least 100 SOL | 0.3873 | 0.9483 | 4.2606 | 0.3116 | 0.9031 |
| holders_50 (2 points) | 50+ holders | 0.3314 | 1.0 | 3.6457 | 0.2966 | 0.9337 |
| hot_30s (1 point) | 5+ SOL bought in the last 30s | 0.3622 | 0.7931 | 3.9843 | 0.3804 | 0.8112 |
| rising (1 point) | price up 5%+ over last 30s | 0.3375 | 0.4655 | 3.7125 | 0.3668 | 0.5408 |
| known_in (1 point) | a known wallet already bought | 0.268 | 0.4483 | 2.9485 | 0.3982 | 0.449 |
| big_buy_2s (1 point) | a buy of 0.5+ SOL in the 2s before | 0.5 | 0.4655 | 5.5 | 0.534 | 0.5204 |
| waiters (2 points) | 10+ wallets with failed txs on it | 0.2537 | 0.8966 | 2.7902 | 0.2564 | 0.8673 |
| not_bundled (2 points) | under 100 SOL bought in first second, dev buy under 25 SOL, top10 under 85% | 0.0923 | 0.9138 | 1.0157 | 0.0986 | 0.9541 |
| follows_leader (3 points) | right behind a buy by a wallet it follows (2Nxsr.., 777ADin..) | 1.0 | 0.0172 | 11.0 | 1.0 | 0.0459 |
| **a score of 10 or more** | | **0.6389** | **0.7931** | 7.0278 | 0.6522 | 0.7653 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_mcap_sol | **0.8103** | **0.8103** | 8.9138 | 0.8265 | 0.8265 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2069**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Feature `follows_leader`: 

```python
L={'2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M','777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983'}
def feature(row):
    return (row.get('lead_prev_wallet') in L) or (row.get('lead_big_wallet') in L) or ((row.get('lead_prev_wallet_followed') or 0)>=3) or ((row.get('lead_big_wallet_followed') or 0)>=3)
```

Feature `bundled`: 

```python
def feature(row):
    a=row.get('launch_sol_in_1s') or 0
    t=row.get('holders_top10_share') or 0
    d=row.get('launch_dev_buy_sol') or 0
    return a>=100 or t>=0.85 or d>=25
```

Rule `mcap_100`: market cap at least 100 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v>=100
```

Rule `holders_50`: 50+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=50
```

Rule `hot_30s`: 5+ SOL bought in the last 30s

```python
def rule(row):
    v=row.get('tape_sol_in_30s')
    return v is not None and v>=5
```

Rule `rising`: price up 5%+ over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>=0.05
```

Rule `known_in`: a known wallet already bought

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

Rule `big_buy_2s`: a buy of 0.5+ SOL in the 2s before

```python
def rule(row):
    v=row.get('lead_big_sol')
    return v is not None and v>=0.5
```

Rule `waiters`: 10+ wallets with failed txs on it

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `not_bundled`: under 100 SOL bought in first second, dev buy under 25 SOL, top10 under 85%

```python
def rule(row):
    return not row.get('bundled')
```

Rule `follows_leader`: right behind a buy by a wallet it follows (2Nxsr.., 777ADin..)

```python
def rule(row):
    return bool(row.get('follows_leader'))
```

