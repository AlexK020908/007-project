# Data audit: tried (human)

**Verdict: FAIL** (11 pass, 5 warn, 1 fail)

`4xP2DwRx5yEibFKZ9sRuf14SXanLPXMuAy4y35xCJPS`, 2026-08-24 to 2026-10-21: 2,188 rows, 199 moments, 199 bought coins

## Coverage

- **FAIL** Dune against the chain: Dune has 753 of the 847 transactions the chain lists for the wallet (88.9%); 10 days under 95%
- **WARN** what the missing transactions do to the rows: 5.0% of its first buys are missing from Dune altogether, 0.0% are recorded at a later buy than the first
  - by week: 09-07 6, 09-14 1, 09-28 1, 10-19 2
- **PASS** first buys against rows: 202 coins first bought in the window by its pump.fun and PumpSwap trades; 199 bought rows (+1.5% missing)
  - 25 of those coins had no launch time in its trades (older coins, other launchpads); the build looks them up in the launch lists

## Rows

- **PASS** one bought coin per moment: every moment
- **PASS** skipped coins per moment: median 10, 0% of moments with under 3 (a quiet market or a bot's young coins)
- **PASS** no repeated rows
- **PASS** the wallet is never among the buyers before its own buy
- **PASS** skipped coins it bought soon after: 0.0% of skipped rows were bought within 5 min, 0.0% at any later moment
- **PASS** skipped coins as young as the bought one: median age bought 439 s, skipped 182 s; median ratio 0.42
- **WARN** bought coins inside the range skipped coins are drawn from: 57 of 199 buys (28.6%) are set aside by the study: 22 with no launch on record, 31 older than the oldest skipped coin (85907 s), 1 with no trade before its buy, 13 quiet for longer than any skipped coin (60 s); some fall under more than one

## Leaks

  - checked on the 142 moments the study keeps
- **WARN** values filled in as often for bought coins as for skipped ones: 1 columns differ by 15% or more
  - `meta_age_s`: filled for 84% of bought coins, 66% of skipped
  - filled more often for bought coins because of what it buys: `lead_big_wallet` 87%/19%, `lead_big_sol` 87%/19%, `lead_big_slots_before` 87%/19%, `waiters_secs_since_first_fail` 99%/58%, `lead_prev_places_before` 45%/3%, `info_tweet_author_bought_before` 82%/44%, `info_tweet_author` 82%/44%, `info_tweet_age_s` 82%/44%, `who_buyers_30s` 98%/60%, `info_twitter_kind` 89%/58%
- **PASS** empty means nothing happened: the waiting-bot, tweet, link and 30-seconds-ago columns agree with their counts
  - within coins whose details came from the launch file alone, a Twitter link: bought 84%, skipped 48%
- **PASS** no single feature sorts bought from skipped almost perfectly
- **WARN** coin details from the same sources for bought and skipped coins: found for 100% of bought, 100% of skipped; from the launch file 49% / 76%, the rest from Codex
  - Codex answers as of today, not at launch. Its links were checked against the launch files on 479 of decu's coins on 2026-10-19 and none were newer; the launch-tool hosts that delete old files (J7, Uxento) are why more bought coins need it

## Values

- **PASS** coins priced in another token: 6.0% of bought coins; 0 of them with no rate to SOL
- **WARN** holder shares at most 1: `holders_top10_share` 25, `holders_top1_share` 7, `holders_creator_share` 4 rows of 2,188
- **PASS** no negative SOL amounts
