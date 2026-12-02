# Presentation script for three speakers

The 12-minute script with the speakers marked. The words are unchanged except the first line, which now
names all three. Zixuan takes the crypto-heavy parts (the market, the trader, the data) and the demo; Jason
and Zhengze take the agent and the results, which need no crypto knowledge. Three handovers: after
slides 8, 13 and 20.

| Speaker | Slides | Words | At 150 a minute |
|---|---|---|---|
| Zixuan | 1–8 (problem and data collection), then the demo and 21 | 880 | 5.9 min |
| Jason | 9–13 (the agent, two playbooks, question 1) | 573 | 3.8 min |
| Zhengze | 14–20 (questions 2 and 3, cases, limits) | 717 | 4.8 min |
| Total | | 2170 | 14.5 min |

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

# Zixuan · slides 1–8

## 1 · Cover (37 words)

Hi, I'm Zixuan, and this is Jason and Zhengze. Our question: can an LLM agent work out *why* a crypto trader buys
what he buys, and write it down as rules a person can read and test?

## 2 · A memecoin is a joke with a price (61 words)

A memecoin is a joke with a price: no company, no product, just a name, a picture and usually a tweet.
With no cash flow behind them, volume, buyer reputations and narrative drive demand. A rare few go up a
thousand times or more in a day, and a very small share of traders make generational wealth from moves
like these.

## 3 · decu made $433K in September (34 words)

decu is one of them, and one of the wallets we study. In September he made 433 thousand dollars, in
profit on all 30 days. Every trade is public; *why* he buys is not.

## 4 · Copying his trade is a speed race we lose (73 words)

Why not just copy him? I've tried. But my own buy still takes about 400 milliseconds to land, and copiers
with private validator deals land right next to him. So I land after them, at a higher price, and they
sell into me. Copying the *reasons* is different: if we know why he buys, we act on his signal, not his
transaction. Those timings are from my own setup, not from this study.

## 5 · One decision at a time: which coin, and why? (75 words)

Here's the task. Each square is a coin. At this moment he bought the orange one and skipped the other
ten: coins launched around the same time and still trading. We call that a *moment*. The agent writes a
checklist of up to twelve simple rules that explains his pick. Each rule is worth points, and code adds
them up. We hide a fifth of his weeks from the agent, and test the checklist there.

## 6 · No tool explains a trader today (90 words)

The services traders use, trackers and copy bots like Axiom and GMGN, show trades and profit and let you
copy; wallet labels like Nansen's say "smart money" or "sniper". None of them says *why* a wallet buys.
So we split the work: the LLM does the creative half, inventing features and rules and explaining them in
plain words; code does every calculation, and a separate judge scores the result on unseen weeks. That's
where generative AI earns its place. It's for traders choosing whom to follow, copy-bot builders, and
researchers.

## 7 · Three questions, three expectations (44 words)

Scope: twelve wallets, eight weeks, pump.fun, first buys only, and no formal user study. We assume that
the skipped coins were real alternatives, that the public data before a buy covers much of what the
trader saw, and that habits hold for eight weeks.

## 8 · A wallet address in, a table of its decisions out (125 words)

Here's the data pipeline: a wallet address goes in, a table of its decisions comes out. One, collect:
every pump.fun trade and launch, from Dune, plus each coin's description and links. Two, build: one
moment per first buy, with about 100 columns per coin, each as it was just before the buy. Three, store:
a table per wallet, 506 thousand rows for our 12 wallets. We also store whom each wallet copies, and 2.6
million launch names in a vector index, Qdrant, to spot themes and copycat coins. Before any run we check
the data: for example, XGBoost trained on shuffled answers stays at chance, so nothing gives the answer
away. All of it is public, and we don't try to link wallets to people.

*(Start the demo, then hand over to Jason.)*

# Jason · slides 9–13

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

# Zhengze · slides 14–20

## 14 · Question 2 of 3 (40 words)

Our second question. Does the agent’s loop, with its tools, its code and its many tries, beat the same
model given example rows in one prompt? We expected yes, because the agent can test its rules before it
submits them.

## 15 · The agent beats one prompt on 10 of 12 wallets (89 words)

The baseline is the same model with the same instructions, given 40 example moments in a single prompt
and no tools. The score is F1, which combines precision and recall into one number, for one pick per
moment. The agent is ahead on 10 of 12 wallets. Sign test over wallets: p of 0.04. For the three bots at
the top it is far ahead, 99 against 82. For the nine people the gap is small, 69 against 66, and on two
of them the single prompt is ahead.

## 16 · A rule learner with no LLM is just as accurate (125 words)

The third column is a rule learner with no language model. It keeps the ten best simple cut-offs, and it
is about as accurate as the agent: the agent beats it on only 6 of 12 wallets. So the accuracy comes from
the checklist form and from testing on data. We also ran the agent without the learner's checklist to
start from: still 6 of 12. The rule learner can't build a new sign, and it can't say what kind of trader this is or
why. That is what the agent adds. Second row: four weeks we collected after the study, scored unchanged.
Same picture, and the agent beats the single prompt on all 11 wallets we can test. XGBoost stays about 8
points ahead.

## 17 · Question 3 of 3 (43 words)

Our third question. Which information matters: the coin’s off-chain content, meaning its description,
image and links, or copy-trading signals, meaning who bought just before? We expected copy-trading
signals to matter for bots, and off-chain content for people who trade coins made from tweets.

## 18 · Copy-trading signals decide the bots (80 words)

We hid one group of columns at a time and ran the agent again. Hiding who bought just before costs the
copy bot buek 19 points, and the sniper bot 17. Their own two runs differ by less than a point, so these
are real. For most people it is three points or less, about what two normal runs differ by anyway. So for
the bots we were right. For people we were not: hiding either kind alone changes little.

## 19 · What the agent got right, and where it fails (160 words)

First, it found what we had missed. We had labelled 3pwx a person. The agent found eight wallets it buys
right behind, usually in the same block. On held-out weeks that sign is right every time and covers 39
percent of the buys. Second, it flagged a flaw in our own test. The sniper bot buys coins in the block
they launch, and the skipped coins we compare with are older. So a sign like brand new scores well partly
by design, and the agent said so itself. Now where it fails. It cannot separate the buys of the two slow
traders. A third of their buys have no comparable skipped coin in our data, so next time we’d match
skipped coins by age and activity. It fits the weeks it sees a bit too well: for people, its playbooks
find 74 percent of buys in the training weeks but 64 percent in unseen ones. And two runs can disagree.

## 20 · Cheap to run, with clear limits (180 words)

A run of the agent costs about a dollar twenty and takes six minutes. Scaling is limited by data
collection, not by the agent. Even XGBoost picks people’s coin only 78 percent of the time. That suggests
the limit for people is the data, and the biggest gap in it is social data. An example from our own
trading, not from this study: a well-known account follows a coin’s account on X, and within a minute the
coin is up ten times. Our agent sees the buying, but not the reason. But X’s archive search costs about
five thousand dollars a month. The second big limit is how copy traders filter. We know whom a copy bot
follows, but not how it chooses. We ran the agent twice, on one split with one model. And we studied
buys, not sells, with no formal user study, only informal feedback from four trader friends. Next, in
order: test the agent's other parts alone; study how copy traders filter the buys of the wallets they
follow; and run a small study with traders.

*(Hand back to Zixuan for the demo.)*

# Zixuan · the demo and slide 21

## Demo · no slide, switch to the terminal (289 words)

*(The run started at slide 9 and has finished. Scroll up to the command.)*

Now back to the demo we started earlier. It's for a trader deciding whom to follow: a wallet goes in, and
a playbook tested on hidden weeks should come out. This is the one command, on tried, with the same code
as our experiments, and it ran live while we talked. Four steps: it loaded the moments and split off the
held-out weeks; trained XGBoost and ran its shuffled-label check; ran the agent; and printed the playbook.

*(Scroll through the tool calls, step 3; point at one of each.)*

Here are its tool calls, one line per turn, with the cost so far. *compare*: it checked what bought coins
share that skipped ones don't. *leaders*: it checked whether this wallet buys right behind particular
wallets. *train_xgb* and *suggest_checklist*: which columns XGBoost relies on, and a first checklist from
the simple rule learner. *evaluate*, many times: each one tested a draft checklist on weeks it explored and
on validation weeks it can't see. Then it submitted, and only then did the judge open the held-out weeks.

*(Scroll to the playbook.)*

And the result: each sign in plain words, with its points and its precision and recall on weeks the agent
never saw; then the two scores of the whole checklist. Under each sign are real buys that show it, with
Solscan links, so a trader can check them. Code picks those from the data, not the model, so none of them
can be made up.

How reliable is it? Our last five full runs with a valid key all finished, in four to seven minutes. When
the search index was down, the tool reported it and the agent carried on; a bad key or address gives one
plain message. Everything you saw is live. A web UI was an optional extension, and we didn't build it.

*(If it's still running: explain the calls on screen until the playbook prints, or do slide 21 first. If it
failed: "This is a recording of a real run," and play it. Always say that it's a recording.)*

## 21 · Thank you (52 words)

To sum up: bots are almost fully explained, people about two thirds. XGBoost is still more accurate, so
we see the two as a pair: XGBoost to pick the coin, and the playbook to say why, in rules a trader can
read and check. Thank you, and we're happy to take questions.
