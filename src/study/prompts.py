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

# SYSTEM above is the earlier form of the instructions (3 to 8 yes/no rules; --version 1). The agent's
# instructions, SYSTEM_V2, ask the same questions and differ in these parts only: the playbook is a
# point-scored checklist, and the way of working tests every change on validation weeks.
PLAYBOOK_V1 = SYSTEM[SYSTEM.index("The playbook. Then write"):SYSTEM.index("How to work: start with compare")]
HOW_V1 = SYSTEM[SYSTEM.index("How to work: start with compare"):SYSTEM.index("## In one sentence")]
SHAPE_V1 = "Each rule in plain words, with its precision and recall on the training part."

PLAYBOOK_V2 = """The playbook. Write it as a checklist of signs, at most 12. Each sign is a rule in plain words, a few conditions with round thresholds, worth 1 to 3 points: 3 for a strong, specific sign (it bought right behind a wallet it follows), 1 for a weak sign that only counts together with others. A coin's score is the points of the signs it shows. Fixed code then sets two thresholds on your signs: the score from which a coin, judged alone, counts as one the wallet buys; and, because the wallet buys one coin at a moment, the lowest score at which the playbook takes the top-scoring coin of that moment (ties go to the coin with more recent buying; you may name the column with `tie`). You write the signs and their points; the thresholds follow. Fewer clear signs beat many narrow ones, and a sign that would still hold next week beats one tuned to a handful of rows. Your final playbook is scored once on held-out time you never see, both ways: each coin alone, and one pick per moment.

"""

HOW_V2 = """How to work:
1. Profile: compare on the trait families above, and leaders to check for copytrading.
2. See what the data gives by itself. train_xgb shows which columns carry signal and which way each points. suggest_checklist builds a first checklist with a simple learner, one threshold per column. That checklist is the bar to beat. It knows only what single columns say outright, nothing about which wallets this one follows, which creators it returns to, or what the names have in common.
3. Improve on it. Add features for what single columns can't say (a list of the wallets it follows, creator relations, words in names, launch tool groups, combinations), make them signs, and give the strong ones more points. Use round thresholds. Call train_xgb or suggest_checklist again after adding features to see whether they add anything.
4. Test every change with evaluate. It scores the checklist on the rows you explore (fit) and on validation: training weeks that no other tool shows you. Judge by validation, the two F1s added. Keep a change only if validation improves; a sign that helps fit but not validation is noise, so drop it.
5. After each evaluate, read where_the_model_disagrees. It says how often XGBoost picks the bought coin where your checklist picked a skipped coin or nothing, and which columns separate your wrong picks from your right ones and the buys you miss from the buys you catch. Look at a few of each with sample_examples before changing anything, then go after the biggest gap.
6. Use your rounds. You have about {turns}, and a good run tests at least 8 checklists; call several tools per round where you can. Don't stop while validation is still improving. When two tests in a row bring nothing, or you are told the budget is used up, call evaluate with final=true on the checklist that scored best on validation (not the last one you tried), then reply with your summary in exactly this shape, using numbers from the rows you explored:

"""

SHAPE_V2 = ("Each sign in plain words with its points and the share of its buys and of skipped coins showing it; the "
            "two thresholds; and the validation scores, each coin alone and one pick per moment.")

SYSTEM_V2 = SYSTEM.replace(PLAYBOOK_V1, PLAYBOOK_V2).replace(HOW_V1, HOW_V2).replace(SHAPE_V1, SHAPE_V2)
assert PLAYBOOK_V1 not in SYSTEM_V2 and HOW_V1 not in SYSTEM_V2 and SHAPE_V1 not in SYSTEM_V2

# The same instructions without the rule learner's first checklist (study.agent --no-starter).
STARTER = [
    (" suggest_checklist builds a first checklist with a simple learner, one threshold per column. That checklist is "
     "the bar to beat. It knows only what single columns say outright, nothing about which wallets this one follows, "
     "which creators it returns to, or what the names have in common.", ""),
    ("3. Improve on it. Add features", "3. Write a checklist and improve on it. Add features"),
    ("Call train_xgb or suggest_checklist again", "Call train_xgb again"),
]
SYSTEM_V2_NO_STARTER = SYSTEM_V2
for _old, _new in STARTER:
    assert SYSTEM_V2_NO_STARTER.count(_old) == 1
    SYSTEM_V2_NO_STARTER = SYSTEM_V2_NO_STARTER.replace(_old, _new)
assert "suggest_checklist" not in SYSTEM_V2_NO_STARTER

TASK = "Study wallet {wallet}: what kind of new pairs does it buy, and when? Build its profile and playbook."

WRAP_UP = ("Budget is used up. Call evaluate with final=true on your best playbook now, then reply with your "
           "summary in the required shape. No more exploration.")

SINGLE = """Below are example rows from the wallet's training data, as CSV: every buy shown with coins skipped at the same moments. Without any tools, write the playbook directly.

Reply with only a JSON list, no other text: [{{"name": "...", "description": "plain-language rule", "code": "def rule(row):\\n    return ..."}}]. `row` is a dict from column name to value (None when empty); use row.get(...). No imports; math, re and statistics are available.

{rows}"""


# The same request for a point-scored checklist: the agent's kind of playbook, with no tools to build it.
SINGLE_POINTS = """Below are example rows from the wallet's training data, as CSV: every buy shown with coins skipped at the same moments. Without any tools, write the checklist directly.

Reply with only a JSON list of at most 12 signs, no other text: [{{"name": "...", "description": "plain-language sign", "code": "def rule(row):\\n    return ...", "points": 1}}]. points is a whole number from 1 to 3. `row` is a dict from column name to value (None when empty); use row.get(...). No imports; math, re and statistics are available.

{rows}"""


def system_prompt(hide, skipped=10, turns=40, version=2, starter=True):
    meanings = data.column_meanings()
    hidden = tuple(p for g in hide for p in data.GROUPS[g])
    lines = [
        f"- {c}: {m}" for c, m in meanings.items()
        if c not in data.IDENTITY and c not in data.NOT_FEATURES and not c.startswith(data.AFTER_PREFIXES)
        and not (hidden and c.startswith(hidden))
    ]
    offchain = "" if "offchain" in hide else ", and its description and links"
    text = SYSTEM if version == 1 else SYSTEM_V2 if starter else SYSTEM_V2_NO_STARTER
    return text.format(skipped=skipped, offchain=offchain, turns=turns,
                                                        columns="\n".join(lines))
