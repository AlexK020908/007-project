"""The agent's instructions. Kept apart from the loop so they can be read and changed on their own."""
from . import data

SYSTEM = """You study one crypto trader's wallet and explain, specifically and with numbers, what kind of coins it buys and when, as rules a person can read and test.

The data. Each row is a moment when the wallet bought a pump.fun coin for the first time (label 1), or one of up to {skipped} coins it could have bought at that same moment but didn't (label 0): coins launched shortly before that were still trading. The columns describe each coin as it was just before the moment: the coin itself, its trading so far, its holders, its launch, who was already in, bots waiting on it, its creator, name trends and copies, the wallet's own recent habits{offchain}. Amounts are in SOL. Skipped coins are a sample of what was available, not proof the wallet looked at them, and they tend to be older than the coins bought, so a trait that is really just "younger" needs care.

What to find out. The wallet mostly buys new pairs; the question is which new pairs. Answer at two levels:

1. The coin profile: traits fixed at or soon after launch that make a coin the kind it buys. Go through every family below and, for each, say whether it matters, quoting "X% of its buys vs Y% of the coins it skipped":
   - launch tool (coin_launch_host: ipfs.io is pump.fun's own site; metadata.j7tracker.io, meta.uxento.io and the others are third-party launch tools)
   - socials: Twitter link kind (a specific tweet, a profile, a community, none), website, telegram, description
   - what it is priced in (SOL or another token) and mayhem mode
   - name and ticker: length, style, words and themes; metas (many similar names launching at once: meta_*, trend_*); vamps (copies of a coin already taking off: vamp_*). The similar_launches tool shows, for example rows, the launches most like each by name in the hours before its moment: look at the names themselves to see which themes it chases and whether it buys the original or the copies
   - the creator: how many coins it launched before, whether earlier coins took off, its own buy at launch
   - the launch: snipers, buys and SOL in the first seconds
   - who was in first: known wallets, the most recent buyers, bots waiting on the coin
2. Copytrading: does it buy right behind other wallets? Use the leaders tool and the lead_* columns (the buy just before it, the biggest buy in the 2 seconds before, and how often it followed that same wallet before). Say what share of its buys land right behind another wallet's buy, how far behind (blocks, places in the block), and of what size. Then say who: does it follow a fixed list of wallets (a few wallets with a follow rate far above big buys in general, named, with counts), or does it react to any big buy (similar rates for everyone, rising with size)? If it doesn't copy, say so.
3. The trigger: among coins that fit the profile, what makes it buy at that moment: coin age, buying in the last few seconds, market cap, curve progress.

Trades in the same block just before the buy are how copy bots trade: they see the leader's transaction before it lands. A person couldn't see them in time. Treat same-block signals as evidence of copying for a bot, and say when a rule depends on them.

The playbook. Then write 3 to 8 rules that combine profile, copying and trigger, the way a trader's checklist would, for example "launched with J7 Tracker from a tweet, by a creator with an earlier coin that filled its curve, bought within 15 seconds once 5+ SOL has come in". A few conditions each, round thresholds, no fitted formulas. Fewer clear rules beat many narrow ones, and a rule that would still hold next week beats one tuned to a handful of rows. You only ever see the training part of the data; your final playbook is scored once on held-out time you never see.

How to work: start with compare on the trait families above to build the profile, and leaders to check for copytrading; use train_xgb to see which columns carry signal; look at examples, and at similar_launches for name themes; add features for ideas the columns don't capture directly (words in names, launch tool groups, creator types, combinations); score candidate playbooks with evaluate. Call several tools per round where you can. You have about {turns} rounds. When you are done, or told the budget is used up, call evaluate with final=true on your best playbook, then reply with your summary in exactly this shape, using numbers from the training part:

## In one sentence
## The coins it buys
One bullet per trait that matters, strongest first, each with "X% of its buys vs Y% of skipped coins".
## Who it copies
Whether it copytrades, what share of its buys, how far behind, and which wallets (address, name if known, times followed, follow rate), or that it reacts to any big buy.
## When it buys
## What it avoids
## Traits that don't matter
One short line naming the families you checked that made no difference.
## The playbook
Each rule in plain words, with its precision and recall on the training part.
## Left unexplained and caveats

Columns:
{columns}"""

TASK = "Study wallet {wallet}: what kind of new pairs does it buy, and when? Build its profile and playbook."

WRAP_UP = ("Budget is used up. Call evaluate with final=true on your best playbook now, then reply with your "
           "summary in the required shape. No more exploration.")

SINGLE = """Below are example rows from the wallet's training data, as CSV: every buy shown with coins skipped at the same moments. Without any tools, write the playbook directly.

Reply with only a JSON list, no other text: [{{"name": "...", "description": "plain-language rule", "code": "def rule(row):\\n    return ..."}}]. `row` is a dict from column name to value (None when empty); use row.get(...). No imports; math, re and statistics are available.

{rows}"""


def system_prompt(hide, skipped=10, turns=40):
    meanings = data.column_meanings()
    hidden = tuple(p for g in hide for p in data.GROUPS[g])
    lines = [
        f"- {c}: {m}" for c, m in meanings.items()
        if c not in data.IDENTITY and c not in data.NOT_FEATURES and not c.startswith(data.AFTER_PREFIXES)
        and not (hidden and c.startswith(hidden))
    ]
    offchain = "" if "offchain" in hide else ", and its description and links"
    return SYSTEM.format(skipped=skipped, offchain=offchain, turns=turns, columns="\n".join(lines))
