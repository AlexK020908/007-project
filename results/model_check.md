# Is the XGBoost baseline a fair ceiling?

Held-out weeks. *Picks*: how often the model ranks the bought coin first among the coins of its moment.
*Precision at the agent's recall*: the model made to say yes or no per coin, cut where it finds as many
buys as the agent's playbook, each coin judged alone. Nothing here was used to choose the study's settings.

XGBoost is given 100–101 columns: numbers, yes/no columns and short lists of labels. Left out: names, addresses, links
and the launch tool (free text or over 50 values; `data.matrix`).

## 1. Other settings (people, mean of 9 wallets)

| Settings | Picks | Precision at the agent's recall |
|---|---|---|
| the study's (300 trees, depth 4) | 78.4% | 72.0% |
| shallower (600 trees, depth 3) | 78.1% | 72.2% |
| deeper (800 trees, depth 6) | 79.3% | 72.2% |
| larger (1,500 trees, depth 5) | 79.1% | 72.2% |
| ranking objective (pairwise, 300 trees, depth 4) | 79.6% | 70.2% |

## 2. Columns it never saw (mean of three seeds)

**People** (9 wallets)

| Columns | Picks | Precision at the agent's recall |
|---|---|---|
| the study's columns | 78.5% | 72.1% |
| + launch tool and quote token | 78.7% | 72.3% |
| + the agent's features | 78.4% | 72.4% |
| + both | 78.9% | 72.4% |

**Bots and copy bots** (3 wallets)

| Columns | Picks | Precision at the agent's recall |
|---|---|---|
| the study's columns | 99.5% | 98.8% |
| + launch tool and quote token | 99.5% | 98.9% |
| + the agent's features | 99.4% | 98.9% |
| + both | 99.4% | 98.9% |

## Per wallet: picks with the study's columns → with the launch tool, quote token and the agent's features

- decu (human): 88.4% → 88.5%
- 5yrg (human): 63.8% → 63.4%; the agent's features: holders_bin, mcap_rank_in_moment_proxy, third_party_tool
- 3pwx (human): 83.4% → 87.0%; the agent's features: lead_in_list, creator_in_list, any_list_in_buyers
- 3vun (human): 72.0% → 71.8%; the agent's features: mcap_band, top10_band, pullback, recent_trade
- pxgq (human): 53.5% → 52.8%; the agent's features: mcap_band, creator_buy_ratio
- truno (human): 87.5% → 87.2%; the agent's features: familiar, third_party_tool, holders_gain_60s
- buek (copytrader): 99.8% → 99.7%; the agent's features: followed_max, big_buy_close, profile_tool_tweet, followed_close, top_leader_close
- cented (human): 81.0% → 81.9%; the agent's features: neg_age, creator_buy_rate, tweet_fresh, lead_listed, same_block_follow
- fhbh (copytrader): 99.2% → 99.2%; the agent's features: non_sol
- 9qz7 (bot): 99.5% → 99.4%; the agent's features: lead_is_creator, prev_is_creator, score5
- tried (human): 92.7% → 92.7%; the agent's features: behind_big_buy, prev_within_1_block
- sneakky (human): 83.9% → 84.5%
