# Reverse-Engineering a Crypto Trader's Strategy with an LLM Agent

COMS E6998-007 (Fall 2026) final project. Team: Zixuan Kang (zk2325), Jason Lin (jl7677).

Every memecoin trade on Solana is public and tied to a wallet, so traders copy profitable wallets
without knowing *why* those wallets buy. This project turns a wallet's trade history into a **playbook**:
a few readable rules for which coins it buys, each with its precision and recall on held-out weeks the
rules were not written on, and the share of the wallet's buys no rule explains.

An agent built on Claude Opus 5.5 explores a table of the wallet's decisions (each buy beside ~10 coins it
could have bought at the same moment, described only by what was known before the buy) through seven
tools served over MCP. It writes features and rules as Python that fixed code runs, and submits a playbook
that a separate judge scores on held-out time. We compare it with XGBoost (the accuracy ceiling), a single
prompt without tools, and the agent with the off-chain or the copy-trading columns hidden.

## Results

Twelve wallets (9 human traders, 2 copy-trading bots, 1 sniper bot; 506k rows), scored on a random 20% of
weeks the agent never saw. P and R are the playbook's precision and recall; chance precision is about 9%.

| Wallets | XGBoost picks the bought coin | Agent P / R | Single prompt P / R | Buys the agent's rules leave unexplained |
|---|---|---|---|---|
| Bot (1) | 99% | 93% / 90% | 70% / 72% | 10% |
| Copytraders (2) | 100% | 91% / 94% | 77% / 86% | 6% |
| Humans (9) | 78% | 55% / 68% | 56% / 50% | 32% |

- **Agent vs. single prompt:** the agent's recall is higher on 12 of 12 wallets (mean +16 points; sign test
  and Wilcoxon p < 0.001); precision is no different (higher on 8 of 12, p = 0.39).
- **Ablations:** hiding who bought just before costs the copy bot buek 26 points of precision and the
  sniper bot 9qz7 12 points of precision and 13 of recall; hiding the coins' descriptions and links has no
  consistent effect.
- **Runs differ:** two runs of the same agent differ by up to 14 points of precision, so every number above
  is the mean of two runs, and ablations are read against that spread.
- **Cost:** about $0.61 and 3 minutes per agent run.

![Agent vs. single prompt](results/figures/agent_vs_single.png)

Per wallet: `results/evaluation.md`; 95% ranges, each run and the tests: `results/uncertainty.md`; the
playbooks: `results/<wallet>/agent-*/playbook.md`; walked through in `notebooks/results_analysis.ipynb`.

## Repository

```
README.md               this file: setup, demo and experiment commands
requirements.txt        pinned dependencies (Python 3.12); pyproject.toml makes src/ importable
.env.example            the keys, as placeholders (copy to .env; never commit .env)
src/
  collect/              data pipeline: Dune queries, launch details, Codex, name embeddings, Qdrant index, audit;
                        candidates/ builds the candidate feature sets of docs/experiments.md
  study/                the study: data split, the agent's 7 MCP tools, sandbox, agent loop, judge, XGBoost,
                        run_all, evaluation, uncertainty, figures, report tables, demo steps, the buys behind
                        a playbook (examples); the follow-ups
                        rules_vs_model, distill_test, feature_test, playbook_variants, and rescore (the
                        finished playbooks on later weeks and on the slow traders' wider comparison set)
  project_paths.py      every path (config, .env, data, results)
demo/
  app.py                the demo: an address in, a playbook out (CLI)
  sample_inputs.json    the study's wallets; 'tried' ships with its data
experiments/
  config.toml           the experiment settings: wallets and their kinds, window, sampling, Dune credit caps
  config_after_window.toml, config_slow_traders.toml
                        the two later collections: the weeks after the window; a wider comparison set
  run_study.py          every condition for every wallet (baselines, agent x2, single prompt, ablations)
  evaluate.py           rebuilds every result: table, 95% ranges and tests, figures, report tables
results/                every run: playbooks, transcripts, tool calls, costs; evaluation.md, uncertainty.md, figures/
notebooks/
  results_analysis.ipynb  the results walked through: comparisons, ablations, run spread, error analysis, cost
docs/
  tutorial.md           step by step: install, environment, usage examples, troubleshooting
  architecture.md       the system, why each design choice, module map
  study_design.md       the study's pieces and settings
  data_pipeline.md      each collection step and its cost
  data_columns.md       every column of a wallet's table
  ta_feedback.md        TA feedback and the changes since the proposal
  experiments.md        follow-up analyses (what we tried, what it showed) and what to explore next
report/                 the final report (IEEE LaTeX; compile main.tex on Overleaf)
slides/
  presentation.pdf      the presentation slides (16 slides)
tests/                  38 tests: collector, audit, study harness, and a demo smoke test
data/
  README.md             data access and preprocessing
  sample/               one complete wallet (tried), so the demo and tests run without data keys
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pip install -e .
.venv\Scripts\python -m pytest                      # 38 tests, ~25 s
.venv\Scripts\python demo/app.py --sample --fake    # the demo, no key and no cost (~25 s)
```

With `ANTHROPIC_API_KEY` in `.env` (copy `.env.example`): `demo/app.py --sample` runs the real agent
(about 3 minutes, about $0.60). `docs/tutorial.md` covers the rest: the launch index, collecting new
wallets, every experiment command, and troubleshooting.

## Reproducing the results

| What | Command | Needs | Time, cost |
|---|---|---|---|
| Tables and figures from the shipped runs | `python experiments/evaluate.py --skip-uncertainty` | nothing | seconds |
| The 95% ranges and tests | `python experiments/evaluate.py` | the collected data | ~45 min, free |
| Every condition for every wallet | `python experiments/run_study.py` | Anthropic key, collected data, launch index | ~3 min and ~$0.61 per agent run; 60 runs |
| The data | `python -m collect.run`, then `python -m collect.audit --chain` | Dune, Codex, OpenRouter keys | hours; ~10,600 Dune credits |
| Follow-up analyses and candidate features | the commands in `docs/experiments.md` | the collected data; some sets need Dune or slow public APIs | free to ~460 Dune credits; hours of fetching |

Model: `claude-opus-5-5`, effort high, at most 40 turns and $5 per run (`src/study/agent.py`); the
instructions are in `src/study/prompts.py`; every run's full transcript is in `results/<wallet>/<run>/`.
The held-out split is fixed (seed 0) and the same for every condition.

## Limits

Dune does not decode a newer Solana transaction format, which removes up to 7.5% of a wallet's buys
(measured per wallet by the audit). Slow traders buy coins older than the comparison design can match, so
a third of their buys are set aside. Two held-out weeks per wallet, one split, two runs of the full agent
and one of each other condition. No user study. Details in the report and `docs/study_design.md`.
