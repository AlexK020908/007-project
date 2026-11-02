# Playbook: 5yrg

Made by: agent. 14 turns, $0.60.

## What the agent found

### In one sentence
Wallet 5yrg doesn't snipe new launches. It buys coins that are already running, usually with 50+ holders and a 70–2,500 SOL market cap, that are being traded right then and that copy bots are already chasing. It leans towards coins whose creator has had a coin go 5x before, coins launched from a tweet, and coins made with third-party launch tools. It doesn't copy any fixed list of wallets.

### The coins it buys
All figures are from the training part: 553 buys and 5,530 skipped coins.
- **Already has traction.** 76% of its buys had 43+ holders, against 20% of skipped coins. 67% had a market cap of 70+ SOL (vs 21%), and 63% were past 55% of the bonding curve (vs 21%). Only 3% had 5 or fewer holders (vs 56%). Holders is the column the model relies on most.
- **Copy bots are already piling in.** Failed transactions from waiting bots are a signal. 45% of its buys had 505+ failed transactions (vs 18%), and only 8% had none (vs 42%). Among coins with 50+ holders, only 3% of buys had fewer than 3 (vs 37%). Caveat: some of those failed attempts might be the wallet's own.
- **Never mayhem mode.** 0% of its buys vs 22% of skipped coins.
- **Creator with a past hit.** 65% of buys came from a creator with at least one earlier coin that went 5x, against 46% of skipped coins. Among coins with 50+ holders and 70+ SOL market cap the gap is wider: 64% vs 29%. Repeat launchers are favoured: 23–281 earlier coins in 31% of buys vs 22%.
- **Twitter link.** A link to a specific tweet: 56% of buys vs 38%. A community link: 2.3% vs 0.6%, bought 27% of the time. No link at all: 22% vs 41%.
- **Launch tool.** J7 Tracker: 24% of buys vs 14% skipped. Uxento: 8% vs 5%. RapidLaunch: 2.7% vs 1.4%. pump.fun's own site (ipfs.io): 49% vs 66%.
- **Healthy launch.** The creator's own launch buy was 1–3 SOL in 38% of buys vs 23%. Very large dev buys (12+ SOL) are avoided among bigger coins: 6% vs 34%. 26% of buys had 4+ launch snipers (vs 15%).
- **Known wallets already in.** 24% of buys had at least one known wallet holding (vs 6%): 9qz7, cented, truno and decu. It never buys directly behind one of them.
- **Priced in another token.** Mostly a wash. pump-quoted coins appear in 5.1% of buys vs 2.2%. USDC-quoted coins are avoided (0.2% vs 2.6%).

### Who it copies
It doesn't copytrade.
- **Behind a buy in general:** 29% of its buys land within 1 block of the previous buy (vs 9% of skipped coins). Only 13.6% have a buy ahead of them in the same block. That is just what happens on a busy coin.
- **Behind a big buy:** only 4.9% of its buys come within 1 block of a 0.5+ SOL buy.
- **Size barely matters.** Its follow rate after big buys hardly changes with size: lift 0.91 for 0.5–1 SOL buys, 1.04 for 2–5 SOL, and 2.46 for 5+ SOL. When it does buy after a big buy it is about 0.6 blocks behind, and about 300 places back when in the same block.
- **No wallet stands out by volume.** A few wallets have high lift but tiny counts: 2UtpXJ7Z… was followed 10 times out of 171 big buys (5.9%), and 7cE28kTT… 6 times out of 125 (4.8%). The most followed wallet by count, ARu4n5mF…, was followed 24 times out of 634,310 big buys, which is lift 1.7, so nothing special.
- **Known wallets:** zero of its buys came directly behind a known wallet.

A big buy in the last 2 seconds (Rule 4) is a sign of momentum, not of following a leader. Same-block data is barely involved.

### When it buys
- **Coin age:** older than its peers. 54% of buys were on coins more than 804 seconds old (vs 22%), and only 6% under 62 seconds (vs 27%). 35% were already graduated to PumpSwap (vs 15%).
- **Right while it's trading:**
  - 61% of buys came within 1 second of the last trade (vs 25%).
  - 72% had at least one buy in the last 5 seconds (vs 30%), and 32% had 7 or more (vs 8%).
  - 62% had 3.8+ SOL come in over the last 30 seconds (vs 16%).
- **Price trend:** 67% of buys were on coins already up 1.2x or more since their first price (vs 21%). Short dips are fine: 32% were down over the last 30 seconds (vs 20%).
- **Market cap sweet spot:** 175–1,140 SOL, where 41% of these coins were bought (among coins with 40+ holders).

### What it avoids
- **Mayhem-mode coins:** never bought.
- **Dead or brand-new coins:** coins with 5 or fewer holders or under 28 SOL market cap. It bought only 1–2% of those.
- **Coins nobody is trading:** no trade for 28–60 seconds (5% of buys vs 26%).
- **Concentrated or very large coins:** top 10 holding more than 70% of supply (2% vs 35% among coins with traction), or market cap above about 2,600 SOL.
- **Heavy vamping:** coins with 3+ rising lookalikes (2% of buys vs 9%).
- **Huge dev buys:** creators who bought more than about 12 SOL at launch.

### Traits that don't matter
These made no real difference: name and ticker length, description, website, telegram, metas and same-ticker trends (slight positive at best), creator launches in the last 24 hours, cashback (slight), hour of day, and its own buying pace. Name lookups showed it riding whatever theme is live (Saylor, Trump $250, Nipple) without a clear preference for original or copy.

### The playbook
I submitted four rules as final. Scored on training data, together they flag 770 coins with 43.6% precision and 60.8% recall, lift 4.8.
1. **Hot runner.** 50+ holders, 70–2,500 SOL market cap, top 10 holding under 70%, 3+ failed bot transactions, last trade within 2 seconds, not mayhem. Precision 48.6%, recall 45.2%.
2. **Proven creator.** 40+ holders, the creator has an earlier coin that went 5x, at least 1 buy in the last 5 seconds, market cap up to 2,500 SOL, not mayhem. Precision 51.7%, recall 38.2%.
3. **Tweet runner.** Tweet or community link, 40+ holders, 5+ SOL in over the last 30 seconds, top 10 holding under 70%. Precision 47.8%, recall 31.8%.
4. **Big buy just landed.** A 0.5+ SOL buy in the last 2 seconds, 40+ holders, not mayhem. Precision 45.8%, recall 24.6%. This uses very recent tape, which may include buys in the same block.

### Left unexplained and caveats
- **39% of buys are missed by the playbook.** Most are coins with fewer than 40 holders, 23% of all its buys. They lean to 10–39 holders, curve over 13% and some recent buying, but no rule reached more than about 9% precision there.
- **The model does better than the rules.** XGBoost reaches AUC 0.925 and picks the right coin 67% of the time, so the cutoffs leave some signal on the table.
- **Age bias in the data.** Skipped coins are mostly very young, which inflates holders, age and market cap as signals. The more meaningful comparison is within coins that already have traction: there, creator history, the failed-transaction count, top-10 share, the tweet link and recent SOL flow still separate buys from skips.
- **Failed transactions may be partly the wallet's own.** If so, part of that signal is circular.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_runner | holders>=50, mcap 70-2500, top10<70%, 3+ failed txs, traded within 2s | 0.4861 | 0.3977 | 5.3472 | 0.4864 | 0.4521 |
| proven_creator | holders>=40, creator earlier coin 5x, buys last 5s, mcap<2500 | 0.543 | 0.2869 | 5.9731 | 0.5172 | 0.3816 |
| tweet_runner | tweet/community link, holders>=40, 5+ SOL in last 30s, top10<70% | 0.5392 | 0.3125 | 5.9314 | 0.4783 | 0.3183 |
| big_buy_behind | 0.5+ SOL buy in last 2s, holders>=40 | 0.5276 | 0.1903 | 5.8031 | 0.4579 | 0.2459 |
| **any rule** | | **0.46** | **0.5227** | 5.06 | 0.4364 | 0.6076 |

Buys no rule explains (held-out): **0.4773**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Feature `prev_within_1slot`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1
```

Feature `big_prev_05`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=1 and (row.get('lead_prev_sol') or 0)>=0.5
```

Rule `hot_runner`: holders>=50, mcap 70-2500, top10<70%, 3+ failed txs, traded within 2s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (row.get('holders') or 0)>=50 and 70<=(row.get('tape_mcap_sol') or 0)<=2500 and (row.get('holders_top10_share') or 1)<0.7 and (row.get('waiters_failed_txs') or 0)>=3 and s is not None and s<=2 and not row.get('coin_mayhem')
```

Rule `proven_creator`: holders>=40, creator earlier coin 5x, buys last 5s, mcap<2500

```python
def rule(row):
    return (row.get('holders') or 0)>=40 and (row.get('creator_prior_hit_5x') or 0)>=1 and (row.get('tape_buys_5s') or 0)>=1 and (row.get('tape_mcap_sol') or 0)<=2500 and not row.get('coin_mayhem')
```

Rule `tweet_runner`: tweet/community link, holders>=40, 5+ SOL in last 30s, top10<70%

```python
def rule(row):
    return row.get('info_twitter_kind') in ('tweet','community') and (row.get('holders') or 0)>=40 and (row.get('tape_sol_in_30s') or 0)>=5 and (row.get('holders_top10_share') or 1)<0.7
```

Rule `big_buy_behind`: 0.5+ SOL buy in last 2s, holders>=40

```python
def rule(row):
    return (row.get('lead_big_sol') or 0)>=0.5 and (row.get('holders') or 0)>=40 and not row.get('coin_mayhem')
```

