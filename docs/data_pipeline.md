# Trader strategy: data collection

For each wallet we study, this builds one CSV. It holds every new coin the wallet bought, and about 10 coins it could have bought at that same moment but didn't. Each coin is described as it was just before the buy:

- the coin itself, its trading so far, and its holders
- the launch and its first seconds
- every wallet already in, and bots waiting on it
- the creator's track record
- metas and copycats, by name similarity
- the wallet's own habits
- its description, image and links

Afterwards come how the trade and the coin turned out. `docs/data_columns.md` lists every column.

## How it works

| Step | Where it runs | What it does | Cost |
|---|---|---|---|
| launches | Dune | every pump.fun launch from a week before the window to its end, with when each took off. Shared by every wallet | Dune credits; the biggest download (about 1,000–1,500 credits for 12 weeks) |
| prices | Dune | what each token coins are priced in (other than SOL) was worth in SOL, by hour, so every amount can be given in SOL | a few credits a week |
| embed | OpenRouter (OpenAI's model) | an embedding of each launch's name, for metas and vamps | about $1 for 12 weeks |
| trades | Dune | every trade the wallet made in the window | Dune credits, one query per wallet |
| rows | Dune | its buys and the coins it skipped (about as young as the coin bought), each described at that moment | Dune credits, a few queries per week of data |
| leaders | Dune | every big buy by other wallets (on the curve or PumpSwap, priced in SOL or any other token), and whether this wallet bought right after: who it copies | a few credits a day |
| details | the web | each row coin's launch details file: description, image and links as a trader saw them at launch | free; about 10 minutes per 5,000 coins |
| codex | Codex | the same from Codex, as of today: the fallback when a launch file can't be fetched | 1 request per 200 coins; 10,000 a month free |
| build | this computer | joins everything into the final files | free |
| images (optional) | the web | downloads each row coin's image | free; a few GB per wallet |
| verify (optional) | a Solana node | counts the wallet's trades on a few days straight from the blockchain, against Dune's | free |

Dune does the heavy work on its own computers and charges for the work plus 2 credits per MB downloaded. Only finished rows and the launch list are downloaded, never the millions of raw trades. Each step skips work whose file already exists, so an interrupted run picks up where it stopped. Nothing is fetched twice.

## Keys (`.env`)
- **DUNE_API_KEY:** set.
- **CODEX_API_KEY:** set.
- **OPENROUTER_API_KEY:** needed for the embed step. Without it, the meta_ and vamp_ columns stay empty; everything else works.
- **RPC_URL:** optional, for verify. Empty uses Solana's free public node.

## Running it
From this folder:

1. `python -m collect.run --show-sql --wallet decu --last-days 1` prints the Dune queries and spends nothing.
2. `python -m collect.run --wallet decu --last-days 1` is a trial run: one wallet, yesterday only, plus a week of launches. Check `data/final/` and the credits used on Dune before going further.
3. `python -m collect.run` runs every wallet over the whole window.
4. `python -m collect.run --steps images,verify` runs the optional steps.

People to study, the window, sampling and thresholds all live in `experiments/config.toml`. Each wallet has a `kind` (human, bot, copytrader) for the report, and may have a `start` and `end` of its own inside the window: a bot's days are a person's weeks, and Dune charges by the row. After changing a setting, add `--force` to redo the files that already exist.

## Output
- `data/final/<name>.csv`: the file to use.
- `data/final/<name>_report.txt`: what Dune has for this wallet, and where the data may be thin.
- `data/final/<name>_copies.csv`: who it copies (follow rate per leader, against big buys in general).
- `data/final/<name>_recent_buyers.csv`: wallets that most often bought in the 30 s before it.
- `data/final/<name>_verify.txt`: the blockchain check, from the optional verify step.
- `data/launches/`: the shared launch list and its embeddings.
- `data/dune/`, `data/codex_tokens.csv`, `data/images/`: downloaded pieces, kept so nothing is fetched twice.
- `data/runs.csv`: every Dune run, with its id, so its cost can be looked up.

## Known limits
- Dune's trade list shows coins priced in another token as "0 SOL"; their real amounts come from pump.fun's own trade log, converted to SOL at that hour's rate.
- Dune doesn't decode every transaction format. Some of decu's trades were missing in early October 2026; the report and the verify step show where.
- Holders are counted from buys and sells only. Coins sent from wallet to wallet are missed.
- Waiting bots are counted from failed transactions Dune decoded, so they can undercount.
- Coin details come from each coin's launch file; Codex (as of today) fills in only when that file can't be fetched (`info_source` says which).
- A creator's track record and vamps only see launches from a week before the window on. Milestones are followed for a day after each launch.
- The similarity thresholds are first guesses; tune them with the best-similarity columns.
- A coin counts as a first buy if the wallet hadn't bought it since a day before the window started.
