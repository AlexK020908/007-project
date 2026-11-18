# Playbook: tried

Made by: agent. 15 turns, $0.67.

## What the agent found

### In one sentence
This wallet buys pump.fun coins that are already taking off and were made by professional launchers: usually a third-party launch tool, a tweet link, and a serial creator with a real dev buy. It buys in the block or two right after a burst of buying (median well over 1 SOL in the last 5 s) at a market cap of 50+ SOL, often on graduated PumpSwap pools. It doesn't follow a fixed list of wallets; it reacts to activity.

### The coins it buys
- **Hot right now:** 77% of its buys had 2.4+ SOL bought in the last 5 s, vs 5% of skipped coins. 71% of skipped coins had no buying in the last 5 s at all, vs 5% of buys. 91% of buys came within 1 s of the last trade, vs 25% of skipped coins.
- **Market cap / curve:** 93% of buys were at 52+ SOL market cap and 39%+ curve progress, vs 18% of skipped coins. 46% were already graduated to PumpSwap, vs 10% of skipped coins.
- **Creator:** 88% of buys came from a creator with at least one earlier coin that filled its curve, vs 42% of skipped coins. For 10+ such coins it's 51% vs 12%. 57% of buys came from creators with 280+ earlier launches, vs 22%.
- **Dev buy at launch:** 92% of buys had a creator buy of 1+ SOL, vs 46% of skipped coins. Creator buys under 1 SOL are 8% vs 54%.
- **Twitter link is a specific tweet:** 86% of buys vs 49% of skipped coins. No Twitter link is 6% vs 38%; a profile link is 5% vs 12%.
- **Launch tool:** 84% of buys used a third-party tool, vs 37% of skipped coins. By tool:
  - J7 Tracker: 42% vs 18%
  - rapidlaunch: 7% vs 1.7%
  - extraction.live: 7% vs 1.6%
  - sdfgsdfsdf.uk: 7% vs 1.1%
  - pump.fun's own site (ipfs.io): only 13% vs 60%
- **Strong launch:** 75% of buys had 18+ SOL in the first 5 s, vs 20%. 67% had 14+ buyers in the first 5 s, vs 20%. 87% had at least one sniper, vs 50%.
- **Known wallets already in** (cented, decu, truno, fhbh_copybot): 39% of buys vs 3% of skipped coins.
- **Bots waiting:** 83% of buys had 14+ wallets with failed transactions on the coin, vs 14%.
- **Name themes:** news and tweet narratives raced by many same-name copies at once. Examples are "RIP Noah Conner", "SLOWLANA", "Jewcoin", "Agent Scalp" and "that seems undervalued".
  - 46% of buys had 12+ same-ticker coins in the last 6 h, vs 19%.
  - It doesn't buy the first copy; it buys whichever copy is getting the volume. Being a vamp of a coin that already took off doesn't matter: 72% vs 70% have none.
- **Sells against it:** it has bought from this creator before in 30% of buys vs 6%, and from this tweet author before in 14% vs 5%.

### Who it copies
It doesn't copy a fixed list; it buys right behind whatever buying is going on.
- **How close behind:** 80% of its buys land within 2 blocks of the previous buy (46% in the same block, typically tens to hundreds of places behind), vs 12% of skipped coins.
- **Size of what it follows:** 88% of buys had a buy in the 2 s before. That biggest recent buy was 1.4+ SOL in 50% of buys, vs 2% of skipped coins.
- **The leaders tool:** it followed 292 big buys out of about 50M.
  - Lift by size is flat: 0.66 at 0.5–1 SOL, 1.05 at 1–2 SOL, 1.86 at 2–5 SOL, 1.13 at 5+ SOL.
  - No wallet was followed more than 5 times. The handful with high lift are tiny samples: 28kX8MiA…Cnaj2 4 of 7, 9YkzUhuq…SA269 3 of 5, Ac6bG3gb…6Yv5 2 of 2, all in the same block. None are known wallets.
  - lead_prev_wallet_followed and lead_big_wallet_followed are essentially 0 on every buy.

### When it buys
- **Moment:** the instant volume spikes, at 50+ SOL market cap, with trades landing every second.
- **Coin age** varies a lot: 32% of hot buys are under 63 s old, but 45% of all buys are over 5 minutes old (re-pumps and post-graduation runs).
- **Price move:** price is up over the last 30 s in 56% of buys vs 15%.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 22% of skipped coins.
- Coins priced in another token, such as USDC: 0% vs 4%.
- Dead or quiet coins: no trade in 8+ s is 1% vs 52%.
- Coins under 30 SOL market cap: 1% vs 55%.
- Plain pump.fun launches with no socials and first-time creators: 0 earlier coins is 7% vs 26%.

### Traits that don't matter
Name and ticker length, description, website, telegram (never present on a buy), vamp signals, creator launches in the last 1h/24h (weak), and the time since its own last buy.

### The playbook
The final submission scored 77% precision and 76% recall together (100 flagged, 77 bought). Two earlier runs of the same three rules gave 72% / 81%, so the combined figure moves between runs.
1. **Proven creator, hot now:** the creator has had a coin fill its curve, it bought 1+ SOL at launch, 1+ SOL has been bought in the last 5 s, and market cap is 50+ SOL. Precision 81%, recall 73%.
2. **Known wallet in, active:** a known wallet (cented, decu, truno, fhbh_copybot…) has already bought, market cap is 50+ SOL, and the last trade was 1 s ago or less. Precision 85%, recall 35%.
3. **Tool + tweet, hot now:** launched with a third-party tool, with a tweet link, 5+ SOL bought in the last 5 s, and market cap 50+ SOL. Precision 79%, recall 52%.

None of the rules needs same-block data, so a person could follow them. A bot-only version, 1+ buy in the same block just ahead plus a 0.5+ SOL buy in the last 2 s, scored 80% precision and 41% recall. I left it out because adding it didn't improve the playbook.

### Left unexplained and caveats
- **Missed buys:** about 24% of buys aren't caught. Most are slow re-entries into older coins (many minutes to hours old) with under 1 SOL in the last 5 s, plus a few fresh launches under 50 SOL market cap.
- **Picking among copies:** when several copies of the same name are all hot at once, the rules can't tell which one it picks. Many false positives are the sibling copy it skipped at the same moment.
- **Small sample:** there are only 101 buys, and the known-wallet list is short.
- **Skewed comparison:** skipped coins are older and quieter, which makes "hot" look stronger than a fair comparison would.
- **Flagged for bots:** the 46% same-block buys show it's a bot, but the playbook doesn't rely on them.

## How the playbook scores on held-out time

Scored on 451 rows (41 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| pro_creator_hot | creator had a coin fill its curve, dev buy>=1 SOL; 1+ SOL bought in last 5s; mcap>=50 | 0.7188 | 0.561 | 7.9062 | 0.8132 | 0.7327 |
| known_in_active | known wallet already bought, mcap>=50, traded in last second | 0.6667 | 0.1463 | 7.3333 | 0.8537 | 0.3465 |
| tweet_tool_hot | third-party tool + tweet; 5+ SOL in last 5s; mcap>=50 | 0.7857 | 0.2683 | 8.6429 | 0.791 | 0.5248 |
| **any rule** | | **0.6944** | **0.6098** | 7.6389 | 0.77 | 0.7624 |

Buys no rule explains (held-out): **0.3902**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9868, picks the bought coin 0.9268 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io', '')
```

Feature `pro_creator`: 

```python
def feature(row):
    return (row.get('creator_prior_completed') or 0) >= 1 and (row.get('launch_dev_buy_sol') or 0) >= 1
```

Feature `hot_now`: 

```python
def feature(row):
    return (row.get('tape_sol_in_5s') or 0) >= 1 and (row.get('tape_mcap_sol') or 0) >= 50
```

Feature `prev_within_1slot`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return 'same_block'
    if s <= 2: return '1-2 slots'
    if s <= 10: return '3-10'
    return '>10'
```

Rule `pro_creator_hot`: creator had a coin fill its curve, dev buy>=1 SOL; 1+ SOL bought in last 5s; mcap>=50

```python
def rule(row):
    return (row.get('creator_prior_completed') or 0)>=1 and (row.get('launch_dev_buy_sol') or 0)>=1 and (row.get('tape_sol_in_5s') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=50
```

Rule `known_in_active`: known wallet already bought, mcap>=50, traded in last second

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return (row.get('who_known_buyers') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=50 and s is not None and s<=1
```

Rule `tweet_tool_hot`: third-party tool + tweet; 5+ SOL in last 5s; mcap>=50

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','') and row.get('info_twitter_kind')=='tweet' and (row.get('tape_sol_in_5s') or 0)>=5 and (row.get('tape_mcap_sol') or 0)>=50
```

