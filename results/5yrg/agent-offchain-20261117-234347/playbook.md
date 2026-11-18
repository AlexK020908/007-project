# Playbook: 5yrg

Made by: agent, without offchain columns. 26 turns, $1.18.

## What the agent found

### In one sentence
Wallet 5yrg doesn't buy fresh launches and doesn't copy anyone: it buys pump.fun coins that have already worked, meaning they're at least 5 minutes old, have 25+ holders, a market cap that was already 40+ SOL 30 seconds earlier, and heavy two-way trading right now.

### The coins it buys
- **Never mayhem mode:** 0% of its buys vs 22% of skipped coins.
- **Many holders:** 25+ holders in 84% of buys vs 24% of skipped (43+ holders: 78% vs 20%). The median buy has 145 holders; the median skipped coin has 4.
- **Already pumped:** price at least 1.2× above its first trade in 69% vs 21%. Curve past 56% full in 64% vs 21%. Market cap 30 seconds earlier at 40+ SOL in 87% vs 30%.
- **Already on PumpSwap (graduated):** 36% vs 15%.
- **Spread-out holders:** the top holder has at least 2.8% in 92% vs 51%, and the creator held under 8.6% a minute earlier in 96% vs 89%. This mostly says the coin has real holders rather than being an empty launch.
- **Proven creator:** an earlier coin by the same creator reached 5× in 68% vs 46%, and completed its curve in 58% vs 38%. It had bought this creator's coins before in 25% vs 10%.
- **Strong launch:** 3+ snipers in the launch block in 51% vs 31%. The creator's own launch buy was 1–3 SOL in 40% vs 22%. Under 0.22 SOL came in during the first second in only 4% of buys vs 27% of skipped.
- **Known wallets already in:** 27% vs 6.5%. But known buys inside the last 30 seconds are rare (2%), so this isn't a trigger.
- **Launch tool:** third-party tools lean slightly its way. metadata.j7tracker.io is 25% of buys vs 15% of skipped and meta.uxento.io 9% vs 5%; pump.fun's own ipfs.io is 49% vs 66%. As a sign it lowered validation, so this probably just comes along with busier coins.
- **Priced in another token:** mostly SOL (83% vs 88%). It avoids USDC-priced coins (0.2% vs 2.8%) and leans toward the pump token (5.3% vs 2.3%) and 7iYM…pump (2.0% vs 0.2%).
- **Names:** it buys copies that belong to a live meta, not originals that are fading. 23% of buys had 6+ similar names in the last hour vs 16% of skipped. Examples from the name search: "password reset" was bought with 7 identical copies before it, "MaggieCoin" and "AcornCoin" with 3–4 each. But it avoids obvious vamps of coins that had already taken off: 3+ such targets in 2.4% of buys vs 9.2% of skipped. Name and ticker length make no difference.

### Who it copies
There is no meaningful copytrading.
- Across about 35.9 million big buys (0.5+ SOL) by other wallets, it followed 740, a follow rate of about 0.002%.
- 967 different wallets were "followed" at least once, and the top ones only 2–16 times. For example, 2UtpXJ7Z…7ouT was followed 10 times out of 105 big buys and 7cE28kTT…vNdn 6 out of 125. None of them are named wallets.
- The rate is flat by size: 0.93× the overall rate for 0.5–1 SOL buys, 1.01× for 1–2 SOL, 0.98× for 2–5 SOL, and only 5+ SOL buys reach 2×.
- It does often land right after another buy: within 8 blocks of the previous buy in 60% of its buys vs 22% of skipped. That's because its coins trade constantly, not because it trails particular wallets.
- Same-block buys just ahead of it show up in 13% of buys vs 4% of skipped. The lead_*_followed counts are non-zero in under 5% of buys.
- A sign for a 0.5+ SOL buy in the prior 2 seconds lowered validation, so the playbook uses no same-block or leader signals.

### When it buys
- **Age:** older coins. 53% of buys are past 13 minutes old vs 22% of skipped, and only 5% are under 65 seconds (vs 27%). The median right pick is about 18 minutes old.
- **The tape is hot right now:**
  - a trade in the last second: 62% vs 25%
  - any buy in the last 5 seconds: 70% vs 26%
  - 10+ distinct buyers in the last 30 seconds: 62% vs 15%
  - 1.7+ SOL sold in the last 30 seconds: 69% vs 21%. It wants two-way flow, not just buying.
- **Price direction:** usually up over the last 30 seconds (46% vs 19%), but often bought on a dip from the high. A drawdown of 1–64% from the peak covers 78% of buys vs 47% of skipped. It almost never buys at a fresh high with no pullback (6% vs 27%).
- **Market cap:** above 69 SOL in 69% of buys vs 21% of skipped.

### What it avoids
- Mayhem-mode coins: never.
- Brand-new coins under about 1 minute old, with no holders and a flat price.
- Coins with no trades in the last 30 seconds: 13% of buys vs 43% of skipped.
- USDC-priced coins.
- Vamps of coins that have already taken off.
- Coins that are still mostly held by the creator.

### Traits that don't matter
Name and ticker length, launch kind (v1/v2), hour of day and weekday, the wallet's own recent buying pace, and the launch tool or "known wallet in" once activity is accounted for. Twitter, website, telegram and description columns aren't in this dataset, so socials couldn't be checked.

### The playbook
Eight signs, 1 point each. "Buys" and "skipped" are the share of each showing the sign.

| # | Sign | Buys | Skipped |
|---|---|---|---|
| 1 | 25+ holders and not mayhem mode | 84% | 24% |
| 2 | 1.7+ SOL sold in the last 30 s | 69% | 21% |
| 3 | Trading for 280+ s (about 5 min) | 80% | 41% |
| 4 | Any buy (0.01+ SOL) in the last 5 s | 70% | 26% |
| 5 | Creator had an earlier coin reach 5× | 68% | 46% |
| 6 | Market cap 30 s ago was 40+ SOL | 87% | 30% |
| 7 | Top holder owns 2.8%+ | 92% | 51% |
| 8 | Creator held under 8.6% a minute ago | 96% | 89% |

- **Thresholds:** a coin judged alone counts as a buy at 7 or more points out of 8. For one pick per moment, the playbook takes the top-scoring coin if it has 6 or more points, with ties going to the higher market cap.
- **Validation (submitted):**
  - each coin alone: precision 0.52, recall 0.56, F1 0.54
  - one pick per moment: precision 0.64, recall 0.53, F1 0.58
  - sum 1.12, vs 1.01 for the simple learner's checklist
- **Fit:** F1 0.59 alone and 0.61 for one pick.

### Left unexplained and caveats
- **Gap to the model:** XGBoost picks the bought coin in 66% of moments; this playbook gets 58% in fit (263 of 451).
- **Wrong picks:** mostly younger coins (median 9 minutes old vs 18 minutes for right picks) with fewer sellers.
- **Missed buys:** mostly quiet coins (median 4 buys in 30 s). Many are old coins near graduation that it buys during a lull, which the playbook can't see.
- **Bot-congestion signal:** heavy bot congestion on the coin (failed transactions: 71% of buys vs 21% of skipped with 11+ such wallets) separated buys well in training. Every version that used it scored lower on validation, so it was left out.
- **Same for these extras:** known wallets, repeat creators, third-party launch tool, a big buy just before, and a second age or holder level all lowered validation and were dropped.
- **Skipped coins skew younger:** several signs (age, holders, market cap) partly measure "older and proven". That is the wallet's real style, but it inflates how cleanly they separate buys from skips.
- **Thin validation:** it covers only about 100 buys, so differences of about 0.02 F1 between versions are within noise.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| holders25 (1 point) | 25+ holders, not mayhem | 0.2582 | 0.7841 | 2.84 | 0.2511 | 0.8228 |
| selling30s (1 point) | 1.7+ SOL sold in last 30s | 0.2592 | 0.7216 | 2.851 | 0.2498 | 0.6908 |
| age (1 point) | trading 280+ s | 0.1515 | 0.6562 | 1.6662 | 0.163 | 0.7939 |
| buy5s (1 point) | any buy in the last 5s | 0.2086 | 0.6903 | 2.2944 | 0.2088 | 0.6962 |
| creator_5x (1 point) | creator had an earlier coin reach 5x | 0.1194 | 0.5597 | 1.3133 | 0.1248 | 0.6492 |
| mcap30s_40 (1 point) | market cap 30s ago 40+ SOL | 0.2315 | 0.7898 | 2.5462 | 0.2201 | 0.8608 |
| top1 (1 point) | top holder 2.8%+ | 0.1536 | 0.9034 | 1.6899 | 0.1525 | 0.9114 |
| creator60 (1 point) | creator share 60s ago <8.6% | 0.094 | 0.9517 | 1.0342 | 0.0976 | 0.9638 |
| **a score of 7 or more** | | **0.5061** | **0.4716** | 5.5671 | 0.5419 | 0.6203 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher tape_mcap_sol | **0.5934** | **0.5142** | 6.5279 | 0.6391 | 0.5732 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.5284**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9102, picks the bought coin 0.6335 of the time.

## Exact rules

Rule `holders25`: 25+ holders, not mayhem

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=25 and not row.get('coin_mayhem')
```

Rule `selling30s`: 1.7+ SOL sold in last 30s

```python
def rule(row):
    v=row.get('tape_sol_out_30s')
    return v is not None and v>=1.7
```

Rule `age`: trading 280+ s

```python
def rule(row):
    v=row.get('tape_secs_since_first_trade')
    return v is not None and v>=280
```

Rule `buy5s`: any buy in the last 5s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=0.0099
```

Rule `creator_5x`: creator had an earlier coin reach 5x

```python
def rule(row):
    v=row.get('creator_prior_hit_5x')
    return v is not None and v>=1
```

Rule `mcap30s_40`: market cap 30s ago 40+ SOL

```python
def rule(row):
    v=row.get('tape_price_30s_ago_sol')
    return v is not None and v>=4e-08
```

Rule `top1`: top holder 2.8%+

```python
def rule(row):
    v=row.get('holders_top1_share')
    return v is not None and v>=0.028
```

Rule `creator60`: creator share 60s ago <8.6%

```python
def rule(row):
    v=row.get('holders_creator_share_60s_ago')
    return v is not None and v<0.086
```

