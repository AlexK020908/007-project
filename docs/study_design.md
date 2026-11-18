# Trader strategy: the study

This part turns a wallet's CSV (from the collector, see `docs/data_pipeline.md`) into a **playbook**: a checklist of readable signs for the coins the wallet buys, scored on time the agent never saw.

## The playbook

A playbook is a checklist of up to twelve *signs*. A sign is a short rule in plain words with round thresholds, worth 1 to 3 points. A coin's score is the sum of the points of the signs it shows. The agent writes the signs and picks the points. Fixed code then sets two cut-offs on training rows, each at the score with the best F1 (precision and recall combined). The playbook is scored two ways:

- **Each coin alone.** A coin is a yes when its score reaches the first cut-off. The buys the playbook says no to are *unexplained*.
- **One pick per moment.** The top-scoring coin of a moment is a yes, when its score reaches the second cut-off. A wallet buys one coin at a moment. Ties go to the higher value of one column: a measure of the coin's buying chosen by code, or a column the agent names.

## The pieces

| Piece | What it does | Costs |
|---|---|---|
| Scorekeeper | the fixed judge. Holds out a random 20% of whole weeks (on short data: days, then hours) and scores playbooks there, both ways. Nothing the agent does can change it or see its held-out scores | free |
| XGBoost baseline | every column into one model: the accuracy ceiling, the columns that matter most, the shuffled-label leakage test, and single columns that nearly answer the question alone | free |
| The 8 tools (MCP server) | compare bought vs skipped coins on any columns; who it copies (leaders); show example rows; similar launches (example rows beside the launches most like them by name in the hours before their moment, from the Qdrant launch index: metas and vamps); add a column from a small piece of Python; train XGBoost (cross-validated: which columns matter, and which way each points); suggest a first checklist (the rule learner's: the bar to beat); score a checklist and submit it (evaluate) | free |
| Launch index (Qdrant) | every launch's name embedding with its launch and take-off times, self-hosted in Docker, searched by similarity inside a time window that ends at the moment (`collect/qdrant_index.py`; `parity` checks it gives the build's meta_ and vamp_ columns) | free |
| Validation weeks | about a fifth of the training data, in whole weeks. No tool shows these rows; they are only scored on. Each test (`evaluate`) scores the checklist on the rows the agent explores and on these weeks, and says where XGBoost disagrees with the checklist's picks | free |
| The agent | Claude Opus 5.5 working through the 8 tools on its own, within a turn and dollar budget, until it submits a playbook. It profiles the wallet, starts from the rule learner's checklist, adds features in Python, tests every change, and keeps it only if the validation weeks improve | about $1.22 and 6 minutes per run |
| Single-prompt comparison | the same model and instructions, given 40 buy moments drawn at random from the training weeks (each with its skipped coins, about 440 rows) and no tools. It writes the same kind of checklist in one go, and the same code sets its cut-offs | about $1 per run |
| Rule learner | no language model: one round threshold per column, then up to ten of these signs chosen on the training weeks, 1 point each (`study.checklist`). A baseline, and the agent's starting point (`suggest_checklist`) | free |
| Busiest coin | no rules: each moment's top coin by one buying column, the column chosen on the training weeks (`study.compare`). A floor for the one-pick question | free |

The agent-written Python runs in a separate process. It can't import anything, open files or reach the network, and it's stopped after 30 seconds (longer on big data). Each piece of code gets only the columns it reads, so a week or more of a busy wallet stays fast. The agent only ever sees the training part; held-out rows are dropped before its tools start.

The agent talks to Claude through the regular Claude API with its own loop, not the Agent SDK named in the proposal. The Agent SDK is Claude Code with file and terminal access, which would let the agent open the held-out data. Here it has the 8 tools and nothing else, a stricter version of the proposal's promise.

## Running it
From the repository folder, with the project's Python (`.venv\Scripts\python`):

1. `-m study.baseline --wallet decu`: XGBoost baseline. Writes `results/decu/baseline.md`.
2. `-m study.agent --wallet decu --mode fake`: a scripted stand-in for Claude. It tests everything around the agent for free.
3. `-m study.agent --wallet decu`: the agent. Needs `ANTHROPIC_API_KEY` in `.env`. The run lands in `results/decu/agent-<time>/`.
4. Comparisons from the proposal:
   - `--mode single-prompt`
   - `--hide offchain` (no description or links)
   - `--hide copytrading` (no who-bought-before, no waiting bots)

   Run the baseline with the same `--hide` to compare like with like.

Settings on the agent: `--max-turns` (default 40), `--budget-usd` (default 5; once spent, the agent is told to submit), `--effort` (default high).

5. `-m study.evaluate`: the evaluation table over every wallet in `experiments/config.toml`: XGBoost, the agent, the single prompt and the two ablations side by side, on held-out time, both ways of scoring, and the means by kind of wallet. Writes `results/evaluation.md` and `.csv`. `python experiments/evaluate.py` runs it with the 95% ranges and tests (`study.uncertainty`), `study.run_audit`, the figures and the report's tables.
6. `-m study.demo --address <wallet>` (add `--mode fake` to rehearse it for free): the demo. Adds the wallet to `experiments/config.toml` (with `--kind`, and `--start`/`--end` for a bot), collects it, runs the baseline and the agent, and prints the playbook's held-out precision and recall, both ways, and its unexplained share, with its path. `--skip-collect` for a wallet already collected.
7. `-m study.run_all --watch --repeats 2`: the whole study for every wallet as its data lands: the baselines, the agent (twice, for the spread between runs), the single prompt and the ablations, then the table. Claude runs wait while the Anthropic account is empty and resume when it has credit. `python experiments/run_study.py` is the same command.
8. `-m pytest tests`: the tests (made-up data and the shipped sample wallet: no Dune, node or Claude).
9. Baselines, comparisons and checks beyond the proposal's:
   - `-m study.checklist`: the rule learner on every wallet. Writes `results/checklist.md`.
   - `-m study.compare --later <folder>`: every system (busiest coin, single prompt, rule learner, agent, XGBoost at the agent's recall) on the held-out weeks and on the weeks after the study. Writes `results/compare.md`. `<folder>` is where the later weeks were collected (`data/README.md`).
   - `-m study.run_audit`: how the agent worked, from its saved tool calls: turns, cost, calls per tool. Writes `results/run_audit.md`.
   - `-m study.model_check`: whether XGBoost is a fair ceiling (other settings, columns it never saw). Writes `results/model_check.md`.
   - `-m study.rescore --data <folder>`: the finished playbooks on the slow traders' wider comparison set. Writes `results/wider_set.md`.
10. The launch index: start Qdrant (`docker run -d --name trader-qdrant --restart unless-stopped -p 127.0.0.1:6333:6333 -p 127.0.0.1:6334:6334 -v trader-qdrant-data:/qdrant/storage qdrant/qdrant:v1.13.4` (a Docker volume: on a folder mounted from Windows, Qdrant stored blocks of all-zero vectors), then `-m collect.qdrant_index build`, and `-m collect.qdrant_index parity --wallet decu` to check it. Without it the similar_launches tool says the index is not reachable and everything else works.

You can also add the tools to Claude Code and explore a wallet yourself:
`claude mcp add trader-study -- <full path to .venv\Scripts\python.exe> -m study.mcp_server --wallet decu`

## What a run leaves behind
Everything goes in `results/<wallet>/<run>/`. The run folders are `agent-<time>`, `agent-offchain-<time>` and `agent-copytrading-<time>` (the ablations), and `single-prompt-<time>`:
- `playbook.md`: for people. The agent's own summary; each sign with its points and its own precision and recall on held-out time and on training; the playbook's two scores (the row "a score of N or more" is each coin alone, the row "one pick per moment" the other); the share of buys left unexplained; XGBoost for comparison; and the code of every feature and sign.
- `transcript.jsonl`: everything Claude wrote and every tool call, for auditing.
- `tool_calls.jsonl`, `state.json`, `playbook.json` (the signs, which the files call `rules`; the two cut-offs; the scores), `run.json` (turns, tokens, cost).

Folders named `superseded-*` hold runs of earlier forms of the playbook and of the single prompt, kept for the record. No table or figure reads them.

## What the trial day showed (one day, before age matching)

| | decu | 9qz7 |
|---|---|---|
| XGBoost picks the bought coin | 91% | 100% |
| What Claude found | buys hot new pairs launched from a tweet through J7 Tracker or Uxento, with big creator buys and snipers; follows two wallets, but only on coins already hot | a bot: snipes launches right behind the creator's own buy, and copies big buys from a list of wallets (named, with counts) plus big buys in general |

## How two earlier concerns were settled
1. **Same-block trades** are kept, in their own `lead_` columns. For a copy bot they are the trigger (it sees the leader's buy before it lands), so dropping them would hide copytrading. The agent is told a person couldn't see them in time, and says when a rule depends on them.
2. **Skipped coins are matched by age.** Each buy draws its skipped coins from coins launched within twice its age plus 30 s. A launch snipe is compared with other brand-new coins, not with ones launched half an hour earlier.
3. **Buys no skipped coin could resemble are set aside** (from 2026-11-01). Skipped coins come only from the launch lists and only up to the skip window, so a bought coin whose launch is not on record, or that is older than every skipped coin, is told apart by construction: the first 5yrg playbook had a rule "older than a day" scored at 100% precision. The same goes for the 'alive' rule: skipped coins must have traded in the last minute, so a bought coin with no trade yet, or quiet for longer than any skipped coin, is told apart too (5yrg's second playbook had "no trades yet" at 100%). `data.prepare` drops all those moments from training and scoring; the baseline and the evaluation table say how many (decu 5.6%; 5yrg 36%: it often buys coins over a day old or coins that have gone quiet, which this study of live new coins does not compare). Results from before the fix are not in the repository.
