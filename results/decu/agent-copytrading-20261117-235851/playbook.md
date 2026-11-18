# Playbook: decu

Made by: agent, without copytrading columns. 20 turns, $0.92.

## What the agent found

### In one sentence
Decu is a fast, high-volume bot (about 50 buys an hour) that buys the hottest new pump.fun coin at each moment: one already 15% or more up its curve and being bought hard right now, usually launched through a third-party tool with a link to a fresh tweet, often by a creator whose coins it has bought before. It doesn't copy any particular wallet.

### The coins it buys
- **Already well up the curve:** 94% of its buys are at 15% or more curve progress vs 18% of skipped coins. 67% are at 40% or more vs 7%. The median buy is 51% up the curve vs 1.7% for skipped coins, so market cap is above about 40 SOL in 88% of buys vs 19%.
- **Heavy buying right now:**
  - The last trade was under 2 s before in 93% of buys vs 29% of skipped coins.
  - 8 or more buys in the last 5 s: 74% vs 8%.
  - 10 or more SOL bought in the last 5 s: 48% vs 3%.
  - 10 or more holders: 85% vs 13%.
- **Linked to a tweet:** a specific tweet in 89% of buys vs 43% of skipped coins. Coins with no Twitter link are 3% of buys vs 43% of skipped. A profile link is 7% vs 13%; a community link is 1.3% vs 0.4%. The tweets are fresh: in 64% of buys the coin launched within 30 s of the tweet, vs 19% of skipped.
- **Third-party launch tool:** 82% of buys vs 37% of skipped coins don't use pump.fun's own site (ipfs.io). j7tracker accounts for 47% of buys vs 17%, and uxento 12% vs 5%.
- **Creators it already trades:**
  - It had bought this creator's coins before in 68% of buys vs 15% of skipped coins.
  - The creator had an earlier coin reach 5x in 82% vs 48%.
  - The creator has launched 300 or more coins before in 45% vs 24%.
  - It had bought coins off the same tweet author before in 59% vs 19%.
- **A big launch:** the creator's own launch buy was 3 SOL or more in 67% of buys vs 21%. The launch had 2 or more snipers in 76% vs 24%.
- **Never mayhem mode:** 0% of its buys vs 27% of skipped coins.

### Who it copies
It doesn't copy. Across 30.5 million big buys (0.5 SOL or more) by other wallets, it bought the same coin right after only 0.02% of the time (7,565 follows). The rate barely changes with size: 1.04× for 0.5–1 SOL buys, 1.15× for 1–2, 0.75× for 2–5 and 0.23× for 5 SOL or more. When it does land behind a big buy, it's 0.67 slots later on average, with 33% in the same block about 400 places back. That is crowd noise, not following a leader.

A few wallets have high lift but tiny counts:
- `FBPEacRh…DfDk`: followed 82 of its 1,163 big buys (7%).
- `7NArTGmG…gU`: followed 33 of 514 (6.4%).
- `CdHUPDY4…aL`: followed 20 of 110 (18%).

None has a known name. Together they explain only a small share of its roughly 3,256 buys, so I left them out of the playbook. The dataset has no per-buy lead columns, so I couldn't measure the share of buys landing right behind another wallet directly. No sign in the playbook depends on same-block trades.

### When it buys
- **Age:** 51% of buys come in a coin's first 14 s, vs 24% of skipped coins. Another 25% come at 50–570 s, which is no different from skipped coins.
- **The moment itself:** the coin is still being bought (last trade under 2 s ago) and already up the curve. Median at the buy: 41 holders, 16 buys and 9 SOL in the last 5 s, 30 SOL in the last 30 s.
- **Price position:** it often buys on a pullback. 50% of buys are 11–42% below the peak price, vs 22% of skipped coins; only 9% are at a fresh high, vs 28%.
- **Among hot coins, it takes the hottest.** When the playbook picks the wrong coin, that coin has fewer holders than the right picks (24 vs 41) and less sold so far (20 vs 35 SOL).

### What it avoids
- Mayhem-mode coins (never bought).
- Coins with no Twitter link (3% of buys vs 43% of skipped).
- Quiet coins:
  - No trade in the last 5 s or more: 1% of buys vs 54% of skipped.
  - Zero buys in the last 5 s: 3% vs 63%.
  - Market cap under 29.3 SOL: 1% vs 55%.
- Coins priced in USDC: 0.4% of buys vs 2.9% of skipped.
- Long descriptions over 45 characters: 5% vs 16%.

### Traits that don't matter
These made no clear difference:
- Name and ticker length.
- Name metas and same-ticker trends (32% vs 39% at zero, flat above that).
- Vamps (vamp_rising_similar above 0 in 25% of buys vs 26% of skipped).
- Website and telegram links.
- How long since its own last buy.

From the name samples it chases fast copies of news memes (for example "Farewell Messi" was the fifth coin with that name in 48 s). That isn't a separate signal from tweet-linked coins.

### The playbook
Shares are of its buys vs skipped coins.

| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Curve progress 15% or more | 2 | 94% | 18% |
| Curve progress 40% or more | 1 | 67% | 7% |
| Last trade under 2 s ago | 1 | 93% | 29% |
| 8 or more buys in the last 5 s | 1 | 74% | 8% |
| 10 or more SOL bought in the last 5 s | 1 | 48% | 3% |
| 10 or more holders | 1 | 85% | 13% |
| Twitter link is a tweet or a community | 1 | 90% | 44% |
| Launched through a third-party tool, not ipfs.io | 1 | 82% | 37% |
| It bought this creator's coins before | 1 | 68% | 15% |
| The creator had an earlier coin reach 5x | 1 | 82% | 48% |
| Not mayhem mode | 1 | 100% | 73% |

- **Thresholds:** a coin judged alone counts as a buy at a score of 9 or more (out of 12). For one pick per moment, the playbook takes the top-scoring coin at any score of 1 or more; ties go to the coin with more SOL bought in the last 5 s.
- **Validation, each coin alone:** precision 0.64, recall 0.78, F1 0.705.
- **Validation, one pick per moment:** precision 0.80, recall 0.80, F1 0.801.
- **Against the simple learner's checklist:** that bar was 0.704 + 0.779, so the sum went from 1.483 to 1.507. Most of the gain is in one-pick F1 (0.779 to 0.801); the each-coin-alone F1 is essentially unchanged.
- **Submitted:** this playbook was submitted as final.

### Left unexplained and caveats
- **Nothing more found among close-scoring coins.** In about 22% of moments the playbook picks a different hot coin of the same kind. XGBoost gets about 55% of those right, mainly by ranking how hot each coin is in finer detail. None of the extra signs I tried added anything on validation: a fresh-tweet window, more holders, total SOL sold, 20 or more buys in 5 s, or the creator holding under 1%.
- **Hotness and age overlap.** Skipped coins are older on average, and the hot-buying signs partly stand for "younger". Even so, curve progress and recent buying still separate buys from skipped coins among coins that are already 15% up the curve.
- **History-based signs depend on the collection window.** "Bought this creator before" and "bought this tweet author before" only count buys inside the collected period.
- **These are bot speeds.** It trades within seconds of a launch or tweet, so a person can't really replicate this timing.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (2 points) | curve progress >= 15% | 0.369 | 0.9644 | 4.0538 | 0.3456 | 0.9381 |
| curve_40 (1 point) | curve progress >= 40% | 0.4907 | 0.6909 | 5.3915 | 0.4788 | 0.6694 |
| live_tape (1 point) | last trade under 2s ago | 0.2546 | 0.9303 | 2.7975 | 0.2431 | 0.9257 |
| buys_5s_8 (1 point) | 8+ buys in last 5s | 0.4866 | 0.7358 | 5.3459 | 0.4736 | 0.7348 |
| sol_5s_10 (1 point) | 10+ SOL bought in last 5s | 0.6785 | 0.4855 | 7.4546 | 0.6221 | 0.4842 |
| holders_10 (1 point) | 10+ holders | 0.3983 | 0.8897 | 4.3762 | 0.3997 | 0.8512 |
| tweet_link (1 point) | twitter link is a tweet or community | 0.1938 | 0.8222 | 2.1297 | 0.1769 | 0.8973 |
| third_party_tool (1 point) | launched via a third-party tool, not ipfs.io | 0.1958 | 0.7896 | 2.1511 | 0.1857 | 0.8205 |
| creator_known (1 point) | wallet bought this creator's coins before | 0.349 | 0.6509 | 3.8347 | 0.3275 | 0.6965 |
| creator_5x (1 point) | creator had an earlier coin reach 5x | 0.1461 | 0.7438 | 1.6047 | 0.1477 | 0.8244 |
| not_mayhem (1 point) | not mayhem mode | 0.1211 | 1.0 | 1.331 | 0.1217 | 1.0 |
| **a score of 9 or more** | | **0.6602** | **0.7402** | 7.2535 | 0.6436 | 0.7687 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.7838** | **0.7866** | 8.6116 | 0.7868 | 0.7884 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2598**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9846, picks the bought coin 0.881 of the time.

## Exact rules

Rule `curve_15`: curve progress >= 15%

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.15
```

Rule `curve_40`: curve progress >= 40%

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.4
```

Rule `live_tape`: last trade under 2s ago

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<2
```

Rule `buys_5s_8`: 8+ buys in last 5s

```python
def rule(row):
    v=row.get('tape_buys_5s')
    return v is not None and v>=8
```

Rule `sol_5s_10`: 10+ SOL bought in last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=10
```

Rule `holders_10`: 10+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `tweet_link`: twitter link is a tweet or community

```python
def rule(row):
    return row.get('info_twitter_kind') in ('tweet','community')
```

Rule `third_party_tool`: launched via a third-party tool, not ipfs.io

```python
def rule(row):
    return row.get('coin_launch_host')!='ipfs.io'
```

Rule `creator_known`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `creator_5x`: creator had an earlier coin reach 5x

```python
def rule(row):
    v=row.get('creator_prior_hit_5x')
    return v is not None and v>=1
```

Rule `not_mayhem`: not mayhem mode

```python
def rule(row):
    return not row.get('coin_mayhem')
```

