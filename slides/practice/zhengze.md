# Zhengze: your part

You present questions 2 and 3, the cases and the limits (slides 14–20), then hand back to Zixuan for the demo. Your slides are mostly about comparing systems; the terms below are the only crypto you need.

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
About 717 words: 4.8 minutes at a normal pace (150 words a minute). Time yourself; aim for that, not faster.


> **Your cue** (Jason ends with): *"Our proposal also promised precision and recall, so we score the same playbooks a second way, coin by coin: for people, 61 percent of the yes answers are right, and the playbook finds 64 percent of their buys."*

## Part: Zhengze · slides 14–20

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

> **Then hand over to Zixuan.**
