# Step-by-step tutorial

From a fresh machine to a playbook, then to the study's full results. Commands are for Windows
(PowerShell or Git Bash); on macOS or Linux use `.venv/bin/python` in place of `.venv\Scripts\python`.

## 1. Prerequisites

| Need | For | Cost |
|---|---|---|
| Python 3.12 and Git | everything | free |
| An Anthropic API key | the agent and the single prompt | about $1.22 per agent run, $1.00 per single prompt |
| Docker Desktop | the launch index (Qdrant) behind the `similar_launches` tool | free |
| Dune, Codex and OpenRouter keys | collecting new wallets only | Dune Plus plan (the full study used ~10,600 credits); Codex free tier; ~$1 of embeddings |

Nothing here trains a model on a GPU: a laptop is enough. The demo on the shipped sample needs no
data keys, and with `--fake` no key at all.

## 2. Install

```bash
git clone <this repository> trader-strategy-agent
cd trader-strategy-agent
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pip install -e .          # makes src/ importable: python -m study..., python -m collect...
.venv\Scripts\python -m pytest                    # 49 tests, about 45 s; all should pass
```

The tests use made-up data and the shipped sample wallet only: no keys, no network. Most are unit
tests of one part each (the split, the scorer, the sandbox, the collector's retries). The two in
`tests/test_demo.py` are integration tests: one runs the whole demo on the sample wallet (baseline,
the agent loop through its MCP tool server with the scripted stand-in for Claude, the judge, the
report), the other checks that a bad address is refused with a clear message. GitHub runs the tests
and the free demo on every push (`.github/workflows/tests.yml`; the badge at the top of the README).

## 3. Environment setup

1. Copy `.env.example` to `.env` and fill in the keys you need (each on its own line, `NAME=value`).
   `.env` is in `.gitignore`; never commit it.
2. Optional: `TRADER_DATA_DIR=` in `.env` keeps the collected data (several GB) outside the repository.
3. The launch index, for the agent's `similar_launches` tool (skip it to try the demo; the tool then
   says the index is not reachable and everything else works):

   ```bash
   docker run -d --name trader-qdrant --restart unless-stopped -p 127.0.0.1:6333:6333 -p 127.0.0.1:6334:6334 \
       -v trader-qdrant-data:/qdrant/storage qdrant/qdrant:v1.13.4
   .venv\Scripts\python -m collect.qdrant_index build                 # needs the collected launch list (step 5)
   .venv\Scripts\python -m collect.qdrant_index parity --wallet tried  # checks it against the data: expect 100%
   ```

   Use a Docker volume as above, not a folder mounted from Windows (see Troubleshooting).
   After a restart, start Docker Desktop and `docker start trader-qdrant`.

Settings for the study (the wallets, the window, how skipped coins are sampled, Dune credit caps) are in
`experiments/config.toml`, with a comment on each.

## 4. Usage examples

### 4.1 The demo: an address in, a playbook out

```bash
.venv\Scripts\python demo/app.py --sample --fake           # no key, no cost: a scripted stand-in for Claude
.venv\Scripts\python demo/app.py --sample                  # the real agent (ANTHROPIC_API_KEY)
.venv\Scripts\python demo/app.py --sample --max-turns 10   # a shorter live run: about 3.5 minutes, $0.60
```

The real agent takes about 5 minutes and $1 on this wallet (a run averages 6 minutes and $1.22 over the
study's wallets). A demo run on the sample wallet is saved under `results/demo/tried/`, so it never mixes
with the study's own runs of this wallet in `results/tried/`. What it prints, shortened; the playbook is from one of the study's runs on this wallet
(`results/tried/agent-20261117-221357`), and a new run writes its own signs, so its numbers will differ:

```
== 1. The wallet: 4xP2DwRx5yEibFKZ9sRuf14SXanLPXMuAy4y35xCJPS (human)
   sample data for tried: copied to ...\data\final
== 2. XGBoost baseline (the accuracy ceiling, and the leakage test)
   ...
== 3. The agent (Claude Opus 5.5 with eight tools)
  turn 1: compare, leaders  ($0.05)
  turn 2: compare, compare  ($0.11)
  turn 3: train_xgb, suggest_checklist  ($0.16)
  turn 4: evaluate  ($0.19)
  ...

This wallet doesn't buy fresh launches. It buys the coin that is already running hot: more than 5 SOL of buying in the last 30 seconds, ...

The playbook, scored on 41 buys in held-out time the agent never saw:
  sign                  points  precision  recall  what it says
  flow_30s                   2        47%     85%  5+ SOL bought in the last 30 s
  recent_trade               1        18%     95%  a trade in the last 5 s
  very_busy                  1        68%     32%  10+ SOL bought in the last 5 s
  big_mcap                   2        29%     95%  market cap 50+ SOL (curve ~40%+ or graduated)
  pumped                     1        34%     85%  price up 2x+ since first trade
  bots_waiting               1        34%     66%  10+ wallets with failed txs waiting
  pro_launch                 1        18%     66%  tweet link via third-party launch tool, OR creator with 3+ earlier coins that filled their
  known_in                   1        33%     22%  a known wallet bought before
  a score of 8 or more                84%     51%  each coin judged alone (49% of its buys unexplained; chance precision is about 9%)
  one pick per moment                 80%     80%  the top-scoring coin of each moment, if it scores 1 or more, ties to the higher tape_sol_in_30s

Full playbook: ...\results\tried\agent-20261117-221357\playbook.md
Agent: 21 turns, $0.99, 297 s

What the signs caught: real buys from held-out time, read from the data, not written by the model.
(the SOL figure is its first buy; result: SOL it got back minus all the SOL it put into the coin, including later buys, unsold counting as nothing; each block opens on Solscan)

  flow_30s: caught 35 of 41 held-out buys
    2026-09-07 02:38  $Anthropic                     4.94 SOL  result -5.82 SOL    https://solscan.io/block/444953708
    ...
  below the cut-off: 20 of 41 held-out buys, for example
    ...
```

The line before the table is the agent's own summary in one sentence. The table lists each sign with its
points and its own precision and recall on the held-out weeks (a long description is cut at 90 characters).
Its last two rows are the playbook's scores. *A score of N or more* judges each coin alone; the buys it says
no to are unexplained. *One pick per moment* takes the top-scoring coin of a moment. Fixed code set both
cut-offs on training rows.

The last part lists, for each sign, up to three real held-out buys showing it (time, coin, size, what the
wallet made or lost on the coin, and the block on Solscan), then buys below the playbook's cut-off. When a
sign looks at copy-trading signals, each buy also shows the wallet it bought behind (how much, how many
blocks or places earlier, how often it followed that wallet before) or the known traders already in (for
example "decu, 33 s before it"). Fixed code picks these from the data (`src/study/examples.py`), never the
model, so every line can be checked; `examples.md` in the run's folder has the same buys with every coin,
block and wallet linked. For a finished run: `python -m study.examples --wallet tried`.

With `--fake` the output has the same shape, without the summary line. The stand-in's two signs are fixed
(`hot` and `crowded`, 1 point each), so its numbers are the same on every run. The real agent's signs are its
own: on this wallet the study's two runs wrote 10 and 8 signs, and averaged 81% precision and 52% recall
judging each coin alone and 81% / 79% for one pick per moment. The full playbook (`playbook.md` in the run's
folder) has the agent's profile of the wallet, who it copies, each sign's precision and recall on held-out
and training time, and the code of every sign.

Any other wallet: `demo/app.py --address <address> --kind human` collects it first (Dune and Codex keys;
minutes for a quiet wallet, hours for a busy one), then runs the same steps. `demo/sample_inputs.json`
lists four of the study's wallets.

### 4.2 Reproduce the report's tables and figures from the shipped results (no keys)

```bash
.venv\Scripts\python experiments/evaluate.py --skip-uncertainty   # seconds
.venv\Scripts\python experiments/evaluate.py                      # also the 95% ranges: needs the collected data, ~45 min
```

Outputs: `results/evaluation.md` (the table), `results/uncertainty.md` (ranges, each run, significance
tests), `results/run_audit.md` (how the agent worked), `results/figures/`, `results/report_tables/`. The
notebook `notebooks/results_analysis.ipynb` walks through the same results.

### 4.3 Run the study on collected wallets

```bash
.venv\Scripts\python experiments/run_study.py                 # every condition for every wallet; skips finished ones
.venv\Scripts\python experiments/run_study.py --only tried    # one wallet
.venv\Scripts\python -m study.baseline --wallet tried          # one condition at a time:
.venv\Scripts\python -m study.agent --wallet tried                       # the agent: about $1.20 and 6 minutes a run
.venv\Scripts\python -m study.agent --wallet tried --mode single-prompt
.venv\Scripts\python -m study.agent --wallet tried --hide offchain      # or --hide copytrading
.venv\Scripts\python -m study.checklist                                 # the rule learner, no model, every wallet
.venv\Scripts\python -m study.compare --later <folder>                  # every system side by side, on held-out and later weeks
.venv\Scripts\python -m study.run_audit                                 # how the agent worked, from its saved tool calls
.venv\Scripts\python -m study.model_check                               # is XGBoost a fair ceiling? (about 10 minutes)
.venv\Scripts\python -m study.rescore --data <folder>                   # the slow traders' wider comparison set
```

`<folder>` is where a later collection was written (`data/README.md`). Each run writes
`results/<wallet>/<condition>-<time>/`: `playbook.md` for people, `transcript.jsonl` (everything Claude wrote
and every tool call), `tool_calls.jsonl`, `playbook.json`, `run.json` (turns, tokens, cost, time). Folders
named `superseded-*` are runs of earlier forms of the playbook and of the single prompt; nothing reads them.

### 4.4 Collect and audit a new wallet

1. Add it to `experiments/config.toml` (`[[wallets]]` with `name`, `kind`, `address`; a very active wallet,
   such as a sniper, can get its own short `start` and `end`, since Dune charges by the row).
2. `.venv\Scripts\python -m collect.run --show-sql --wallet <name>` prints the Dune queries and spends nothing.
3. `.venv\Scripts\python -m collect.run --wallet <name>` collects it (the shared launch list is reused).
4. `.venv\Scripts\python -m collect.audit --wallet <name> --chain` checks it, including Dune against the
   chain; read `data/final/<name>_audit.md` (PASS / WARN / FAIL, each with its numbers).

`docs/data_pipeline.md` explains each collection step and its cost; `docs/data_columns.md` every column.

### 4.5 Explore a wallet yourself with the agent's tools

The eight tools are an MCP server, so Claude Code (or any MCP client) can use them directly:

```bash
claude mcp add trader-study -- <full path to .venv\Scripts\python.exe> -m study.mcp_server --wallet tried
```

## 5. Troubleshooting

| What you see | Why | What to do |
|---|---|---|
| `ModuleNotFoundError: No module named 'study'` | the project is not installed in the environment | `.venv\Scripts\python -m pip install -e .` |
| `UnicodeEncodeError` on the Windows console | the console's code page | set `PYTHONIOENCODING=utf-8` |
| `ANTHROPIC_API_KEY is not set` (the demo) or `ANTHROPIC_API_KEY is empty in .env` (`study.agent`) | no key in `.env` | add it, or use `--fake` (`--mode fake` for `study.agent`) |
| `credit balance is too low` | the Anthropic account is empty | add credit; `run_study.py --watch` resumes by itself on the next pass |
| `The Claude API refused the key` | the key in `.env` is wrong, deleted or disabled | create a new one at platform.claude.com and replace it |
| `the launch index (Qdrant) is not reachable`, or `agent runs waiting: the launch index ... is not reachable` | Docker is not running (it does not start by itself after a restart) | start Docker Desktop, `docker start trader-qdrant`; agent runs wait rather than run without the tool |
| Similarity scores above 1, or many identical results | the index was built on a folder mounted from Windows, where Qdrant stored blocks of all-zero vectors | use a Docker volume (`-v trader-qdrant-data:/qdrant/storage`), rebuild, and check with `parity` |
| Dune `Failed to generate splits` or a shard error | a failure on Dune's side | nothing: the client retries 6 times (up to 10 minutes apart); a rerun resumes, skipping finished files |
| `stopped before ... credit cap` | `[dune] max_credits_per_run` or `max_credits_per_wallet` in the config was reached | raise the cap deliberately, or wait for the next month's credits |
| Codex `exceeded its usage limit` | the free plan's monthly limit | the build continues without Codex; later run `-m collect.run --wallet <name> --steps codex,build` |
| Launch details: `turned away by busy hosts` | IPFS gateways rate-limit scripts | nothing: busy hosts rest and are retried; a rerun resumes |
| Audit FAIL: `Dune against the chain` | Dune does not decode a newer Solana transaction format | read `<name>_chain_gaps.txt`: if under ~5% of first buys are missing, keep the wallet with a note; otherwise exclude it (`exclude = "reason"` in its config entry) |
| Audit: chain check `not checked` | the wallet's accounts are named by tens of millions of failed transactions (copy bots) | expected; nothing to do |
| `held out ... (too few to judge)` in the table | under 30 held-out buys | read the playbook, but do not compare its scores |
| A wallet with a third of its buys `set aside` | it buys coins older than the study's skipped coins can be (slow traders) | expected; see the report's limitations |

Known limits of the method, and why each design choice was made, are in `docs/study_design.md` and
`docs/architecture.md`.
