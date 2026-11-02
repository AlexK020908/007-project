# Playbook: decu

Made by: agent, without offchain columns. 13 turns, $0.55.

## What the agent found

### In one sentence
Wallet decu is a momentum bot. It buys new pairs that are already running: past 15% of the bonding curve, with several buys in the last 5 seconds, usually launched through a third-party tool such as J7 Tracker or Uxento, or by a creator whose coins it has bought before. It lands within a few blocks of the latest buy, and often in the same block. It doesn't copy a fixed list of wallets; it reacts to any heavy buying.

### The coins it buys
All figures are from the training part: 4,362 buys and 43,375 skipped coins.
- **Curve already moving:** 94% of its buys were past 15% of the curve, vs 18% of skipped coins. Market cap was above 40.8 SOL for 88% of buys vs 19% of skipped. Holders were 6 or more for 91% vs 17%.
- **Never a mayhem-mode coin:** 0% of buys vs 27% of skipped.
- **Third-party launch tool:** 76% of buys vs 31% of skipped. J7 Tracker alone is 47% vs 16%, Uxento 13% vs 5%, and RapidLaunch 4% vs 2%. pump.fun's own site is only 18% of buys vs 64% of skipped.
- **Creators it has bought from before:** 70% of buys vs 14% of skipped. Among coins that are already running, a creator it bought 4 or more times before gets bought about 70% of the time.
- **Experienced, successful creators:** a creator with 29 or more earlier coins that reached 5x is 44% of buys vs 14% of skipped. A creator with 12 or more earlier coins that filled their curve is 34% vs 11%.
- **Big launches:** creator's own buy of 3 SOL or more is 66% vs 20%. Four or more snipers is 42% vs 10%. More than 10 SOL in the first 5 seconds is 81% vs 19%.
- **Bots waiting on the coin:** 7 or more wallets with failed transactions is 67% vs 11%.
- **Known wallets already in** (truno, cented, 9qz7, fhbh_copybot): 17% vs 2%.
- **Cashback flag on:** 30% vs 15%. This is weak and probably comes along with the launch tool.
- **Priced in another token:** a mild lean. The pumpCm… token is 4.5% vs 1.7%. It almost never buys coins priced in USDC: 0.3% vs 2.8%.

### Who it copies
It does trade the way a copy bot does, but it doesn't follow a list.
- **How far behind:** 84% of its buys come within 5 blocks of the previous buy, vs 22% for skipped coins. 25% land in the same block right behind another buy (18% behind one buy, 7% behind two or more), vs 3.4% for skipped coins. In those same-block cases it sits on average about 330–400 places back.
- **Size of the buy it follows:** a 1+ SOL buy in the 2 seconds before is there for 42% of buys vs 3% of skipped.
- **Rate per big buy:** across all 42 million big buys (0.5+ SOL) the follow rate is flat at about 0.03%. It does not rise with size: 5+ SOL buys get a lower rate (lift 0.28). Curve buys get more follows than PumpSwap buys (lift 1.8 vs 0.5).
- **Wallets with high lift:** a few stand out, but none explains much of what it buys:
  - FBPEacRh…DfDk: followed 82 times out of 1,163 big buys (7%, lift 279).
  - 7NArTGmG…sgU: 33 out of 514 (6.4%, lift 254).
  - CdHUPDY4…EaL: 20 out of 110 (18%, lift 719).
  - None of these has a known name.
- **Busiest leaders:** 64hP97Bw… (113 follows) and omegoMAe… (103) have only lift of about 3, which is ordinary.
- **Bottom line:** it reacts to any burst of buying on a coin that fits the profile. It does not mirror particular wallets.

### When it buys
- **Buying right now:** 71% of buys had 8 or more buys in the last 5 seconds, vs 7% of skipped. 76% had more than 2.9 SOL come in over the last 5 seconds, vs 8%. 68% came when the last trade was in the same second.
- **Age:** it is usually very early. 52% of buys were on coins under 14 seconds old, vs 24% of skipped. It also buys runners up to about 10 minutes old.
- **Among coins already past 15% of the curve:**
  - It prefers the 49–69% band (32% of buys vs 18% of skipped).
  - It prefers 50+ SOL in the last 30 seconds (33% vs 18%).
  - It prefers a price already 10% or more below its peak (60% vs 41%).
  - It leans away from coins 16–41 seconds old (18% vs 31%).

### What it avoids
- Mayhem-mode coins: never bought.
- Untouched coins: curve under 2% is 0.6% of buys vs 55% of skipped. No buys in the last 5 seconds is 3% vs 63%.
- Coins priced in USDC.
- Coins that have already moved to PumpSwap: only 3% of the buys it makes on running coins, vs 15% of the skipped ones. The exception is when a third-party tool launched it; then it still buys about half of them.
- Coins launched on pump.fun's own site with a first-time creator.

### Traits that don't matter
Name and ticker length, how alike its name is to other recent launches, copies of coins already taking off, how many coins the creator launched in the last 24 hours, the hour of day, and the create version (v1/v2) made little or no difference. Similar-name searches show it buys news and topic names (BANK, Donald Duck, Legend, Blaze), often while copies launch seconds apart, without a lasting theme. The data has no Twitter, website, telegram or description columns, so socials could not be checked.

### The playbook
I submitted this as the final playbook. As a whole it has 59% precision and catches 83% of buys on the training part.
1. **Tool runner:** launched with a third-party tool, curve past 15% (graduated coins included), not mayhem, 3 or more buys in the last 5 seconds. Precision 59.5%, catches 66% of buys.
2. **Familiar creator:** a creator whose coins it has bought before, curve past 15%, not mayhem, 3 or more buys in the last 5 seconds. Precision 67%, catches 61% of buys.
3. **Runner:** still on the curve and past 40%, 25 or more SOL in the last 30 seconds, 10 or more buys in the last 5 seconds. Precision 71%, catches 43% of buys.
4. **Follow a repeat leader:** the biggest buy in the 2 seconds before is 0.5 SOL or more, from a wallet it has bought right behind before, and the coin is not mayhem. Precision 74%, catches 19% of buys. This is a bot rule: much of it depends on trades in the same or the very next block, which a person couldn't see in time.

### Left unexplained and caveats
- **Missed buys:** 17% of buys match no rule. These are mostly coins under 15% of the curve, coins with few buys in the last 5 seconds, or graduated coins from pump.fun's own site.
- **Precision ceiling:** precision tops out around 60–70%, likely because at a given moment several coins can fit the profile and it buys only one of them.
- **Fitted on training only:** rules 2 and 4 rely on its own past (which creators it bought from, which wallets it followed). Those counts were built from training time only, so they may weaken when scored on the held-out time.
- **Age bias:** skipped coins tend to be older, so part of the "early and active" signal is just youth. Even so, the curve and buying-activity effects hold among coins that are already running.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tool_hot | 3rd-party tool, curve 15%+ (incl. graduated), 3+ buys in 5s | 0.6234 | 0.6488 | 6.8496 | 0.595 | 0.6635 |
| repeat_creator | creator it bought before, curve 15%+, 3+ buys 5s | 0.6879 | 0.5806 | 7.5577 | 0.6728 | 0.608 |
| runner | on curve 40%+ not graduated, 25+ SOL in 30s, 10+ buys 5s | 0.679 | 0.4144 | 7.4596 | 0.7119 | 0.4328 |
| follow_leader | biggest buy in last 2s (0.5+ SOL) by a wallet it has followed before | 0.8453 | 0.1705 | 9.2875 | 0.7419 | 0.1884 |
| **any rule** | | **0.6141** | **0.836** | 6.7468 | 0.5864 | 0.8345 |

Buys no rule explains (held-out): **0.164**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8868 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    return h not in ('', 'ipfs.io', 'pump.mypinata.cloud', 'storage.googleapis.com')
```

Feature `hot`: 

```python
def feature(row):
    return (row.get('tape_curve_progress') or 0)>=0.15 and not row.get('coin_mayhem') and (row.get('tape_buys_5s') or 0)>=3
```

Rule `tool_hot`: 3rd-party tool, curve 15%+ (incl. graduated), 3+ buys in 5s

```python
def rule(row):
    return row.get('third_party_tool') and row.get('hot')
```

Rule `repeat_creator`: creator it bought before, curve 15%+, 3+ buys 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=1 and row.get('hot')
```

Rule `runner`: on curve 40%+ not graduated, 25+ SOL in 30s, 10+ buys 5s

```python
def rule(row):
    return row.get('hot') and not row.get('tape_on_amm') and (row.get('tape_curve_progress') or 0)>=0.4 and (row.get('tape_sol_in_30s') or 0)>=25 and (row.get('tape_buys_5s') or 0)>=10
```

Rule `follow_leader`: biggest buy in last 2s (0.5+ SOL) by a wallet it has followed before

```python
def rule(row):
    return (row.get('lead_big_wallet_followed') or 0)>=1 and (row.get('lead_big_sol') or 0)>=0.5 and not row.get('coin_mayhem')
```

