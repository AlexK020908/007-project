# Playbook: buek

Made by: agent, without copytrading columns. 13 turns, $0.53.

## What the agent found

### In one sentence
Wallet buek is a momentum bot. It buys a non-mayhem pump.fun coin, usually one launched from a tweet with a third-party tool, at the moment several SOL is pouring in. It lands in the same second as the buy that set it off, but it reacts to the money flow rather than following a fixed list of wallets.

### The coins it buys
All numbers are from the training part (4,168 buys, 41,006 skipped coins).
- **Money coming in right now.** At least 3.5 SOL was bought in the last 5 seconds in 89% of its buys vs 7% of skipped coins. Of coins at that level, 55% were bought. In 99.95% of its buys there was at least one buy in the last 5 seconds, vs 39% of skipped coins.
- **Already well up the bonding curve.** Curve progress was above 17% in 95% of buys vs 18% of skipped coins, and market cap was above 43 SOL in 91% vs 18%. It essentially never buys a coin below 3% of its curve (0.05% of buys).
- **Never mayhem mode.** 0.2% of buys vs 28% of skipped coins.
- **A link to a specific tweet.** 84% of buys vs 40% of skipped coins. Coins with no Twitter link are 7% of buys vs 44% of skipped; a profile link is 8% vs 16%.
- **A third-party launch tool.** J7 Tracker is 49% of buys vs 17% of skipped coins (23% of those coins were bought). Uxento is 8% vs 5%, RapidLaunch 3.6% vs 1.2%, and extraction.live and sdfgsdfsdf about 2% each. pump.fun's own site (ipfs.io) is only 21% of buys vs 63% of skipped coins.
- **Priced in a token other than SOL.** 46% of buys vs 15% of skipped coins. Examples: the `pumpCm…` token at 8.7% vs 2.8%, `SPCX…` at 4.7% vs 1.0%, and `DJTu…` with 37% of its coins bought. USDC-priced coins are avoided (0.4% vs 1.9%).
- **A big launch.** The creator's own buy was at least 2.9 SOL in 68% of buys vs 21% of skipped coins. At least 9.8 SOL came in during the first 5 seconds in 77% vs 20%. The coin had 2 or more launch snipers in 64% vs 22%.
- **Serial creators it already trades.** It had bought the creator's earlier coins in 63% of buys vs 16% of skipped coins. The creator's earlier coins had filled their curve in 73% vs 40%, and had reached 5x 35+ times in 47% vs 14%. The tweet author had been bought from before in 55% vs 19%.

### Who it copies
- **It lands right behind other buys.** In 96.7% of its buys the previous trade happened in the same second. When it follows a big buy, it is 0.25 slots behind on average, in the same block 75% of the time, about 170–210 places back.
- **It reacts to any big buy, not a fixed list.** It followed 2,701 different wallets. The overall follow rate is tiny (0.03%) and rises with size:
  - 0.5–1 SOL buys: 0.48x the average rate
  - 1–5 SOL buys: about 1.4x
  - 5+ SOL buys: 2.3x
  - Buys on a curve priced in another token: 10x
  - Buys on PumpSwap: about 0.1x or less
- **The most-followed wallets are just busy buyers of the same hot coins.** Examples are cented (CyaE1V…, followed 352 times, 4.0% follow rate), 5hAgYC… (242 times, 8.3%), truno (ardinR…, 236 times, 4.7%), decu (4vw54B…, 206 times, 4.1%) and GrCixK… (130 times, 11%). The top 20 together explain only about a quarter of its follows. They don't look like a target list.

### When it buys
- Usually very early: 53% of buys come within 13 seconds of launch vs 23% of skipped coins.
- About 25% of buys are on coins older than 52 seconds, when a fresh wave of buying hits them.
- Among coins that are already "hot" (at least 3 SOL in 5 seconds, a trade this second, not mayhem), it prefers:
  - a coin at its price high (no drawdown): 43% of buys vs 19% of skipped
  - curve above 50%: 54% vs 40%
  - a large launch, with the creator buying 2–5 SOL: 53% vs 37%
  - little selling in the last 30 seconds: 3 or fewer sells in 31% vs 20%

### What it avoids
- Mayhem-mode coins
- Quiet coins with no trade in the last second
- Coins below about 15% of their curve
- Coins with no Twitter link
- Plain pump.fun-site and Pinata launches
- USDC-priced coins
- Brand-new creators it has never traded (34% of hot skipped coins vs 21% of buys)

### Traits that don't matter
These made no difference: name and ticker length or style, metas (meta_similar), vamps or copies (vamp_rising_similar, same ticker), website, Telegram, description length (except long descriptions, slightly avoided), hour of day, and holder count. It buys whichever same-name copy is getting the money, not a theme or the original.

### The playbook
Four rules, any one of which fires. Together on the training part: **61% precision, 90% recall** (lift 6.7).
1. **Bot trigger (uses a same-second signal).** Not mayhem, curve at least 15%, at least 3 SOL bought in the last 5 seconds, and a trade in the current second. **Precision 70%, recall 87%.** A person couldn't see this in time; it marks the bot buying right behind a leader's buy.
2. **Tool plus tweet.** Launched with a third-party tool (not ipfs.io or Pinata) from a specific tweet, not mayhem, curve at least 15%, at least 3 SOL in the last 5 seconds. **Precision 64%, recall 60%.**
3. **Creator it has bought before.** Creator's earlier coins already bought, not mayhem, curve at least 15%, at least 3 SOL in the last 5 seconds. **Precision 67%, recall 57%.**
4. **Priced in another token.** Priced in a token other than SOL or USDC, not mayhem, curve at least 15%, at least 2 SOL in the last 5 seconds. **Precision 73%, recall 41%.**

### Left unexplained and caveats
- **Most of the signal is timing, not profile.** XGBoost reaches AUC 0.99, and the SOL bought in the last 5 seconds alone carries a third of its gain. The coin profile shifts odds only from about 55% to 75% once a coin is hot.
- **Rule 1 depends on a same-second trade**, which reflects bot speed rather than something a person could act on. The rules that don't use it (2–4) give up some precision.
- **No per-buy leader columns were available.** The lead_* columns the brief mentions weren't in this data, so the copying analysis rests only on the leaders tool.
- **About 10% of buys fit no rule.** These are mostly older coins high on the curve, bought on a slower drip of buying (under 3 SOL in 5 seconds).
- **Skipped coins skew older** and many are dead. Part of the "active right now" contrast is simply live coins against stale ones.

## How the playbook scores on held-out time

Scored on 32560 rows (2969 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_sameblock_core | Bot trigger: non-mayhem coin, curve >=15%, 3+ SOL bought in the last 5s and a trade in this same second (same-block signal) | 0.7382 | 0.8616 | 8.096 | 0.7027 | 0.8659 |
| R2_tool_tweet | Third-party launch tool + tweet link, non-mayhem, curve >=15%, 3+ SOL in last 5s | 0.7113 | 0.5925 | 7.8004 | 0.6378 | 0.6036 |
| R3_known_creator | Creator whose coins it bought before, non-mayhem, curve >=15%, 3+ SOL in last 5s | 0.7305 | 0.578 | 8.0114 | 0.6721 | 0.5744 |
| R4_nonsol | Priced in a token other than SOL/USDC, non-mayhem, curve >=15%, 2+ SOL in last 5s | 0.7582 | 0.2967 | 8.3147 | 0.7306 | 0.4086 |
| **any rule** | | **0.6671** | **0.8963** | 7.3157 | 0.6148 | 0.9038 |

Buys no rule explains (held-out): **0.1037**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9929, picks the bought coin 0.9458 of the time.

## Exact rules

Rule `R1_sameblock_core`: Bot trigger: non-mayhem coin, curve >=15%, 3+ SOL bought in the last 5s and a trade in this same second (same-block signal)

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 3 and row.get('tape_secs_since_last_trade') == 0 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0) >= 0.15
```

Rule `R2_tool_tweet`: Third-party launch tool + tweet link, non-mayhem, curve >=15%, 3+ SOL in last 5s

```python
def rule(row):
    h = row.get('coin_launch_host') or ''
    return (row.get('tape_sol_in_5s') or 0) >= 3 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0) >= 0.15 and row.get('info_twitter_kind') == 'tweet' and h not in ('ipfs.io', 'pump.mypinata.cloud', '')
```

Rule `R3_known_creator`: Creator whose coins it bought before, non-mayhem, curve >=15%, 3+ SOL in last 5s

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 3 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0) >= 0.15 and (row.get('creator_coins_bought_before') or 0) >= 1
```

Rule `R4_nonsol`: Priced in a token other than SOL/USDC, non-mayhem, curve >=15%, 2+ SOL in last 5s

```python
def rule(row):
    return (row.get('tape_sol_in_5s') or 0) >= 2 and not row.get('coin_mayhem') and (row.get('tape_curve_progress') or 0) >= 0.15 and row.get('coin_quote') not in (None, 'SOL', 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

