# Playbook: buek

Made by: agent. 10 turns, $0.46.

## What the agent found

### In one sentence
Wallet buek is a copy bot: almost every buy (99%) lands in the same block as another wallet's buy, or the next one, usually right behind a buy of 0.5 SOL or more. It follows a long list of wallets it copies again and again (cented, truno, decu and a few hundred unnamed ones). As a result it ends up in non‑mayhem coins with a tweet link, launched with third‑party tools and already moving.

### The coins it buys
Most of this profile probably comes from what its leaders buy rather than from the wallet's own choice.
- **Not mayhem mode:** 99.8% of its buys vs 72% of skipped coins. It almost never buys a mayhem coin (0.1% of mayhem rows were bought).
- **Twitter link to a specific tweet:** 84% of buys vs 40% of skipped. Only 7% of buys have no Twitter link, vs 44% of skipped. Profile links are 8% vs 16%, and community links are rare (0.6% vs 0.3%).
- **Third‑party launch tool:** J7 Tracker (metadata.j7tracker.io) 49% of buys vs 17% of skipped, and uxento 8% vs 5%. Smaller tools (rapidlaunch, sdfgsdfsdf.uk, extraction.live) each buy at 23–28%. Pump.fun's own site (ipfs.io) is only 21% of buys vs 63% of skipped.
- **Large dev buy:** a dev buy of 2.9 SOL or more is 68% of buys vs 21% of skipped. Under 0.57 SOL is 9% vs 54%.
- **Snipers in the launch block:** at least one sniper in 87% of buys vs 38% of skipped. A heavy first second (7.5 SOL or more) is 71% vs 20%.
- **Creator with a track record:** 381 or more earlier coins in 49% of buys vs 24% of skipped. Creators with 15 or more earlier coins that filled their curve make up 39% of buys vs 11% of skipped.
- **Priced in another token:** 46% of buys are priced in a token other than SOL (pump token 8.7%, SPCX 4.7%, plus many others) vs 15% of skipped. The leaders tool agrees: big buys on curves priced in another token are followed about 10× as often as average.
- **Known wallet already in:** 39% of buys vs 3% of skipped. These are cented, fhbh_copybot, 9qz7, truno and decu.
- **Names:** no style effect. It buys names that already have a few copies (1–13 other coins with the same ticker in the last 6h: 58% vs 43%), such as "Not Financial Advice", "Aura Farming Raven", "Meme Coin" and "circlejerk". The similar‑names tool shows it is often buying a copy that launched right after an original took off. The `vamp_rising_similar` column is flat, though (34% vs 31%), so it isn't chasing copies on purpose.

### Who it copies
It clearly copytrades, entirely at bot speed:
- **How close behind:** 86.5% of buys are in the same block as the previous buy, and 12.9% one block later. Only about 0.6% come later than that.
- **Places in the block:** it lands a median of about 30–80 places behind, with a long tail to over 1,000.
- **Size of the buy it follows:** the biggest buy in the 2 s before was 2 SOL or more for 63% of buys and 0.5–2 SOL for 35%. That is 98% of buys behind a 0.5+ SOL buy, vs 5.6% of skipped coins.
- **Repeat leaders:** 74% of buys come right after a wallet it had already followed 5 or more times (only 0.5% of skipped coins have this).

It follows a list, not any big buy. Big buys in general are followed 0.03% of the time, though the rate does rise with size (lift 0.5 for 0.5–1 SOL up to 2.3 for 5+ SOL). Its top leaders are followed 3–11% of the time, 95–370× the average:

| Wallet | Name | Times followed | Follow rate |
|---|---|---|---|
| CyaE1Vxv… | cented | 352 | 4.0% |
| 5hAgYC8T… | | 242 | 8.3% |
| ardinRsN… | truno | 236 | 4.7% |
| 4vw54Bm… | decu | 206 | 4.1% |
| Bi4rd5FH… | | 160 | 6.2% |
| BCagckXe… | | 145 | 2.9% |
| FLyBjfWG… | | 140 | 5.3% |
| GrCixK6b… | | 130 | 11.4% |
| 8MaVa9kd… / PUMPRLSw… / HodLXSGK… / TWiNYzgn… | | 103–109 each | about 7.8% |

The list is long: it followed 2,701 different wallets at least once.

### When it buys
- **The moment:** within 0–1 block of a 0.5+ SOL buy. In 97% of buys the last trade was 0 s ago, and in 89% at least 3.5 SOL came in over the last 5 s (vs 7% of skipped).
- **Curve progress:** 95% of buys are at 17% curve progress or more, vs 18% of skipped. It never buys below 0.2%.
- **Market cap and holders:** market cap is 42.6 SOL or more in 91% of buys vs 18%, and 78% of buys have 7 or more holders.
- **Age:** 53% of buys are on coins under 13 s old (vs 23% of skipped). Another 25% are on coins over 52 s old: it buys whenever a leader buys, not only right after launch.

### What it avoids
- Mayhem coins.
- Pump.fun‑site launches with no Twitter link.
- Tiny dev buys (under 0.09 SOL: 4% of buys vs 27% of skipped).
- Launches with no snipers.
- Quiet coins (nothing traded in the last 5 s: 0.05% of buys vs 61% of skipped).
- Coins priced in USDC (0.4% vs 1.9%).
- Already‑graduated PumpSwap pairs: it follows big buys there at about 0.1× the average rate (lift 0.09 when priced in SOL, 0.03 in another token).

### Traits that don't matter
Name and ticker length, telegram link, metas (`meta_similar_*` only slightly higher), vamps, creator launches in the last 24h, and its own recent habits (time since its last buy is flat).

### The playbook
1. **Same‑block copy:** 1+ SOL bought in the same block just ahead of it, coin not mayhem, and either a tweet link or a third‑party launch tool. Precision 95%, recall 74%. *Uses same‑block signals, so only a bot could act on it.*
2. **Next‑block big buy:** a buy of 1+ SOL exactly one block earlier, not mayhem, curve at least 10% filled. Precision 78%, recall 15%.
3. **Followed wallet:** the last buy, within 4 blocks, came from a wallet it has already followed 5+ times. Precision 99%, recall 74%. *Close behind, mostly same‑block.*
4. **Known wallet in:** cented, truno, decu, 9qz7 or fhbh_copybot already bought, the coin links a tweet, 3+ SOL came in over the last 5 s, and it is not mayhem. Precision 83%, recall 32%. *This is the closest a person could get.*

All four together: precision 87%, recall 96%, 4% of buys unexplained. This playbook has been submitted as final and will be scored once on the held‑out time.

### Left unexplained and caveats
- **Bot timing:** all the strong signals are same‑block or next‑block. A person can't copy this wallet in time; only the profile (tweet, J7, big dev buy, snipers, not mayhem) and rule 4 are visible to a person.
- **Rule 3 may hold up worse on held‑out time:** it uses follow counts taken from the training time, so they are partly measured on the same buys the rule is scored on. Leaders it starts following later will be missed.
- **The profile is borrowed:** these traits mostly reflect what its leaders buy, not the wallet's own taste.
- **Unexplained buys:** about 4% (around 170) of its buys, mostly next‑block follows of buys under 1 SOL.
- **Skipped coins skew older:** skipped coins tend to be older and quieter, which inflates the age, activity and curve contrasts.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| same_block_copy | 1+ SOL bought in the same block just ahead of it (bot-only signal), coin not mayhem, and either a tweet link or a third-party launch tool | 0.9592 | 0.7518 | 10.5189 | 0.9495 | 0.7354 |
| next_block_big | a buy of 1+ SOL exactly one block before, not mayhem, curve at least 10% filled | 0.7622 | 0.1209 | 8.3589 | 0.7814 | 0.1476 |
| followed_wallet | last buy within 4 blocks came from a wallet it has followed 5+ times before | 0.9946 | 0.741 | 10.9072 | 0.9882 | 0.7445 |
| known_wallet_in | a known wallet (cented, truno, decu, 9qz7, fhbh_copybot) already in, tweet link, 3+ SOL in last 5s, not mayhem | 0.8595 | 0.2637 | 9.4258 | 0.8259 | 0.3232 |
| **any rule** | | **0.9012** | **0.9464** | 9.8834 | 0.8728 | 0.9599 |

Buys no rule explains (held-out): **0.0536**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9976 of the time.

## Exact rules

Feature `leader_wallet`: wallet of biggest buy in 2s before (or prev buy)

```python
def feature(row):
    w = row.get('lead_big_wallet') or row.get('lead_prev_wallet')
    return w
```

Feature `big_buy_0_1`: 

```python
def feature(row):
    s = row.get('lead_big_sol'); b = row.get('lead_big_slots_before')
    return s is not None and b is not None and s >= 0.5 and b <= 1
```

Feature `followed_leader`: 

```python
def feature(row):
    a = row.get('lead_big_wallet_followed') or 0
    b = row.get('lead_prev_wallet_followed') or 0
    return max(a, b)
```

Feature `tool_group`: 

```python
def feature(row):
    h = row.get('coin_launch_host') or ''
    if h == 'ipfs.io': return 'pumpfun'
    if 'j7tracker' in h: return 'j7'
    if 'uxento' in h: return 'uxento'
    if h == '': return 'empty'
    return 'other_tool'
```

Feature `prev_slots_cat`: 

```python
def feature(row):
    b=row.get('lead_prev_slots_before')
    if b is None: return 'none'
    if b<=3: return str(int(b))
    return '4+'
```

Rule `same_block_copy`: 1+ SOL bought in the same block just ahead of it (bot-only signal), coin not mayhem, and either a tweet link or a third-party launch tool

```python
def rule(row):
    return (row.get('lead_same_block_sol') or 0)>=1 and not row.get('coin_mayhem') and (row.get('info_twitter_kind')=='tweet' or row.get('coin_launch_host')!='ipfs.io')
```

Rule `next_block_big`: a buy of 1+ SOL exactly one block before, not mayhem, curve at least 10% filled

```python
def rule(row):
    s=row.get('lead_big_sol'); b=row.get('lead_big_slots_before')
    return s is not None and b==1 and s>=1 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0)>=0.1
```

Rule `followed_wallet`: last buy within 4 blocks came from a wallet it has followed 5+ times before

```python
def rule(row):
    b=row.get('lead_prev_slots_before')
    return b is not None and b<=4 and (row.get('lead_prev_wallet_followed') or 0)>=5
```

Rule `known_wallet_in`: a known wallet (cented, truno, decu, 9qz7, fhbh_copybot) already in, tweet link, 3+ SOL in last 5s, not mayhem

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and row.get('info_twitter_kind')=='tweet' and (row.get('tape_sol_in_5s') or 0)>=3 and not row.get('coin_mayhem')
```

