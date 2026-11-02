# What's in each person's CSV

One file per wallet: `data/final/<name>.csv`. One row per decision:

- **label 1, bought:** the wallet's first buy of a coin.
- **label 0, skipped:** a coin it could have bought at that same moment but didn't. These are up to 10 per buy, picked at random from coins still trading that launched about as recently as the coin bought (within twice its age plus 30 s), so a launch snipe is compared with other brand-new coins.

Every column up to the `info_` group describes the coin as it was **just before** the buy. Only trades that landed earlier count, including earlier in the same block. These are the features.

The `own_` and `after_` columns happen **after** the moment. They show how things turned out, and must never be used to predict the decision.

All amounts and prices are in SOL. About a quarter of coins are priced in another token (PUMP, tokenized stocks, other pump.fun coins); their amounts are converted at that hour's rate.

Next to each CSV:
- `<name>_report.txt`: what Dune had and where the data is thin.
- `<name>_recent_buyers.csv`: wallets that most often bought in the 30 s before this one.
- `<name>_copies.csv`: who this wallet copies (see below).
- `<name>_verify.txt` (optional step): Dune checked against the blockchain itself.

## Which decision
| Column | Meaning |
|---|---|
| wallet, wallet_address | who |
| decision_id | the coin that was bought; a buy and its skipped coins share it |
| label | 1 bought, 0 skipped |
| coin | the coin this row describes |
| t, t_slot, t_place_in_block | when the buy landed: time, block, place in the block |
| sample_rank | for skipped coins, the order they were randomly picked in |

## The coin
| Column | Meaning |
|---|---|
| coin_created_at, coin_age_s, coin_age_slots | when it launched, and how old it was at the moment |
| coin_creator | who launched it |
| coin_name, coin_ticker, coin_name_len, coin_ticker_len | its name and ticker |
| coin_uri, coin_launch_host | link to its launch details, and the site it points to, which tells which launch tool made the coin |
| coin_mayhem, coin_cashback, coin_create_kind | pump.fun launch options |
| coin_quote, coin_quote_to_sol | SOL, or the token it's priced in, and what one of that token was worth in SOL at the moment |

## Trading so far (tape)
| Column | Meaning |
|---|---|
| tape_trades, tape_buys, tape_sells | trades before the moment |
| tape_sol_in, tape_sol_out | SOL spent buying and received selling |
| tape_buyers, tape_sellers, tape_traders | distinct wallets |
| tape_buys_5s, tape_buys_30s, tape_sells_30s, tape_sol_in_5s, tape_sol_in_30s, tape_sol_out_30s, tape_buyers_30s | the same, over the last 5 and 30 seconds |
| tape_largest_buy_sol | biggest single buy |
| tape_price_sol, tape_mcap_sol | last price, and the market cap it implies |
| tape_price_first_sol, tape_price_max_sol, tape_price_30s_ago_sol | first price, highest price, price 30 s earlier |
| tape_change_30s, tape_change_since_first, tape_drawdown_from_max | price moves; 0.2 means up 20% |
| tape_secs_since_first_trade, tape_secs_since_last_trade | how long it has traded, and how quiet it is |
| tape_curve_tokens_out, tape_curve_progress | how far along the bonding curve is, from 0 to 1 (1 means it graduates) |
| tape_on_amm | already graduated to PumpSwap |

## Holders
Counted from trades alone: each wallet's coins bought minus coins sold. This misses coins sent from wallet to wallet. Shares assume 1 billion coins; a few mayhem coins show shares above 1.

| Column | Meaning |
|---|---|
| holders | wallets holding any |
| holders_top10_share, holders_top1_share | share of supply held by the top 10 and the top 1 |
| holders_creator_share | share the creator holds |
| holders_60s_ago, holders_creator_share_60s_ago | the same a minute earlier, to show the direction |

## Launch and the first seconds
Counted in blocks: a block is 0.4 s, so "1 s" is the first 3 blocks and "5 s" the first 13. Only trades before the moment count.

| Column | Meaning |
|---|---|
| launch_snipers, launch_sniper_share | wallets other than the creator that bought in the launch block, and the share they got |
| launch_dev_buy_sol | SOL the creator spent buying in its own launch block |
| launch_buys_1s, launch_sol_in_1s | buys and SOL spent in the first second |
| launch_buys_5s, launch_sol_in_5s, launch_buyers_5s | buys, SOL spent and buyers (other than the creator) in the first 5 seconds |

## Who's already in
| Column | Meaning |
|---|---|
| who_known_buyers, who_known_buyers_30s, who_known_names, who_secs_since_known_buy | wallets from the known list in `experiments/config.toml` that bought before the moment |
| who_buyers_30s | **every** wallet that bought in the 30 s before, most recent first (up to 30, separated by \|). This is what finds "follows wallet X" |
| who_first_buyers | the coin's first 10 buyers other than its creator |

## Who bought just before (copytrading)
Copy bots land right behind another wallet's buy, often in the same block, because they see it before it lands. A person couldn't see same-block trades in time.

| Column | Meaning |
|---|---|
| lead_prev_wallet, lead_prev_known, lead_prev_sol | the last buy before the moment: who, their name if known, and its size |
| lead_prev_slots_before, lead_prev_places_before | how many blocks before (0 = same block), and how many places ahead in that block |
| lead_same_block_buys, lead_same_block_sol | buys in the same block just ahead of it, and their SOL |
| lead_big_wallet, lead_big_known, lead_big_sol | the biggest buy in the 2 seconds before: who, their name if known, and its size |
| lead_big_slots_before, lead_big_places_before | how far before it that biggest buy landed |
| lead_prev_wallet_followed, lead_big_wallet_followed | added by the study: how many times, in training time only, this wallet bought right after a buy by that same wallet. High means it seems to follow that wallet |

Next to each CSV, `<name>_copies.csv` lists who the wallet copied over the whole window. Every buy of 0.5+ SOL by another wallet on a bonding curve priced in SOL is counted, along with whether this wallet bought right after. Buys on PumpSwap and on coins priced in other tokens aren't included. For each leader it gives the follow rate and its lift against big buys in general, plus the follow rate by buy size. A few wallets with high lift means it follows a list; similar rates rising with size means it reacts to any big buy.

## Bots waiting on the coin
Failed pump.fun transactions naming the coin before the moment, mostly gate bots that keep trying to buy until a wallet they watch has bought. Dune doesn't decode every transaction format, so these can undercount.

| Column | Meaning |
|---|---|
| waiters_failed_txs, waiters_failed_wallets | failed transactions, and the wallets that sent them |
| waiters_failed_txs_30s | the same, last 30 s |
| waiters_secs_since_first_fail | how long the first one had been waiting |

## The creator
| Column | Meaning |
|---|---|
| creator_launches_1h, creator_launches_24h, creator_launches_7d | other coins this creator launched before this one |
| creator_coins_bought_before | this creator's coins this wallet had bought before (within the collected window); empty when the creator is unknown |
| creator_prior_coins | the creator's earlier coins in the launch list (it starts a week before the window) |
| creator_prior_hit_2x, creator_prior_hit_5x, creator_prior_completed | how many of those had reached 2× or 5× their starting price, or filled their curve, **by the moment** |

## Trends and copycats
| Column | Meaning |
|---|---|
| trend_same_ticker_1h, trend_same_ticker_6h, trend_same_name_6h | other coins launched with the exact same ticker or name recently |
| meta_similar_1h, meta_similar_prev_1h, meta_similar_6h | coins with similar names launched in the last hour, the hour before, and the last 6 hours. A meta is many at once |
| meta_age_s | seconds since the first similar coin in the last 6 hours: how old the wave is |
| meta_best_similarity_6h | how close (0 to 1) the most similar recent name is |
| vamp_rising_similar | earlier coins (up to a day before this one) with a very similar name that had already taken off (5× or a full curve) by the moment. Above 0 means a likely vamp |
| vamp_best_similarity | how close the closest one of those is (0 to 1) |
| vamp_target, vamp_target_lead_s | the coin it copies, and how long before this one it launched |

"Similar" uses name embeddings and the thresholds in `experiments/config.toml`. These are first guesses; the best-similarity columns help tune them.

## The wallet's habits
| Column | Meaning |
|---|---|
| habit_buys_1h, habit_buys_24h | its pump.fun buys in the hour and the day before |
| habit_new_coins_1h | new coins it bought in the hour before (within the collected window) |
| habit_secs_since_last_buy | seconds since its previous buy |
| habit_median_buy_sol_20 | its usual buy size: the middle of its last 20 buys, in SOL |
| habit_hour_utc, habit_weekday | when |

## Description, image and links (as at launch)
Read from the details file each coin was launched with: what a trader saw at the moment. Codex (which answers as of today, so its links may have been added later) is used only when that file can't be fetched; `info_source` says which.

| Column | Meaning |
|---|---|
| info_source | where these came from: "launch" (the coin's own launch details file), "codex" (Codex, as of today) or empty. **Not a feature** |
| info_found | how Codex found it, or "missing". **Not a feature:** whether Codex knows a coin today mostly says whether it went on to trade |
| info_description, info_description_len | its description |
| info_image_url | its image, as hosted by Codex (the optional images step downloads it) |
| info_twitter, info_twitter_kind | its Twitter link, and whether that's a tweet, a community or a profile |
| info_tweet_author, info_tweet_age_s | for a tweet link: the handle that posted it, and how old the tweet was when the coin was created (seconds, from the id's own clock; negative when the tweet came after the coin) |
| info_tweet_author_bought_before | how many coins off this author's tweets the wallet had bought before (within the collected window); 0 for an author it never bought from, empty when the link is not a tweet |
| info_website, info_telegram | its other links |

## AFTER THE MOMENT: what the wallet did (bought rows only)
Its sells are followed for 24 hours after the buy.

| Column | Meaning |
|---|---|
| own_first_buy_sol, own_first_buy_price_sol | size and price of the buy |
| own_buys, own_sol_in, own_tokens_in | all its buys of the coin |
| own_sells, own_sol_out, own_tokens_out | all its sells |
| own_sold_share | share of the coins it sold (1 means it sold everything) |
| own_pnl_sol | SOL back minus SOL spent (the unsold part counts as nothing) |
| own_return | return on the trade, filled only when it sold everything |
| own_secs_to_first_sell, own_secs_to_last_sell | how long it held |

## AFTER THE MOMENT: what the coin did
Relative to the price at the moment: 2 means the price doubled.

| Column | Meaning |
|---|---|
| after_x_5m, after_x_1h | price 5 minutes and 1 hour later |
| after_max_x_5m, after_min_x_5m, after_max_x_1h | best and worst in that time |
| after_trades_1h | trades in the next hour |
| after_on_amm_1h | graduated within the hour |

## The recent-buyers file
`<name>_recent_buyers.csv` lists wallets that bought in the 30 s before this wallet's buys. For each one it gives how often that happened before its buys, and how often before the coins it skipped. Lift above 1 means a wallet shows up before its buys more than chance would explain.

This file is for reading, not for features. Choosing features from it using all weeks would leak the answer into the test weeks.
