# Playbook: 9qz7

Made by: agent. 24 turns, $1.27.

## What the agent found

### In one sentence
Wallet 9qz7 is a copy and sniper bot: it buys a non-mayhem pump.fun coin right behind a buy of about 0.5 SOL or more, nearly always in the same or the next block. Most often that buy is the creator's own launch buy or one by a wallet it has followed before, and two thirds of its buys land in the coin's launch block.

### The coins it buys
- **It buys right behind another buy:** the last buy before it landed 0–1 blocks earlier in 99.8% of its buys vs 9.4% of skipped coins.
- **The biggest recent buy was 0–1 blocks earlier:** that is, the biggest buy of the previous 2 seconds, in 97% of buys vs 6% of skipped.
- **That buy was large:** 0.5 SOL or more in 93% of buys vs 5% of skipped. The typical (median) size was 2.6 SOL for buys vs 0.1 SOL for skipped coins.
- **Sniped at launch:** the coin was 0–1 slots old in 67% of buys vs 0.1% of skipped. It was under 8 seconds old in 75% of buys vs 21% of skipped.
- **The creator's own launch buy is the trigger:** 53% of buys vs 2.3% of skipped. The creator's launch buy was 2 SOL or more in 61% of buys vs 21% of skipped.
- **Never mayhem mode:** 99.85% of buys are not mayhem vs 66% of skipped. Only 4 of 8,495 mayhem coins were bought.
- **Tweet links:** 77% of buys link a specific tweet vs 40% of skipped; 9% of buys have no Twitter link vs 46% of skipped. Buys usually come from tweet authors it has bought from before (41% from authors it bought from more than once, vs 16% of skipped).
- **Third-party launch tools:**
  - j7tracker: 39% of buys vs 17% of skipped
  - uxento: 14% vs 4%
  - pump.fun's own ipfs.io: 29% vs 64%
- **Priced in another token:** about 25% of buys vs 16% of skipped are priced in a token other than SOL (for example pumpCmX…, SPCX…, Xs…).
- **Creators it returns to:** it had already bought this creator's coins in 60% of buys vs 15% of skipped.
- **Busy launches:** at least one sniper in the launch block in 75% of buys vs 34% of skipped. More than 6 SOL went in during the first 5 seconds in 57% of buys vs 22% of skipped.

### Who it copies
Yes, it copytrades.
- **How close behind:**
  - 99.9% of its buys come within 3 blocks of another wallet's buy.
  - 76% land in the same block as the biggest recent buy and 21% in the next block.
  - 81% have another buy ahead of it in the same block, typically about 70 places ahead. That is a bot-only signal.
- **Size of the buy it follows:** buys of 0.5–1 SOL get followed 0.16% of the time. Bigger buys get about 0.5% (1–2 and 2–5 SOL) and 0.6% (5+ SOL). It almost never follows buys on PumpSwap, only on the bonding curve.
- **Who:** a fixed set of wallets, not any big buy. Overall it follows 0.32% of big buys, while these wallets get 13–47%:

| Wallet | Name | Follow rate | Times followed / big buys | Lift |
|---|---|---|---|---|
| 5keZDf… | | 47% | 34/72 | 148× |
| 8WGf6w… | | 45% | 34/75 | 142× |
| 62qEWU… | | 44% | 40/90 | 139× |
| 6ejT3i… | | 44% | 44/101 | 136× |
| 9gnJFS… | | 42% | 35/84 | 130× |
| 6F1kzJ… | | 37% | 34/92 | 116× |
| 2MJQCr… | | 25% | 47/186 | 79× |
| HrDLki… | | 25% | 42/171 | 77× |
| 4vw54B… | decu | 15% | 48/317 | 47× |
| 3h65Mm… | | 14% | 49/348 | 44× |
| VJSDW6… | | 13% | 54/417 | 41× |
| CyaE1V… | cented | 8% | 46/568 | 25× |
| Fhbh1D… | fhbh_copybot | 3% | 35/1,240 | 9× |

- Truno also appears: every coin where truno was the last buyer was bought.
- In 80% of its buys the leader is a wallet it had followed before, vs 5% of skipped coins.
- Many of these leaders are probably creators: it follows their launch buys and keeps returning to the same creators.

### When it buys
- **Coin age:** typically 0 seconds, in the launch block. Its later buys (16% happen after 28 seconds) are still right behind a fresh large buy.
- **Recent buying:** in the 5 seconds before, 99.96% of buys had at least one buy vs 48% of skipped. More than 2 SOL came in during those 5 seconds in 79% of buys vs 11% of skipped.
- **Market cap and curve:** market cap was above 38 SOL in 62% of buys vs 21% of skipped. Curve progress was above 13% in 74% vs 20%. That is mostly the launch buy itself pushing the price up.
- **Quiet coins are skipped:** a trade happened in the same second in 96% of buys vs 19% of skipped.

### What it avoids
- Mayhem-mode coins.
- Coins with no buy in the last few blocks.
- Coins whose recent buys were small (under about 0.1 SOL).
- Coins priced in the token EPjF… (0.15% of buys vs 1.9% of skipped).
- Coins with no Twitter link.
- Coins from creators with more than 54 launches in 24 hours (13% of buys vs 26% of skipped).

### Traits that don't matter
Most of these show only small differences:
- Telegram links (99% empty in both groups) and descriptions (65% of buys have none vs 54% of skipped)
- Name and ticker length
- Metas, same-ticker trends and vamps: its buys lean slightly away from copies
- Failed-transaction "waiter" bots
- Its own recent habits (time since its last buy, usual size)
- v1/v2 launch type

Its name themes are tweet and news driven, with no fixed theme.

### The playbook
Eight signs, 1 point each. Shares are of its buys vs skipped coins.

| # | Sign | Points | Buys | Skipped |
|---|---|---|---|---|
| 1 | The last buy before it was in the same or the previous block | 1 | 99.8% | 9.4% |
| 2 | The biggest buy of the last 2 seconds was in the same or the previous block | 1 | 97% | 5.9% |
| 3 | That biggest buy was 0.5 SOL or more | 1 | 93% | 5.1% |
| 4 | The last or the biggest buyer is a wallet it has followed at least once | 1 | 80% | 4.9% |
| 5 | The biggest buyer is a wallet it has followed 4 or more times | 1 | 54% | 0.2% |
| 6 | Not a mayhem coin | 1 | 99.85% | 66% |
| 7 | The coin is 0–1 slots old (sniping the launch) | 1 | 67% | 0.1% |
| 8 | The biggest buyer is the coin's own creator (its launch buy) | 1 | 53% | 2.3% |

- **Thresholds:** a coin judged alone counts as a buy at 5 points or more. For one pick per moment, it takes the top-scoring coin if it has at least 2 points; ties go to the bigger last buy (`lead_prev_sol`).
- **Validation:**
  - Each coin alone: F1 0.977 (precision 0.970, recall 0.983).
  - One pick per moment: F1 0.995 (precision 0.996, recall 0.994).
- **Against the simple checklist:** that baseline scored 0.953 and 0.995. This playbook ties it on one pick per moment and gains about 2 points on each coin alone.
- **Submitted:** this is the final checklist, scored once on held-out time.

### Left unexplained and caveats
- **A person couldn't follow this in time.** The signal is how close in time the buys are: 76% of its buys land in the same block as the trade they follow. Signs 1 and 2 count the same block, so a person couldn't act on them in time; at best they could copy one block late. Sign 8 (the creator's launch buy) and sign 7 (launch-block age) are also only seen within the same few blocks.
- **The follow counts come from the training time itself.** The "followed" columns were counted over the same weeks, so the two "followed" signs (4 and 5) may be a bit optimistic. New leaders it adopts later will be missed at first.
- **Profile traits added nothing to the playbook.** Tweet links, third-party launch tools and creators it bought before all separate buys from skipped coins, but each one hurt validation when added as a sign. They describe which leaders and creators it copies rather than being separate reasons to buy.
- **Remaining misses:** about 1% of moments are still picked wrong. They are mostly cases where it bought behind a new wallet or a small last buy (median 0.5 SOL), or where an unbought coin was traded behind a wallet it follows.
- **Skipped coins tend to be older,** so the age signs partly mean "younger". Still, the launch-block snipe (sign 7: 67% of buys vs 0.1% of skipped) is far too sharp to be only an age effect.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| last_buy_0_1_blocks (1 point) | the last buy before it landed in the same or the previous block | 0.5236 | 0.9987 | 5.545 | 0.5298 | 0.9981 |
| big_buy_0_1_blocks (1 point) | the biggest buy of the last 2 s landed in the same or previous block | 0.6249 | 0.9718 | 6.6176 | 0.6339 | 0.9747 |
| big_buy_half_sol (1 point) | the biggest buy in the 2 s before was 0.5 SOL or more | 0.6479 | 0.9449 | 6.8616 | 0.6556 | 0.9297 |
| followed_any (1 point) | the last buyer or the big buyer is a wallet it has followed before | 0.6503 | 0.8024 | 6.887 | 0.6313 | 0.8023 |
| followed_big_often (1 point) | the big buyer is a wallet it followed 4+ times | 0.9575 | 0.5457 | 10.1405 | 0.9651 | 0.5382 |
| not_mayhem (1 point) | not a mayhem-mode coin | 0.1332 | 1.0 | 1.4102 | 0.136 | 0.9984 |
| launch_block (1 point) | coin within 1 slot of its launch block (sniping the launch) | 0.9769 | 0.6263 | 10.3458 | 0.9862 | 0.6701 |
| dev_is_big_buyer (1 point) | the biggest buy of the last 2 s is the creator's own launch buy | 0.696 | 0.4892 | 7.3705 | 0.7083 | 0.5279 |
| **a score of 5 or more** | | **0.9605** | **0.9489** | 10.1722 | 0.9708 | 0.9598 |
| **one pick per moment** | the top score of the moment, if 2 or more, ties to the higher lead_prev_sol | **0.9892** | **0.9892** | 10.4762 | 0.9932 | 0.9922 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0511**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Feature `lead_is_creator`: 

```python
def feature(row):
    a = row.get('lead_big_wallet'); c = row.get('coin_creator')
    return a is not None and c is not None and a == c
```

Feature `prev_is_creator`: 

```python
def feature(row):
    a = row.get('lead_prev_wallet'); c = row.get('coin_creator')
    return a is not None and c is not None and a == c
```

Feature `score5`: 

```python
def feature(row):
    s = 0
    v = row.get('lead_prev_slots_before'); s += 1 if (v is not None and v <= 1) else 0
    v = row.get('lead_big_slots_before'); s += 1 if (v is not None and v <= 1) else 0
    v = row.get('lead_big_places_before'); s += 1 if (v is not None and v < 600) else 0
    v = row.get('lead_big_sol'); s += 1 if (v is not None and v >= 0.5) else 0
    s += 1 if (row.get('lead_prev_wallet_followed') or 0) >= 1 else 0
    s += 1 if (row.get('lead_big_wallet_followed') or 0) >= 4 else 0
    s += 0 if row.get('coin_mayhem') else 1
    v = row.get('coin_age_s'); s += 1 if (v is not None and v < 2) else 0
    return s
```

Rule `last_buy_0_1_blocks`: the last buy before it landed in the same or the previous block

```python
def rule(row):
    s = row.get('lead_prev_slots_before')
    return s is not None and s <= 1
```

Rule `big_buy_0_1_blocks`: the biggest buy of the last 2 s landed in the same or previous block

```python
def rule(row):
    s = row.get('lead_big_slots_before')
    return s is not None and s <= 1
```

Rule `big_buy_half_sol`: the biggest buy in the 2 s before was 0.5 SOL or more

```python
def rule(row):
    b = row.get('lead_big_sol')
    return b is not None and b >= 0.5
```

Rule `followed_any`: the last buyer or the big buyer is a wallet it has followed before

```python
def rule(row):
    return (row.get('lead_prev_wallet_followed') or 0) >= 1 or (row.get('lead_big_wallet_followed') or 0) >= 1
```

Rule `followed_big_often`: the big buyer is a wallet it followed 4+ times

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0) >= 4
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `launch_block`: coin within 1 slot of its launch block (sniping the launch)

```python
def rule(row):
    v = row.get('coin_age_slots')
    return v is not None and v <= 1
```

Rule `dev_is_big_buyer`: the biggest buy of the last 2 s is the creator's own launch buy

```python
def rule(row):
    a = row.get('lead_big_wallet'); c = row.get('coin_creator')
    return a is not None and a == c
```

