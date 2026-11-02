# Playbook: 5yrg

Made by: agent. 17 turns, $0.75.

## What the agent found

I've submitted the playbook. Wallet 5yrg doesn't buy fresh launches. It buys a coin after the coin has caught on and is trading right then, and it reacts to big buys in general rather than copying a fixed set of wallets. The playbook catches 57% of its buys, and 45% of the coins it flags were bought (precision 0.45), against a base rate of about 9%. All figures below are from the training part (553 buys, 5,530 skipped coins).

### In one sentence
5yrg buys pump.fun coins that already have 50+ holders and a market cap above 70 SOL. It prefers coins whose creator has filled a curve before, that came from a tweet link or a third-party launch tool, and that are being bought heavily at that moment; it never buys mayhem coins or coins where the creator bought out most of the curve at launch.

### The coins it buys
- **Already has a crowd:** 76% of its buys had 43+ holders vs 20% of skipped coins. Only 3% had 5 or fewer holders, vs 56% of skipped coins.
- **Market cap and curve progress:** 67% of buys were above 70 SOL market cap vs 21% of skipped coins. 63% had the curve more than 55% done vs 21%. 35% had already moved to PumpSwap vs 15%. Price was up more than 2.2x from the first trade in 67% of buys vs 21%.
- **Never mayhem:** 0% of buys vs 22% of skipped coins.
- **No buyout by the creator at launch:** in a few cases the creator bought most of the curve itself (around 85 SOL; the largest holder then owns about 79% and the top 10 own over 80%). Among coins with 50+ holders and recent buying, just 1.5% of buys look like this vs 38% of skipped coins. Coins where the creator bought more than 12 SOL at launch: 5% of buys vs 36%.
- **Creator has a track record:** 54% of buys came from a creator with at least one earlier coin that filled its curve, vs 38% of skipped coins. In the playbook's pool of coins this is the strongest single signal: 55% of those coins get bought.
- **Creator's own launch buy of 1–3 SOL:** 38% of buys vs 23%. Under 0.1 SOL: 10% vs 28%.
- **Twitter link:** a link to a specific tweet in 56% of buys vs 38% of skipped coins; a community link 2.3% vs 0.6%; no Twitter link 22% vs 41%.
- **Launch tool:** coins made with third-party tools are favoured. J7 Tracker: 24% of buys vs 14%. Uxento: 8% vs 5%. RapidLaunch: 2.7% vs 1.4%. pump.fun's own site (ipfs.io): 49% vs 66%.
- **Early buyers:** snipers in the launch block in 70% of buys vs 51%. A known wallet already in: 24% vs 6%. 25% of buys came from a creator whose coins this wallet had bought before, vs 11%.
- **What it's priced in:** mostly SOL (82% vs 88%). It leans towards coins priced in the PUMP token (5.1% vs 2.2%) and almost never buys USDC-priced coins (0.2% vs 2.6%).

### Who it copies
It doesn't copy a fixed list of wallets.
- **How close behind:** 13.6% of its buys land in the same block as another wallet's buy, about 314 places behind it, and another 15.6% land in the next block. That is roughly 29% within one block. This is about what you'd expect from buying coins that are being traded heavily.
- **No favourite wallets:** it followed 976 different wallets at least once. Its largest repeats are small:
  - 2UtpXJ7Z…7ouT: 10 of 171 big buys (5.9%)
  - 7cE28kTT…vNdn: 6 of 125 (4.8%)
  - EuWqGoYk…oocS: 3 of 28
  - CseedJMV…BAw: 3 of 47
  
  None of them has a name in the known-wallets list. Only 4% of buys came right after a wallet it had followed before, vs 0.6% of skipped coins.
- **It reacts to size:** how often it follows a big buy barely changes from 0.5 to 5 SOL (0.9–1.0x the average). Above 5 SOL the rate jumps to 2.5x, and mostly on PumpSwap. In its candidate set, a buy of 5+ SOL in the 2 seconds before means 76% of those coins get bought; 1+ SOL means 35–46%.

### When it buys
- **While a coin is busy:** at least one buy in the last 5 seconds in 71% of its buys vs 30%. A trade within the last second in 61% vs 25%.
- **Money flowing in:** more than 3.8 SOL bought in the last 30 seconds in 62% of buys vs 16%.
- **Price moving:** the price had moved up or down more than 3% in the last 30 seconds in 67% of buys vs 41%. It isn't only chasing rises.
- **Market cap 80–1,000 SOL:** among coins with 50+ holders, 38–42% of these get bought, vs 22% above 1,000 SOL.
- **Older coins:** 54% of buys were older than 13 minutes vs 22% of skipped coins. Only 6% were under a minute old vs 27%.
- **Time of day doesn't matter.**

### What it avoids
- Mayhem coins (0 buys).
- Coins with under 5 holders and under 30 SOL market cap (only 2% of its buys).
- Coins where the creator bought out the curve at launch (the top 10 hold over 80%).
- Coins with a creator launch buy above about 10 SOL.
- Quiet coins with no trade for over 28 seconds (5% of buys vs 26%).
- USDC-priced coins.
- Obvious copies of a coin already taking off: copies with 3+ similar names that had taken off made up 2.3% of buys vs 9.2% of skipped coins.

### Traits that don't matter
Name and ticker length or style, telegram, website, description length, the creator's launch count in the last 24 hours, the creator's current share, the share snipers got, metas (same-name waves only slightly favoured), hour of day, and its own recent buying pace.

### The playbook
Every rule also requires: not a mayhem coin, 50+ holders, and top 10 holding under 80%.
1. **Proven creator, live:** the creator has at least one earlier coin that filled its curve, and there was a trade in the last 2 seconds. Precision 0.55, recall 35%.
2. **Tweet or third-party tool, live:** a third-party launch tool or a tweet/community link, a creator launch buy under 10 SOL, and a trade in the last 2 seconds. Precision 0.46, recall 38%.
3. **Big buy just landed:** a buy of 1+ SOL in the last 2 seconds. Precision 0.59, recall 16%. This works as a bot reaction; part of it rests on same-block trades a person couldn't see in time.
4. **Known wallet already in:** a wallet from the known list bought earlier, and there was a trade in the last 2 seconds. Precision 0.50, recall 18%.
5. **Mid-cap runner:** market cap 80–1,000 SOL, a creator launch buy under 10 SOL, and a buy in the last 5 seconds. Precision 0.43, recall 35%.

**All five together:** precision 0.45, recall 57%, about 5x the base rate.

### Left unexplained and caveats
- **Buys the rules miss:** 43% of its buys aren't covered. 25% of all buys were on coins with fewer than 50 holders, mostly quiet coins in the 30–80 SOL market cap range. No clear profile fit them, with a best precision of about 12%.
- **Age bias:** skipped coins are a sample that skews younger, so "old, big coin" partly reflects how the sample was built. Inside the 50+ holder pool, age barely matters (25–32% of each age band bought).
- **Possible pump.fun change:** the creator-buyout pattern (an 85 SOL launch buy) may be a one-off pump.fun mechanic. If that kind of coin stops appearing, the top-10 filter will matter less.
- **Model ceiling:** a model trained on all the columns (XGBoost) reached AUC 0.925, so readable rules leave some signal behind. Most of the model's weight is on how many holders a coin has and how far its price has run.

## How the playbook scores on held-out time

Scored on 3872 rows (352 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_proven_creator_hot | creator had 1+ earlier coin fill its curve; 50+ holders; top10<80%; a trade in the last 2s | 0.6 | 0.2812 | 6.6 | 0.552 | 0.3454 |
| R2_tool_or_tweet_hot | third-party launch tool or tweet/community link; 50+ holders; top10<80%; dev buy<10; trade in last 2s | 0.5365 | 0.3551 | 5.9013 | 0.4573 | 0.3779 |
| R3_big_buy_react | a 1+ SOL buy in the last 2s on a coin with 50+ holders, top10<80% | 0.6 | 0.1193 | 6.6 | 0.5931 | 0.1555 |
| R4_known_wallet_in | a known wallet already bought; 50+ holders; top10<80%; trade in last 2s | 0.6172 | 0.2244 | 6.7891 | 0.5025 | 0.1808 |
| R5_mid_cap_runner | mcap 80-1000 SOL, 50+ holders, top10<80%, dev<10, buy in last 5s | 0.4139 | 0.2869 | 4.5533 | 0.4263 | 0.3454 |
| **any rule** | | **0.4711** | **0.5085** | 5.1816 | 0.4526 | 0.5696 |

Buys no rule explains (held-out): **0.4915**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9116, picks the bought coin 0.6307 of the time.

## Exact rules

Feature `holders_b`: 

```python
def feature(row):
    h=row.get('holders') or 0
    for t in [5,20,50,100,200,500]:
        if h<t: return '<%d'%t
    return '500+'
```

Feature `mcap_b`: 

```python
def feature(row):
    h=row.get('tape_mcap_sol') or 0
    for t in [30,50,80,150,300,1000]:
        if h<t: return '<%d'%t
    return '1000+'
```

Feature `age_b`: 

```python
def feature(row):
    h=row.get('coin_age_s') or 0
    for t in [30,120,300,900,1800,3600,14400]:
        if h<t: return '<%d'%t
    return '14400+'
```

Feature `buys5_b`: 

```python
def feature(row):
    h=row.get('tape_buys_5s') or 0
    for t in [1,3,5,10,20]:
        if h<t: return '<%d'%t
    return '20+'
```

Feature `lead_gap`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return 'none'
    if s==0: return 'same'
    if s<=1: return 'next'
    if s<=5: return '2-5'
    if s<=20: return '6-20'
    return '20+'
```

Feature `big_lead_b`: 

```python
def feature(row):
    s=row.get('lead_big_sol')
    if s is None: return 'none'
    for t in [0.1,0.5,1,2,5]:
        if s<t: return '<%s'%t
    return '5+'
```

Rule `R1_proven_creator_hot`: creator had 1+ earlier coin fill its curve; 50+ holders; top10<80%; a trade in the last 2s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return not row.get('coin_mayhem') and (row.get('creator_prior_completed') or 0)>=1 and (row.get('holders') or 0)>=50 and (row.get('holders_top10_share') or 0)<0.8 and s is not None and s<=2
```

Rule `R2_tool_or_tweet_hot`: third-party launch tool or tweet/community link; 50+ holders; top10<80%; dev buy<10; trade in last 2s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    h=row.get('coin_launch_host')
    prof=(h and h!='ipfs.io') or row.get('info_twitter_kind') in ('tweet','community')
    return not row.get('coin_mayhem') and prof and (row.get('holders') or 0)>=50 and (row.get('holders_top10_share') or 0)<0.8 and (row.get('launch_dev_buy_sol') or 0)<10 and s is not None and s<=2
```

Rule `R3_big_buy_react`: a 1+ SOL buy in the last 2s on a coin with 50+ holders, top10<80%

```python
def rule(row):
    return not row.get('coin_mayhem') and (row.get('lead_big_sol') or 0)>=1 and (row.get('holders') or 0)>=50 and (row.get('holders_top10_share') or 0)<0.8
```

Rule `R4_known_wallet_in`: a known wallet already bought; 50+ holders; top10<80%; trade in last 2s

```python
def rule(row):
    s=row.get('tape_secs_since_last_trade')
    return not row.get('coin_mayhem') and (row.get('who_known_buyers') or 0)>=1 and (row.get('holders') or 0)>=50 and (row.get('holders_top10_share') or 0)<0.8 and s is not None and s<=2
```

Rule `R5_mid_cap_runner`: mcap 80-1000 SOL, 50+ holders, top10<80%, dev<10, buy in last 5s

```python
def rule(row):
    m=row.get('tape_mcap_sol') or 0
    return not row.get('coin_mayhem') and 80<=m<1000 and (row.get('holders') or 0)>=50 and (row.get('holders_top10_share') or 0)<0.8 and (row.get('launch_dev_buy_sol') or 0)<10 and (row.get('tape_buys_5s') or 0)>=1
```

