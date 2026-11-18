# Playbook: 9qz7

Made by: agent. 20 turns, $0.95.

## What the agent found

### In one sentence
Wallet 9qz7 is a copy and launch-sniping bot: it buys a non-mayhem pump.fun coin in the same block as, or the block after, a buy of 0.5+ SOL. That buy is usually the creator's own launch buy or one from a wallet it has followed before, and usually lands within a second of launch.

### The coins it buys
- **Right behind a big buy.** In 91% of its buys, a buy of 0.5+ SOL landed in the same or the previous block, against 1.1% of the coins it skipped. For 71% of buys that big buy was in the same block (0.3% of skipped). This depends on same-block data, so it's a bot signal, not something a person could act on.
- **Bought in the launch block.** 64% of its buys happen when the coin is under 1 s old, against 0% of skipped coins. 76% happen under 10 s (24% of skipped).
- **The big buyer is the creator.** In 53% of buys the big buy is the creator's own launch buy (2.3% of skipped). The creator's own buy is 2+ SOL in 61% of buys vs 21% of skipped.
- **Mayhem mode is out.** 0.15% of its buys are mayhem coins, against 34% of skipped.
- **Links to a specific tweet.** 77% of buys vs 40% of skipped; no Twitter link at all is 9% vs 46%.
- **Third-party launch tool.** j7tracker is 39% of buys vs 17% of skipped, uxento 14% vs 4%, and pump.fun's own site (ipfs.io) only 29% vs 64%.
- **Creators it already knows.** 60% of buys are from a creator whose earlier coin it already bought (15% of skipped). 38% are from creators with more than 41 earlier coins that reached 5× (16% of skipped).
- **Priced in another token.** Coins priced in another token are slightly favoured: 25% of buys vs 16% of skipped.
- **Snipers at launch.** At least one sniper in the launch block: 75% of buys vs 34% of skipped.
- **Names.** No theme: the names follow the news of the moment (Yellow Vest, Wealth Spider, Call Inu). Meta and vamp counts are close between buys and skips (vamp 0 in 71% vs 63%), so it's neither chasing waves nor buying copies.

### Who it copies
It copytrades, and almost always from inside the same block.
- **How close behind:** 99.9% of its buys come within 3 blocks of the previous buy, and 81% sit in the same block behind it. In that block it is far back, typically 38–220 places behind.
- **Size of what it follows:** the trigger buy has a median of 2.7 SOL. Its follow rate rises with size: 0.16% for 0.5–1 SOL buys, 0.47% for 1–2 SOL and 0.61% for 5+ SOL. It almost never follows buys on PumpSwap (0.01%).
- **A list of wallets on top of that:** 72% of its buys come behind a big buyer it had followed before (0.5% of skipped). Wallets it follows far more than big buyers in general (lift 40–148):

| Wallet | Name | Times followed / big buys | Follow rate |
|---|---|---|---|
| 5keZDfGz… | – | 34/72 | 47% |
| 8WGf6wQq… | – | 34/75 | 45% |
| 62qEWURT… | – | 40/90 | 44% |
| 6ejT3iUN… | – | 44/101 | 44% |
| 9gnJFS3L… | – | 35/84 | 42% |
| 6F1kzJ3U… | – | 34/92 | 37% |
| 2MJQCrvZ… | – | 47/186 | 25% |
| HrDLkiLC… | – | 42/171 | 25% |
| 4vw54Bm… | decu | 48/317 | 15% |
| 3h65MmPZ… | – | 49/348 | 14% |
| VJSDW6S7… | – | 54/417 | 13% |
| CyaE1Vxv… | cented | 46/568 | 8% |

- **The list is long, though.** 2,375 wallets were followed at least once, and none accounts for more than about 2% of its buys. Overall it is a size-driven reaction to big early buys, especially creator launch buys, with a preferred list layered on top.

### When it buys
- **At launch:** it fires in or right after the launch block (median coin age 0 s, 64% under 1 s).
- **Later on:** the rest come within a block of a fresh buy of 0.5+ SOL.
- **Coins it buys look like this:** someone bought in the last 5 s (100% of buys vs 48% of skipped), market cap is above 38 SOL (62% vs 21%) and the curve is past 13% (74% vs 20%). These reflect the big buy it reacts to rather than separate reasons to buy.

### What it avoids
- Mayhem-mode coins.
- Coins with no buying in the last 5 s.
- Coins with no Twitter link.
- Plain pump.fun-site launches with small creator buys.
- PumpSwap (graduated) coins.
- Coins priced in USDC: 0.15% of buys vs 1.9% of skipped.

### Traits that don't matter
Name and ticker length, description, telegram, metas and trends, vamps, how many coins the creator launched in the last 24 h, bots waiting on the coin, holder concentration as a fixed trait.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| A buy of 0.5+ SOL in the same block just ahead (same-block) | 3 | 71% | 0.3% |
| A buy of 0.5+ SOL in the previous block | 2 | 20% | 0.8% |
| Coin under 1 s old (launch block) | 3 | 64% | 0% |
| The biggest buyer of the last 2 s is a wallet it followed before | 2 | 72% | 0.5% |
| The last buy before it came within 1 block | 1 | 99.8% | 9.4% |
| The last buyer is a wallet it followed before | 1 | 73% | 4.6% |
| The big buy is the creator's own launch buy | 1 | 53% | 2.3% |
| Coin under 10 s old | 1 | 76% | 24% |
| Twitter link points to a specific tweet | 1 | 77% | 40% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 6 or more. For one pick per moment, the top-scoring coin is taken if it scores 2 or more; ties go to the higher market cap.
- **Validation:** each coin alone, precision 0.974, recall 0.966, F1 0.970. One pick per moment, precision 0.998, recall 0.998, F1 0.998.
- **Against the simple learner's checklist:** it scored 0.960 and 0.995 on the same validation, so this playbook is slightly better.
- **Final:** I submitted this playbook; its held-out score isn't shown to me.

### Left unexplained and caveats
- **Same-block dependence:** the playbook leans on same-block signals that only a bot sees in time. Without the same-block sign, validation for each coin alone drops to 0.949.
- **"Followed before" counts:** these were counted on training time, so some of the gain may not carry to new periods if its list of wallets changes.
- **Missed buys:** about 3% of buys aren't caught. They come after small buys under 0.5 SOL, where it seems to snipe a fresh launch with no big trigger at all.
- **Older coins:** about 1% of picks go to an older coin (median 3 s old) that also had a big buy in the previous block.
- **Profile signs added little:** I tried two more signs, third-party launch tool and "creator it bought before"; adding them together with the 0.5-point mayhem sign dropped validation from 0.969 / 0.997 to 0.950 / 0.991. These traits describe its coins but don't pick them once the trigger is known.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| big_buy_same_block (3 points) | a buy of 0.5+ SOL landed in the same block just ahead (same-block signal) | 0.9477 | 0.7312 | 10.0366 | 0.9564 | 0.711 |
| big_buy_prev_block (2 points) | a buy of 0.5+ SOL landed in the previous block | 0.6667 | 0.1855 | 7.06 | 0.7168 | 0.196 |
| followed_big_buyer (2 points) | the biggest buyer of the last 2 s is a wallet it followed before | 0.9253 | 0.7325 | 9.7989 | 0.936 | 0.7255 |
| launch_block (3 points) | coin is under 1 s old (bought in its launch block) | 1.0 | 0.5887 | 10.5901 | 1.0 | 0.6348 |
| prev_buy_1_block (1 point) | the last buy before it was in the same or previous block | 0.5236 | 0.9987 | 5.545 | 0.5298 | 0.9981 |
| followed_last_buyer (1 point) | the last buyer before it is a wallet it followed before | 0.6478 | 0.7366 | 6.8598 | 0.6271 | 0.7323 |
| tweet_link (1 point) | twitter link points at a specific tweet | 0.1697 | 0.7823 | 1.7974 | 0.1701 | 0.7715 |
| big_buyer_is_creator (1 point) | the big buy is the creator's own launch buy | 0.696 | 0.4892 | 7.3705 | 0.7083 | 0.5279 |
| young (1 point) | coin under 10 s old | 0.2398 | 0.7191 | 2.5395 | 0.2494 | 0.7553 |
| **a score of 6 or more** | | **0.9612** | **0.9328** | 10.1794 | 0.973 | 0.9449 |
| **one pick per moment** | the top score of the moment, if 2 or more, ties to the higher tape_mcap_sol | **0.9879** | **0.9879** | 10.4619 | 0.9916 | 0.9913 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0672**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Feature `big_is_creator`: 

```python
def feature(row):
    w = row.get('lead_big_wallet'); c = row.get('coin_creator')
    if not w: return None
    return w == c
```

Feature `big_buy_recent`: 

```python
def feature(row):
    s = row.get('lead_big_slots_before'); v = row.get('lead_big_sol')
    if s is None or v is None: return 0
    return 1 if (s <= 1 and v >= 0.5) else 0
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h in ('metadata.j7tracker.io','meta.uxento.io','m.rapidlaunch.io','ipfs2.extraction.live','chubby-amethyst-finch.myfilebase.com')
```

Rule `big_buy_same_block`: a buy of 0.5+ SOL landed in the same block just ahead (same-block signal)

```python
def rule(row):
    s=row.get('lead_big_slots_before'); v=row.get('lead_big_sol')
    return s is not None and v is not None and s==0 and v>=0.5
```

Rule `big_buy_prev_block`: a buy of 0.5+ SOL landed in the previous block

```python
def rule(row):
    s=row.get('lead_big_slots_before'); v=row.get('lead_big_sol')
    return s is not None and v is not None and s==1 and v>=0.5
```

Rule `followed_big_buyer`: the biggest buyer of the last 2 s is a wallet it followed before

```python
def rule(row):
    a=row.get('lead_big_wallet_followed') or 0
    return a>=1
```

Rule `launch_block`: coin is under 1 s old (bought in its launch block)

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<1
```

Rule `prev_buy_1_block`: the last buy before it was in the same or previous block

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=1
```

Rule `followed_last_buyer`: the last buyer before it is a wallet it followed before

```python
def rule(row):
    b=row.get('lead_prev_wallet_followed') or 0
    return b>=1
```

Rule `tweet_link`: twitter link points at a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `big_buyer_is_creator`: the big buy is the creator's own launch buy

```python
def rule(row):
    return row.get('big_is_creator')==True
```

Rule `young`: coin under 10 s old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<10
```

