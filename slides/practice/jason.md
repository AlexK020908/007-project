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

> **Your cue** (Zixuan ends with): _"All of it is public, and we don’t try to link wallets to people."_

## Part: Jason · slides 9–13

## 9 · The LLM proposes, code verifies (262 words)

_(Zixuan starts the demo before handing over: `python demo/app.py --sample` is already typed; press Enter, switch back to the slides.)_

This is Jason and I am going to start with our agent and harness. First of all, our system is built upon Claode Opus 5.5, with 8 MCP tools and Python sandbox environments. It first get the moments table from the previous stage with training weeks only, working out in the agent and write candidate rules. Then we judge them with held-out weeks and write those verified rules to the playbook. Inside the agent, it first looks for the coins a wallet bought have in common and whether the wallet buys after others. Second, we train a XGBoost model to get the top columns and get a checklist from a rule-based learner. Then the agent starts to write and test iteratively, about 17 times.

## 10 · A playbook: Buek…zr7u, a copy bot (99 words)

Here's what a playbook looks like. For each sign, there's its point, precision and recall score. We add up the points of all the signs a coin shows. If the summed point exceeds half of total, it suggests a buy. At each moment, we buy the top-scoring coin. This approach picks the right one 99% of the time and finds 99% of the buys.

## 11 · A playbook: decu, a person (36 words)

Now a person: decu. No sign is sharp alone; the points add up. Nine of sixteen points is a buy, and the
top-scoring coin of each moment is the right one 80 percent of the time.

## 12 · Question 1 of 3 (55 words)

Our first question. How much of a wallet’s buying can readable rules explain on weeks the agent never
saw, and how close do they come to a model nobody can read? We expected bots and copy traders to be
explained far more than people, because part of a person’s reasons is not on the chain.

## 13 · Bots are almost fully explained; people about two thirds (121 words)

Now comes to our experiment for the first question. Before the experiment, we hypothesized that our playbook rule can only explain a person trader partially since a person has one's own preference and hidden information.

We do our experiment by predicting the next coin an individual will buy. As you can see in this table, the playbook rules written by our agents can achieve on-par results with XGBoost, which is a black box while ours are human-readable. For these bots, both our rulebook and XGBoost can achieve superb results, whereas personal wallets don't. This fits our hypothesis that people can only be partially explainable.

_(Hand over to Zhengze.)_

> **Then hand over to Zhengze.**
