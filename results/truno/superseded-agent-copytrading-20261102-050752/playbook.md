# Playbook: truno

Made by: agent, without copytrading columns. 11 turns, $0.48.

## What the agent found

I've submitted the final playbook. On the training data it catches **87% of the wallet's buys at 61% precision**, about 6.6× better than picking at random. For comparison, an XGBoost model scores AUC 0.984 cross-validated.

### In one sentence
truno buys pump.fun coins that link to a tweet, are often made with a third-party launch tool, are never mayhem mode and come from repeat creators, and it buys at the moment a coin is already running: the curve is 30%+ filled and trades are landing every second or two. It doesn't copy any particular wallet.

### The coins it buys
- **Links to a specific tweet:** 94% of its buys vs 38% of skipped coins. With no Twitter link it almost never buys (1.5% vs 48%), and Twitter profile links are rare (3.5% vs 13%).
- **Never mayhem mode:** 0% of buys vs 30% of skipped coins.
- **Third-party launch tool:** J7 Tracker 45% vs 15%, Uxento 17% vs 6%, RapidLaunch 5% vs 1.5%, and fast-ipfs 3.6% vs 0.3% (58% of its rows were bought). pump.fun's own site (ipfs.io) is only 16% of buys vs 66% of skipped coins.
- **Busy launch:**
  - 2+ snipers in the launch block: 78% vs 21%.
  - Creator's own buy at launch of 2.9+ SOL: 76% vs 20%.
  - Among tweet coins, 16+ SOL spent in the first 5 seconds: 61% vs 16%.
- **Serial creators with past hits:** the creator had 285+ earlier coins in 44% of buys vs 23%. Among tweet coins, the creator had 4+ coins that filled their curve in 58% of buys vs 25%.
- **Creators and tweet authors it already knows:** among tweet coins, the wallet had already bought 12+ of this creator's coins in 34% of buys vs 8%. It had bought 10+ coins off the same tweet author in 28% vs 14%.
- **Fresh tweet:** among tweet coins, the tweet was 8 seconds old or less when the coin launched in 43% of buys vs 20%.
- **Description:** the only difference is that long descriptions are rarer (43+ characters: 7% vs 17%).
- **Name themes:** there's no fixed theme. The names come from whatever is in the news or on Twitter that day (Justice for Kuno, Mitsunaka, AI/AGI puns, cats). The similar-names tool shows it often buys one of several copies of a name that has just taken off.

### Who it copies
It does not copytrade a list. The leaders tool finds 4,999 followed big buys spread over 3,961 different wallets. The top one, 64hP97…AEz, was followed only 71 times out of 127,784 big buys (lift 4.7). Every other top wallet has a follow rate of 0.1% or less, and none are known names except fhbh_copybot, followed 15 times.

The follow rate also doesn't rise with buy size, which rules out "react to any big buy":
- 0.5–1 SOL buys: lift 1.14
- 2–5 SOL buys: lift 0.58
- 5+ SOL buys: lift 0.24

It does land close behind other buyers, on average 0.62 slots after a big buy, and 38% in the same block (but about 390 places behind). That fits a bot that buys into whatever is being traded hardest, not one shadowing a leader. It prefers buys on the bonding curve (lift 2.3) over PumpSwap (lift 0.32). The lead_* columns the brief mentions aren't in this dataset, so I couldn't measure exactly what share of buys come right after another wallet's buy.

### When it buys
- **Curve and market cap already up:** curve 14%+ filled in 97% of buys vs 18%, and market cap above 41 SOL in 93% vs 18%.
- **The coin is trading right now:**
  - Among tweet coins, the last trade was in the same second in 65% of buys vs 12%.
  - Among tweet coins, there were 14+ buys in the last 5 seconds in 50% of buys vs 5%.
  - It never buys after 18+ seconds of silence.
- **Young coins:** 47% of buys are 15 seconds old or less vs 23%. A second group buys at 1–8 minutes old once the curve is well filled.
- **After a small pullback:** 10–30% below the high in 46% of buys vs 21%.

### What it avoids
- Mayhem-mode coins
- Coins with no Twitter link
- Coins priced in USDC (0.3% vs 3.3%)
- Coins that already graduated to PumpSwap
- Dead tapes: zero buys in the last 5 seconds (3% vs 69%)
- Curves under 5% filled
- Creators with 0–2 earlier coins (10% vs 28%)

### Traits that don't matter
Name and ticker length, telegram links, meta waves (meta_similar), vamp flags, same-ticker trends, hour of day, how many coins the creator launched in the last 24 hours, and its own time since last buy.

### The playbook
1. **Hot tweet coin:** links to a tweet, not mayhem, curve 30%+ filled, last trade 2 seconds ago or less. Precision 64%, recall 77%.
2. **Early rush:** links to a tweet, not mayhem, 20 seconds old or less, curve 5%+ filled, 5+ buys in the last 5 seconds. Precision 63%, recall 48%.
3. **Creator it trusts:** it has already bought 5+ of this creator's coins, not mayhem, curve 30%+ filled, 5+ buys in the last 5 seconds. Precision 82%, recall 37%.

All three together: precision 61%, recall 87%.

### Left unexplained and caveats
- **13% of buys aren't covered.** These are mostly Twitter-profile (24%) or community (4%) coins, or slower tapes.
- **The precision ceiling is partly built in.** When several hot tweet coins are live at once, it buys only one, so the others count as misses.
- **Rule 1 may rely on same-block trades.** "Last trade 2 seconds ago or less" includes trades in the same second, and some are in the very same block. A person couldn't see those in time; a bot could.
- **Rule 3 depends on the wallet's own history.** It needs a record of earlier buys from the same creator, so it won't fire for creators the wallet hasn't bought from before.
- **Some of the "busy" signal could just be age.** Skipped coins tend to be older and quieter. But busy tapes still separate buys from skips among the young coins too.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| A_tweet_hot_curve30 | Tweet-linked coin, not mayhem, bonding curve at least 30% filled, last trade 2s ago or less | 0.6371 | 0.7406 | 6.9984 | 0.6407 | 0.7708 |
| B_tweet_early_rush | Tweet-linked coin, not mayhem, 20s old or less, curve at least 5%, 5+ buys in the last 5s | 0.6376 | 0.462 | 7.0041 | 0.6348 | 0.4828 |
| C_known_creator_hot | Creator whose coins it already bought 5+ times, not mayhem, curve at least 30%, 5+ buys in last 5s | 0.814 | 0.4556 | 8.9425 | 0.8163 | 0.372 |
| **any rule** | | **0.6112** | **0.8359** | 6.7148 | 0.6077 | 0.8688 |

Buys no rule explains (held-out): **0.1641**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9848, picks the bought coin 0.8775 of the time.

## Exact rules

Rule `A_tweet_hot_curve30`: Tweet-linked coin, not mayhem, bonding curve at least 30% filled, last trade 2s ago or less

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.3 and s is not None and s<=2
```

Rule `B_tweet_early_rush`: Tweet-linked coin, not mayhem, 20s old or less, curve at least 5%, 5+ buys in the last 5s

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet' and not row.get('coin_mayhem') and (row.get('coin_age_s') or 999)<=20 and (row.get('tape_curve_progress') or 0)>=0.05 and (row.get('tape_buys_5s') or 0)>=5
```

Rule `C_known_creator_hot`: Creator whose coins it already bought 5+ times, not mayhem, curve at least 30%, 5+ buys in last 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=5 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.3 and (row.get('tape_buys_5s') or 0)>=5
```

