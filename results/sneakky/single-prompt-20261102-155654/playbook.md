# Playbook: sneakky

Made by: single-prompt. 1 turns, $1.06.

## How the playbook scores on held-out time

Scored on 638 rows (58 buys) from held-out weeks the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Hot live coin breaking up | A coin with real distribution (100+ holders, top 10 hold under 50%, creator holds under 20%), priced in SOL and not mayhem mode, that has taken in 5+ SOL of buys in the last 30 s while the price rose 10%+ over those 30 s. It buys into the breakout. | 0.6818 | 0.2586 | 7.5 | 0.7609 | 0.3571 |
| KOL already in and flow continuing | A known wallet (cented or decu) has already bought. The coin has 100+ holders, top 10 hold under 65%, and 3+ SOL of buys in the last 30 s. It joins coins the tracked traders are in while money is still coming in. | 0.75 | 0.2069 | 8.25 | 0.7797 | 0.2347 |
| Explosive brand-new launch | A coin under 60 s old, priced in SOL and not mayhem mode, that has already pulled in 40+ SOL in the last 30 s and has 40+ holders, with top 10 under 40%. It catches the fastest launches right away. | 0.0 | 0.0 | 0.0 | 0.5 | 0.0255 |
| Established coin with steady buying, not dumping | A coin with 150+ holders, top 10 under 45%, creator under 20%, priced in SOL and not mayhem mode, with 3+ SOL bought in the last 30 s and the price not down more than 5% over those 30 s. This is the broad fallback for live, well-held coins. | 0.7209 | 0.5345 | 7.9302 | 0.6364 | 0.4643 |
| **any rule** | | **0.7347** | **0.6207** | 8.0816 | 0.6203 | 0.5918 |

Buys no rule explains (held-out): **0.3793**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9732, picks the bought coin 0.8448 of the time.

## Exact rules

Rule `Hot live coin breaking up`: A coin with real distribution (100+ holders, top 10 hold under 50%, creator holds under 20%), priced in SOL and not mayhem mode, that has taken in 5+ SOL of buys in the last 30 s while the price rose 10%+ over those 30 s. It buys into the breakout.

```python
def rule(row):
    g=lambda k:(row.get(k) if row.get(k) is not None else 0)
    if row.get('coin_mayhem') in (True,'True','true',1): return False
    if (row.get('coin_quote') or 'SOL')!='SOL': return False
    ch=row.get('tape_change_30s')
    if ch is None: return False
    return g('holders')>=100 and g('holders_top10_share')<0.5 and g('holders_creator_share')<0.2 and g('tape_sol_in_30s')>=5 and ch>=0.1
```

Rule `KOL already in and flow continuing`: A known wallet (cented or decu) has already bought. The coin has 100+ holders, top 10 hold under 65%, and 3+ SOL of buys in the last 30 s. It joins coins the tracked traders are in while money is still coming in.

```python
def rule(row):
    g=lambda k:(row.get(k) if row.get(k) is not None else 0)
    names=(row.get('who_known_names') or '').lower()
    if not ('cented' in names or 'decu' in names): return False
    if row.get('coin_mayhem') in (True,'True','true',1): return False
    return g('holders')>=100 and g('holders_top10_share')<0.65 and g('holders_creator_share')<0.2 and g('tape_sol_in_30s')>=3
```

Rule `Explosive brand-new launch`: A coin under 60 s old, priced in SOL and not mayhem mode, that has already pulled in 40+ SOL in the last 30 s and has 40+ holders, with top 10 under 40%. It catches the fastest launches right away.

```python
def rule(row):
    g=lambda k:(row.get(k) if row.get(k) is not None else 0)
    if row.get('coin_mayhem') in (True,'True','true',1): return False
    if (row.get('coin_quote') or 'SOL')!='SOL': return False
    return g('coin_age_s')<=60 and g('tape_sol_in_30s')>=40 and g('holders')>=40 and g('holders_top10_share')<0.4
```

Rule `Established coin with steady buying, not dumping`: A coin with 150+ holders, top 10 under 45%, creator under 20%, priced in SOL and not mayhem mode, with 3+ SOL bought in the last 30 s and the price not down more than 5% over those 30 s. This is the broad fallback for live, well-held coins.

```python
def rule(row):
    g=lambda k:(row.get(k) if row.get(k) is not None else 0)
    if row.get('coin_mayhem') in (True,'True','true',1): return False
    if (row.get('coin_quote') or 'SOL')!='SOL': return False
    ch=row.get('tape_change_30s')
    if ch is None: ch=0
    return g('holders')>=150 and g('holders_top10_share')<0.45 and g('holders_creator_share')<0.2 and g('tape_sol_in_30s')>=3 and ch>-0.05
```

