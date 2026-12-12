# Architecture

```mermaid
flowchart LR
    subgraph collect["src/collect: data (offline)"]
        dune[(Dune: trades,<br/>launch events)] --> build
        web[(Launch files on IPFS,<br/>Codex fallback)] --> build
        embed[Name embeddings<br/>text-embedding-3-small] --> qdrant[(Qdrant index<br/>2.6M launches)]
        embed --> build
        build["build: one moment per first buy<br/>bought coin + ~10 skipped,<br/>~100 columns, pre-buy only"] --> final[(data/final/&lt;wallet&gt;.csv)]
        final --> audit[audit: chain coverage,<br/>leaks, structure]
    end
    subgraph study["src/study: the study"]
        final --> split[data.prepare: set-aside rule,<br/>fixed split, 20% of weeks held out]
        split -- training part --> mcp[MCP server: 8 tools<br/>validation weeks kept for tests]
        mcp <--> agent[Agent loop<br/>Claude Opus 5.5]
        mcp --> sandbox[Sandbox: runs the<br/>agent's Python]
        qdrant -. similar_launches .-> mcp
        split --> learner[Rule learner,<br/>no language model]
        learner -. suggest_checklist .-> mcp
        agent -- submitted checklist --> judge[Judge: scores on<br/>held-out weeks]
        split -- held-out part --> judge
        judge --> playbook[results/&lt;wallet&gt;/&lt;run&gt;/playbook.md]
        split --> xgb[XGBoost baseline +<br/>shuffled-label test]
    end
    playbook --> eval[evaluate, compare, uncertainty,<br/>figures, report tables]
    xgb --> eval
    learner --> eval
```

Grey areas are fixed code. The agent can change none of it: it reaches the data only through the eight
tools, and the held-out rows are dropped before its tools start.

## Why it is built this way

| Choice | Why | Alternative considered |
|---|---|---|
| One row per moment: the bought coin and ~10 coins it skipped at that moment | the question is *which* coins a wallet buys among those it could have bought; precision then has a meaning (chance is about 9%) | all coins of the day: millions of easy negatives, and the question becomes "is it a new coin" |
| Skipped coins matched by age (launched within twice the bought coin's age plus 30 s) and still trading | a launch snipe should be compared with other brand-new coins | random live coins: age alone would separate them |
| Moments no skipped coin could resemble are set aside | otherwise a rule like "older than a day" scores 100% by construction (it happened in a first run) | keeping them and warning: the agent found and used the artifact |
| Same-block trades kept, in their own `lead_` columns | for a copy bot they are the trigger; the agent is told a person could not see them in time | dropping them: hides copy-trading entirely |
| Held-out set: a random 20% of whole weeks, fixed seed | strategy drift late in the window should not decide the score; whole weeks keep a day's market together | last 20%: one regime decides everything |
| The agent's loop written on the plain Claude API, not the Agent SDK | the Agent SDK gives the model file and shell access, which would expose the held-out rows | Agent SDK (named in the proposal) |
| Tools over MCP | data access limited to eight auditable calls, every call logged; the same server works in Claude Code for manual exploration | giving the model the CSV |
| The agent writes signs and features as Python, and code scores them (PAL / CodeAct) | language models propose well but compute poorly; the model never computes a precision itself | signs in prose scored by the model |
| The playbook is a checklist: each sign is worth 1 to 3 points, and fixed code sets the two cut-offs | separate yes/no rules cannot say which coin of a moment to take, and a wallet buys one coin at a moment; the model picks points, never a cut-off | a list of separate yes/no rules |
| Validation weeks: about a fifth of the training data, which no tool shows and every test (`evaluate`) scores on | the agent can tell a sign that holds from one fitted to the rows it looked at; it keeps a change only if these weeks improve | testing on the rows it explored |
| A first checklist from the rule learner (`suggest_checklist`) | it is the bar to beat, and it already holds what single columns say, so the agent's turns go to what they cannot say (the wallets it follows, creators, names) | starting from an empty playbook |
| A separate judge process, after submission | the agent can never see or optimise held-out scores | scoring inside the loop |
| XGBoost as the ceiling, with a shuffled-label test | says how much the columns carry, and catches leaks | none |
| Two runs of the full agent per wallet; block bootstrap over held-out days | two runs on one wallet can differ by up to 8 points of F1, so an ablation (one run) is read against that wallet's own spread | one run |
| A second test on weeks collected after the study | we looked at held-out scores while developing the agent, so the held-out weeks are not a fully clean test of it | the held-out weeks only |

## Performance and cost

What keeps a run cheap and the pipeline fast enough for a laptop:

| Where | What | Effect |
|---|---|---|
| Claude calls (`agent.py`) | prompt caching: the instructions and the history, re-sent every turn, are cached | 93% of the agent's input tokens were read from the cache over the study's 48 agent runs, so a run costs about $1.22 instead of about $6.26 |
| The agent's budget (`agent.py`) | at most 40 turns and $5 per run; at the cap the agent gets two more turns, one to submit and one to summarize | no run can overspend, and a capped run is still scored (its last tested playbook if it never submitted) |
| Agent-written code (`sandbox.py`, `tools.py`) | one process per tool call runs the code over every row at once, not one process per row; on tables over 20,000 rows the code must name the columns it reads, and only those columns are sent to the process; the time limit is 30 s plus 1 s per 5,000 rows | a rule runs over 150,000 rows in under a second (measured), and a runaway loop is stopped |
| The comparison design (`experiments/config.toml`) | about 10 skipped coins per buy (`skipped_per_buy`), matched by age, instead of every coin trading at that moment | 506k rows for 12 wallets instead of millions of easy negatives |
| Name similarity (`collect/launch_index.py`, `collect/qdrant_index.py`) | launch times are sorted, so each moment's 6-hour window is found by binary search and scored as one matrix product; the agent's `similar_launches` searches the 2.6M name embeddings through a Qdrant index | the similarity columns are built without comparing every pair of launches, and a search does not scan all 2.6M |
| Collection (`collect/run.py`, `dune.py`, `launch_info.py`, `codex.py`) | Dune queries are cut into weeks, and a file already downloaded is never asked for again, so a rerun resumes where it stopped; Dune failures on Dune's side are retried and SQL errors are not; credit caps per run and per wallet stop a query before it would go over; IPFS gateways are paced per host; Codex answers are cached | an interrupted collection costs nothing to restart, and a bug cannot spend the month's credits |
| XGBoost (`baseline.py`) | the `hist` tree method (binned columns) on 4 threads | the baseline and its shuffled-label test run on a laptop CPU, no GPU |
| Free paths for checking (`--mode fake`, `--fake`) | a scripted stand-in for Claude drives the same tools, judge and reports | the whole demo runs in about 30 s at no cost; the tests and CI use it |
| Rebuilding results (`experiments/evaluate.py`, `run_all.py`) | tables and figures are rebuilt from the saved runs; `run_all` runs only what is missing or older than the data | `--skip-uncertainty` rebuilds every table in seconds; the slow step, the 95% ranges (about 45 minutes, since every playbook is scored again on each resample), can be skipped |

## Module map

**src/collect** (data; `python -m collect.run`)

| Module | Does |
|---|---|
| `run.py` | the collector: runs the steps below per wallet, with Dune credit caps and resumable files |
| `dune.py`, `sql/*.sql` | Dune client (retries Dune-side failures) and the queries: launches, trades, pairs (skipped coins), features, leaders, quote prices |
| `launch_info.py`, `codex.py` | each coin's description, image and links: its launch file (IPFS gateways, paced per host), Codex as fallback |
| `embed.py`, `qdrant_index.py` | name embeddings and the Qdrant launch index (build, parity check, similarity search) |
| `launch_index.py`, `build.py` | joins everything into one row per coin per moment, pre-buy only |
| `verify.py`, `chain_gaps.py`, `audit.py` | Dune against the chain, what each missing transaction does to the rows, and the PASS/WARN/FAIL audit |
| `follow.py`, `images.py` | runs the web steps behind the Dune steps; optional image download |

**src/study** (the study; `python -m study.<module>`)

| Module | Does |
|---|---|
| `data.py` | loads a wallet, sets aside moments no skipped coin could resemble, the fixed held-out split, the column groups |
| `tools.py`, `tools2.py`, `mcp_server.py` | the eight tools, on the training part only. `tools.py` has the exploring tools (compare, leaders, sample_examples, similar_launches, add_feature); `tools2.py` the scoring ones (train_xgb, suggest_checklist, evaluate), the validation weeks it keeps from the exploring tools, and what each test says about where XGBoost disagrees; `mcp_server.py` serves them |
| `sandbox.py` | runs the agent's Python in a separate process: no imports, files or network; only the columns it reads |
| `agent.py`, `prompts.py` | the agent loop (Claude Opus 5.5), the single prompt, the scripted stand-in (`--mode fake`) |
| `judge.py`, `scorekeeper.py` | fixed scoring on held-out time, after the agent submits, both ways (each coin alone, one pick per moment); `scorekeeper.py` also sets a checklist's two cut-offs on training rows |
| `baseline.py` | XGBoost, the shuffled-label leakage test, top columns |
| `run_all.py` | every condition for every wallet; waits while the Anthropic account is empty or the index is down |
| `evaluate.py`, `uncertainty.py`, `figures.py`, `report_tables.py` | the evaluation table, block-bootstrap ranges and tests, the report's figures, tables and number macros |
| `demo.py` | the demo's steps (used by `demo/app.py`) |
| `examples.py` | the buys behind a finished playbook: real held-out buys showing each sign, with the wallet it followed or the known traders already in, and buys the playbook says no to; picked by fixed code from the data, never by the model |
| `checklist.py` | a rule learner with no language model: one round threshold per column, up to ten signs added greedily, 1 point each; a baseline, and the agent's starting point (`suggest_checklist`) |
| `compare.py` | the agent beside its baselines (busiest coin, single prompt, rule learner, XGBoost at the agent's recall), all scored by the same fixed code, each coin alone and one pick per moment, on the held-out weeks and on weeks collected after the study |
| `run_audit.py`, `model_check.py` | how the agent worked, read from its saved tool calls (turns and dollars used, calls per tool, tests per run); and whether XGBoost is a fair ceiling (other settings, columns it never saw) |
| `rescore.py` | the finished playbooks and the baseline, scored by the same fixed code on the slow traders' wider comparison set |
| `fomo_rank.py` | ranks a public roster of wallets by profit (how three of the human wallets were chosen) |

`src/project_paths.py` holds every path: the config (`TRADER_CONFIG`), `.env`, the data folder
(`TRADER_DATA_DIR`) and the results folder (`TRADER_RESULTS_DIR`).
