# Playbook: buek

Made by: agent. 10 turns, $0.47.

## What the agent found

### In one sentence
Wallet buek is a copy bot: almost every buy lands in the same block as a buy of 0.5 SOL or more by a wallet on its list, usually 1.5 to 5 SOL. It mostly buys tweet-linked coins from third-party launch tools that already have heavy buying, and never mayhem-mode coins.

### The coins it buys
- **Not mayhem mode:** 99.8% of its buys vs 72% of skipped coins. Mayhem coins are almost never bought (0.1%).
- **Twitter link to a specific tweet:** 84% of buys vs 40% of skipped coins. Only 7% of buys have no Twitter link, vs 44% of skipped coins. The tweet is usually fresh: in about 24% of buys it is under 4 seconds older than the coin. Of those tweet buys, 59% are from a tweet author it had already bought from before, vs 33% of skipped coins.
- **Launch tool:** J7 Tracker made 49% of buys vs 17% of skipped coins. pump.fun's own site made only 21% vs 63%. Uxento (8% vs 5%) and smaller tools such as rapidlaunch, sdfgsdfsdf and extraction.live are also over-represented.
- **Priced in a token other than SOL:** 46% of buys vs 15% of skipped coins (for example pumpCm… 8.7% vs 2.8%, SPCX… 4.7% vs 1.0%). USDC-priced coins are the exception: it avoids them (0.4% vs 1.9%).
- **Heavy launch:**
  - Creator's own buy at launch of 2.9 SOL or more: 68% of buys vs 21% of skipped coins.
  - 9.8 SOL or more in the first 5 seconds: 77% vs 20%.
  - 5 or more buys in the first second: 50% vs 17%.
  - At least one sniper: 87% vs 38%.
- **Creator:**
  - Earlier coins that filled their curve: 73% of buys vs 40% of skipped coins. Creators with 15 or more filled coins: 39% vs 11%.
  - It had already bought this creator's coins before: 63% vs 16%. Many buys come from serial launchers with 381 or more earlier coins: 49% vs 24%.
- **Names:** these are news and tweet names ("Corporal Jackie", "Habanero", "SpaceCoin", "Yaku The Tapir"). It often buys one of 2 to 5 same-name copies launched within minutes of each other. A ticker repeated 1 to 13 times in 6 hours: 58% of buys vs 43% of skipped coins. Vamp signals barely differ (vamp_rising_similar above 0: 30% vs 28%).

### Who it copies
It copytrades on almost every buy:
- **How close:** 99.9% of buys land within 4 blocks of another wallet's buy. 86.6% are in the same block (vs 22% of skipped coins within that window) and 12.9% in the next block.
- **Size of the buy it follows:**
  - The biggest buy in the 2 seconds before is 0.5 SOL or more in 98% of its buys, vs 6% of skipped coins.
  - That buy is 2 SOL or more in 63% of buys vs 1.5% of skipped coins.
- **Places behind:** inside the block it usually sits 1 to 230 places behind the leader.

It follows a list, not every big buy. Its follow rate across all big buys is 0.03%, while listed wallets get followed 3 to 11% of the time (lift 95 to 373×). Its follow rate does rise with size (0.5–1 SOL: lift 0.5; 5+ SOL: lift 2.3), but that effect is tiny next to the list effect. About 2,700 wallets were followed at least once; the top ones are:

| Wallet | Known as | Times followed | Follow rate |
|---|---|---|---|
| CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o | cented | 352 | 4.0% |
| 5hAgYC8TJCcEZV7LTXAzkTrm7YL29YXyQQJPCNrG84zM | – | 242 | 8.3% |
| ardinRsN1mNYVeoJWTBsWeYeXvuR9UUDGMsCDKpb6AT | truno | 236 | 4.7% |
| 4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9 | decu | 206 | 4.1% |
| Bi4rd5FH5bYEN8scZ7wevxNZyNmKHdaBcvewdPFxYdLt | – | 160 | 6.2% |
| GrCixK6bKooXwyFpP2V4p9QLrVsr9PAq2KYhASTZyVdt | – | 130 | 11.4% |
| JEBy7Vu… | – | 131 | 7.8% |
| 4yo9CUu… | – | 136 | 7.4% |

Other followed wallets include 9qz7 and fhbh_copybot. When the last buyer is a wallet it has followed 5 or more times, it buys 92–96% of the time. Big buys on coins still on the curve and priced in another token are followed 10× more than average. Big buys on coins already trading on PumpSwap are almost never followed (lift 0.03 to 0.09).

### When it buys
- **Right after the leader:** last trade 0 seconds ago in 97% of buys.
- **Buying in the last 5 seconds:**
  - 3.5 SOL or more came in over the last 5 seconds: 89% of buys vs 7% of skipped coins.
  - 7 or more buys in the last 5 seconds: 62% vs 9%.
- **Already moving:** market cap above 42.6 SOL in 91% of buys vs 18%, and curve progress above 17% in 95% vs 18%. The coin is up more than 32% from its first price in 87% of buys.
- **Age:** usually very young; 53% of buys are on coins under 13 seconds old, vs 23% of skipped coins. But 25% are on coins older than 52 seconds; what matters is the timing of the leader's buy, not age.

### What it avoids
- **Mayhem-mode coins:** 0.1% bought.
- **Coins from pump.fun's own site with no socials:** only 3.2% of pump.fun-site coins are bought, and 1.6% of coins with no Twitter link.
- **Quiet coins:** no buys in the last 5 seconds means 0.01% bought; a last trade 17 or more seconds ago means none bought.
- **Low curve:** progress under 2.5% means almost nothing bought.
- **USDC-priced coins.**
- **Coins already on PumpSwap**, unless a listed wallet buys them.

### Traits that don't matter
Name and ticker length, telegram link, cashback option, meta wave size (meta_similar_1h) and vamp flags make little or no difference.

### The playbook
Combined: precision 93.6%, recall 95.1%. 4.9% of buys are explained by no rule.

| # | Rule | Precision | Recall |
|---|---|---|---|
| 1 | **Follow the list.** The biggest buy in the last 2 seconds (within 1 block) or the last buy (within 2 blocks) comes from a wallet it has followed 5 or more times. | 99.1% | 84.7% |
| 2 | **Any whale buy.** Any buy of 2+ SOL in the same or previous block, on a coin that isn't mayhem mode. | 96.2% | 50.1% |
| 3 | **Tweet coin plus a 1-SOL buy.** The coin links a tweet and someone buys 1+ SOL in the same or previous block; not mayhem. | 94.0% | 66.8% |
| 4 | **Third-party tool or token-priced coin plus a 0.5-SOL buy in the same block.** Launched with J7, Uxento or another third-party tool, or priced in a token other than SOL; not mayhem. | 96.4% | 56.3% |

### Left unexplained and caveats
- **Bot-only timing:** every rule depends on buys in the same or the previous block, which only a copy bot sees in time. A person can't follow these rules live.
- **Training-time counts:** rule 1 uses follow counts built from training time only. Wallets the bot adds to its list later will look like strangers, so rules 2–4 are there to cover them.
- **"Followed" may include the buy itself:** the count probably includes the very buy being scored. The threshold of 5 limits that leakage, but rule 1's 99% precision is likely a bit inflated.
- **Last 5% of buys:** these are mostly next-block follows of 0.5–2 SOL buys by wallets not on the list.
- **Profile vs following:** the profile traits (tweet link, J7 Tracker, priced in another token, creators whose coins filled their curve) probably describe what its leaders buy rather than a filter the bot applies itself. Even so, they still raise precision among coins that had a big buy just before.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| follow_list | biggest recent buy or last buy by a wallet it has followed 5+ times, within 2 blocks | 0.9967 | 0.8171 | 10.9306 | 0.9907 | 0.8472 |
| any_big_2sol | any buy >=2 SOL in same/previous block, not mayhem | 0.9637 | 0.4385 | 10.5689 | 0.9618 | 0.5014 |
| tweet_1sol | tweet-linked coin, 1+ SOL buy in same/previous block, not mayhem | 0.9476 | 0.6457 | 10.392 | 0.9402 | 0.6682 |
| tool_token_halfsol | third-party tool or non-SOL quote, 0.5+ SOL buy same block, not mayhem | 0.9643 | 0.5911 | 10.575 | 0.9635 | 0.5631 |
| **any rule** | | **0.9433** | **0.9471** | 10.3449 | 0.936 | 0.9513 |

Buys no rule explains (held-out): **0.0529**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Feature `tool_group`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    if h=='ipfs.io': return 'pumpfun'
    if 'j7tracker' in h: return 'j7'
    if 'uxento' in h: return 'uxento'
    if h=='': return 'none'
    return 'other_tool'
```

Feature `lead_close_big`: 

```python
def feature(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return s is not None and s>=0.5 and b is not None and b<=1
```

Rule `follow_list`: biggest recent buy or last buy by a wallet it has followed 5+ times, within 2 blocks

```python
def rule(row):
    f=row.get('lead_big_wallet_followed') or 0; b=row.get('lead_big_slots_before')
    g=row.get('lead_prev_wallet_followed') or 0; p=row.get('lead_prev_slots_before')
    return (f>=5 and b is not None and b<=1) or (g>=5 and p is not None and p<=2)
```

Rule `any_big_2sol`: any buy >=2 SOL in same/previous block, not mayhem

```python
def rule(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return s is not None and s>=2 and b is not None and b<=1 and not row.get('coin_mayhem')
```

Rule `tweet_1sol`: tweet-linked coin, 1+ SOL buy in same/previous block, not mayhem

```python
def rule(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return row.get('info_twitter_kind')=='tweet' and s is not None and s>=1 and b is not None and b<=1 and not row.get('coin_mayhem')
```

Rule `tool_token_halfsol`: third-party tool or non-SOL quote, 0.5+ SOL buy same block, not mayhem

```python
def rule(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    prof = row.get('tool_group') in ('j7','uxento','other_tool') or (row.get('coin_quote') or 'SOL')!='SOL'
    return prof and s is not None and s>=0.5 and b==0 and not row.get('coin_mayhem')
```

