# Playbook: tried

Made by: agent, without copytrading columns. 12 turns, $0.50.

## What the agent found

### In one sentence
This wallet buys coins that are already running: tweet-based coins launched with third-party tools by creators who launch many coins and have filled curves before. It buys while money is still pouring in (5+ SOL in the last 30 s, curve at 40% or more, or already graduated). It doesn't copy a fixed list of wallets.

### The coins it buys
The training part has 101 buys and 1,009 skipped coins.
- **Money flowing in right now.** 91% of its buys had 5+ SOL bought in the last 30 s, against 14% of skipped coins. 77% had 2.4+ SOL bought in the last 5 s, against 5%. 91% had a trade within the last second, against 25%.
- **Far along the curve.** 93% of buys had the curve at 39% or more (market cap above 52 SOL), against 18% of skipped coins. 46% had already graduated to PumpSwap, against 10%. 92% had 20+ holders, against 18%.
- **Creator with a track record.** 88% of buys came from a creator with at least one earlier coin that filled its curve, against 42% of skipped coins. 51% came from creators with 10+ such coins, against 12%. 57% came from creators with 280+ earlier launches, against 22%. It bought an earlier coin from the same creator in 30% of buys, against 6%.
- **Third-party launch tool.** 83% of buys came from a third-party tool, against 36% of skipped coins (J7 Tracker 42% vs 18%; rapidlaunch, extraction.live, sdfgsdfsdf.uk and fast-ipfs each 3–7% vs 1–2%). Only 13% of buys were made on pump.fun's own site, against 60% of skipped coins.
- **Linked to a specific tweet.** 86% of buys linked a tweet, against 49% of skipped coins. The tweet was usually fresh: 33% were posted within 5 s of the coin's launch or even after it, against 11%. 14% of buys had a tweet author whose coins it had bought before, against 5%.
- **Big launch.** 92% of buys had the creator buy 1+ SOL in its own launch block, against 46%. 75% had 18+ SOL come in during the first 5 s, against 20%. 87% had at least one sniper, against 50%.
- **Names in a wave.** 46% of buys had 12+ coins with the same ticker in the last 6 h, against 19%. 73% had an exact name match in the last 6 h, against 45%. The names are news and tweet stories ("Twitch GIFS", "Digital Goods Media", "Money Mushroom", "The Five Survivors"). It usually buys one of many same-name launches, the one that is taking off, not necessarily the first.

### Who it copies
It doesn't run a copy list. Of about 50 million big buys (0.5+ SOL) by other wallets, it followed 292. Follow rates are close to zero for every size: lift 0.66 for 0.5–1 SOL, 1.05 for 1–2 SOL, 1.86 for 2–5 SOL and 1.13 for 5+ SOL.
- When it does land right behind a big buy, it is on average 0.57 slots behind, and 43% of the time in the same block, about 390 places back. That is just what happens when you buy into a busy coin, not a sign of copying.
- No wallet is followed often. The best is 5 times (for example F53Y9sbc…, 9NYThJ8A… and GLLth2eP…, each about 0.4% of their 1,200 big buys).
- A few tiny wallets show high rates on very small counts: 28kX8MiA… followed 4 of 7 times, and 9YkzUhuq… 3 of 5 times, both in the same block about 15 places back. These are probably launch or bundle wallets on coins it was buying anyway. None of these wallets is a known name.
- The lead_* columns are not in this dataset, so the playbook uses no same-block signals.

### When it buys
It buys a coin that is surging. Among the hot coins, the ones it bought had more coming in during the last 5 s (36% of buys had 28+ SOL, against 9% of skipped) and were rising (26% were up 35% or more in 30 s, against 9%). It leans toward market caps of 194–614 SOL (34% vs 11%).

Age is not a filter: buys range from 5 seconds to many hours old. 45% of buys were older than 324 s, against 23% of skipped coins, so this is not a "younger coin" effect. When to buy is decided by fresh money coming in, not by age.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 22% of skipped coins.
- Coins priced in another token, such as USDC: 0% vs 4%.
- Quiet coins: no buys in the last 5 s in 5% of buys vs 71% of skipped.
- Coins with no Twitter link (6% vs 38%) or only a profile link (5% vs 12%).
- Brand-new creators: no earlier coins in 7% of buys vs 26%.
- Tiny dev buys under 1 SOL: 8% vs 54%.

### Traits that don't matter
Name and ticker length, name style (all-caps is slightly avoided), description (only very long ones are slightly avoided), website, telegram (no buy has one), vamp_* signals, hour of day, and the wallet's own buying pace.

### The playbook
These are training-part numbers. All three rules together: precision 79%, recall 81% (104 coins flagged, 82 of them bought).
1. **Pro deployer, third-party tool, hot.** Launched with a third-party tool by a creator with 1+ earlier coin that filled its curve, with 5+ SOL bought in the last 30 s and the curve at 40%+ or graduated. Precision 81%, recall 72%.
2. **Veteran creator, hot.** Creator with 10+ earlier coins that filled their curve, with the same flow and curve conditions. Precision 87%, recall 48%.
3. **Tweet surge.** Linked to a specific tweet, with 10+ SOL bought in the last 5 s and the curve at 40%+. Precision 81%, recall 51%.

### Left unexplained and caveats
- **Missed buys.** 19% of buys match no rule. They are mostly coins it re-entered after they cooled off: graduated or old coins with under 5 SOL in the last 30 s (for example "Double Disinflation", "Mermaid", "eepy"). There is also one buy at age 0 of a pump.fun-site coin with no socials ("FAAAHHH").
- **Choosing between hot coins.** When several hot coins are available at once, it buys about one. The rules flag 22 hot coins it skipped, so they don't capture how it chooses among them.
- **Small sample.** The data covers 101 buys over roughly six weeks. Launch-tool hosts change often, so "third-party tool" (anything other than ipfs.io or Google storage) is safer than naming specific hosts.
- **Missing column in the final score.** Rules 1 and 2 use a "hot" column I added (5+ SOL in the last 30 s, and curve 40%+ or graduated). The final scoring needs that column; if it isn't carried over, those two rules flag nothing.
- **How fast it buys.** The flow conditions need it to act within seconds, which fits a bot or a very fast human.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| pro_deployer_3p_hot | Launched with a third-party tool (not ipfs.io / pump.fun site), by a creator with 1+ earlier coin that filled its curve, with 5+ SOL bought in the last 30s and curve 40%+ or already graduated | 0.7826 | 0.439 | 8.6087 | 0.8111 | 0.7228 |
| veteran_creator_hot | Creator with 10+ earlier coins that filled their curve, 5+ SOL bought in last 30s, curve 40%+ or graduated | 0.8182 | 0.2195 | 9.0 | 0.8727 | 0.4752 |
| tweet_surge | Twitter link to a specific tweet, 10+ SOL bought in last 5s, curve 40%+ | 0.875 | 0.1707 | 9.625 | 0.8125 | 0.5149 |
| **any rule** | | **0.8214** | **0.561** | 9.0357 | 0.7885 | 0.8119 |

Buys no rule explains (held-out): **0.439**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9866, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `hot`: 5+ SOL bought in last 30s and curve 40%+ or graduated

```python
def feature(row):
    s30 = row.get('tape_sol_in_30s') or 0
    cp = row.get('tape_curve_progress') or 0
    amm = row.get('tape_on_amm')
    return s30 >= 5 and (cp >= 0.4 or amm in (True, 'True'))
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '', 'storage.googleapis.com')
```

Feature `name_style`: 

```python
def feature(row):
    n = row.get('coin_name') or ''
    if not n: return 'none'
    if n.isupper(): return 'upper'
    if n.islower(): return 'lower'
    if ' ' in n.strip(): return 'multiword'
    return 'mixed'
```

Rule `pro_deployer_3p_hot`: Launched with a third-party tool (not ipfs.io / pump.fun site), by a creator with 1+ earlier coin that filled its curve, with 5+ SOL bought in the last 30s and curve 40%+ or already graduated

```python
def rule(row):
    return bool(row.get('hot')) and bool(row.get('third_party_tool')) and (row.get('creator_prior_completed') or 0)>=1
```

Rule `veteran_creator_hot`: Creator with 10+ earlier coins that filled their curve, 5+ SOL bought in last 30s, curve 40%+ or graduated

```python
def rule(row):
    return bool(row.get('hot')) and (row.get('creator_prior_completed') or 0)>=10
```

Rule `tweet_surge`: Twitter link to a specific tweet, 10+ SOL bought in last 5s, curve 40%+

```python
def rule(row):
    cp=row.get('tape_curve_progress') or 0
    return row.get('info_twitter_kind')=='tweet' and (row.get('tape_sol_in_5s') or 0)>=10 and cp>=0.4
```

