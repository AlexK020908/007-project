# Data: access and preprocessing

The collected data is about 4.7 GB (1.2 GB of final per-wallet tables) and is not in the repository.
`data/sample/` holds one complete wallet (`tried`, 2,188 rows, 5 MB) so the demo and the tests run
without any data keys. Everything else is rebuilt by `src/collect` from public blockchain data.

## Sources

| Source | What | Access |
|---|---|---|
| Dune ([dune.com](https://dune.com)) | pump.fun launch and trade events, DEX trades, failed transactions (Solana) | API key (`DUNE_API_KEY`); Plus plan |
| Each coin's launch metadata file (IPFS gateways, launch-tool hosts) | description, image link, Twitter, website, Telegram, as at launch | public; paced per host |
| Codex ([codex.io](https://www.codex.io)) | the same details when the launch file is gone (answers as of today) | API key (`CODEX_API_KEY`) |
| OpenRouter (OpenAI `text-embedding-3-small`) | an embedding of each launch's name, for metas and vamps | API key (`OPENROUTER_API_KEY`), about $1 |
| A Solana node (public by default) | the audit's check of Dune against the chain | none (`RPC_URL` optional) |

All of it is public on-chain data or public metadata; wallets are pseudonymous addresses, and we make
no attempt to link them to people.

## Rebuilding it

Wallets, the window (24 Aug to 21 Oct 2026), sampling and credit caps are in `experiments/config.toml`.

```bash
.venv\Scripts\python -m collect.run --show-sql --wallet tried   # print the queries; spends nothing
.venv\Scripts\python -m collect.run                             # every wallet (resumable; finished files are skipped)
.venv\Scripts\python -m collect.audit --chain                   # check every wallet
.venv\Scripts\python -m collect.qdrant_index build              # the launch index (Docker; see docs/tutorial.md)
```

The steps (details and costs in `docs/data_pipeline.md`):

1. **launches** (Dune): every pump.fun launch from a week before the window, with when each took off and graduated; shared by every wallet.
2. **prices** (Dune): hourly rates to SOL for coins priced in another token.
3. **embed** (OpenRouter): name embeddings, then the Qdrant index.
4. **trades** (Dune, a week per query): the wallet's trades.
5. **rows** (Dune): each first buy and up to 10 coins it skipped at that moment, launched about as recently and still trading, each described as just before the buy.
6. **leaders** (Dune): every big buy by other wallets, and whether this wallet bought right after (who it copies).
7. **details** (web) and **codex**: each coin's launch details.
8. **build** (local): one table per wallet, `data/final/<wallet>.csv`.

## Two later collections

Collected in November 2026 with the same code, each into a folder of its own so the study's data is
never touched (`TRADER_CONFIG` picks the config, `TRADER_DATA_DIR` the folder):

| Config | What | Dune credits |
|---|---|---|
| `experiments/config_after_window.toml` | the weeks after the study window (21 Oct to 15 Nov; the config's end day, 16 Nov, is not included), every study wallet, for scoring the finished playbooks on later time | about 3,600 |
| `experiments/config_slow_traders.toml` | the study's weeks for the four slow traders (5yrg, pxgq, tried, sneakky), with skipped coins up to 3 days old and quiet up to 15 minutes | 1,684 |

```bash
TRADER_CONFIG=experiments/config_after_window.toml TRADER_DATA_DIR=<folder> .venv/Scripts/python -m collect.run
TRADER_CONFIG=experiments/config_slow_traders.toml TRADER_DATA_DIR=<folder> .venv/Scripts/python -m collect.run --steps rows,details,codex,build
.venv/Scripts/python -m study.compare --later <folder>        # every system on the held-out and the later weeks
.venv/Scripts/python -m study.rescore --data <folder>         # the slow traders' wider set
```

The slow-trader collection reuses the study's launch, trade and leader files (copy them into its folder
first; only the rows differ). `study.compare` writes `results/compare.md`: the agent beside the busiest
coin, the single prompt, the rule learner and XGBoost, each coin alone and one pick per moment, on the
held-out weeks and on the later weeks. `study.rescore` writes `results/wider_set.md`: the finished
playbooks and XGBoost on the wider set.

## Preprocessing and what to know about it

- **Pre-buy only.** Every feature describes the coin as it was just before the buy (earlier trades, including earlier in the same block). Outcome columns (`own_`, `after_`) are in the file but never offered as features. A shuffled-label test checks for leaks on every wallet.
- **Amounts in SOL.** Coins priced in another token are converted at that hour's rate.
- **Set aside at study time, not here:** moments no skipped coin could resemble (bought coin with no launch on record, older than every skipped coin, with no earlier trade, or quiet longer than any skipped coin); `study/data.py` drops them and every result reports how many.
- **Coverage.** Dune does not decode a newer Solana transaction format; the audit measures what that removes per wallet (under 4% of first buys for most, 5% and 7.5% for two). Holders are counted from trades, missing wallet-to-wallet transfers. Codex answers as of today.

## Files per wallet (`data/final/`)

| File | What |
|---|---|
| `<wallet>.csv` | the table: one row per coin per moment; every column in `docs/data_columns.md` |
| `<wallet>_report.txt` | what Dune had for the wallet, and where the data is thin |
| `<wallet>_copies.csv`, `_leader_hours.csv`, `_recent_buyers.csv` | who it copies, for the `leaders` tool |
| `<wallet>_verify.txt`, `_chain_gaps.txt`, `_audit.md` | Dune against the chain, what the gaps do to the rows, the audit |
