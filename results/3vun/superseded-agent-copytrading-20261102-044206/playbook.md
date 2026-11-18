# Playbook: 3vun

Made by: agent, without copytrading columns. 12 turns, $0.56.

## What the agent found

### In one sentence
Wallet 3vun doesn't copy anyone. It buys non-mayhem pump.fun coins that are already running: still on the bonding curve, about 25–95% along it, with real holders and fresh buying. It leans toward coins launched from a tweet, creators and tweet authors it has bought from before, and the Uxento and UsePaid launch tools.

### The coins it buys
All figures are from the training part: 1,762 buys and 17,619 skipped coins.
- **Already well along the curve:** curve progress of 0.256 or more in 79% of its buys vs 20% of skipped coins. Market cap above 46 SOL: 76% vs 20%. Only 1% of buys come below 0.2% curve progress. It also avoids coins that have graduated: 3.6% of buys are on PumpSwap vs 7.2% of skipped coins, and among coins past 25% of the curve the gap is 4.5% vs 37%.
- **Many holders and buyers:** 15 or more holders in 81% vs 19%. 52 or more distinct buyers in 75% vs 20%. Price up 47% or more since its first trade in 76% vs 20%.
- **Never mayhem mode:** 0% of buys vs 27% of skipped coins.
- **Creators it already knows:** it had bought this creator's coins before in 44% of buys vs 12% of skipped coins (5 or more earlier coins: 21% vs 3%). Creators with 3–11 earlier coins that filled their curve: 22% vs 10%.
- **A Twitter link, mostly to a tweet:** a tweet link in 65% vs 37%; no Twitter link at all in 13% vs 46%. The tweet's author was one it had bought from before in 34% vs 11%.
- **Launch tool:** Uxento in 14% vs 5%, UsePaid in 3% vs 1%, pump.fun's own site in 55% vs 67%. J7 Tracker is about neutral (18% vs 15%).
- **Busy launch:** at least one sniper in the launch block in 75% vs 43%. 11 or more buys in the first 5 seconds in 50% vs 20%. A creator buy of about 0.64 SOL or more in 79% vs 47%. Inside the "already running" group, creator buy size stops mattering.
- **Priced in another token:** this is slightly favoured. PUMP-quoted coins are 3.3% of buys vs 1.6%, and several other quote tokens show the same lean. USDC-quoted coins are avoided (0.4% vs 2.4%).
- **Not copies of a coin that already took off:** a likely copy (vamp_rising_similar above 0) in 17% vs 28%. The names follow news and narratives (Elon, "Pump Stock Exchange", pumpfounder, Shivolink). It often buys one of several same-name launches, the one that is gaining buyers, not necessarily the first.

### Who it copies
It doesn't copytrade.
- 478 of its 1,762 buys (27%) landed within one slot of someone else's buy of 0.5 SOL or more. Of those, 36% were in the same block, on average about 289 places behind.
- The rate of following a big buy is about 0.00% at every size. The lift over big buys in general falls as the buy gets bigger: 1.24 for 0.5–1 SOL, 0.89 for 1–2, 0.61 for 2–5, and 0.57 for 5 SOL or more.
- No wallet stands out. The most-followed wallet, omegoMAe1…XAfq (no known name), was followed 11 times out of 142,076 big buys. Every other wallet was followed 7 times or fewer.
- Landing next to big buys is a side effect of buying coins that are busy, not a copy list.
- No rule in the playbook depends on same-block trades.

### When it buys
- **Coin age:** most buys come at 100 seconds or more (73% vs 48% of skipped coins); 264 seconds or more is 47% vs 23%.
- **Price and curve:** within the "already running" group it is most likely to buy at 0.42–0.61 curve progress (48% of these coins bought) and at roughly 75–110 SOL market cap.
- **Live action in the last seconds:**
  - Last trade within 1 second: 57% vs 25%.
  - 3.5 SOL or more bought in the last 30 seconds: 66% vs 16%.
  - Any buys in the last 5 seconds: 71% vs 30%.
  - Price rising over the last 30 seconds: 58% vs 16%.

### What it avoids
- Mayhem-mode coins.
- Coins that are dead or untouched: 1 holder or none, under 28 SOL market cap, or no trades in the last 30 seconds.
- Graduated (PumpSwap) coins.
- Fast-filling coins younger than 60 seconds: among coins already past 25% of the curve, 12% of buys vs 36% of skipped coins.
- Coins with no Twitter link.
- Copies of a coin that already took off.
- USDC-quoted coins.

### Traits that don't matter
Website, telegram, description length, name and ticker length (tickers of 7 or more characters are only slightly favoured), how many coins the creator launched before, meta and same-ticker trend counts, hour of day, and launch version (v1/v2) and cashback options.

### The playbook
A coin passes if any rule says yes. Together the four rules have **50% precision and 71% recall**, about 5.5 times better than picking at random.
1. **Running coin, still on the curve:** not mayhem, not graduated, curve progress 25–95%, at least 60 seconds old, 30 or more holders, and at least 1 SOL bought in the last 30 seconds. Precision 56%, recall 53%.
2. **Creator it already buys:** it has bought 2 or more of this creator's coins before, curve 6–95%, not graduated, not mayhem, and at least 0.5 SOL bought in the last 30 seconds. Precision 53%, recall 28%.
3. **Tweet author it already buys:** the coin was launched off a tweet whose author it has bought 2 or more coins from, with the same curve and flow conditions as rule 2. Precision 52%, recall 22%.
4. **Uxento or UsePaid launch:** curve 10–95%, not graduated, not mayhem, and at least 0.5 SOL bought in the last 30 seconds. Precision 49%, recall 14%.

### Left unexplained and caveats
- **Missed buys:** 29% of its buys fit no rule. Most of these are coins at 4–25% of the curve, or coins with little recent flow. A rule for early tweet coins with momentum reached only 25% precision, so I left it out.
- **Partly a timing signal:** much of the profile depends on what the coin is doing at that moment. The skipped coins are mostly younger and quieter, so "already traded a lot" partly reflects that bias. Launch-time traits alone still separate buys from skipped coins well: a model given only those reached AUC 0.86, against 0.955 with everything.
- **Bought-before counts:** "bought before" for creators and tweet authors only counts within the collected window, so it gets stronger the longer the window runs.
- **Buy size varies:** its usual buy size swings between about 0.01 and 3+ SOL, so it may be running more than one setup.
- **Final score:** the playbook has been submitted; the held-out score isn't shown here.

## How the playbook scores on held-out time

Scored on 15125 rows (1375 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_midcurve_live | Not mayhem, still on the bonding curve with 25-95% progress, 60s+ old, 30+ holders, and 1+ SOL bought in the last 30s | 0.5421 | 0.5062 | 5.9626 | 0.562 | 0.525 |
| R2_repeat_creator | Creator whose coins it bought 2+ times before; curve 6-95%, not graduated, not mayhem, 0.5+ SOL bought in last 30s | 0.4574 | 0.2262 | 5.0309 | 0.5253 | 0.2826 |
| R3_repeat_tweeter | Launched off a tweet from an author it bought 2+ coins from before; curve 6-95%, not graduated, not mayhem, 0.5+ SOL in last 30s | 0.4344 | 0.1709 | 4.7782 | 0.5173 | 0.2208 |
| R4_tool | Launched with Uxento or UsePaid; curve 10-95%, not graduated, not mayhem, 0.5+ SOL in last 30s | 0.4751 | 0.0902 | 5.2261 | 0.4949 | 0.139 |
| **any rule** | | **0.4673** | **0.6393** | 5.1404 | 0.4992 | 0.706 |

Buys no rule explains (held-out): **0.3607**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9514, picks the bought coin 0.72 of the time.

## Exact rules

Rule `R1_midcurve_live`: Not mayhem, still on the bonding curve with 25-95% progress, 60s+ old, 30+ holders, and 1+ SOL bought in the last 30s

```python
def rule(row):
    c=row.get('tape_curve_progress') or 0
    return 0.25<=c<0.95 and not row.get('tape_on_amm') and not row.get('coin_mayhem') and (row.get('tape_sol_in_30s') or 0)>=1 and (row.get('coin_age_s') or 0)>=60 and (row.get('holders') or 0)>=30
```

Rule `R2_repeat_creator`: Creator whose coins it bought 2+ times before; curve 6-95%, not graduated, not mayhem, 0.5+ SOL bought in last 30s

```python
def rule(row):
    c=row.get('tape_curve_progress') or 0
    return 0.06<=c<0.95 and not row.get('tape_on_amm') and not row.get('coin_mayhem') and (row.get('creator_coins_bought_before') or 0)>=2 and (row.get('tape_sol_in_30s') or 0)>=0.5
```

Rule `R3_repeat_tweeter`: Launched off a tweet from an author it bought 2+ coins from before; curve 6-95%, not graduated, not mayhem, 0.5+ SOL in last 30s

```python
def rule(row):
    c=row.get('tape_curve_progress') or 0
    return 0.06<=c<0.95 and not row.get('tape_on_amm') and not row.get('coin_mayhem') and (row.get('info_tweet_author_bought_before') or 0)>=2 and (row.get('tape_sol_in_30s') or 0)>=0.5
```

Rule `R4_tool`: Launched with Uxento or UsePaid; curve 10-95%, not graduated, not mayhem, 0.5+ SOL in last 30s

```python
def rule(row):
    c=row.get('tape_curve_progress') or 0
    return 0.1<=c<0.95 and not row.get('tape_on_amm') and not row.get('coin_mayhem') and row.get('coin_launch_host') in ('meta.uxento.io','usepaid.app') and (row.get('tape_sol_in_30s') or 0)>=0.5
```

