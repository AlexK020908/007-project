# Reverse-Engineering a Crypto Trader's Strategy with an LLM Agent

[![tests](https://github.com/AlexK020908/007-project/actions/workflows/tests.yml/badge.svg)](https://github.com/AlexK020908/007-project/actions/workflows/tests.yml)

COMS E6998-007 (Fall 2026) final project. Team: Zixuan Kang (zk2325), Jason Lin (jl7677), Zhengze Jiang (zj2490).

Demo video: <https://drive.google.com/file/d/12ej7cM7_O4n0z154S_xnkcV-RKIUQ55s/view>

Every memecoin trade on Solana is public and tied to a wallet, so traders copy profitable wallets
without knowing *why* those wallets buy. This project turns a wallet's trade history into a **playbook**:
a short checklist of readable rules for which coins it buys, each with its precision and recall on
held-out weeks the rules were not written on, and the share of the wallet's buys the playbook leaves
unexplained.

An agent built on Claude Opus 5.5 explores a table of the wallet's decisions (each buy beside ~10 coins it
could have bought at the same moment, described only by what was known before the buy) through eight
tools served over MCP. It writes features and rules as Python that fixed code runs, and submits a
checklist of up to twelve rules ("signs"), each worth 1 to 3 points. Fixed code sets the score at which a
coin counts as a buy, and a separate judge scores the playbook on held-out time. We compare it with
XGBoost (the accuracy ceiling), the same model given a single prompt without tools, a simple rule learner
that uses no language model, and the agent with the off-chain or the copy-trading columns hidden. Every
playbook is also scored, unchanged, on four weeks collected after the study.

## Results

Twelve wallets (9 human traders, 2 copy-trading bots, 1 sniper bot; 506k rows), scored on a random 20% of
weeks the agent never saw. P / R are precision and recall; chance precision is about 9%. A playbook is
scored two ways: *each coin alone* (is this a coin the wallet buys?) and *one pick per moment* (of the
coins at a moment, the playbook takes its top-scoring one, because a wallet buys one coin at a time).

| Wallets | XGBoost picks the bought coin | Agent, each coin alone P / R | Buys left unexplained | Agent, one pick P / R |
|---|---|---|---|---|
| Bot (1) | 99% | 96% / 94% | 6% | 99% / 99% |
| Copytraders (2) | 100% | 95% / 92% | 8% | 98% / 99% |
| Humans (9) | 78% | 61% / 64% | 36% | 70% / 69% |

Humans, one pick per moment, P / R, against the baselines:

| | Busiest coin (no rules) | Single prompt | Rule learner (no LLM) | Agent | XGBoost precision at the agent's recall |
|---|---|---|---|---|---|
| Held-out weeks (9 wallets) | 52% / 53% | 66% / 66% | 70% / 68% | 70% / 69% | 83% |
| Four weeks after the study (8 wallets) | 50% / 51% | 60% / 61% | 67% / 66% | 69% / 68% | 80% |

- **Agent vs. single prompt:** the agent's F1 (precision and recall combined) is higher on 10 of 12
  wallets on the held-out weeks (sign test p = 0.04) and on all 11 wallets that can be tested on the later
  weeks. It is far ahead on the bots, where its tools find whom the wallet copies, and a little ahead on
  the humans.
- **A rule learner with no language model is about as accurate as the agent.** The accuracy comes from
  the playbook's form (points that add up, a cut-off set by code, one coin per moment) and from testing on
  data. The LLM adds signs that no single column holds (for 3pwx, the eight wallets it follows), a
  description of the trader in words, and its own caveats.
- **Ablations:** hiding who bought just before costs the copy bot buek 19 points of F1 and the sniper bot
  9qz7 17; hiding the coins' descriptions and links has no consistent effect.
- **XGBoost stays ahead on the humans** by 11 to 13 points of precision: there, readable rules still cost
  accuracy.
- **Runs agree:** two runs of the agent differ by about 2 points of F1 or less for 9 of 12 wallets (3pwx:
  5 to 8), and every agent number is the mean of two runs.

**Cost:** about $1.22 and 6 minutes per run of the agent; the study's 72 Claude runs cost about $84.

![Agent vs. single prompt](results/figures/agent_vs_single.png)

Per wallet: `results/evaluation.md`; 95% ranges, each run and the tests: `results/uncertainty.md`; every
system side by side, on the held-out weeks and on the later weeks: `results/compare.md`; how the agent
worked: `results/run_audit.md`; the playbooks: `results/<wallet>/agent-*/playbook.md`; walked through in
`notebooks/results_analysis.ipynb`. Folders named `superseded-*` hold runs of earlier versions, kept for
the record; no result reads them.

## Repository

```
README.md               this file: setup, demo and experiment commands
.github/workflows/      CI: the tests and the free demo on every push (Linux, Python 3.12)
requirements.txt        pinned dependencies (Python 3.12); pyproject.toml makes src/ importable
.env.example            the keys, as placeholders (copy to .env; never commit .env)
src/
  collect/              data pipeline: Dune queries, launch details, Codex, name embeddings, Qdrant index, audit;
                        candidates/ builds the candidate feature sets of docs/experiments.md
  study/                the study: data split, the agent's 8 MCP tools (tools, tools2), sandbox, agent loop,
                        judge, XGBoost, run_all, evaluation, uncertainty, figures, report tables, demo steps,
                        the buys behind a playbook (examples); a rule learner with no model (checklist);
                        compare (every system side by side, on held-out and on later weeks); run_audit (how
                        the agent worked); the follow-ups rules_vs_model, distill_test, feature_test,
                        model_check, and rescore (the playbooks on the slow traders' wider comparison set)
  project_paths.py      every path (config, .env, data, results)
demo/
  app.py                the demo: an address in, a playbook out (CLI)
  sample_inputs.json    four of the study's wallets; 'tried' ships with its data
experiments/
  config.toml           the experiment settings: wallets and their kinds, window, sampling, Dune credit caps
  config_after_window.toml, config_slow_traders.toml
                        the two later collections: the weeks after the window; a wider comparison set
  run_study.py          every condition for every wallet (baselines, agent x2, single prompt, ablations)
  evaluate.py           rebuilds every result: table, 95% ranges and tests, run audit, figures, report tables
results/                every run: playbooks, transcripts, tool calls, costs; evaluation.md, uncertainty.md,
                        compare.md, figures/
notebooks/
  results_analysis.ipynb  the results walked through: baselines, later weeks, ablations, run spread, errors, cost
docs/
  tutorial.md           step by step: install, environment, usage examples, troubleshooting
  architecture.md       the system, why each design choice, performance and cost, module map
  study_design.md       the study's pieces and settings
  data_pipeline.md      each collection step and its cost
  data_columns.md       every column of a wallet's table
  ta_feedback.md        TA feedback and the changes since the proposal
  experiments.md        follow-up analyses (what we tried, what it showed) and what to explore next
report/                 the final report (IEEE LaTeX; compile main.tex on Overleaf)
  report.pdf            the compiled report (16 pages)
slides/
  presentation.pdf      the presentation slides (21 slides)
  presentation.pptx     the same slides in PowerPoint, with speaker notes
  script.md             the talk, split between the three speakers
  practice/             each speaker's part, how to run the live demo, and a study guide for questions
tests/                  49 tests: unit tests (collector, audit, split, scoring, sandbox, reading the single
                        prompt's answer) and integration tests (the whole demo on the sample wallet, through
                        the MCP tool server, with the scripted stand-in for Claude)
data/
  README.md             data access and preprocessing
  sample/               one complete wallet (tried), so the demo and tests run without data keys
```

## Quick start

Python 3.12. On macOS or Linux, write `.venv/bin/python` where these say `.venv\Scripts\python`.

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pip install -e .
.venv\Scripts\python -m pytest                      # 49 tests, ~45 s
.venv\Scripts\python demo/app.py --sample --fake    # the demo, no key and no cost (~25 s)
```

With `ANTHROPIC_API_KEY` in `.env` (copy `.env.example`): `demo/app.py --sample` runs the real agent
(about 5 minutes and $1 on this wallet; add `--max-turns 10` for a run of about 3.5 minutes). Demo runs
on the sample wallet are saved under `results/demo/`, apart from the study's runs. `docs/tutorial.md`
covers the rest: the launch index, collecting new wallets, every experiment command, and troubleshooting.

## Reproducing the results

| What | Command | Needs | Time, cost |
|---|---|---|---|
| Tables and figures from the shipped runs | `python experiments/evaluate.py --skip-uncertainty` | nothing | seconds |
| The 95% ranges and tests | `python experiments/evaluate.py` | the collected data | ~45 min, free |
| Every condition for every wallet | `python experiments/run_study.py` | Anthropic key, collected data, launch index | ~6 min and ~$1.22 per agent run; 60 runs, about $71 |
| The data | `python -m collect.run`, then `python -m collect.audit --chain` | Dune, Codex, OpenRouter keys | hours; ~10,600 Dune credits |
| Every system side by side, on held-out and later weeks | `python -m study.compare --later <folder>` | the collected data, and the later weeks (`experiments/config_after_window.toml`, ~3,600 Dune credits) | ~40 min, free |
| The agent without the rule learner's starting checklist | `python -m study.agent --wallet <name> --no-starter` for each wallet, then `python -m study.no_starter --later <folder>` | Anthropic key, collected data, launch index | 12 runs, about $14 |
| The rule learner; how the agent worked; whether XGBoost is a fair ceiling | `python -m study.checklist`, `study.run_audit`, `study.model_check` | the collected data (`run_audit`: nothing) | minutes, free |
| Follow-up analyses and candidate features | the commands in `docs/experiments.md` | the collected data; some sets need Dune or slow public APIs | free to ~460 Dune credits; hours of fetching |

Model: `claude-opus-5-5`, effort high, at most 40 turns and $5 per run (`src/study/agent.py`); the
instructions are in `src/study/prompts.py`; every run's full transcript is in `results/<wallet>/<run>/`.
The held-out split is fixed (seed 0) and the same for every condition.

## Limits

Dune does not decode a newer Solana transaction format, which removes up to 7.5% of a wallet's buys
(measured per wallet by the audit). Slow traders buy coins older than the comparison design can match, so
a third of their buys are set aside. Two held-out weeks per wallet, one split, two runs of the agent and
one of each other condition. Of the agent's parts only the starting checklist was tested alone
(`results/no_starter.md`); the validation weeks and XGBoost's view after each test were not. No formal user study: four traders gave informal feedback on a playbook. Details in the report and
`docs/study_design.md`.
