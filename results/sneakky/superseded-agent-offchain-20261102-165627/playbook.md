# Playbook: sneakky

Made by: agent, without offchain columns. 15 turns, $0.64.

## What the agent found

### In one sentence
sneakky doesn't snipe fresh launches. It buys coins that have already worked: 100 to 10,000 SOL market cap, usually already graduated to PumpSwap, often made with a third-party launch tool or already held by a known wallet. It buys while money is still pouring in, with buy sizes around 10 SOL (the middle of its last 20 buys).

### The coins it buys
All figures are from 196 buys and 1,960 skipped coins in the training part.
- **Already ran:**
  - Market cap above 115 SOL: 88% of its buys vs 19% of skipped coins.
  - Market cap under 28 SOL: 0% of buys vs 28% of skipped coins.
  - Sweet spot is 200 to 3,000 SOL, where 45–52% of coins were bought. Above 10,000 SOL it drops to 5%.
  - Price up 2.5x or more since the first trade: 89% vs 19%.
  - Curve 83% or more filled: 82% vs 19%.
- **Already graduated to PumpSwap:** 71% vs 18%.
- **Busy tape:**
  - 616 or more buys so far: 79% vs 20%.
  - 73 or more holders: 89% vs 18%.
  - Biggest single buy of 10+ SOL: 69% vs 20%.
- **Third-party launch tool** (anything other than pump.fun's own site): 57% vs 33%. J7 Tracker is 33% vs 18%; uxento, rapidlaunch and usepaid are each slightly over-represented. Among coins above 100 SOL, the tool split is 56.5% vs 21%.
- **Known wallets already in** (decu, 9qz7, cented, truno, fhbh_copybot): 45% vs 7%. Among coins above 100 SOL it's 47% vs 11%. When cented is in, 85% of those coins were bought.
- **Bots waiting on the coin:** 675 or more failed transactions in 53% vs 19%; none in 1.5% vs 37%.
- **Launch traits (weak, partly just "it became a runner"):**
  - Snipers in the launch block: 85% vs 55%.
  - 15 or more buyers in the first 5 seconds: 48% vs 22%.
  - Creator had 12 or more earlier coins that filled their curve: 22% vs 12%.
- **The leading coin of a theme, not a copy:**
  - It buys inside active metas: 6+ similar names in the past hour in 23% vs 17% (none in 28% vs 42%).
  - Among coins above 100 SOL, an exact-name copy of a coin that already took off (vamp similarity 1.0) is 7% of buys vs 29% of skipped. It buys the one that's actually running (e.g. Billion, zkSVM, Chill House, Cobie).
- **Quote token:** it slightly prefers coins priced in the pump token (pumpCm…): 6% vs 1.6%. It avoids USDC-quoted coins: 1% vs 3.9%.

### Who it copies
- **It mostly doesn't copytrade.**
  - The last buy before its own lands in the same block 27% of the time vs 3.5% for skipped coins, and 1–2 blocks earlier 33% vs 8%.
  - That mostly reflects how busy these coins are. The wallets it lands behind change almost every time: 244 different ones, and `lead_prev_wallet_followed` is 0 for 98% of buys.
- **Its follow rate rises with buy size:** lift 0.79 for 0.5–1 SOL buys, 0.87 for 1–2 SOL, 1.5 for 2–5 SOL, and 2.62 for 5+ SOL. That's reacting to big buys and flow, not to a list.
- **A biggest buy of 1+ SOL in the 2 seconds before** shows up in 36% of its buys vs 3% of skipped coins. This partly depends on same-block data, which only a bot could see in time.
- **Only two wallets show real following:**
  - `2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M` (unnamed): followed 8 of its 54 big buys (15%), always in the same block, about 10 places behind.
  - `777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983` (unnamed): followed 4 of 20 (20%), same block, about 7 places behind.
  - Together these are about 12 events, a few percent of its activity.

### When it buys
- **Coin age:** coins over 21 minutes old (1,270 s+) are 54% of its buys vs 22% of skipped coins. Coins under 72 seconds old are 6% vs 27%.
- **The moment is when flow comes back:**
  - Last trade within 1 second: 82% vs 24%.
  - 5+ SOL bought in the last 30 seconds: 82% vs 14%.
  - 7 or more buys in the last 5 seconds: 53% vs 7%.
  - Price up in the last 30 seconds: 66% vs 17%. Among coins at 150–10,000 SOL, up 14% or more in 30 seconds is 44% vs 9%.
- **Dip from the high:** it usually buys 1–30% off the top (49% vs 23%), not at a fresh high (3% vs 27%).
- **A small second mode:** launch rushes. A coin under 2 minutes old with 40+ SOL in 30 seconds and 500+ bots waiting.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 19% of skipped coins.
- Dead or quiet coins: no SOL in the last 30 seconds is 2.5% vs 44%.
- Coins still under about 60 SOL market cap.
- Pure name copies of a coin that already took off.
- Coins already above 10,000 SOL.

### Traits that don't matter
- Name and ticker length or style, cashback option, create version, creator launch frequency and creator buy share, hour and weekday, and its own recent buying pace show no difference.
- Twitter link kind, website, telegram and description aren't in the data, so I couldn't test socials.

### The playbook
A coin is flagged if any rule fires. Combined on the training part: **67% precision, 70% recall** (206 flagged, 138 bought); 30% of buys aren't covered.
1. **Third-party tool runner:** market cap 150–10,000 SOL, launched with a third-party tool, 5+ SOL bought in the last 30 seconds. Precision 73%, recall 37%.
2. **Known wallet already in:** market cap 150–10,000 SOL and at least one known wallet (decu, cented, 9qz7, truno, fhbh_copybot) has bought. Precision 74%, recall 37%.
3. **Pumping now:** market cap 100–10,000 SOL, price up 15%+ in 30 seconds, 5+ SOL in. Precision 76%, recall 36%.
4. **Bot crowd:** market cap 100–10,000 SOL, 20+ SOL in 30 seconds, 300+ failed bot transactions on the coin. Precision 77%, recall 40%.
5. **Launch rush:** under 2 minutes old, 40+ SOL in 30 seconds, 500+ failed bot transactions. Precision 50%, recall 4%.

None of the rules need same-block data.

### Left unexplained and caveats
- **Missed buys:** the 30% the rules miss are mostly:
  - quiet, old coins it re-enters (e.g. Unc Ash, Zetetzone: almost no SOL in 30 seconds),
  - pump.fun-site coins at 100–150 SOL with modest flow,
  - fast launch rushes below 100 SOL market cap.
- **Built-in bias:** the skipped coins skew young and dead. So "big market cap and busy tape" splits buys from skips very easily (the model scores AUC 0.97), and the rules' precision is probably optimistic.
- **Overlap:** the rules overlap heavily, all on the same "established runner with live flow" core.
- **Known-wallet signal:** it may partly be a proxy for coin quality rather than the wallet following them.
- **Copytrading:** the two followed wallets rest on very few events (8 and 4).

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_tool_runner | mcap 150-10000 SOL, third-party launch tool, 5+ SOL bought in last 30s | 0.7667 | 0.3966 | 8.4333 | 0.7347 | 0.3673 |
| R2_known_in | mcap 150-10000 SOL with a known wallet already in | 0.6875 | 0.3793 | 7.5625 | 0.7423 | 0.3673 |
| R3_pumping | mcap 100-10000 SOL, price up 15%+ in 30s, 5+ SOL in 30s | 0.8182 | 0.3103 | 9.0 | 0.7634 | 0.3622 |
| R4_bot_crowd | mcap 100-10000, 20+ SOL in 30s, 300+ failed txs | 0.7931 | 0.3966 | 8.7241 | 0.7723 | 0.398 |
| R5_launch_rush | under 2 min old, 40+ SOL in last 30s, 500+ failed txs | 0.3333 | 0.0172 | 3.6667 | 0.5 | 0.0357 |
| **any rule** | | **0.6949** | **0.7069** | 7.6441 | 0.6699 | 0.7041 |

Buys no rule explains (held-out): **0.2931**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.973, picks the bought coin 0.8621 of the time.

## Exact rules

Feature `mcap_band`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol')
    if m is None: return None
    for t in [30,60,100,200,300,500,1000,3000,10000]:
        if m < t: return '<'+str(t)
    return '>=10000'
```

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','')
```

Feature `prev_same_block`: 

```python
def feature(row):
    s = row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s == 0: return '0 same'
    if s <= 2: return '1-2'
    if s <= 10: return '3-10'
    return '>10'
```

Feature `age_band`: 

```python
def feature(row):
    a = row.get('coin_age_s') or 0
    for t in [60,300,900,1800,3600,7200,21600]:
        if a < t: return '<'+str(t)
    return '>=21600'
```

Feature `known_name_first`: 

```python
def feature(row):
    n = row.get('who_known_names')
    if not n: return 'none'
    return str(n)[:40]
```

Rule `R1_tool_runner`: mcap 150-10000 SOL, third-party launch tool, 5+ SOL bought in last 30s

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    h=row.get('coin_launch_host') or ''
    return 150<=m<10000 and h not in ('ipfs.io','') and (row.get('tape_sol_in_30s') or 0)>=5
```

Rule `R2_known_in`: mcap 150-10000 SOL with a known wallet already in

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return 150<=m<10000 and (row.get('who_known_buyers') or 0)>=1
```

Rule `R3_pumping`: mcap 100-10000 SOL, price up 15%+ in 30s, 5+ SOL in 30s

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return 100<=m<10000 and (row.get('tape_change_30s') or 0)>=0.15 and (row.get('tape_sol_in_30s') or 0)>=5
```

Rule `R4_bot_crowd`: mcap 100-10000, 20+ SOL in 30s, 300+ failed txs

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return 100<=m<10000 and (row.get('tape_sol_in_30s') or 0)>=20 and (row.get('waiters_failed_txs') or 0)>=300
```

Rule `R5_launch_rush`: under 2 min old, 40+ SOL in last 30s, 500+ failed txs

```python
def rule(row):
    return (row.get('coin_age_s') or 1e9)<120 and (row.get('tape_sol_in_30s') or 0)>=40 and (row.get('waiters_failed_txs') or 0)>=500
```

