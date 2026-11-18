# Playbook: fhbh

Made by: single-prompt. 1 turns, $0.97.

## How the playbook scores on held-out time

Scored on 19785 rows (1830 buys) from held-out days the agent never saw.

| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |
|---|---|---|---|---|---|---|
| Brand-new coin priced in a non-SOL token | The coin is priced in a token other than SOL. Dollar stablecoins (USDC, USDT) do not count. Mayhem mode is off. Buy in the first 3 seconds after launch, whatever its trading so far. About half of the training buys are this kind of snipe at launch. Coins priced in SOL are almost never bought at launch. | 0.8189 | 0.4967 | 8.8537 | 0.8249 | 0.5046 |
| Non-SOL-priced coin that is drawing a crowd | The coin is priced in a token other than SOL (not a stablecoin) and mayhem mode is off. At least 8 different wallets have already bought it, and at least 1 SOL of buying came in over the last 30 seconds. This catches its later entries into non-SOL coins up to a few minutes old, like Nut, hamster, NYSE, Team Elon and PUMPIT. It skips the dead or one-buyer copies it passes over. | 0.6104 | 0.565 | 6.5992 | 0.6397 | 0.5431 |
| **any rule** | | **0.6672** | **0.9148** | 7.2134 | 0.6938 | 0.9137 |

Buys no rule explains (held-out): **0.0852**.

Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the share the rule says yes to. Lift: precision against picking at random (1 = no better).

For comparison, XGBoost on the same held-out rows: AUC 0.9992, picks the bought coin 0.9929 of the time.

## Exact rules

Rule `Brand-new coin priced in a non-SOL token`: The coin is priced in a token other than SOL. Dollar stablecoins (USDC, USDT) do not count. Mayhem mode is off. Buy in the first 3 seconds after launch, whatever its trading so far. About half of the training buys are this kind of snipe at launch. Coins priced in SOL are almost never bought at launch.

```python
def rule(row):
    q = row.get('coin_quote')
    if not q or q in ('SOL', 'So11111111111111111111111111111111111111112', 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'):
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    if age is None:
        return False
    return float(age) <= 3

```

Rule `Non-SOL-priced coin that is drawing a crowd`: The coin is priced in a token other than SOL (not a stablecoin) and mayhem mode is off. At least 8 different wallets have already bought it, and at least 1 SOL of buying came in over the last 30 seconds. This catches its later entries into non-SOL coins up to a few minutes old, like Nut, hamster, NYSE, Team Elon and PUMPIT. It skips the dead or one-buyer copies it passes over.

```python
def rule(row):
    q = row.get('coin_quote')
    if not q or q in ('SOL', 'So11111111111111111111111111111111111111112', 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB'):
        return False
    if row.get('coin_mayhem') in (True, 'True', 'true', 1):
        return False
    age = row.get('coin_age_s')
    if age is None or float(age) > 600:
        return False
    buyers = row.get('tape_buyers') or 0
    sol30 = row.get('tape_sol_in_30s') or 0
    return float(buyers) >= 8 and float(sol30) >= 1

```

