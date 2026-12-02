# TA feedback

## Status (December 1, 2026)

We received no TA feedback. The proposal (Oct 26) said: "Due to midterms we missed the Oct 16–23 TA
meeting; we have emailed the TAs to reschedule and will apply their feedback." No meeting took
place. When we followed up by email, the TAs replied that they would send feedback on the proposal only
if there was an issue with it; none came. Every change below was made on our own, in response to a problem found in the data or in the
first runs.

## Changes made since the proposal, and why

| Proposal | What we did | Why |
|---|---|---|
| Claude Agent SDK for the loop | our own loop on the plain Claude API | the Agent SDK gives the model file and shell access, which would expose the held-out rows |
| Four MCP tools | eight: `compare`, `leaders`, `similar_launches` and `suggest_checklist` added | the agent needed a direct way to compare bought and skipped coins, to find who a wallet copies and to search name similarity, and a first checklist to start from |
| A playbook of separate rules, each with its precision and recall | a checklist: each rule is a sign worth 1 to 3 points, a coin's score is their sum, and fixed code, not the model, sets the two cut-offs. Each sign still has its own precision and recall | separate yes/no rules cannot say which coin of a moment to take, and a wallet buys one coin at a moment |
| (not in the proposal) | validation weeks: about a fifth of the training data, which no tool shows. Every test (`evaluate`) also scores the checklist on them, and the agent keeps a change only if those weeks improve | so the agent tests on data it has not explored |
| (not in the proposal) | a rule learner without a language model as a further baseline (`study.checklist`); its checklist is also the agent's starting point | to see what the LLM adds over a simple learner on the same data |
| Per-minute holder counts for every launch | holders and creator share computed from trades at the moment of each decision | the same information for the rows we use, at a fraction of the data cost |
| Dune Max plan | Dune Plus (25,000 credits a month); the full collection used about 10,600 | queries chunked by week, with credit caps per run and per wallet |
| Haiku for bulk preprocessing | not needed | all preprocessing is SQL and Python |
| Held-out random 20% of weeks | kept; topped up when the drawn weeks hold under 10% of a wallet's buys | one wallet's buys bunched into a few weeks and drew 2 of 142 |
| (not in the proposal) | a second test: every finished playbook is also scored, unchanged, on weeks collected after the study (21 Oct to 15 Nov) | we looked at held-out scores while developing the agent, so we needed weeks that nothing had seen |
| (not in the proposal) | moments no skipped coin could resemble are set aside | a first run scored a rule "older than a day" at 100% by construction |
| (not in the proposal) | an automated data audit, including Dune against the chain | Dune misses a newer transaction format; we measure what that removes per wallet |
| (not in the proposal) | two runs of the full agent per wallet, block-bootstrap ranges, sign and Wilcoxon tests | two runs on the same wallet can differ by up to 8 points of F1 |
| Extensions: image, website and tweet features | tested after the main study as feature sets (image hash and reuse, website kind and domain age, tweet reach and engagement): none raised XGBoost by a point on the human wallets | `docs/experiments.md`, analysis 5 |
| (not in the proposal) | the finished playbooks re-scored on a wider comparison set for the slow traders | to test the set-aside rule's cost |
| Single prompt, no tools, given example rows | it gets the agent's instructions and 40 buy moments drawn at random from the training weeks, each with its skipped coins. It writes the same kind of checklist, and the same code sets its cut-offs | so that it differs from the agent only in having no tools; a random draw, because a wallet's first days do not represent its eight weeks |
| (not in the proposal) | a check that XGBoost is a fair ceiling (`study.model_check`), and a summary of how the agent worked, read from its saved tool calls (`study.run_audit`) | to know that the ceiling does not depend on the model's settings, and how the agent spends its turns |
| Extensions: web UI, meta-window sweep, human eval | not done | the minimum deliverables and their evaluation came first; the demo is a CLI |
