# Playbook: pxgq

Made by: agent. 22 turns, $1.21.

## What the agent found

### In one sentence
Wallet pxgq doesn't copy anyone. It picks new pairs that already have some traction: not mayhem mode, 10+ holders, a market cap of about 35–200 SOL, a coin at least two minutes old that is still being bought but has pulled back from its high. It also leans hard toward creators whose coins it has bought before.

### The coins it buys
- **Not mayhem mode.** 0.2% of its buys are mayhem coins vs 27% of skipped coins. It almost never touches them.
- **Real holder base.** 74% of its buys have 10+ holders vs 23% of skipped. The median is 26 holders for buys vs 2 for skipped, and the median holder count grew by 5 in the previous minute vs 1.
- **Mid-curve market cap.** 68% of its buys sit at 35–200 SOL vs 22% of skipped. Among coins that already have 10+ holders, it avoids the big ones: only 10% of its buys are above 145 SOL vs 30% of skipped. Median curve progress is 0.30 for buys vs 0.02 for skipped.
- **Creators it has bought before.** 39% of its buys come from a creator it had bought from before vs 13% of skipped. 18% come from a creator it had bought 5 or more times vs 3% of skipped.
- **Pulled back, not dumped.** 64% of its buys are 3–50% below their high vs 35% of skipped. Among coins with 10+ holders, it avoids coins sitting right at their high (16% vs 28%) and coins down more than half (16% vs 28%).
- **Launch.** It prefers launches with snipers (72% of buys had at least one vs 43% of skipped) and a dev buy of 0.5 SOL or more (73% vs 48%). Among coins with traction it avoids the most heavily bundled launches: only 10% of its buys took in more than 23 SOL in the first second vs 30% of skipped.
- **Socials.** 82% of its buys have a Twitter link vs 55% of skipped: 54% a tweet (vs 37%) and 27% a profile (vs 18%). 58% have a website vs 37%. This mostly overlaps with traction; adding a Twitter sign lowered validation, so it isn't in the playbook. It slightly favours fresh tweets (posted 10–37 s before launch: 19% of buys vs 8% of skipped) and tweet authors it bought from before (25% vs 12%). Neither added anything as a sign.
- **Known wallets already in.** 13% of its buys vs 4% of skipped had one. This overlaps with traction.

### Who it copies
It does not copytrade a list. Only 265 of its 1,844 buys (14%) landed right behind someone's 0.5+ SOL buy. Those were spread over 322 different wallets, each followed at most 4 times, with no named wallets. The most-followed were ARu4n5mF… and sssssDdM…, 4 times each, with lift of 1.05 and 3.7. The follow rate falls as buys get bigger (lift 1.41 for 0.5–1 SOL buys, 0.23 for 5+ SOL), which is the opposite of reacting to whales.

It does buy into an active tape: 52% of its buys come within 9 blocks of the previous buy vs 23% of skipped coins. Only 8% of its buys share a block with an earlier buy. "The last buyer is a wallet it followed before" shows up in 14% of buys vs 2% of skipped, but those counts are tiny (1–4 per wallet). I read it as a byproduct of buying busy coins, not copying.

### When it buys
- The coin is at least 2 minutes old (59% of buys vs 37% of skipped; median age about 200 s).
- The coin is being bought right now: 4 or more buyers in the last 30 s (73% vs 27%) and a trade in the last 2 s (62% vs 30%).
- The price is up more than 1% over the last 30 s (48% vs 14%).

Time of day and how long since its own last buy make no difference.

### What it avoids
- Mayhem-mode coins.
- Coins with 0–1 holders: only 6% of its buys vs 38% of skipped.
- Coins priced in USDC: 0.4% of its buys vs 2.5% of skipped.
- Coins already above about 150–200 SOL market cap, or already on PumpSwap (4% vs 7%).
- Heavily bundled launches.
- Coins down more than 50% from their high.
- Vamps (look-alikes of a coin that already took off): 16% of its buys vs 27% of skipped.
- Creators launching many coins a day (35+ in 24 h): 13% of its buys vs 23% of skipped.

### Traits that don't matter
Launch tool (ipfs.io 63% vs 67%, j7tracker 15% vs 14%), Telegram, description length, name or ticker length, name metas and trends, and hour of day make little or no difference.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Not mayhem mode | 2 | 99.8% | 73% |
| 10+ holders | 2 | 74% | 23% |
| Market cap 35–200 SOL | 2 | 68% | 22% |
| Bought 5+ of this creator's coins before | 2 | 20% | 4% |
| Bought this creator's coins at least once before | 1 | 39% | 13% |
| At least 120 s old | 1 | 59% | 37% |
| 4+ buyers in the last 30 s | 1 | 73% | 27% |
| Price up more than 1% over the last 30 s | 1 | 48% | 14% |
| 3–50% below its high | 1 | 64% | 35% |
| Under 20 SOL bought in the first second | 1 | 91% | 92% |
| Last or biggest recent buyer is a wallet it bought behind before (sometimes same-block) | 1 | 14% | 2% |

- **Thresholds:** a coin judged alone counts as a buy at 10+ points out of 15. For one pick per moment, the top-scoring coin is taken if it has 6+ points; ties go to the older coin.
- **Validation:** each coin alone, precision 0.47, recall 0.58, F1 0.52. One pick per moment, precision 0.56, recall 0.56, F1 0.56. The automatic starting checklist scored 0.46 and 0.48.
- **Submitted:** this checklist is the final one. The submitted version is call 15 (cap up to 200 SOL), which scored essentially the same as call 7 (cap up to 150 SOL): 1.080 vs 1.080 for the two F1s added.

### Left unexplained and caveats
- **About a quarter of buys are early, low-cap coins.** 27% of its buys are under 35 SOL market cap, and the playbook mostly misses them; they look like any other fresh launch.
- **Wrong picks skew younger.** Wrong picks are younger coins (median 126 s vs 200 s), so it may wait longer than 2 minutes in ways a single age threshold can't capture.
- **XGBoost does better.** In about 44% of the moments where the playbook picked a skipped coin, XGBoost picked the bought one.
- **The weak sign.** The "under 20 SOL in the first second" sign barely separates on its own (91% vs 92%), but removing it lowered validation.
- **The followed-wallet sign.** It rests on counts of only 1–4 per wallet, and some of those buys are same-block, which only a bot could act on.
- **Some signs are partly just age.** Several traction signs (holders, market cap, age) partly reflect older coins in the skipped pool.
- **Its buy size changed over the window.** The median of its last 20 buys went from about 0.05 to 1.6 SOL, so its style may have changed over time.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| not_mayhem (2 points) | not a mayhem-mode coin | 0.1213 | 0.9941 | 1.3339 | 0.1205 | 0.9988 |
| holders_10 (2 points) | 10+ holders | 0.1986 | 0.4878 | 2.1842 | 0.2347 | 0.7366 |
| mcap_mid (2 points) | market cap 35-200 SOL | 0.1731 | 0.4433 | 1.9036 | 0.2301 | 0.7008 |
| age_120 (1 point) | at least 2 minutes old | 0.1269 | 0.377 | 1.3964 | 0.1346 | 0.588 |
| buyers30_4 (1 point) | 4+ buyers in last 30s | 0.1733 | 0.5659 | 1.9059 | 0.2075 | 0.706 |
| rising30 (1 point) | price up over last 30s | 0.2012 | 0.3392 | 2.2131 | 0.2494 | 0.4648 |
| pullback (1 point) | 3-50% below its high | 0.1321 | 0.5869 | 1.4532 | 0.1528 | 0.6287 |
| light_launch (1 point) | under 20 SOL bought in the first second | 0.0912 | 0.9421 | 1.0033 | 0.0915 | 0.9199 |
| creator_repeat (1 point) | wallet bought this creator's coins before | 0.1291 | 0.2099 | 1.4205 | 0.2458 | 0.4301 |
| creator_repeat5 (2 points) | bought 5+ of this creator's coins before | 0.1704 | 0.1083 | 1.8745 | 0.3487 | 0.232 |
| followed_prev (1 point) | last buyer is a wallet it followed before | 0.3023 | 0.0655 | 3.3256 | 0.435 | 0.147 |
| **a score of 10 or more** | | **0.3317** | **0.2888** | 3.649 | 0.478 | 0.5562 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher coin_age_s | **0.3041** | **0.2939** | 3.3449 | 0.5443 | 0.5397 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.7112**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Feature `holders_growth_60s`: 

```python
def feature(row):
    h=row.get('holders'); h0=row.get('holders_60s_ago')
    if h is None: return None
    return h-(h0 or 0)
```

Rule `not_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return str(row.get('coin_mayhem')) != 'True'
```

Rule `holders_10`: 10+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `mcap_mid`: market cap 35-200 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and 35<=v<=200
```

Rule `age_120`: at least 2 minutes old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v>=120
```

Rule `buyers30_4`: 4+ buyers in last 30s

```python
def rule(row):
    v=row.get('tape_buyers_30s')
    return v is not None and v>=4
```

Rule `rising30`: price up over last 30s

```python
def rule(row):
    v=row.get('tape_change_30s')
    return v is not None and v>0.01
```

Rule `pullback`: 3-50% below its high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and -0.5<=v<=-0.03
```

Rule `light_launch`: under 20 SOL bought in the first second

```python
def rule(row):
    v=row.get('launch_sol_in_1s')
    return v is not None and v<20
```

Rule `creator_repeat`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_repeat5`: bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=5
```

Rule `followed_prev`: last buyer is a wallet it followed before

```python
def rule(row):
    a=row.get('lead_prev_wallet_followed') or 0
    b=row.get('lead_big_wallet_followed') or 0
    return a>=1 or b>=1
```

