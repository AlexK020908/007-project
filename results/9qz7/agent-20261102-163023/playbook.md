# Playbook: 9qz7

Made by: agent. 12 turns, $0.62.

## What the agent found

### In one sentence
9qz7 is a same-block bot. About two-thirds of its buys are snipes in a coin's launch block, right behind the creator's own buy. The rest land in the same or next block as a 1+ SOL buy on a young, tweet-linked, non-mayhem coin. Its profile leans hard toward third-party launch tools (J7 Tracker, Uxento), tweet links and creators with big dev buys.

### The coins it buys
- **No mayhem mode:** 0.2% of its buys vs 33.8% of skipped coins. In practice it never buys mayhem coins.
- **Twitter link to a specific tweet:** 77% vs 39%. No Twitter link at all: 9% vs 47%.
- **Launch tool:** J7 Tracker 40% vs 17%, Uxento 14% vs 4%, and RapidLaunch and extraction.live are also over-represented. pump.fun's own site (ipfs.io): 29% vs 64%.
- **Big creator buy at launch:** dev buy of 2+ SOL in 61% vs 21%. Dev buy under 0.5 SOL in 15% vs 54%.
- **Launch snipers present:** at least one sniper in 75% vs 34%.
- **Heavy early money:** 6+ SOL in the first 5 seconds in 57% vs 22%. Under 1 SOL in 11% vs 54%.
- **Creators it already knows:** it had bought this creator's coins before in 60% vs 15%. It had bought coins off the same tweet author before in 42% vs 16%. Creator had 15+ earlier coins that filled their curve: 31% vs 14%.
- **What it's priced in:** mostly SOL. It slightly favours some non-SOL quote tokens (the pumpCm… token: 6.3% vs 2.8%) and avoids USDC (0.2% vs 2.0%).
- **Known wallets already in:** at least one in 10% vs 1%.

### Who it copies
- **It always buys right behind someone:** 99.9% of buys come within 3 blocks of the previous buy, and 97% within 1 block of the biggest buy in the 2 seconds before (76% same block, 21% next block). On average that biggest buy is about 100–200 places ahead in the block.
- **The buy it follows is big:** 89% of its buys follow a buy of 0.5+ SOL, vs 18% of skipped coins.
- **These signals are same-block and bot-only.** A person couldn't see them in time.
- **Launch snipes follow the creator:** in 78% of the launch snipes, the buy it follows is the creator's own dev buy.
- **Later buys follow repeat wallets:** for buys on older coins, the wallet ahead is one it had followed before in 85% of cases (in 73% of all buys).
- **It doesn't react to every big buy.** Across all wallets it follows only 0.3% of 0.5+ SOL buys. That rate rises only mildly with size: 0.16% for 0.5–1 SOL buys, 0.62% for 5+ SOL. It almost never follows buys on PumpSwap (0.01%).
- **Instead it follows a long list of repeat wallets.** It followed 2,468 wallets at least once, but a core set gets 20–140× the base rate. Several of these are serial creators.

Most-followed wallets:

| Wallet | Name | Big buys | Times followed | Follow rate |
|---|---|---|---|---|
| 62qEWU… | | 95 | 42 | 44% |
| 6ejT3i… | | 116 | 48 | 41% |
| 9gnJFS… | | 99 | 37 | 37% |
| HrDLki… | | 204 | 49 | 24% |
| 2MJQCr… | | 231 | 55 | 24% |
| 4vw54B… | decu | 356 | 54 | 15% |
| 3h65Mm… | | 419 | 57 | 14% |
| ardinR… | truno | 298 | 38 | 13% |
| CyaE1V… | cented | 622 | 47 | 8% |
| VJSDW6… | | 537 | 64 | 12% |

### When it buys
- **At launch (67% of buys):** in the launch block or the next one (age ≤ 1 slot), right after the creator's buy.
- **Later on (33% of buys):** mostly within about 2 minutes of launch, in the same or next block as a 1+ SOL buy, once heavy buying is already under way:
  - market cap 37+ SOL in 91% of these buys vs 23% of skipped coins
  - curve 11%+ filled in 98% vs 22%
  - 1.4+ SOL bought in the last 5 seconds in 97% vs 14%
- **It never buys a quiet coin:** the last trade was 0 seconds before in 96% of buys vs 19% of skipped coins.

### What it avoids
- Mayhem-mode coins.
- Coins with no Twitter link, and plain pump.fun-site launches with a small dev buy.
- Coins priced in USDC.
- Coins already on PumpSwap: 0.3% of buys vs 3.2% among coins that also had a buy in the last block.
- Coins that are quiet or falling: price down since the first trade in 0.6% of buys vs 28% of skipped coins.

### Traits that don't matter
Name and ticker length or style, metas and same-ticker trends, vamps (it slightly prefers originals: 71% have no taken-off look-alike vs 63%), telegram, website, description, waiting bots, and the wallet's own buying pace.

### The playbook
Overall on the training part: 96.0% precision, 92.2% recall, 7.8% of buys unexplained.

1. **Launch snipe.** Coin is at most 1 slot old and not mayhem, and it has a Twitter link, a third-party launch tool, or a dev buy of 1+ SOL. Precision 99.3%, recall 63.6%.
2. **Repeat leader.** On an older non-mayhem coin, a wallet it has followed 2+ times before made the biggest buy in the same or previous block. Precision 98.0%, recall 24.0%. Depends on same-block data and on follow counts from training time.
3. **Big buy on a tweet coin.** On an older, tweet-linked, non-mayhem coin with market cap 35+ SOL, a buy of 1+ SOL landed in the same or previous block. Precision 87.5%, recall 22.4%. Same-block.
4. **Known wallet.** The biggest buy in the same or previous block came from a known wallet (cented, truno, decu, fhbh_copybot). Precision 97.2%, recall 3.4%.

### Left unexplained and caveats
- **Rule 1 looks better than it is.** Skipped coins are almost never in their launch block (only 29 of about 29,500 skipped rows are), so its 99% precision mostly reflects how the sample was built. Against base rates the snipe profile is real, but it is not proven against other launches in the same block.
- **Rules 1–3 are bot signals.** They rely on same-block timing that a person couldn't act on.
- **Rule 2 may age.** Its follow counts come from training time only, so it weakens if the wallet's list of leaders changes.
- **Some "leaders" are really creators.** Several top followed wallets are serial creators whose launches it snipes, so "copying" and "sniping favourite creators" overlap.
- **Unexplained buys:** about 8%, mainly launch snipes of plain pump.fun coins with small dev buys and no links, and follows of buys under 1 SOL.

## How the playbook scores on held-out time

Scored on 7879 rows (744 buys) from held-out hours the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| launch_snipe_profile | bought in launch block/next slot, non-mayhem, and coin has Twitter link or third-party tool or dev buy>=1 SOL | 0.9847 | 0.6075 | 10.4285 | 0.9934 | 0.6355 |
| follow_repeat_leader | older coin, buy in same/next block behind a wallet followed 2+ times before, non-mayhem | 0.9762 | 0.2755 | 10.3379 | 0.9801 | 0.2395 |
| follow_1sol_tweet | older tweet-linked coin, >=1 SOL buy in same/next block, mcap>=35 SOL, non-mayhem | 0.8402 | 0.2473 | 8.8976 | 0.8747 | 0.2239 |
| known_wallet_2s | a known wallet (cented, truno, decu...) made the biggest buy within 1 slot | 1.0 | 0.0565 | 10.5901 | 0.9722 | 0.034 |
| **any rule** | | **0.9399** | **0.9247** | 9.9535 | 0.9595 | 0.9219 |

Buys no rule explains (held-out): **0.0753**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9996, picks the bought coin 0.9946 of the time.

## Exact rules

Feature `lead_is_creator`: 

```python
def feature(row):
    w = row.get('lead_big_wallet'); c = row.get('coin_creator')
    if not w: return None
    return w == c
```

Feature `prev_is_creator`: 

```python
def feature(row):
    w = row.get('lead_prev_wallet'); c = row.get('coin_creator')
    if not w: return None
    return w == c
```

Feature `age_le1`: 

```python
def feature(row):
    a = row.get('coin_age_slots')
    return a is not None and a <= 1
```

Rule `launch_snipe_profile`: bought in launch block/next slot, non-mayhem, and coin has Twitter link or third-party tool or dev buy>=1 SOL

```python
def rule(row):
    a=row.get('coin_age_slots')
    if a is None or a>1 or row.get('coin_mayhem'): return False
    tw=row.get('info_twitter_kind') in ('tweet','profile','community')
    tool=row.get('coin_launch_host') not in ('ipfs.io',None)
    return tw or tool or (row.get('launch_dev_buy_sol') or 0)>=1
```

Rule `follow_repeat_leader`: older coin, buy in same/next block behind a wallet followed 2+ times before, non-mayhem

```python
def rule(row):
    a=row.get('coin_age_slots') or 0
    s=row.get('lead_big_slots_before')
    return a>1 and s is not None and s<=1 and (row.get('lead_big_wallet_followed') or 0)>=2 and not row.get('coin_mayhem')
```

Rule `follow_1sol_tweet`: older tweet-linked coin, >=1 SOL buy in same/next block, mcap>=35 SOL, non-mayhem

```python
def rule(row):
    a=row.get('coin_age_slots') or 0
    s=row.get('lead_big_slots_before')
    return a>1 and s is not None and s<=1 and (row.get('lead_big_sol') or 0)>=1 and not row.get('coin_mayhem') and row.get('info_twitter_kind')=='tweet' and (row.get('tape_mcap_sol') or 0)>=35
```

Rule `known_wallet_2s`: a known wallet (cented, truno, decu...) made the biggest buy within 1 slot

```python
def rule(row):
    s=row.get('lead_big_slots_before')
    return s is not None and s<=1 and bool(row.get('lead_big_known'))
```

