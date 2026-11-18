# Playbook: decu

Made by: agent. 23 turns, $1.13.

## What the agent found

### In one sentence
decu is a fast momentum sniper: it buys pump.fun coins that are seconds old, link to a specific tweet, often come from creators it has bought before, and are already being rushed (curve 15%+ filled, 1+ SOL bought in the last 5 s, many bots failing to get in). It mostly reacts to that rush rather than copying a fixed list of wallets.

### The coins it buys
- **Curve already 15%+ filled:** 94% of its buys vs 18% of skipped coins. Market cap 40+ SOL: 88% vs 19%. The median curve fill is 0.51 for buys vs 0.02 for skipped coins.
- **Heavy buying right now:** 1+ SOL bought in the last 5 s on 87% of buys vs 13% of skipped coins. 8+ buys in the last 5 s on 71% vs 7%.
- **Bots fighting over it:** 5+ wallets with failed transactions on 83% vs 20%. 15+ such wallets on 47% vs 4%.
- **Twitter link to a specific tweet:** 89% vs 43%. No Twitter link at all: 3% vs 43%. A community link is rare but bought often (1.3% vs 0.4%). A profile link is under-bought (7% vs 13%). The tweet is usually fresh: under 31 s old when the coin was created on 64% of buys vs 19% of skipped coins.
- **Creators it returns to:** it had bought this creator's coins before on 68% vs 15%, and 5 or more times on 46% vs 7%. Prolific creators whose earlier coins hit 5x (31+ times) show up on 44% vs 14%. The same goes for tweet authors it bought from before (1+: 59% vs 19%).
- **Third-party launch tools:** pump.fun's own site (ipfs.io) is only 18% of buys vs 63% of skipped coins. metadata.j7tracker.io is 47% vs 17%, and meta.uxento.io 12% vs 5%. Smaller tools (rapidlaunch, sdfgsdfsdf, extraction.live) are each about 2x over-represented. As a sign this overlapped with the tweet link and did not help validation, so it is not in the playbook.
- **Big, sniped launch:** the creator bought 3+ SOL in its own launch block on 67% vs 21%. 2+ other wallets bought in the launch block on 76% vs 24%.
- **Holders:** 10+ holders on 85% vs 13%. A known wallet already in on 18% vs 2%.
- **Never mayhem mode:** 0% of buys vs 27% of skipped coins.

### Who it copies
It mostly doesn't copytrade; it reacts to the rush.
- **Follow rates are tiny for everyone.** Of 30.5M big buys (0.5+ SOL) by other wallets, it followed 7,565, a rate of 0.02%.
- **The rate does not rise with size:** lift is 1.04 at 0.5–1 SOL, 1.15 at 1–2 SOL, 0.75 at 2–5 SOL and 0.23 at 5+ SOL. That is the opposite of "react to any big buy".
- **Timing when it does follow:** on average 0.67 blocks after the big buy. 33% of follows land in the same block, but about 400 places behind, which looks like crowding rather than a copy bot sitting right behind a leader.
- **A few wallets have very high lift, but small counts:**
  - FBPEacRhrkasWJssBuSJS2chMvGTD4fpHS4UiYq9DfDk: followed 82 of 1,163 big buys (7.1%, lift 284).
  - 7NArTGmGKuAHRhm23w1gbgF3Y3RcVT8D5PHhAa495sgU: 33 of 514 (6.4%, lift 259).
  - CdHUPDY48bq1N1W8fyjTSDvLzzqssTzsEL7fgZGouEaL: 20 of 110 (18%, lift 734).
  - None of the three is a known wallet. These may be the launch-sniping or creator wallets of the creators it returns to.
- **On the coins it buys:**
  - The biggest buy in the 2 s before came from a wallet it had followed before on 22% of buys vs 1% of skipped coins.
  - Another wallet's buy landed in the same block just ahead of it on 25% vs 3% (same-block signal, so bot-only).
  - The buy just before it was within 5 blocks on 84% vs 21%.

### When it buys
- **Very early:** 51% of its buys are coins under 14 s old (vs 24% of skipped coins). The rest are spread out to about 9 minutes.
- **During a burst:**
  - median 16 buys and 9.3 SOL in the last 5 s (skipped coins: 0 and 0);
  - median 41 buyers in the last 30 s (vs 2);
  - the last trade was in the same second on 68% of buys.
- **Among coins that already fit the profile:** it picks the one with the more crowded tape (more buys in the last 5 s, more holders, more failed-transaction wallets) and the more advanced curve (fill 0.4+: 69% of such buys vs 39%).
- Its own pace says nothing: time since its last buy is spread the same as for skipped coins.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins with no Twitter link (3% of buys) or only a profile link.
- Quiet coins: no buy in the last 5 s on 3% of buys vs 63% of skipped coins.
- Coins under 15% curve fill (6% of buys).
- Coins priced in USDC (EPjF…): 0.4% vs 2.9%.
- Coins already graduated to PumpSwap: 3% vs 10% among coins with a well-filled curve.

### Traits that don't matter
Name and ticker length, name themes, metas (meta_similar_*), vamps (vamp_rising_similar ≈ 71% of buys vs 72% of skipped coins show none), website, telegram, how often the creator launched in the last 24 h, and pricing in pump/other tokens (slightly over-bought, too rare to use).

### The playbook
| Sign | Points | Share of buys | Share of skipped |
|---|---|---|---|
| Curve ≥15% filled | 3 | 94% | 18% |
| Curve ≥40% filled (extra) | 1 | 67% | 7% |
| Twitter link is a tweet or a community | 2 | 90% | 44% |
| ≥1 SOL bought in the last 5 s | 2 | 87% | 13% |
| ≥10 buys in the last 5 s | 1 | 69% | 6% |
| It bought this creator's coins before | 2 | 68% | 15% |
| It bought this creator's coins 5+ times (extra) | 1 | 46% | 7% |
| 15+ wallets with failed transactions waiting on the coin | 2 | 47% | 4% |
| Creator's own launch buy ≥1 SOL | 1 | 90% | 36% |
| Biggest buy in the last 2 s came from a wallet it has followed before (copy signal) | 2 | 22% | 1% |
| ≥10 holders | 1 | 85% | 13% |
| Coin under 15 s old | 1 | 51% | 24% |

- **Thresholds:** judged alone, a coin counts as a buy at a score of 12 or more (out of 19). One pick per moment takes the top-scoring coin if it scores 1 or more; ties go to more SOL bought in the last 5 s.
- **Validation scores:**

| | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.70 | 0.73 | 0.72 |
| One pick per moment | 0.83 | 0.83 | 0.83 |

- **Against the simple learner's checklist:** that bar was F1 0.71 alone and 0.80 one pick, so the gain is real but modest.
- **Submitted:** this is the version I submitted as final; its held-out score isn't shown to me.

### Left unexplained and caveats
- **About 20% of moments are missed.** The playbook picks a skipped coin, usually an equally hot tweet coin from a known creator. XGBoost gets about half of those right, mainly by weighing failed-transaction counts, holders and SOL sold more finely.
- **Some "skipped" hot coins may have been bought earlier.** The rows only record first buys, so a coin the wallet already held would show up as skipped. I couldn't check this.
- **Several signs use live data a person can't act on.** Failed transactions and buys in the last few seconds favour a bot. The "followed wallet" sign is the only copy-style sign, and it rests on wallets it followed before, which can overlap with same-block buys (a copy-bot signal).
- **"Fresh" partly just means younger.** Skipped coins tend to be older, so this sign is partly the sampling, not a real preference.
- **The high-lift wallets are a small effect.** They explain few buys, and I didn't check whether they are the creators' own sniping wallets.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_15 (3 points) | bonding curve at least 15% filled | 0.369 | 0.9644 | 4.0538 | 0.3456 | 0.9381 |
| curve_40 (1 point) | bonding curve at least 40% filled | 0.4907 | 0.6909 | 5.3915 | 0.4788 | 0.6694 |
| tweet_link (2 points) | Twitter link is a specific tweet or a community | 0.1938 | 0.8222 | 2.1297 | 0.1769 | 0.8973 |
| hot_5s (2 points) | at least 1 SOL bought in the last 5 seconds | 0.4213 | 0.8737 | 4.6285 | 0.4091 | 0.8684 |
| busy_5s (1 point) | 10+ buys in the last 5 seconds | 0.5333 | 0.6749 | 5.8589 | 0.5298 | 0.6834 |
| known_creator (2 points) | wallet bought this creator's coins before | 0.349 | 0.6509 | 3.8347 | 0.3275 | 0.6965 |
| regular_creator (1 point) | wallet bought 5+ of this creator's coins before | 0.4164 | 0.5298 | 4.5753 | 0.409 | 0.4771 |
| many_waiters (2 points) | 15+ wallets with failed txs waiting on it | 0.5321 | 0.439 | 5.8462 | 0.5192 | 0.4525 |
| dev_buy (1 point) | creator bought 1+ SOL at launch | 0.2135 | 0.8324 | 2.3459 | 0.201 | 0.9023 |
| followed_big (2 points) | biggest buy in last 2s came from a wallet it followed before | 0.815 | 0.1887 | 8.9549 | 0.6978 | 0.2139 |
| holders10 (1 point) | 10+ holders | 0.3983 | 0.8897 | 4.3762 | 0.3997 | 0.8512 |
| fresh (1 point) | coin under 15 seconds old | 0.1843 | 0.5123 | 2.0253 | 0.1809 | 0.5186 |
| **a score of 12 or more** | | **0.7148** | **0.7039** | 7.8536 | 0.6946 | 0.7348 |
| **one pick per moment** | the top score of the moment, if 1 or more, ties to the higher tape_sol_in_5s | **0.8078** | **0.8084** | 8.8756 | 0.8099 | 0.8106 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.2961**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9853, picks the bought coin 0.8832 of the time.

## Exact rules

Rule `curve_15`: bonding curve at least 15% filled

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.15
```

Rule `curve_40`: bonding curve at least 40% filled

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and v>=0.4
```

Rule `tweet_link`: Twitter link is a specific tweet or a community

```python
def rule(row):
    return row.get('info_twitter_kind') in ('tweet','community')
```

Rule `hot_5s`: at least 1 SOL bought in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=1
```

Rule `busy_5s`: 10+ buys in the last 5 seconds

```python
def rule(row):
    v=row.get('tape_buys_5s')
    return v is not None and v>=10
```

Rule `known_creator`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `regular_creator`: wallet bought 5+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=5
```

Rule `many_waiters`: 15+ wallets with failed txs waiting on it

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=15
```

Rule `dev_buy`: creator bought 1+ SOL at launch

```python
def rule(row):
    v=row.get('launch_dev_buy_sol')
    return v is not None and v>=1
```

Rule `followed_big`: biggest buy in last 2s came from a wallet it followed before

```python
def rule(row):
    v=row.get('lead_big_wallet_followed')
    return v is not None and v>=1
```

Rule `holders10`: 10+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=10
```

Rule `fresh`: coin under 15 seconds old

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<15
```

