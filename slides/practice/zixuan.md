# Zixuan: your part

You open (slides 1–8: the market, decu, the task, the data), start the demo at the end of slide 8, and come back after slide 20 for the demo and the close. The demo steps are in demo_guide.md. Practise out loud with the slides open (present mode, notes visible). Say the numbers exactly as written: they match the slides and the report. Pointing at the slide while you say a number helps the audience more than speed does.
About 885 words: 5.9 minutes at a normal pace (150 words a minute). Time yourself; aim for that, not faster.


## Part: Zixuan · slides 1–8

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

## 5 · One decision at a time: which coin, and why? (81 words)

A *moment* is one of his first buys, the orange coin, plus up to ten coins he could have bought then but
didn't. The output is a *playbook*: a checklist of up to twelve readable rules, each worth points. The
agent writes the rules; plain code then checks them against every coin and adds up the points. And each
rule is tested on hidden weeks: the agent never sees a fifth of the wallet's weeks, and we score every
rule there.

## 6 · No tool explains a trader today (90 words)

The services traders use, trackers and copy bots like Axiom and GMGN, show trades and profit and let you
copy; wallet labels like Nansen's say "smart money" or "sniper". None of them says *why* a wallet buys.
So we split the work: the LLM does the creative half, inventing features and rules and explaining them in
plain words; code does every calculation, and a separate judge scores the result on unseen weeks. That's
where generative AI earns its place. It's for traders choosing whom to follow, copy-bot builders, and
researchers.

## 7 · Three questions, three expectations (43 words)

Scope: twelve wallets, eight weeks, pump.fun, first buys only, and no user study. We assume that the
skipped coins were real alternatives, that the public data before a buy covers much of what the trader
saw, and that habits hold for eight weeks.

## 8 · A wallet address in, a table of its decisions out (125 words)

Give it a wallet address and it builds a table of that wallet's decisions. We collect every pump.fun
trade and launch, from Dune, and each coin's launch file, for its description and links. Each coin has
about 100 columns, computed only from what was known before the buy. We store a table per wallet, 506
thousand rows for our 12 wallets: 9 people, 2 copy bots and 1 sniper bot. We also store whom each wallet
copies, and a vector index, in Qdrant, of the names of 2.6 million launches. Before any run we check the
data for leaks, and XGBoost trained on shuffled answers stays at chance for every wallet. All of it is
public, and we don’t try to link wallets to people.

*(Start the demo, then hand over to Jason.)*

> **Then hand over to Jason.**

> **Your cue** (Zhengze ends with): *"Next, in order: test the agent's other parts alone; study how copy traders filter the buys of the wallets they follow; and run a small study with traders."*

## Part: Zixuan · the demo and slide 21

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
