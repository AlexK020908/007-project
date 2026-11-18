# Playbook: 3pwx

Made by: agent. 22 turns, $1.20.

## What the agent found

### In one sentence
Wallet 3pwx is a copy bot. It buys coins that a fixed group of 8 wallets created or already bought, usually in the same block as their buy. When none of those wallets is involved, it buys tweet-linked pump.fun coins made with third-party launch tools that had a busy, heavily sniped launch and then fell 30% or more from their high.

### The coins it buys
(1,328 buys against 13,239 skipped coins in the rows explored.)
- **One of its 8 followed wallets is involved** (created the coin, was among the first 10 buyers, or bought in the last 30 s): 42% of its buys vs 0.02% of skipped coins. When this is true it bought 99.5% of the time.
- **The Twitter link points to a specific tweet**: 91% vs 38%. Coins with no Twitter link are 3% of buys vs 48% of skipped coins. The tweets are very fresh: 61% of buys link a tweet posted less than 35 s before the coin (or just after it), vs 17% of skipped coins. It comes back to the same tweet authors: 43% of buys are off an author it had already bought from at least twice, vs 9%. Ikarbro (99 buys) and SERKOpfs (48) are the clearest; when they were the author it bought about 90% of the time.
- **It returns to the same creators**: 59% of buys are from a creator whose coins it had bought before, vs 11%. In 11% of buys the creator is one of the 8 followed wallets, vs 0.02%.
- **Launch tool**: third-party tools make up 77% of buys vs 29% of skipped coins, against pump.fun's own site (ipfs.io) at 21% vs 68%.
  - storage.googleapis.com: 15% vs 0.9% (it bought 63% of these).
  - meta.uxento.io: 17% vs 5%.
  - metadata.j7tracker.io: 30% vs 14%.
  - m.rapidlaunch.io: 5% vs 2%.
- **A hot launch**:
  - 2+ wallets sniped the launch block: 65% vs 23%.
  - The creator bought 3+ SOL in its own launch block: 63% vs 21%.
  - 10+ SOL came in during the first 5 seconds: 69% vs 21%.
  - Bots sent 360+ failed transactions waiting on the coin: 58% vs 12%.
- **Already has a crowd**: 8+ holders 87% vs 20% (median 24 holders vs 2). Market cap of 38.6+ SOL 56% vs 22%; almost none of its buys are below 28 SOL.
- **Known wallets** (9qz7, truno, decu, cented, fhbh_copybot) already in: 17% vs 2%.
- **Mayhem mode**: never bought (0% vs 32% of skipped coins). Cashback launches: 30% vs 12%.

### Who it copies
It copytrades a fixed list of wallets; it does not react to any big buy:
- Across all 0.5+ SOL buys by anyone, its follow rate is effectively zero, and it does not rise with size. 5+ SOL buys were followed only once.
- 31% of its buys come right after the previous buyer was a wallet it had followed before, vs 1% of skipped coins.
- 27% come right after the biggest buy of the previous 2 s was by such a wallet, vs 0.05%.
- Of the follows the leaders tool counted, 81% were in the leader's own block. On average the follow lands 0.2 blocks later and about 54 places behind in that block. For the top leaders it is about 14–22 places behind.

The followed wallets (how many of their big buys it followed, and the rate):

| Wallet | Times followed | Follow rate |
|---|---|---|
| ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP | 163 of 932 | 17.5% |
| Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH | 128 of 1,024 | 12.5% |
| H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM | 88 of 755 | 11.7% |
| 3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX | 31 of 664 | 4.7% |
| 4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa | 23 of 460 | 5.0% |
| DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK | 41 of 1,100 | 3.7% |
| 4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt | 12 of 698 | 1.7% |
| 5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n | 7 of 467 | 1.5% |

None of them is a named wallet. Some of them also create coins the wallet then buys, which looks like a team or cluster rather than outside traders.

### When it buys
- **Timing:** buys sit later in the window than the coins it skips: 43% are 136–570 s old vs 23%.
- **Curve progress:** 66% are past 13.6% of the bonding curve, vs 21%.
- **Busy tape:** median 105 traders vs 6.
- **After the first pump:** among tweet-linked coins with 8+ holders, 78% of buys are 30% or more below their high, vs 38% of skipped coins. In that same group, 34% fell 13%+ in the last 30 s (vs 15%), and the top 10 holders own under 20% in 69% of buys (vs 41%).
- **The trigger:** right behind a followed wallet, or right after the tape gets busy again. Its picks have a median of 0 s since the last trade. The wrong picks are quieter: a median of 4 s since the last trade and 35 blocks since the previous buy.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins priced in USDC (EPjF…): 0 buys out of 406.
- Coins with no Twitter link: 3% of buys vs 48% of skipped coins.
- Coins with 0–1 holders: 3% vs 40%.
- Coins nobody sniped: 13% vs 62%.
- Dev buys under 0.1 SOL: 1% vs 27%.
- Copies of coins that already took off (3+ rising look-alikes): 2% vs 8%.
- Coins whose creator holds 0.04–1.3% of supply: 3% vs 22%.

### Traits that don't matter
- Ticker length, its own buying pace in the last hour, telegram and website links, and v1/v2 launch type.
- Name length leans only slightly long, and metas are mild (1–2 similar names in the hour: 37% vs 23%).
- The names are one-off jokes and news (Jim-Bob, Buy & Sleep, sad hamster), not a theme.

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| One of the 8 followed wallets created it, is among the first 10 buyers, or bought in the last 30 s | 3 | 42% | 0.02% |
| Right behind a followed wallet: the previous buyer, or the biggest buy of the last 2 s, is a wallet it has followed before (usually same block, so bot-only) | 3 | 33% | 1% |
| The Twitter link is a specific tweet | 2 | 91% | 38% |
| 8+ holders | 1 | 87% | 20% |
| 5+ SOL bought in the first 5 seconds | 1 | 89% | 31% |
| Made with a third-party launch tool (not ipfs.io) | 1 | 77% | 29% |
| Price 30%+ below its high | 1 | 64% | 39% |
| Top 10 holders own under 20% | 1 | 70% | 85% (only useful together with the others) |

- **Thresholds:** a coin judged alone counts as a buy at 7+ points. For one pick per moment, it takes the top coin if it scores 4+; ties go to the coin with more trades.
- **Validation:**
  - Each coin alone: precision 0.81, recall 0.81, F1 0.81.
  - One pick per moment: precision 0.89, recall 0.89, F1 0.89.
  - Together that is 1.70, against the 1.51 bar from the simple single-column checklist.
- **Submitted:** this checklist was submitted as final. Its held-out score isn't shown to me, so I can't report it.

### Left unexplained and caveats
- **Same-block dependence:** the two 3-point signs carry most of the score. Dropping the wallet-list sign cuts one-pick F1 from 0.89 to 0.84. Both depend largely on same-block trades, which only a bot can act on; a person couldn't see them in time.
- **The 8 wallets came from training data:** if the cluster rotates to new addresses, those signs stop working.
- **Independent buys are the weak spot:** about 53% of buys have no followed wallet involved, and that is where the misses are. XGBoost still picks the right coin in about 57% of the moments the checklist gets wrong, mainly by using how recent the last trade was.
- **Signs that didn't help:**
  - Repeat creator, repeat tweet author, waiting bots, a trade in the last second, cashback, 20+ holders and 200+ trades all separate buys from skips on their own, but none improved validation.
  - Repeat creator, waiting bots and a trade in the last second made it worse; the others made no difference.
- **Age bias:** skipped coins tend to be younger, so part of the "8+ holders" and "past 30 s" signal is just age.

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| list_wallet_in (3 points) | one of the 8 followed wallets created it, was among first buyers, or bought in last 30s | 1.0 | 0.4448 | 10.9925 | 0.9963 | 0.4673 |
| behind_followed (3 points) | last buy or biggest buy in 2s was by a wallet it followed before | 0.7826 | 0.3224 | 8.6029 | 0.7974 | 0.3869 |
| tweet_link (2 points) | Twitter link is a specific tweet | 0.1931 | 0.7746 | 2.1224 | 0.1991 | 0.9173 |
| holders8 (1 point) | 8+ holders | 0.3144 | 0.8522 | 3.4564 | 0.3019 | 0.8606 |
| launch_sol (1 point) | 5+ SOL in first 5s | 0.2305 | 0.8284 | 2.5336 | 0.2278 | 0.8953 |
| third_party_host (1 point) | launched with third-party tool | 0.2205 | 0.706 | 2.424 | 0.2183 | 0.7767 |
| dipped (1 point) | price 30%+ below its high | 0.1313 | 0.5299 | 1.4432 | 0.147 | 0.6611 |
| spread_holders (1 point) | top 10 hold under 20% | 0.0612 | 0.5627 | 0.673 | 0.0789 | 0.7253 |
| **a score of 7 or more** | | **0.7938** | **0.5746** | 8.726 | 0.7715 | 0.701 |
| **one pick per moment** | the top score of the moment, if 4 or more, ties to the higher tape_trades | **0.7079** | **0.709** | 7.7816 | 0.8184 | 0.8184 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4254**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9675, picks the bought coin 0.8284 of the time.

## Exact rules

Feature `lead_in_list`: 

```python
L={'ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP','Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH','H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM','DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK','3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX','4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa','4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt','5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n'}
def feature(row):
    return (row.get('lead_prev_wallet') in L) or (row.get('lead_big_wallet') in L)
```

Feature `creator_in_list`: 

```python
L={'ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP','Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH','H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM','DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK','3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX','4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa','4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt','5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n'}
def feature(row):
    return row.get('coin_creator') in L
```

Feature `any_list_in_buyers`: 

```python
L={'ArxbN4We6q3eLZghRLxjNkcpy3ab2NtkLhnxCDFa5fqP','Bprq81MfAvWerioqUyNZDtn3eQZbXj2RamEacC8wKboH','H63DbhSGinAc9dvN4e9WtvnKYxbxUURY5BUsF3EufhGM','DbPzFfzmaFq1KHyqUk4SrfvQnXVokyui9sJg4a2JW8SK','3FPjPxj8yzky1LKcGguko3immEbWz1m3ViSqPMAVyTpX','4F6ZbYX2ZRd7zV14zmY3dciTnm14hWD9prskde3dnPSa','4t8yRa4k2MWk5bDtmjULjaHEKog99FXELqNBoYigHgYt','5749GTZqyW1s6xHmovPS6SgBHm9XYxVpAGdi5EJkjg3n'}
def feature(row):
    s=(row.get('who_buyers_30s') or '')+' '+(row.get('who_first_buyers') or '')+' '+(row.get('coin_creator') or '')
    return any(w in s for w in L)
```

Rule `list_wallet_in`: one of the 8 followed wallets created it, was among first buyers, or bought in last 30s

```python
def rule(row):
    return bool(row.get('any_list_in_buyers'))
```

Rule `behind_followed`: last buy or biggest buy in 2s was by a wallet it followed before

```python
def rule(row):
    return (row.get('lead_prev_wallet_followed') or 0)>=1 or (row.get('lead_big_wallet_followed') or 0)>=1
```

Rule `tweet_link`: Twitter link is a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `holders8`: 8+ holders

```python
def rule(row):
    return (row.get('holders') or 0)>=8
```

Rule `launch_sol`: 5+ SOL in first 5s

```python
def rule(row):
    return (row.get('launch_sol_in_5s') or 0)>=5
```

Rule `third_party_host`: launched with third-party tool

```python
def rule(row):
    return row.get('coin_launch_host') not in ('ipfs.io',None,'')
```

Rule `dipped`: price 30%+ below its high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v<=-0.3
```

Rule `spread_holders`: top 10 hold under 20%

```python
def rule(row):
    v=row.get('holders_top10_share')
    return v is not None and v<0.2
```

