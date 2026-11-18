# Playbook: decu

Made by: agent, without copytrading columns. 13 turns, $0.51.

## What the agent found

### In one sentence
Wallet decu is a momentum buyer, not a copytrader: it buys tweet-based coins made with third-party launch tools (J7 Tracker, Uxento) by creators it has bought from before, and it buys the moment buying piles in, once the curve is 15–100% full and trades are still landing every second.

### The coins it buys
(Training part: 4,362 buys, 43,375 skipped coins.)
- **Curve already well along:** 94% of its buys were at 15%+ curve progress vs 18% of skipped coins. Among those, the 50–80% band is where it buys most often (62% of such coins bought).
- **Never mayhem mode:** 0% of its buys vs 27% of skipped coins.
- **A tweet link:** 88% of buys link a specific tweet vs 42% of skipped coins. No Twitter link: 3% vs 45%. A profile link: 7% vs 13%. Community links are rare but bought often (1.3% vs 0.4%, 26% of them bought).
- **Third-party launch tool, not pump.fun's own site (ipfs.io):** only 18% of buys used ipfs.io vs 64% of skipped coins.
  - J7 Tracker: 47% vs 16% (22% of these coins bought).
  - Uxento: 13% vs 5%.
  - Smaller tools (rapidlaunch, extraction.live, launchblitz, sdfgsdfsdf) are each about 2.5× over-represented.
- **A creator it already trades:** 70% of buys come from a creator whose coins it bought before vs 14% of skipped coins. With 12+ earlier buys from that creator, 44% of their coins get bought. It also repeats tweet authors: 61% of buys link an author it bought from before vs 19% of skipped coins.
- **A creator with a track record:** 76% of buys come from creators with an earlier coin that filled its curve vs 39%. Creators with 29+ earlier coins that hit 5×: 44% vs 14%.
- **A big launch:**
  - Creator's own buy at launch of 3+ SOL: 66% vs 20%.
  - 10+ SOL in the first 5 seconds: 81% vs 19%.
  - 7+ buyers in the first 5 seconds: 79% vs 18%.
  - 2+ snipers in the launch block: 74% vs 23%.
- **Spread-out holders:** among coins past 15% of the curve, a top holder under about 10% appears in 89% of buys vs 67% of skipped coins. A creator still holding more than 7%: 10% vs 29%.
- **Description:** empty or the tool's stamp ("Deployed using j7tracker.io"). Long descriptions (43+ characters) are 5% of buys vs 16% of skipped coins.
- **Quote token:** mostly SOL (83% vs 89%). It likes coins priced in the PUMP token (4.5% vs 1.7%) and avoids USDC-priced coins (0.3% vs 2.8%).

### Who it copies
It does not copytrade.
- Across every 0.5+ SOL buy on pump.fun, it followed only 0.03% within the next block.
- The follow rate does not rise with the leader's size; it falls (lift 1.06 for 0.5–1 SOL, 1.13 for 1–2, 0.75 for 2–5, 0.28 for 5+ SOL).
- Where it did land behind a buy, that was on average 0.67 slots later. 34% were in the same block, but about 400 places behind, which looks like piling into a busy coin rather than mirroring one wallet.
- A few unnamed wallets have high lift, but together they cover only about 3% of its buys:
  - FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk: followed 82 of 1,163 big buys (7%).
  - 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU: 33 of 514 (6.4%).
  - CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL: 20 of 110 (18%).
  - These are likely other bots buying the same launches, not leaders it tracks.
- The busiest big buyers it lands behind (64hP97…, omegoM…) have lift of only about 3.
- The lead_* columns were not in this dataset, so I couldn't measure the share of buys right behind a specific buy beyond what the leaders tool shows.

### When it buys
- **While the coin is very busy:**
  - 8+ buys in the last 5 seconds: 71% of buys vs 7% of skipped coins (50% of such coins bought).
  - A trade in the same second: 68% vs 36%.
  - No trade for 3+ seconds: 2% vs 24%.
- **Early:** 52% of buys come at 14 seconds old or younger vs 24% of skipped coins. There is a second group at 50–570 seconds (24%), and it rarely buys at 29–50 seconds (10% vs 26%).
- **Market cap:** 88% of buys are above 41 SOL vs 19% of skipped coins.
- **SOL coming in:** 93% of buys came after 6+ SOL in the last 30 seconds vs 19%.
- **Price:** it doesn't need a new high. It often buys a 10–25% pullback from the peak (32% vs 21%), and flat coins are bought less.
- **Time of day:** no preference.

### What it avoids
- Mayhem-mode coins (it never bought one).
- Coins with no Twitter link, and plain pump.fun launches.
- Dead or quiet curves: under 5% progress or no buys in the last 5 seconds.
- Coins already on PumpSwap: 3% of buys vs 11% of skipped coins among coins past 15% of the curve.
- Creators holding a big share of their coin.
- Coins with many already-pumped lookalikes: 2+ rising lookalikes in 5% of buys vs 11% of skipped coins.

### Traits that don't matter
Name and ticker length, name style and themes, metas (meta_similar_*, trend_same_*), single vamps, telegram, website, hour of day, and how long since its own last buy. The names are generic news and tweet words (BANK, Legend, Blaze, Donald Duck). It buys both originals and copies alike.

### The playbook
Overall on the training part: 61% precision, 78% recall, lift 6.6. It has been submitted for scoring on held-out time.
1. **Tweet coin from a launch tool that is moving:** not mayhem mode, links a tweet or community, launched with a third-party tool (not ipfs.io), curve 15–100% full, 3+ buys in the last 5 seconds. Precision 60%, recall 65%.
2. **Creator it already trades:** not mayhem mode, it has bought this creator's coins before, curve 15–100% full, 3+ buys in the last 5 seconds. Precision 67%, recall 59%.
3. **Stampede:** any coin not in mayhem mode, curve 30–100% full, with 20+ buys and 10+ SOL in the last 5 seconds. Precision 78%, recall 34%.

None of the rules depends on same-block trades.

### Left unexplained and caveats
- **22% of buys fit no rule.** These include:
  - very young coins with little curve progress (under 15%);
  - profile-link coins with big launches;
  - pauses in a coin that has already run (no buys in the last 5 seconds);
  - a few coins already on PumpSwap.
- **The model does better than the rules:** XGBoost reaches AUC 0.98 and picks the right coin at 87% of moments, mostly from curve progress and SOL in the last 30 seconds.
- **Bias toward its own history:** "creator bought before" and "tweet author bought before" reflect its own past buys, so they will favour creators it already knows.
- **Activity versus age:** skipped coins tend to be older, and many are quiet. Part of the activity signal may simply be "this coin is live", although the age pattern (bought most at 0–14 seconds and again after 50 seconds) shows it isn't just about age.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_tweet_launch_tool_moving | Non-mayhem coin linking a tweet/community, launched via a third-party tool (not pump.fun's ipfs.io), curve 15-100%, 3+ buys in last 5s | 0.6194 | 0.6176 | 6.8049 | 0.5999 | 0.6479 |
| R2_known_creator | Creator whose coins it bought before, curve 15-100%, 3+ buys in last 5s | 0.6866 | 0.5675 | 7.5433 | 0.6716 | 0.5922 |
| R3_stampede | Any non-mayhem coin, curve 30-100%, 20+ buys and 10+ SOL in last 5s | 0.8024 | 0.336 | 8.8162 | 0.7792 | 0.3365 |
| **any rule** | | **0.6324** | **0.7765** | 6.948 | 0.6054 | 0.7783 |

Buys no rule explains (held-out): **0.2235**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9846, picks the bought coin 0.881 of the time.

## Exact rules

Feature `host_group`: 

```python
def feature(row):
    h = row.get("coin_launch_host") or ""
    if h == "ipfs.io": return "pump"
    if h == "": return "empty"
    if "j7tracker" in h: return "j7"
    if "uxento" in h: return "uxento"
    if h in ("pump.mypinata.cloud", "storage.googleapis.com"): return "other_std"
    return "third_party_other"
```

Feature `progress_bin`: 

```python
def feature(row):
    p = row.get("tape_curve_progress")
    if p is None: return None
    for t in (0.05,0.1,0.15,0.2,0.3,0.5,0.8,1.0):
        if p < t: return "<%.2f" % t
    return ">=1"
```

Rule `R1_tweet_launch_tool_moving`: Non-mayhem coin linking a tweet/community, launched via a third-party tool (not pump.fun's ipfs.io), curve 15-100%, 3+ buys in last 5s

```python
def rule(row):
    p = row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and row.get('info_twitter_kind') in ('tweet','community') and row.get('coin_launch_host')!='ipfs.io' and 0.15 <= p < 1 and (row.get('tape_buys_5s') or 0) >= 3
```

Rule `R2_known_creator`: Creator whose coins it bought before, curve 15-100%, 3+ buys in last 5s

```python
def rule(row):
    p = row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and (row.get('creator_coins_bought_before') or 0) >= 1 and 0.15 <= p < 1 and (row.get('tape_buys_5s') or 0) >= 3
```

Rule `R3_stampede`: Any non-mayhem coin, curve 30-100%, 20+ buys and 10+ SOL in last 5s

```python
def rule(row):
    p = row.get('tape_curve_progress') or 0
    return (not row.get('coin_mayhem')) and 0.3 <= p < 1 and (row.get('tape_buys_5s') or 0) >= 20 and (row.get('tape_sol_in_5s') or 0) >= 10
```

