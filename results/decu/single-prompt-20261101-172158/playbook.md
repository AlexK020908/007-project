# Playbook: decu

Made by: single-prompt. 1 turns, $1.08.

## How the playbook scores on held-out time

Scored on 15140 rows (1378 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Hot new launch with bots waiting | Bought within its first minute. The coin is not mayhem and is priced in SOL. It has taken in 12+ SOL of buys in the last 30 seconds from 10+ buyers. The curve is between 5% and 95% and market cap is under 250 SOL. At least 100 failed transactions show bots queued on it. | 0.5363 | 0.381 | 5.8919 | 0.5121 | 0.5076 |
| Third-party tool tweet launch running hot | Launched through a third-party tool (uxento, J7 Tracker or RapidLaunch) with a link to a specific tweet. Bought within 60 seconds once 12+ SOL has come in over the last 30 seconds from 10+ buyers, with the curve between 5% and 95%. It is not mayhem. | 0.6067 | 0.3672 | 6.6659 | 0.5764 | 0.3891 |
| Proven runner heading to graduation | The coin is at least 45 seconds old and has drawn 75+ distinct buyers. The curve is 50% to 95% filled, so it has not graduated. Market cap is between 70 and 300 SOL, and the coin is not mayhem. | 0.665 | 0.1988 | 7.3068 | 0.7048 | 0.1778 |
| **any rule** | | **0.5648** | **0.68** | 6.2054 | 0.5415 | 0.736 |

Buys no rule explains (held-out): **0.32**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9855, picks the bought coin 0.8875 of the time.

## Exact rules

Rule `Hot new launch with bots waiting`: Bought within its first minute. The coin is not mayhem and is priced in SOL. It has taken in 12+ SOL of buys in the last 30 seconds from 10+ buyers. The curve is between 5% and 95% and market cap is under 250 SOL. At least 100 failed transactions show bots queued on it.

```python
def rule(row):
    g=lambda k,d=0: row.get(k) if row.get(k) is not None else d
    if g('coin_mayhem',False) in (True,'True','true',1): return False
    q=row.get('coin_quote')
    if q not in (None,'','SOL'): return False
    age=g('coin_age_s',9999)
    cp=g('tape_curve_progress',0)
    return age<=60 and g('tape_sol_in_30s')>=12 and g('tape_buyers')>=10 and 0.05<=cp<=0.95 and g('tape_mcap_sol',9999)<=250 and g('waiters_failed_txs')>=100

```

Rule `Third-party tool tweet launch running hot`: Launched through a third-party tool (uxento, J7 Tracker or RapidLaunch) with a link to a specific tweet. Bought within 60 seconds once 12+ SOL has come in over the last 30 seconds from 10+ buyers, with the curve between 5% and 95%. It is not mayhem.

```python
def rule(row):
    g=lambda k,d=0: row.get(k) if row.get(k) is not None else d
    if g('coin_mayhem',False) in (True,'True','true',1): return False
    host=str(row.get('coin_launch_host') or '')
    if not any(h in host for h in ('uxento','j7tracker','rapidlaunch')): return False
    if row.get('info_twitter_kind')!='tweet': return False
    cp=g('tape_curve_progress',0)
    return g('coin_age_s',9999)<=60 and g('tape_sol_in_30s')>=12 and g('tape_buyers')>=10 and 0.05<=cp<=0.95

```

Rule `Proven runner heading to graduation`: The coin is at least 45 seconds old and has drawn 75+ distinct buyers. The curve is 50% to 95% filled, so it has not graduated. Market cap is between 70 and 300 SOL, and the coin is not mayhem.

```python
def rule(row):
    g=lambda k,d=0: row.get(k) if row.get(k) is not None else d
    if g('coin_mayhem',False) in (True,'True','true',1): return False
    if g('tape_on_amm',False) in (True,'True','true',1): return False
    cp=g('tape_curve_progress',0)
    mc=g('tape_mcap_sol',0)
    return g('coin_age_s',0)>=45 and g('tape_buyers')>=75 and 0.5<=cp<=0.95 and 70<=mc<=300

```

