# Playbook: 5yrg

Made by: no-starter. 24 turns, $1.07.

## What the agent found

### In one sentence
Wallet 5yrg mostly buys pump.fun coins that are already working: busy right now, 15%+ along the bonding curve (often finished and trading on PumpSwap), with real holders, bots trying to get in and a developer who has mostly sold out. It reacts to activity on the coin rather than copying a fixed list of wallets.

### The coins it buys
Based on 451 buys and 4,510 skipped coins in the training rows I explored, strongest trait first:
- **Far along the curve:** 15%+ curve progress in 91% of its buys vs 36% of skipped coins, and 56%+ in 64% vs 21%. Graduated to PumpSwap: 36% vs 15%. Market cap above 69 SOL: 69% vs 21%.
- **Has real holders:** 43+ holders in 78% of its buys vs 20% of skipped coins; 20+ holders in 86% vs 27%. Fewer than 5 holders: 5% vs 55%. The median buy has 145 holders; the median skipped coin has 4.
- **Bots are queued on it (failed transactions from waiting wallets):** 5+ such wallets in 80% of its buys vs 34% of skipped coins, and 541+ failed transactions in 49% vs 18%.
- **Never mayhem mode:** 0% of its buys vs 22% of skipped coins.
- **Price already up:** more than 2.2× its first trade (change above 1.22) in 69% of its buys vs 21% of skipped coins.
- **The developer is mostly out:** creator holds under 5% in 92% of its buys vs 86% of skipped coins.
- **Repeat creators:** it had already bought this creator's coins in 25% of its buys vs 10% of skipped coins. Creators with 24+ earlier coins: 60% vs 44%. Creators whose earlier coins hit 5×: 68% vs 46%.
- **Strong launch:** a dev buy of 1 SOL or more in 72% of its buys vs 46% of skipped coins; 2+ launch snipers in 51% vs 31%.
- **Socials:** a link to a specific tweet in 60% of its buys vs 39% of skipped coins; no Twitter link in 18% vs 40%. Twitter communities are rare (2% vs 0.6%).
- **Launch tool:** third-party tools are mildly favoured: j7tracker 25% of its buys vs 15% of skipped coins, uxento 9% vs 5%, and pump.fun's own site 49% vs 66%. Adding this as a sign made validation worse.
- **Quote token:** mostly SOL. It avoids USDC-priced coins (0.2% of its buys vs 2.8% of skipped coins) and slightly favours coins priced in pump.fun's PUMP token (5.3% vs 2.3%).
- **Names and metas:** it buys a coin while several copies of the same name are launching. 6+ similar names in the last hour in 23% of its buys vs 16% of skipped coins. Examples: "password reset" (7 copies), "MaggieCoin", "AcornCoin", "catonboard". It usually takes the copy that is already trading, not the first one to launch. It avoids obvious vamps: 3+ earlier lookalikes that had already taken off in 2% of its buys vs 9% of skipped coins.

### Who it copies
It does not copy a fixed list of wallets.
- Of about 35.9 million big buys (0.5+ SOL) by other wallets, it followed 740, spread over 967 different wallets.
- The follow rate barely changes with size: lift about 1 for 0.5–5 SOL, about 2 for 5+ SOL.
- The most-followed leader, ARu4n5mF…, was followed 16 times out of 518k big buys (lift 1.5).
- A few small wallets have high lift on tiny counts: 2UtpXJ7Z… was followed 10 times out of 105 big buys (9.5%), 7cE28kTT… 6 times out of 125 (4.8%). None is on the known-wallet list.
- **How close behind:** in 60% of its buys the previous trade landed 0–8 blocks earlier (vs 22% of skipped coins). Other buys sat just ahead of it in the same block in 13% of its buys (vs 4%). The biggest buy in the previous 2 seconds landed anywhere from 0 to 5 blocks before, spread fairly evenly.
- **Past followers:** the last buyer was a wallet it had followed before in only 4.9% of its buys (vs 0.6% of skipped coins). As a sign this made validation worse, so I dropped it.

It reacts to a coin being busy, not to particular leaders. The same-block evidence (13% of its buys) only shows it is a fast bot. The playbook does not use any same-block signal.

### When it buys
- **While the coin is active:**
  - 10+ buys in the last 30 seconds in 66% of its buys vs 22% of skipped coins (17+ buys: 55% vs 16%).
  - A trade within the last second in 62% vs 25%.
  - 7+ buys in the last 5 seconds in 31% vs 8%.
- **Price direction:** up over the last 30 seconds in 46% of its buys vs 19% of skipped coins. It also buys dips (down more than 2%: 33% vs 20%).
- **Age:** older than 15 minutes in 50% of its buys vs 21% of skipped coins. Coins younger than 65 seconds are only 5% of its buys vs 27% of skipped coins. In the moments where the playbook picked the wrong coin, that pick was younger (median 6 minutes vs 17 minutes for correct picks).
- **Time of day and its own recent activity** make no difference.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins with no activity: no buys in the last 30 seconds in 13% of its buys vs 43% of skipped coins.
- Coins with 0–1 holders, or less than 0.4% curve progress (1% vs 27%).
- Coins where the developer still holds 5% or more.
- USDC-priced coins.
- Copies of coins that have already taken off.

### Traits that don't matter
Name and ticker length, description length, telegram and website links, the hour of day and its own recent buying habits made little or no difference.

### The playbook
A coin's score is the sum of the points for the signs it shows (maximum 10). Shares are of its buys vs skipped coins.

| Sign | Points | Its buys | Skipped coins |
|---|---|---|---|
| 10+ buys in the last 30 seconds | 2 | 66% | 22% |
| Curve progress 15%+ | 2 | 91% | 36% |
| 20+ holders | 1 | 86% | 27% |
| 5+ wallets with failed transactions on it (bots waiting) | 1 | 80% | 34% |
| Creator holds under 5% | 1 | 92% | 86% |
| It has bought this creator's coins before | 1 | 25% | 10% |
| Coin older than 15 minutes | 1 | 50% | 21% |
| Not mayhem mode | 1 | 100% | 78% |

- **Coin judged alone:** counts as a buy from a score of 8.
- **One pick per moment:** take the top-scoring coin if it scores 8 or more. Ties go to the coin with more buys in the last 30 seconds.
- **Validation:** coin alone precision 0.48, recall 0.63, F1 0.54. One pick per moment precision 0.69, recall 0.55, F1 0.61.
- **Fit:** F1 0.53 (coin alone) and 0.55 (one pick).
- I submitted this checklist as final; it scored best on validation out of 17 tries.

### Left unexplained and caveats
- **Quiet small coins:** about a fifth of its buys are small, quiet coins (median 4 buys in the last 30 seconds, about 45 holders), and the checklist mostly misses them. XGBoost found the bought coin in about 46–48% of the moments where the playbook picked the wrong coin or nothing, so some signal is still uncaptured.
- **Partly a proxy for coins that took off:** curve progress, holders and activity all describe a coin that has already taken off. Skipped coins are a sample of what was available, so part of this is simply "busy coin vs dead coin."
- **Validation is small:** about 100 buys, so changes of ±0.03 F1 are noise. Several signs (bigger market cap, price run-up, launch tool, tweet link, past followers, a second bots-waiting level) helped fit but not validation, so I left them out.
- **Same-block signals:** 13% of its buys have another buy just ahead of it in the same block. That only shows it is a fast bot. No sign in the playbook depends on it.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| some_holders (1 point) | 20+ holders | 0.243 | 0.8097 | 2.6726 | 0.239 | 0.8535 |
| busy_now (2 points) | 10+ buys in last 30s | 0.2288 | 0.6506 | 2.5165 | 0.2292 | 0.6618 |
| not_mayhem (1 point) | not mayhem | 0.1134 | 1.0 | 1.2474 | 0.1132 | 1.0 |
| bots_waiting (1 point) | 5+ wallets with failed txs on it | 0.2061 | 0.821 | 2.2675 | 0.1917 | 0.7866 |
| dev_sold (1 point) | creator holds under 5% | 0.0962 | 0.9233 | 1.058 | 0.0977 | 0.9241 |
| known_creator (1 point) | wallet bought this creator's coins before | 0.2206 | 0.2983 | 2.4265 | 0.1858 | 0.2459 |
| curve_moving (2 points) | curve progress 15%+ | 0.2163 | 0.8949 | 2.3798 | 0.1998 | 0.8951 |
| settled (1 point) | coin older than 15 minutes | 0.1963 | 0.5085 | 2.159 | 0.1951 | 0.5027 |
| **a score of 8 or more** | | **0.4609** | **0.6023** | 5.0696 | 0.4597 | 0.6293 |
| **one pick per moment** | the top score of the moment, if 8 or more, ties to the higher tape_buys_30s | **0.6357** | **0.5057** | 6.9929 | 0.6209 | 0.5154 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.3977**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Rule `some_holders`: 20+ holders

```python
def rule(row):
    return (row.get('holders') or 0) >= 20
```

Rule `busy_now`: 10+ buys in last 30s

```python
def rule(row):
    return (row.get('tape_buys_30s') or 0) >= 10
```

Rule `not_mayhem`: not mayhem

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `bots_waiting`: 5+ wallets with failed txs on it

```python
def rule(row):
    return (row.get('waiters_failed_wallets') or 0) >= 5
```

Rule `dev_sold`: creator holds under 5%

```python
def rule(row):
    v=row.get('holders_creator_share')
    return v is not None and v < 0.05
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `curve_moving`: curve progress 15%+

```python
def rule(row):
    return (row.get('tape_curve_progress') or 0) >= 0.15
```

Rule `settled`: coin older than 15 minutes

```python
def rule(row):
    return (row.get('coin_age_s') or 0) >= 900
```

