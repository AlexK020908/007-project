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

## 4. Read, in this order

1. `project/presentation_script.md`: the "Likely questions" section at the end (about 30 answers).
2. `report/report.pdf`: Results and Limitations.
3. One `playbook.md` each in `results/3pwx/` and `results/decu/`, so you can describe a real one.
