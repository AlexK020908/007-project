# Playbook: fhbh

Made by: agent. 18 turns, $0.82.

## What the agent found

### In one sentence
Wallet fhbh is a copy bot. It buys pump.fun coins that are priced in another token rather than SOL (95% of its buys vs 15% of skipped coins), and it buys within a block of a fresh buy of 0.5 SOL or more, usually in that same block.

### The coins it buys
- **Priced in a token other than SOL:** 95% of its buys vs 15% of skipped coins. Coins priced in SOL are only 0.6% bought, against 25–50% for the other tokens. The two main ones are the pump token (`pumpCmXq…`, 25% of buys vs 3.4%) and `SPCXxcq…` (16% vs 2.3%).
- **Never mayhem mode:** 0% of its buys vs 30% of skipped coins.
- **A tweet as the Twitter link:** 85% of its buys vs 38%. Coins with no Twitter link are 8% of buys vs 44%, and a profile link 7% vs 18%. The tweet is usually fresh: 31% of buys have a tweet under 8 s old at launch, vs 8% of skipped coins.
- **A third-party launch tool:** j7tracker 43% vs 16%, uxento 9% vs 4%, rapidlaunch 6% vs 1%. pump.fun's own site (ipfs.io) is 26% vs 65%.
- **A big creator buy at launch:** 2 SOL or more in 67% of its buys vs 21%. Snipers in the launch block in 73% vs 38%. 5 or more SOL bought in the first 5 s in 60% vs 21%.
- **A creator it has bought from before:** 64% of its buys vs 16%. Creators that already had a 5x coin: 78% vs 49%.
- **A known wallet already in:** 17% of its buys vs 2.4%. These are 9qz7, cented, decu and truno.
- **No description:** 76% of its buys vs 52%.

Most of these profile traits come along with the non-SOL pricing. Once that is in the checklist, the tweet link and the creator history added nothing on validation.

### Who it copies
Yes, it copytrades.
- **How close:** 95% of its buys come within 1 block of the previous buy (9% of skipped coins). 76% land in the same block right behind other buys (3.6% of skipped coins). Typically it is about 70–100 places behind in that block.
- **What size:** in 69% of its buys a buy of 0.5 SOL or more landed in the same or previous block, vs 1.2% of skipped coins. The median biggest buy just before it is 1.48 SOL.
- **Who:** mostly it reacts to any big buy on a coin priced in another token. Its follow rate there is 2.6%, against 0.02% on coins priced in SOL. The rate doesn't rise with size: 0.16% at 0.5–1 SOL, 0.23% at 1–2 SOL, 0.10% at 5 SOL and up.
- **Wallets it follows more than most:** none of these accounts for more than about 5% of its buys.
  - truno `ardinRs…`: 53 followed of 849 big buys (6.2%, 35x the usual rate)
  - decu `4vw54Bm…`: 51 of 933 (5.5%, 30x)
  - cented `CyaE1Vx…`: 68 of 1,403 (4.9%, 27x, 96% in the same block)
  - `BuekUk3Y…`: 65 of 1,677 (3.9%)
  - 9qz7 `9qz7cWB…`: 197 of 10,238 (1.9%, 11x)
- **Repeat leaders:** in 52% of its buys the biggest recent buyer is a wallet it had followed before, vs 1.2% of skipped coins.
- **Caveat:** these same-block signals are only visible to a bot. A person could not act on them in time.

### When it buys
- **Very early:** 68% of its buys come at age 9 s or less (22% of skipped coins), and 51% at 3 s or less.
- **In the middle of a buying burst:** at least one buy in the last 5 s in 99.9% of its buys vs 42% of skipped coins. 6 or more buys in that window: 48% vs 10%.
- **Already pumped:** market cap above 37 SOL in 70% vs 20%. Curve 13% filled or more in 84% vs 19%. Price up 25% or more since the first trade in 69% vs 21%.

### What it avoids
- Mayhem coins (never bought).
- Coins priced in USDC (`EPjF…`): 0 of 546 seen were bought.
- Quiet coins: no trade for 3 s or more means almost never bought (0.05% of buys vs 55% of skipped coins).
- Coins with no launch details or a Google Storage link.
- Telegram-promoted coins.

### Traits that don't matter
These made no real difference: name and ticker length, name themes, metas and same-ticker trends, vamps, the website link, how fast it had been buying lately, failed-transaction bots waiting on the coin, and how many coins the creator launched.

### The playbook
| Sign | Points | Share of its buys | Share of skipped coins |
|---|---|---|---|
| Priced in a token other than SOL | 3 | 95% | 15% |
| Last trade within 1 block | 2 | 95% | 9% |
| A buy of 0.5+ SOL in the same or previous block | 2 | 69% | 1.2% |
| At least one buy in the same block just ahead (bot-only) | 1 | 76% | 3.6% |
| Biggest recent buyer is a wallet it followed before | 1 | 52% | 1.2% |
| Coin 3 s old or less | 1 | 51% | 7% |
| A known wallet (9qz7, cented, decu, truno) already bought | 1 | 17% | 2.4% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 6 or more. For one pick per moment, it takes the top-scoring coin if it scores 1 or more, with ties going to the coin with more SOL bought in the last 5 s.
- **Validation:** each coin alone, precision 0.924, recall 0.950, F1 0.937. One pick per moment, precision 0.979, recall 0.982, F1 0.980.
- **Against the simple checklist** (0.899 and 0.962), that is a clear gain. The final playbook has been submitted; its held-out score isn't reported here.

### Left unexplained and caveats
- Most of the checklist's strength comes from timing signals in the same or the next block, which only a bot could use. Without them, only the profile is left: priced in another token, not mayhem, and a tweet link.
- About 5% of its buys are coins priced in SOL, for example AI16Z at 410 SOL market cap. These are fast buys right behind a big buy, and the checklist mostly misses them.
- The remaining wrong picks are coins sitting far back in a crowded block (about 300 places behind vs 94) with little SOL bought in the same block. The missed buys came 2–3 blocks behind the leader.
- The list of followed wallets is counted on training time only, and it may drift.
- Skipped coins are older than the coins it buys, so part of the "fresh" sign is just about age.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| non_sol (3 points) | priced in a token other than SOL | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| last_trade_now (2 points) | last trade within 1 block | 0.5336 | 0.9552 | 5.7688 | 0.522 | 0.9534 |
| big_buy_now (2 points) | a buy of 0.5+ SOL in the same or previous block | 0.8503 | 0.7262 | 9.1929 | 0.8615 | 0.7041 |
| same_block (1 point) | another buy lands in the same block just ahead (bot-only signal) | 0.7097 | 0.7694 | 7.6727 | 0.689 | 0.7676 |
| followed_wallet (1 point) | biggest recent buyer is a wallet it followed before | 0.8468 | 0.5678 | 9.1549 | 0.8129 | 0.5237 |
| fresh (1 point) | coin 3 s old or less | 0.433 | 0.5033 | 4.6814 | 0.4232 | 0.5127 |
| known_in (1 point) | a known wallet (9qz7, cented, decu, truno) already bought | 0.4025 | 0.1781 | 4.3513 | 0.412 | 0.1661 |
| **a score of 6 or more** | | **0.9264** | **0.9355** | 10.0158 | 0.9289 | 0.9251 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.9803** | **0.9803** | 10.5988 | 0.9761 | 0.9774 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0645**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Feature `non_sol`: 

```python
def feature(row):
    q = row.get('coin_quote')
    return q is not None and q != 'SOL'
```

Rule `non_sol`: priced in a token other than SOL

```python
def rule(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Rule `last_trade_now`: last trade within 1 block

```python
def rule(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Rule `big_buy_now`: a buy of 0.5+ SOL in the same or previous block

```python
def rule(row):
    v=row.get('lead_big_sol'); s=row.get('lead_big_slots_before')
    return v is not None and v>=0.5 and s is not None and s<=1
```

Rule `same_block`: another buy lands in the same block just ahead (bot-only signal)

```python
def rule(row):
    v=row.get('lead_same_block_buys')
    return v is not None and v>=1
```

Rule `followed_wallet`: biggest recent buyer is a wallet it followed before

```python
def rule(row):
    v=row.get('lead_big_wallet_followed')
    return v is not None and v>=1
```

Rule `fresh`: coin 3 s old or less

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<=3
```

Rule `known_in`: a known wallet (9qz7, cented, decu, truno) already bought

```python
def rule(row):
    v=row.get('who_known_buyers')
    return v is not None and v>=1
```

