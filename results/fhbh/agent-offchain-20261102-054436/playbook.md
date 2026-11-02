# Playbook: fhbh

Made by: agent, without offchain columns. 12 turns, $0.54.

## What the agent found

### In one sentence
fhbh is a copy bot. It buys pump.fun coins priced in a token other than SOL (but never USDC), usually in the same block, right behind a buy of about 0.5 SOL or more. It doesn't care about the coin's name, story or launch tool. On ordinary SOL-priced coins it only follows a short list of wallets.

### The coins it buys
- **Priced in a token other than SOL:** 95% of its buys vs 15% of skipped coins. Of all such coins in the sample, 38% were bought, against 0.6% of SOL-priced ones. The main quote tokens are pumpCm… (24% of buys vs 3.7%), SPCX… (15% vs 2.0%) and a long tail of Xs…, 3NZ9…, DJTu…, A7bd… and TTWo… tokens, each bought 42–57% of the time. The one exception is USDC (EPjF…): 0.02% of its buys vs 1.4% of skipped coins, so it effectively never touches it.
- **No mayhem mode:** 100% of its buys vs 71% of skipped coins. Mayhem coins were never bought.
- **A big buy just landed:** the biggest buy in the 2 seconds before its own was 0.38 SOL or more for 92% of buys vs 6% of skipped coins. Same-block buys ahead of it added up to 0.6 SOL or more for 68% vs 0.7%.
- **Already moving:** curve past 13% for 83% of buys vs 19% of skipped coins; market cap above 37.5 SOL for 70% vs 20%. This mostly follows from it buying after money has come in, so it isn't a separate preference.
- **Big dev buy, launch snipers:** dev bought 2+ SOL at launch for 66% of buys vs 21%, and there was at least one sniper for 74% vs 38%. Among the non-SOL-priced coins alone this edge is small (dev buy 2.2–4 SOL: 35% of buys vs 19%).
- **Launch tool:** third-party tools are favoured overall (J7 Tracker 43% of buys vs 16%; pump.fun's own site 26% vs 65%). This is mostly because the non-SOL-priced coins are launched that way. Among non-SOL-priced coins only, J7 is 43% vs 38%; uxento, rapidlaunch and extraction.live are slightly favoured.
- **Creator with a track record:** among non-SOL-priced coins, the creator had 87 or more earlier coins that reached 5x for 30% of buys vs 18% of skipped coins. This is a weak signal.

### Who it copies
It copytrades, and the pattern is reacting to almost any big buy, not following a fixed list:
- **How close behind:** 98% of its buys come within 4 blocks of the previous buy, and 77% land in the same block, behind 1 to more than 1,000 other transactions (the bands are 25% at 1–27 places, 21% at 27–100, 18% at 100–243, 12% at 243+). The last trade was 0 seconds earlier for 95% of buys.
- **Not a fixed list:** it followed 8,163 different wallets at least once.
- **Market, not size:** its follow rate is 2.3% of all 0.5+ SOL buys on non-SOL-priced curve coins (13.6× the average) and about 0% on SOL-priced coins or PumpSwap. The rate barely changes with size (1–2 SOL buys 0.22%, 5+ SOL 0.09%).
- **The wallets it follows more than chance, mainly on SOL-priced coins:**
  - cented (CyaE1Vxv…): followed 80 times, rate 4.6%, lift 27, 96% in the same block
  - truno (ardinRsN…): 65 times, rate 6.0%, lift 35
  - decu (4vw54BmA…): 61 times, rate 4.7%, lift 27
  - Bi4rd5FH…: 41 times, rate 4.5%
  - 9qz7: 251 times, but rate only 1.8%, lift 11
- When cented, truno, decu or Bi4rd made the biggest recent buy on a SOL-priced coin, it bought 100% of the time (14–16 cases each).

### When it buys
- **Very young coins:** 68% of buys come in the first 9 seconds vs 22% of skipped coins.
- **The launch block:** on non-SOL-priced coins, being 2 or fewer blocks old means a 98% buy rate. Age 0 seconds was bought 100% of the time.
- **Fresh SOL coming in:** 2.5+ SOL in the last 5 seconds for 78% of buys vs 10%. 99.8% of buys had some inflow in the last 5 seconds.
- **The trigger is the next buy, not a market cap or progress level.** On non-SOL-priced coins traded in the same second, the buy rate is 85%. It rises from 73% when the lead buy is under 0.8 SOL to 95% or more when it's above.

### What it avoids
- Mayhem-mode coins (0 buys)
- USDC-priced coins
- Coins on PumpSwap
- Quiet coins: no trade for 3+ seconds means almost never bought (0.06% of buys)
- SOL-priced coins, unless a listed wallet just bought

### Traits that don't matter
I checked these on the non-SOL-priced coins and found no difference:
- Name and ticker length or style
- Metas, trends and same-ticker counts
- Vamps (names copied from a coin that already took off). Name lookups show it buys copies such as DOGECHAN and "diamond in the mud" at the same rate as anything else.
- Creator launches in the last 24 hours
- Hour of day
- Social links: there are no socials columns in the data, so I couldn't test them.

### The playbook
On the training part, the five rules together have 94% precision and 91% recall.
1. **Same-block copy (relies on same-block data, so a bot only):** a non-SOL, non-USDC coin where other buys in the same block, just ahead of it, total 0.5 SOL or more. Precision 98.5%, recall 64%.
2. **Next-block big buy:** a non-SOL, non-USDC coin where the last buy was within 2 blocks and the biggest buy in the last 2 seconds was 0.5 SOL or more. Precision 94%, recall 82%.
3. **Launch-block snipe:** a non-SOL, non-USDC coin no more than 2 blocks old. Precision 98%, recall 27%.
4. **Listed wallets on SOL-priced coins:** in the last block or so, a 0.5+ SOL buy by cented, truno, decu or Bi4rd5FH, or by a wallet it has followed 5 or more times. Precision 95%, recall 2%.
5. **Any fresh buy:** a non-SOL, non-USDC coin that traded in the same second, where the last buy was within 2 blocks and at least 0.3 SOL. Precision 96%, recall 77%.

### Left unexplained and caveats
- About 9% of buys aren't caught by any rule. Most are non-SOL-priced coins where the lead buy was small or came more than 2 blocks earlier.
- Most of the signal comes from same-block data, which only a bot can act on. Rules 1 and 3 can't be copied by hand.
- Which quote tokens exist changes over time, and new ones could appear. The rules are written as "not SOL and not USDC" so they don't depend on a fixed token list.
- The "times followed" counts were measured on the training period, so rule 4 may weaken if this bot's list of followed wallets changes.
- Skipped coins are older on average, so part of the age signal is just "younger".

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| R1_same_block_big | non-SOL non-USDC quote, buys ahead in same block total >=0.5 SOL | 0.9844 | 0.6568 | 10.6432 | 0.9849 | 0.6428 |
| R2_next_block_big | non-SOL non-USDC quote, last buy within 2 blocks, biggest buy in 2s >=0.5 SOL | 0.9478 | 0.8437 | 10.2473 | 0.942 | 0.8203 |
| R3_launch_block | non-SOL non-USDC quote, coin <=2 slots old | 0.9892 | 0.2497 | 10.6945 | 0.9824 | 0.2748 |
| R4_sol_list | SOL-quoted, biggest buy in 2s >=0.5 SOL within 1 block by a named/frequently-followed wallet | 0.9512 | 0.0213 | 10.2841 | 0.9483 | 0.0216 |
| R5_any_fresh_buy | non-SOL non-USDC quote, last trade 0s ago, last buy within 2 blocks and 0.3+ SOL | 0.9608 | 0.8038 | 10.3878 | 0.9621 | 0.7741 |
| **any rule** | | **0.9464** | **0.9175** | 10.2325 | 0.9424 | 0.9076 |

Buys no rule explains (held-out): **0.0825**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9993, picks the bought coin 0.9913 of the time.

## Exact rules

Feature `non_sol_quote`: 

```python
def feature(row):
    q=row.get('coin_quote')
    return q is not None and q!='SOL'
```

Rule `R1_same_block_big`: non-SOL non-USDC quote, buys ahead in same block total >=0.5 SOL

```python
def rule(row):
    q=row.get('coin_quote')
    if q in (None,'SOL') or q.startswith('EPjF'): return False
    return row.get('lead_prev_slots_before')==0 and (row.get('lead_same_block_sol') or 0)>=0.5
```

Rule `R2_next_block_big`: non-SOL non-USDC quote, last buy within 2 blocks, biggest buy in 2s >=0.5 SOL

```python
def rule(row):
    q=row.get('coin_quote')
    if q in (None,'SOL') or q.startswith('EPjF'): return False
    s=row.get('lead_prev_slots_before')
    return s is not None and s<=2 and (row.get('lead_big_sol') or 0)>=0.5
```

Rule `R3_launch_block`: non-SOL non-USDC quote, coin <=2 slots old

```python
def rule(row):
    q=row.get('coin_quote')
    if q in (None,'SOL') or q.startswith('EPjF'): return False
    a=row.get('coin_age_slots')
    return a is not None and a<=2
```

Rule `R4_sol_list`: SOL-quoted, biggest buy in 2s >=0.5 SOL within 1 block by a named/frequently-followed wallet

```python
L={'CyaE1VxvBrahnPWkqm5VsdCvyS2QmNht2UFrKJHga54o','ardinRsN1mNYVeoJWTBsWeYeXvuR9UUDGMsCDKpb6AT','4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9','Bi4rd5FH5bYEN8scZ7wevxNZyNmKHdaBcvewdPFxYdLt'}
def rule(row):
    if row.get('coin_quote')!='SOL': return False
    s=row.get('lead_big_slots_before')
    if s is None or s>1 or (row.get('lead_big_sol') or 0)<0.5: return False
    return row.get('lead_big_wallet') in L or (row.get('lead_big_wallet_followed') or 0)>=5
```

Rule `R5_any_fresh_buy`: non-SOL non-USDC quote, last trade 0s ago, last buy within 2 blocks and 0.3+ SOL

```python
def rule(row):
    q=row.get('coin_quote')
    if q in (None,'SOL') or q.startswith('EPjF'): return False
    s=row.get('lead_prev_slots_before')
    return row.get('tape_secs_since_last_trade')==0 and s is not None and s<=2 and (row.get('lead_prev_sol') or 0)>=0.3
```

