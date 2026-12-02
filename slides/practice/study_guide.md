# Study guide

## 1. Concepts (one sentence each)

- **Moment:** one first buy, plus up to 10 coins the wallet could have bought then but didn't. A random
  guess picks the right coin 9% of the time.
- **Each coin alone:** for every coin, the playbook says yes or no to "would this wallet buy it?"
  - *Precision*: of the coins it says yes to, the share the wallet really bought.
  - *Recall*: of the coins the wallet bought, the share the playbook said yes to.
- **One pick per moment:** the wallet bought one coin out of about 11; the playbook picks its
  top-scoring coin (or none, if nothing scores high enough). This is the headline "right 70% of the time".
  - *Example*: 100 moments; it picks in 90, and 63 are right. Precision 63/90 = 70%, recall 63/100 = 63%.
- **F1:** one number that combines a precision and a recall, so systems can be ranked. Each of the two
  scores above has its own F1.
- **Weeks:**
  - *Training*: the agent explores these.
  - *Validation*: training weeks whose rows no tool shows. The agent only gets its score on them, to
    decide whether a change helped.
  - *Held-out*: a random 20% of weeks, scored once at the end by the judge.
  - *Later weeks*: 4 weeks collected after the study. The cleanest test, because we looked at held-out
    scores during development.
- **Leakage test:** XGBoost trained on shuffled answers stays at chance (3–13%), so the columns don't
  give the answer away.
- **Ablation:** hide one group of columns from the agent and run it again.
- **Rule learner:** no LLM. One cut-off per column (like "10+ holders"), and it keeps the best ten.

## 2. Numbers

| What | Number |
|---|---|
| Data | 12 wallets (9 people, 2 copy bots, 1 sniper bot), 8 weeks, 506k rows, ~100 columns, 2.6M launch names |
| Bots: right coin | 98–99% (XGBoost 99–100%) |
| People: right coin | 70% (XGBoost 78%, a guess 9%) |
| People: coin by coin | 61% precision, 64% recall |
| Agent vs single prompt | ahead on 10 of 12 wallets (p = 0.04); 11 of 11 on later weeks |
| Agent vs rule learner | ahead on 6 of 12: a tie. Still 6 of 12 without its starting checklist |
| Hiding "who bought just before" | buek −19, sniper −17, most people 3 points or less |
| Overfitting | people's recall: 74% on training weeks, 64% on unseen weeks |
| Cost | $1.22 and 6 minutes a run; $84 for the study's 72 runs |

## 3. Hard questions

Say the first line. Use the second only if they push.

> **Background: the rule learner.** A simple program with no AI. For each column it finds one cut-off,
> like "10+ holders" or "5+ SOL bought in the last 30 seconds", and keeps the best ten. That gives a basic
> checklist. One of the agent's tools (`suggest_checklist`) hands the agent this checklist early in its
> run, as a starting point to improve on (step 2, "Start", on slide 9). In the results, the agent and
> the rule learner end up about equally accurate. That leads to the next two questions.

**"The rule learner, with no AI, is just as accurate. So why use an LLM?"**
- Say: *"Accuracy isn't what the LLM adds. It finds rules the rule learner can't, and it explains the
  trader in plain words."*
- If they push: *"Example: for one trader, 3pwx, the agent found 8 wallets he copies. The rule learner
  can only use one column at a time, so it can't find that, and there the agent is clearly better: 75
  against 64."*

**"Of course they tie. Didn't the agent just copy the rule learner's checklist?"**
- Say: *"No. We took that tool away and ran the agent on all 12 wallets again. With no starting
  checklist, it was just as accurate (76.1 against 76.7 with it)."*
- If they push: *"It even found 3pwx's 8 wallets again by itself. So the agent isn't copying the rule
  learner."*

**"Why not just use XGBoost?"**
- Say: *"XGBoost is more accurate, but it can't tell you why. A trader can't act on it. Our playbook can."*
- If they push: *"So we'd use both: XGBoost to pick the coin, the playbook to explain it."*

**"Did you peek at the test data?"**
- Say: *"Yes, while building it. So at the end we tested on 4 new weeks nobody had seen, and the
  results held."*

**"Is 70% good?"**
- Say: *"A guess gets 9%. Even XGBoost only gets 78%, so the limit is the data, not the agent."*
- If they push: *"The biggest missing piece is what was trending on Twitter, and that data costs about
  $5,000 a month."*

**"Hiding information was tested only once. Is that reliable?"**
- Say: *"For the bots, yes: they drop 17 to 19 points, and two normal runs differ by less than 1. For
  people the change is too small to claim, and we don't."*

**"Does the playbook make money?"**
- Say: *"We didn't test that. We test whether it predicts what the trader buys."*

**"How did you pick the coins the trader skipped?"**
- Say: *"Coins launched just before the buy that were still trading."*
- If they push: *"For slow traders that doesn't fit well, so about a third of their buys are left out,
  and we say that in the report."*

> **Background: the agent loop.** An agent is a loop: Claude asks to use a tool, our code runs the tool
> and sends back the result, and that repeats until Claude says it's done. The Claude Agent SDK is a
> ready-made version of this loop. It's Claude Code underneath, built for coding, so it comes with its own
> tools for reading files and running commands. Our proposal said we'd use it; we wrote our own instead.

> **Background: the single-prompt comparison (question 2).** Does the agent's loop help, or could the
> same model write equally good rules in one go? *The agent:* Claude with eight tools explores, writes a
> checklist, tests it, fixes it, and repeats (about 24 turns, 17 tests). *The single prompt:* the same
> Claude gets 40 example moments (about 440 rows) in one message, with no tools and no testing, and writes
> its checklist in one reply. The agent wins on 10 of 12 wallets (p = 0.04), and 11 of 11 on later weeks.
> **Why it's fair:** both use the same model, settings, instructions, kind of checklist, cut-off code,
> judge and hidden weeks. The only difference is tools and loop versus one message.

**"Why didn't you use the Agent SDK, like your proposal said?"**

It was a choice, not a necessity: don't claim the SDK couldn't do it.

- Say: *"We wrote a small loop ourselves, about 70 lines, so we'd know exactly what Claude gets: our
  instructions and our eight tools, nothing else. The SDK could do this too with the right settings;
  ours was simpler."*
- If they push ("so why change from the proposal?"): *"Simpler to control. The agent never had file or
  terminal access, so there was no setting we could get wrong that would expose the test weeks. And the
  single-prompt comparison uses exactly the same code to call Claude, so we know the two get the same
  setup."*

## 4. More questions, with fuller answers

- **How do you know there's no leakage?** The held-out weeks, a random fifth of whole weeks, are removed
  before the agent's tools start; the judge reads them only after it submits; its code runs in a sandbox;
  and XGBoost on shuffled labels stays at chance for every wallet.
- **What did the audit find, and what does "set aside" mean?** Before any run, an audit checks each
  wallet's data. It found one leak, a column left empty only for skipped coins, which we fixed. It also
  found moments where a rule like "coin older than a day" scored 100 percent only because of how skipped
  coins were drawn: the bought coin was older than any skipped coin could be. We set those moments aside,
  so they are neither trained on nor scored: 5 to 8 percent of buys for most wallets, about a third for
  the slow traders.
- **Why not just use XGBoost?** It's more accurate, but it gives no rules a person can act on. For people
  its pick is right 78 percent of the time against the playbook's 70; for bots the two are within two
  points. The report also compares them at the same recall, where the gap for people is 11 to 13 points
  of precision. So we'd use them side by side: XGBoost to pick, the playbook to explain. The agent builds
  its signs partly from the columns XGBoost relies on most, so the playbook puts much of what XGBoost
  picks up into words.
- **Does the agent see XGBoost's results?** Only on the training weeks, and as hints. At the start a tool
  shows it which columns XGBoost relies on most. After every test it is told how often XGBoost picks the
  right coin at the moments its checklist got wrong, and which columns separate those misses from the
  hits. The XGBoost score we compare against is on the held-out weeks: the judge computes it, and the
  agent never sees it.
- **What is "chance"?** About 9 percent: one bought coin among about eleven plausible ones at that moment.
- **Why two scores?** Each coin alone asks "is this a coin he buys?", and gives the share of buys left
  unexplained. One pick per moment asks what a copier asks: "of these coins, which one does he take?" A
  wallet buys one coin at a time, so the checklist's top-scoring coin is its answer.
- **Is the single-prompt comparison fair?** Same model, same instructions, same kind of checklist, and
  the same code sets its cut-off. It sees 40 buy moments drawn at random from the training weeks, with
  the coins skipped at each. It just has no tools. It is ahead on two wallets, tried and sneakky, the two
  with the fewest held-out buys.
- **If a rule learner with no LLM is as accurate, why use an LLM?** For accuracy on these wallets you
  don't need one, and we say so. The LLM gives three things the learner can't: signs that no single
  column holds, like the list of wallets a trader follows, where the agent scores 75 for 3pwx and the
  learner 64; a description of the trader in plain words; and caveats, like warning that some of its own
  signs partly reflect how we sampled.
- **Did you need the agent? Why not just one prompt?** One prompt gets close on people: its pick is right
  66 percent of the time against the agent's 70 on the held-out weeks, and 60 against 69 on the later
  weeks. On the bots it falls well short, 73 to 88 against 97 to 99, because 40 example moments don't
  show whom a bot copies; the agent finds that with a tool and by testing. The agent is ahead on 10 of 12
  wallets, and on all 11 on the later weeks, for about the same cost: a dollar twenty a run against a
  dollar. And one prompt can't test its rules; they arrive unscored. What the loop does not give is
  accuracy beyond a simple rule learner, and we say so.
- **Which course topics does this use?** The four in our proposal. Embedding retrieval over a vector
  index, for coin names (class 4). A tool-using agent in which the model writes code and code verifies it
  (class 10). MCP, to keep the agent's data access limited and logged (class 11). And held-out evaluation
  with baselines and ablations (class 5). We don't train or fine-tune a model: we use a pretrained one
  through its API.
- **Hiding either kind of information changes little for people, so what does matter?** What their
  playbooks lean on most is the coin's own trading: how hard it is being bought at that moment and how
  far along the curve it is, then its holders. Those are also XGBoost's most important columns for
  people. For bots it is one thing, who bought just before. For people no single group decides: hide one
  and the others still show much of it.
- **Why are XGBoost's two numbers the same on slide 16?** It picks a coin at every moment, so how often
  its pick is right and the share of buys it finds are the same number.
- **Why only eight people on the later weeks?** One of the nine made too few buys in those four weeks.
- **An ablation is one run. Are the effects real?** We hid each group once per wallet, and two normal
  runs of the agent already differ by about two points, five to eight for 3pwx. So a change counts only
  when it is clearly bigger. For the two bots it is: 19 and 17 points, against less than one between
  their own runs. For most people it is not.
- **What did you rule out for decu?** On held-out weeks: name clusters from the vector index gain
  nothing, so he doesn't trade a theme. Hiding descriptions and links loses nothing. Influencer buys,
  smart-money buys and tweet reach add at most one point. Hiding who bought just before costs about two
  points, so he is mostly not copying.
- **How does the copy bot filter?** It copies only 3 to 4 percent of the big buys of the traders it
  follows most, almost never after a coin graduates, and mostly coins made from a tweet by a launch tool,
  never mayhem mode. What decides the rest is one of our next steps.
- **Why keep same-block buys as columns if a person can't see them in time?** They are a copy bot's
  trigger. Every column counts only trades that landed before the buy, and the agent is told that a
  person could not have seen same-block buys in time.
- **Did you tune the agent on the test weeks?** We looked at held-out scores while we built it. That's
  why we collected four more weeks afterwards and scored every playbook on them unchanged. The scores
  stay close.
- **Who sets the points and the cut-off?** The agent writes the signs and chooses 1 to 3 points for
  each. Fixed code sets the cut-off on the training weeks. The agent tests each change on validation
  weeks, training weeks that none of its other tools can see.
- **Which part of the agent matters most?** We tested one part alone: the starting checklist from the
  rule learner. Without it, the agent is about as accurate (one-pick F1 76.1 against 76.7 with it, and
  76.4 for the rule learner) and still finds 3pwx's eight wallets by itself. So it doesn't just copy the
  learner's answer. The checklist form and one pick per moment carry most of the accuracy; the validation
  weeks and XGBoost's view after each test are still untested alone.
- **Does the agent only tie the rule learner because it starts from its checklist?** No. We ran it on all
  12 wallets without that tool: it beats the learner on 6 of 12, the same as before. One run per wallet,
  so a small gain from the starting checklist can't be ruled out.
- **What changed from your proposal?** The study is the one we proposed: the agent against XGBoost, a
  single prompt and two ablations, scored by precision and recall on a held-out random 20 percent of
  weeks. We wrote our own small loop instead of using the Agent SDK, a choice for simplicity and
  control (see the SDK question above). The agent has eight tools, not four. Its playbook is a checklist with points instead of separate
  rules, because separate rules can't say which coin of a moment to take. And we added a rule learner as
  a baseline and a second test on later weeks.
- **Does following a playbook make money?** We didn't test that; we test whether the playbook predicts
  his buys. Sells and profit are out of scope.
- **Can you replicate a human trader?** About two thirds of their choices, well above chance. The rest
  isn't in public on-chain data; even XGBoost doesn't find it.
- **Do you use retrieval?** Yes: the agent's `similar_launches` tool searches a Qdrant index of 2.6
  million launch names, only launches before the moment, and puts the closest ones in its context. It
  was called about once per run, and we didn't run the agent without it, so we don't claim it helps.
- **Did you embed images or websites too?** No, only each coin's name and ticker. Images and websites are
  ordinary columns: the image's host and whether the coin has a website, Twitter or Telegram link. In
  follow-up tests we also downloaded about 20 thousand images for three wallets and checked whether a
  coin reused an earlier coin's image, which added nothing, and we looked up each website's kind and its
  domain's age, which helped only three wallets (5yrg, pxgq and 3vun), by one to four points. Image
  embeddings and website text were optional extensions in our proposal, and we did not build them.
- **Why TRUMP on a pump.fun slide?** It traded elsewhere (Meteora); it's there to show the upside of
  memecoins, not the pump.fun flow.
- **What if the trader changes strategy?** We hold out random whole weeks inside the window, and we
  scored every playbook on four weeks collected after the study. The scores stay close to the held-out
  ones.

## 5. Read, in this order

1. Section 4 above.
2. `report/report.pdf`: Results and Limitations.
3. One `playbook.md` each in `results/3pwx/` and `results/decu/`, so you can describe a real one.
