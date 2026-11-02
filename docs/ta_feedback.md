# TA feedback

**TODO (team):** record the feedback the TAs gave after the proposal, and what changed because of it.

The proposal (Oct 26) said: "Due to midterms we missed the Oct 16–23 TA meeting; we have emailed the TAs
to reschedule and will apply their feedback."

## Changes made since the proposal, and why

| Proposal | What we did | Why |
|---|---|---|
| Claude Agent SDK for the loop | our own loop on the plain Claude API | the Agent SDK gives the model file and shell access, which would expose the held-out rows |
| Four MCP tools | seven: `compare`, `leaders` and `similar_launches` added | the agent needed a direct way to compare bought and skipped coins, to find who a wallet copies, and to search name similarity |
| Per-minute holder counts for every launch | holders and creator share computed from trades at the moment of each decision | the same information for the rows we use, at a fraction of the data cost |
| Dune Max plan | Dune Plus (25,000 credits a month); the full collection used about 10,600 | queries chunked by week, with credit caps per run and per wallet |
| Haiku for bulk preprocessing | not needed | all preprocessing is SQL and Python |
| Held-out random 20% of weeks | kept; topped up when the drawn weeks hold under 10% of a wallet's buys | one wallet's buys bunched into a few weeks and drew 2 of 142 |
| (not in the proposal) | moments no skipped coin could resemble are set aside | a first run scored a rule "older than a day" at 100% by construction |
| (not in the proposal) | an automated data audit, including Dune against the chain | Dune misses a newer transaction format; we measure what that removes per wallet |
| (not in the proposal) | two runs of the full agent per wallet, block-bootstrap ranges, sign and Wilcoxon tests | runs differ by up to 14 points of precision |
| Extensions: web UI, image embeddings, website/tweet text, meta-window sweep, human eval | not done | the minimum deliverables and their evaluation came first |
