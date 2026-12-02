# Jason: your part

You explain the agent and the first results (slides 9–13). No crypto knowledge is needed beyond the terms below. Zixuan starts the demo just before you begin; ignore the terminal, it runs on its own.

Terms Jason and Zhengze will say, in one line each:
- **SOL**: Solana's currency; amounts are in SOL. **Block**: a batch of transactions the chain adds about every
  0.4 s; "same block" means at almost the same instant, too fast for a person, so it marks a bot.
- **Copy bot**: a program that buys whatever certain wallets buy, right behind them. **Sniper bot**: buys a
  coin in the very block it launches.
- **Bonding curve "15% full"**: a new coin's price rises as people buy; the curve fills as money comes in, so
  15% full means real buying has started.
- **Off-chain content**: a coin's description, image and links. **Copy-trading signals**: who bought just
  before.
- **X**: Twitter. **Solscan**: a website that shows any transaction on the chain.

Practise out loud with the slides open (present mode, notes visible). Say the numbers exactly as written: they match the slides and the report. Pointing at the slide while you say a number helps the audience more than speed does.
About 573 words: 3.8 minutes at a normal pace (150 words a minute). Time yourself; aim for that, not faster.


> **Your cue** (Zixuan ends with): *"All of it is public, and we don’t try to link wallets to people."*

## Part: Jason · slides 9–13

## 9 · The LLM proposes, code verifies (262 words)

*(Zixuan starts the demo before handing over: `python demo/app.py --sample` is already typed; press Enter, switch back to the slides.)*

This one command runs the real agent on tried, a wallet that ships with our repo. It takes about five
minutes, and we'll come back to it at the end. The agent is Claude Opus 5.5. It gets the table of
moments, but only the training weeks. It writes a playbook, and then a separate program, the judge,
scores that playbook on the hidden weeks, which the agent never sees. Step one, look. It asks what the
coins this wallet bought have in common, and whether it buys right behind other wallets. Step two, a
starting point. One tool shows which columns XGBoost relies on, and another gives a first, simple
checklist. Step three, write. Each rule is a sentence in plain words, a condition that code can check,
and one to three points. Sometimes no column can express the rule it wants. Then it writes a new column
in a few lines of Python. That code runs in a sandbox, so it can't get at the hidden weeks. Step four,
test. It scores its draft on the validation weeks and it keeps a change only if the score goes up. Each
test also shows where XGBoost still does better, which tells it where to look next. That repeats about 17
times a run. We wrote the loop ourselves, because the ready-made Agent SDK lets the model open files, and
then it could read the hidden weeks. The agent reaches the data only through eight tools, served over
MCP. And code, not the model, decides how many points count as a buy.

## 10 · A playbook: Buek…zr7u, a copy bot (99 words)

Here’s what a playbook looks like. A coin’s score is the points of the signs it shows, added up. P is how
often the bot bought when the sign shows; R is how many of its buys show it. The strongest sign, three
points, is the copy hit: a wallet it has followed ten or more times just bought at least half a SOL, at
most one block back. When that shows, it bought every time, and it covers 72 percent of its buys. The
playbook takes the top-scoring coin of each moment: right 99 percent of the time.

## 11 · A playbook: decu, a person (36 words)

Now a person: decu. No sign is sharp alone; the points add up. Nine of sixteen points is a buy, and the
top-scoring coin of each moment is the right one 80 percent of the time.

## 12 · Question 1 of 3 (55 words)

Our first question. How much of a wallet’s buying can readable rules explain on weeks the agent never
saw, and how close do they come to a model nobody can read? We expected bots and copy traders to be
explained far more than people, because part of a person’s reasons is not on the chain.

## 13 · Bots are almost fully explained; people about two thirds (121 words)

Our method: the hidden weeks are fixed by a seed, one judge scores every system on them, and we test
differences across wallets. The test is one question: which of these did it buy? A guess is right 9
percent of the time. For the three bots, the playbook picks the right coin 98 to 99 percent of the time,
about as often as XGBoost. For the nine people it picks the right coin 70 percent of the time, against 78
for XGBoost. Our proposal also promised precision and recall, so we score the same playbooks a second
way, coin by coin: for people, 61 percent of the yes answers are right, and the playbook finds 64 percent
of their buys.

*(Hand over to Zhengze.)*

> **Then hand over to Zhengze.**
