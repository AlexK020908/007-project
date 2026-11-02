# Playbook: sneakky

Made by: agent, without copytrading columns. 13 turns, $0.49.

## What the agent found

### In one sentence
sneakky doesn't snipe fresh launches; it buys coins that have already worked: ones that have filled or nearly filled their bonding curve, are worth about 150–10,000 SOL, have 100+ holders and are being bought hard right now. It leans toward coins made with third-party launch tools and coins linked to a tweet, and it does not copy a fixed list of wallets. (Training data: 196 buys, 1,960 skipped coins.)

### The coins it buys
- **Already ran up, not brand new.** Market cap is 115 SOL or more for 88% of its buys vs 19% of skipped coins. Curve progress is 0.83 or more for 82% vs 19%, and 71% of buys had already graduated to PumpSwap vs 18%. Price is 2.5x or more above the first trade for 89% vs 19%. Holders are 73 or more for 89% vs 18%. These are trading-state traits, though; a coin only gains them after launch.
- **Launch tool.** 57% of its buys came from third-party launch tools vs 33% of skipped coins: J7 Tracker 33% vs 18%, uxento 8% vs 5%, rapidlaunch 4% vs 1.5%, usepaid 2.6% vs 0.4%. pump.fun's own site (ipfs.io) is 40% vs 63%. Among coins already above 100 SOL the gap widens: J7 is 32% vs 10%, and 60% of J7 coins at that size were bought.
- **Twitter link.** A specific tweet: 57% of buys vs 44% skipped. A profile: 24% vs 16%. No Twitter link: 17% vs 38%. Above 100 SOL, tweet-linked coins are 56% vs 30%.
- **Launch activity.** 15 or more buyers in the first 5 seconds: 48% vs 22%. 2 or more launch-block snipers: 65% vs 35%. Developer buy of 1 SOL or more: 69% vs 48%.
- **Creator with a track record.** At least one earlier coin that filled its curve: 51% vs 40%. Above 100 SOL, 3 or more such coins: 38% vs 15%.
- **Priced in PUMP (pumpCm…) rather than SOL.** 6.1% vs 1.6% (28% of these coins were bought). USDC-priced coins: 1% vs 3.9%.
- **Names follow news and tweet metas.** Examples: ai16z, apeonfone2, p0z company, FOMO, IShowSpeed, baton. Usually several look-alikes had launched in the hours before. It buys whichever copy is actually running, not necessarily the original. Coins with no similar name in the last 6 hours are 13% of buys vs 28% of skipped.

### Who it copies
It doesn't copytrade in any meaningful way. Its follow rate behind big (0.5+ SOL) buys is close to the general rate: lift is 0.8–0.9 for 0.5–2 SOL buys, rising to 1.5 for 2–5 SOL and 2.6 for 5+ SOL. That fits a wallet buying into heavy flow, not tracking particular wallets. Only 25% of follows land in the same block, and those sit about 315 places back on average. Two wallets stand out, but on tiny counts:
- `2NxsrGQtXNr3LSWRt3bDDoymA921j2FNxeoh3MhowJ3M` (no known name): followed 8 times out of 54 big buys (15%), always in the same block, about 10 places behind.
- `777ADin72ApXKvy7cggjSgMQgM33PjPnxYZTVSY15983` (no known name): followed 4 times out of 20 (20%), same block, about 7 places behind.

These two account for 12 of 231 follows, so they are minor. The lead_* columns were not in this dataset, so I couldn't measure the "buy just before it" signal directly.

### When it buys
- **Heavy buying in the last 30 seconds.** 4.85 SOL or more came in for 82% of buys vs 14% of skipped coins. Above 100 SOL, 30 SOL or more is 56% vs 11%.
- **Trading right now.** A trade in the last second: 82% vs 24%. 7 or more buys in the last 5 seconds: 53% vs 7%. About 2 SOL or more in the last 5 seconds: 63% vs 6%.
- **Price rising.** Up over the last 30 seconds for 66% vs 17%. Usually some way off the high: 49% of buys were 1.4–29% below the peak, vs 23% of skipped.
- **Age.** Mostly 20 minutes or older (54% vs 22%). Under 72 seconds is only 6% vs 27%. Once the coin is above 100 SOL, age no longer makes a difference.

### What it avoids
- Mayhem-mode coins: 0% of buys vs 19% of skipped.
- Dead or flat coins: no trade for 28 seconds or more is 1% vs 27%.
- Coins still near the start of the curve: below 0.08 progress is 0.5% vs 55%.
- Very large established coins: above 11,000 SOL is 3% vs 35% among coins over 100 SOL.
- USDC-priced coins.

### Traits that don't matter
Telegram, website domain, description length, name and ticker length, cashback, create kind, how many coins the creator launched in the last 24 hours, creator's share of supply, vamp flags, hour of day, and time since its own last buy.

### The playbook
A coin counts if any rule matches. All three rules are based on trading momentum; only rule 3 adds a launch-profile trait.
1. **Hot runner:** market cap 150–10,000 SOL and at least 10 SOL bought in the last 30 seconds. Precision 64%, recall 58%.
2. **Pumping now:** market cap 100 SOL or more, at least 2 SOL bought in the last 5 seconds, and price up over the last 30 seconds. Precision 68%, recall 44%.
3. **Tool or tweet coin that graduated:** made with a third-party launch tool or linked to a tweet, market cap 150–10,000 SOL, and 100+ holders. Precision 60%, recall 53%.

All together: precision 57%, recall 77%, lift 6.3. This version is submitted as final. None of the rules depend on same-block signals.

### Left unexplained and caveats
- **About 23% of buys fit no rule.** These are mostly buys into quiet, older graduated coins (low recent flow, many holders) and a few quick early buys under 100 SOL on non-SOL pairs.
- **The profile is mostly trading state, not launch traits.** A model limited to launch-time traits reaches only AUC 0.77; with trading state included it reaches 0.97.
- **Age is a confound.** Skipped coins skew younger, so "large market cap" partly just means "older". The launch-tool and tweet preferences hold up when only coins above 100 SOL are compared.
- **Copy-trading conclusions rest on small counts.** The two standout wallets have only 8 and 4 follows.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| hot_runner | mcap 150-10000 SOL, 10+ SOL bought in last 30s | 0.6667 | 0.6897 | 7.3333 | 0.642 | 0.5765 |
| pumping_now | mcap 100+, 2+ SOL in last 5s, price up over 30s | 0.6667 | 0.4483 | 7.3333 | 0.6825 | 0.4388 |
| tool_or_tweet_graduate | third-party tool or tweet link, mcap 150-10000, 100+ holders | 0.64 | 0.5517 | 7.04 | 0.6047 | 0.5306 |
| **any rule** | | **0.5875** | **0.8103** | 6.4625 | 0.5725 | 0.7653 |

Buys no rule explains (held-out): **0.1897**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9656, picks the bought coin 0.8621 of the time.

## Exact rules

Feature `third_party_tool`: 

```python
def feature(row):
    h = row.get('coin_launch_host')
    return bool(h) and h != 'ipfs.io'
```

Feature `hot_runner`: 

```python
def feature(row):
    m = row.get('tape_mcap_sol') or 0
    s = row.get('tape_sol_in_30s') or 0
    return 150 <= m <= 10000 and s >= 10
```

Rule `hot_runner`: mcap 150-10000 SOL, 10+ SOL bought in last 30s

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return 150<=m<=10000 and (row.get('tape_sol_in_30s') or 0)>=10
```

Rule `pumping_now`: mcap 100+, 2+ SOL in last 5s, price up over 30s

```python
def rule(row):
    return (row.get('tape_mcap_sol') or 0)>=100 and (row.get('tape_sol_in_5s') or 0)>=2 and (row.get('tape_change_30s') or 0)>0
```

Rule `tool_or_tweet_graduate`: third-party tool or tweet link, mcap 150-10000, 100+ holders

```python
def rule(row):
    h=row.get('coin_launch_host')
    p = (bool(h) and h!='ipfs.io') or row.get('info_twitter_kind')=='tweet'
    m=row.get('tape_mcap_sol') or 0
    return p and 150<=m<=10000 and (row.get('holders') or 0)>=100
```

