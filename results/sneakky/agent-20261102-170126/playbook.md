# Playbook: sneakky

Made by: agent. 14 turns, $0.59.

## What the agent found

### In one sentence
sneakky is a large-size buyer (its usual buy is about 5–14 SOL) that doesn't snipe fresh launches: it buys coins that have already proven themselves. These are graduated or nearly graduated coins worth 150–10,000 SOL, with heavy buying in the last 30 seconds, often already bought by a known wallet (decu, cented, 9qz7), launched through a third-party tool with a tweet link, and never in mayhem mode.

### The coins it buys
- **Already big.** 88% of its buys were worth over 115 SOL vs 19% of skipped coins. 82% had their curve over 83% full vs 19%. 71% had already graduated to PumpSwap vs 18%. 89% had more than 73 holders vs 18%.
- **Already run up.** 89% were up more than 2.5× from their first price vs 19% of skipped coins.
- **Known wallets already in.** 45% of its buys had at least one known wallet in vs 7% of skipped coins. The names that show up most are decu, cented and 9qz7, then truno and fhbh_copybot. Among coins over 100 SOL, a coin with a known wallet in was bought 66% of the time vs 21% without one.
- **Third-party launch tool.** 33% of buys came from J7 Tracker vs 18% of skipped coins, and uxento, rapidlaunch and usepaid were also more common. pump.fun's own site was 40% of buys vs 63%. Among coins over 100 SOL, J7 Tracker coins were bought 60% of the time vs 20% for pump.fun's site.
- **Twitter link.** 57% of buys linked a specific tweet vs 44% of skipped coins, and 24% a profile vs 16%. Only 17% had no Twitter link vs 38%. Having a website also helped: 64% of buys had one vs 42%.
- **Never mayhem mode.** 0% of its buys vs 19% of skipped coins.
- **Priced in pump's own token.** 6% of buys vs 1.6% of skipped coins. USDC-priced coins were rare among buys (1% vs 4%).
- **Creator and launch.** 37% of buys came from a creator with 3 or more earlier coins that filled their curve, vs 23% of skipped coins. 65% had at least 2 snipers in the launch block vs 35%. 69% had a creator buy of 1 SOL or more at launch vs 48%.
- **Names: it buys the originals, not the copies.** Among coins over 100 SOL, 75% of its buys had no earlier look-alike that had already taken off, vs 48% of skipped coins. The name lookups show the same: it bought ai16z, apeonfone2 and p0z company while their own small waves were running. Being part of a busy meta helps a little: 45% of buys had 2 or more similar names launched in the last hour vs 25%.

### Who it copies
It is mostly not a copytrader. Across all big buys (0.5+ SOL), its follow rate is close to zero, and it rises only modestly with size (lift 0.8 for 0.5–1 SOL buys, 2.6 for buys over 5 SOL).
- **Right behind another buy:** 27% of its buys landed in the same block just behind other buys, vs 3.5% of skipped coins. When that happened it was often hundreds of places back, which points to timing rather than mirroring one trade. 77% of its buys came within 7 blocks of the previous trade, which mostly reflects that the coins it buys are busy.
- **Possible bot links:** two wallets stand out, both always followed in the same block.
  - 2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M (no known name): followed 8 of its 54 big buys (15%), about 10 places behind.
  - 777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983 (no known name): followed 4 of 20 (20%), about 7 places behind.

  Together these explain only about 6% of its buys.
- **Known wallets:** decu, cented and 9qz7 being in a coin matters as a signal, but it usually buys well after them, not in the same block.

### When it buys
- **Momentum:** among coins over 100 SOL, 56% of its buys came after 30+ SOL of buying in the last 30 seconds vs 11% of skipped coins. 53% came with the price up more than 7% in that half minute vs 12%.
- **Market cap:** the sweet spot is 235–11,000 SOL. It rarely buys above about 11,000 SOL (3% of buys vs 35% of skipped big coins).
- **Coin age matters less than it looks:** 54% of buys were over 21 minutes old vs 22% of skipped coins. That is because coins take a while to reach this size. Among coins over 100 SOL, age made no difference.
- **Second group:** quiet buys into older graduated coins (200–5,000 SOL, 1,000+ SOL of total buying), apparently re-entries on established runners.

### What it avoids
- Mayhem-mode coins (never bought).
- Coins under about 30 SOL or still at the start of their curve: 1% of buys vs 55% of skipped coins.
- Copies of coins that already took off: 3% of buys had 5 or more such look-alikes vs 17% of skipped big coins.
- Mega-caps over about 11,000 SOL.
- Coins where the creator bought 85+ SOL at launch (0 buys).
- Coins with no launch metadata link.

### Traits that don't matter
Telegram link, description length, name and ticker length, creator's total launch count once it has a record, the wallet's own recent buying habits, and hour of day.

### The playbook
Overall the five rules have 59% precision and 80% recall on the training part (lift 6.5), leaving 20% of buys unexplained. Each rule's precision and recall:

1. **Graduated and pumping:** graduated or curve 90%+ full, worth 150–10,000 SOL, 20+ SOL bought in the last 30 seconds, and price up over that half minute. Precision 78%, recall 37%.
2. **Known wallet in:** decu, cented, 9qz7 or another known wallet already bought, worth 100–20,000 SOL, not mayhem. Precision 65%, recall 41%.
3. **Tool plus tweet runner:** launched with a third-party tool (J7 Tracker, uxento and similar) with a tweet or profile link, worth 100–20,000 SOL, 5+ SOL bought in the last 30 seconds. Precision 69%, recall 39%.
4. **Same-block whale (bot only):** a buy of 1+ SOL lands in the same block just ahead of it. A person couldn't see this in time; it only tells you a bot is involved. Precision 65%, recall 12%.
5. **Established graduated runner:** on PumpSwap, worth 200–5,000 SOL, 1,000+ SOL of total buying, and at most 2 look-alikes that already took off. Precision 66%, recall 41%.

### Left unexplained and caveats
- About 20% of buys fit no rule. Most are early-curve coins (30–100 SOL) bought right after a single 1.5–5 SOL buy, or quiet coins with no clear trigger.
- Many false positives are just as hot as the coins it bought. It buys only one coin per moment, so precision has a ceiling on this data.
- Rule 4 and the two followed wallets depend on same-block trades; they're signs of bot copying, and a person couldn't trade on them.
- The known-wallet signal relies on the fixed list in `wallets.toml`.
- There are only 196 buys, so the per-tool and per-wallet counts are small.

The final playbook has been submitted; its score on the held-out period isn't shown to me.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| graduated_pumping | graduated/near (curve>=0.9), mcap 150-10000, 30s inflow>=20, price up in last 30s | 0.75 | 0.3621 | 8.25 | 0.7766 | 0.3724 |
| known_wallet_in | known wallet bought, mcap>=100, not mayhem | 0.5714 | 0.4138 | 6.2857 | 0.6532 | 0.4133 |
| tool_social_runner | third-party tool + tweet/profile, mcap>=100, inflow>=5 | 0.7188 | 0.3966 | 7.9062 | 0.6875 | 0.3929 |
| sameblock_whale | bot: buy in same block right behind 1+ SOL buy | 0.6667 | 0.1724 | 7.3333 | 0.6486 | 0.1224 |
| graduated_volume_dip | graduated, mcap 200-5000, 1000+ SOL total buys | 0.6774 | 0.3621 | 7.4516 | 0.6585 | 0.4133 |
| **any rule** | | **0.6049** | **0.8448** | 6.6543 | 0.588 | 0.801 |

Buys no rule explains (held-out): **0.1552**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Feature `hot`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    s = row.get('tape_sol_in_30s') or 0
    return m >= 100 and s >= 5
```

Feature `age_bucket`: 

```python
def feature(row):
    a = row.get('coin_age_s') or 0
    if a < 60: return 'a<1m'
    if a < 300: return 'b1-5m'
    if a < 1800: return 'c5-30m'
    if a < 7200: return 'd30m-2h'
    if a < 86400: return 'e2-24h'
    return 'f>1d'
```

Rule `graduated_pumping`: graduated/near (curve>=0.9), mcap 150-10000, 30s inflow>=20, price up in last 30s

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return (row.get('tape_on_amm') or (row.get('tape_curve_progress') or 0)>=0.9) and 150<=m<=10000 and (row.get('tape_sol_in_30s') or 0)>=20 and (row.get('tape_change_30s') or 0)>0
```

Rule `known_wallet_in`: known wallet bought, mcap>=100, not mayhem

```python
def rule(row):
    return (row.get('who_known_buyers') or 0)>=1 and 100<=(row.get('tape_mcap_sol') or 0)<=20000 and not row.get('coin_mayhem')
```

Rule `tool_social_runner`: third-party tool + tweet/profile, mcap>=100, inflow>=5

```python
def rule(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','') and row.get('info_twitter_kind') in ('tweet','profile') and 100<=(row.get('tape_mcap_sol') or 0)<=20000 and (row.get('tape_sol_in_30s') or 0)>=5
```

Rule `sameblock_whale`: bot: buy in same block right behind 1+ SOL buy

```python
def rule(row):
    return (row.get('lead_same_block_buys') or 0)>=1 and (row.get('lead_same_block_sol') or 0)>=1
```

Rule `graduated_volume_dip`: graduated, mcap 200-5000, 1000+ SOL total buys

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return row.get('tape_on_amm') and 200<=m<=5000 and (row.get('tape_sol_in') or 0)>=1000 and (row.get('vamp_rising_similar') or 0)<=2
```

