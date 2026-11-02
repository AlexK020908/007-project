# Playbook: pxgq

Made by: agent. 15 turns, $0.66.

## What the agent found

### In one sentence
pxgq is a momentum buyer, not a copytrader: it skips mayhem-mode coins and buys new pump.fun coins that already have traction (13+ holders, bonding curve 10–70% full, about 35–100 SOL market cap) and are trading right now. It also comes back to creators and tweet authors it has bought from before.

### The coins it buys
- **Never mayhem mode.** Only 0.1% of its buys are mayhem coins, against 27% of skipped coins. This is a near-absolute filter.
- **Already has holders.** 66% of its buys had 13+ holders, against 20% of skipped coins. Only 6% had 0–1 holders, against 37% of skipped.
- **Curve partly filled.** 60% of buys were past 21.5% of the curve, against 22% of skipped. Only 3% were at about 0%, against 27%. Within the traction group it prefers 12–70% and avoids coins past 70% (10% of buys vs 29% of skipped).
- **Market cap above the launch level.** 55% of buys were above 42.7 SOL, against 22% of skipped. Only 1.5% were below 28 SOL, against 27%.
- **Creator it has bought from before.** 21% of buys came from a creator whose coins it had bought 5+ times, against 3% of skipped. 43% of buys had any earlier buy from the same creator, against 13%.
- **Has a Twitter link.** 79% of buys had one, against 54% of skipped. A specific tweet: 53% vs 36%. A profile: 26% vs 17%. Of buys with a tweet link, 17% came from an author it had bought from 3+ times, against 7% of skipped. Once a coin already has traction, the link kind no longer matters much.
- **Strong launch.** 70% of buys had a sniper in the launch block, against 42% of skipped. 72% had 2+ buys in the first second, against 41%. 72% had a creator buy above 0.57 SOL, against 48%. These mostly reflect the fact that coins with a strong launch go on to get traction.
- **Known wallets.** A known wallet had bought before in 11% of buys, against 4% of skipped. This weakens among coins that already have traction.
- **Launch tool: slight effect.** pump.fun's own site (ipfs.io) was 63% of buys vs 68% of skipped, J7 Tracker 14% vs 14%, Uxento 7% vs 5%, usepaid.app 2.8% vs 1.1%. Among coins with traction, ipfs.io is preferred (60% vs 45%).
- **Priced in SOL or another token: mostly no.** It avoids USDC-priced coins (0.4% vs 2.5%) and slightly favours coins priced in the PUMP token (2.6% vs 1.4%).

### Who it copies
It doesn't copytrade.
- Only 314 of its 2,483 buys (about 13%) came right after a buy of 0.5+ SOL by another wallet.
- Its follow rate falls as the leader's buy gets bigger: lift 1.41 for 0.5–1 SOL buys, 0.80 for 1–2 SOL, 0.35 for 2–5 SOL and 0.39 for 5+ SOL. A copier's rate would rise with size.
- No wallet stands out. The most-followed leader, ARu4n5mF…, was followed 5 times out of 634k big buys (lift 1.06). Every other wallet was followed 4 times or fewer, and none is a known wallet.
- Same-block entries are rare: 7.8% of buys had buys ahead of them in the same block, against 3.7% of skipped coins.
- A biggest buy in the 2 seconds before shows up in 39% of buys vs 18% of skipped. That is a sign the coin is active, not that it follows anyone.
- `lead_*_followed` scores high for buys, but that column is built from the training data itself, so I didn't rely on it.

### When it buys
- **While the coin is trading.** 49% of buys came within 1 second of the last trade, against 25% of skipped coins. Only 5% came after 28+ seconds of quiet, against 26%.
- **After recent buying.** 63% of buys had at least 1 buy in the last 5 seconds, against 30% of skipped. 53% had 3.2+ SOL of buying in the last 30 seconds, against 17%. Among coins with traction, 3–7 buys in the last 5 seconds is the sweet spot (52% of those coins were bought).
- **With the price rising.** 48% of buys had the price up over the last 30 seconds, against 16% of skipped. It buys small to medium dips from the high (17–55% down) more than deep crashes.
- **Not the first seconds.** 13% of buys were coins under 39 seconds old, against 26% of skipped. 42% were coins over 221 seconds old, against 23%.
- The time of day and its own recent pace make no difference.

### What it avoids
- Mayhem-mode coins.
- Coins with 0–3 holders at the launch price.
- Coins that have gone quiet for 10+ seconds.
- Coins near graduation (curve past 70%) or already on PumpSwap (3% of buys vs 8% of skipped).
- USDC-priced coins.
- Obvious vamps: 81% of buys had no similar coin that had already taken off, against 70% of skipped. Only 1.7% of buys had 3+ such coins, against 8%.
- Coins with no Twitter link at all.

### Traits that don't matter
Telegram, website domain, description length, name and ticker length (only a slight lean to longer tickers), name metas and same-ticker trends, cashback flag, creation version, creator launch count, holder concentration, waiting bots once the coin has traction, hour of day, and its own habits. The name themes I sampled were mixed, with no theme it chases.

### The playbook
The whole playbook scores 41% precision and 58% recall on the training part (lift 4.6). It has been submitted as final.
1. **Core momentum.** Not mayhem, 13+ holders, curve 10–70% full, coin at least 60 seconds old, and a trade in the last 5 seconds. Precision 49%, recall 42%.
2. **Repeat creator.** Not mayhem, a creator whose coins it has bought 5+ times, curve past 3%, and a trade in the last 10 seconds. Precision 48%, recall 19%.
3. **Repeat tweeter.** Not mayhem, the coin's tweet comes from an author it has bought from 3+ times, curve past 3%, and a trade in the last 10 seconds. Precision 36%, recall 14%.
4. **Big-buy reaction.** Not mayhem, a buy of 0.5+ SOL in the last 2 seconds, and curve 5–70% full. Precision 42%, recall 13%. This is a reaction to activity, not to a particular wallet. Some of these big buys land in the same block, which only a bot could see in time.

### Left unexplained and caveats
- **Missed buys.** 42% of buys match no rule. These are mostly coins just above launch (3–12 holders, curve 3–10%, often a J7 Tracker or Uxento launch with a tweet) and a few late runners past 70%. No simple rule caught them with good precision.
- **Older skipped coins.** Skipped coins skew older and more often dead, so "has traction" partly means "still alive". The age floor in rule 1 and the activity conditions are there to control for that.
- **Repeat rules may not carry over.** Rules 2 and 3 depend on the wallet's own history with that creator or author. If its favourite creators change next week, those rules will catch fewer buys.
- **Model ceiling.** A full XGBoost model reaches AUC 0.93, with holders as the top column, so the readable rules get much of the signal but not all of it.

## How the playbook scores on held-out time

Scored on 13101 rows (1191 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| core_momentum | 13+ holders, curve 10-70%, age 60s+, trade within 5s | 0.3947 | 0.2519 | 4.3421 | 0.4888 | 0.4225 |
| repeat_creator | creator whose coins it bought 5+ times, curve>3%, traded within 10s | 0.2561 | 0.0798 | 2.8167 | 0.4814 | 0.1929 |
| repeat_tweeter | tweet author it bought 3+ times, curve>3%, traded within 10s | 0.2005 | 0.0638 | 2.2058 | 0.3621 | 0.1385 |
| big_buy_reaction | 0.5+ SOL buy in last 2s, curve 5-70%, non-mayhem | 0.2684 | 0.0798 | 2.952 | 0.4197 | 0.1337 |
| **any rule** | | **0.2962** | **0.3484** | 3.2584 | 0.414 | 0.5771 |

Buys no rule explains (held-out): **0.6516**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.8838, picks the bought coin 0.5424 of the time.

## Exact rules

Feature `has_twitter`: 

```python
def feature(row):
    return row.get('info_twitter_kind') in ('tweet','profile','community')
```

Rule `core_momentum`: 13+ holders, curve 10-70%, age 60s+, trade within 5s

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    s=row.get('tape_secs_since_last_trade')
    return (not row.get('coin_mayhem')) and (row.get('holders') or 0)>=13 and 0.1<=p<=0.7 and s is not None and s<=5 and (row.get('coin_age_s') or 0)>=60
```

Rule `repeat_creator`: creator whose coins it bought 5+ times, curve>3%, traded within 10s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (not row.get('coin_mayhem')) and (row.get('creator_coins_bought_before') or 0)>=5 and (row.get('tape_curve_progress') or 0)>0.03 and s is not None and s<=10
```

Rule `repeat_tweeter`: tweet author it bought 3+ times, curve>3%, traded within 10s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (not row.get('coin_mayhem')) and (row.get('info_tweet_author_bought_before') or 0)>=3 and (row.get('tape_curve_progress') or 0)>0.03 and s is not None and s<=10
```

Rule `big_buy_reaction`: 0.5+ SOL buy in last 2s, curve 5-70%, non-mayhem

```python
def rule(row):
    p=row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (row.get('lead_big_sol') or 0)>=0.5 and 0.05<=p<=0.7
```

