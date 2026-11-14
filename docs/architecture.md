# Architecture

```mermaid
flowchart LR
    subgraph collect["src/collect: data (offline)"]
        dune[(Dune: trades,<br/>launch events)] --> build
        web[(Launch files on IPFS,<br/>Codex fallback)] --> build
        embed[Name embeddings<br/>text-embedding-3-small] --> qdrant[(Qdrant index<br/>2.6M launches)]
        qdrant --> build
        build["build: one moment per first buy<br/>bought coin + ~10 skipped,<br/>~100 columns, pre-buy only"] --> final[(data/final/&lt;wallet&gt;.csv)]
        final --> audit[audit: chain coverage,<br/>leaks, structure]
    end
    subgraph study["src/study: the study"]
        final --> split[data.prepare: set-aside rule,<br/>fixed split, 20% of weeks held out]
        split -- training part --> mcp[MCP server: 7 tools]
        mcp <--> agent[Agent loop<br/>Claude Opus 5.5]
        mcp --> sandbox[Sandbox: runs the<br/>agent's Python]
        qdrant -. similar_launches .-> mcp
        agent -- submitted rules --> judge[Judge: scores on<br/>held-out weeks]
        split -- held-out part --> judge
        judge --> playbook[results/&lt;wallet&gt;/&lt;run&gt;/playbook.md]
        split --> xgb[XGBoost baseline +<br/>shuffled-label test]
    end
    playbook --> eval[evaluate, uncertainty,<br/>figures, report tables]
    xgb --> eval
```

Grey areas are fixed code. The agent can change none of it: it reaches the data only through the seven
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
| Tools over MCP | data access limited to seven auditable calls, every call logged; the same server works in Claude Code for manual exploration | giving the model the CSV |
| The agent writes rules and features as Python, and code scores them (PAL / CodeAct) | language models propose well but compute poorly; the model never computes a precision itself | rules in prose scored by the model |
| A separate judge process, after submission | the agent can never see or optimise held-out scores | scoring inside the loop |
| XGBoost as the ceiling, with a shuffled-label test | says how much the columns carry, and catches leaks | none |
| Two runs of the full agent per wallet; block bootstrap over held-out days | runs differ by up to 14 points of precision, the size of most ablation effects | one run |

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
| `tools.py`, `mcp_server.py` | the seven tools (compare, leaders, sample_examples, similar_launches, add_feature, train_xgb, evaluate) on the training part only |
| `sandbox.py` | runs the agent's Python in a separate process: no imports, files or network; only the columns it reads |
| `agent.py`, `prompts.py` | the agent loop (Claude Opus 5.5), the single prompt, the scripted stand-in (`--mode fake`) |
| `judge.py`, `scorekeeper.py` | fixed scoring on held-out time, after the agent submits |
| `baseline.py` | XGBoost, the shuffled-label leakage test, top columns |
| `run_all.py` | every condition for every wallet; waits while the Anthropic account is empty or the index is down |
| `evaluate.py`, `uncertainty.py`, `figures.py`, `report_tables.py` | the evaluation table, block-bootstrap ranges and tests, the report's figures and tables |
| `demo.py` | the demo's steps (used by `demo/app.py`) |
| `examples.py` | the buys behind a finished playbook: real held-out buys each rule caught, with the wallet it followed or the known traders already in, and buys no rule caught; picked by fixed code from the data, never by the model |
| `rescore.py` | the finished playbooks and the baseline, scored by the same fixed code on data collected after the study: the weeks after the window, and the slow traders' wider comparison set |
| `fomo_rank.py` | ranks a public roster of wallets by profit (how three of the human wallets were chosen) |

`src/project_paths.py` holds every path: the config (`TRADER_CONFIG`), `.env`, the data folder
(`TRADER_DATA_DIR`) and the results folder (`TRADER_RESULTS_DIR`).
