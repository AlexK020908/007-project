# Playbook: fhbh

Made by: agent. 24 turns, $1.05.

## What the agent found

### In one sentence
fhbh is a copy bot that buys very new pump.fun coins priced in a token other than SOL (pump, SPCX, tokenized stocks and similar), usually in the same block right after another wallet's buy of 0.5 SOL or more. It does this for whoever buys big, not for a fixed list of wallets.

### The coins it buys
- **Priced in a token other than SOL:** 95% of its buys vs 15% of skipped coins (5% vs 85% for SOL-priced). The main quote tokens are pumpCmXq… (25% vs 3%) and SPCX… (16% vs 2%), plus several Xs…/stock-style tokens (2–4% each vs under 0.5%). It never bought a USDC-priced coin (0% vs 1.4%). A coin priced this way is bought 40–50% of the time when available; a SOL-priced coin, 0.6%.
- **Never mayhem mode:** 0% of buys vs 30% of skipped coins.
- **Twitter link to a specific tweet:** 85% vs 38%. No Twitter link: 8% vs 44%; profile link: 7% vs 18%; community link: 0.1% vs 0.2%. It has often bought off the same tweet author before: author bought from at least once in 48% of buys vs 16% of skipped coins.
- **Third-party launch tools:**
  - pump.fun's own site (ipfs.io): 26% vs 65%.
  - metadata.j7tracker.io: 43% vs 16%.
  - meta.uxento.io: 9% vs 4%.
  - m.rapidlaunch.io: 6% vs 1%.
  - md.sdfgsdfsdf.uk: 4% vs 1%.
  - These shares mostly follow the non-SOL pricing. Among non-SOL coins the tool matters much less, and as a sign it lowered validation.
- **Serial creators with past hits:** creator had 42+ earlier coins reach 5x in 42% vs 15%. Creator whose coins it had bought before: 64% vs 16%. Neither added anything as a sign.
- **Big launch:** creator's own launch buy of 2+ SOL: 67% vs 21%. Two or more snipers in the launch block: 49% vs 20%.
- **No description:** 76% vs 52%.

### Who it copies
- **It copies trades, almost always within one block.**
  - 98% of its buys come within 4 blocks of the previous buy; that is true of 19% of skipped coins.
  - 76% land in the same block as another wallet's buy (4% for skipped coins). The median buy is 73 places behind that buy in the block, and the spread runs from 1 to over 1,000 places.
  - The biggest buy in the 2 seconds before was 0.5 SOL or more in 88% of buys vs 5% of skipped coins. Its median size is 1.5 SOL, against 0.1 SOL for skipped coins.
- **Who it follows: any big buyer, not a list.**
  - It bought right after at least one big buy (0.5+ SOL) by 7,982 different wallets.
  - On non-SOL-priced coins still on the bonding curve, it follows 2.6% of all big buys, 14 times the overall rate. On SOL-priced coins it follows almost none (lift 0.09).
  - The follow rate barely depends on buy size (lift 0.9–1.3 for 0.5–5 SOL).
- **Top repeat leaders:** these come up often, but mostly because they trade the same coins.

| Wallet | Name | Times followed | Follow rate | Lift |
|---|---|---|---|---|
| 9qz7cWBq… | 9qz7 | 197 | 1.9% | 11 |
| CyaE1Vxv… | cented | 68 | 4.9% | 27 |
| BuekUk3Y… | – | 65 | 3.9% | 22 |
| ardinRsN… | truno | 53 | 6.2% | 35 |
| 4vw54Bm… | decu | 51 | 5.5% | 30 |

- **A wallet list adds nothing.** A sign for "it has followed this biggest buyer 2+ times before" (37% of buys vs 0.6% of skipped coins) did not improve validation.
- **Bot-only signal:** any rule that relies on same-block buys needs to see the leader's transaction before it lands, which only a bot can do.

### When it buys
- **Very young coins:** 68% of buys are 9 seconds old or less (22% of skipped coins); the median is 3 seconds against 21.
- **The coin is busy right then:**
  - At least one buy in the last 5 seconds: 99.9% of buys vs 42%. Six or more: 48% vs 10%.
  - Last trade under 1 second earlier: 95% vs 17%.
- **Already moving:**
  - Market cap above 37 SOL: 70% vs 20%.
  - Curve progress above 13%: 84% vs 19%.
  - Top 10 holders own more than 11% of supply: 82% vs 19%.

### What it avoids
- Coins priced in SOL, USDC-priced coins (0 buys) and mayhem coins.
- Coins with no Twitter link or only a profile link.
- Quiet coins: with no buy in the last 5 seconds, it bought 1 of about 4,400 such rows.
- Older coins with no fresh buy in the last 5+ blocks.
- Long descriptions: over 65 characters in 5% of buys vs 16%.

### Traits that don't matter
Name and ticker length, metas, same-ticker trends, vamps, telegram, website, cashback option, its own recent buying pace, and failed transactions from waiting bots. Name themes are just whatever is launching at the time (Tesla/Elon, GTA, Inu clones), and it buys copies as readily as originals.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Priced in a token other than SOL | 3 | 95% | 15% |
| A buy of 0.5+ SOL in the same block just ahead (same-block, bot-only) | 2 | 68% | 0.8% |
| Last buy landed in the same or the previous block | 1 | 95% | 9% |
| A buy of 0.5+ SOL within the last block | 1 | 70% | 1.2% |
| Last buy within 5 blocks (about 2 seconds) | 1 | 99% | 22% |
| Twitter link points to a tweet | 1 | 85% | 38% |

- **Thresholds:**
  - A coin judged alone counts as a buy at a score of 6 or more (out of 9).
  - In each moment the playbook takes the top-scoring coin if it scores 1 or more. Ties go to the larger recent big buy (`lead_big_sol`).
- **Validation:**
  - Each coin alone: precision 0.917, recall 0.946, F1 0.931.
  - One pick per moment: precision 0.975, recall 0.983, F1 0.979.
  - The simple-learner checklist I started from scored 0.899 and 0.962.
- **Without the same-block sign:** a version a person could follow (big buy within the last block worth 2 points) still scored 0.912 and 0.969 on validation.

### Left unexplained and caveats
- **Wrong picks:** about 2% of moments go to a skipped coin, typically one whose last buy was 1–2 blocks earlier rather than in the same block. XGBoost gets 70% of those right, mostly from the same-block size and the buyer's position in the block.
- **Older buys:** 17% of buys are on coins more than 32 seconds old. The playbook catches them through the recent big buy, not through anything about the coin.
- **Skipped coins skew older** than bought ones, so the youth and activity gaps partly reflect how the sample was drawn.
- **Follow counts are from training time only** (`lead_*_followed`). A fixed list may not carry over to new weeks, which is one reason I left it out.
- **The quote-token mix may change:** it depends on which quote tokens are popular, so a new quote token (or a move back to SOL) would weaken the strongest sign.
- **Final score unknown:** the final playbook was submitted; its held-out score is reported separately and I haven't seen it.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| non_sol_quote (3 points) | priced in a token other than SOL | 0.3632 | 0.9536 | 3.9271 | 0.3834 | 0.9483 |
| prev_buy_1slot (1 point) | last buy landed same or previous block | 0.5336 | 0.9552 | 5.7688 | 0.522 | 0.9534 |
| same_block_big (2 points) | 0.5+ SOL bought in the same block just ahead (bot-only signal) | 0.9085 | 0.7 | 9.8223 | 0.9066 | 0.6906 |
| tweet_link (1 point) | twitter link to a tweet | 0.1783 | 0.8847 | 1.9277 | 0.1842 | 0.852 |
| big_buy_1slot (1 point) | 0.5+ SOL buy within the last block | 0.8503 | 0.7262 | 9.1929 | 0.8615 | 0.7041 |
| buy_last_5slots (1 point) | last buy within 5 blocks (~2s) | 0.3255 | 0.9863 | 3.5187 | 0.316 | 0.986 |
| **a score of 6 or more** | | **0.9267** | **0.9262** | 10.0194 | 0.9239 | 0.9119 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher lead_big_sol | **0.9671** | **0.9809** | 10.4561 | 0.9714 | 0.9803 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.0738**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Feature `non_sol_quote`: 

```python
def feature(row):
    q = row.get('coin_quote')
    return q is not None and q != 'SOL'
```

Feature `big_buy_1slot`: 

```python
def feature(row):
    v = row.get('lead_big_sol'); s = row.get('lead_big_slots_before')
    return v is not None and s is not None and v >= 0.5 and s <= 1
```

Rule `non_sol_quote`: priced in a token other than SOL

```python
def rule(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Rule `prev_buy_1slot`: last buy landed same or previous block

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=1
```

Rule `same_block_big`: 0.5+ SOL bought in the same block just ahead (bot-only signal)

```python
def rule(row):
    v=row.get('lead_same_block_sol')
    return v is not None and v>=0.5
```

Rule `tweet_link`: twitter link to a tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `big_buy_1slot`: 0.5+ SOL buy within the last block

```python
def rule(row):
    v=row.get('lead_big_sol'); s=row.get('lead_big_slots_before')
    return v is not None and s is not None and v>=0.5 and s<=1
```

Rule `buy_last_5slots`: last buy within 5 blocks (~2s)

```python
def rule(row):
    v=row.get('lead_prev_slots_before')
    return v is not None and v<=5
```

