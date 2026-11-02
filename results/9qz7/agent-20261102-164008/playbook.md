# Playbook: 9qz7

Made by: agent. 11 turns, $0.55.

## What the agent found

### In one sentence
Wallet 9qz7 is a copy bot: it buys a new coin in the same block as a big buy, or the block after. The buy it follows is often the creator's own launch buy, or comes from one of a long list of wallets it keeps following. The coins are usually made with a third-party launch tool (J7 Tracker, Uxento), linked to a tweet, and never in mayhem mode.

### The coins it buys
- **Not mayhem mode:** 99.8% of its buys vs 66% of skipped coins (mayhem coins: 0.16% vs 34%). It almost never buys a mayhem coin.
- **Bought in the launch second:** 64% of its buys are at coin age 0, and 75% within 8 s, vs 21% of skipped coins within 8 s.
- **Launch tool:**
  - j7tracker: 40% vs 17%
  - uxento: 14% vs 4%
  - rapidlaunch and extraction.live are also over-represented
  - pump.fun's own site (ipfs.io): only 29% vs 64%
  - Any third-party tool: 66% vs 30%.
- **Twitter link to a specific tweet:** 77% vs 39%. No Twitter link: 9% vs 47%. The tweet is fresh: in 29% of buys it is under 7 s old when the coin is created, vs 9% of skipped coins.
- **Big creator buy at launch:** a dev buy of 2+ SOL in 61% vs 21%. In 53% of its buys, the biggest buy in the 2 s before was the creator's own.
- **Creators it already knows:** it had bought this creator's coins before in 60% vs 15%. The creator's earlier coins completed their curve 15+ times in 31% vs 14%.
- **Launch snipers:** 1+ sniper in the launch block in 75% vs 34%.
- **Priced in another token:** 25% vs 16%. It favours coins priced in pump-style tokens and avoids those priced in USDC (0.2% vs 2%).

### Who it copies
It copytrades in at least 81% of its buys.
- **Where it lands:** in 81% of its buys another buy sits ahead of it in the same block, and in 99.9% the last buy was 3 blocks or fewer before. On average it lands about 150 places behind the leader in that block.
- **Size of the buy it follows:** 0.5+ SOL in 89% of buys vs 18% of skipped coins. For the biggest buy in the 2 s before, 1.6+ SOL in 66% vs 1.6%.
- **Who:** it follows a long list of wallets, not just "any big buy".
  - Big buys in general get followed only 0.3% of the time. The rate rises only a little with size: 0.16% for 0.5–1 SOL, 0.62% for 5+ SOL.
  - In 73% of its buys, the biggest buy just ahead came from a wallet it had followed before, vs 0.5% of skipped coins.
  - It followed 2,468 different wallets at least once.

Top leaders (training data):

| Wallet | Known as | Times followed | Follow rate |
|---|---|---|---|
| 62qEWURT… | – | 42 | 44% |
| 6ejT3iUN… | – | 48 | 41% |
| 9gnJFS3L… | – | 37 | 37% |
| HrDLkiLC… | – | 49 | 24% |
| 2MJQCrvZ… | – | 55 | 24% |
| CgaA9a1J… | – | 42 | 16% |
| 4vw54BmA… | decu | 54 | 15% |
| 3h65MmPZ… | – | 57 | 14% |
| ardinRsN… | truno | 38 | 13% |
| VJSDW6S7… | – | 64 | 12% |
| CyaE1Vxv… | cented | 47 | 8% |
| Fhbh1DTU… | fhbh_copybot | 41 | 3% |

Many of the "leaders" are creators: it snipes the launch-block buys of devs it has bought from before.

### When it buys
- **Right behind a trade:** in 96% of its buys the last trade on the coin happened 0 s before, vs 19% of skipped coins.
- **Coin age:** usually 0–8 s. About 16% of its buys are on older coins (30 s to 17 min), and only when a big buy has just landed.
- **Market cap and curve:** market cap above 38 SOL in 62% vs 21%; curve progress above 0.13 in 74% vs 20%.
- **Money already in:** over 6 SOL in the first 5 s in 57% vs 22%.

These timing traits mostly come from the copied buy itself.

### What it avoids
- Mayhem-mode coins
- Coins with no Twitter link
- Plain pump.fun-site launches with small dev buys (under 0.5 SOL)
- Coins priced in USDC
- Quiet coins with no buy in the last 5 s: 0.03% of its buys vs 53% of skipped coins

### Traits that don't matter
Little or no difference:
- Name and ticker length and style; no theme stood out in the similar-launch names
- Metas and same-ticker trends: slightly against crowded metas, 15% vs 23%
- Vamps: slightly against copies of coins already taking off, 5% vs 10%
- Telegram, website, description
- Cashback and create kind
- Creator launch counts

### The playbook
Precision and recall on the training part:

1. **Dev snipe:** the coin is 2 s old or less, and the creator's own buy of 1+ SOL landed in the same block or the one before. Not a mayhem coin. Precision 99.5%, recall 42%.
2. **Copy list:** the biggest buy in the last 2 s, in the same or previous block, came from a wallet it has already followed 2+ times. Precision 99.0%, recall 63%.
3. **Big buy on a social coin:** a 2+ SOL buy in the same or previous block, on a non-mayhem coin launched with a third-party tool or a tweet link. Precision 97.8%, recall 52%.
4. **Half-SOL in the same block:** the buy right ahead of it in the same block is 0.5+ SOL, on a non-mayhem coin with a tweet link or a third-party tool. Precision 95.7%, recall 61%.

All four together: **precision 95.5%, recall 86%** (lift about 10×). The final playbook was submitted.

### Left unexplained and caveats
- **Bot-only signals:** every rule depends on same-block or next-block buys, which only a bot can see in time. Without them, the profile alone (third-party tool, tweet, dev buy of 2+ SOL, age 10 s or less) reached only 17% precision and 8% recall.
- **Uncovered buys:** 14% of buys aren't covered. These mostly follow smaller buys (0.07–0.5 SOL) or wallets it hadn't followed before.
- **Copy-list risk:** the follow counts behind rule 2 come from the training period. Rule 2 will weaken if its leader list changes.
- **Skipped sample:** skipped coins are older on average, and they were sampled at the moment it bought, so a recent trade is partly built into what gets bought. The size and wallet rules are what actually tell its buys apart.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| dev_snipe | Launch-second snipe: coin <=2s old, the biggest buy in the last 2s is the creator's own launch buy of 1+ SOL, landed same/next block; not a mayhem coin | 0.9898 | 0.3911 | 10.482 | 0.9954 | 0.4196 |
| copy_list | The biggest buy in the last 2s came from a wallet it has already followed 2+ times, landed same/next block | 0.9836 | 0.6465 | 10.4168 | 0.9904 | 0.6345 |
| big_buy_social | A 2+ SOL buy in the same/next block on a non-mayhem coin launched with a third-party tool or a tweet link | 0.949 | 0.5 | 10.0497 | 0.9779 | 0.5159 |
| same_block_half_sol | The buy right ahead of it in the same block is 0.5+ SOL, on a non-mayhem coin with a tweet link or a third-party launch tool | 0.9343 | 0.6304 | 9.8939 | 0.9566 | 0.6147 |
| **any rule** | | **0.9266** | **0.8656** | 9.8129 | 0.9554 | 0.8616 |

Buys no rule explains (held-out): **0.1344**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Feature `lead_is_creator`: biggest buy in 2s before was by the coin's creator

```python
def feature(row):
    w=row.get('lead_big_wallet')
    if not w: return None
    return w==row.get('coin_creator')
```

Feature `prev_is_creator`: last buy before the moment was by the creator

```python
def feature(row):
    w=row.get('lead_prev_wallet')
    if not w: return None
    return w==row.get('coin_creator')
```

Feature `third_party_tool`: launched via a third-party launch tool

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','','pump.mypinata.cloud')
```

Rule `dev_snipe`: Launch-second snipe: coin <=2s old, the biggest buy in the last 2s is the creator's own launch buy of 1+ SOL, landed same/next block; not a mayhem coin

```python
def rule(row):
    s=row.get('lead_big_slots_before')
    return row.get('lead_is_creator') is True and (row.get('lead_big_sol') or 0)>=1 and s is not None and s<=1 and (row.get('coin_age_s') or 0)<=2 and not row.get('coin_mayhem')
```

Rule `copy_list`: The biggest buy in the last 2s came from a wallet it has already followed 2+ times, landed same/next block

```python
def rule(row):
    s=row.get('lead_big_slots_before')
    return (row.get('lead_big_wallet_followed') or 0)>=2 and s is not None and s<=1
```

Rule `big_buy_social`: A 2+ SOL buy in the same/next block on a non-mayhem coin launched with a third-party tool or a tweet link

```python
def rule(row):
    s=row.get('lead_big_slots_before')
    return (row.get('lead_big_sol') or 0)>=2 and s is not None and s<=1 and not row.get('coin_mayhem') and (row.get('third_party_tool') or row.get('info_twitter_kind')=='tweet')
```

Rule `same_block_half_sol`: The buy right ahead of it in the same block is 0.5+ SOL, on a non-mayhem coin with a tweet link or a third-party launch tool

```python
def rule(row):
    return (row.get('lead_same_block_buys') or 0)>=1 and (row.get('lead_prev_sol') or 0)>=0.5 and not row.get('coin_mayhem') and (row.get('third_party_tool') or row.get('info_twitter_kind')=='tweet')
```

