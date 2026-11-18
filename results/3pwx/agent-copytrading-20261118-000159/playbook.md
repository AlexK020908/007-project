# Playbook: 3pwx

Made by: agent, without copytrading columns. 35 turns, $1.62.

## What the agent found

### In one sentence
Wallet 3pwx is a fast bot that buys coins built around a fresh tweet, made with third-party launch tools and seeded by a big creator buy, once a crowd has formed and the price has pulled back. It also often buys in the same block as a small fixed list of about six wallets.

### The coins it buys
All figures are from the 14,567 rows I explored (1,328 buys, 13,239 skipped coins).
- **The Twitter link is a specific tweet:** 91% of its buys vs 38% of skipped coins. Coins with no Twitter link are 3% of buys vs 48% of skipped; a profile link is 6% vs 13%. The tweet is usually very new: 87% of buys link a tweet posted less than 5 minutes before launch, vs 28% of skipped coins.
- **It is never a mayhem-mode coin:** 0% of buys vs 32% of skipped coins.
- **Third-party launch tool, not pump.fun's own site:** ipfs.io (pump.fun's site) is 21% of buys vs 68% of skipped. By tool:
  - storage.googleapis.com: 15% vs 0.9%; 63% of the coins on it were bought.
  - metadata.j7tracker.io: 30% vs 14%.
  - meta.uxento.io: 17% vs 5%.
  - m.rapidlaunch.io: 5% vs 2%.
- **A crowd is already in:** 8+ holders on 87% of buys vs 20% of skipped. The median is 24 holders vs 2.
- **The creator bought a lot at launch:** 1+ SOL on 88% of buys vs 35%. About 3 SOL or more on 63% vs 21%.
- **A creator it has bought from before:** 3+ earlier coins from the same creator on 42% of buys vs 5%; 1+ on 59% vs 11%. These creators are prolific and have had hits (prior coins that reached 5x: 23+ on 38% of buys vs 15%).
- **A tweet author it has bought from before:** 1+ coins off the same author on 54% vs 13%. This overlaps with the creator sign; adding it as its own sign made validation worse.
- **Sniped launch:** 1+ snipers on 87% of buys vs 38%. 10+ SOL bought in the first 5 seconds on 69% vs 21%.
- **Names:** they are tweet stories ("Human Language Model", "The Inumortal Pill", "Cat + Dog"). It often buys one of several exact copies of the same tweet-coin launched within minutes of each other. Names are slightly longer than usual (14+ characters on 29% vs 23%).
- **Low or medium name trends:** 1–3 same-ticker launches in the last 6 hours on 38% of buys vs 23%. It avoids big waves: 3+ rising look-alikes on 2% vs 8%.

### Who it copies
**It copies a fixed list of wallets, as a bot does.** Its follow rate on big buys in general is about zero, while a handful of wallets get followed 1,800–8,600 times more often:

| Wallet | Big buys | Followed | Follow rate | Same block | Places behind |
|---|---|---|---|---|---|
| ArxbN4We…fqP | 932 | 163 | 17.5% | 98% | 22 |
| Bprq81Mf…boH | 1,024 | 128 | 12.5% | 98% | 14 |
| H63DbhSG…hGM | 755 | 88 | 11.7% | 96% | 22 |
| DbPzFfzm…SK | 1,100 | 41 | 3.7% | 100% | 20 |
| 3FPjPxj8…pX | 664 | 31 | 4.7% | 97% | 14 |
| 4F6ZbYX2…PSa | 460 | 23 | 5% | 65% | 142 |

- None of these wallets has a known name.
- It doesn't react to big buys by size: lift is 0.78 for 0.5–1 SOL buys, 1.47 for 1–2, 0.94 for 2–5 and 0.04 for 5+ SOL. It follows only on the bonding curve, almost never on PumpSwap.
- **How much of its buying this is:** 730 follow events across all wallets, so at most about 55% of its 1,328 buys came right after a big buy. The six wallets above account for 474 events, about 36% at most. Wallets can overlap on the same buy.
- **How far behind:** on average 0.2 slots, and 81% in the same block, about 14–22 places behind the leader.
- **A person couldn't see these trades in time.** The data had no lead_* columns (I checked), so the copy signal couldn't go into the playbook directly. The closest proxy is "1+ SOL bought in the last 5 seconds", which is in the playbook but is a same-moment signal.

### When it buys
- **Coin age:** 2–10 minutes old on 43% of buys vs 23% of skipped. It seldom buys in the first 30 seconds.
- **Busy tape:** the last trade was within 1 second on 64% vs 26%. Some SOL was bought in the last 5 seconds on 70% vs 32%. 60+ distinct sellers on 58% vs 7%.
- **On a pullback:** price 30% or more below its high on 64% of buys vs 39%. Among coins that already fit the profile, a pullback of more than 59% is 37% of buys vs 16%.
- **Before a big run-up:** market cap is mostly 29–65 SOL, and curve progress 0.14+ on 66% of buys. Within the profile, buys are rarely above 65 SOL market cap (11% vs 36%) or above 2x their first price (10% vs 36%).

### What it avoids
- Mayhem-mode coins (it never bought one).
- Coins priced in USDC (0 of 406).
- Coins with no Twitter link.
- Dead tapes: fewer than 6 trades on 2% of buys vs 28% of skipped.
- Coins under 1 SOL of creator buy.
- Coins that have already doubled or pumped past about 65 SOL market cap.
- Heavily vamped names.

### Traits that don't matter
Telegram, website, description length, other quote tokens apart from USDC, how many coins the creator launched in the last hour, and the number of snipers once a coin fits the profile.

### The playbook
Every sign is worth 1 point. Each line shows the share of buys vs skipped coins showing it.
1. **Tweet link:** the Twitter link is a specific tweet. 91% vs 38%.
2. **Google-hosted metadata:** launched with metadata on storage.googleapis.com. 15% vs 0.9%.
3. **Crowd:** 8+ holders. 87% vs 20%.
4. **Creator buy:** the creator bought 1+ SOL at launch. 88% vs 35%.
5. **Pullback:** price 30%+ below its high. 64% vs 39%.
6. **Not run up:** market cap under 65 SOL. 90% vs 89%.
7. **Many sellers:** 60+ distinct sellers so far. 58% vs 7%.
8. **Not doubled:** price below 2x its first trade. 90% vs 89%.
9. **No mayhem.** 100% vs 68%.
10. **Known creator:** the wallet bought 3+ of this creator's coins before. 42% vs 5%.
11. **Fresh size:** 1+ SOL bought in the last 5 seconds. 46% vs 9%. This is a copy proxy and partly a same-moment signal.

Signs 6 and 8 rarely trigger on their own, but they cut pumped coins from the pick. Validation dropped when either was removed.

**Thresholds:** a coin judged alone counts as a buy at 8 points or more. For one pick per moment, the playbook takes the top-scoring coin if it has 6 or more; ties go to the coin with more holders.

| Validation | Precision | Recall | F1 |
|---|---|---|---|
| Each coin alone | 0.78 | 0.76 | 0.77 |
| One pick per moment | 0.84 | 0.83 | 0.84 |

The starting checklist scored 0.63 and 0.76. The fit scores were 0.67 and 0.75.

### Left unexplained and caveats
- **The copy signal is missing from the playbook.** Without lead_* columns the six-wallet list can't be a sign. On a live bot, "bought in the same block behind one of those six wallets" would probably be the strongest 3-point sign.
- **XGBoost still does better on hard cases.** It picks the bought coin in 53% of the moments where the playbook picks wrong. Its pick tends to have more holders, a fresher last trade, and a creator or tweet author the wallet already knows.
- **Creator and author history signs were unstable.** Adding weight to them often made validation worse, probably because the creators it favours change from week to week. "Known creator", the one I kept, needs that history and won't apply to new creators.
- **Some signs are partly about age.** Skipped coins tend to be younger with emptier tapes, so "crowd" and "many sellers" partly just mean "older".

## How the playbook scores on held-out time

Scored on 7365 rows (670 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| tweet_link (1 point) | Twitter link points to a specific tweet | 0.1931 | 0.7746 | 2.1224 | 0.1991 | 0.9173 |
| google_tool (1 point) | metadata hosted on storage.googleapis.com | 0.7843 | 0.2388 | 8.6216 | 0.6189 | 0.14 |
| crowd (1 point) | 8+ holders | 0.3144 | 0.8522 | 3.4564 | 0.3019 | 0.8606 |
| dev_buy (1 point) | creator bought 1+ SOL at launch | 0.1866 | 0.694 | 2.0512 | 0.2036 | 0.8924 |
| dip (1 point) | price 30%+ below its high | 0.1313 | 0.5299 | 1.4432 | 0.147 | 0.6611 |
| not_run (1 point) | market cap under 65 SOL | 0.0927 | 0.9343 | 1.0186 | 0.0931 | 0.9121 |
| many_sellers (1 point) | 60+ distinct sellers so far | 0.4029 | 0.4582 | 4.4288 | 0.4433 | 0.5928 |
| not_doubled (1 point) | price less than 2x its first trade | 0.0926 | 0.9269 | 1.0178 | 0.0933 | 0.9127 |
| no_mayhem (1 point) | not a mayhem-mode coin | 0.1249 | 1.0 | 1.3733 | 0.1288 | 1.0 |
| known_creator (1 point) | wallet bought 3+ of this creator's coins before | 0.4029 | 0.4149 | 4.4289 | 0.4424 | 0.4349 |
| fresh_size (1 point) | 1+ SOL bought in the last 5 s | 0.358 | 0.5194 | 3.9356 | 0.3473 | 0.502 |
| **a score of 8 or more** | | **0.6503** | **0.5328** | 7.1482 | 0.7161 | 0.6698 |
| **one pick per moment** | the top score of the moment, if 6 or more, ties to the higher holders | **0.6451** | **0.6239** | 7.0909 | 0.7723 | 0.7669 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.4672**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9664, picks the bought coin 0.8239 of the time.

## Exact rules

Feature `lead_keys`: 

```python
def feature(row):
    return ",".join(sorted(k for k in row.keys() if k.startswith('lead') or k.startswith('first') or k.startswith('bots') or k.startswith('known') or k.startswith('recent')))
```

Feature `all_keys`: 

```python
def feature(row):
    return ",".join(sorted(k for k in row.keys() if not (k.startswith('tape') or k.startswith('coin') or k.startswith('info') or k.startswith('habit') or k.startswith('creator') or k.startswith('holders') or k.startswith('launch_') or k.startswith('meta') or k.startswith('trend') or k.startswith('vamp'))))
```

Rule `tweet_link`: Twitter link points to a specific tweet

```python
def rule(row):
    return row.get('info_twitter_kind')=='tweet'
```

Rule `google_tool`: metadata hosted on storage.googleapis.com

```python
def rule(row):
    return row.get('coin_launch_host')=='storage.googleapis.com'
```

Rule `crowd`: 8+ holders

```python
def rule(row):
    v=row.get('holders')
    return v is not None and v>=8
```

Rule `dev_buy`: creator bought 1+ SOL at launch

```python
def rule(row):
    v=row.get('launch_dev_buy_sol')
    return v is not None and v>=1
```

Rule `dip`: price 30%+ below its high

```python
def rule(row):
    v=row.get('tape_drawdown_from_max')
    return v is not None and v<=-0.3
```

Rule `not_run`: market cap under 65 SOL

```python
def rule(row):
    v=row.get('tape_mcap_sol')
    return v is not None and v<65
```

Rule `many_sellers`: 60+ distinct sellers so far

```python
def rule(row):
    v=row.get('tape_sellers')
    return v is not None and v>=60
```

Rule `not_doubled`: price less than 2x its first trade

```python
def rule(row):
    v=row.get('tape_change_since_first')
    return v is not None and v<1
```

Rule `no_mayhem`: not a mayhem-mode coin

```python
def rule(row):
    return not row.get('coin_mayhem')
```

Rule `known_creator`: wallet bought 3+ of this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=3
```

Rule `fresh_size`: 1+ SOL bought in the last 5 s

```python
def rule(row):
    v=row.get('tape_sol_in_5s')
    return v is not None and v>=1
```

