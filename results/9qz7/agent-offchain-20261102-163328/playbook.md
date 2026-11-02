# Playbook: 9qz7

Made by: agent, without offchain columns. 14 turns, $0.57.

## What the agent found

### In one sentence
9qz7 is a copy bot that trades in the same block as its target. About two thirds of its buys land in a coin's launch block or the next one, right behind the creator's own buy. Almost all the rest come right behind a buy of 0.5 SOL or more by a wallet it has followed before. Mayhem coins are the one kind it almost never touches.

### The coins it buys
- **Not mayhem mode:** 99.8% of its buys vs 66% of skipped coins (mayhem coins are 34% of skipped coins but 0.16% of its buys). This is the clearest profile trait.
- **Brand new:** 51% of its buys happen in the launch block itself (every one of the 1,567 rows at age 0 is a buy), and 67% within 2 blocks. Only 0.4% of skipped coins are that young. The skipped sample leans older, so read this as how it trades, not as a preference among coins.
- **Third-party launch tools:** J7 Tracker 40% of its buys vs 17% of skipped coins, Uxento 14% vs 4%, RapidLaunch and extraction.live about 2% each vs under 1%. pump.fun's own site (ipfs.io) is 29% of its buys vs 64% of skipped coins. In the older-coin follow trades, J7 is 51% of buys vs 17% of skipped coins.
- **Big dev buy and launch-block snipers:** dev buy of 2 SOL or more in 61% of its buys vs 21% of skipped coins. At least one launch-block sniper in 75% of its buys vs 34%. 5+ SOL in the first second in 60% of its buys vs 21%.
- **Creators it has bought from before:** 60% of its buys vs 15% of skipped coins.
- **Serial creators whose coins took off:** creator had 15+ earlier coins that filled their curve in 31% of its buys vs 14% of skipped coins, and 114+ coins that reached 2× in 46% vs 19%.
- **Priced in another token:** mildly favoured. Priced in SOL is 75% of its buys vs 84% of skipped coins; the pump token, SPCX and a few xStocks show up about twice as often in buys. Coins priced in USDC are avoided: 0.2% of its buys vs 2% of skipped coins.

### Who it copies
It copies almost every time:
- **How close:** 99.9% of its buys come within 3 blocks of the previous buy on the coin. The biggest buy in the 2 seconds before is in the same block for 76% of its buys and one block earlier for 21%. Within the same block it sits on average about 150 places behind.
- **What size:** that biggest buy is 1.6 SOL or more in 66% of its buys vs 1.6% of skipped coins.
- **Who, at launch:** in launch-block trades, the buy it follows is the creator's own in 78% of cases.
- **Who, on older coins:** it follows a list of wallets, not any big buy. Its follow rate for big buys in general is only 0.3%. It rises a little with size (0.16% at 0.5–1 SOL, 0.6% at 5+ SOL) and is near zero on PumpSwap (0.01%).
- **The list:** a few wallets get far higher rates. In 85% of its older-coin buys, the wallet in front is one it had already followed before, vs 0.5% of skipped coins.

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| 62qEWURT… | – | 42 | 44% |
| 6ejT3iUN… | – | 48 | 41% |
| 9gnJFS3L… | – | 37 | 37% |
| HrDLkiLC… | – | 49 | 24% |
| 2MJQCrvZ… | – | 55 | 24% |
| CgaA9a1J… | – | 42 | 16% |
| 4vw54BmA… | decu | 54 | 15% |
| 3h65MmPZ… | – | 57 | 14% |
| truno | – | 38 | 13% |
| VJSDW6S7… | – | 64 | 12% |
| CyaE1Vxv… | cented | 47 | 7.6% |
| Fhbh1DTU… | fhbh_copybot | 41 | 2.9% |

- **Known wallets:** a known wallet bought in the last 30 seconds in 7.6% of its buys vs 0.9% of skipped coins.

### When it buys
- **At launch:** in the launch block or the next one, as soon as the dev buy lands.
- **On older coins:** within one block of a buy of 1 SOL or more. At that point:
  - 79% of its buys have 2+ SOL bought in the last 5 seconds, vs 11% of skipped coins.
  - 76% buy at the coin's highest price so far, vs 35%.
  - 74% are more than 13% along the bonding curve, vs 20%.
  - 62% have a market cap of 38 SOL or more, vs 21%.
- **No time-of-day pattern.**

### What it avoids
- Mayhem coins.
- Coins priced in USDC.
- Quiet coins: no trade in the last 3+ seconds is 0% of its buys.
- Coins falling from their high.
- Coins whose only big buyer is a wallet it doesn't follow.
- Coins on PumpSwap.

### Traits that don't matter
I checked for socials, but the data has no columns for Twitter link, website, telegram or description. The things that made no real difference:
- Name and ticker length.
- Metas: it leans slightly toward names without a current wave (meta_similar_1h = 0 in 41% of buys vs 35% of skipped coins).
- Vamps: slightly avoided (3+ rising lookalikes in 5% of buys vs 10%).
- Hour of day and its own recent buying pace.
- Create kind and cashback setting.
- Name themes: the example names (Quantum Cat, rep, apeonbed, DELUSION TERMINAL) show no consistent theme, and it buys both originals and copies.

### The playbook
| Rule | What it says | Precision | Recall |
|---|---|---|---|
| 1. Launch snipe | Not mayhem, coin is 2 blocks old or less: buy behind the dev buy | 96.9% | 67.0% |
| 2. Follow a known leader | Not mayhem; a wallet it has followed before buys 0.5+ SOL in the same or previous block | 98.6% | 69.7% |
| 3. Same-block big buy | Not mayhem; 1+ SOL bought just ahead in the same block, market cap 35+ SOL | 95.1% | 54.9% |

Together the three rules cover 97.9% of its buys at 94.6% precision. This is submitted as the final playbook.

### Left unexplained and caveats
- **Only 2.1% of buys are left unexplained.** I haven't checked whether they are noise or a small strategy of their own.
- **Same-block signals:** rules 1 and 3, and most cases of rule 2, depend on trades in the same block. Only a bot could act on these; a person could not see them in time.
- **Rule 1 is partly a sampling effect.** Skipped coins are almost never that young, so its precision is inflated by how the comparison set was drawn, not by choice.
- **Rule 2 may not carry forward.** It uses follow counts taken from training time only. If 9qz7 changes its list of leaders, this rule will weaken on new data.
- **Snipe vs follow mode is my inference.** XGBoost reaches AUC 0.999 almost entirely on how many blocks behind the lead buy it trades. That means "right behind a buy" is the key signal, but it says little about which coin traits drive the choice.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| launch_snipe | coin in its launch block or next (age<=2 slots), not mayhem | 0.9531 | 0.6277 | 10.093 | 0.9686 | 0.6695 |
| follow_repeat_leader | buy >=0.5 SOL in same/prev block by a wallet it already followed before | 0.9832 | 0.707 | 10.4119 | 0.9858 | 0.6967 |
| same_block_big_buy | 1+ SOL bought in the same block just ahead, mcap>=35, not mayhem | 0.9219 | 0.5551 | 9.7627 | 0.9511 | 0.5486 |
| **any rule** | | **0.9204** | **0.9785** | 9.7466 | 0.9464 | 0.9789 |

Buys no rule explains (held-out): **0.0215**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.996 of the time.

## Exact rules

Feature `lead_is_creator`: 

```python
def feature(row):
    c=row.get('coin_creator'); w=row.get('lead_big_wallet') or row.get('lead_prev_wallet')
    return bool(c and w and c==w)
```

Feature `age_slots_bin`: 

```python
def feature(row):
    a=row.get('coin_age_slots')
    if a is None: return None
    if a<=0: return 's0'
    if a<=2: return 's1-2'
    if a<=10: return 's3-10'
    if a<=50: return 's11-50'
    return 's50+'
```

Feature `pb_hit`: 

```python
def feature(row):
    a=row.get('coin_age_slots'); s=row.get('lead_big_slots_before'); h=row.get('coin_launch_host') or ''
    sol=row.get('lead_big_sol') or 0
    if a is not None and a<=2 and not row.get('coin_mayhem'): return True
    if s is not None and s<=1 and sol>=1 and (row.get('lead_big_wallet_followed') or 0)>=3: return True
    if h in ('metadata.j7tracker.io','meta.uxento.io') and s is not None and s<=1 and sol>=1 and (row.get('tape_mcap_sol') or 0)>=37: return True
    if (row.get('who_known_buyers_30s') or 0)>=1 and s is not None and s<=1 and sol>=0.5: return True
    return False
```

Rule `launch_snipe`: coin in its launch block or next (age<=2 slots), not mayhem

```python
def rule(row):
    a=row.get('coin_age_slots')
    return a is not None and a<=2 and not row.get('coin_mayhem')
```

Rule `follow_repeat_leader`: buy >=0.5 SOL in same/prev block by a wallet it already followed before

```python
def rule(row):
    s=row.get('lead_big_slots_before')
    return s is not None and s<=1 and (row.get('lead_big_sol') or 0)>=0.5 and (row.get('lead_big_wallet_followed') or 0)>=1 and not row.get('coin_mayhem')
```

Rule `same_block_big_buy`: 1+ SOL bought in the same block just ahead, mcap>=35, not mayhem

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=1 and (row.get('tape_mcap_sol') or 0)>=35 and not row.get('coin_mayhem')
```

