# Playbook: fhbh

Made by: agent, without copytrading columns. 15 turns, $0.56.

## What the agent found

### In one sentence
Wallet fhbh is a bot that buys almost any pump.fun coin priced in a token other than SOL or USDC (PUMP, SPCX, xStock-type tokens and others) in the same second another trade lands on it. Usually that is within 3 seconds of launch, otherwise during a burst of buying.

### The coins it buys
- **Priced in another token, but never USDC:** 95% of its buys vs 15% of skipped coins. Coins priced in these tokens get bought about 40–57% of the time, depending on the token. Coins priced in SOL get bought 0.6% of the time. The two biggest are pumpCm… at 24% of buys vs 3.7% of skipped, and SPCX… at 15% vs 2.0%. USDC (EPjF…) is the exception: 1 buy out of 718 rows.
- **Never mayhem mode:** 0% of its buys vs 29% of skipped coins.
- **Linked to a specific tweet:** 85% of buys vs 38% of skipped. Among coins priced in another token alone, it is only 85% vs 66%, so a tweet link mostly goes along with that kind of coin rather than driving the choice.
- **Launch tool:** buys lean towards third-party tools. J7 Tracker is 43% of buys vs 16% of skipped; uxento 9% vs 4%; rapidlaunch 6% vs 1%. Pump.fun's own site (ipfs.io) is 26% vs 65%. Among coins priced in another token, the gap mostly disappears.
- **Big launches:** the creator put 2+ SOL into its own launch on 66% of buys vs 21% of skipped. There were 2 or more snipers on 50% vs 20%.
- **Creator track record:** the creator had 18+ earlier coins fill their curve on 34% of buys vs 12% of skipped. Again this is weaker inside the alt-token group.

### Who it copies
It does not follow a fixed list of wallets; it reacts to activity on alt-token coins.
- **Overall rate:** across all 0.5+ SOL buys by other wallets, it followed 0.17% (18,843 follows). Bigger buys don't raise the rate: 0.15% for 0.5–1 SOL, 0.22% for 1–2 SOL, 0.09% for 5+ SOL.
- **Where it follows:** the follow rate is 2.3% for big buys on alt-token curves, 13.6 times the overall rate. It is about 0.02% for big buys on SOL-priced curves.
- **How close:** 72% of follows land in the same block, on average about 0.3 slots and about 190 places behind. That is bot behaviour.
- **Named wallets:** some wallets have high lift, but each accounts for only a small slice of its 5,087 buys:

| Wallet | Name | Times followed | Follow rate | Lift |
|---|---|---|---|---|
| ardinRsN… | truno | 65 | 6.0% | 35 |
| CyaE1Vxv… | cented | 80 | 4.6% | 27 |
| 4vw54Bm… | decu | 61 | 4.7% | 27 |
| 9qz7cWBq… | 9qz7 | 251 | 1.8% | 11 |
| BuekUk3Y… | — | 74 | 3.5% | 21 |

  These are most likely traders who happen to work the same alt-token coins, not wallets it copies.

### When it buys
- **A trade in the same second:** 95% of buys vs 17% of skipped coins. On SOL-priced coins, 100% of its buys had the last trade within 1 second.
- **Very young coins:** 68% of buys are of coins at most 9 seconds old, vs 22% of skipped. Among alt-token coins, 53% of buys are at most 3 seconds old, vs 8% of skipped.
- **Money coming in:** 2.5+ SOL bought in the last 5 seconds on 78% of buys vs 10% of skipped.
- **Curve and market cap:** curve at least 13% filled on 83% of buys vs 19% of skipped. Market cap above 37.5 SOL on 70% vs 20%.
- **Inside the target group, almost nothing else matters.** For alt-token coins with a trade in the same second, the buy rate is a flat 86–91% across launch tool, tweet link, creator history, size of recent buying and curve level.

### What it avoids
- Mayhem-mode coins: 0 buys out of 14,707.
- Coins priced in USDC.
- Coins with no trade in the last 3 seconds: 0.06% of buys.
- Coins with nothing bought in the last 5 seconds: 0.2% of buys vs 57% of skipped.
- Coins near their starting market cap (28–29 SOL).
- Most SOL-priced coins, especially those with no Twitter link: 0.05% of them were bought.

### Traits that don't matter
Name or ticker length and style, themes, metas (meta_*, trend_*), vamps, telegram, website, description, cashback, hour of day, how many coins the creator launched in 24h, and the tweet's age. Name-similarity checks showed no recurring theme.

### The playbook
The three rules together say yes to 5,233 rows, of which 4,587 were bought: 87.7% precision, 90.2% recall, 9.5 times the base rate. The catch-all contains the other two.
1. **Launch snipe:** priced in another token (not SOL or USDC), not mayhem, at most 3 seconds old, a trade in the same second. Precision 95.3%, recall 48.1%.
2. **Live momentum:** the same kind of coin, older than 3 seconds, a trade in the same second, and 1+ SOL bought in the last 5 seconds. Precision 85.5%, recall 38.7%.
3. **Catch-all:** the same kind of coin with any trade in the same second. Precision 87.7%, recall 90.2%.

### Left unexplained and caveats
- **No rule for SOL-priced buys:** these are 5% of its buys. The best rule I found (tweet link, trade this second, curve at least 30%, 5+ SOL in 5 seconds, creator with 10+ coins that filled their curve) reached only 17.5% precision, so I left it out.
- **About 10% of buys are missed overall.** Most of the rest are alt-token coins whose last trade was 1–3 seconds earlier.
- **The trigger is a bot signal.** "A trade in the same second" mostly means the same block (72% of follows land there), which a person couldn't see in time. The nearest version a person could act on is "alt-token coin, last trade at most 3 seconds ago, 3+ SOL in the last 5 seconds, curve at least 10%", at 80.9% precision and 68.0% recall.
- **Age may be inflating the numbers:** skipped coins are older on average, so part of the youth signal may come from how the sample was drawn.
- **Columns not checked:** the lead_* columns weren't available, so the share of buys right behind a specific wallet comes from the leaders tool only.
- **Risk for held-out time:** if the set of tokens that coins are priced in changes, or a new one like USDC is excluded, the rules will move with it.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| alt_launch_snipe | Priced in a non-SOL, non-USDC token, not mayhem, at most 3 s old, a trade in the same second (the dev/launch buys) | 0.9486 | 0.4743 | 10.2561 | 0.9525 | 0.481 |
| alt_live_momentum | Priced in a non-SOL, non-USDC token, not mayhem, older than 3 s, a trade in the same second and 1+ SOL bought in the last 5 s | 0.8341 | 0.412 | 9.0175 | 0.8552 | 0.3867 |
| alt_live_any | Catch-all: priced in a non-SOL, non-USDC token, not mayhem, a trade in the same second | 0.8581 | 0.9153 | 9.2773 | 0.8766 | 0.9017 |
| **any rule** | | **0.8581** | **0.9153** | 9.2773 | 0.8766 | 0.9017 |

Buys no rule explains (held-out): **0.0847**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9966, picks the bought coin 0.9716 of the time.

## Exact rules

Feature `non_sol`: 

```python
def feature(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Feature `alt_quote`: 

```python
def feature(row):
    q=row.get('coin_quote')
    return q is not None and q not in ('SOL','EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v')
```

Rule `alt_launch_snipe`: Priced in a non-SOL, non-USDC token, not mayhem, at most 3 s old, a trade in the same second (the dev/launch buys)

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    a=row.get('coin_age_s')
    return row.get('alt_quote') and not row.get('coin_mayhem') and a is not None and a<=3 and s is not None and s<1
```

Rule `alt_live_momentum`: Priced in a non-SOL, non-USDC token, not mayhem, older than 3 s, a trade in the same second and 1+ SOL bought in the last 5 s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    a=row.get('coin_age_s')
    return row.get('alt_quote') and not row.get('coin_mayhem') and a is not None and a>3 and s is not None and s<1 and (row.get('tape_sol_in_5s') or 0)>=1
```

Rule `alt_live_any`: Catch-all: priced in a non-SOL, non-USDC token, not mayhem, a trade in the same second

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return row.get('alt_quote') and not row.get('coin_mayhem') and s is not None and s<1
```

