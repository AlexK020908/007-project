# Playbook: cented

Made by: agent. 15 turns, $0.61.

## What the agent found

### In one sentence
cented is a momentum buyer of brand-new launches: it buys coins under 10 seconds old that came from a third-party launch tool (mostly J7 Tracker) with a link to a specific tweet, where the creator put in a big dev buy and 5+ SOL poured in during the first seconds. It often buys from creators it has bought before, and it doesn't follow any fixed list of wallets.

### The coins it buys
- **Heavy buying right at launch:** 10+ SOL bought in the first 5 seconds in 68% of its buys vs 21% of skipped coins (under 0.13 SOL: 0.7% vs 27%). 7+ outside buyers in those 5 seconds: 56% vs 18%.
- **Big dev buy:** the creator spent 3+ SOL in its own launch block in 60% vs 21%, and under 0.67 SOL in only 7% vs 54%.
- **Tweet link:** 85% of buys link a specific tweet vs 43% of skipped; no Twitter link at all is 6% vs 42%. The tweet is usually fresh: under 33 seconds old at launch in 56% vs 20%. One tweet author, Trencherbill77, accounts for 4.6% of buys vs 0.1% of skipped (81% of its coins bought).
- **Third-party launch tool:** 84% vs 38%. J7 Tracker (metadata.j7tracker.io) alone is 53% vs 18%, and 23% of the J7 coins on offer got bought. Pump.fun's own site (ipfs.io) is only 16% vs 61%. Smaller tools (rapidlaunch, md.sdfgsdfsdf.uk, launchblitz, uxento) are each mildly favoured.
- **Creators it already knows:** it had bought 1+ earlier coins from the creator in 69% vs 19%, and 13+ in 33% vs 5%. These creators are prolific and successful: 13+ coins that filled their curve in 38% vs 11%, and 333+ earlier launches in 54% vs 24%.
- **Snipers in the launch block:** 1+ sniper in 88% vs 39%.
- **Price token:** non-SOL quotes are slightly favoured (21% vs 11%), for example pump tokens (4.3% vs 1.7%) and SPCX (2.1% vs 0.7%). USDC is avoided (0.7% vs 2.6%).
- **Cashback launches:** 31% vs 17%.

### Who it copies
It doesn't run a copy list:
- **Follow rate:** across 42M big buys (0.5+ SOL) by other wallets, it bought right after only 0.05% of them. That rate is flat by size: lift 0.89 for 0.5–1 SOL, 1.15 for 1–2, 1.07 for 2–5 and 0.82 for 5+ SOL.
- **Wallets with high lift, but few follows:**
  - 8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU: 56 follows out of 552 big buys (10%, lift 205).
  - 4cTuSjRo…ZbhR: 81 out of 5,221 (1.6%).
  - GpWzQoGQ…Zu18g: 77 out of 4,927 (1.6%).
  - 8VY2NwpC…oDrK: 48 out of 2,654 (1.8%).
  - The top five such wallets together sit behind only 0.6% of its buys.
- **Known wallets:** fhbh_copybot, 9qz7, decu or truno had already bought in 9% of buys vs 1.5% of skipped coins. That fits with them chasing the same hot launches.
- **How close behind it lands:**
  - 19.5% of buys land in the same block right behind another buy (vs 3.8% of skipped coins), usually hundreds of places back.
  - 40% land within 1 block of the previous buy (vs 10%).
  - 45% come within 2 seconds of a 1+ SOL buy (vs 4%).
- **What that means:** this looks like a bot reacting to activity on the coin, not copying named wallets. The same-block evidence is bot-speed and a person couldn't see it in time.

### When it buys
- **Age:** very early. 74% of buys are on coins 9 seconds old or less, vs 21% of skipped coins; the median bought coin is about 4 seconds old.
- **Recent buying:** 3.4+ SOL bought in the last 5 seconds in 78% vs 9%, and 7+ buys in the last 5 seconds in 57% vs 9%.
- **Market cap and curve:** market cap is already over 40 SOL in 75% vs 20%, and curve progress over 14% in 83% vs 19%.
- **Late buys:** about 11% of buys are on coins older than 30 seconds. These are runners still taking in big money: 5+ SOL in the last 30 seconds in 92% of buys on coins over 20 seconds old. A quarter of those late buys are coins that had already graduated to PumpSwap (25% vs 1.8%).

### What it avoids
- **Mayhem-mode coins:** essentially never bought (0.02% of buys vs 26% of skipped).
- **Quiet coins:** coins with nothing bought in the last 5 seconds are 6% of buys vs 58% of skipped.
- **Pump.fun-site launches with no socials:** no Twitter link is 6% vs 42%.
- **Tiny dev buys:** a dev buy under 0.1 SOL is 3% vs 27%.
- **Long descriptions:** over 42 characters in 6% vs 16%.
- **Telegram links:** almost never present on its buys (0.3% vs 1.8%).

### Traits that don't matter
Name and ticker length, name themes and metas (meta_similar, same-ticker trends), vamps (vamp_rising_similar and similarity are about even), websites, create kind (v1/v2), and copying any particular wallet (lead_prev_wallet_followed is 32% vs 30%).

### The playbook
The five rules together: precision 50%, recall 76.5%, lift 5.4. 23.5% of buys are left unexplained.
- **A. Fresh heavy launch** (precision 58%, recall 54%): not mayhem, coin 10 seconds old or less, creator dev buy of 1+ SOL, and 5+ SOL bought in the last 5 seconds.
- **B. Tool plus tweet, early** (precision 54%, recall 54%): third-party launch tool, links a specific tweet, coin 15 seconds old or less, and 2+ SOL in the last 5 seconds.
- **C. Repeat creator** (precision 58%, recall 43%): it has bought 3+ earlier coins from this creator, coin 20 seconds old or less, and 1+ SOL in the last 5 seconds.
- **D. Runner** (precision 49%, recall 7%): coin older than 20 seconds, market cap of 100+ SOL, 3+ SOL in the last 5 seconds, and either a tweet link or already graduated.
- **E. Behind a big buy** (precision 57%, recall 35%): a 1+ SOL buy in the last 2 seconds, coin 20 seconds old or less, Twitter link present, not mayhem. This rule uses timing at near-block level, so it fits a bot better than a person.

### Left unexplained and caveats
- **What's missed:** 23.5% of buys fit no rule. These are mostly quieter early coins with small or no dev buys on pump.fun's own site, plus a scatter of late buys.
- **Ceiling:** XGBoost reaches AUC 0.96 using everything but only 0.89 on launch-profile columns alone. The live trigger (SOL in the last 5 seconds, curve progress) carries much of the signal.
- **Age bias:** skipped coins skew older, so part of the "under 10 seconds" effect is just sampling. Within the profile, though, age still separates strongly: 47% bought at 2–10 seconds vs 4% at 20–60 seconds.
- **Repeat-creator rule:** rule C depends on the wallet's own buying history, so it carries over only while the same prolific creators keep launching.
- **Same-block signals:** these are bot-speed evidence, not something a person could act on in time.
- **Held-out result:** the playbook has been submitted, but the held-out score isn't shown here; every number above is from the training part.

## How the playbook scores on held-out time

Scored on 13888 rows (1266 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| A_fresh_heavy | age<=10s, dev buy>=1, 5+ SOL in last 5s | 0.6111 | 0.4866 | 6.7039 | 0.5799 | 0.5439 |
| B_fresh_tool_tweet | third-party tool + tweet, age<=15, 2+ SOL last 5s | 0.5792 | 0.4739 | 6.3533 | 0.5427 | 0.5375 |
| C_repeat_creator | creator it bought 3+ before, age<=20, 1+ SOL last 5s | 0.6082 | 0.4107 | 6.6718 | 0.5782 | 0.4275 |
| D_runner | older than 20s, mcap>=100, 3+ SOL last 5s, tweet link or graduated | 0.5944 | 0.0845 | 6.521 | 0.4884 | 0.0677 |
| F_big_buy_behind | 1+ SOL buy in the last 2s, age<=20, twitter link present | 0.5716 | 0.312 | 6.2708 | 0.5652 | 0.3504 |
| **any rule** | | **0.5311** | **0.7346** | 5.8264 | 0.5004 | 0.765 |

Buys no rule explains (held-out): **0.2654**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9701, picks the bought coin 0.8112 of the time.

## Exact rules

Feature `age_bucket`: 

```python
def feature(row):
    a=row.get('coin_age_s')
    if a is None: return None
    for t in [2,4,6,10,20,60,300]:
        if a<=t: return t
    return 999
```

Feature `third_party_tool`: 

```python
def feature(row):
    h=row.get('coin_launch_host') or ''
    return h not in ('ipfs.io','storage.googleapis.com')
```

Feature `base_profile`: 

```python
def feature(row):
    return (not row.get('coin_mayhem')) and (row.get('launch_sol_in_5s') or 0)>=3 and (row.get('launch_dev_buy_sol') or 0)>=0.7
```

Feature `covered_v1`: 

```python
def feature(row):
    a=row.get('coin_age_s') or 999
    s5=row.get('tape_sol_in_5s') or 0
    m=not row.get('coin_mayhem')
    r1= m and row.get('third_party_tool') and row.get('info_twitter_kind')=='tweet' and (row.get('launch_dev_buy_sol') or 0)>=1 and a<=10 and s5>=3
    r2= m and a<=10 and s5>=5 and (row.get('launch_dev_buy_sol') or 0)>=1
    r3= (row.get('creator_coins_bought_before') or 0)>=3 and a<=20 and s5>=1
    return bool(r1 or r2 or r3)
```

Feature `behind_within_1slot`: 

```python
def feature(row):
    s=row.get('lead_prev_slots_before')
    if s is None: return None
    return s<=1
```

Feature `big_lead_1sol_2s`: 

```python
def feature(row):
    return (row.get('lead_big_sol') or 0)>=1
```

Feature `top_leader`: 

```python
L={'8cmGffUSgwt4k7hNbBBAaY7tXW1M8AHPB2YHUYdZE1aU','4cTuSjRoxbqdiN1UcfnMtVUQtB6DSRDVtcCZUXLEhZbr','GpWzQoGQRY5Lcb4NTeZvb2HjCcG5y8Wy46TBejzZu18g','niggerd597QYedtvjQDVHZTCCGyJrwHNm2i49dkm5zS','8VY2NwpCAgeeZNpPxzyhJ64QA7py81v7qi6Y2pd8oDrK'}
def feature(row):
    return row.get('lead_prev_wallet') in L or row.get('lead_big_wallet') in L
```

Rule `A_fresh_heavy`: age<=10s, dev buy>=1, 5+ SOL in last 5s

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (row.get('coin_age_s') or 999)<=10 and (row.get('tape_sol_in_5s') or 0)>=5 and (row.get('launch_dev_buy_sol') or 0)>=1
```

Rule `B_fresh_tool_tweet`: third-party tool + tweet, age<=15, 2+ SOL last 5s

```python
def rule(row):
    return (not row.get('coin_mayhem')) and row.get('third_party_tool') and row.get('info_twitter_kind')=='tweet' and (row.get('coin_age_s') or 999)<=15 and (row.get('tape_sol_in_5s') or 0)>=2
```

Rule `C_repeat_creator`: creator it bought 3+ before, age<=20, 1+ SOL last 5s

```python
def rule(row):
    return (row.get('creator_coins_bought_before') or 0)>=3 and (row.get('coin_age_s') or 999)<=20 and (row.get('tape_sol_in_5s') or 0)>=1
```

Rule `D_runner`: older than 20s, mcap>=100, 3+ SOL last 5s, tweet link or graduated

```python
def rule(row):
    return (row.get('coin_age_s') or 0)>20 and (row.get('tape_sol_in_5s') or 0)>=3 and (row.get('tape_mcap_sol') or 0)>=100 and (row.get('info_twitter_kind')=='tweet' or row.get('tape_on_amm'))
```

Rule `F_big_buy_behind`: 1+ SOL buy in the last 2s, age<=20, twitter link present

```python
def rule(row):
    return (not row.get('coin_mayhem')) and (row.get('lead_big_sol') or 0)>=1 and (row.get('coin_age_s') or 999)<=20 and row.get('info_twitter_kind') in ('tweet','profile')
```

