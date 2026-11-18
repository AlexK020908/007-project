# Playbook: truno

Made by: agent, without offchain columns. 26 turns, $1.29.

## What the agent found

### In one sentence
truno is a momentum buyer: it buys a new coin seconds after launch, once it is already 15–99% up the bonding curve and drawing a crowd, and favours coins made with third-party launch tools by creators whose coins it has bought before. It does not copy a fixed list of wallets.

### The coins it buys
- **The curve is already moving.** It never buys a coin that is still flat. 97% of its buys were 15–99% of the way up the curve and not yet graduated, vs 15% of skipped coins. Market cap was above 40 SOL for 93% of buys vs 18% of skipped coins. Bought coins sat at a median of 49% curve progress and about 70 SOL market cap. Skipped coins sat at a median of 1.6%.
- **Creators it returns to.** 72% of its buys came from a creator whose coins it had bought before, vs 13% of skipped coins. For 49% of buys it had bought 5 or more of that creator's coins, vs 6%. These creators launch a lot: 47% of buys came from creators with more than 290 earlier coins, vs 23%. 75% had 5 or more earlier coins reach 5×, vs 31%.
- **Third-party launch tool.** 83% of buys were not made on pump.fun's own site (ipfs.io), vs 33% of skipped coins:
  - metadata.j7tracker.io: 46% of buys vs 16%
  - meta.uxento.io: 16% vs 5%
  - fast-ipfs.com: 4.3% vs 0.3%; 58% of the coins it was offered from this tool were bought
  - ipfs.io: only 16% of buys vs 66%
- **Creator buys big at launch.** The creator spent at least 1 SOL in its own launch block for 92% of buys vs 33% of skipped coins, and 3 SOL or more for 76% vs 20%.
- **Busy launch.** 71% of buys had 5 or more buys in the first second, vs 17%. 79% had more than 7.4 SOL spent in that second, vs 20%. 79% had 2 or more launch snipers, vs 22%.
- **Bots already waiting.** 67% of buys had 10 or more wallets with failed transactions on the coin, vs 8%.
- **Known wallets already in.** At least one wallet from the known list had bought before it in 23% of buys, vs 1.5%.
- **Never mayhem mode.** 0% of buys vs 30% of skipped coins.
- **Priced in SOL.** 91.5% of buys vs 91.7% of skipped coins, so no difference overall. It almost never buys USDC-priced coins (0.2% vs 3.5%).

### Who it copies
It does not follow a fixed list of wallets. It buys into a burst of trading.
- **Rate is tiny for everyone.** It bought right after only 0.01% of all 0.5+ SOL buys. The rate does not rise with size: lift is 1.1 for 0.5–2 SOL buys, 0.6 for 2–5 SOL and 0.2 for 5+ SOL. Big buys on PumpSwap barely move it (lift 0.28). Big buys on the SOL-priced bonding curve do somewhat more (lift 2.3).
- **Top leaders are small fractions.** None of the wallets it followed most stands out as a real leader:
  - 64hP97Bw…4AEz: 64 follows of 101k big buys (lift 5.4)
  - sssssDdM…xe7d: 44 follows of 124k (lift 3.0)
  - omegoMAe…8XAfq: 40 follows of 103k (lift 3.3)
  - 5Gzm9fTN…TF: 18 follows of 4.3k (lift 36). This is the highest rate, but still only 0.4%.
  - None of them is a named wallet.
- **It does land close behind other buys.** 80% of its buys came within 4 blocks of the previous buy, vs 20% for skipped coins.
- **Same-block buys (a bot signal).** 26% of buys had another buy just ahead of it in the same block, vs 3% of skipped coins. On average it was about 400 places behind in that block. A person could not see these in time, so this is evidence of a bot riding the order flow, not copying anyone in particular.
- **Earlier follows help a little.** The biggest buy in the 2 seconds before was by a wallet it had followed before in 18% of buys, vs 1% of skipped coins.

### When it buys
- **Very young coins.** Median age is 16 seconds vs 33 for skipped coins, and 48% of buys come in the first 15 seconds.
- **In the middle of a rush:**
  - 72% of buys had 8 or more buys in the last 5 seconds, vs 7%.
  - Median of 47 buyers in the last 30 seconds, vs 2.
  - 67% had a trade in the very same second.
- **Sweet spot.** Among coins already moving, the most likely buys sit at 40–60% curve progress, 60–100 SOL market cap, and 1–2× above the first price. The rise has not finished: the price is 15–30% below its peak.
- **The creator has often already sold.** Among moving coins, the creator held 0% in 48% of buys vs 29% of skipped coins.
- **No time-of-day pattern** (UTC hour bins were flat).

### What it avoids
- Coins with no momentum: below 2% of curve progress, no buys in the last 5 seconds, 1 holder or fewer.
- Coins that have already graduated to PumpSwap: 0.4% of buys vs 12.5% of skipped coins that were otherwise moving.
- Mayhem-mode coins and USDC-priced coins.
- Coins made on pump.fun's own site (ipfs.io) by brand-new creators with a small dev buy.
- Coins where the creator still holds more than 7% (8% of buys vs 29%, among moving coins).

### Traits that don't matter
- **No effect:** name and ticker length, metas (meta_similar_1h), vamps (vamp_rising_similar), same-ticker trends, create kind (v1/v2), hour of day, how long since its last buy.
- **Not tested:** socials (Twitter link type, website, telegram, description). Those fields were not in the data I could see.
- **Names themselves:** the examples I looked at were mostly fresh news or trend names ("GLITCH", "Memeless", "Make Memes Great Again"), often with near-identical copies launched minutes earlier. No theme stood out.

### The playbook
| Sign | Points | Buys | Skipped |
|---|---|---|---|
| Curve progress 15–99%, still on the curve | 3 | 97% | 15% |
| Wallet bought this creator's coins before | 2 | 72% | 13% |
| Curve progress 30–90% | 1 | 84% | 8% |
| 25+ buyers in the last 30 s | 1 | 78% | 7% |
| 10+ buys in the last 5 s | 1 | 68% | 6% |
| Made with a third-party tool (not ipfs.io or googleapis) | 1 | 83% | 33% |
| 10+ wallets with failed transactions | 1 | 67% | 8% |
| Traded in the last 1 s | 1 | 94% | 29% |
| Smart money in: a known wallet bought, or the biggest buy in the last 2 s is from a wallet it has followed (partly a same-block signal) | 1 | 37% | 2% |
| Creator bought 1+ SOL at launch | 1 | 92% | 33% |
| Coin is 20 s old or younger | 1 | 57% | 31% |
| Creator now holds under 5% | 1 | 88% | 91% |

- **Thresholds:** a coin judged alone counts as a buy at 10 points or more (out of 15). In one-pick mode the playbook takes the top-scoring coin of the moment if it has 7 or more; ties go to the coin with more holders.
- **Validation, each coin alone:** precision 0.69, recall 0.83, F1 0.754. The simple checklist scored 0.741.
- **Validation, one pick per moment:** precision 0.84, recall 0.83, F1 0.837. The simple checklist scored 0.822.
- **Submitted:** this checklist went in as final. The score on held-out time comes back separately and is not shown here.

### Left unexplained and caveats
- **Several moving coins at once.** In about 15% of moments the playbook picks another moving coin. XGBoost gets the bought coin in only about 39% of those, so much of the remaining choice looks close to random. The playbook's wrong picks had somewhat fewer failed-transaction wallets and fewer launch buyers.
- **Missed buys.** The buys it misses are quieter: median 23 buyers in 30 s vs 51 for the ones it catches. Many are 1–10 seconds old, from a creator it has bought before, with a 3–12 SOL dev buy. That suggests the wallet also watches favoured creators directly and doesn't wait for the crowd.
- **Two signs only work in combination.** "Creator under 5%" doesn't separate buys from skipped coins on its own (88% vs 91%), and "creator under 1%" was tried and did nothing. The 5% sign helps only together with the curve signs, so it may be fragile.
- **Age needs care.** Skipped coins tend to be older, so the "20 s or younger" sign partly just reflects how the skipped coins were sampled.
- **Same-block dependence.** The "smart money" sign leans partly on trades in the same block, which only a bot can see in time.
- **Creator history may not carry over.** The "bought this creator before" count only covers the collected window, so it may weaken when the creators it favours change.

## How the playbook scores on held-out time

Scored on 13721 rows (1249 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| curve_moving (3 points) | curve progress 15-99%, still on curve | 0.3923 | 0.9688 | 4.3102 | 0.4016 | 0.9644 |
| curve_sweet (1 point) | curve progress 30-90% | 0.5081 | 0.8239 | 5.5823 | 0.5344 | 0.8301 |
| crowd_30s (1 point) | 25+ buyers in last 30s | 0.5022 | 0.7278 | 5.5171 | 0.524 | 0.7664 |
| buys_5s (1 point) | 10+ buys in last 5s | 0.5417 | 0.6293 | 5.9508 | 0.5311 | 0.6515 |
| creator_repeat (2 points) | wallet bought this creator's coins before | 0.387 | 0.791 | 4.2514 | 0.3641 | 0.737 |
| third_party_tool (1 point) | launched via third-party tool (not ipfs.io) | 0.2129 | 0.8615 | 2.3384 | 0.2066 | 0.8405 |
| waiters (1 point) | 10+ wallets with failed txs | 0.4453 | 0.5669 | 4.8917 | 0.4693 | 0.6447 |
| active_now (1 point) | traded within last 1s | 0.2472 | 0.9151 | 2.7161 | 0.2445 | 0.9292 |
| smart_money_in (1 point) | a known wallet already bought, or the biggest buy in last 2s is by a wallet it has followed before | 0.5368 | 0.3563 | 5.897 | 0.6283 | 0.3503 |
| dev_backed (1 point) | creator bought 1+ SOL at launch | 0.2276 | 0.8999 | 2.5001 | 0.218 | 0.9178 |
| fresh (1 point) | coin 20s old or younger | 0.1544 | 0.5757 | 1.6961 | 0.1566 | 0.5623 |
| dev_sold (1 point) | creator now holds under 5% (sold its launch bag) | 0.0838 | 0.8407 | 0.9205 | 0.0894 | 0.8776 |
| **a score of 10 or more** | | **0.6832** | **0.8479** | 7.5056 | 0.6782 | 0.855 |
| **one pick per moment** | the top score of the moment, if 7 or more, ties to the higher holders | **0.8298** | **0.8239** | 9.1163 | 0.8448 | 0.8409 |

A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.

Buys no rule explains (held-out): **0.1521**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9844, picks the bought coin 0.8751 of the time.

## Exact rules

Feature `leader_in_30s`: 

```python
L=set(['64hP97Bwr5PubotcTeGgfhkFrGiLVVxT2kVo9M9b4AEz','sssssDdMNAWKingjpEojkTNdVuZrBe7FsJLaGtexe7d','omegoMAe1AMY5MFKQQr3JwXVy8F4eCvmBAfcpo8XAfq','3N1KKNyjKBxmRN66zF2jZwdtLaR8D3zXcAgKvuuFAdiS','5Gzm9fTNNcxZz196b68REdqzJyvdqzZBARHuGtrVMVTF','CCCCQCrL6zVjnDeucDzcxJgxAs5ahNmrhw1CDexPhqrd','GVVP8N7jnxgr3QdtR461bsuCNNQmuNu4DBW2Ab4tzKVp','3szi2KjGLWKeTYNx8nAGDw6mnJev5vJBxo9dCgb7gofy','Gku8cuthhvfoPoG18rg1EULt58xB7j1fgPoifJcyh411','5nsDhZRGdxtWFDdBbexvYUEh59EeFKpsRCH75mRkywjn','CFt926D6bJSFKFt34VJDTAqrPRMLQJVLA5vP1oeL3GTt','9999huSCf6QpepPHQVFLZ9smhsbwkV4XWPLboiy9qqRj'])
def feature(row):
    s=(row.get('who_buyers_30s') or '')+' '+(row.get('who_first_buyers') or '')
    return sum(1 for w in L if w in s)
```

Feature `creator_bought_bin`: 

```python
def feature(row):
    v=row.get('creator_coins_bought_before') or 0
    return 0 if v<1 else (1 if v<5 else 2)
```

Feature `youth`: 

```python
def feature(row):
    v=row.get('coin_age_s')
    return None if v is None else -v
```

Rule `curve_moving`: curve progress 15-99%, still on curve

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and 0.15<=v<0.99 and not row.get('tape_on_amm')
```

Rule `curve_sweet`: curve progress 30-90%

```python
def rule(row):
    v=row.get('tape_curve_progress')
    return v is not None and 0.3<=v<0.9
```

Rule `crowd_30s`: 25+ buyers in last 30s

```python
def rule(row):
    v=row.get('tape_buyers_30s')
    return v is not None and v>=25
```

Rule `buys_5s`: 10+ buys in last 5s

```python
def rule(row):
    v=row.get('tape_buys_5s')
    return v is not None and v>=10
```

Rule `creator_repeat`: wallet bought this creator's coins before

```python
def rule(row):
    v=row.get('creator_coins_bought_before')
    return v is not None and v>=1
```

Rule `third_party_tool`: launched via third-party tool (not ipfs.io)

```python
def rule(row):
    return row.get('coin_launch_host') not in ('ipfs.io','storage.googleapis.com')
```

Rule `waiters`: 10+ wallets with failed txs

```python
def rule(row):
    v=row.get('waiters_failed_wallets')
    return v is not None and v>=10
```

Rule `active_now`: traded within last 1s

```python
def rule(row):
    v=row.get('tape_secs_since_last_trade')
    return v is not None and v<=1
```

Rule `smart_money_in`: a known wallet already bought, or the biggest buy in last 2s is by a wallet it has followed before

```python
def rule(row):
    a=row.get('who_known_buyers') or 0
    b=row.get('lead_big_wallet_followed') or 0
    return a>=1 or b>=1
```

Rule `dev_backed`: creator bought 1+ SOL at launch

```python
def rule(row):
    v=row.get('launch_dev_buy_sol')
    return v is not None and v>=1
```

Rule `fresh`: coin 20s old or younger

```python
def rule(row):
    v=row.get('coin_age_s')
    return v is not None and v<=20
```

Rule `dev_sold`: creator now holds under 5% (sold its launch bag)

```python
def rule(row):
    v=row.get('holders_creator_share')
    return v is not None and v<0.05
```

